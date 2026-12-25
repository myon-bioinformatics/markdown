"""Bootstrap markdown's locked cli_args provider and Ironmate's TOON reader; use their canonical APIs."""

import runpy, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_source = ROOT / "vendor/cli_args.py"
_load = getattr(sys.modules.get("markdown_cli_args"), "load_vendored", None) or runpy.run_path(str(_source))["load_vendored"]
cli_args = _load("markdown_cli_args", _source)  # vendored cli_args loads and source-checks itself (its README bootstrap)
# 📜 Fixture originals are TOON, read with Ironmate's parse_toon (vendor/ironmate, pinned in vendor.lock.json).
json_structure = cli_args.load_vendored("markdown_json_structure", ROOT / "vendor/ironmate/ironlib/json_structure.py")
