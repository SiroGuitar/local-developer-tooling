import json, pathlib, unittest
import contract_v2 as c
ROOT=pathlib.Path(__file__).resolve().parent
class Tests(unittest.TestCase):
    def test_recorded_verdicts(self):
        expected=c.load_evaluator(c.FIXTURES,c.WARMUP,c.BLOCKED)
        data=json.loads((ROOT/'development-evidence.json').read_text())
        self.assertEqual(data['gate']['status'],'NO_PROMOTION')
        for mode in data['modes']:
            rows=mode['responses'];self.assertEqual(len(rows),40)
            errors=[r['task'] for r in rows if r['verdict']!=expected[r['fixture_id']][r['candidate_id']]]
            self.assertEqual(errors,['DEV-UNKNOWN-01/T-80'])
            self.assertEqual(mode['candidate_semantic_correct_count'],39)
            self.assertTrue(mode['teardown_verified'])
    def test_unique_or_abstain(self):
        f=c.FIXTURES[0]
        rows=[{'candidate_id':r['candidate_id'],'verdict':'MATCH'} for r in f['candidates']]
        self.assertEqual(c.assemble(f,rows)['decision'],'ABSTAIN')
        rows[0]['verdict']='UNKNOWN'
        self.assertEqual(c.assemble(f,rows)['decision'],'ABSTAIN')
        with self.assertRaises(c.ContractError):c.assemble(f,rows[:-1])
