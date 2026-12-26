"""Unit tests for Wave 2 modules: abnormEnglish, redact_cfr_pii, verify_assets."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "english"))
sys.path.insert(0, str(ROOT / "scripts"))

import abnormEnglish  # noqa: E402
import redact_cfr_pii  # noqa: E402
import verify_assets  # noqa: E402


class TestWave2(unittest.TestCase):
    def test_en_trigrams_json_loads_and_detects_outliers(self):
        trigrams = abnormEnglish.load_trigrams()
        self.assertIsInstance(trigrams, set)
        self.assertEqual(len(trigrams), 6610)
        outliers = abnormEnglish.find_outliers(["the", "qzxzq"], trigrams)
        outlier_words = [w for w, _ in outliers]
        self.assertIn("qzxzq", outlier_words)
        self.assertNotIn("the", outlier_words)

    def test_redact_col8_preserves_status_and_strips_email(self):
        new_val, count = redact_pii_call("alice@example.org: Corrected 09/11/2017")
        self.assertEqual(count, 1)
        self.assertNotIn("alice@example.org", new_val)
        self.assertTrue(new_val.endswith(": Corrected 09/11/2017"))
        self.assertIn("redacted-", new_val)
        self.assertNotIn("@", new_val)

    def test_redact_col8_handles_pending_and_no_email(self):
        new_val, count = redact_pii_call("bob")
        self.assertEqual(count, 0)
        self.assertEqual(new_val, "bob")

        new_val2, count2 = redact_pii_call("bob@example.org")
        self.assertEqual(count2, 1)
        self.assertNotIn("bob@example.org", new_val2)
        self.assertNotIn(":", new_val2)

    def test_redact_lines_keeps_header_and_refuses_inplace(self):
        rows = [
            "\tDict\tL\thw\told\tnew\tcomment\temail",
            "01/01/2016 00:00:00\tMW\t1\ta\to\tn\tTypo\talice@example.org:Corrected",
        ]
        out, n_rows, n_rep = redact_cfr_pii.redact_lines(rows)
        self.assertEqual(out[0], rows[0])
        self.assertEqual(n_rows, 1)
        self.assertEqual(n_rep, 1)
        self.assertNotIn("alice@example.org", out[1])

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "cfr.tsv"
            p.write_text("\n".join(rows) + "\n", encoding="utf-8")
            rc = redact_cfr_pii.main([str(p), "--output", str(p)])
            self.assertEqual(rc, 2)

    def test_verify_assets_manifest_and_detects_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            asset = root / "sample.bin"
            asset.write_bytes(b"hello world")
            import hashlib

            digest = hashlib.sha256(b"hello world").hexdigest()
            manifest = root / "manifest.json"
            manifest.write_text(
                json.dumps(
                    {
                        "assets": [
                            {
                                "path": "sample.bin",
                                "size_bytes": len(b"hello world"),
                                "sha256": digest,
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            errs, verified, skipped = verify_assets.verify_manifest(manifest, root=root)
            self.assertEqual(errs, [])
            self.assertEqual((verified, skipped), (1, 0))

            asset.write_bytes(b"tampered!!!")
            errs2, _, _ = verify_assets.verify_manifest(manifest, root=root)
            self.assertEqual(len(errs2), 1)
            self.assertIn("SHA256 MISMATCH", errs2[0])


def redact_pii_call(val):
    return redact_cfr_pii.redact_col8(val)


if __name__ == "__main__":
    unittest.main()
