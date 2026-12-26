"""Stdlib repository hygiene checks for maintained files in CORRECTIONS."""
from pathlib import Path
import py_compile
import re
import sys

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "CLAUDE.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "LICENSE",
    "SECURITY.md",
    "DATA_DICTIONARY.md",
    "CITATION.cff",
    "docs/ROADMAP_2027_2031.md",
    "docs/ISSUE_TRIAGE_AUDIT_2026-12-26.md",
]

MAINTAINED_PY_GLOBS = [
    "cfr_adj.py",
    "daily/*.py",
    "scripts/*.py",
    "tests/*.py",
]

HTTPS_DAILY_SCRIPTS = [
    "daily/dailydown.py",
    "daily/download_cfr_ymd.py",
    "daily/download_only_cfr_ymd.py",
]


def check_required_files(errors):
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")


def check_maintained_python_compiles(errors):
    seen = set()
    for pattern in MAINTAINED_PY_GLOBS:
        for path in sorted(ROOT.glob(pattern)):
            if path in seen:
                continue
            seen.add(path)
            try:
                py_compile.compile(str(path), doraise=True)
            except py_compile.PyCompileError as exc:
                errors.append(f"Syntax error in {path.relative_to(ROOT)}: {exc}")


def check_gitignore_portable(errors):
    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for idx, line in enumerate(gitignore.splitlines(), start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if re.match(r"^[A-Za-z]:[\\/]", stripped):
            errors.append(f".gitignore:{idx}: Windows absolute path: {stripped}")
        if "\\" in stripped:
            errors.append(f".gitignore:{idx}: Backslash path separator: {stripped}")


def check_https_daily_scripts(errors):
    for rel in HTTPS_DAILY_SCRIPTS:
        text = (ROOT / rel).read_text(encoding="utf-8")
        if "http://" in text:
            errors.append(f"{rel}: contains plain http:// URL")
        if "https://www.sanskrit-lexicon.uni-koeln.de" not in text and "ALLOWED_HOST" not in text:
            errors.append(f"{rel}: missing HTTPS host allow-list")


def check_known_dicts_covers_folders(errors):
    sys.path.insert(0, str(ROOT))
    import cfr_adj  # noqa: PLC0415

    dict_dirs = {
        p.name.upper()
        for p in (ROOT / "dictionaries").iterdir()
        if p.is_dir()
    }
    missing = sorted(dict_dirs - set(cfr_adj.KNOWN_DICTS))
    if missing:
        errors.append(f"cfr_adj.KNOWN_DICTS missing directories/: {missing}")


def main():
    errors = []
    check_required_files(errors)
    check_maintained_python_compiles(errors)
    check_gitignore_portable(errors)
    check_https_daily_scripts(errors)
    check_known_dicts_covers_folders(errors)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print("OK: all repository hygiene checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
