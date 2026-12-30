import unittest

from ask_anchor.answer_policy import Evidence as E, citations_valid, decide

NEW, OLD = "2026-27 v1.0", "2025-26 v1.2"


class PolicyTest(unittest.TestCase):
    def test_no_evidence_abstains(self):
        self.assertEqual(decide([]), ("abstain", []))
        self.assertEqual(decide([E("T-1", NEW, False)]), ("abstain", []))

    def test_unknown_version_abstains(self):
        self.assertEqual(decide([E("T-1", "draft", True)]), ("abstain", []))

    def test_current_conflict_is_shown(self):
        got = decide([E("T-1", NEW, True, "labs", "2"), E("T-2", NEW, True, "labs", "3")])
        self.assertEqual(got, ("conflict", ["T-1", "T-2"]))

    def test_newest_version_wins(self):
        got = decide([E("T-old", OLD, True, "labs", "3"), E("T-new", NEW, True, "labs", "2")])
        self.assertEqual(got, ("answer", ["T-new"]))

    def test_citations(self):
        self.assertTrue(citations_valid(["T-1"], ["T-1", "T-2"]))
        self.assertFalse(citations_valid([], ["T-1"]))
        self.assertFalse(citations_valid(["T-9"], ["T-1"]))


if __name__ == "__main__":
    unittest.main()
