"""Unit tests for Wave 3 modules: canonical transcoder, shims, fetch_assets, verify_assets."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import fetch_assets  # noqa: E402
import transcoder  # noqa: E402
import verify_assets  # noqa: E402


class TestWave3(unittest.TestCase):
    def test_canonical_transcoder_helpers(self):
        self.assertEqual(transcoder.to_unicode(r"\u0905"), "\u0905")
        self.assertEqual(transcoder.to_unicode("abc"), "abc")
        self.assertEqual(transcoder.transcoder_processString("rAma", "slp1", "slp1"), "rAma")
        self.assertEqual(
            transcoder.transcoder_processElements("<a>rAma</a>", "slp1", "slp1", "a"),
            "rAma",
        )

    def test_legacy_shim_loads_canonical_transcoder(self):
        shim_path = ROOT / "dictionaries" / "BEN" / "issue-287prep" / "transcoder.py"
        spec = importlib.util.spec_from_file_location("ben_shim", shim_path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.assertTrue(callable(mod.transcoder_processString))
        self.assertEqual(mod.to_unicode(r"\u0915"), "\u0915")

    def test_fetch_assets_rejects_disallowed_host(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "x.bin"
            with self.assertRaises(ValueError):
                fetch_assets.download_asset("http://evil.example/x.bin", dest, "0" * 64)
            with self.assertRaises(ValueError):
                fetch_assets.download_asset("https://evil.example/x.bin", dest, "0" * 64)

    def test_verify_assets_skips_missing_external_unless_strict(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "manifest.json"
            manifest.write_text(
                json.dumps(
                    {
                        "assets": [
                            {
                                "path": "external.bin",
                                "size_bytes": 11,
                                "sha256": hashlib.sha256(b"hello world").hexdigest(),
                                "download_url": "https://github.com/sanskrit-lexicon/CORRECTIONS/releases/download/t/external.bin",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            errs, verified, skipped = verify_assets.verify_manifest(manifest, root=root, strict=False)
            self.assertEqual(errs, [])
            self.assertEqual((verified, skipped), (0, 1))

            errs_strict, _, _ = verify_assets.verify_manifest(manifest, root=root, strict=True)
            self.assertEqual(len(errs_strict), 1)
            self.assertIn("MISSING", errs_strict[0])


if __name__ == "__main__":
    unittest.main()
