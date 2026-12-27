"""Unit tests for cfr_adj.py (stdlib unittest)."""
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import cfr_adj  # noqa: E402


class TestCFRAdj(unittest.TestCase):
    def test_pending_record_without_colon(self):
        line = "07/21/2019 10:15:00\tMW\t141468\tplu\toldval\tnewval\tTypo\talice@example.org"
        rec = cfr_adj.CFR(line, 2)
        self.assertEqual(rec.dict, "MW")
        self.assertEqual(rec.user, "alice@example.org")
        self.assertEqual(rec.useradj, "alice")
        self.assertEqual(rec.status, "")
        self.assertEqual(rec.sorttime, "20190721-101500-000002")

        out = cfr_adj.outputrec(rec, 0)
        self.assertIn("status = PENDING", out)
        # Default "Typo" comment is omitted by legacy convention.
        self.assertFalse(any(x.startswith("comment =") for x in out))

    def test_corrected_record_with_colon_and_comment(self):
        line = (
            "09/11/2017 08:00:05\tAPES\t12\thw\ta\tb\tscan error\t"
            "bob@example.org: Corrected 09/11/2017"
        )
        rec = cfr_adj.CFR(line, 5)
        self.assertEqual(rec.dict, "AE")
        self.assertEqual(rec.useradj, "bob")
        self.assertEqual(rec.status, " Corrected 09/11/2017")

        out = cfr_adj.outputrec(rec, 0)
        self.assertIn("comment = scan error", out)
        self.assertIn("status =  Corrected 09/11/2017", out)

    def test_pwg2013_alias(self):
        line = "01/02/2015 01:02:03\tPWG2013\t1\tk\to\tn\tTypo\tuser:Corrected"
        rec = cfr_adj.CFR(line, 3)
        self.assertEqual(rec.dict, "PWG")

    def test_lowercase_dict_code_normalized(self):
        # Bughunt HIGH-1 (27-12-2026): raw lowercase codes must reach the
        # uppercase per-dict outputs instead of silently vanishing.
        rec = cfr_adj.CFR(
            "01/09/2017 22:42:20\tmw\t 58998\tkzapA\ta\tb\tTypo\tejf: Corrected", 2
        )
        self.assertEqual(rec.dict, "MW")
        rec_ap = cfr_adj.CFR(
            "01/10/2017 22:42:20\tap\t9\thw\ta\tb\tTypo\tejf", 3
        )
        self.assertEqual(rec_ap.dict, "AP")
        rec_alias_lc = cfr_adj.CFR(
            "01/11/2017 22:42:20\tapes\t9\thw\ta\tb\tTypo\tejf", 4
        )
        self.assertEqual(rec_alias_lc.dict, "AE")

    def test_lowercase_dict_records_reach_per_dict_output(self):
        rows = [
            "\tDict\tL\thw\told\tnew\tcomment\temail",
            "01/01/2017 00:00:01\tmw\t1\ta\to1\tn1\tTypo\tu1",
            "02/01/2016 00:00:02\tMW\t2\tb\to2\tn2\tTypo\tu2",
        ]
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            fin = tpath / "in.tsv"
            fout = tpath / "out.txt"
            fin.write_text("\n".join(rows) + "\n", encoding="utf-8")

            cfr_adj.adjust(str(fin), str(fout), base_dir=str(tpath))

            mw_out = tpath / "dictionaries" / "MW" / f"MW_{fout.name}"
            self.assertTrue(mw_out.is_file())
            text = mw_out.read_text(encoding="utf-8")
            self.assertIn("2 correction records", text)

    def test_bad_field_count_raises(self):
        with self.assertRaises(ValueError):
            cfr_adj.CFR("only\tfour\tfields\there", 2)

    def test_bad_timestamp_on_data_row_raises(self):
        line = "not-a-date\tMW\t1\th\to\tn\tTypo\tu"
        with self.assertRaises(ValueError):
            cfr_adj.CFR(line, 2)

    def test_adjust_sorts_and_writes_per_dict(self):
        rows = [
            "\tDict\tL\thw\told\tnew\tcomment\temail",
            "01/01/2015 00:00:01\tMW\t1\ta\to1\tn1\tTypo\tu1:Corrected",
            "02/01/2016 00:00:02\tPGN\t2\tb\to2\tn2\tTypo\tu2",
        ]
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            fin = tpath / "in.tsv"
            fout = tpath / "out.txt"
            fin.write_text("\n".join(rows) + "\n", encoding="utf-8")

            cfr_adj.adjust(str(fin), str(fout), base_dir=str(tpath))

            all_text = fout.read_text(encoding="utf-8")
            self.assertIn("2 correction records, with 1 PENDING", all_text)
            # Newest record should appear before older record.
            self.assertLess(all_text.index("dict=PGN"), all_text.index("dict=MW"))
            mw_out = tpath / "dictionaries" / "MW" / f"MW_{fout.name}"
            pgn_out = tpath / "dictionaries" / "PGN" / f"PGN_{fout.name}"
            self.assertTrue(mw_out.is_file())
            self.assertTrue(pgn_out.is_file())
            self.assertIn("1 correction records, with 0 PENDING", mw_out.read_text(encoding="utf-8"))
            self.assertIn("1 correction records, with 1 PENDING", pgn_out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
