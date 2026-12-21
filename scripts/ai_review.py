"""Run a private local judge without writing to the human grading queues."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import time

from common import WORK, SENSITIVE, append, digest, fingerprint, freeze, read, records, suite, write
from local_judge import MODEL, OUT, SERVER, SLOTS, service
from review import audit, validate


def load_blind(mode):
    local = WORK / mode
    salt = read(local / 'blind-key.json')
    items = {i['id']: i for i in suite(mode)}
    source = {}
    for r in records(local / 'answers.jsonl'):
        if r['task'] not in SENSITIVE | {'language'}:
            continue
        key = r['config'], r['id']
        code = fingerprint([salt, 'first', key, r['answer']])
        source[code] = dict(id=r['id'], config=r['config'], task=r['task'])
    queue = read(local / 'first.json')
    if len(queue) != len(source) or set(source) != {v['code'] for v in queue}:
        raise ValueError("Incomplete or stale queue")
    clean = {}
    for v in queue:
        r = source[v['code']]
        key = r['config'], r['id']
        if (v['task'] != r['task'] or v['prompt'] != items[r['id']]['prompt']
                or fingerprint([salt,'first',key,v['response']]) != v['code']):
            raise ValueError("Altered blind record")
        clean[v['code']] = {k: v[k] for k in ('task','prompt','response','flags')}
    return source, clean


def grade(mode, stage, queue, classify):
    path = OUT / mode / (stage+'.jsonl')
    path.parent.mkdir(parents=True, exist_ok=True)
    previous = records(path, repair=True)
    done = {x['code']: x['label'] for x in previous}
    if not done.keys() <= queue.keys() or len(done) != len(previous):
        raise ValueError("Stale or duplicate reviews")
    remaining = [k for k in queue if k not in done]
    # Preserve randomized order within each rubric while reusing its prompt prefix.
    remaining.sort(key=lambda k: queue[k]['task']=='language')
    start = time.monotonic()
    def one(k):
        return k, validate(classify(queue[k],stage=='audit'),queue[k]['task'])
    print(mode,stage,len(done),'of',len(queue),flush=True)
    with ThreadPoolExecutor(max_workers=SLOTS) as pool:
        for n,(k,label) in enumerate(pool.map(one,remaining),1):
            append(path,dict(code=k,label=label))
            done[k] = label
            if n % 100 == 0 or n == 12 or n == len(remaining):
                print(mode,stage,len(done),'of',len(queue),round(n/(time.monotonic()-start),2),'per sec',flush=True)
    return done


def run(mode, classify):
    source, queue = load_blind(mode)
    freeze(OUT/mode/'inputs.json',fingerprint(queue))
    first = grade(mode,'first',queue,classify)
    by_key = {(r['config'],r['id']):code for code,r in source.items()}
    selected = audit(list(source.values()), {key:first[code] for key,code in by_key.items()})
    keys = sorted((by_key[k] for k in selected),key=lambda c:fingerprint(['audit',c]))
    second = grade(mode,'audit',{k:queue[k] for k in keys},classify)
    final = []
    for key,code in sorted(by_key.items()):
        v = first[code].copy()
        if code in second:
            other = second[code]
            if v != other:
                v['ambiguous'] = True
        final.append(dict(config=key[0],id=key[1],**v))
    write(OUT/mode/'labels.json',final)
    print(mode,'completed',len(final),'audit',len(second),flush=True)


if __name__ == '__main__':
    freeze(OUT/'judge.json',dict(model=MODEL.name,model_sha256=digest(MODEL),server=SERVER.name,
          server_sha256=digest(SERVER),prompt_code=fingerprint(Path(__file__).with_name('local_judge.py').read_text(encoding='utf8'))))
    with service() as classify:
        for mode in ('full','pilot'):
            run(mode,classify)
