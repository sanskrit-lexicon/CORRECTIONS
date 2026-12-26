"""Verify SHA-256 checksums in docs/LARGE_ASSETS_MANIFEST_2026-12-26.json."""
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


def verify_manifest(manifest_path=MANIFEST, root=ROOT):
    data = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    errors = []
    for entry in data["assets"]:
        p = Path(root) / entry["path"]
        if not p.is_file():
            errors.append(f"MISSING: {entry['path']}")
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
    return errors, len(data["assets"])


def main():
    errors, count = verify_manifest()
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(f"OK: verified {count} large asset(s) against SHA-256 manifest.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
