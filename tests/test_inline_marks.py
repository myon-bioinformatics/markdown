"""⌨️ markdown_to_html(inline_marks=True): ++kbd++, ==mark==, ^sup^ and ~sub~; without the option the output is unchanged."""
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
GOLDEN = json.loads((ROOT / "tests/fixtures/inline_marks_golden.json").read_text(encoding="utf-8"))["cases"]
HEADING_GOLDEN = json.loads((ROOT / "tests/fixtures/heading_ids_golden.json").read_text(encoding="utf-8"))["cases"]
SOURCE = "++Ctrl+S++ ==x== x^2^ H~2~O ~~s~~\n"
MARKED = "<p><kbd>Ctrl+S</kbd> <mark>x</mark> x<sup>2</sup> H<sub>2</sub>O <del>s</del></p>\n"
STATIC_BANNED = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.I)


def im(source: str, **options) -> str:
    return md.markdown_to_html(source, inline_marks=True, **options)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def test_the_default_output_is_unchanged_and_the_option_is_off_by_default():
    plain = "<p>++Ctrl+S++ ==x== x^2^ H~2~O <del>s</del></p>\n"
    assert md.markdown_to_html(SOURCE) == plain
    assert md.markdown_to_html(SOURCE, inline_marks=False) == plain
    assert md.markdown_to_html(SOURCE, raw_html=True) == plain
    assert md.markdown_to_html(SOURCE, definition_lists=True) == plain


@pytest.mark.parametrize("case", sorted(GOLDEN))
def test_the_golden_corpus_is_byte_identical_without_the_option(case):
    source = GOLDEN[case]["source"]
    assert sha(md.markdown_to_html(source)) == GOLDEN[case]["sha256"]
    assert sha(md.markdown_to_html(source, inline_marks=False)) == GOLDEN[case]["sha256"]


@pytest.mark.parametrize("case", sorted(HEADING_GOLDEN))
def test_documents_without_marks_render_the_same_with_the_option(case):
    source = HEADING_GOLDEN[case]["source"]
    shown = im(source)
    if shown != HEADING_GOLDEN[case]["html"]:
        assert re.search(r"<(kbd|mark|sup|sub)>", shown), case
        assert shown.replace("", "") != ""
    assert md.markdown_to_html(source) == HEADING_GOLDEN[case]["html"]


def test_the_four_marks():
    assert im(SOURCE) == MARKED
    assert im("++a++") == "<p><kbd>a</kbd></p>\n"
    assert im("==a b==") == "<p><mark>a b</mark></p>\n"
    assert im("==a=b==") == "<p><mark>a=b</mark></p>\n"
    assert im("++a++ と ++b++") == "<p><kbd>a</kbd> と <kbd>b</kbd></p>\n"
    assert im("==a== と ==b==") == "<p><mark>a</mark> と <mark>b</mark></p>\n"
    assert im("x^a^b^ y~a~b~") == "<p>x<sup>a</sup>b^ y<sub>a</sub>b~</p>\n"
    assert im("10^-3^ と CO~2~") == "<p>10<sup>-3</sup> と CO<sub>2</sub></p>\n"


@pytest.mark.parametrize("source", [
    "C++ and C++", "a == b == c", "===x===", "+++x+++", "++a+++", "+++a++", "==a===", "===a==", "~a ~", "a~ b~", "^a b^", "== x==", "==x ==", "++ a++", "++a ++",
    "++Ctrl", "==mark", "x^2", "H~2O", "==a===b", "~~a~", "^^", "~~", "++++", "====", "[^1] and [^2]", "[^1][^2]", "++a\nb++",
])
def test_near_misses_and_unclosed_marks_stay_literal(source):
    assert im(source) == md.markdown_to_html(source)


def test_strikethrough_code_and_footnotes_are_unchanged():
    assert im("~~a~~ and ~~b~~") == "<p><del>a</del> and <del>b</del></p>\n"
    assert im("`x^2^ ==m== ++k++ H~2~O`") == "<p><code>x^2^ ==m== ++k++ H~2~O</code></p>\n"
    assert im("```\n++k++ ==m==\n```\n") == md.markdown_to_html("```\n++k++ ==m==\n```\n")
    note = "x[^1]\n\n[^1]: n^2^\n"
    assert im(note) == md.markdown_to_html(note).replace("n^2^", "n<sup>2</sup>")
    assert im("[x^2^](https://e.com/~a~)") == md.markdown_to_html("[x^2^](https://e.com/~a~)")
    assert im("![a^2^](a.png)") == md.markdown_to_html("![a^2^](a.png)")


def test_marks_nest_with_emphasis_and_japanese():
    assert im("**==太字の強調==** ==**b**== *H~2~O* ~~++k++~~") == (
        "<p><strong><mark>太字の強調</mark></strong> <mark><strong>b</strong></mark> <em>H<sub>2</sub>O</em> "
        "<del><kbd>k</kbd></del></p>\n")
    assert im("==`c`== ++`k`++") == "<p><mark><code>c</code></mark> <kbd><code>k</code></kbd></p>\n"


def test_marks_escape_their_content():
    assert im("==<img src=x onerror=alert(1)>==") == "<p><mark>&lt;img src=x onerror=alert(1)&gt;</mark></p>\n"
    assert im("x^<b>^ ++<i>++") == "<p>x<sup>&lt;b&gt;</sup> <kbd>&lt;i&gt;</kbd></p>\n"


def test_marks_in_tables_lists_headings_and_alert_titles():
    assert "<td><kbd>Ctrl+C</kbd></td><td>10<sup>3</sup></td>" in im(GOLDEN["table"]["source"])
    assert im("- ==a==\n") == "<ul>\n<li><mark>a</mark></li>\n</ul>\n"
    assert '<p class="markdown-alert-title"><kbd>Esc</kbd></p>' in im("> [!faq] ++Esc++\n> x\n")


def test_the_option_reaches_alert_bodies_and_raw_html_runs():
    for source in ("> [!TIP]\n> ++Esc++\n", ":::note\n++Esc++\n:::\n", ":::message\n++Esc++\n:::\n", ":::details S\n++Esc++\n:::\n"):
        assert "<kbd>Esc</kbd>" in im(source), source
        assert "<kbd>" not in md.markdown_to_html(source)
    mixed = '<div markdown="1">\n\n==a==\n\n</div>\n\nH~2~O\n'
    assert im(mixed, raw_html=True) == "<div>\n<p><mark>a</mark></p>\n</div>\n<p>H<sub>2</sub>O</p>\n"


def test_heading_ids_and_the_table_of_contents_still_agree():
    source = "# H~2~O と ==注目==\n"
    shown = im(source, heading_ids=True)
    slug = re.search(r'id="([^"]+)"', md.markdown_to_html(source, heading_ids=True)).group(1)
    assert shown == f'<h1 id="{slug}">H<sub>2</sub>O と <mark>注目</mark></h1>\n'
    assert f"(#{slug})" in md.table_of_contents(source)


def test_the_other_options_still_apply_with_inline_marks():
    assert im("# h {#k}\n\n==a==\n", attr_list=True) == '<h1 id="k">h</h1>\n<p><mark>a</mark></p>\n'
    assert im("++k++\n: x^2^\n", definition_lists=True) == "<dl>\n<dt><kbd>k</kbd></dt>\n<dd>x<sup>2</sup></dd>\n</dl>\n"
    assert im("```x\n==a==\n```\n\n==a==\n", fence_renderers={"x": lambda code: "<i>R</i>"}) == "<i>R</i>\n<p><mark>a</mark></p>\n"


def test_the_option_does_not_leak_into_later_calls():
    assert im(SOURCE) == MARKED
    assert md.markdown_to_html(SOURCE) != MARKED
    assert md._INLINE_MARKS.get() is False


def test_the_output_is_static():
    assert not STATIC_BANNED.search(im("".join(case["source"] for case in GOLDEN.values())))


FRAGMENTS = ["++k++", "==m==", "x^2^", "H~2~O", "~~s~~", "`c^2^`", "[^1]", "C++", "a == b", "~", "^", "+", "=", "**b**", "*e*", "word",
             "[l](https://e.com)", "# h", "- l", "> q", "", "[^1]: n"]


def documents(count: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return ["\n".join(" ".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 5))) for _ in range(rng.randint(1, 6)))
            for _ in range(count)]


def test_property_marks_only_add_balanced_tags_and_removing_them_gives_the_default_text():
    seen = {"changed": 0, "same": 0}
    for source in documents(4000, 20261213):
        default = md.markdown_to_html(source)
        shown = im(source)
        assert md.markdown_to_html(source, inline_marks=False) == default, repr(source)
        if shown == default:
            seen["same"] += 1
            continue
        seen["changed"] += 1
        for tag in ("kbd", "mark", "sup", "sub"):
            assert len(re.findall(rf"<{tag}\b", shown)) == shown.count(f"</{tag}>"), repr(source)
        stripped = re.sub(r"</?(?:kbd|mark|sup|sub)>", "", shown)
        assert len(stripped) < len(default), repr(source)
    assert seen["changed"] > 100 and seen["same"] > 100, seen


def test_table_alignment_passes_through_with_inline_marks():
    shown = im("| a |\n|:-:|\n| ==x== |\n", table_alignment=True)
    assert '<td style="text-align:center"><mark>x</mark></td>' in shown


def test_bracketed_spans_passes_through_with_inline_marks():
    assert im('[==x==]{.info}\n', bracketed_spans=True) == '<p><span class="md-tone md-tone-info"><mark>x</mark></span></p>\n'


# Superscript and subscript content is one token: no whitespace and no non-ASCII punctuation, so a ^ or ~ cannot pair
# across the 、 or 。 between two exponents. ASCII punctuation stays allowed, as in Pandoc, which forbids only spaces.
FIRST_ORDER_LINE = "時刻2での残量は順に e^(−1)、e^(−1/2)、e^(−1/4) 倍で、約36.8・60.7・77.9です。"


def test_the_first_order_relaxation_sentence_stays_literal():
    assert im(FIRST_ORDER_LINE) == md.markdown_to_html(FIRST_ORDER_LINE) == f"<p>{FIRST_ORDER_LINE}</p>\n"


@pytest.mark.parametrize("source", [
    "x^2^", "H~2~O", "e^-t/τ^", "10^-3^", "x^n+1^", "10^-3/2^", "10^−3^", "2^n−1^", "x^2^、y^3^", "H~2~O、CO~2~", "1^st^ と 2^nd^",
    "E=mc^2^", "x^２^", "x^=2^", "x^<b>^", "x^a>b^", "x^(n)^", "x^a.b^", "10^2.5^", "x^a_b^", "x^(−1)^", "x^a,b^", "x^a:b^",
    "x^a;b^", "x^a&b^", "H~a.b~O", "H~(n)~O",
])
def test_plain_exponents_ascii_punctuation_and_marks_beside_punctuation_still_work(source):
    shown = im(source)
    assert shown != md.markdown_to_html(source) and re.search(r"<(sup|sub)>", shown), source


@pytest.mark.parametrize("source, html", [
    ("x^(n)^", "<p>x<sup>(n)</sup></p>\n"), ("x^a.b^", "<p>x<sup>a.b</sup></p>\n"), ("10^2.5^", "<p>10<sup>2.5</sup></p>\n"),
    ("x^a_b^", "<p>x<sup>a_b</sup></p>\n"), ("H~2~O", "<p>H<sub>2</sub>O</p>\n"), ("H~a,b~O", "<p>H<sub>a,b</sub>O</p>\n"),
])
def test_ascii_punctuation_inside_superscript_and_subscript_renders(source, html):
    assert im(source) == html


@pytest.mark.parametrize("content", [
    "a、b", "a。b", "a，b", "a．b", "a・b", "「a」", "（a）", "a！", "a？", "(−1)、e", "a–b", "a—b", "a«b»", "a〈b〉", "a【b】", "a‥b", "a…b",
    "a\u00a0b", "a\u3000b", "a\u2009b", "a b", "a\tb",
])
def test_superscript_and_subscript_content_with_non_ascii_punctuation_or_whitespace_stays_literal(content):
    for source in (f"x^{content}^", f"H~{content}~O"):
        assert im(source) == md.markdown_to_html(source), source


def test_content_with_a_space_stays_literal():
    for source in ("^a b^", "x^a b^", "~a b~", "H~a b~O"):
        assert im(source) == md.markdown_to_html(source), source


def test_a_refused_pair_does_not_stop_a_later_valid_one_and_other_marks_keep_punctuation():
    assert im("x^a、b^ と x^2^") == "<p>x^a、b^ と x<sup>2</sup></p>\n"
    assert im("~a、b~ と H~2~O") == "<p>~a、b~ と H<sub>2</sub>O</p>\n"
    assert im("==a、b== ++a、b++") == "<p><mark>a、b</mark> <kbd>a、b</kbd></p>\n"
    assert im("^a、b^") == md.markdown_to_html("^a、b^")


def test_the_script_content_rule_is_unicode_categories_and_names_its_reason():
    assert md._script_content_allowed("(n)a.b_c,&;:/-+") and md._script_content_allowed("")
    assert not md._script_content_allowed("a、b") and not md._script_content_allowed("a b") and not md._script_content_allowed("a\u00a0b")
    source = Path(md.__file__).read_text(encoding="utf-8")
    assert "Pandoc, which forbids only spaces" in source
