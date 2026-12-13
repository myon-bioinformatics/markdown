"""🖼️ markdown_to_html(image_figures=True): a paragraph that is one titled image becomes <figure> + <figcaption>; without the option the output is unchanged."""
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
GOLDEN = json.loads((ROOT / "tests/fixtures/image_figures_golden.json").read_text(encoding="utf-8"))["cases"]
HEADING_GOLDEN = json.loads((ROOT / "tests/fixtures/heading_ids_golden.json").read_text(encoding="utf-8"))["cases"]
SOURCE = '![alt](a.png "cap")\n'
FIGURE = '<figure><img src="a.png" alt="alt" title="cap" /><figcaption>cap</figcaption></figure>\n'
STATIC_BANNED = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.I)


def fig(source: str, **options) -> str:
    return md.markdown_to_html(source, image_figures=True, **options)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def test_the_default_output_is_unchanged_and_the_option_is_off_by_default():
    plain = '<p><img src="a.png" alt="alt" title="cap" /></p>\n'
    assert md.markdown_to_html(SOURCE) == plain
    assert md.markdown_to_html(SOURCE, image_figures=False) == plain
    assert md.markdown_to_html(SOURCE, raw_html=True) == plain
    assert md.markdown_to_html(SOURCE, definition_lists=True) == plain


@pytest.mark.parametrize("case", sorted(GOLDEN))
def test_the_golden_corpus_is_byte_identical_without_the_option(case):
    source = GOLDEN[case]["source"]
    assert sha(md.markdown_to_html(source)) == GOLDEN[case]["sha256"]
    assert sha(md.markdown_to_html(source, image_figures=False)) == GOLDEN[case]["sha256"]


@pytest.mark.parametrize("case", sorted(HEADING_GOLDEN))
def test_documents_without_a_lone_titled_image_render_the_same_with_the_option(case):
    source = HEADING_GOLDEN[case]["source"]
    assert md.markdown_to_html(source) == HEADING_GOLDEN[case]["html"]
    if not re.search(r'^\s*!\[[^\]]*\]\([^)\s]+\s+"[^"]+"\)\s*$', source, re.M):
        assert fig(source) == HEADING_GOLDEN[case]["html"]


def test_a_lone_titled_image_becomes_a_figure():
    assert fig(SOURCE) == FIGURE
    assert fig("  ![図](画像.png \"説明\")  \n") == (
        '<figure><img src="画像.png" alt="図" title="説明" /><figcaption>説明</figcaption></figure>\n')


@pytest.mark.parametrize("source", [
    "![a](a.png)", '![a](a.png "")', '![a](a.png "c") x', 'x ![a](a.png "c")', '![a](a.png "c") ![b](b.png "d")',
    '![a](javascript:x "c")', '[![a](a.png "c")](https://e.com)', '![a](a.png "c")\nmore', 'more\n![a](a.png "c")',
    '- ![a](a.png "c")', '| x |\n| --- |\n| ![a](a.png "c") |', '# ![a](a.png "c")', '> ![a](a.png "c")', '![a][r]\n\n[r]: a.png "c"',
    '![a](a.png "c"', '![a(a.png "c")', '**![a](a.png "c")**', '`![a](a.png "c")`',
])
def test_anything_else_stays_as_before(source):
    assert fig(source) == md.markdown_to_html(source)
    assert "<figure>" not in fig(source)


def test_alt_and_caption_are_escaped():
    shown = fig('![<img src=x onerror=alert(1)>](a.png "<img src=x onerror=alert(1)> & \'q\'")\n')
    assert shown == ('<figure><img src="a.png" alt="&lt;img src=x onerror=alert(1)&gt;" '
                     'title="&lt;img src=x onerror=alert(1)&gt; &amp; &#x27;q&#x27;" />'
                     "<figcaption>&lt;img src=x onerror=alert(1)&gt; &amp; 'q'</figcaption></figure>\n")
    assert fig('![a](a.png "**not bold** `c`")\n').count("<figcaption>**not bold** `c`</figcaption>") == 1


def test_code_content_is_unchanged():
    assert fig('```\n![a](a.png "c")\n```\n') == md.markdown_to_html('```\n![a](a.png "c")\n```\n')


def test_the_option_reaches_alert_bodies_and_raw_html_runs():
    for source in ('> [!NOTE]\n> ![a](a.png "c")\n', ':::note\n![a](a.png "c")\n:::\n', ':::message\n![a](a.png "c")\n:::\n'):
        assert '<figure><img src="a.png" alt="a" title="c" /><figcaption>c</figcaption></figure>' in fig(source), source
        assert "<figure>" not in md.markdown_to_html(source)
    mixed = '<div markdown="1">\n\n![a](a.png "c")\n\n</div>\n\n![b](b.png "d &copy;")\n'
    assert fig(mixed, raw_html=True) == (
        '<div>\n<figure><img src="a.png" alt="a" title="c" /><figcaption>c</figcaption></figure>\n</div>\n'
        '<figure><img src="b.png" alt="b" title="d &copy;" /><figcaption>d &copy;</figcaption></figure>\n')


def test_the_other_options_still_apply_with_image_figures():
    assert fig("# h\n\n" + SOURCE, heading_ids=True, reserved_ids=["h"]) == '<h1 id="h-1">h</h1>\n' + FIGURE
    assert fig("# h {#k}\n\n" + SOURCE, attr_list=True) == '<h1 id="k">h</h1>\n' + FIGURE
    assert fig("term\n: def\n\n" + SOURCE, definition_lists=True) == "<dl>\n<dt>term</dt>\n<dd>def</dd>\n</dl>\n" + FIGURE
    assert fig("```x\n" + SOURCE + "```\n\n" + SOURCE, fence_renderers={"x": lambda code: "<i>R</i>"}) == "<i>R</i>\n" + FIGURE


def test_paragraphs_around_a_figure_and_lists_are_closed():
    assert fig("a\n\n" + SOURCE + "\nb\n") == "<p>a</p>\n" + FIGURE + "<p>b</p>\n"
    assert fig("- x\n\n" + SOURCE) == "<ul>\n<li>x</li>\n</ul>\n" + FIGURE


def test_the_option_does_not_leak_into_later_calls():
    assert fig(SOURCE) == FIGURE
    assert md.markdown_to_html(SOURCE) != FIGURE
    assert md._IMAGE_FIGURES.get() is False


def test_the_output_is_static():
    assert not STATIC_BANNED.search(fig("".join(case["source"] for case in GOLDEN.values())))


FRAGMENTS = ['![a](a.png "c")', "![a](a.png)", '  ![b](b.png "説明")', "text", "", "", "# h", "- l", "> q", "> [!NOTE]", ":::note", ":::",
             "```", "| a |", "| --- |", "[^1]: n", '[![a](a.png "c")](u)', '![a](javascript:x "c")']


def documents(count: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return ["\n".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 10))) for _ in range(count)]


def test_property_each_figure_replaces_exactly_one_paragraph_with_the_same_img():
    seen = {"changed": 0, "same": 0}
    for source in documents(4000, 20261213):
        default = md.markdown_to_html(source)
        shown = fig(source)
        assert md.markdown_to_html(source, image_figures=False) == default, repr(source)
        if shown == default:
            seen["same"] += 1
            continue
        seen["changed"] += 1
        back = re.sub(r"<figure>(<img [^>]*/>)<figcaption>[^<]*</figcaption></figure>", r"<p>\1</p>", shown)
        assert back == default, repr(source)
    assert seen["changed"] > 100 and seen["same"] > 100, seen


def test_table_alignment_passes_through_with_image_figures():
    shown = fig("| a |\n|:-:|\n| x |\n\n" + SOURCE, table_alignment=True)
    assert '<th style="text-align:center">a</th>' in shown and shown.endswith(FIGURE)


def test_bracketed_spans_passes_through_with_image_figures():
    assert fig('![a](i.png "cap")\n\n[x]{.info}\n', bracketed_spans=True) == '<figure><img src="i.png" alt="a" title="cap" /><figcaption>cap</figcaption></figure>\n<p><span class="md-tone md-tone-info">x</span></p>\n'


def test_inline_marks_passes_through_with_image_figures():
    assert fig('![a](i.png "cap")\n\n==x==\n', inline_marks=True) == '<figure><img src="i.png" alt="a" title="cap" /><figcaption>cap</figcaption></figure>\n<p><mark>x</mark></p>\n'


def test_abbreviations_passes_through_with_image_figures():
    assert fig('*[HTML]: HyperText\n\n![a](i.png "cap")\n\nHTML\n', abbreviations=True) == '<figure><img src="i.png" alt="a" title="cap" /><figcaption>cap</figcaption></figure>\n<p><abbr title="HyperText">HTML</abbr></p>\n'
