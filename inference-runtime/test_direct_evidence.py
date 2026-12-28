"""Offline re-scoring of recorded synthetic direct-CUDA outputs, not live generation."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent

class DirectEvidenceTest(unittest.TestCase):
    def test_recorded_evaluation(self):
        fixtures = json.loads((ROOT / 'fixtures.json').read_text())['fixtures']
        expected = {f['id']: f for f in fixtures}
        receipt = json.loads((ROOT / 'direct-eval-evidence.json').read_text())
        self.assertTrue(receipt['synthetic_only'])
        self.assertEqual(receipt['gate']['status'], 'NO_PROMOTION')
        for mode in receipt['modes']:
            rows = mode['responses']
            self.assertEqual([r['task'] for r in rows], list(expected)[:8])
            all_checks = []
            for row in rows:
                f = expected[row['task']]
                checks = {key: row['parsed'][key] == val for key, val in f['expected'].items()}
                self.assertEqual(row['checks'], checks)
                self.assertEqual(row['critical_pass'], all(checks[k] for k in f['critical']))
                all_checks.append(checks)
            self.assertEqual(sum(sum(c.values()) for c in all_checks), 30)
            self.assertEqual(sum(all(c.values()) for c in all_checks), 7)
            self.assertAlmostEqual(sum(r['eval_count'] for r in rows) / mode['raw_makespan_seconds'], mode['aggregate_tokens_second_raw'], places=2)
            self.assertTrue(mode['teardown_verified'])
        self.assertGreater(receipt['modes'][1]['correct_tasks_per_minute_observed'] / receipt['modes'][0]['correct_tasks_per_minute_observed'], 1.8)

if __name__ == '__main__':
    unittest.main()
