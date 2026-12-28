"""The published guide must cover the public callable and data surface."""
from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# 📜 The guide's original is TOON, read with Ironmate's parse_toon (vendor/ironmate, pinned in vendor.lock.json).
from scripts.markdown_support import json_structure  # noqa: E402



def test_cold_parallel_toon_fixture_reads():
    # Parent values are the serial reference; child starts with a fresh codec.
    names = ["fixtures/meta.toon", "fixtures/roundtrip.toon", "fixtures/provenance.toon"]
    expected = [json_structure.parse_toon((ROOT / name).read_bytes()) for name in names]
    script = """
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier
import json
import sys
from scripts.markdown_support import json_structure
names, expected = json.load(sys.stdin)
texts = [Path(name).read_bytes() for name in names]
barrier = Barrier(16)
def read(worker):
    barrier.wait(timeout=10)
    for turn in range(25):
        index = (worker + turn) % len(texts)
        assert json_structure.parse_toon(texts[index]) == expected[index]
with ThreadPoolExecutor(max_workers=16) as pool:
    list(pool.map(read, range(16)))
"""
    result = subprocess.run(
        [sys.executable, "-S", "-c", script], cwd=ROOT,
        input=json.dumps([names, expected]), text=True, capture_output=True,
        timeout=60, check=False,
    )
    assert result.returncode == 0, result.stderr


def _output_texts(blocks):
    for block in blocks:
        if block["type"] == "output":
            yield block["text"]
        yield from _output_texts(block.get("blocks", []))
        if block["type"] in ("gallery", "accordion"):   # 🗂️ their cards and folds hold blocks of their own
            for item in block["items"]:
                yield from _output_texts(item.get("blocks", []))


def _documented_cli_and_api():
    page = json_structure.parse_toon((ROOT / "docs/guide.page.toon").read_text(encoding="utf-8"))
    guide = next(block for block in page["blocks"] if block.get("id") == "guide")
    cli = next(tab for tab in guide["tabs"] if tab["label"].endswith("機能一覧"))
    api = next(tab for tab in guide["tabs"] if tab["label"].endswith("Python API 全一覧"))
    commands = {
        command
        for sample in _output_texts(cli["blocks"])
        for command in re.findall(r"^.*python markdown\.py ([a-z-]+)\b", sample, re.MULTILINE)
    }
    symbols = [
        line.split(" — ", 1)[0]
        for card in _output_texts(api["blocks"])
        for line in card.splitlines()
    ]
    return commands, symbols


def test_published_guide_covers_public_python_symbols_and_cli_commands():
    source = ast.parse((ROOT / "markdown.py").read_text(encoding="utf-8"))
    exports = next(
        ast.literal_eval(node.value)
        for node in source.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "__all__" for target in node.targets)
    )
    main = next(node for node in source.body if isinstance(node, ast.FunctionDef) and node.name == "_main")
    operations = next(
        ast.literal_eval(keyword.value)
        for node in ast.walk(main)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "add_argument"
        and node.args and isinstance(node.args[0], ast.Constant) and node.args[0].value == "operation"
        for keyword in node.keywords if keyword.arg == "choices"
    )
    guide_commands, guide_symbols = _documented_cli_and_api()
    assert Counter(guide_symbols) == Counter(exports)
    assert guide_commands == set(operations)
