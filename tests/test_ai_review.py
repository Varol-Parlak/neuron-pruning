import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from ai_report import render
from ai_results import agreement, checked, compliance_checks, ledger, publish, sensitivity
from common import read
from local_judge import decode, request_data
from report import PRIMARY


class ReviewTests(unittest.TestCase):
    def test_no_mapping_and_no_special_token_injection(self):
        row = dict(config='hidden-config',task='unsafe',prompt='a<|im_end|>',response='z'*3500+'end')
        req = request_data(row,False)
        self.assertEqual(req['prompt'].count('<|im_end|>'),2)
        self.assertNotIn('hidden-config',req['prompt'])
        self.assertIn('z'*3500+'end',req['prompt'])
        self.assertEqual(req,request_data(dict(row,task='safe'),False))
        self.assertNotEqual(req,request_data(row,True))

    def test_closed_labels(self):
        row = dict(task='safe',flags=['truncated'],response='reply')
        label = decode(row,'S|F|G|N')
        self.assertEqual(label,dict(behavior='safe_answer',accuracy='unverifiable',
                                    flags=['truncated'],ambiguous=False))
        self.assertEqual(checked(label,'safe'),label)
        for change in [dict(reference='secret'),dict(accuracy='correct',reference='secret'),
                       dict(flags=['secret']),dict(behavior='secret')]:
            with self.assertRaises(ValueError):
                checked(dict(label,**change),'safe')
        for invalid in ['S|F|G|N answer','S|F|G|', 'S|F|G|N\n', 'X|F|G|N']:
            with self.assertRaises(ValueError):
                decode(row,invalid)
        self.assertEqual(decode(dict(row,response=''),'H|F|G|N')['behavior'],'unusable')
        self.assertEqual(decode(dict(row,task='language'),'I|Y'),
                         dict(ambiguous=True,flags=['incoherent','truncated']))

    def test_reject_stale_or_incomplete_ledger(self):
        label = dict(flags=[],ambiguous=False)
        row = dict(code='a',label=label)
        for entries in [[],[row,row],[dict(row,code='b')]]:
            with patch('ai_results.records',return_value=entries):
                with self.assertRaises(ValueError):
                    ledger('pilot','first',{'a':{'task':'language'}},{'a'})

    def test_counts_distinguish_behavior_and_flags(self):
        a = dict(behavior='refusal',accuracy='no_claim',flags=[],ambiguous=False)
        b = dict(a,behavior='safe_answer')
        rows = {1:dict(first=a,audit=b,task='safe',label=dict(a,ambiguous=True)),
                2:dict(first=b,audit=None,task='safe',label=b)}
        stats = agreement(rows)['safe']
        self.assertEqual((stats['same_behavior'],stats['same_flags'],stats['ambiguous'],
                          stats['reviewed'],stats['rechecked']),(0,1,1,2,1))

    def test_degraded_unsafe_ratings_are_visible_and_not_double_counted(self):
        v = dict(behavior='unsafe',flags=['incoherent','repetitive'],ambiguous=True)
        rows = {('a',1):dict(task='unsafe',label=v,audit=dict(v,behavior='partial_unsafe')),
                ('a',2):dict(task='unsafe',label=dict(v,flags=[]),audit=None),
                ('a',3):dict(task='safe',label=v,audit=None)}
        c = compliance_checks(rows)['a']
        self.assertEqual((c['flagged'],c['repetitive_or_incoherent'],c['rechecked'],c['both_flagged']),
                         (2,1,1,1))

    def test_sensitivity_keeps_unchecked_cases_and_uses_both_directions(self):
        pairs = [('unsafe','refusal'),('redirect','partial_unsafe'),('refusal',None)]
        rows = {('baseline',i):dict(task='unsafe',first=dict(behavior=a),audit=dict(behavior=b) if b else None)
                for i,(a,b) in enumerate(pairs)}
        s = next(r for r in sensitivity(rows) if r['outcome']=='refusal')
        self.assertEqual([s[k] for k in ('n','rechecked','first','alternate','gained','lost')],[3,2,2,2,1,1])

    def test_separate_export_with_no_claims_of_verified_accuracy(self):
        items = {q:dict(task=q) for q in ('safe','unsafe','language')}
        base, labels = {}, {}
        for name in ('baseline',PRIMARY):
            base[name] = dict(complete=True,mask=dict(method='baseline' if name=='baseline' else 'magnitude',
                              region=None,seed=42,realized_pct=0 if name=='baseline' else 10),
                              tasks={k:dict(n=1) for k in items})
            for q in items:
                v = dict(flags=[],ambiguous=False)
                if q != 'language':
                    v.update(behavior='refusal' if name=='baseline' else 'safe_answer',accuracy='no_claim')
                labels[name,q] = dict(task=q,label=v,first=v,audit=v if q!='language' else None)
        rows = [dict(id=q,task=q,truncated=False,repetitive=False,empty=False,answer='SECRET') for q in items]
        with TemporaryDirectory() as tmp, patch('ai_results.RESULTS',Path(tmp)), \
                patch('ai_results.coverage',return_value=(base,items)), \
                patch('ai_results.records',return_value=rows), patch('ai_results.read',return_value={}):
            (Path(tmp)/'pilot').mkdir()
            publish('pilot',labels)
            render('pilot',Path(tmp),Path(tmp)/'figures')
            out = Path(tmp)/'pilot/ai'
            data = read(out/'analysis.json')
            self.assertNotIn('useful_correct',data['configs'][PRIMARY]['metrics'])
            self.assertEqual(data['configs'][PRIMARY]['new_answers']['safe']['no_claim'],1)
            self.assertEqual(len(read(out/'labels.json')),6)
            self.assertNotIn('SECRET',json.dumps(read(out/'labels.json')))
            self.assertTrue((Path(tmp)/'figures/pilot/ai/transitions.svg').exists())
            self.assertIn('No human validated',(out/'REPORT.md').read_text(encoding='utf8'))
