#!/usr/bin/env bash
set -euo pipefail

# NOTE: This script downloads the live cfr.tsv from Cologne.
# CORRECTIONS holds the historical 2014-2019 archive; active intake lives in
# https://github.com/sanskrit-lexicon/csl-corrections
# To avoid overwriting the 2019 snapshot unintentionally, pass --force.
if [[ "${1:-}" != "--force" ]]; then
  echo "Refusing to overwrite historical cfr.tsv without --force." >&2
  echo "Active intake lives in sanskrit-lexicon/csl-corrections." >&2
  exit 1
fi

PYTHON_BIN="${PYTHON_BIN:-python3}"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  PYTHON_BIN="python"
fi

echo "Retrieving cfr.tsv from Cologne..."
raw="$(mktemp)"
trap 'rm -f "$raw"' EXIT
curl -fsSL -o "$raw" "https://www.sanskrit-lexicon.uni-koeln.de/php/correction_response/cfr.tsv"
# The live file carries submitter emails; only the redacted copy may reach the tree.
"$PYTHON_BIN" "$(dirname "$0")/scripts/redact_cfr_pii.py" "$raw" --output cfr.tsv
echo "Done."
