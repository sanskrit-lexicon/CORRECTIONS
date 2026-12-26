# -*- coding: utf-8 -*-
"""Find abnormal English headwords using a JSON trigram reference set.

Original author: Dr. Dhaval Patel (2016-10-06, 2017-11-15).
Dec 26, 2026: Ported to Python 3 and replaced pickle deserialization with JSON
(en_trigrams.json) to eliminate CWE-502 / Semgrep avoid-pickle findings.

Usage:
    python3 abnormEnglish.py <dictname>
"""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
TRIGRAM_JSON = HERE / "en_trigrams.json"


def re_headword(dictname):
    if dictname == "ae":
        return r"^<P>{@([A-Za-z]+)[,.]@}"
    return None


def char_trigrams(word):
    """Return unpadded 3-gram set matching en_trigrams.json (from NGram()._split)."""
    lowered = word.lower()
    if len(lowered) < 3:
        return set()
    return {lowered[i : i + 3] for i in range(len(lowered) - 2)}


def load_trigrams(path=TRIGRAM_JSON):
    with open(path, "r", encoding="utf-8") as f:
        return set(json.load(f))


def find_outliers(words, known_trigrams):
    outliers = []
    for raw in words:
        word = raw.strip().lower()
        if not word:
            continue
        diff = char_trigrams(word) - known_trigrams
        if diff:
            outliers.append((word, sorted(diff)))
    return outliers


def main(argv):
    if len(argv) != 2:
        print("Usage: python3 abnormEnglish.py <dictname>", file=sys.stderr)
        return 2
    dictname = argv[1].lower()
    abnorm_path = HERE / f"{dictname}_abnorm.txt"
    if not abnorm_path.is_file():
        print(f"Missing input file: {abnorm_path}", file=sys.stderr)
        return 1
    known_trigrams = load_trigrams()
    print(len(known_trigrams))
    with open(abnorm_path, "r", encoding="utf-8") as f:
        words = f.readlines()
    for word, diff in find_outliers(words, known_trigrams):
        print(word, set(diff))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
