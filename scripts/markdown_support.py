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


FEATURE_GOLDENS = ROOT / "tests/fixtures/feature-goldens.toon"
_FEATURES = {"abbreviations", "bracketed_spans", "captions", "image_figures", "inline_marks", "ruby", "table_alignment"}


def feature_goldens(path=FEATURE_GOLDENS):
    """Same-origin feature snapshots, with their exact independent cases."""
    doc = json_structure.parse_toon(path.read_bytes())
    if (type(doc) is not dict or set(doc) != {"schema", "origin_main", "rows"}
            or doc["schema"] != "markdown-feature-goldens/1"
            or type(doc["origin_main"]) is not str or not re.fullmatch(r"[0-9a-f]{40}", doc["origin_main"])
            or type(doc["rows"]) is not list):
        raise ValueError("invalid feature golden fixture")
    suites = {name: {} for name in _FEATURES}
    for row in doc["rows"]:
        if (type(row) is not dict or set(row) != {"suite", "case", "sha256", "source"}
                or not all(type(v) is str for v in row.values()) or row["suite"] not in suites
                or not row["case"] or not re.fullmatch(r"[0-9a-f]{64}", row["sha256"])):
            raise ValueError("invalid feature golden case")
        cases = suites[row["suite"]]
        if row["case"] in cases:
            raise ValueError("duplicate feature golden case")
        cases[row["case"]] = {"sha256": row["sha256"], "source": row["source"]}
    if not all(suites.values()):
        raise ValueError("missing feature golden suite")
    return suites


def golden(name: str) -> dict:
    """Recorded cases of the named feature or the distinct heading HTML/TOC snapshot."""
    if name == "heading_ids":
        return json.loads((ROOT / "tests/fixtures/heading_ids_golden.json").read_text(encoding="utf-8"))["cases"]
    return feature_goldens()[name]


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def provenance() -> dict:
    return json_structure.parse_toon((ROOT / "fixtures/provenance.toon").read_bytes())


# Option output stays static: no animation, script or GIF.
STATIC_BANNED = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.I)
