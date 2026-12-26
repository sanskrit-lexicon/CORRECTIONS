#!/usr/bin/env bash
set -euo pipefail

# NOTE: Production headword lists live in https://github.com/sanskrit-lexicon/hwnorm1
# See sanhw1/TRIAGE_sanhw1_generation_reconciliation_24-12-2026.md before overwriting
# the 2019 historical snapshots in this repository.
if [[ "${1:-}" != "--force" ]]; then
  echo "Refusing to overwrite 2019 sanhw1/sanhw2 snapshots without --force." >&2
  echo "Production headwords live in sanskrit-lexicon/hwnorm1." >&2
  exit 1
fi

tmpdir="$(mktemp -d)"
trap 'rm -rf "$tmpdir"' EXIT

echo "Downloading sanhw12.zip from Cologne..."
curl -fsSL -o "$tmpdir/sanhw12.zip" "https://www.sanskrit-lexicon.uni-koeln.de/scans/awork/sanhw1/sanhw12.zip"
echo "Extracting sanhw12.zip..."
unzip -qo "$tmpdir/sanhw12.zip" -d "$tmpdir"
mv "$tmpdir/sanhw1.txt" sanhw1/sanhw1.txt
mv "$tmpdir/sanhw2.txt" sanhw2/sanhw2.txt
echo "redo_sanhw12.sh finished."
