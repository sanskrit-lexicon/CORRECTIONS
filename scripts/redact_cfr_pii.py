"""Create a PII-redacted copy of cfr.tsv (dry-run by default).

Replaces email addresses in column 8 while preserving the user-status separator
(`:`) and all historical timestamps, dictionary codes, L-numbers, headwords,
old/new strings, and comments.

NEVER overwrites the input file in place.

Usage:
    python3 scripts/redact_cfr_pii.py cfr.tsv                  # dry-run report only
    python3 scripts/redact_cfr_pii.py cfr.tsv --output out.tsv # write redacted copy
"""
import argparse
import hashlib
from pathlib import Path
import re
import sys

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")


def redact_email_token(email):
    digest = hashlib.sha256(email.strip().lower().encode("utf-8")).hexdigest()[:8]
    return f"redacted-{digest}@redacted.invalid"


def redact_col8(value):
    """Redact email address(es) inside column 8 (both user and status suffix)."""
    if ":" in value:
        user, status = value.split(":", 1)
        has_colon = True
    else:
        user, status = value, ""
        has_colon = False

    new_user, count = EMAIL_RE.subn(lambda m: redact_email_token(m.group(0)), user)
    if count == 0 and "@" in user:
        # Fallback for malformed legacy '@' strings (never leak raw local@host).
        digest = hashlib.sha256(user.strip().lower().encode("utf-8")).hexdigest()[:8]
        new_user = f"redacted-{digest}"
        count = 1

    new_status = status
    if has_colon:
        new_status, s_count = EMAIL_RE.subn(lambda m: redact_email_token(m.group(0)), status)
        count += s_count
        return f"{new_user}:{new_status}", count
    return new_user, count


def redact_lines(lines):
    out = []
    rows_redacted = 0
    replacements = 0
    for idx, line in enumerate(lines):
        if idx == 0:
            out.append(line)
            continue
        parts = line.split("\t")
        if len(parts) < 8:
            out.append(line)
            continue
        new_col8, count = redact_col8(parts[7])
        if count > 0:
            rows_redacted += 1
            replacements += count
            parts[7] = new_col8
        out.append("\t".join(parts))
    return out, rows_redacted, replacements


def main(argv=None):
    parser = argparse.ArgumentParser(description="Create a PII-redacted copy of cfr.tsv.")
    parser.add_argument("input", type=Path, help="Path to source cfr.tsv")
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output path for redacted TSV (omit for dry-run).",
    )
    args = parser.parse_args(argv)

    if args.output is not None and args.output.resolve() == args.input.resolve():
        print("Refusing to overwrite input file in place.", file=sys.stderr)
        return 2

    lines = args.input.read_text(encoding="utf-8").splitlines()
    redacted, rows_redacted, replacements = redact_lines(lines)
    print(
        f"Scanned {max(0, len(lines) - 1)} data rows: "
        f"{rows_redacted} rows would be redacted ({replacements} replacement(s))."
    )
    if args.output is None:
        print("Dry run only; pass --output <path> to write the redacted file.")
        return 0

    args.output.write_text("\n".join(redacted) + "\n", encoding="utf-8")
    print(f"Wrote redacted copy to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
