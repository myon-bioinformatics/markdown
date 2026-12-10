"""🔗 markdown_to_html(heading_ids=True): heading ids equal table_of_contents() link targets; without the option the output is origin/main's."""
from __future__ import annotations

import json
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


AGREEING = [c for c in CASES if c not in {
    "docs/antipatterns.md", "edge:html_comment",   # a heading inside an HTML comment: rendered by markdown_to_html, not listed by table_of_contents
    "edge:details", "edge:indented_atx",
}]


@pytest.mark.parametrize("case", AGREEING)
def test_with_the_option_heading_ids_equal_the_toc_targets_in_order(case):
    source = GOLDEN[case]["source"]
    html = md.markdown_to_html(source, heading_ids=True)
    ids = heading_ids(html)
    assert ids == toc_targets(md.table_of_contents(source))
    assert all(h["id"] is not None for h in headings(html)), "every rendered heading is listed by the TOC here"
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


def test_a_heading_the_toc_does_not_list_gets_no_id_and_the_others_keep_theirs():
    source = "<!--\n## hidden\n-->\n\n## shown\n\n## shown\n"
    html = md.markdown_to_html(source, heading_ids=True)
    assert [h["id"] for h in headings(html)] == [None, "shown", "shown-1"]
    assert toc_targets(md.table_of_contents(source)) == ["shown", "shown-1"]


def test_footnote_definitions_do_not_shift_the_ids():
    source = "[^1]: note\n\n## h\n\n[^2]: other\n    continued\n\n## h\n\nsee[^1]\n"
    assert heading_ids(md.markdown_to_html(source, heading_ids=True)) == toc_targets(md.table_of_contents(source)) == ["h", "h-1"]


def test_the_option_only_adds_id_attributes():
    for case in CASES:
        source = GOLDEN[case]["source"]
        stripped = re.sub(r'(<h[1-6]) id="[^"]*"', r"\1", md.markdown_to_html(source, heading_ids=True))
        assert stripped == md.markdown_to_html(source), case


def test_heading_ids_cannot_be_combined_with_raw_html_or_attr_list():
    for kwargs in ({"raw_html": True}, {"attr_list": True}, {"raw_html": True, "attr_list": True}):
        with pytest.raises(ValueError, match="^heading_ids cannot be combined with raw_html or attr_list$"):
            md.markdown_to_html("# a\n", heading_ids=True, **kwargs)
    assert md.markdown_to_html("# a\n", raw_html=True) == "<h1>a</h1>\n"


def test_the_shared_scan_is_what_both_use():
    source = "# a\n\n## b\n\n# a\n"
    anchors = md._heading_anchors(source)
    assert [(a[1], a[3]) for a in anchors] == [(1, "a"), (2, "b"), (1, "a-1")]
    assert [a[0] for a in anchors] == [0, 2, 4]
    assert toc_targets(md.table_of_contents(source)) == [a[3] for a in anchors]


def test_known_divergences_between_rendered_headings_and_toc_entries():
    """Where the two functions disagree on what is a heading, the ids that exist still follow the TOC's slugs."""
    details = ":::details Summary\n\n## inside details\n\n:::\n\n## outside\n"
    assert toc_targets(md.table_of_contents(details)) == ["inside-details", "outside"]
    assert [h["id"] for h in headings(md.markdown_to_html(details, heading_ids=True))] == ["outside"]
    indented = "  ## two spaces\n\n# a\n\n# a\n"
    assert toc_targets(md.table_of_contents(indented)) == ["two-spaces", "a", "a-1"]
    assert heading_ids(md.markdown_to_html(indented, heading_ids=True)) == ["a", "a-1"]
