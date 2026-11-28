import unittest

from retrieve import DOCUMENTS, retrieve


class RetrievalTest(unittest.TestCase):
    def test_known_top_results(self):
        for query, source in [("HTTP status", "api-errors.md"), ("rollback keyboard", "release-checks.md"),
                              ("duplicate timestamp", "data-quality.md")]:
            with self.subTest(query=query):
                result = retrieve(query, limit=1)[0]
                self.assertEqual(result["source"], source)
                self.assertEqual(result["score"], 2)

    def test_irrelevant_query_abstains(self):
        self.assertEqual(retrieve("astronomy"), [])
        self.assertEqual(retrieve("the and of"), [])

    def test_rank_ties_have_stable_order(self):
        output = retrieve("and record")
        self.assertEqual([item["source"] for item in output], ["api-errors.md", "release-checks.md"])

    def test_results_only_identify_bundled_sources(self):
        self.assertTrue(all(item["source"] in DOCUMENTS for item in retrieve("status event release")))

    def test_rejects_out_of_range_inputs(self):
        for query, limit in [("status", 0), ("status", 4), ("x" * 161, 1)]:
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                retrieve(query, limit)


if __name__ == "__main__":
    unittest.main()
