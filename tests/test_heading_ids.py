"""🔗 markdown_to_html(heading_ids=True): heading ids equal table_of_contents() link targets; without the option the output is origin/main's."""
from __future__ import annotations

import json
import random
import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

import markdown as md

ROOT = Path(__file__).resolve().parents[1]
GOLDEN = json.loads((ROOT / "tests/fixtures/heading_ids_golden.json").read_text(encoding="utf-8"))["cases"]
CASES = sorted(GOLDEN)


class _Headings(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.headings: list[dict[str, str | None]] = []

    def handle_starttag(self, tag, attrs):
        if re.fullmatch(r"h[1-6]", tag):
            names = [v for k, v in attrs if k == "id"]
            self.headings.append({"tag": tag, "id": names[0] if names else None, "id_count": len(names)})


def headings(html: str) -> list[dict]:
    parser = _Headings()
    parser.feed(html)
    parser.close()
    return parser.headings


def heading_ids(html: str) -> list[str]:
    return [h["id"] for h in headings(html) if h["id"] is not None]


def toc_targets(toc: str) -> list[str]:
    return re.findall(r"\]\(#([^)]*)\)", toc)


@pytest.mark.parametrize("case", CASES)
def test_without_the_option_the_output_is_origin_mains(case):
    source = GOLDEN[case]["source"]
    assert md.markdown_to_html(source) == GOLDEN[case]["html"]
    assert md.markdown_to_html(source, heading_ids=False) == GOLDEN[case]["html"]
    assert md.table_of_contents(source) == GOLDEN[case]["toc"]


def test_the_golden_covers_the_corpus_and_rich_markdown():
    assert "tests/fixtures/rich-markdown.md" in GOLDEN
    assert len(toc_targets(GOLDEN["tests/fixtures/rich-markdown.md"]["toc"])) == 13
    assert len(GOLDEN) >= 30


@pytest.mark.parametrize("case", CASES)
def test_with_the_option_heading_ids_equal_the_toc_targets_in_order(case):
    source = GOLDEN[case]["source"]
    html = md.markdown_to_html(source, heading_ids=True)
    assert heading_ids(html) == toc_targets(md.table_of_contents(source))
    assert all(h["id"] is not None for h in headings(html)), "every rendered heading has an id"
    assert all(h["id_count"] <= 1 for h in headings(html))


def test_rich_markdown_gets_its_thirteen_ids():
    source = (ROOT / "tests/fixtures/rich-markdown.md").read_text(encoding="utf-8")
    ids = heading_ids(md.markdown_to_html(source, heading_ids=True))
    assert len(ids) == 13
    assert ids[0] == "-リッチmarkdown"
    assert "tex-で書く" in ids


def test_duplicates_follow_the_toc_scheme():
    source = "# a\n# a\n# a\n# a-1\n# a\n"
    assert heading_ids(md.markdown_to_html(source, heading_ids=True)) == ["a", "a-1", "a-2", "a-1-1", "a-3"]
    assert toc_targets(md.table_of_contents(source)) == ["a", "a-1", "a-2", "a-1-1", "a-3"]


def test_code_blocks_are_not_headings():
    source = "```\n## fenced\n```\n\npara\n\n    ## indented\n\n## real\n"
    assert heading_ids(md.markdown_to_html(source, heading_ids=True)) == ["real"]
    assert "<h2 id=\"real\">real</h2>" in md.markdown_to_html(source, heading_ids=True)


def test_inline_markup_and_japanese_slug_like_the_toc():
    source = "## **Bold** `code`\n\n## 日本語 の題\n"
    assert heading_ids(md.markdown_to_html(source, heading_ids=True)) == toc_targets(md.table_of_contents(source)) == ["bold-code", "日本語-の題"]
    assert '<h2 id="bold-code"><strong>Bold</strong> <code>code</code></h2>' in md.markdown_to_html(source, heading_ids=True)


def test_setext_headings_are_not_rendered_by_either():
    source = "Title\n=====\n\nSub\n-----\n"
    assert md.table_of_contents(source) == ""
    assert headings(md.markdown_to_html(source, heading_ids=True)) == []




def test_footnote_definitions_do_not_shift_the_ids():
    source = "[^1]: note\n\n## h\n\n[^2]: other\n    continued\n\n## h\n\nsee[^1]\n"
    assert heading_ids(md.markdown_to_html(source, heading_ids=True)) == toc_targets(md.table_of_contents(source)) == ["h", "h-1"]


def test_the_option_only_adds_id_attributes():
    for case in CASES:
        source = GOLDEN[case]["source"]
        stripped = re.sub(r'(<h[1-6]) id="[^"]*"', r"\1", md.markdown_to_html(source, heading_ids=True))
        assert stripped == md.markdown_to_html(source), case


def test_heading_ids_cannot_be_combined_with_attr_list():
    for kwargs in ({"attr_list": True}, {"raw_html": True, "attr_list": True}):
        with pytest.raises(ValueError, match="^heading_ids cannot be combined with attr_list$"):
            md.markdown_to_html("# a\n", heading_ids=True, **kwargs)
    assert md.markdown_to_html("# a\n", raw_html=True) == "<h1>a</h1>\n"


def test_raw_html_heading_ids_share_the_document_scan():
    source = ('# a\n\n<div id="a-1" markdown="1">\n\n## a\n\n'
              '<article markdown="1">\n\n## a-1\n\n</article>\n\n</div>\n\n'
              '<pre>\n# ignored\n</pre>\n\n<div>\n## also ignored\n</div>\n\n'
              '> [!NOTE]\n> ## a\n\n## 日本語\n\n# !!!\n')
    rendered = md.markdown_to_html(source, raw_html=True, heading_ids=True, reserved_ids={"a"})
    targets = toc_targets(md.table_of_contents(source, raw_html=True, reserved_ids={"a"}))
    assert heading_ids(rendered) == targets == ["a-2", "a-3", "a-1-1", "a-4", "日本語"]
    assert len(targets) == len(set(targets))
    assert '<div id="a-1">' in rendered
    assert '<pre>\n# ignored\n</pre>' in rendered and '<div>\n## also ignored\n</div>' in rendered
    assert '<h1>!!!</h1>' in rendered
    assert re.sub(r'(<h[1-6]) id="[^"]*"', r"\1", rendered) == md.markdown_to_html(source, raw_html=True)


def test_raw_html_heading_ids_count_fences_once_and_do_not_leak_context():
    source = "# a\n\n" + md.code_block("payload", "draw") + "\n\n## a\n"
    calls = []
    def draw(body):
        calls.append(body)
        return md.markdown_to_html("# independent\n\n## nested\n", heading_ids=True)
    rendered = md.markdown_to_html(source, raw_html=True, heading_ids=True, fence_renderers={"draw": draw})
    assert calls == ["payload"]
    assert heading_ids(rendered) == ["a", "independent", "nested", "a-1"]
    assert toc_targets(md.table_of_contents(source, raw_html=True)) == ["a", "a-1"]


def test_raw_html_rich_markdown_fixture():
    source = (ROOT / "tests/fixtures/rich-markdown.md").read_text(encoding="utf-8")
    rendered = md.markdown_to_html(source, raw_html=True, heading_ids=True)
    assert heading_ids(rendered) == toc_targets(md.table_of_contents(source, raw_html=True))
    assert len(heading_ids(rendered)) == 13
    assert '<h3 id="分数">分数</h3>' in rendered


def test_the_shared_scan_is_what_both_use():
    source = "# a\n\n## b\n\n# a\n"
    anchors = md._heading_anchors(source)
    assert [(a[1], a[3]) for a in anchors] == [(1, "a"), (2, "b"), (1, "a-1")]
    assert [a[0] for a in anchors] == [0, 2, 4]
    assert toc_targets(md.table_of_contents(source)) == [a[3] for a in anchors]


def test_the_four_aligned_cases():
    """HTML comments, ATX headings indented 1-3 spaces, :::details bodies, and a bare ``#``."""
    comment = "<!--\n## hidden\n-->\n\n## shown\n\n## shown\n"
    assert [h["id"] for h in headings(md.markdown_to_html(comment, heading_ids=True))] == ["hidden", "shown", "shown-1"]
    assert toc_targets(md.table_of_contents(comment)) == ["hidden", "shown", "shown-1"]
    indented = "  ## two spaces\n\n   ### three\n\n# a\n\n# a\n"
    assert toc_targets(md.table_of_contents(indented)) == ["a", "a-1"]
    assert heading_ids(md.markdown_to_html(indented, heading_ids=True)) == ["a", "a-1"]
    details = ":::details Summary\n\n## inside details\n\n:::\n\n## outside\n"
    assert toc_targets(md.table_of_contents(details)) == ["outside"]
    assert [h["id"] for h in headings(md.markdown_to_html(details, heading_ids=True))] == ["outside"]
    bare = "#\n\n## \n\n## \n"
    assert toc_targets(md.table_of_contents(bare)) == ["-1", "-2"]
    assert heading_ids(md.markdown_to_html(bare, heading_ids=True)) == ["-1", "-2"]


@pytest.mark.parametrize("kind", ["note", "message"])
def test_an_empty_colon_alert_closes_at_once_even_before_a_fence_containing_colons(kind):
    source = f":::{kind}\n:::\n\n```text\n:::\n# not a heading\n```\n"
    assert md.table_of_contents(source) == ""
    assert headings(md.markdown_to_html(source, heading_ids=True)) == []
    source = f":::{kind}\n:::\n```\n:::\n## inside\n```\n\n## after\n"
    assert toc_targets(md.table_of_contents(source)) == ["after"]
    assert heading_ids(md.markdown_to_html(source, heading_ids=True)) == ["after"]


def test_alert_bodies_get_ids():
    # A `>` alert heading was not listed before, so it takes the next free suffix; `:::` alert headings were listed.
    for source, expected in (
        ("> [!NOTE]\n> ## h\n\n## h\n", ["h-1", "h"]),
        (":::note\n## h\n:::\n\n## h\n", ["h", "h-1"]),
        (":::message\n## h\n:::\n\n## h\n", ["h", "h-1"]),
    ):
        html = md.markdown_to_html(source, heading_ids=True)
        assert heading_ids(html) == toc_targets(md.table_of_contents(source)) == expected, source


def test_a_heading_listed_before_the_alignment_keeps_its_suffix():
    """Duplicate suffixes are numbered over the earlier TOC's headings first, so ids already assigned do not move."""
    source = "<!--\n## a\n-->\n\n# a\n"
    assert heading_ids(md.markdown_to_html(source, heading_ids=True)) == ["a-1", "a"]
    assert toc_targets(md.table_of_contents(source)) == ["a-1", "a"]


# --- property: over generated documents, rendered heading ids == TOC link targets, one-for-one ---

FRAGMENTS = [
    "<!--", "-->", "text <!-- c -->", "  ## a", "   ### b", " ## a", ":::details Summary", ":::",
    "## a", "# a", "#", "## ", "### c ###", "## a <!-- x -->", "## 日本語", "## **bold**", "# a-1",
    "> [!NOTE]", "> [!TIP]", "> ## q", "> q", ":::note", ":::message info", "```", "~~~", "```py",
    "[^1]: n", "  ## cont", "- l", "1. l", "| a | b |", "| --- | --- |", "---", "text", "", "para",
    # an empty :::note / :::message right before a fence that contains ::: (kills `j = i + 1` → `i + 2` in the colon-alert branch)
    ":::note\n:::\n\n```text\n:::\n# not a heading\n```", ":::message\n:::\n```\n:::\n## not a heading\n```",
]


def generated_documents(count: int, seed: int = 20261210) -> list[str]:
    rng = random.Random(seed)
    return ["\n".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 16))) for _ in range(count)]


def test_property_rendered_heading_ids_equal_toc_targets_one_for_one():
    documents = generated_documents(3000)
    seen = {"comment": 0, "indented": 0, "details": 0, "bare": 0}
    for source in documents:
        html = md.markdown_to_html(source, heading_ids=True)
        rendered = [h["id"] for h in headings(html)]
        toc = toc_targets(md.table_of_contents(source))
        assert None not in rendered, repr(source)
        assert rendered == toc, repr(source)
        lines = source.splitlines()
        if "<!--" in lines:
            seen["comment"] += 1
        if any(re.match(r"^ {1,3}#{1,6}", line) for line in lines):
            seen["indented"] += 1
        if any(line.startswith(":::details") for line in lines):
            seen["details"] += 1
        if "#" in lines:
            seen["bare"] += 1
    assert all(count > 0 for count in seen.values()), seen


def test_property_heading_ids_already_assigned_do_not_change():
    """Ids assigned by the earlier scan (``_legacy_heading_anchors`` numbered as before) stay on their headings."""
    for source in generated_documents(1500, seed=99):
        legacy = md._legacy_heading_anchors(source)
        counts: dict[str, int] = {}
        legacy_slugs = {}
        for index, base in legacy:
            legacy_slugs[index] = md._unique_slug(base, counts)
        rendered = md._heading_anchors(source)
        lines_kept = set(legacy_slugs)
        for position, _level, _title, slug in rendered:
            if position in lines_kept:
                assert slug == legacy_slugs[position], repr(source)
