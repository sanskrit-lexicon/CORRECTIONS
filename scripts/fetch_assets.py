"""Download and SHA-256-verify large archived assets from GitHub Releases.

Assets moved out of git HEAD in Wave 3 are listed in
docs/LARGE_ASSETS_MANIFEST_2026-12-26.json with their exact release URLs and
SHA-256 checksums.

Usage:
    python3 scripts/fetch_assets.py             # download all missing/mismatched assets
    python3 scripts/fetch_assets.py sanhw1.txt  # download matching path/name only
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import urllib.parse

import requests

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "LARGE_ASSETS_MANIFEST_2026-12-26.json"
ALLOWED_HOSTS = {"github.com", "objects.githubusercontent.com"}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def download_asset(url, dest, expected_sha256):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.netloc not in ALLOWED_HOSTS:
        raise ValueError(f"Disallowed asset URL: {url}")

    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    with requests.get(url, stream=True, timeout=60, allow_redirects=True) as resp:
        resp.raise_for_status()
        with open(tmp, "wb") as f:
            for chunk in resp.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    f.write(chunk)

    actual = sha256_file(tmp)
    if actual != expected_sha256:
        tmp.unlink(missing_ok=True)
        raise ValueError(f"SHA-256 mismatch for {dest}: expected {expected_sha256}, got {actual}")
    tmp.replace(dest)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Fetch archived large assets from GitHub Releases.")
    parser.add_argument("filters", nargs="*", help="Optional substring filter(s) on asset path.")
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    args = parser.parse_args(argv)

    data = json.loads(args.manifest.read_text(encoding="utf-8"))
    fetched = 0
    skipped = 0
    for entry in data["assets"]:
        rel = entry["path"]
        if args.filters and not any(flt in rel for flt in args.filters):
            continue
        url = entry.get("download_url")
        if not url:
            print(f"SKIP (no download_url): {rel}", file=sys.stderr)
            continue
        dest = ROOT / rel
        if dest.is_file() and dest.stat().st_size == entry["size_bytes"] and sha256_file(dest) == entry["sha256"]:
            skipped += 1
            continue
        print(f"Fetching {rel} ({entry['size_mb']} MB)...")
        download_asset(url, dest, entry["sha256"])
        fetched += 1
    print(f"Done: fetched={fetched}, already_valid={skipped}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
