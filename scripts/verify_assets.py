"""Verify SHA-256 checksums in docs/LARGE_ASSETS_MANIFEST_2026-12-26.json.

By default, assets stored externally in GitHub Releases (absent from a fresh
git checkout) are skipped while every locally present asset is verified.
Pass --strict to fail if any asset is missing locally.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "LARGE_ASSETS_MANIFEST_2026-12-26.json"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_manifest(manifest_path=MANIFEST, root=ROOT, strict=False):
    data = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    errors = []
    verified = 0
    skipped = 0
    for entry in data["assets"]:
        p = Path(root) / entry["path"]
        if not p.is_file():
            if strict or not entry.get("download_url"):
                errors.append(f"MISSING: {entry['path']}")
            else:
                skipped += 1
            continue
        actual_size = p.stat().st_size
        if actual_size != entry["size_bytes"]:
            errors.append(
                f"SIZE MISMATCH: {entry['path']} (expected {entry['size_bytes']}, got {actual_size})"
            )
            continue
        actual_hash = sha256_file(p)
        if actual_hash != entry["sha256"]:
            errors.append(
                f"SHA256 MISMATCH: {entry['path']} (expected {entry['sha256']}, got {actual_hash})"
            )
            continue
        verified += 1
    return errors, verified, skipped


def main(argv=None):
    parser = argparse.ArgumentParser(description="Verify large assets against SHA-256 manifest.")
    parser.add_argument("--strict", action="store_true", help="Fail if any external asset is missing.")
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    args = parser.parse_args(argv)

    errors, verified, skipped = verify_manifest(args.manifest, strict=args.strict)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(f"OK: verified {verified} local asset(s); skipped {skipped} external release asset(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
