"""Audit converter contracts without changing runtime behavior.

This is the single evaluation entry for HTML/DOM parity and converter contracts.
It records round-trip stability and divergence across HTML, Markdown and DOM. It is an observation tool for deciding follow-up PRs, not a
requirement that every path become lossless.

Usage:
    python scripts/converter_contract_audit.py --out converter_contract_audit.json
"""

from __future__ import annotations

import argparse, fnmatch, hashlib, json, sys
from pathlib import Path; from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import markdown as md


# ═══ · case selection (--case / --exclude) ═══

def selector(patterns=('*',), exclude=()):
    if isinstance(patterns, str) or isinstance(exclude, str):
        raise TypeError('case rules must be sequences')
    patterns, exclude = tuple(patterns), tuple(exclude)
    if any(not isinstance(rule, str) or not rule for rule in patterns + exclude):
        raise ValueError('case rules must be nonempty strings')
    def matches(key, rules):
        return any(fnmatch.fnmatchcase(key, rule) or fnmatch.fnmatchcase(key.split(':', 1)[-1], rule)
                   for rule in rules)
    return lambda key: matches(key, patterns) and not matches(key, exclude)


def select_keys(keys, patterns=('*',), exclude=()):
    selected = selector(patterns, exclude)
    if len(keys) != len(set(keys)):
        raise ValueError('duplicate converter case keys')
    result = [key for key in keys if selected(key)]
    if not result:
        raise ValueError('no selected converter cases')
    return result


HTML_CASES = {
    "basic_blocks": "<h1>Title</h1><p>Hello <strong>world</strong>.</p>",
    "links_images": '<p><a href="https://example.com">docs</a> <img src="/img.png" alt="pic"></p>',
    "mixed_lists": "<ul><li>one</li><li><ol><li>nested</li></ol></li></ul>",
    "table": "<table><tr><th>a</th><th>b</th></tr><tr><td>1</td><td>2</td></tr></table>",
    "details": "<details><summary>More</summary><p>Body</p></details>",
    "task": '<ul><li><input type="checkbox" checked disabled> done</li></ul>',
    "attributes": '<h2 id="x" class="note">Title</h2><p data-kind="demo">Body</p>',
    "malformed": "<div><p>hello<strong> world</div>",
    "unicode": "<p>日本語 <strong>世界</strong> café</p>",
    "unsafe_url": '<p><a href="javascript:alert(1)">click</a></p>',
    "empty": "",
    "basic_blocks_link": (
        "<h1>Title</h1><p>Hello <strong>world</strong> and "
        '<a href="https://example.com">link</a>.</p>'
    ),
    "blockquote": "<blockquote><p>Quoted <strong>text</strong>.</p></blockquote>",
    "inline_code": "<p>Use <code>print(1)</code> here.</p>",
    "preformatted_code": "<pre><code>def hello():\n    return 1\n</code></pre>",
    "alt_only_image": '<img alt="description">',
    "safe_relative_image": '<img src="/missing.png" alt="description">',
    "table_sections": (
        "<table><thead><tr><th>a</th><th>b</th></tr></thead>"
        "<tbody><tr><td>1</td><td>2</td></tr></tbody></table>"
    ),
    "details_inline": "<details><summary>More</summary><p>Body <em>text</em>.</p></details>",
    "unsafe_link": '<a href="javascript:alert(1)">click</a>',
    "unsafe_image": '<img src="javascript:alert(1)" alt="pic">',
    "suppressed": "<script>alert(1)</script><style>x{}</style>",
    "host_port": '<a href="example.com:8080/path">host</a>',
}

MARKDOWN_CASES = {
    "basic_blocks": "# Title\n\nHello **world**.\n",
    "links_images": "[docs](https://example.com) ![pic](/img.png)\n",
    "mixed_lists": "- one\n- two\n  1. nested\n",
    "table": "| a | b |\n| --- | --- |\n| 1 | 2 |\n",
    "details": ":::details More\nBody\n:::\n",
    "task": "- [x] done\n",
    "blockquote": "> quoted\n",
    "footnote": "Text[^1]\n\n[^1]: note\n",
    "attributes": "## Title {#x .note}\n\nBody\n",
    "unicode": "日本語 **世界** café\n",
    "empty": "",
}


# Exact Markdown footnote syntax is intentionally not reconstructed by
# html_to_markdown(). markdown_to_html() lowers [^id] refs/definitions to
# ordinary HTML anchors + a footnotes section, so an exact textual round trip
# is lossy by design. Keep that known loss visible without counting it as an
# unexpected converter divergence.
EXPECTED_LOSSY_CASES = {
    "markdown:footnote": (
        "Markdown footnote refs/definitions are lowered to HTML anchors and a "
        "footnotes section; html_to_markdown does not reconstruct [^id] syntax."
    ),
}


# The graph deliberately distinguishes two Markdown carriers.  "markdown_prose"
# is ordinary human-authored Markdown handled by the HTML/DOM converters;
# "markdown_structured_v1" is the canonical table envelope emitted by
# structured_to_markdown().  Sharing a text syntax does not make those domains
# interchangeable.
CONVERSION_EDGES = (
    {
        "id": "html_to_markdown_prose",
        "source": "html",
        "target": "markdown_prose",
        "family": "prose",
        "domain": "conservative HTML subset supported by html_to_markdown",
        "runtime_available": True,
    },
    {
        "id": "markdown_prose_to_html",
        "source": "markdown_prose",
        "target": "html",
        "family": "prose",
        "domain": "Markdown subset supported by markdown_to_html",
        "runtime_available": True,
    },
    {
        "id": "markdown_prose_to_dom",
        "source": "markdown_prose",
        "target": "dom",
        "family": "prose",
        "domain": "Markdown subset supported by markdown_to_dom",
        "runtime_available": True,
    },
    {
        "id": "dom_to_markdown_prose",
        "source": "dom",
        "target": "markdown_prose",
        "family": "prose",
        "domain": "HtmlNode trees supported by dom_to_markdown",
        "runtime_available": True,
    },
    {
        "id": "ini_to_markdown_structured_v1",
        "source": "ini",
        "target": "markdown_structured_v1",
        "family": "structured-v1",
        "domain": "INI section/key/string-value semantic subset",
        "runtime_available": True,
    },
    {
        "id": "markdown_structured_v1_to_ini",
        "source": "markdown_structured_v1",
        "target": "ini",
        "family": "structured-v1",
        "domain": "mapping[section, mapping[key, str]]",
        "runtime_available": True,
    },
    {
        "id": "toml_to_markdown_structured_v1",
        "source": "toml",
        "target": "markdown_structured_v1",
        "family": "structured-v1",
        "domain": "JSON-compatible TOML values excluding datetime/date/time",
        "runtime_available": True,
    },
    {
        "id": "markdown_structured_v1_to_toml",
        "source": "markdown_structured_v1",
        "target": "toml",
        "family": "structured-v1",
        "domain": "TOML-representable structured values without null",
        "runtime_available": True,
    },
    {
        "id": "dotenv_to_markdown_structured_v1",
        "source": "dotenv",
        "target": "markdown_structured_v1",
        "family": "structured-v1",
        "domain": "flat mapping[str, str] accepted by the narrow dotenv parser",
        "runtime_available": True,
    },
    {
        "id": "markdown_structured_v1_to_dotenv",
        "source": "markdown_structured_v1",
        "target": "dotenv",
        "family": "structured-v1",
        "domain": "flat mapping[valid dotenv key, str]",
        "runtime_available": True,
    },
)


# Cycle fixtures intentionally stay inside the intersection of both adapters'
# declared domains. In particular, TOML values that traverse INI/dotenv are
# quoted strings: those adapters preserve string values only, so bare TOML
# numbers would be outside the reversible subset rather than an audit failure.
STRUCTURED_CYCLE_CASES = (
    {
        "id": "ini_via_toml",
        "source_format": "ini",
        "via_format": "toml",
        "input": "[server]\nhost=localhost\nport=8080\n",
    },
    {
        "id": "dotenv_via_toml",
        "source_format": "dotenv",
        "via_format": "toml",
        "input": 'NAME="demo"\nMODE="safe"\n',
    },
    {
        "id": "toml_via_ini",
        "source_format": "toml",
        "via_format": "ini",
        "input": '[server]\nhost = "localhost"\nport = "8080"\n',
    },
    {
        "id": "toml_via_dotenv",
        "source_format": "toml",
        "via_format": "dotenv",
        "input": 'NAME = "demo"\nMODE = "safe"\n',
    },
)


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _text_record(value: str, *, preview_chars: int = 240) -> dict[str, Any]:
    return {
        "chars": len(value),
        "sha256": _sha256(value),
        "preview": value[:preview_chars],
    }


def _html_record(case_id: str, html: str, source: str = "synthetic") -> dict[str, Any]:
    direct_md = md.html_to_markdown(html)
    dom_md = md.dom_to_markdown(md.parse_html_dom(html))

    direct_back_html = md.markdown_to_html(direct_md)
    direct_back_md = md.html_to_markdown(direct_back_html)

    dom_back_dom = md.markdown_to_dom(dom_md)
    dom_back_md = md.dom_to_markdown(dom_back_dom)

    checks = {
        "direct_dom_equal": direct_md == dom_md,
        "direct_md_html_md_stable": direct_md == direct_back_md,
        "dom_md_dom_md_stable": dom_md == dom_back_md,
    }
    return {
        "id": case_id,
        "kind": "html",
        "source": source,
        "checks": checks,
        "all_checks_pass": all(checks.values()),
        "input": _text_record(html),
        "direct_markdown": _text_record(direct_md, preview_chars=500),
        "dom_markdown": _text_record(dom_md, preview_chars=500),
    }


def _markdown_record(case_id: str, markdown: str) -> dict[str, Any]:
    html = md.markdown_to_html(markdown)
    html_back_md = md.html_to_markdown(html)

    dom = md.markdown_to_dom(markdown)
    dom_back_md = md.dom_to_markdown(dom)

    checks = {
        "md_html_md_stable": markdown == html_back_md,
        "md_dom_md_stable": markdown == dom_back_md,
    }
    return {
        "id": case_id,
        "kind": "markdown",
        "source": "synthetic",
        "checks": checks,
        "all_checks_pass": all(checks.values()),
        "input": _text_record(markdown),
        "html_back_markdown": _text_record(html_back_md),
        "dom_back_markdown": _text_record(dom_back_md),
    }



def _conversion_graph() -> dict[str, Any]:
    edges = [dict(edge) for edge in CONVERSION_EDGES]
    nodes = sorted({edge["source"] for edge in edges} | {edge["target"] for edge in edges})
    adjacency: dict[str, list[tuple[str, str]]] = {node: [] for node in nodes}
    for edge in edges:
        if edge["runtime_available"]:
            adjacency[edge["source"]].append((edge["target"], edge["id"]))
    for values in adjacency.values():
        values.sort()

    # Keep one deterministic witness path per reachable (source, target) pair.
    # This is a reachability inventory, not an exhaustive enumeration of paths.
    routes: list[dict[str, Any]] = []
    for source in nodes:
        queue: list[tuple[str, list[str]]] = [(source, [])]
        seen = {source}
        while queue:
            node, path = queue.pop(0)
            for target, edge_id in adjacency[node]:
                if target in seen:
                    continue
                next_path = path + [edge_id]
                seen.add(target)
                queue.append((target, next_path))
                routes.append({
                    "source": source,
                    "target": target,
                    "edge_ids": next_path,
                })

    return {
        "nodes": nodes,
        "edges": edges,
        "routes": sorted(routes, key=lambda item: (item["source"], item["target"])),
        "note": (
            "Reachability means a converter path exists, not that arbitrary inputs "
            "round-trip. routes contains one deterministic witness path per reachable "
            "pair, not every possible path. Each edge declares its supported domain. "
            "markdown_prose and markdown_structured_v1 are intentionally distinct carriers."
        ),
    }


def _to_structured_markdown(format_name: str, content: str) -> str:
    converter = getattr(md, f"{format_name}_to_markdown")
    return converter(content)


def _from_structured_markdown(format_name: str, content: str) -> str:
    converter = getattr(md, f"markdown_to_{format_name}")
    return converter(content)


def _canonical_structured_markdown(content: str) -> str:
    """Normalize adapter-specific headings while preserving structured-v1 data."""
    return md.structured_to_markdown(md.markdown_to_structured(content))


def _structured_cycle_record(case: dict[str, Any]) -> dict[str, Any]:
    source_format = case["source_format"]
    via_format = case["via_format"]
    source_md = _to_structured_markdown(source_format, case["input"])
    canonical_source = _from_structured_markdown(source_format, source_md)

    via_text = _from_structured_markdown(via_format, source_md)
    via_md = _to_structured_markdown(via_format, via_text)
    back_text = _from_structured_markdown(source_format, via_md)
    back_md = _to_structured_markdown(source_format, back_text)

    canonical_hub = _canonical_structured_markdown(source_md)
    checks = {
        "source_to_via_hub_stable": (
            canonical_hub == _canonical_structured_markdown(via_md)
        ),
        "cycle_hub_stable": (
            canonical_hub == _canonical_structured_markdown(back_md)
        ),
        "source_canonical_stable": canonical_source == back_text,
    }
    return {
        "id": case["id"],
        "kind": "structured_cycle",
        "source_format": source_format,
        "via_format": via_format,
        "carrier": "markdown_structured_v1",
        "domain": "intersection of both adapters' declared structured-v1 subsets",
        "checks": checks,
        "all_checks_pass": all(checks.values()),
        "classification": "stable" if all(checks.values()) else "divergent",
        "input": _text_record(case["input"]),
        "source_markdown": _text_record(source_md),
        "via_text": _text_record(via_text),
        "back_text": _text_record(back_text),
    }


def _collect_structured_cycles(selected=None) -> list[dict[str, Any]]:
    return [_structured_cycle_record(case) for case in STRUCTURED_CYCLE_CASES
            if selected is None or 'structured_cycle:' + case['id'] in selected]

def case_keys():
    return ([f'html:{key}' for key in HTML_CASES]
            + [f'markdown:{key}' for key in MARKDOWN_CASES]
            + [f'html:{path.stem}' for path in sorted((ROOT / 'fixtures/benchmark').glob('*.html'))]
            + [f"structured_cycle:{case['id']}" for case in STRUCTURED_CYCLE_CASES])


def collect_report(*, patterns=('*',), exclude=()) -> dict[str, Any]:
    patterns, exclude = tuple(patterns) if not isinstance(patterns, str) else patterns, tuple(exclude) if not isinstance(exclude, str) else exclude
    selected = set(select_keys(case_keys(), patterns, exclude))
    cases: list[dict[str, Any]] = []

    for case_id, html in HTML_CASES.items():
        if 'html:' + case_id not in selected:
            continue
        cases.append(_html_record(case_id, html))

    for case_id, markdown in MARKDOWN_CASES.items():
        if 'markdown:' + case_id not in selected:
            continue
        cases.append(_markdown_record(case_id, markdown))

    benchmark_dir = ROOT / "fixtures" / "benchmark"
    real_world_paths = [path for path in sorted(benchmark_dir.glob("*.html")) if "html:" + path.stem in selected]
    for path in real_world_paths:
        cases.append(
            _html_record(
                path.stem,
                path.read_text(encoding="utf-8"),
                str(path.relative_to(ROOT)),
            )
        )

    structured_cycles = _collect_structured_cycles(selected)

    raw_divergent: list[str] = []
    expected_lossy: list[str] = []
    divergent: list[str] = []

    for case in cases:
        case_key = f'{case["kind"]}:{case["id"]}'
        if case["all_checks_pass"]:
            case["classification"] = "stable"
            continue

        raw_divergent.append(case_key)
        reason = EXPECTED_LOSSY_CASES.get(case_key)
        if reason is not None:
            case["classification"] = "expected_lossy"
            case["expected_loss_reason"] = reason
            expected_lossy.append(case_key)
        else:
            case["classification"] = "divergent"
            divergent.append(case_key)

    html_cases = [case for case in cases if case["kind"] == "html"]
    parity_mismatches = [
        f'html:{case["id"]}' for case in html_cases
        if not case["checks"]["direct_dom_equal"]
    ]
    if patterns != ('*',) or exclude:
        decision_hint = "selected_cases_only"
    elif parity_mismatches:
        decision_hint = "investigate_mismatches_before_dom_first"
    elif len(real_world_paths) < 2:
        decision_hint = "expand_real_world_corpus_before_dom_first"
    else:
        decision_hint = "candidate_for_dom_first_evaluation"

    report = {
        "schema_version": 4,
        "html_parity": {
            "case_count": len(html_cases),
            "match_count": len(html_cases) - len(parity_mismatches),
            "mismatch_count": len(parity_mismatches),
            "mismatch_ids": parity_mismatches,
            "decision_hint": decision_hint,
            "corpus_note": (
                "Real-world HTML coverage is counted separately; fewer than two "
                "vendored pages is too thin for a DOM-first decision."
            ),
        },
        "case_count": len(cases),
        "stable_case_count": sum(
            case["classification"] == "stable" for case in cases
        ),
        "expected_lossy_case_count": len(expected_lossy),
        "divergent_case_count": len(divergent),
        "raw_divergent_case_ids": raw_divergent,
        "expected_lossy_case_ids": expected_lossy,
        "divergent_case_ids": divergent,
        "real_world_html_count": len(real_world_paths),
        "conversion_graph": _conversion_graph(),
        "structured_cycle_count": len(structured_cycles),
        "structured_cycle_stable_count": sum(
            cycle["classification"] == "stable" for cycle in structured_cycles
        ),
        "structured_cycle_divergent_count": sum(
            cycle["classification"] == "divergent" for cycle in structured_cycles
        ),
        "structured_cycle_divergent_ids": [
            cycle["id"] for cycle in structured_cycles
            if cycle["classification"] == "divergent"
        ],
        "structured_cycles": structured_cycles,
        "note": (
            "Exact round-trip loss is classified separately when it is an "
            "explicit converter contract (expected_lossy). Remaining "
            "divergence is observational and not automatically a bug."
        ),
        "cases": cases,
    }

    if patterns != ('*',) or exclude:
        report['selection'] = {'scope': 'selected_cases', 'patterns': list(patterns),
                               'exclude': list(exclude), 'selected': len(selected), 'available': len(case_keys())}
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit converter contracts across HTML/Markdown/DOM paths "
                    "without changing runtime behavior.")
    parser.add_argument("--out", help="write the JSON report to this path (default: converter_contract_audit.json)")
    parser.add_argument('--case', action='append', help='case key/id glob; repeat for OR')
    parser.add_argument('--exclude', action='append', help='exclude case key/id glob')
    parser.add_argument('--list', action='store_true', help='list case keys without reading fixtures or converting')
    parser.add_argument('--format', choices=('text', 'json'), default='text',
                        help='stdout format: one-line text summary (default) or the full report as JSON; '
                             'errors are emitted as one JSON object on stderr in json mode')
    args = parser.parse_args(argv)

    try:
        patterns, exclude = args.case or ('*',), args.exclude or ()
        if args.list:
            if args.out is not None:
                parser.error('--list cannot be combined with --out')
            print(json.dumps({'cases': select_keys(case_keys(), patterns, exclude)}))
            return 0
        report = collect_report(patterns=patterns, exclude=exclude)
    except (OSError, ValueError) as error:
        if args.format == 'json':
            print(json.dumps({'error': str(error)}), file=sys.stderr)
        else:
            print(f'error: {error}', file=sys.stderr)
        return 2
    out = Path(args.out or "converter_contract_audit.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    if args.format == 'json':
        print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    else:
        print(
            f"cases={report['case_count']} "
            f"stable={report['stable_case_count']} "
            f"expected_lossy={report['expected_lossy_case_count']} "
            f"divergent={report['divergent_case_count']} "
            f"real_world={report['real_world_html_count']} "
            f"cycles={report['structured_cycle_count']} "
            f"cycle_divergent={report['structured_cycle_divergent_count']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
