"""Unit tests for the Wave 5 email guard."""
import os
from pathlib import Path
import shutil
import subprocess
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


@unittest.skipIf(os.name == "nt", "needs a POSIX shell")
class TestWave5DownloadRedacts(unittest.TestCase):
    def test_download_scripts_never_write_raw_emails(self):
        row = "\t".join(["d", "MW", "1", "hw", "old", "new", "c", "someone@example.org:Corrected"])
        cases = [(n, h) for n in ("redo_cfr.sh", "cfr_download.sh") for h in ("header\\n", "")]
        for name, header in cases:
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                shutil.copytree(ROOT / "scripts", root / "scripts")
                shutil.copy(ROOT / name, root / name)
                (root / "cfr_adj.py").write_text("", encoding="utf-8")
                stub = root / "curl"
                stub.write_text("#!/bin/sh\nprintf '" + header + "%s\\n' '" + row + "' > \"$3\"\n", encoding="utf-8")
                stub.chmod(0o755)
                env = dict(os.environ, PATH=f"{root}{os.pathsep}{os.environ['PATH']}")
                subprocess.run(["bash", name, "--force"], cwd=root, env=env, check=True, capture_output=True)
                out = (root / "cfr.tsv").read_text(encoding="utf-8")
                self.assertNotIn("someone@example.org", out, name)
                self.assertIn("redacted-", out, name)


if __name__ == "__main__":
    unittest.main()
