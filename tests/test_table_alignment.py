"""📐 markdown_to_html(table_alignment=True): GFM alignment colons become text-align; without the option the output is unchanged."""
from __future__ import annotations

import hashlib
import json
import random
import re
from pathlib import Path

import pytest

import markdown as md

ROOT = Path(__file__).resolve().parents[1]
# SHA-256 of markdown_to_html(source) on origin/main before the option existed (see "origin_main").
GOLDEN = json.loads((ROOT / "tests/fixtures/table_alignment_golden.json").read_text(encoding="utf-8"))["cases"]
HEADING_GOLDEN = json.loads((ROOT / "tests/fixtures/heading_ids_golden.json").read_text(encoding="utf-8"))["cases"]
SOURCE = "| a | b | c | d |\n|:--|:-:|--:|---|\n| 1 | 2 | 3 | 4 |\n"
TABLE = ("<table>\n<thead>\n"
         '<tr><th style="text-align:left">a</th><th style="text-align:center">b</th>'
         '<th style="text-align:right">c</th><th>d</th></tr>\n'
         "</thead>\n<tbody>\n"
         '<tr><td style="text-align:left">1</td><td style="text-align:center">2</td>'
         '<td style="text-align:right">3</td><td>4</td></tr>\n'
         "</tbody>\n</table>\n")
STATIC_BANNED = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.I)


def ta(source: str, **options) -> str:
    return md.markdown_to_html(source, table_alignment=True, **options)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def test_the_default_output_is_unchanged_and_the_option_is_off_by_default():
    paragraph = "<p>| a | b | c | d | |:--|:-:|--:|---| | 1 | 2 | 3 | 4 |</p>\n"
    assert md.markdown_to_html(SOURCE) == paragraph
    assert md.markdown_to_html(SOURCE, table_alignment=False) == paragraph
    assert md.markdown_to_html(SOURCE, raw_html=True) == paragraph
    assert md.markdown_to_html(SOURCE, definition_lists=True) == paragraph


@pytest.mark.parametrize("case", sorted(GOLDEN))
def test_the_golden_corpus_is_byte_identical_without_the_option(case):
    source = GOLDEN[case]["source"]
    assert sha(md.markdown_to_html(source)) == GOLDEN[case]["sha256"]
    assert sha(md.markdown_to_html(source, table_alignment=False)) == GOLDEN[case]["sha256"]


@pytest.mark.parametrize("case", sorted(HEADING_GOLDEN))
def test_documents_without_alignment_render_the_same_with_the_option(case):
    source = HEADING_GOLDEN[case]["source"]
    assert md.markdown_to_html(source) == HEADING_GOLDEN[case]["html"]
    rows = source.splitlines()
    if not any(re.search(r"\|", row) and re.fullmatch(r"[\s|:-]+", row) and (":" in row or re.search(r"(?<!-)--?(?!-)", row))
               for row in rows):
        assert ta(source) == HEADING_GOLDEN[case]["html"]


def test_left_center_right_and_none_go_to_every_header_and_body_cell():
    assert ta(SOURCE) == TABLE
    assert ta(SOURCE.replace("|:--|:-:|--:|---|", "| :---: | :- | -: | - |")).count('style="text-align:') == 6


def test_a_table_without_colons_is_unchanged_and_one_hyphen_is_enough_with_the_option():
    plain = "| a | b |\n| --- | --- |\n| 1 | 2 |\n"
    assert ta(plain) == md.markdown_to_html(plain)
    assert "style=" not in ta(plain)
    assert ta(plain.replace("---", "-")) == md.markdown_to_html(plain)


def test_cells_keep_inline_rendering_escaping_and_code():
    source = "| 項目 | 説明 |\n|:--|--:|\n| **太字と~~打消し~~** | <img src=x onerror=alert(1)> と `a:-:b` |\n"
    shown = ta(source)
    assert '<th style="text-align:left">項目</th>' in shown
    assert '<td style="text-align:left"><strong>太字と<del>打消し</del></strong></td>' in shown
    assert '<code>a:-:b</code></td>' in shown
    assert "<img" not in shown
    assert "&lt;img src=x onerror=alert(1)&gt;" in shown
    assert md.markdown_to_html("| a |\n| --- |\n| `x:-:y` |\n") == ta("| a |\n| --- |\n| `x:-:y` |\n")


def test_ragged_rows_and_extra_delimiter_cells():
    shown = ta("| a | b |\n|:-:|--:|:--|\n| 1 |\n| 1 | 2 | 3 |\n")
    assert shown == ("<table>\n<thead>\n"
                     '<tr><th style="text-align:center">a</th><th style="text-align:right">b</th></tr>\n'
                     "</thead>\n<tbody>\n"
                     '<tr><td style="text-align:center">1</td><td style="text-align:right"></td></tr>\n'
                     '<tr><td style="text-align:center">1</td><td style="text-align:right">2</td></tr>\n'
                     "</tbody>\n</table>\n")
    assert ta("| a | b | c |\n|:-:|\n| 1 | 2 | 3 |\n").count("style=") == 2


@pytest.mark.parametrize("delimiter", ["|:-x|", "| : |", "|::|", "|:-:-|", "|-:-|", "| a |", "|:--:|x|", "|  |"])
def test_a_malformed_delimiter_row_stays_paragraph_text(delimiter):
    source = "| a |\n" + delimiter + "\n| 1 |\n"
    assert ta(source) == md.markdown_to_html(source)
    assert "<table>" not in ta(source)


def test_header_only_and_unclosed_rows_stay_literal():
    assert ta("| a | b |\n") == "<p>| a | b |</p>\n"
    assert ta("|:-:|\n") == "<p>|:-:|</p>\n"
    assert ta("```\n| a |\n|:-:|\n```\n") == md.markdown_to_html("```\n| a |\n|:-:|\n```\n")


def test_the_option_reaches_alert_bodies_details_and_raw_html_runs():
    for source in ("> [!NOTE]\n> | a |\n> |:-:|\n> | x |\n", ":::note\n| a |\n|:-:|\n| x |\n:::\n",
                   ":::message\n| a |\n|:-:|\n| x |\n:::\n"):
        assert '<th style="text-align:center">a</th>' in ta(source), source
        assert "<table>" not in md.markdown_to_html(source)
    mixed = '<div markdown="1">\n\n| a |\n|--:|\n| x |\n\n</div>\n\n| b |\n|:--|\n| y |\n'
    shown = ta(mixed, raw_html=True)
    assert '<th style="text-align:right">a</th>' in shown and '<th style="text-align:left">b</th>' in shown
    assert "<table>" not in md.markdown_to_html(mixed, raw_html=True)


def test_the_other_options_still_apply_with_table_alignment():
    table = ta("| a |\n|:-:|\n| x |\n")
    assert ta("# h\n\n| a |\n|:-:|\n| x |\n", heading_ids=True, reserved_ids=["h"]) == '<h1 id="h-1">h</h1>\n' + table
    assert ta("# h {#k}\n\n| a |\n|:-:|\n| x |\n", attr_list=True) == '<h1 id="k">h</h1>\n' + table
    assert ta("term\n: def\n\n| a |\n|:-:|\n| x |\n", definition_lists=True) == (
        "<dl>\n<dt>term</dt>\n<dd>def</dd>\n</dl>\n" + table)
    assert ta("```x\n| a |\n|:-:|\n```\n\n| a |\n|:-:|\n| x |\n", fence_renderers={"x": lambda code: "<i>R</i>"}) == (
        "<i>R</i>\n" + table)


def test_headings_ids_and_the_table_of_contents_are_unchanged():
    source = "# a\n\n| x |\n|:-:|\n| y |\n\n## b\n"
    shown = ta(source, heading_ids=True)
    assert shown.startswith('<h1 id="a">a</h1>\n<table>') and shown.endswith('<h2 id="b">b</h2>\n')
    assert md.table_of_contents(source) == "- [a](#a)\n  - [b](#b)\n"


def test_the_option_does_not_leak_into_later_calls_or_other_helpers():
    assert ta(SOURCE) == TABLE
    assert md.markdown_to_html(SOURCE) != TABLE
    assert md._TABLE_ALIGNMENT.get() is False
    assert md._is_table_separator("|:-:|") is False
    assert any("table_alignment=True" in item for item in md.UNSUPPORTED["parser"])


def test_the_output_is_static():
    assert not STATIC_BANNED.search(ta(SOURCE + "\n" + GOLDEN["wide-japanese"]["source"]))


FRAGMENTS = [
    "| a | b |", "| 1 | 2 |", "|:--|:-:|", "|--:|---|", "| - | - |", "|:-x|", "| : |", "|---|---|", "para", "# h",
    "", "", "- l", "> q", "> [!NOTE]", "> |:-:|", ":::note", ":::", "```", "term", ": def", "[^1]: n", "|x|",
]


def documents(count: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return ["\n".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 12))) for _ in range(count)]


def test_property_only_aligned_or_short_delimiters_change_the_output_and_styles_sit_on_cells():
    cell = re.compile(r'<t[hd]( style="text-align:(?:left|center|right)")?>')
    seen = {"changed": 0, "same": 0}
    for source in documents(4000, 20261213):
        default = md.markdown_to_html(source)
        shown = ta(source)
        assert md.markdown_to_html(source, table_alignment=False) == default, repr(source)
        if shown == default:
            seen["same"] += 1
            continue
        seen["changed"] += 1
        assert re.search(r"^\s*(?:> )?\|[\s|:-]*(?::|(?<![-])-{1,2}(?![-]))", source, re.M), repr(source)
        assert shown.count("<table>") == shown.count("</table>") >= 1, repr(source)
        assert all(cell.fullmatch(tag) for tag in re.findall(r"<t[hd](?=[\s>])[^>]*>", shown)), repr(source)
    assert seen["changed"] > 100 and seen["same"] > 100, seen
