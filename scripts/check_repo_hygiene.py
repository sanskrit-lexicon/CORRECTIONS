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
    "pyproject.toml",
    "docs/ROADMAP_2027_2031.md",
    "docs/ISSUE_TRIAGE_AUDIT_2026-12-26.md",
    "docs/BATCH_ISSUE_VERIFICATION_2026-12-27.md",
    "docs/CASE_24441_AND_BUG_ISSUES_VERIFY_2026-12-26.md",
    "docs/BENCHMARK_SCHEMA_V0.md",
    "docs/LARGE_ASSETS_MANIFEST_2026-12-26.json",
    "english/en_trigrams.json",
]

MAINTAINED_PY_GLOBS = [
    "cfr_adj.py",
    "daily/*.py",
    "english/abnormEnglish.py",
    "english_error/find_english_errors.py",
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
        if "urllib.request.urlopen" in text:
            errors.append(f"{rel}: uses urllib.request.urlopen instead of requests.get")
        if "ALLOWED_HOST" not in text:
            errors.append(f"{rel}: missing HTTPS host allow-list")


def check_no_pickle_in_english(errors):
    text = (ROOT / "english" / "abnormEnglish.py").read_text(encoding="utf-8")
    if "import pickle" in text or "pickle.load" in text:
        errors.append("english/abnormEnglish.py: still uses pickle")


def check_defusedxml_in_english_error(errors):
    text = (ROOT / "english_error" / "find_english_errors.py").read_text(encoding="utf-8")
    if "xml.etree.ElementTree" in text or "defusedxml.ElementTree" not in text:
        errors.append("english_error/find_english_errors.py: must use defusedxml.ElementTree")


def check_no_stdlib_xml_in_transcoders(errors):
    for p in sorted(ROOT.rglob("transcoder.py")):
        text = p.read_text(encoding="utf-8")
        if "xml.etree.ElementTree" in text:
            errors.append(f"{p.relative_to(ROOT)}: must not import xml.etree.ElementTree")


def check_cfr_tsv_no_emails(errors):
    email_re = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
    lines = (ROOT / "cfr.tsv").read_text(encoding="utf-8").splitlines()[1:]
    hits = sum(1 for line in lines if len(line.split("\t")) >= 8 and email_re.search(line.split("\t")[7]))
    if hits:
        errors.append(f"cfr.tsv: found {hits} unredacted email(s) in column 8")

    # Guard every file under daily/done/ and dictionaries/ against PII regression (Wave 5, @DECIDE-1b).
    for sub in ("daily/done", "dictionaries"):
        base = ROOT / sub
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*")):
            # __pycache__ is local, git-ignored interpreter output.
            if not p.is_file() or "__pycache__" in p.parts:
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
            count = len(email_re.findall(text))
            if count:
                errors.append(f"{p.relative_to(ROOT)}: found {count} unredacted email(s)")


def check_core_doc_links(errors):
    link_re = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")
    docs = [
        "README.md",
        "CLAUDE.md",
        "CONTRIBUTING.md",
        "DATA_DICTIONARY.md",
        "docs/ROADMAP_2027_2031.md",
        "docs/ISSUE_TRIAGE_AUDIT_2026-12-26.md",
        "docs/BATCH_ISSUE_VERIFICATION_2026-12-27.md",
        "docs/CASE_24441_AND_BUG_ISSUES_VERIFY_2026-12-26.md",
        "docs/BENCHMARK_SCHEMA_V0.md",
    ]
    for rel in docs:
        doc_path = ROOT / rel
        if not doc_path.is_file():
            continue
        text = doc_path.read_text(encoding="utf-8")
        for m in link_re.finditer(text):
            target = m.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (doc_path.parent / target.replace("%20", " ")).resolve()
            if not resolved.exists():
                errors.append(f"{rel}: broken relative link -> {target}")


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
    check_no_pickle_in_english(errors)
    check_defusedxml_in_english_error(errors)
    check_no_stdlib_xml_in_transcoders(errors)
    check_cfr_tsv_no_emails(errors)
    check_core_doc_links(errors)
    check_known_dicts_covers_folders(errors)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print("OK: all repository hygiene checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
