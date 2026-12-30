"""Privacy and approval boundary tests. All data here is synthetic."""
import csv
import hashlib
import tempfile
import unittest
from pathlib import Path

from ask_anchor.source_gate import check_context, load_approved, Passage

DOC = """---
doc_id: T-1
title: Test
published: 2026-09-15
version: 2026-27 v1.0
language: en
status: published
---

### [TST-01] Heading
{body}
"""


class GateTest(unittest.TestCase):
    def run_gate(self, body="A rule.", decision="yes", file="handbook/a.md",
                 tamper=False, extra=False):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "handbook").mkdir()
            data = DOC.format(body=body)
            (root / "handbook/a.md").write_bytes((data + ("x" if tamper else "")).encode())
            if extra:
                (root / "handbook/new.md").write_text("new")
            def table(name, rows):
                with open(root / name, "w", newline="") as fh:
                    w = csv.DictWriter(fh, rows[0].keys())
                    w.writeheader()
                    w.writerows(rows)
            table("corpus_manifest.csv", [dict(
                doc_id="T-1", file=file, title="Test", published_or_retrieved="2026-09-15",
                version="2026-27 v1.0", language="en",
                permission="test", status_declared="published",
                approved_for_index=decision)])
            table("approved_checksums.csv", [dict(file=file, sha256=hashlib.sha256(data.encode()).hexdigest())])
            table("passage_id_plan.csv", [dict(file=file, passage_id="TST-01")])
            passages, findings = load_approved(root, root)
            return len(passages), [f.reason for f in findings]

    def test_approved_file_is_loaded(self):
        self.assertEqual(self.run_gate(), (1, []))

    def test_excluded_file_is_skipped(self):
        self.assertEqual(self.run_gate(decision="no"), (0, []))

    def test_fails_closed(self):
        cases = [
            ({"decision": ""}, "unknown_approval_status"),
            ({"decision": "maybe"}, "unknown_approval_status"),
            ({"tamper": True}, "checksum_mismatch"),
            ({"file": "../a.md"}, "unexpected_path"),
            ({"file": "handbook/gone.md"}, "missing_file"),
            ({"body": "Mail ana.pop@student.northvale.example"}, "personal_data"),
            ({"body": "Student NV-25-0000"}, "personal_data"),
        ]
        for kwargs, reason in cases:
            with self.subTest(reason=reason, kwargs=kwargs):
                count, reasons = self.run_gate(**kwargs)
                self.assertEqual(count, 0)
                self.assertIn(reason, reasons)

    def test_unlisted_file_is_flagged(self):
        self.assertEqual(self.run_gate(extra=True), (1, ["not_in_manifest"]))

    def test_context_rejects_unapproved_passage(self):
        fake = Passage("X", "X", "", "", "", "", "", "", "made up")
        with self.assertRaises(PermissionError):
            check_context([fake], [])


if __name__ == "__main__":
    unittest.main()
