"""🏷️ markdown_to_html(bracketed_spans=True): [text]{red} / [text]{badge yellow} / [text]{赤 太字} become md-… spans, and units=is_unit marks 5 kg;
without the options the output is unchanged, and the terminal reads the same source."""
from __future__ import annotations

import random
import re
from pathlib import Path

import pytest

import markdown as md
from scripts.markdown_support import STATIC_BANNED, golden, sha

ROOT = Path(__file__).resolve().parents[1]
# SHA-256 of markdown_to_html(source) on origin/main before the option existed (see "origin_main").
GOLDEN = golden("bracketed_spans")
HEADING_GOLDEN = golden("heading_ids")
TONES = ("neutral", "accent", "info", "success", "warning", "danger")


def bs(source: str, **options) -> str:
    return md.markdown_to_html(source, bracketed_spans=True, **options)


def test_the_default_output_is_unchanged_and_the_option_is_off_by_default():
    source = "[低]{success} [Single]{badge info}\n"
    plain = "<p>[低]{success} [Single]{badge info}</p>\n"
    assert md.markdown_to_html(source) == plain
    assert md.markdown_to_html(source, bracketed_spans=False) == plain
    assert md.markdown_to_html(source, raw_html=True) == plain
    assert md.markdown_to_html(source, definition_lists=True) == plain


@pytest.mark.parametrize("case", sorted(GOLDEN))
def test_the_golden_corpus_is_byte_identical_without_the_option(case):
    source = GOLDEN[case]["source"]
    assert sha(md.markdown_to_html(source)) == GOLDEN[case]["sha256"]
    assert sha(md.markdown_to_html(source, bracketed_spans=False)) == GOLDEN[case]["sha256"]


@pytest.mark.parametrize("case", sorted(HEADING_GOLDEN))
def test_documents_without_a_span_render_the_same_with_the_option(case):
    source = HEADING_GOLDEN[case]["source"]
    assert md.markdown_to_html(source) == HEADING_GOLDEN[case]["html"]
    if "]{" not in source:
        assert bs(source) == HEADING_GOLDEN[case]["html"]


def test_the_spec_examples():
    assert bs("[低]{success}") == '<p><span class="md-tone-success">低</span></p>\n'
    assert bs("[Single]{badge info}") == '<p><span class="md-badge md-tone-info">Single</span></p>\n'


@pytest.mark.parametrize("tone", TONES)
def test_every_tone_alone_and_with_a_badge_in_the_order_written(tone):
    assert bs(f"[a]{{{tone}}}") == f'<p><span class="md-tone-{tone}">a</span></p>\n'
    assert bs(f"[a]{{badge {tone}}}") == f'<p><span class="md-badge md-tone-{tone}">a</span></p>\n'
    assert bs(f"[a]{{{tone}\tbadge}}") == f'<p><span class="md-tone-{tone} md-badge">a</span></p>\n'
    assert bs(f"[a]{{ {tone} }}") == f'<p><span class="md-tone-{tone}">a</span></p>\n'


@pytest.mark.parametrize("words, classes", [
    ("赤", "md-tone-danger"), ("red", "md-tone-danger"), ("黄", "md-tone-warning"), ("緑", "md-tone-success"), ("青", "md-tone-info"),
    ("紫", "md-tone-accent"), ("灰", "md-tone-neutral"), ("赤 太字", "md-tone-danger md-bold"), ("赤\u3000太字", "md-tone-danger md-bold"),
    ("赤、下線", "md-tone-danger md-underline"), ("黄,マーカー", "md-tone-warning md-marker"), ("札 黄", "md-badge md-tone-warning"),
    ("大", "md-large"), ("small", "md-small"), ("単位", "md-unit"), ("赤 red", "md-tone-danger"),
])
def test_color_names_and_looks_combine_in_either_language(words, classes):
    assert bs(f"[a]{{{words}}}") == f'<p><span class="{classes}">a</span></p>\n'


def test_a_bare_badge_has_no_tone():
    assert bs("[b]{badge}") == '<p><span class="md-badge">b</span></p>\n'


@pytest.mark.parametrize("attrs", ["{bad}", "{.info}", "{#id}", "{info key=v}", "{infox}", "{Info}", "{}", "{ }", "{: info}", "{info", "{赤太字}", '{info title="t"}'])
def test_any_other_word_or_attribute_stays_literal_text(attrs):
    source = "[a]" + attrs
    assert bs(source) == md.markdown_to_html(source)
    assert "<span" not in bs(source)


@pytest.mark.parametrize("source", ["![a]{info}", "[a][b]{info}", "[a] {.info}", "[a\nb]{info}", "[]{info}", "[a]{.info\n}",
                                    "[a]\n{.info}", "\\[a]{info}x"[2:]])
def test_unclosed_or_split_syntax_stays_literal(source):
    if source.startswith("[a]{info}"):
        assert bs(source).startswith('<p><span class="md-tone-info">a</span>')
        return
    assert "<span" not in bs(source)
    assert bs(source) == md.markdown_to_html(source)


def test_the_text_gets_inline_rendering_and_escaping_and_code_is_untouched():
    shown = bs("**[太字 *斜体*]{warning}** [<img src=x onerror=alert(1)>]{danger}")
    assert shown == ('<p><strong><span class="md-tone-warning">太字 <em>斜体</em></span></strong> '
                     '<span class="md-tone-danger">&lt;img src=x onerror=alert(1)&gt;</span></p>\n')
    assert bs("[`c` & ~~d~~]{info}") == '<p><span class="md-tone-info"><code>c</code> &amp; <del>d</del></span></p>\n'
    assert bs("`[a]{info}`") == "<p><code>[a]{info}</code></p>\n"
    assert bs("```\n[a]{info}\n```\n") == md.markdown_to_html("```\n[a]{info}\n```\n")
    assert bs('[a"><script>]{info}') == '<p><span class="md-tone-info">a"&gt;&lt;script&gt;</span></p>\n'


def test_footnote_references_stay():
    source = "x[^1] and [^1]{info}\n\n[^1]: note\n"
    assert bs(source) == md.markdown_to_html(source)


def test_spans_in_tables_lists_headings_details_and_alert_titles():
    assert '<td><span class="md-tone-success">低</span></td>' in bs("| a |\n| --- |\n| [低]{success} |\n")
    assert '<li><span class="md-badge md-tone-info">S</span></li>' in bs("- [S]{badge info}\n")
    assert '<summary><span class="md-tone-info">s</span></summary>' in bs(":::details [s]{info}\nx\n:::\n")
    assert '<p class="markdown-alert-title"><span class="md-tone-danger">t</span></p>' in bs("> [!faq] [t]{danger}\n> x\n")


def test_the_option_reaches_alert_bodies_and_raw_html_runs():
    span = '<span class="md-tone-info">a</span>'
    for source in ("> [!NOTE]\n> [a]{info}\n", ":::note\n[a]{info}\n:::\n", ":::message\n[a]{info}\n:::\n",
                   ":::details S\n[a]{info}\n:::\n"):
        assert span in bs(source), source
        assert "<span" not in md.markdown_to_html(source)
    mixed = '<div markdown="1">\n\n[a]{info}\n\n</div>\n\n[b]{badge}\n'
    assert bs(mixed, raw_html=True) == '<div>\n<p>' + span + '</p>\n</div>\n<p><span class="md-badge">b</span></p>\n'


def test_heading_ids_combine_and_agree_with_the_table_of_contents():
    source = "# h [a]{info}\n\n## [b]{badge danger}\n"
    shown = bs(source, heading_ids=True)
    assert shown == ('<h1 id="h-ainfo">h <span class="md-tone-info">a</span></h1>\n'
                     '<h2 id="bbadge-danger"><span class="md-badge md-tone-danger">b</span></h2>\n')
    assert md.table_of_contents(source).count("](#h-ainfo)") == 1
    assert md.table_of_contents(source).count("](#bbadge-danger)") == 1


def test_the_other_options_still_apply_with_bracketed_spans():
    span = '<span class="md-tone-info">a</span>'
    assert bs("# h {#k}\n\n[a]{info}\n", attr_list=True) == f'<h1 id="k">h</h1>\n<p>{span}</p>\n'
    assert bs("# h [a]{info}\n", attr_list=True) == f"<h1>h {span}</h1>\n"   # {info} is no attribute list, so it is the span's
    assert bs("[a]{info}\n: [b]{badge}\n", definition_lists=True) == (
        f'<dl>\n<dt>{span}</dt>\n<dd><span class="md-badge">b</span></dd>\n</dl>\n')
    assert bs("```x\n[a]{info}\n```\n\n[a]{info}\n", fence_renderers={"x": lambda code: "<i>R</i>"}) == (
        f"<i>R</i>\n<p>{span}</p>\n")


def test_the_option_does_not_leak_into_later_calls():
    assert "<span" in bs("[a]{info}")
    assert "<span" not in md.markdown_to_html("[a]{info}")
    assert md._BRACKETED_SPANS.get() is False


def test_span_stylesheet_covers_every_class_and_is_static_and_separate():
    css = md.span_stylesheet()
    assert "span_stylesheet" in md.__all__
    for look, _ in md._SPAN_WORDS.values():
        assert f".{look}" in css
    assert "overflow-wrap: anywhere" in css and "max-width: 100%" in css
    assert not STATIC_BANNED.search(css)
    assert "url(" not in css and "@import" not in css
    assert css not in md.default_stylesheet()
    assert css.count("{") == css.count("}")


def test_the_output_is_static():
    assert not STATIC_BANNED.search(bs(GOLDEN["long-label"]["source"] + GOLDEN["nested"]["source"]))


FRAGMENTS = [
    "[a]{info}", "[b]{badge success}", "[c]{bad}", "[d]{badge}", "[e]{.info", "`[f]{info}`", "**[g]{danger}**", "x",
    "", "", "# h", "- l", "> q", "> [!NOTE]", ":::note", ":::", "```", "| a |", "| --- |", "[^1]", "[^1]: n", "[x](https://e.com)",
]


def documents(count: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return [" ".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 4))) + "\n" +
            "\n".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(0, 10))) for _ in range(count)]


def test_property_only_documents_with_a_span_change_and_every_span_class_is_allowed():
    allowed = {look for look, _ in md._SPAN_WORDS.values()}
    seen = {"changed": 0, "same": 0}
    for source in documents(4000, 20261213):
        default = md.markdown_to_html(source)
        shown = bs(source)
        assert md.markdown_to_html(source, bracketed_spans=False) == default, repr(source)
        if shown == default:
            seen["same"] += 1
            continue
        seen["changed"] += 1
        assert "]{" in source, repr(source)
        assert set(" ".join(re.findall(r'<span class="([^"]*)">', shown)).split()) <= allowed, repr(source)
        assert shown.count("<span") == shown.count("</span>"), repr(source)
        assert shown.replace("<span", "").replace("</span>", "") != shown
    assert seen["changed"] > 100 and seen["same"] > 100, seen


def test_table_alignment_passes_through_with_bracketed_spans():
    shown = bs("| a |\n|:-:|\n| [低]{success} |\n", table_alignment=True)
    assert '<td style="text-align:center"><span class="md-tone-success">低</span></td>' in shown


UNITS = {"kg", "V^2", "m", "V", "F", "mL/kg", "m²", "m^2", "m/s", "s^-1", "kg/m³", "℃", "%", "mL/min/1.73m²", "L/(mol·cm)"}


def units(source: str, **options) -> str:
    return md.markdown_to_html(source, units=UNITS.__contains__, **options)


@pytest.mark.parametrize("source, marked", [
    ("体重 60 kg に 5 mL/kg。", ["kg", "mL/kg"]), ("広さ1.65m²", ["m²"]), ("36.5℃、10%", ["℃", "%"]), ("(5 kg)、2 m/s.", ["kg", "m/s"]),
    ("90 mL/min/1.73m²と 1.2×10^-3 L/(mol·cm)", ["mL/min/1.73m²", "L/(mol·cm)"]), ("密度（kg/m³）と長さ (m)", ["kg/m³", "m"]),
    ("**重さ 5 kg**", ["kg"]), ("10-20 kg", ["kg"]), ("100 V", ["V"]),
    ("体重は kg です。m/sを kg/m³、に", ["kg", "m/s", "kg/m³"]), ("身長 m の2乗、F は力", []), ("a kg です", []), ("残りは V^2 です。面積は m^2 です", ["m^2"]),
    # words, floors, names, plurals and code are not units
    ("1F と 3D、100V", []), ("5 apples in a box", []), ("file(m)", []), ("x2 m", []), ("（F）", []), ("`5 kg` と [5 kg](u)", []), ("5 kgf", []), ("kg", []),
])
def test_a_unit_is_marked_after_a_number_or_alone_in_brackets(source, marked):
    shown = units(source)
    assert re.findall(r'<span class="md-unit">(.*?)</span>', shown) == marked
    assert re.sub(r'<span class="md-unit">(.*?)</span>', r"\1", shown) == md.markdown_to_html(source)   # nothing else moves


def test_a_unit_takes_its_power_with_it_and_stands_inside_other_marks():
    assert units("9 m^2^ と 3 s^-1^", inline_marks=True) == (
        '<p>9 <span class="md-unit">m<sup>2</sup></span> と 3 <span class="md-unit">s<sup>-1</sup></span></p>\n')
    assert units("[5 kg]{赤}", bracketed_spans=True) == '<p><span class="md-tone-danger">5 <span class="md-unit">kg</span></span></p>\n'
    assert units("| a |\n| --- |\n| 5 kg |\n").count("md-unit") == units("- 5 kg\n").count("md-unit") == units("> [!NOTE]\n> 5 kg\n").count("md-unit") == 1
    with pytest.raises(ValueError, match="units requires a callable"):
        md.markdown_to_html("x", units={"kg"})
    assert md._UNITS.get() is None


RICH = dict(bracketed_spans=True, inline_marks=True, ruby=True, units=UNITS.__contains__)


def test_the_terminal_reads_the_same_source():
    source = "[急ぎ]{赤} [要確認]{札 黄} [大事]{赤 太字} ==印== ++Ctrl++ H~2~O x^10^ x^ab^ {漢字|かんじ} 5 kg"
    assert md.markdown_to_terminal(source, color=False, **RICH) == "急ぎ [要確認] 大事 印 [Ctrl] H₂O x¹⁰ x^(ab) 漢字(かんじ) 5 kg\n"
    assert md.markdown_to_terminal(source, color=False) == source + "\n"                # off by default, as in HTML
    shown = md.markdown_to_terminal(source, **RICH)
    for piece in ("\x1b[31m急ぎ\x1b[0m", "\x1b[7;38;5;130m 要確認 \x1b[0m", "\x1b[31;1m大事\x1b[0m", "\x1b[7m印\x1b[0m", "5 \x1b[1;38;5;30mkg\x1b[0m"):
        assert piece in shown
    # what stands around a unit keeps its own weight after the unit's reset
    assert md.markdown_to_terminal("**重さ 5 kg の水**", **RICH) == "\x1b[1m重さ 5 \x1b[1;38;5;30mkg\x1b[0m\x1b[1m の水\x1b[0m\n"
    table = md.markdown_to_terminal("| 量 |\n| --- |\n| [5 kg]{札 赤} |\n| 10 |\n", color=False, **RICH).splitlines()
    assert len({len(line) + line.count("量") for line in table}) == 1 and "│ [5 kg] │" in table


def test_one_line_renders_without_a_paragraph_and_without_links_where_it_sits_in_one():
    assert md.markdown_inline_to_html("[a](https://e.com) **5 kg** <b>", **RICH) == (
        '<a href="https://e.com">a</a> <strong>5 <span class="md-unit">kg</span></strong> &lt;b&gt;')
    assert md.markdown_inline_to_html("[a](https://e.com) <https://e.com> ![i](x.png) [b]{red}", links=False, **RICH) == (
        'a https://e.com i <span class="md-tone-danger">b</span>')
    assert md.markdown_inline_to_html("# x\x00") == "# x\ufffd"
    assert md.markdown_inline_to_terminal("[a]{red} 5 kg", color=False, **RICH) == "a 5 kg"
