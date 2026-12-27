"""Unit tests for the Wave 5 email guard."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_repo_hygiene  # noqa: E402


class TestWave5EmailGuard(unittest.TestCase):
    def _run(self, rel_path, content):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "cfr.tsv").write_text("header\n", encoding="utf-8")
            target = root / rel_path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            errors = []
            with mock.patch.object(check_repo_hygiene, "ROOT", root):
                check_repo_hygiene.check_cfr_tsv_no_emails(errors)
            return errors

    def test_flags_email_in_any_file_type(self):
        for rel in (
            "daily/done/cfr-20250101.tsv",
            "dictionaries/MW/notes.md",
            "dictionaries/MW/list.org",
            "dictionaries/MW/tool.pyc",
        ):
            errors = self._run(rel, "status = someone@example.org\n")
            self.assertEqual(len(errors), 1, rel)

    def test_accepts_redacted_token_and_skips_pycache(self):
        self.assertEqual(self._run("dictionaries/MW/a.txt", "user=redacted-0123abcd\n"), [])
        self.assertEqual(self._run("dictionaries/MW/__pycache__/a.pyc", "someone@example.org"), [])


if __name__ == "__main__":
    unittest.main()
