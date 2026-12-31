"""table_of_contents labels: headings with ``]`` link, and opt-in notation options show labels as the heading renders them."""
from __future__ import annotations

import html
import re

import pytest

B = chr(92)

import markdown as md

OPTIONS = dict(definition_lists=True, table_alignment=True, bracketed_spans=True, inline_marks=True,
               abbreviations=True, image_figures=True, ruby=True, captions=True)


def shown(toc: str, link_label_escapes: bool = False) -> list[tuple[str, str]]:
    """``(href, text)`` of each link the rendered table of contents holds."""
    rendered = md.markdown_to_html(toc, link_label_escapes=link_label_escapes)
    return [(href, html.unescape(re.sub(r"<[^>]+>", "", text)))
            for href, text in re.findall(r'<a href="([^"]*)">(.*?)</a>', rendered)]


def heading_texts(source: str, **options) -> list[str]:
    rendered = md.markdown_to_html(source, heading_ids=True, **options)
    return [html.unescape(re.sub(r"<[^>]+>", "", re.sub(r'<img [^>]*alt="([^"]*)"[^>]*>', r"\1", inner)))
            for inner in re.findall(r"<h[1-6](?: id=\"[^\"]*\")?>(.*?)</h[1-6]>", rendered)]


@pytest.mark.parametrize("source, label, slug", [
    ("# Title [x]", "Title [x]", "title-x"),
    ("# a [b] c", "a [b] c", "a-b-c"),
    ("# 日本語 [注] です", "日本語 [注] です", "日本語-注-です"),
    ("# x]", "x]", "x"),
    ("# `[x]`", "[x]", "x"),
    ("## 4. wraps a result in a `{\"results\": [...]}` envelope", '4. wraps a result in a {"results": [...]} envelope',
     "4-wraps-a-result-in-a-results--envelope"),
])
def test_a_heading_with_brackets_gets_a_working_toc_link(source, label, slug):
    toc = md.table_of_contents(source, rendered_labels=True)
    assert shown(toc, link_label_escapes=True) == [("#" + slug, label)]
    assert f'id="{slug}"' in md.markdown_to_html(source, heading_ids=True)


@pytest.mark.parametrize("source, label", [
    ("# `a[b]` & `*x*`", "a[b] & *x*"),
    ("# " + B + "[x" + B + "]", B + "[x" + B + "]"),
    ("# a " + B + "] b", "a " + B + "] b"),
    ("# [x", "[x"),
    ("# [x]", "[x]"),
    ("# snake_case_name", "snake_case_name"),
    ("# snake_case [x]", "snake_case [x]"),
    ("# a" + B + "_b", "a" + B + "_b"),
    ("# <b>&</b>", "<b>&</b>"),
    ("# a" + B + "*b*", "a" + B + "b"),
    ("# " + B * 2 + " [x]", B * 2 + " [x]"),
    ("# " + B * 2 + "x", B * 2 + "x"),
])
def test_every_toc_label_shows_exactly_the_heading_text_as_a_link(source, label):
    toc = md.table_of_contents(source, rendered_labels=True)
    links = shown(toc, link_label_escapes=True)
    assert len(links) == 1 and links[0][0].startswith("#")
    assert links[0][1] == label
    assert heading_texts(source) == [label]
    assert "<li><a " in md.markdown_to_html(toc, link_label_escapes=True)


def test_escaped_closing_bracket_in_a_link_label():
    assert md.markdown_to_html("[a\\]b](u)", link_label_escapes=True) == '<p><a href="u">a]b</a></p>\n'
    assert md.markdown_to_html('[a\\]b](u "t")', link_label_escapes=True) == '<p><a href="u" title="t">a]b</a></p>\n'
    assert md.markdown_to_html("[a\\\\]b](u)", link_label_escapes=True) == '<p><a href="u">a\\]b</a></p>\n'
    assert md.markdown_to_html("[a \\\\[b\\\\] c](u)", link_label_escapes=True) == '<p><a href="u">a \\[b\\] c</a></p>\n'
    # Links that rendered before keep their backslash before ``[``.
    assert md.markdown_to_html("[a \\[b](u)", link_label_escapes=True) == '<p><a href="u">a \\[b</a></p>\n'
    # A refused URL still shows the label text.
    assert md.markdown_to_html("[a\\] b](javascript:x)", link_label_escapes=True) == "<p>a] b</p>\n"
    # Images and reference links are unchanged.
    assert md.markdown_to_html("![a\\]b](u)", link_label_escapes=True) == "<p>![a\\]b](u)</p>\n"


@pytest.mark.parametrize("source, label", [
    ("# H^2^O", "H2O"),
    ("# ==mark== ~sub~ ++k++", "mark sub k"),
    ("# x^(n)^ 10^2.5^", "x(n) 102.5"),
    ("# [foo]{info} [b]{badge danger}", "foo b"),
    ("# {漢字|かんじ}", "漢字かんじ"),
    ("# `^2^` ^2^", "^2^ 2"),
    ("# `code [x]` [y]{info}", "code [x] y"),
    ("# **b^2^** [l](u) `c`", "b2 l c"),
    ("# ![a^2^](i.png) x^2^", "a^2^ x2"),
    ("# [x^2^](u)", "x^2^"),
    ("# [t {a|b}](u)", "t {a|b}"),
    ("# a^b、c^ d", "a^b、c^ d"),
    ("# [foo]{unknown}", "[foo]{unknown}"),
    ("# ~~s~~ ~t~", "s t"),
    ("# [**x**]{badge}", "x"),
    ("> [!NOTE]\n> # note ^2^", "note 2"),
    ("*[HTML]: Hyper\n\n# HTML ^2^", "HTML 2"),
    ("# [x] ^2^", "[x] 2"),
])
def test_notation_labels_follow_the_rendered_heading(source, label):
    toc = md.table_of_contents(source, **OPTIONS)
    assert [text for _, text in shown(toc, link_label_escapes=True)] == [label]
    assert heading_texts(source, **OPTIONS) == [label]
    targets = re.findall(r"\]\(#([^)]*)\)", toc)
    ids = re.findall(r'<h[1-6] id="([^"]*)"', md.markdown_to_html(source, heading_ids=True, **OPTIONS))
    assert targets == ids


NOTATION = ["# H^2^O", "# [foo]{info}", "# {漢字|かんじ}", "*[A]: b\n\n# A ==c==", "# `^x^` [y]{badge} ~z~"]


@pytest.mark.parametrize("source", NOTATION)
def test_default_labels_keep_notation_raw(source):
    assert md.table_of_contents(source) == md.table_of_contents(
        source, definition_lists=True, table_alignment=True, image_figures=True, captions=True,
        caption_labels={"table": "T"})


@pytest.mark.parametrize("source, option, label", [
    ("# H^2^O and ==m==", "inline_marks", "H2O and m"),
    ("# [x]{info} and [y]{badge}", "bracketed_spans", "x and y"),
    ("# {漢字|かんじ} ruby", "ruby", "漢字かんじ ruby"),
    ("*[HTML]: Hyper Text Markup Language" + chr(10) * 2 + "# HTML and ==m==", "abbreviations", "HTML and ==m=="),
])
def test_each_notation_option_alone_shows_the_label_as_the_heading_renders_it(source, option, label):
    options = {option: True}
    toc = md.table_of_contents(source, **options)
    assert [text for _, text in shown(toc, link_label_escapes=True)] == [label]
    assert heading_texts(source, **options) == [label]


def test_options_apply_one_at_a_time():
    assert md.table_of_contents("# H^2^O [x]{info} {a|b}", inline_marks=True) == "- [H2O \\[x\\]{info} {a|b}](#h2o-xinfo-ab)\n"
    assert md.table_of_contents("# H^2^O [x]{info} {a|b}", bracketed_spans=True) == "- [H^2^O x {a|b}](#h2o-xinfo-ab)\n"
    assert md.table_of_contents("# H^2^O [x]{info} {a|b}", ruby=True) == "- [H^2^O \\[x\\]{info} ab](#h2o-xinfo-ab)\n"


def test_caption_labels_need_captions_and_flags_are_restored():
    with pytest.raises(ValueError):
        md.table_of_contents("# a", caption_labels={"table": "T"})
    md.table_of_contents("# H^2^O", **OPTIONS)
    assert md.markdown_to_html("# H^2^O\n") == "<h1>H^2^O</h1>\n"
    assert not md._INLINE_MARKS.get() and not md._BRACKETED_SPANS.get() and not md._RUBY.get()


@pytest.mark.parametrize("source, toc", [
    ("# wow! ^2^ [x](u)", "- [wow! 2 x](#wow-2-x)\n"),
    ("# ![bad ^2^", "- [![bad 2](#bad-2)\n"),
    ("# [bad ^2^", "- [[bad 2](#bad-2)\n"),
    ("# [a] (b) ^2^", "- [\\[a\\] (b) 2](#a-b-2)\n"),
    ("# ![](i.png) ^2^", "- [ 2](#2)\n"),
    ("# [x `]{info} `y`", "- [x ` y](#x-info-y)\n"),
])
def test_notation_labels_with_literal_bangs_brackets_and_code(source, toc):
    assert md.table_of_contents(source, inline_marks=True, bracketed_spans=True) == toc


def test_refused_script_content_and_unclosed_code():
    assert md.table_of_contents("# a^b c^ d", inline_marks=True) == "- [a^b c^ d](#ab-c-d)\n"
    assert md.table_of_contents("# `open ^2^ and ``x`` ^3^", inline_marks=True) == md.table_of_contents(
        "# `open ^2^ and ``x`` ^3^", inline_marks=True)


def test_a_heading_whose_text_is_empty_still_renders_without_a_dead_link():
    source = "# ![](i.png)"
    for raw_html in (False, True):
        assert md.table_of_contents(source, raw_html=raw_html) == ""
        assert md.markdown_to_html(source, raw_html=raw_html, heading_ids=True) == md.markdown_to_html(source, raw_html=raw_html)


def test_link_forms_outside_the_toc_keep_their_output():
    # An empty destination is not a link, and an empty title is allowed.
    assert md.markdown_to_html("[a]()") == "<p>[a]()</p>\n"
    assert md.markdown_to_html('[a](u "")') == '<p><a href="u">a</a></p>\n'
    # A label that holds ``]`` and ends with a backslash keeps that backslash.
    assert md.markdown_to_html("[a\\]b\\](u)", link_label_escapes=True) == "<p><a href=\"u\">a]b\\</a></p>\n"


def test_caption_labels_error_message_matches_markdown_to_html():
    with pytest.raises(ValueError, match="^caption_labels requires captions=True$"):
        md.table_of_contents("# a", caption_labels={"table": "T"})


def test_link_label_escape_scan_terminates():
    import subprocess
    import sys

    source = "[a" + B + "]b](u)"
    code = ("import markdown as m; print(repr(m.markdown_to_html(" + repr(source) + ", link_label_escapes=True))); "
            "print(repr(m.table_of_contents('# [x]')))")
    done = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=20,
                          cwd=str(__import__("pathlib").Path(md.__file__).resolve().parent))
    assert done.returncode == 0, done.stderr
    assert done.stdout.splitlines() == [repr('<p><a href="u">a]b</a></p>\n'), repr('- [\\[x\\]](#x)\n')]


# Ren's review of #269: default output must match origin/main byte for byte.
@pytest.mark.parametrize("source, expected", [
    ("[a " + B + "] b](u)", "<p>[a " + B + "] b](u)</p>\n"),
    ("[see " + B + "]](https://example.com)", "<p>[see " + B + "]](https://example.com)</p>\n"),
    ("[" + B + "]](u)", "<p>[" + B + "]](u)</p>\n"),
    ("[a " + B * 2 + "] b](u)", "<p>[a " + B * 2 + "] b](u)</p>\n"),
])
def test_default_link_rendering_matches_main_for_escaped_closing_brackets(source, expected):
    assert md.markdown_to_html(source) == expected
    assert md.markdown_to_html(source, link_label_escapes=False) == expected


@pytest.mark.parametrize("source, expected", [
    ("# snake_case_name", "- [snake" + B + "_case" + B + "_name](#snake_case_name)\n"),
    ('## "quoted" & <tag>', '- ["quoted" &amp; &lt;tag&gt;](#quoted--tag)\n'),
    ("# `<!-- sample -->`", "- [&lt;!-- sample --&gt;](#---sample---)\n"),
])
def test_default_toc_output_matches_main(source, expected):
    assert md.table_of_contents(source) == expected
    assert md.table_of_contents(source, rendered_labels=False) == expected


def test_link_label_escapes_flag_is_restored():
    md.markdown_to_html("[a" + B + "]b](u)", link_label_escapes=True)
    assert not md._LINK_LABEL_ESCAPES.get()
    assert md.markdown_to_html("[a" + B + "]b](u)") == "<p>[a" + B + "]b](u)</p>\n"


def test_link_label_escapes_keeps_code_images_spans_and_link_forms():
    on = {"link_label_escapes": True}
    assert md.markdown_to_html("`a` [x" + B + "]y](u)", **on) == '<p><code>a</code> <a href="u">x]y</a></p>\n'
    assert md.markdown_to_html("![i](p) [x" + B + "]y](u)", **on) == '<p><img src="p" alt="i" /> <a href="u">x]y</a></p>\n'
    assert md.markdown_to_html("[a" + B + "]b](u) and `c]`", **on) == '<p><a href="u">a]b</a> and <code>c]</code></p>\n'
    assert md.markdown_to_html("[x" + B + "]y]()", **on) == "<p>[x" + B + "]y]()</p>\n"
    assert md.markdown_to_html('[x' + B + ']y](u "")', **on) == '<p><a href="u">x]y</a></p>\n'
    assert md.markdown_to_html("[](u)", **on) == '<p><a href="u"></a></p>\n'
    assert md.markdown_to_html('[x]{info} [a' + B + ']b](u)', **on, bracketed_spans=True) == (
        '<p><span class="md-tone-info">x</span> <a href="u">a]b</a></p>\n')
    assert md.markdown_to_html('[x]{info} [a' + B + ']b](u)', **on) == '<p>[x]{info} <a href="u">a]b</a></p>\n'


def test_link_label_escapes_keeps_every_bracketed_span_form():
    on = {"link_label_escapes": True, "bracketed_spans": True}
    span = lambda text, classes: '<span class="' + classes + '">' + text + '</span>'
    cases = {
        "[x]{info}": span("x", "md-tone-info"),
        "[x]{badge}": span("x", "md-badge"),
        "[x]{badge info}": span("x", "md-badge md-tone-info"),
        "[x]{info badge}": span("x", "md-tone-info md-badge"),
        "[]{info}": "[]{info}",
        "[x]{ info }": span("x", "md-tone-info"),
        "[x]{neutral}": span("x", "md-tone-neutral"),
        "[x]{badge neutral}": span("x", "md-badge md-tone-neutral"),
        "[x]{neutral badge}": span("x", "md-tone-neutral md-badge"),
    }
    for source, expected in cases.items():
        assert md.markdown_to_html(source, **on) == "<p>" + expected + "</p>\n", source
        assert md.markdown_to_html(source, **on) == md.markdown_to_html(source, bracketed_spans=True), source


def test_rendered_label_escapes_asterisk_before_closing_bracket():
    toc = md.table_of_contents("# 2 * 3 ] 4", rendered_labels=True)
    assert toc == "- [2 " + B + "* 3 " + B + "] 4](#2--3--4)\n"
    assert shown(toc, link_label_escapes=True) == [("#2--3--4", "2 * 3 ] 4")]


# Ren's review of #272: calls that pass definition_lists, table_alignment, image_figures or captions
# keep the labels they produced on main after #269 (rendered heading text).
MAIN_LABELS = {
    '## "quoted" & <tag>': '- ["quoted" & <tag>](#quoted--tag)\n',
    "# snake_case_name": "- [snake_case_name](#snake_case_name)\n",
    "# `<!-- sample -->`": "- [<!-- sample -->](#---sample---)\n",
    "# Title [x]": "- [Title " + B + "[x" + B + "]](#title-x)\n",
}
MAIN_OPTION_CALLS = [
    {"definition_lists": True},
    {"table_alignment": True},
    {"image_figures": True},
    {"captions": True},
    {"captions": True, "caption_labels": {"table": "T", "figure": "F"}},
    {"definition_lists": True, "table_alignment": True, "image_figures": True, "captions": True},
    {"definition_lists": True, "bracketed_spans": True},
    {"captions": True, "ruby": True},
    {"image_figures": True, "abbreviations": True, "inline_marks": True},
    {"bracketed_spans": True},
    {"inline_marks": True},
    {"abbreviations": True},
    {"ruby": True},
]


@pytest.mark.parametrize("options", MAIN_OPTION_CALLS)
@pytest.mark.parametrize("source", list(MAIN_LABELS))
def test_option_calls_keep_main_toc_labels(source, options):
    assert md.table_of_contents(source, **options) == MAIN_LABELS[source]


def test_options_passed_as_false_keep_default_toc_labels():
    off = {"definition_lists": False, "table_alignment": False, "image_figures": False, "captions": False}
    assert md.table_of_contents('## "quoted" & <tag>', **off) == '- ["quoted" &amp; &lt;tag&gt;](#quoted--tag)\n'
    assert md.table_of_contents("# snake_case_name", **off) == "- [snake" + B + "_case" + B + "_name](#snake_case_name)\n"
