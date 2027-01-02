"""🔤 markdown_to_html(abbreviations=True): *[TERM]: title lines wrap the term in <abbr title>; without the option the output is unchanged."""
from __future__ import annotations

import random
import re
from pathlib import Path

import pytest

import markdown as md
from scripts.markdown_support import STATIC_BANNED, golden, sha

ROOT = Path(__file__).resolve().parents[1]
# SHA-256 of markdown_to_html(source) on origin/main before the option existed (see "origin_main").
GOLDEN = golden("abbreviations")
HEADING_GOLDEN = golden("heading_ids")
SOURCE = "*[HTML]: HyperText Markup Language\n\nHTML と HTMLを XHTML HTMLX\n"
ABBR = '<abbr title="HyperText Markup Language">HTML</abbr>'


def ab(source: str, **options) -> str:
    return md.markdown_to_html(source, abbreviations=True, **options)


def test_the_default_output_is_unchanged_and_the_option_is_off_by_default():
    plain = "<p>*[HTML]: HyperText Markup Language</p>\n<p>HTML と HTMLを XHTML HTMLX</p>\n"
    assert md.markdown_to_html(SOURCE) == plain
    assert md.markdown_to_html(SOURCE, abbreviations=False) == plain
    assert md.markdown_to_html(SOURCE, raw_html=True) == plain
    assert md.markdown_to_html(SOURCE, definition_lists=True) == plain


@pytest.mark.parametrize("case", sorted(GOLDEN))
def test_the_golden_corpus_is_byte_identical_without_the_option(case):
    source = GOLDEN[case]["source"]
    assert sha(md.markdown_to_html(source)) == GOLDEN[case]["sha256"]
    assert sha(md.markdown_to_html(source, abbreviations=False)) == GOLDEN[case]["sha256"]


@pytest.mark.parametrize("case", sorted(HEADING_GOLDEN))
def test_documents_without_a_definition_render_the_same_with_the_option(case):
    source = HEADING_GOLDEN[case]["source"]
    assert md.markdown_to_html(source) == HEADING_GOLDEN[case]["html"]
    if not re.search(r"^\*\[", source, re.M):
        assert ab(source) == HEADING_GOLDEN[case]["html"]


def test_a_definition_wraps_terms_and_is_removed():
    assert ab(SOURCE) == f"<p>{ABBR} と {ABBR}を XHTML HTMLX</p>\n"


def test_without_a_definition_nothing_changes():
    for source in ("HTML only\n", "*[A]:\n\nA\n", "*[ A]: b\n\nA\n", "*[A ]: b\n\nA\n", "*[]: b\n", " *[A]: b\n\nA\n", "* [A]: b\n",
                   "> *[A]: b\n\nA\n", "*[A]:   \n\nA\n", "*[A] : b\n\nA\n"):
        assert ab(source) == md.markdown_to_html(source), source


def test_longest_terms_first_and_the_first_definition_wins():
    assert ab("*[HTML]: a\n*[HTML5]: b\n*[HTML]: c\n\nHTML5 HTML\n") == '<p><abbr title="b">HTML5</abbr> <abbr title="a">HTML</abbr></p>\n'
    assert ab("*[C++]: c\n*[a.b]: d\n\nC++ axb a.b\n") == '<p><abbr title="c">C++</abbr> axb <abbr title="d">a.b</abbr></p>\n'


def test_boundaries_apply_only_to_ascii_word_edges():
    assert ab("*[厚労省]: 厚生労働省\n\n元厚労省の発表\n") == '<p>元<abbr title="厚生労働省">厚労省</abbr>の発表</p>\n'
    assert ab("*[AI]: x\n\nAI、AIの _AI AI_ 1AI AI1 (AI)\n") == (
        '<p><abbr title="x">AI</abbr>、<abbr title="x">AI</abbr>の _AI AI_ 1AI AI1 (<abbr title="x">AI</abbr>)</p>\n')
    assert ab("*[ai]: x\n\nAI ai\n") == '<p>AI <abbr title="x">ai</abbr></p>\n'


def test_definition_spacing_and_symbol_edges():
    assert ab("*[A]: b c  \t\n\nA\n") == '<p><abbr title="b c">A</abbr></p>\n'
    assert ab("*[A]:b\n\nA\n") == '<p><abbr title="b">A</abbr></p>\n'
    assert ab("*[C++]: c\n\nC++x xC++\n") == '<p><abbr title="c">C++</abbr>x xC++</p>\n'
    assert ab("*[.NET]: n\n\nA.NET .NETs\n") == '<p>A<abbr title="n">.NET</abbr> .NETs</p>\n'


def test_a_definition_line_between_lines_joins_them():
    assert ab("para\n*[A]: b\nnext A\n") == '<p>para next <abbr title="b">A</abbr></p>\n'


def test_titles_and_terms_are_escaped():
    assert ab("*[A]: <img src=x onerror=alert(1)> \"q\" & 'p'\n\nA\n") == (
        '<p><abbr title="&lt;img src=x onerror=alert(1)&gt; &quot;q&quot; &amp; &#x27;p&#x27;">A</abbr></p>\n')
    assert ab("*[<b>]: bold tag\n\n<b> x\n") == '<p><abbr title="bold tag">&lt;b&gt;</abbr> x</p>\n'


def test_code_links_and_fences_are_untouched_and_emphasis_nests():
    assert ab("*[A]: b\n\n`A` [A](https://e.com/A) ![A](A.png) <https://e.com/A> **A** *A*\n") == (
        '<p><code>A</code> <a href="https://e.com/A">A</a> <img src="A.png" alt="A" /> '
        '<a href="https://e.com/A">https://e.com/A</a> <strong><abbr title="b">A</abbr></strong> <em><abbr title="b">A</abbr></em></p>\n')
    assert ab("```\n*[A]: b\nA\n```\n\n*[A]: c\n\nA\n") == '<pre><code>*[A]: b\nA\n</code></pre>\n<p><abbr title="c">A</abbr></p>\n'


def test_terms_never_break_internal_placeholders():
    assert ab("*[PH0]: x\n*[PH]: y\n\n`a` PH0 [^1]\n\n[^1]: PH\n") == (
        '<p><code>a</code> <abbr title="x">PH0</abbr> <sup class="footnote-ref"><a href="#fn-1" id="fnref-1">1</a></sup></p>\n'
        '<section class="footnotes">\n<ol>\n<li id="fn-1"><abbr title="y">PH</abbr> <a href="#fnref-1" class="footnote-backref">↩</a></li>\n'
        "</ol>\n</section>\n")


def test_terms_in_tables_lists_headings_and_alert_titles():
    assert "<td><abbr" in ab("*[A]: b\n\n| x |\n| --- |\n| A |\n")
    assert ab("*[A]: b\n- A\n") == '<ul>\n<li><abbr title="b">A</abbr></li>\n</ul>\n'
    assert '<p class="markdown-alert-title"><abbr title="b">A</abbr></p>' in ab("*[A]: b\n\n> [!faq] A\n> x\n")


def test_the_option_reaches_alert_bodies_and_raw_html_runs():
    for source in ("> [!NOTE]\n> HTML\n\n*[HTML]: H\n", ":::note\nHTML\n:::\n\n*[HTML]: H\n", ":::details S\nHTML\n:::\n*[HTML]: H\n",
                   ":::note\n*[HTML]: H\nHTML\n:::\n"):
        assert '<abbr title="H">HTML</abbr>' in ab(source), source
        assert "<abbr" not in md.markdown_to_html(source)
    mixed = '<div markdown="1">\n\nHTML\n\n</div>\n\n*[HTML]: H\n'
    assert ab(mixed, raw_html=True) == '<div>\n<p><abbr title="H">HTML</abbr></p>\n</div>\n'


def test_heading_ids_and_the_table_of_contents_are_unchanged():
    source = "# HTML\n\n*[HTML]: H\n\n## b\n"
    assert ab(source, heading_ids=True) == '<h1 id="html"><abbr title="H">HTML</abbr></h1>\n<h2 id="b">b</h2>\n'
    assert md.table_of_contents(source) == "- [HTML](#html)\n  - [b](#b)\n"


def test_the_other_options_still_apply_with_abbreviations():
    assert ab("# h {#k}\n\n*[A]: b\n\nA\n", attr_list=True) == '<h1 id="k">h</h1>\n<p><abbr title="b">A</abbr></p>\n'
    assert ab("*[A]: b\n\nA\n: A\n", definition_lists=True) == (
        '<dl>\n<dt><abbr title="b">A</abbr></dt>\n<dd><abbr title="b">A</abbr></dd>\n</dl>\n')
    assert ab("*[A]: b\n\n```x\nA\n```\n\nA\n", fence_renderers={"x": lambda code: "<i>" + code + "</i>"}) == (
        '<i>A</i>\n<p><abbr title="b">A</abbr></p>\n')


def test_the_option_does_not_leak_into_later_calls():
    assert "<abbr" in ab(SOURCE)
    assert "<abbr" not in md.markdown_to_html("HTML\n")
    assert md._ABBREVIATIONS.get() is None


def test_the_output_is_static():
    assert not STATIC_BANNED.search(ab("".join(case["source"] for case in GOLDEN.values())))


FRAGMENTS = ["*[A]: alpha", "*[BC]: beta", "*[漢字]: kanji", "A", "BC", "ABC", "漢字の", "`A`", "[A](https://e.com)", "**A**", "",
             "# A", "- A", "> A", "> [!NOTE]", ":::note", ":::", "```", "| A |", "| --- |", "[^1]", "[^1]: A", "*[A]:"]


def documents(count: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return ["\n".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 12))) for _ in range(count)]


def test_property_only_documents_with_a_definition_change_and_removing_abbr_tags_gives_text_without_definitions():
    seen = {"changed": 0, "same": 0}
    for source in documents(4000, 20261213):
        default = md.markdown_to_html(source)
        shown = ab(source)
        assert md.markdown_to_html(source, abbreviations=False) == default, repr(source)
        if shown == default:
            seen["same"] += 1
            continue
        seen["changed"] += 1
        assert re.search(r"^\*\[[^\]]+\]:[ \t]*\S", source, re.M), repr(source)
        assert shown.count("<abbr") == shown.count("</abbr>"), repr(source)
        assert "*[A]: alpha" not in shown and "*[BC]: beta" not in shown or "<code>" in shown, repr(source)
    assert seen["changed"] > 100 and seen["same"] > 100, seen


def test_table_alignment_passes_through_with_abbreviations():
    shown = ab("*[A]: b\n\n| x |\n|:-:|\n| A |\n", table_alignment=True)
    assert '<td style="text-align:center"><abbr title="b">A</abbr></td>' in shown


def test_bracketed_spans_passes_through_with_abbreviations():
    assert ab('*[HTML]: HyperText\n\n[HTML]{info}\n', bracketed_spans=True) == '<p><span class="md-tone-info"><abbr title="HyperText">HTML</abbr></span></p>\n'


def test_inline_marks_passes_through_with_abbreviations():
    assert ab('*[HTML]: HyperText\n\n==HTML== and ++HTML++\n', inline_marks=True) == '<p><mark><abbr title="HyperText">HTML</abbr></mark> and <kbd><abbr title="HyperText">HTML</abbr></kbd></p>\n'

def test_native_feature_golden_registry_preserves_all_suites_and_refuses_bad_rows(tmp_path):
    import copy
    from scripts.markdown_support import FEATURE_GOLDENS, feature_goldens, json_structure

    original = feature_goldens()
    assert len(original) == 7 and sum(map(len, original.values())) == 85
    assert original["abbreviations"] == GOLDEN
    base = json_structure.parse_toon(FEATURE_GOLDENS.read_bytes())
    assert base["origin_main"] == "88dc950491fd2923275e0947f1cb15de83b87bac"
    src = tmp_path / "feature.toon"
    for edit in (lambda d: d.update(origin_main="not a commit"),
                 lambda d: d["rows"].append(copy.deepcopy(d["rows"][0])),
                 lambda d: d["rows"][0].update(sha256="wrong"),
                 lambda d: d["rows"][0].update(suite="unknown"),
                 lambda d: d["rows"][0].update(source=7),
                 lambda d: d.update(rows=[r for r in d["rows"] if r["suite"] != "ruby"])):
        bad = copy.deepcopy(base)
        edit(bad)
        src.write_text(json_structure.dump_toon(bad), encoding="utf-8")
        with pytest.raises(ValueError):
            feature_goldens(src)
