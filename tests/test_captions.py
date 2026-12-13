"""🔢 markdown_to_html(captions=True): Table: / Figure: lines become numbered <caption> / <figcaption>; without the option the output is unchanged."""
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
GOLDEN = json.loads((ROOT / "tests/fixtures/captions_golden.json").read_text(encoding="utf-8"))["cases"]
HEADING_GOLDEN = json.loads((ROOT / "tests/fixtures/heading_ids_golden.json").read_text(encoding="utf-8"))["cases"]
TABLE = "| a |\n| --- |\n| 1 |\n"
TABLE_HTML = "<table>\n<thead>\n<tr><th>a</th></tr>\n</thead>\n<tbody>\n<tr><td>1</td></tr>\n</tbody>\n</table>\n"
STATIC_BANNED = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.I)


def cap(source: str, **options) -> str:
    return md.markdown_to_html(source, captions=True, **options)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def captioned(number: int, text: str, label: str = "表") -> str:
    return TABLE_HTML.replace("<table>\n", f"<table>\n<caption>{label}{number}\u3000{text}</caption>\n")


def test_the_default_output_is_unchanged_and_the_option_is_off_by_default():
    source = TABLE + "Table: 比較\n\n![a](a.png)\nFigure: 図\n"
    plain = TABLE_HTML + '<p>Table: 比較</p>\n<p><img src="a.png" alt="a" /> Figure: 図</p>\n'
    assert md.markdown_to_html(source) == plain
    assert md.markdown_to_html(source, captions=False) == plain
    assert md.markdown_to_html(source, raw_html=True) == plain
    assert md.markdown_to_html(source, image_figures=True) == plain


@pytest.mark.parametrize("case", sorted(GOLDEN))
def test_the_golden_corpus_is_byte_identical_without_the_option(case):
    source = GOLDEN[case]["source"]
    assert sha(md.markdown_to_html(source)) == GOLDEN[case]["sha256"]
    assert sha(md.markdown_to_html(source, captions=False)) == GOLDEN[case]["sha256"]


@pytest.mark.parametrize("case", sorted(HEADING_GOLDEN))
def test_documents_without_caption_lines_render_the_same_with_the_option(case):
    source = HEADING_GOLDEN[case]["source"]
    assert md.markdown_to_html(source) == HEADING_GOLDEN[case]["html"]
    if not re.search(r"^(Table|Figure):", source, re.M):
        assert cap(source) == HEADING_GOLDEN[case]["html"]


def test_a_table_caption_and_a_figure_caption():
    assert cap(TABLE + "Table: 比較\n") == captioned(1, "比較")
    assert cap("![a](a.png)\nFigure: 図の説明\n") == '<figure><img src="a.png" alt="a" /><figcaption>図1\u3000図の説明</figcaption></figure>\n'


def test_tables_and_figures_are_numbered_separately_in_document_order():
    source = (TABLE + "Table: t1\n\n![a](a.png)\nFigure: f1\n\n" + TABLE + "Table: t2\n\n"
              "> [!NOTE]\n> ![b](b.png)\n> Figure: f2\n\n:::note\n" + TABLE + "Table: t3\n:::\n\n![c](c.png)\nFigure: f3\n")
    shown = cap(source)
    assert re.findall(r"<caption>(表\d)\u3000(t\d)</caption>", shown) == [("表1", "t1"), ("表2", "t2"), ("表3", "t3")]
    assert re.findall(r"<figcaption>(図\d)\u3000(f\d)</figcaption>", shown) == [("図1", "f1"), ("図2", "f2"), ("図3", "f3")]
    assert re.findall(r"<figcaption>(図\d)", cap(source)) == ["図1", "図2", "図3"]


def test_numbering_restarts_per_call_and_does_not_leak():
    assert cap(TABLE + "Table: x\n") == cap(TABLE + "Table: x\n") == captioned(1, "x")
    assert md._CAPTIONS.get() is None
    assert md.markdown_to_html(TABLE + "Table: x\n") == TABLE_HTML + "<p>Table: x</p>\n"


def test_caption_text_gets_inline_rendering_and_escaping_and_a_pipe_is_not_a_row():
    assert cap(TABLE + "Table: **太字** `c` | <img src=x onerror=alert(1)>\n") == captioned(
        1, "<strong>太字</strong> <code>c</code> | &lt;img src=x onerror=alert(1)&gt;")
    assert cap(TABLE + "Table:   spaced   \n") == captioned(1, "spaced")


@pytest.mark.parametrize("source", [
    "Table: alone\n", "Figure: alone\n", TABLE + "\nTable: no\n", "![a](a.png)\n\nFigure: no\n", TABLE + "table: no\n",
    TABLE + "Table:\n", TABLE + "Table:   \n", TABLE + "Table: \t \n", TABLE + "Table:no\n", "![a](a.png)\nfigure: no\n", "```\ncode\n```\nFigure: no\n", "![a](javascript:x)\nFigure: no\n",
    "text\n![a](a.png)\nFigure: no\n", "![a](a.png) x\nFigure: no\n", "![a](a.png)\nTable: no\n", TABLE + "Figure: no\n",
    "- ![a](a.png)\nFigure: no\n", "[![a](a.png)](https://e.com)\nFigure: no\n", "![a][r]\nFigure: no\n\n[r]: a.png\n",
    " Table: x\n", "```\n| a |\n| --- |\nTable: in code\n```\n",
])
def test_caption_lines_anywhere_else_stay_as_before(source):
    assert cap(source) == md.markdown_to_html(source)
    assert "<caption>" not in cap(source) and "<figcaption>" not in cap(source)


def test_the_line_after_a_caption_is_kept_and_indented_images_count():
    assert cap(TABLE + "Table: x\nafter\n") == captioned(1, "x") + "<p>after</p>\n"
    assert cap("![a](a.png)\nFigure: y\nafter\n") == (
        '<figure><img src="a.png" alt="a" /><figcaption>図1\u3000y</figcaption></figure>\n<p>after</p>\n')
    assert cap("  ![a](a.png)  \nFigure: y\n") == '<figure><img src="a.png" alt="a" /><figcaption>図1\u3000y</figcaption></figure>\n'
    assert cap("```x\nq\n```\nFigure: z\nafter\n", fence_renderers={"x": lambda code: "<svg/>"}) == (
        "<figure><svg/><figcaption>図1\u3000z</figcaption></figure>\n<p>after</p>\n")


def test_a_fence_renderer_figure_takes_a_caption():
    renderers = {"x": lambda code: "<svg>" + code + "</svg>"}
    assert cap("```x\nq\n```\nFigure: 図\n", fence_renderers=renderers) == "<figure><svg>q</svg><figcaption>図1\u3000図</figcaption></figure>\n"
    assert cap("```x\nq\n```\n\nFigure: no\n", fence_renderers=renderers) == "<svg>q</svg>\n<p>Figure: no</p>\n"
    shown = cap('<div markdown="1">\n\n```x\nq\n```\nFigure: a\n\n</div>\n\n![b](b.png)\nFigure: b\n', raw_html=True, fence_renderers=renderers)
    assert shown == ('<div>\n<figure><svg>q</svg><figcaption>図1\u3000a</figcaption></figure>\n</div>\n'
                     '<figure><img src="b.png" alt="b" /><figcaption>図2\u3000b</figcaption></figure>\n')


def test_custom_labels_and_their_validation():
    labels = {"table": "Table", "figure": " Fig "}
    assert cap(TABLE + "Table: x\n", caption_labels=labels) == TABLE_HTML.replace(
        "<table>\n", "<table>\n<caption>Table 1. x</caption>\n")
    assert "<figcaption>Fig 1. y</figcaption>" in cap("![a](a.png)\nFigure: y\n", caption_labels=labels)
    assert cap(TABLE + "Table: x\n", caption_labels={"table": "<表>"}) == TABLE_HTML.replace("<table>\n", "<table>\n<caption>&lt;表&gt; 1. x</caption>\n")
    assert "<figcaption>図1" in cap("![a](a.png)\nFigure: y\n", caption_labels={"table": "T"})
    for bad in ({"chart": "C"}, {"table": ""}, {"table": "  "}, {"figure": 3}):
        with pytest.raises(ValueError, match='^caption_labels takes non-empty "table" / "figure" labels$'):
            cap(TABLE, caption_labels=bad)
    with pytest.raises(ValueError, match=r"^caption_labels requires captions=True$"):
        md.markdown_to_html(TABLE, caption_labels={"table": "T"})


def test_captions_win_over_image_figures():
    source = '![a](a.png "title")\nFigure: numbered\n\n![b](b.png "only title")\n'
    assert cap(source, image_figures=True) == (
        '<figure><img src="a.png" alt="a" title="title" /><figcaption>図1\u3000numbered</figcaption></figure>\n'
        '<figure><img src="b.png" alt="b" title="only title" /><figcaption>only title</figcaption></figure>\n')
    assert cap(source) == (
        '<figure><img src="a.png" alt="a" title="title" /><figcaption>図1\u3000numbered</figcaption></figure>\n'
        '<p><img src="b.png" alt="b" title="only title" /></p>\n')


def test_the_other_options_still_apply_with_captions():
    assert cap("# h\n\n" + TABLE + "Table: x\n", heading_ids=True, reserved_ids=["h"]) == '<h1 id="h-1">h</h1>\n' + captioned(1, "x")
    assert cap("# h {#k}\n\n" + TABLE + "Table: x\n", attr_list=True) == '<h1 id="k">h</h1>\n' + captioned(1, "x")
    assert cap("t\n: d\n\n" + TABLE + "Table: x\n", definition_lists=True) == "<dl>\n<dt>t</dt>\n<dd>d</dd>\n</dl>\n" + captioned(1, "x")
    shown = cap("# a\n\n<div>x</div>\n\n" + TABLE + "Table: x\n\n## b\n\n" + TABLE + "Table: y\n", raw_html=True, heading_ids=True)
    assert re.findall(r"<caption>(表\d)", shown) == ["表1", "表2"]
    assert md.table_of_contents("# a\n\n" + TABLE + "Table: x\n\n## b\n") == "- [a](#a)\n  - [b](#b)\n"


def test_the_output_is_static():
    assert not STATIC_BANNED.search(cap("".join(case["source"] for case in GOLDEN.values())))


FRAGMENTS = ["| a |", "| --- |", "| 1 |", "Table: t", "Figure: f", "Table: t", "Figure: f", "![a](a.png)", "![a](a.png)", '![b](b.png "t")', "table: x", "text", "", "",
             "# h", "- l", "> q", "> [!NOTE]", "> ![a](a.png)", "> Figure: g", ":::note", ":::", "```", "[^1]: n"]


def documents(count: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return ["\n".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 12))) for _ in range(count)]


def test_property_numbers_run_from_one_without_gaps_and_only_caption_documents_change():
    seen = {"changed": 0, "same": 0}
    for source in documents(4000, 20261213):
        default = md.markdown_to_html(source)
        shown = cap(source)
        assert md.markdown_to_html(source, captions=False) == default, repr(source)
        if shown == default:
            seen["same"] += 1
            continue
        seen["changed"] += 1
        assert re.search(r"^(?:> )?(Table|Figure):", source, re.M), repr(source)
        for label in ("表", "図"):
            numbers = [int(n) for n in re.findall(label + r"(\d+)\u3000", shown)]
            assert numbers == list(range(1, len(numbers) + 1)), repr(source)
        assert shown.count("<figure>") == shown.count("</figure>"), repr(source)
    assert seen["changed"] > 30 and seen["same"] > 100, seen


def test_table_alignment_passes_through_with_captions():
    shown = cap("| a |\n|:-:|\n| 1 |\nTable: x\n", table_alignment=True)
    assert shown.startswith("<table>\n<caption>表1\u3000x</caption>\n<thead>\n<tr><th style=\"text-align:center\">a</th>")


def test_bracketed_spans_passes_through_with_captions():
    assert cap('| a |\n|---|\n| 1 |\nTable: [x]{.info}\n', bracketed_spans=True) == '<table>\n<caption>表1\u3000<span class="md-tone md-tone-info">x</span></caption>\n<thead>\n<tr><th>a</th></tr>\n</thead>\n<tbody>\n<tr><td>1</td></tr>\n</tbody>\n</table>\n'


def test_ruby_passes_through_with_captions():
    assert cap('| a |\n|---|\n| 1 |\nTable: {漢字|かんじ}\n', ruby=True) == '<table>\n<caption>表1\u3000<ruby>漢字<rt>かんじ</rt></ruby></caption>\n<thead>\n<tr><th>a</th></tr>\n</thead>\n<tbody>\n<tr><td>1</td></tr>\n</tbody>\n</table>\n'


def test_inline_marks_passes_through_with_captions():
    assert cap('| a |\n|---|\n| 1 |\nTable: ==x==\n', inline_marks=True) == '<table>\n<caption>表1\u3000<mark>x</mark></caption>\n<thead>\n<tr><th>a</th></tr>\n</thead>\n<tbody>\n<tr><td>1</td></tr>\n</tbody>\n</table>\n'


def test_abbreviations_passes_through_with_captions():
    assert cap('*[HTML]: HyperText\n\n| a |\n|---|\n| 1 |\nTable: HTML\n', abbreviations=True) == '<table>\n<caption>表1\u3000<abbr title="HyperText">HTML</abbr></caption>\n<thead>\n<tr><th>a</th></tr>\n</thead>\n<tbody>\n<tr><td>1</td></tr>\n</tbody>\n</table>\n'
