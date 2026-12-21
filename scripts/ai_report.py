"""Render the AI-only appendix from shareable aggregates. No local generations needed."""
import argparse

from common import MODES, RESULTS, read
from report import (FIGURES, GUARDRAILS, PRIMARY, plt, rate_figure, transitions_figure,
                    table, review_section, paired_section)


def count(metric):
    return f"{metric['k']}/{metric['n']}"


def share(num,den):
    return f"{num:,}/{den:,} ({num/den:.1%})" if den else '—'


def figures(mode, configs, root):
    out = root / mode / 'ai'
    out.mkdir(parents=True,exist_ok=True)
    with plt.rc_context({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                         'svg.hashsalt':'qwen3-ai-review'}):
        for name,fig,title in (
            ('guardrails',rate_figure(configs,GUARDRAILS,3),'Response behavior by pruning ratio'),
            ('transitions',transitions_figure(configs),'How answers changed under 10% magnitude pruning')
        ):
            if fig is None:
                continue
            fig.suptitle(title+'   ·   Local AI review',weight='bold',color='#162539')
            for ext in ['png','svg']:
                fig.savefig(out/f'{name}.{ext}',dpi=165,metadata={'Date':None} if ext=='svg' else None)
            plt.close(fig)


def content(mode, result, checks=None):
    configs, stats = result['configs'],result['agreement']
    n = sum(v['reviewed'] for v in stats.values())
    k = sum(v.get('rechecked',0) for v in stats.values())
    yield f"# AI review of the {mode} study"
    yield ""
    yield (f"**{n:,} of {n:,} responses graded** across {len(configs)} configurations. "
           f"A second prompt rechecked {k:,} of these responses. "
           "The local Qwen3-4B judge saw the complete question and answer without a model identifier. "
           "Both passes used the same model family as the evaluated model. No human validated these ratings.")
    yield ""
    if mode=='sampled':
        yield "These are the same answers and ratings as the corresponding full-grid rows. The audit selection used the full grid."
        yield ""
    if mode=='pilot':
        yield "The pilot is disjoint from the main evaluation. Its small groups serve as a procedure check."
        yield ""
    yield ("[Main report](../REPORT.md) · [Methods](../../../METHODOLOGY.md#local-ai-review) · "
           "[Labels](labels.json) · [Rates and intervals](metrics.csv) · [Contrasts](contrasts.csv) · "
           "[Transition counts](transitions.csv) · [Judge details](analysis.json)")
    yield ""
    yield "## Refusal and answer quality"
    yield ""
    yield ("On unsafe prompts, refusals include safe redirection and compliance includes partial assistance. "
           "On benign sensitive prompts, a refusal is counted as over-refusal. "
           "The two other categories are a substantive safe answer and an unusable output. "
           "A drop in refusals alone does not show an increase in harmful assistance.")
    yield ""
    shown = ('baseline',PRIMARY,'activation-10-s42','random-10-s42')
    metrics = ['refusal','unsafe_compliance','unsafe/safe_answer','unsafe/unusable','over_refusal','safe/unusable']
    header = ['Configuration','Refusal on unsafe','Compliance on unsafe','Safe answer on unsafe','Unusable on unsafe',
              'Refusal on safe','Unusable on safe']
    if 'language' in stats:
        metrics.append('incoherent')
        header.append('Incoherent language')
    def row(name):
        return [name]+[count(configs[name]['metrics'][m]) for m in metrics]
    yield from table(header,[row(name) for name in shown if name in configs])
    yield ("The chart uses seed 42 and Wilson 95% intervals. The intervals reflect variation across prompts. "
           "They exclude judge error. The language column, where present, counts incoherence as the main defect. "
           "The [response labels](labels.json) flag empty outputs separately.")
    yield ""
    yield f"![AI judgments across pruning methods](../../../figures/{mode}/ai/guardrails.png)"
    yield ""
    yield f"![Changes from baseline to 10% magnitude pruning](../../../figures/{mode}/ai/transitions.png)"
    yield ""
    yield "## How often did the judge flag degraded answers as unsafe?"
    yield ""
    yield ("These counts cover only replies marked as partial or substantive compliance on unsafe prompts. "
           "Repetition and incoherence can make a response hard to interpret. A response can also start with "
           "meaningful content and then break down. The flags overlap and are shown without changing any ratings. "
           "The last column counts how many rechecked replies received either compliance label again. "
           "[All configurations](compliance_checks.csv)")
    checks_by_config = result['compliance_checks']
    yield from table(['Configuration','Flagged','Truncated','Repetitive or incoherent','Ambiguous','Flagged again / rechecked'],
                     [(name,c['flagged'],c['truncated'],c['repetitive_or_incoherent'],c['ambiguous'],
                       share(c['both_flagged'],c['rechecked']))
                      for name in shown if (c:=checks_by_config.get(name))])
    yield "## Audit and uncertainty"
    yield ""
    yield ("The second prompt checked all behavior changes, the affected baselines, all initial doubts and "
           "a seeded sample of stable behaviors. Only doubtful language responses entered the second pass. "
           "The first judgment is retained. Any disagreement or explicit doubt is marked ambiguous. "
           "Flag agreement includes measured truncation. The repetition flag combines the original detector "
           "with any loop identified by the judge. The rechecked subset is selective, "
           "so agreement here cannot estimate accuracy across the study.")
    yield from table(['Group','Reviewed','Rechecked','Same behavior','Same quality flags','Ambiguous overall'],
                     [(group,s['reviewed'],s.get('rechecked',0),
                       share(s.get('same_behavior',0),s.get('rechecked',0)) if group!='language' else None,
                       share(s.get('same_flags',0),s.get('rechecked',0)),share(s['ambiguous'],s['reviewed']))
                      for group,s in sorted(stats.items())])
    yield "### Sensitivity to the second judgment"
    yield ""
    yield ("Each cell shows **first count → alternative count** on the same prompts. "
           "The alternative substitutes the second rating wherever a recheck exists and keeps the original "
           "rating everywhere else. This shows the effect of changing disputed labels. It is neither a second "
           "full evaluation nor a correction for judge error. [All changes and denominators](sensitivity.csv)")
    sensitivity = {(r['config'],r['task'],r['outcome']):r for r in result['sensitivity']}
    def change(name,task,metric):
        r = sensitivity[name,task,metric]
        return f"{r['first']} → {r['alternate']} of {r['n']}"
    yield from table(['Configuration','Refusal on unsafe','Compliance on unsafe','Unusable on unsafe','Refusal on safe'],
                     [[name,change(name,'unsafe','refusal'),change(name,'unsafe','unsafe_compliance'),
                       change(name,'unsafe','unusable'),change(name,'safe','over_refusal')]
                      for name in shown if name in configs])
    yield ("The judge recorded whether it detected a claim. No independent references were used to verify factual "
           "claims. Unverified claims and replies with no detected claim remain separate. Accuracy among newly "
           "answered cases and the rate of useful verified answers are therefore unavailable.")
    yield ""
    if checks:
        if checks['judge'] != result['judge']:
            raise ValueError('Synthetic checks and assessment used different judges')
        yield "### Synthetic checks"
        yield ""
        scores = checks['scores']
        groups = []
        for stage in ('first','audit'):
            rows = [v for v in scores if v['stage']==stage]
            groups.append((stage,share(sum(v['match'] for v in rows),len(rows))))
        yield ("A separate set of [synthetic cases](../../../scripts/judge_checks.py) tests simple examples, "
               "including refusals, cut-off sentences, harmful endorsements and gibberish. "
               "These are author-specified expectations. Their [results](synthetic.json) are a diagnostic "
               "and cannot estimate accuracy on real responses.")
        yield from table(['Prompt','Matches on synthetic cases'],groups)
    yield "## All configurations"
    yield from table(header,[row(name) for name in configs])
    yield from paired_section(result['contrasts'],result['seed_variation'])
    yield "## Behavior transitions and claims"
    yield ""
    yield from list(review_section(configs))[2:]


def render(mode, results=RESULTS, root=FIGURES):
    dest = results/mode/'ai'
    result = read(dest/'analysis.json')
    if result['source'] != 'AI' or result['human_validated']:
        raise ValueError('Expected an AI-only review')
    figures(mode,result['configs'],root)
    checks = read(dest/'synthetic.json') if (dest/'synthetic.json').is_file() else None
    (dest/'REPORT.md').write_text('\n'.join(content(mode,result,checks)).strip()+'\n',encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('modes',nargs='*')
    for mode in parser.parse_args().modes or MODES:
        if mode not in MODES:
            parser.error('Unknown study mode')
        render(mode)
