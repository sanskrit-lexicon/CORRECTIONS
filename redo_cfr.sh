#!/usr/bin/env bash
set -euo pipefail

# NOTE: CORRECTIONS holds the historical 2014-2019 archive; active intake lives in
# https://github.com/sanskrit-lexicon/csl-corrections
# Pass --force if you intentionally want to refresh the local snapshot.
if [[ "${1:-}" != "--force" ]]; then
  echo "Refusing to overwrite historical cfr.tsv / correctionform.txt without --force." >&2
  echo "Active intake lives in sanskrit-lexicon/csl-corrections." >&2
  exit 1
fi

PYTHON_BIN="${PYTHON_BIN:-python3}"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  PYTHON_BIN="python"
fi

echo "Downloading new cfr.tsv from Cologne..."
curl -fsSL -o cfr.tsv "https://www.sanskrit-lexicon.uni-koeln.de/php/correction_response/cfr.tsv"
echo "Regenerating correctionform.txt..."
"$PYTHON_BIN" cfr_adj.py cfr.tsv correctionform.txt
echo "redo_cfr.sh finished."
