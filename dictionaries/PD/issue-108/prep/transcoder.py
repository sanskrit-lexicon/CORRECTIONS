"""Thin shim forwarding to scripts/transcoder.py (Python 3 + defusedxml).

Consolidated Dec 26, 2026 to remove 14 duplicate copies and clear Semgrep
use-defused-xml alerts.
"""
import importlib.util
from pathlib import Path

_CANONICAL = Path(__file__).resolve().parents[4] / "scripts" / "transcoder.py"
_SPEC = importlib.util.spec_from_file_location("_cdsl_transcoder", _CANONICAL)
_MOD = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)

globals().update({k: v for k, v in vars(_MOD).items() if not k.startswith("__")})
transcoder_set_dir(str(Path(__file__).resolve().parent.parent / "data" / "transcoder"))
