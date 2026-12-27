"""Unit tests for Wave 4 bughunt fixes and doc-link hygiene guard."""
from datetime import datetime, timedelta
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "daily"))
sys.path.insert(0, str(ROOT / "scripts"))

import cfr_adj1  # noqa: E402
import check_repo_hygiene  # noqa: E402
import dailydown  # noqa: E402
import download_cfr_ymd  # noqa: E402
import download_only_cfr_ymd  # noqa: E402
import upload_github_issue1  # noqa: E402


def _load_stripold(rel_path):
    text = (ROOT / rel_path).read_text(encoding="utf-8")
    m = re.search(r"(def stripold\(text\):(?:\n\t.*)+)", text)
    if not m:
        raise AssertionError(f"stripold() not found in {rel_path}")
    ns = {}
    exec(m.group(1), ns)
    return ns["stripold"]


class TestWave4CfrAdj1(unittest.TestCase):
    def test_sorts_by_sorttime_and_handles_header_and_pending_count(self):
        rows = [
            "Timestamp\tWhich Dictionary?\tL\thw\told\tnew\tcomment\temail",
            "05/30/2025 12:00:00\tmw\t2\tb\to2\tn2\tTypo\tu2",
            "05/29/2025 08:00:00\tapes\t1\ta\to1\tn1\tTypo\tu1:Corrected",
            "not-enough-fields",
        ]
        with tempfile.TemporaryDirectory() as tmp:
            fin = Path(tmp) / "cfr.tsv"
            fout = Path(tmp) / "cfr.txt"
            fin.write_text("\n".join(rows) + "\n", encoding="utf-8")

            npending = cfr_adj1.adjust(str(fin), str(fout))
            text = fout.read_text(encoding="utf-8")

            self.assertEqual(npending, 1)
            self.assertNotIn("BAD INPUT: Timestamp", text)
            self.assertIn("dict=AE", text)
            self.assertIn("dict=MW", text)
            # Chronological order: 05/29 (AE) precedes 05/30 (MW), BAD INPUT at end.
            self.assertLess(text.index("dict=AE"), text.index("dict=MW"))
            self.assertLess(text.index("dict=MW"), text.index("BAD INPUT: not-enough-fields"))

    def test_headerless_daily_file_keeps_first_row(self):
        rows = [
            "05/29/2025 08:44:12\tSHS\t4158\tavyalīka\tvyalīka alse.\tvyalīka false.\tTypo\tuser",
            "05/29/2025 14:47:23\tAP\t5832\taśeṣa\told\tnew\tTypo\tuser:Corrected",
        ]
        with tempfile.TemporaryDirectory() as tmp:
            fin = Path(tmp) / "cfr-20250529.tsv"
            fout = Path(tmp) / "cfr_20250529.txt"
            fin.write_text("\n".join(rows) + "\n", encoding="utf-8")

            npending = cfr_adj1.adjust(str(fin), str(fout))
            text = fout.read_text(encoding="utf-8")

            self.assertEqual(npending, 1)
            self.assertIn("dict=SHS", text)
            self.assertIn("dict=AP", text)


class TestWave4DailyHelpers(unittest.TestCase):
    def test_dead_read_lines_removed(self):
        for mod in (dailydown, download_cfr_ymd, download_only_cfr_ymd, upload_github_issue1):
            self.assertFalse(hasattr(mod, "read_lines"), f"{mod.__name__} still defines read_lines")

    def test_dailydown_rejects_future_date_allows_today(self):
        tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y%m%d")
        rc = dailydown.main(["dailydown.py", tomorrow])
        self.assertEqual(rc, 1)

        today = datetime.now().strftime("%Y%m%d")
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch("os.getcwd", return_value=tmp), mock.patch.object(
                dailydown, "fetch_cfr_lines", return_value=[]
            ), mock.patch.object(dailydown, "write_lines"), mock.patch.object(
                dailydown.cfr_adj1, "adjust", return_value=0
            ):
                self.assertEqual(dailydown.main(["dailydown.py", today]), 0)

    def test_upload_read_pending_entries_skips_header_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            tsv = Path(tmp) / "cfr.tsv"
            last = Path(tmp) / "last.txt"
            tsv.write_text(
                "\n".join(
                    [
                        "\tWhich Dictionary?\tL\thw\told\tnew\tcomment\temail",
                        "01/02/2026 00:00:00\tAP\t2\tb\to2\tn2\tscan\tuser",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            last.write_text("0", encoding="utf-8")

            pending_lines, result = upload_github_issue1.read_pending_entries(str(tsv), str(last))
            self.assertEqual(len(pending_lines), 1)
            self.assertEqual(result[0]["title"], "ap:2")

    def test_upload_cfr_skips_duplicate_issue(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "cfr_20250529.txt"
            f.write_text("sample", encoding="utf-8")

            with mock.patch.object(
                upload_github_issue1, "issue_exists", return_value=True
            ), mock.patch.object(upload_github_issue1, "create_issue") as mock_create:
                status = upload_github_issue1.upload_cfr(str(f))
                self.assertEqual(status, 200)
                mock_create.assert_not_called()

            with mock.patch.object(
                upload_github_issue1, "issue_exists", return_value=True
            ), mock.patch.object(upload_github_issue1, "create_issue", return_value=201) as mock_create:
                status = upload_github_issue1.upload_cfr(str(f), skip_if_exists=False)
                self.assertEqual(status, 201)
                mock_create.assert_called_once()

    def test_issue_exists_checks_exact_title(self):
        fake_resp = mock.Mock()
        fake_resp.json.return_value = {
            "items": [{"title": "cfr_20250529.txt.bak"}, {"title": "cfr_20250529.txt"}]
        }
        fake_resp.raise_for_status.return_value = None
        with mock.patch.object(upload_github_issue1.requests, "get", return_value=fake_resp):
            self.assertTrue(upload_github_issue1.issue_exists("cfr_20250529.txt", token="tok"))
            self.assertFalse(upload_github_issue1.issue_exists("cfr_20250530.txt", token="tok"))


class TestWave4NochangeStripold(unittest.TestCase):
    def test_stripold_preserves_leading_o_l_d_chars(self):
        for rel in ("nochange/dictdatafetcher.py", "nochange/nochangegenerator.py"):
            stripold = _load_stripold(rel)
            self.assertEqual(stripold("old = or plāvayati"), "or plāvayati")
            self.assertEqual(stripold("old = dakṣimataḥpuraḥ,"), "dakṣimataḥpuraḥ,")
            self.assertEqual(stripold("old = lead"), "lead")
            self.assertEqual(stripold("old = =eq"), "=eq")
            self.assertEqual(stripold("other"), "other")


class TestWave4CoreDocLinks(unittest.TestCase):
    def test_core_doc_links_clean(self):
        errors = []
        check_repo_hygiene.check_core_doc_links(errors)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
