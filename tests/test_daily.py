"""Unit tests for daily/*.py helpers (stdlib unittest)."""
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "daily"))

import dailydown  # noqa: E402
import download_cfr_ymd  # noqa: E402
import download_only_cfr_ymd  # noqa: E402
import upload_github_issue1  # noqa: E402


class TestDailyScripts(unittest.TestCase):
    def test_check_ymd(self):
        for mod in (dailydown, download_cfr_ymd, download_only_cfr_ymd):
            self.assertTrue(mod.check_ymd("20260125"))
            self.assertFalse(mod.check_ymd("20261345"))
            self.assertFalse(mod.check_ymd("../etc/passwd"))

    def test_build_cfr_url_https_allowlist(self):
        for mod in (dailydown, download_cfr_ymd, download_only_cfr_ymd):
            url = mod.build_cfr_url("20260125")
            self.assertEqual(
                url,
                "https://www.sanskrit-lexicon.uni-koeln.de/scans/csl-corrections/app/correction_response/cfr-20260125.tsv",
            )
            with self.assertRaises(ValueError):
                mod.build_cfr_url("2026-01-25")

    def test_partition_handles_known_unknown_and_short_lines(self):
        lines = [
            "d\tMW\t1\th\to\tn\tc\tu",
            "d\tUNKNOWN\t1\th\to\tn\tc\tu",
            "malformed",
        ]
        good, bad = dailydown.partition(lines)
        self.assertEqual(good, ["MW"])
        self.assertEqual(bad, ["UNKNOWN", ""])

    def test_read_pending_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            tsv = Path(tmp) / "cfr.tsv"
            last = Path(tmp) / "last.txt"
            tsv.write_text(
                "\n".join(
                    [
                        "01/01/2026 00:00:00\tMW\t1\ta\to1\tn1\tTypo\tuser:Corrected",
                        "01/02/2026 00:00:00\tAP\t2\tb\to2\tn2\tscan\tuser",
                        "01/03/2026 00:00:00\tPW\t3\tc\to3\tn3\tTypo\tuser:Done",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            last.write_text("1", encoding="utf-8")

            pending_lines, result = upload_github_issue1.read_pending_entries(
                str(tsv), str(last)
            )
            self.assertEqual(len(pending_lines), 1)
            self.assertEqual(result[0]["title"], "ap:2")
            self.assertIn("old:\to2", result[0]["body"])

    def test_create_issue_requires_token(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(RuntimeError):
                upload_github_issue1.create_issue({"title": "t", "body": "b"})


if __name__ == "__main__":
    unittest.main()
