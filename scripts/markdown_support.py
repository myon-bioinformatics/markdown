"""Bootstrap markdown's locked cli_args provider and Ironmate's TOON reader; use their canonical APIs.

Also the test suite's shared readers: golden snapshots, the provenance record and the static-output guard.
"""

import hashlib, json, re, runpy, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_source = ROOT / "vendor/cli_args.py"
_load = getattr(sys.modules.get("markdown_cli_args"), "load_vendored", None) or runpy.run_path(str(_source))["load_vendored"]
cli_args = _load("markdown_cli_args", _source)  # vendored cli_args loads and source-checks itself (its README bootstrap)
# 📜 Fixture originals are TOON, read with Ironmate's parse_toon (vendor/ironmate, pinned in vendor.lock.json).
json_structure = cli_args.load_vendored("markdown_json_structure", ROOT / "vendor/ironmate/ironlib/json_structure.py")


def golden(name: str) -> dict:
    """Cases of tests/fixtures/<name>_golden.json, a recorded output snapshot of a named origin/main commit."""
    return json.loads((ROOT / f"tests/fixtures/{name}_golden.json").read_text(encoding="utf-8"))["cases"]


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def provenance() -> dict:
    return json_structure.parse_toon((ROOT / "fixtures/provenance.toon").read_bytes())


# Option output stays static: no animation, script or GIF.
STATIC_BANNED = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.I)
