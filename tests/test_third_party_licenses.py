"""Keep THIRD_PARTY_LICENSES.md in step with the tree."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
DOC = (ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8")
BLOB = "https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/"
ROW_PATHS = re.findall(r"^\| `([^`]+)` \|", DOC, re.MULTILINE)


class TestThirdPartyLicenses(unittest.TestCase):
    def test_listed_paths_exist(self):
        self.assertTrue(ROW_PATHS)
        self.assertEqual([], [p for p in ROW_PATHS if not (ROOT / p).exists()])

    def test_links_into_this_repo_resolve(self):
        links = re.findall(r"\]\(" + re.escape(BLOB) + r"([^)#]+)\)", DOC)
        self.assertTrue(links)
        self.assertEqual([], [p for p in links if not (ROOT / unquote(p)).exists()])

    def test_every_bundled_copying_file_is_listed(self):
        bundled = sorted(
            p.relative_to(ROOT).as_posix() for p in ROOT.rglob("COPYING*")
        )
        self.assertTrue(bundled)
        self.assertEqual([], [p for p in bundled if p not in ROW_PATHS])


if __name__ == "__main__":
    unittest.main()
