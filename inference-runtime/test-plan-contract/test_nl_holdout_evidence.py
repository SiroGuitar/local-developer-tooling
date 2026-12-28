import json
from pathlib import Path
import unittest
import contract

ROOT = Path(__file__).resolve().parent
class Tests(unittest.TestCase):
    def test_holdout_record(self):
        inputs = json.loads((ROOT/'nl-holdout-input.json').read_text(encoding='utf-8-sig'))
        expected = json.loads((ROOT/'nl-holdout-expected.json').read_text(encoding='utf-8-sig'))
        receipt = json.loads((ROOT/'nl-holdout-evidence.json').read_text())
        cases = {f['id']:f for f in inputs['fixtures']}
        for key in expected['preflight_blocked']:
            with self.assertRaises(contract.ContractError):
                contract.validate_fixture(dict(cases[key],expected_selection=None))
        failures = []
        for row in receipt['responses']:
            key = row['task']
            fixture = dict(cases[key],expected_selection=expected['expected'][key])
            evaluated = contract.assess(fixture,{'selection':row['model_selection']})
            self.assertEqual(evaluated['semantic_correct'],row['semantic_correct'])
            if not evaluated['semantic_correct']: failures.append(key)
        self.assertEqual(len(receipt['responses']),12)
        self.assertEqual(failures,['HOLD-03','HOLD-10'])
        self.assertTrue(receipt['paired_not_run'])
        self.assertEqual(receipt['gate']['status'],'NO_PROMOTION')
