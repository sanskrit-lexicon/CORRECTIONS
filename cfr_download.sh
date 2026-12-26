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

echo "Retrieving cfr.tsv from Cologne..."
curl -fsSL -o cfr.tsv "https://www.sanskrit-lexicon.uni-koeln.de/php/correction_response/cfr.tsv"
echo "Done."
