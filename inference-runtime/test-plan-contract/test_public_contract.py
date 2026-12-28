"""Exercise public typed contracts and re-score recorded model selections offline."""
import json
from pathlib import Path
import unittest
import contract
import structured

ROOT = Path(__file__).resolve().parent
class Tests(unittest.TestCase):
    def test_recorded_development(self):
        cases = {x['id']: x for x in contract.TASKS}
        data = json.loads((ROOT / 'development-evidence.json').read_text())
        self.assertFalse(data['gate']['production_promotion'])
        for mode in data['modes']:
            self.assertEqual(len(mode['responses']), 8)
            for r in mode['responses']:
                actual = contract.assess(cases[r['task']], {'selection': r['model_selection']})
                self.assertTrue(actual['semantic_correct'])
                self.assertEqual(actual['advice'], r['advice'])
                self.assertTrue(actual['advice']['semantic_review_required'])
                self.assertFalse(actual['advice']['executed'])
    def test_separate_namespaces(self):
        with self.assertRaises(contract.ContractError):
            contract.assemble(contract.TASKS[0], {'selection':'E2'})
        self.assertFalse(contract.assess(contract.TASKS[0], {'selection':'T-22'})['semantic_correct'])
    def test_structured_independent(self):
        cases = {x['id']:x for x in json.loads((ROOT/'heldout-input.json').read_text())['cases']}
        expected = json.loads((ROOT/'heldout-expected.json').read_text())
        for key, value in expected['expected'].items():
            self.assertTrue(structured.verify(cases[key], value))
        for row in expected['invalid_outputs']:
            self.assertFalse(structured.verify(cases[row['case']],row['output']))
if __name__ == '__main__': unittest.main()
