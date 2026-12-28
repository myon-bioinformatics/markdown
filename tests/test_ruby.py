"""🈁 markdown_to_html(ruby=True): {漢字|かんじ} becomes <ruby>漢字<rt>かんじ</rt></ruby>; without the option the output is unchanged."""
from __future__ import annotations

import random
import re
from pathlib import Path

import pytest

import markdown as md
from scripts.markdown_support import STATIC_BANNED, golden, sha

ROOT = Path(__file__).resolve().parents[1]
# SHA-256 of markdown_to_html(source) on origin/main before the option existed (see "origin_main").
GOLDEN = golden("ruby")
HEADING_GOLDEN = golden("heading_ids")
SOURCE = "{漢字|かんじ}を読む\n"
RUBY = "<p><ruby>漢字<rt>かんじ</rt></ruby>を読む</p>\n"


def rb(source: str, **options) -> str:
    return md.markdown_to_html(source, ruby=True, **options)


def test_the_default_output_is_unchanged_and_the_option_is_off_by_default():
    plain = "<p>{漢字|かんじ}を読む</p>\n"
    assert md.markdown_to_html(SOURCE) == plain
    assert md.markdown_to_html(SOURCE, ruby=False) == plain
    assert md.markdown_to_html(SOURCE, raw_html=True) == plain
    assert md.markdown_to_html(SOURCE, definition_lists=True) == plain


@pytest.mark.parametrize("case", sorted(GOLDEN))
def test_the_golden_corpus_is_byte_identical_without_the_option(case):
    source = GOLDEN[case]["source"]
    assert sha(md.markdown_to_html(source)) == GOLDEN[case]["sha256"]
    assert sha(md.markdown_to_html(source, ruby=False)) == GOLDEN[case]["sha256"]


@pytest.mark.parametrize("case", sorted(HEADING_GOLDEN))
def test_documents_without_ruby_render_the_same_with_the_option(case):
    source = HEADING_GOLDEN[case]["source"]
    assert md.markdown_to_html(source) == HEADING_GOLDEN[case]["html"]
    if not re.search(r"\{[^{}|\n]+\|[^{}|\n]+\}", source):
        assert rb(source) == HEADING_GOLDEN[case]["html"]


def test_ruby_and_nested_emphasis():
    assert rb(SOURCE) == RUBY
    assert rb("**{東京|とうきょう}** と *{大阪|おおさか}* ~~{京|きょう}~~ {a b|c d}") == (
        "<p><strong><ruby>東京<rt>とうきょう</rt></ruby></strong> と <em><ruby>大阪<rt>おおさか</rt></ruby></em> "
        "<del><ruby>京<rt>きょう</rt></ruby></del> <ruby>a b<rt>c d</rt></ruby></p>\n")
    assert rb("{a{b|c}") == "<p>{a<ruby>b<rt>c</rt></ruby></p>\n"
    assert rb("{日|に}{本|ほん}") == "<p><ruby>日<rt>に</rt></ruby><ruby>本<rt>ほん</rt></ruby></p>\n"


@pytest.mark.parametrize("source", [
    "{: .c|x}", "{#id|x}", "{.c|y}", "{ a|b}", "{a |b}", "{a| b}", "{a|b }", "{|b}", "{a|}", "{a|b|c}", "{a|b", "a|b}", "{a\n|b}",
    "{ab}", "{}", "{|}", "{\ta|b}", "{a|b\t}",
])
def test_attribute_lists_and_malformed_braces_stay_literal(source):
    assert rb(source) == md.markdown_to_html(source)
    assert "<ruby>" not in rb(source)


def test_code_links_images_and_fences_are_untouched():
    assert rb("`{a|b}` {`c`|d} [x](https://e.com/{a|b}) ![{a|b}](i.png)") == (
        '<p><code>{a|b}</code> {<code>c</code>|d} <a href="https://e.com/{a|b}">x</a> <img src="i.png" alt="{a|b}" /></p>\n')
    assert rb("```\n{a|b}\n```\n") == md.markdown_to_html("```\n{a|b}\n```\n")


def test_base_and_reading_are_escaped_text():
    assert rb("{<img src=x onerror=alert(1)>|<b>}") == "<p><ruby>&lt;img src=x onerror=alert(1)&gt;<rt>&lt;b&gt;</rt></ruby></p>\n"
    assert rb("{**a**|*b*}") == "<p><ruby>**a**<rt>*b*</rt></ruby></p>\n"
    assert rb("{a&b|c}") == "<p><ruby>a&amp;b<rt>c</rt></ruby></p>\n"


def test_ruby_in_lists_headings_alert_titles_and_not_in_table_cells():
    assert rb("- {漢|かん}\n") == "<ul>\n<li><ruby>漢<rt>かん</rt></ruby></li>\n</ul>\n"
    assert '<p class="markdown-alert-title"><ruby>漢<rt>かん</rt></ruby></p>' in rb("> [!faq] {漢|かん}\n> x\n")
    table = "| a |\n| --- |\n| {漢字|かんじ} |\n"
    assert rb(table) == md.markdown_to_html(table)


def test_the_option_reaches_alert_bodies_and_raw_html_runs():
    for source in ("> [!NOTE]\n> {漢|かん}\n", ":::note\n{漢|かん}\n:::\n", ":::message\n{漢|かん}\n:::\n", ":::details S\n{漢|かん}\n:::\n"):
        assert "<ruby>漢<rt>かん</rt></ruby>" in rb(source), source
        assert "<ruby>" not in md.markdown_to_html(source)
    mixed = '<div markdown="1">\n\n{漢|かん}\n\n</div>\n\n{字|じ}\n'
    assert rb(mixed, raw_html=True) == "<div>\n<p><ruby>漢<rt>かん</rt></ruby></p>\n</div>\n<p><ruby>字<rt>じ</rt></ruby></p>\n"


def test_heading_ids_and_the_table_of_contents_still_agree():
    source = "# {漢字|かんじ}\n"
    slug = re.search(r'id="([^"]+)"', md.markdown_to_html(source, heading_ids=True)).group(1)
    assert rb(source, heading_ids=True) == f'<h1 id="{slug}"><ruby>漢字<rt>かんじ</rt></ruby></h1>\n'
    assert f"(#{slug})" in md.table_of_contents(source)


def test_attribute_lists_keep_working_with_ruby():
    assert rb("# h {#id}\n\n{漢|かん} {: .c}\n", attr_list=True) == (
        md.markdown_to_html("# h {#id}\n\nX {: .c}\n", attr_list=True).replace("X", "<ruby>漢<rt>かん</rt></ruby>"))
    assert rb("{漢|かん}\n: {字|じ}\n", definition_lists=True) == (
        "<dl>\n<dt><ruby>漢<rt>かん</rt></ruby></dt>\n<dd><ruby>字<rt>じ</rt></ruby></dd>\n</dl>\n")
    assert rb("```x\n{a|b}\n```\n\n{a|b}\n", fence_renderers={"x": lambda code: "<i>" + code + "</i>"}) == (
        "<i>{a|b}</i>\n<p><ruby>a<rt>b</rt></ruby></p>\n")


def test_the_option_does_not_leak_into_later_calls():
    assert rb(SOURCE) == RUBY
    assert md.markdown_to_html(SOURCE) != RUBY
    assert md._RUBY.get() is False


def test_the_output_is_static():
    assert not STATIC_BANNED.search(rb("".join(case["source"] for case in GOLDEN.values())))


FRAGMENTS = ["{漢|かん}", "{a|b}", "{: .c}", "{#i}", "{.c|d}", "{ a|b}", "{a|b", "`{a|b}`", "**{東|とう}**", "text", "|", "{", "}", "",
             "# h", "- l", "> q", "> [!NOTE]", ":::note", ":::", "```", "[^1]", "[^1]: n"]


def documents(count: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return ["\n".join(" ".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 4))) for _ in range(rng.randint(1, 6)))
            for _ in range(count)]


def test_property_removing_ruby_markup_gives_the_default_text_back():
    seen = {"changed": 0, "same": 0}
    for source in documents(4000, 20261213):
        default = md.markdown_to_html(source)
        shown = rb(source)
        assert md.markdown_to_html(source, ruby=False) == default, repr(source)
        if shown == default:
            seen["same"] += 1
            continue
        seen["changed"] += 1
        back = re.sub(r"<ruby>([^<]*)<rt>([^<]*)</rt></ruby>", r"{\1|\2}", shown)
        assert back == default, repr(source)
    assert seen["changed"] > 100 and seen["same"] > 100, seen


def test_table_alignment_passes_through_with_ruby():
    shown = rb("| a |\n|:-:|\n| x |\n\n{漢|かん}\n", table_alignment=True)
    assert '<th style="text-align:center">a</th>' in shown and "<ruby>漢<rt>かん</rt></ruby>" in shown


def test_bracketed_spans_passes_through_with_ruby():
    assert rb('[{漢字|かんじ}]{info}\n', bracketed_spans=True) == '<p><span class="md-tone-info"><ruby>漢字<rt>かんじ</rt></ruby></span></p>\n'


def test_inline_marks_passes_through_with_ruby():
    assert rb('=={漢字|かんじ}==\n', inline_marks=True) == '<p><mark><ruby>漢字<rt>かんじ</rt></ruby></mark></p>\n'


def test_abbreviations_passes_through_with_ruby():
    assert rb('*[HTML]: HyperText\n\nHTML {漢字|かんじ}\n', abbreviations=True) == '<p><abbr title="HyperText">HTML</abbr> <ruby>漢字<rt>かんじ</rt></ruby></p>\n'


def test_image_figures_passes_through_with_ruby():
    assert rb('![a](i.png "cap")\n\n{漢字|かんじ}\n', image_figures=True) == '<figure><img src="i.png" alt="a" title="cap" /><figcaption>cap</figcaption></figure>\n<p><ruby>漢字<rt>かんじ</rt></ruby></p>\n'


# ═══ · readings given once: ruby={word: reading}, the readings fence, and what a voice reads ═══════════════════════════

WORDS = {"東雲": "しののめ", "東": "ひがし", "Python": "/ˈpaɪθən/"}


def test_registered_words_are_drawn_everywhere_but_inside_code_links_and_longer_words():
    ruby = "<ruby>東雲<rt>しののめ</rt></ruby>"
    shown = md.markdown_to_html("東雲 `東雲` [東雲](https://e.com) Pythonic {東雲|とううん}\n\n| 東雲 |\n|---|\n| Python |\n", ruby=WORDS)
    assert f'<p>{ruby} <code>東雲</code> <a href="https://e.com">東雲</a> Pythonic <ruby>東雲<rt>とううん</rt></ruby></p>' in shown
    assert f"<th>{ruby}</th>" in shown and "<td><ruby>Python<rt>/ˈpaɪθən/</rt></ruby></td>" in shown
    assert md.markdown_to_terminal("東雲と東\n", ruby=WORDS, color=False) == "東雲(しののめ)と東(ひがし)\n"
    assert rb(SOURCE) == md.markdown_to_html(SOURCE, ruby={}) == RUBY
    assert md.table_of_contents("# 東雲\n", ruby=WORDS) == md.table_of_contents("# {東雲|しののめ}\n", ruby=True).replace("#東雲しののめ", "#東雲")   # one label, however the reading was given


def test_a_fence_that_asks_for_ruby_keeps_the_words_of_the_page_around_it():
    renderers = {"x": lambda body: md.markdown_to_html(body, ruby=True)}
    assert "<rt>しののめ</rt>" in md.markdown_to_html("```x\n東雲\n```\n", fence_renderers=renderers, ruby=WORDS)
    assert "<ruby>" not in rb("東雲\n")   # and nothing is left behind afterwards


@pytest.mark.parametrize("wrong", [{"": "a"}, {"a": ""}, {"a|b": "c"}, {" a": "b"}, {"a": "b\n"}, {"a": 1}, {1: "a"}])
def test_a_word_braces_could_not_hold_is_refused(wrong):
    with pytest.raises(ValueError, match="could hold"):
        md.markdown_to_html("a", ruby=wrong)


class Codec:
    """A stand-in for the pinned TOON codec: the rows of one table."""
    @staticmethod
    def loads(text, strict):
        head, *rows = text.strip().split("\n")
        names = re.search(r"\{(.+)\}:", head)[1].split(",")
        return {"readings": [dict(zip(names, row.strip().split(","), strict=True)) for row in rows]}


def fence(rows, head="readings[1]{text,reading}:"):
    return "```toon\n" + "\n".join([head, *(f"  {row}" for row in rows)]) + "\n```\n"


def test_a_document_registers_its_readings_once():
    source = fence(["東雲,しののめ"]) + "東雲\n````markdown\n" + fence(["例,れい"]) + "````\n" + fence(["東雲,しののめ", "Python,/ˈpaɪθən/"])
    assert md.markdown_readings(source, Codec) == {"東雲": "しののめ", "Python": "/ˈpaɪθən/"}
    assert md.markdown_readings("```toon\nsong:\n  key: C\n```\n", Codec) == {}
    with pytest.raises(ValueError, match="two readings"):
        md.markdown_readings(fence(["日,ひ", "日,にち"]), Codec)
    with pytest.raises(ValueError, match="text and reading"):
        md.markdown_readings(fence(["日,ひ"], "readings[1]{word,reading}:"), Codec)


def test_what_a_voice_reads():
    source = "# {東|あずま}\n東雲さんは\nPython **が**\n好き。\n\n- [x] a\n> > q\n---\n```py\nno\n```\n| 東雲 | b |\n|---|---|\n| c | |\n"
    assert md.markdown_to_spoken(source, ruby=WORDS) == [
        [("東", "あずま")], [("東雲", "しののめ"), ("さんは", None), ("Python", "/ˈpaɪθən/"), (" が好き。", None)],
        [("a", None)], [("q", None)], [("東雲", "しののめ"), ("、b", None)], [("c", None)]]
    assert md.markdown_to_spoken("[**{漢|かん}**]{赤}は==印==、H~2~O") == [[("漢", "かん"), ("は印、H2O", None)]]
    assert md.markdown_to_spoken("one\ntwo") == [[("one two", None)]] and md.markdown_to_spoken("") == []
    with pytest.raises(TypeError):
        md.markdown_to_spoken(None)
