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
    # ☢️ a number that ends a name: nuclides and hyphenated names; a length after a Japanese word stays a length
    ("テクネチウム99m（6 kg）", ["kg"]), ("テクネチウム-99m と Tc-99m、クリプトン81m", []), ("銀110mと^99m^Tc", []), ("a off-48m b", []),
    ("長さ99m", ["m"]), ("プール25m、トラック400m", ["m", "m"]), ("アルミニウム20m", ["m"]), ("テクネチウム99 m", ["m"]), ("カルシウム10mL/kg", ["mL/kg"]),
    ("バリウム20m/s", ["m/s"]), ("5-10m", ["m"]), ("2015, m-2012", []), ("1,000 kg", ["kg"]), ("1,000kg", ["kg"]),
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


# 🧭 unit_si: what a unit is in SI base units, placed after it; the words are the caller's
SI = {("km/h", "60"): "≈ 16.667 m·s⁻¹", ("km/h", None): "m·s⁻¹", ("mL", "500"): "0.0005 m³", ("m/s^2", "9.8"): "base", ("g/cm³", "1"): "1000 kg·m⁻³"}


def _si(unit, number, kind=None):
    return SI.get((unit, number))


def test_unit_si_adds_the_callers_words_after_a_unit_and_nothing_where_it_has_none():
    told = []

    def si(unit, number, kind):
        assert kind is None
        told.append((unit, number))
        return _si(unit, number)

    html = md.markdown_to_html("時速 60 km/h、体重 50 kg、量 500 mL、密度（g/cm³）は 1 g/cm³、加速 9.8 m/s^2^、単位は km/h です。`60 km/h`",
                               units=(UNITS | {"km/h", "g/cm³", "m/s^2", "mL"}).__contains__, unit_si=si, inline_marks=True)
    assert '60 <span class="md-unit">km/h</span><small class="md-unit-si">（≈ 16.667 m·s⁻¹）</small>、' in html
    assert '50 <span class="md-unit">kg</span>、' in html                                      # None: nothing after it
    assert '500 <span class="md-unit">mL</span><small class="md-unit-si">（0.0005 m³）</small>' in html
    assert '密度（<span class="md-unit">g/cm³</span>）は 1 <span class="md-unit">g/cm³</span><small class="md-unit-si">（1000 kg·m⁻³）</small>' in html   # brackets: no note
    assert '<span class="md-unit">m/s<sup>2</sup></span><small class="md-unit-si">（base）</small>' in html   # the caller hears ^2, not ^2^
    assert '単位は <span class="md-unit">km/h</span><small class="md-unit-si">（m·s⁻¹）</small> です' in html  # between words: no number
    assert "<code>60 km/h</code>" in html and html.count("md-unit-si") == 5
    assert ("km/h", "60") in told and ("km/h", None) in told and ("m/s^2", "9.8") in told and ("kg", "50") in told
    assert ("g/cm³", None) not in told                                                           # the bracketed unit is never asked
    assert md.markdown_inline_to_html("60 km/h", units={"km/h"}.__contains__, unit_si=_si).endswith("</span><small class=\"md-unit-si\">（≈ 16.667 m·s⁻¹）</small>")
    assert md.markdown_to_terminal("60 km/h と 50 kg", units=(UNITS | {"km/h"}).__contains__, unit_si=_si, color=False) == "60 km/h（≈ 16.667 m·s⁻¹） と 50 kg\n"
    assert md.markdown_inline_to_terminal("60 km/h", units={"km/h"}.__contains__, unit_si=_si) == "60 \x1b[1;38;5;30mkm/h\x1b[0m\x1b[2m（≈ 16.667 m·s⁻¹）\x1b[0m"
    assert ".md-unit-si {" in md.span_stylesheet()
    # without the option nothing changes; the option needs units, a callable, and text back
    assert "md-unit-si" not in md.markdown_to_html("60 km/h", units={"km/h"}.__contains__)
    for bad in (dict(unit_si=_si), dict(units={"km/h"}.__contains__, unit_si="si")):
        with pytest.raises(ValueError):
            md.markdown_to_html("60 km/h", **bad)
    with pytest.raises(TypeError):
        md.markdown_to_html("60 km/h", units={"km/h"}.__contains__, unit_si=lambda unit, number, kind: 16.667)
    assert md.markdown_to_html("60 km/h", units={"km/h"}.__contains__, unit_si=lambda unit, number, kind: "<b>&") == (
        '<p>60 <span class="md-unit">km/h</span><small class="md-unit-si">（&lt;b&gt;&amp;）</small></p>\n')   # the words are escaped


def test_a_unit_span_says_which_quantity_and_unit_si_answers_for_it():
    """📐 [12 pt]{単位=長さ}: one spelling, several meanings. The writer says the quantity; the caller's unit_si reads it."""
    told = []

    def si(unit, number, kind):
        told.append((unit, number, kind))
        return {("pt", "12", "長さ"): "≈ 0.0042333 m", ("a", "3", "m²"): "300 m²", ("pt", None, "m"): "m"}.get((unit, number, kind))

    options = dict(bracketed_spans=True, units={"pt", "kg"}.__contains__, unit_si=si)
    html = md.markdown_to_html("[12 pt]{単位=長さ}、[3 a]{unit=m² 赤}、[pt]{単位=m}、[12 pt]{単位=体積}、[12 pt]{単位}、[速さ 60]{単位=m}、12 pt", **options)
    assert '<p>12 <span class="md-unit">pt</span><small class="md-unit-si">（≈ 0.0042333 m）</small>、' in html   # the unit alone is marked
    assert '<span class="md-tone-danger">3 <span class="md-unit">a</span><small class="md-unit-si">（300 m²）</small></span>' in html   # a is a unit on the writer's word
    assert '、<span class="md-unit">pt</span><small class="md-unit-si">（m）</small>、' in html                       # no number
    assert '、12 <span class="md-unit">pt</span>、<span class="md-unit">12 <span class="md-unit">pt</span></span>、' in html   # nothing to add; no quantity said: as before
    assert '<span class="md-unit">速さ 60</span>' in html and html.rstrip().endswith('12 <span class="md-unit">pt</span></p>')   # not a number and a unit: an ordinary span
    assert ("pt", "12", "長さ") in told and ("a", "3", "m²") in told and ("pt", "12", "体積") in told and ("pt", "12", None) in told
    assert md.markdown_to_terminal("[12 pt]{単位=長さ} と [3 a]{unit=m² 赤}", color=False, **options) == "12 pt（≈ 0.0042333 m） と 3 a（300 m²）\n"
    assert md.markdown_inline_to_terminal("[12 pt]{単位=長さ}", **options) == "12 \x1b[1;38;5;30mpt\x1b[0m\x1b[2m（≈ 0.0042333 m）\x1b[0m"
    assert md.markdown_to_html("[12 pt]{単位=長さ}", bracketed_spans=True) == '<p>12 <span class="md-unit">pt</span></p>\n'   # no unit_si: the mark alone
    assert md.markdown_to_html("[12 pt]{単位=}、[12 pt]{色=赤}", bracketed_spans=True).count("<span") == 0              # not this notation: text
    assert md.markdown_to_html("[12 pt]{単位=長さ}") == "<p>[12 pt]{単位=長さ}</p>\n"                                  # spans off: text


def test_mark_units_in_html_marks_a_drawings_units_and_leaves_its_words_and_code_alone():
    known = (UNITS | {"km/h", "s", "m", "℃", "cm"}).__contains__
    svg = ('<svg><text x="1">経過時間 (s)</text><title>5 kg</title><desc>5 kg</desc><rect/>'
           '<text>来客 (<tspan font-weight="bold">kg</tspan>)</text><text><tspan x="0">60 km/h</tspan><tspan x="0">で走る</tspan></text></svg>')
    assert md.mark_units_in_html(svg, known) == (
        '<svg><text x="1">経過時間 (<tspan font-weight="bold">s</tspan>)</text><title>5 kg</title><desc>5 kg</desc><rect/>'
        '<text>来客 (<tspan font-weight="bold">kg</tspan>)</text><text><tspan x="0">60 <tspan font-weight="bold">km/h</tspan></tspan>'
        '<tspan x="0">で走る</tspan></text></svg>')
    page = ('<figure><figcaption>速さ 60 km/h</figcaption><code>5 kg</code><pre>5 kg</pre><script>var a = "5 kg"; if (a<b>c) {}</script>'
            '<style>.x{width:5px}</style><p>体重 50 kg &amp; 身長 170 cm<br>5 kg</p><input value="5 kg"><textarea>5 kg</textarea>'
            '<math><mn>5</mn><mi>kg</mi></math><!-- 5 kg --><select><option>5 kg</option></select></figure>')
    marked = md.mark_units_in_html(page, known)
    assert marked.count('class="md-unit"') == 4 and '<figcaption>速さ 60 <span class="md-unit">km/h</span></figcaption>' in marked
    assert '体重 50 <span class="md-unit">kg</span> &amp; 身長 170 <span class="md-unit">cm</span><br>5 <span class="md-unit">kg</span></p>' in marked
    for kept in ('<code>5 kg</code>', '<pre>5 kg</pre>', 'var a = "5 kg"; if (a<b>c) {}', '<input value="5 kg">', '<textarea>5 kg</textarea>',
                 '<mn>5</mn><mi>kg</mi>', '<!-- 5 kg -->', '<option>5 kg</option>'):
        assert kept in marked
    words = lambda markup: re.sub(r"<[^>]*>", "", markup)   # noqa: E731  the same words, whatever was marked
    for drawn in (svg, page, "plain 5 kg", "", "<p>none</p>", '<svg><g><text>温度 25 ℃</text></g></svg><p>外 3 mL</p>'):
        assert words(md.mark_units_in_html(drawn, known)) == words(drawn)
    assert md.mark_units_in_html('<svg><text>5 kg</text></svg>', lambda text: False) == '<svg><text>5 kg</text></svg>'
    with pytest.raises(TypeError):
        md.mark_units_in_html(None, known)
    with pytest.raises(ValueError):
        md.mark_units_in_html("5 kg", {"kg"})
    # a fence renderer's drawing is read the same way when the document's units are on, and left as drawn when they are not
    drew = {"fig": lambda body: '<svg><text>経過時間 (s)</text></svg>'}
    assert '<tspan font-weight="bold">s</tspan>' in md.markdown_to_html("```fig\nx\n```\n", fence_renderers=drew, units=known)
    assert md.markdown_to_html("```fig\nx\n```\n", fence_renderers=drew) == '<svg><text>経過時間 (s)</text></svg>\n'
    with pytest.raises(TypeError):
        md.markdown_to_html("```fig\nx\n```\n", fence_renderers={"fig": lambda body: None}, units=known)



def test_nested_backtick_code_span_keeps_unit_annotation_out_of_code():
    source = "付けたくない所は `` `60 km/h` `` とコードで書きます。図の札の `5 kg` はそのまま。 60 km/h"
    options = dict(units={"km/h", "kg"}.__contains__, unit_si=_si, bracketed_spans=True)
    rendered = md.markdown_inline_to_html(source, **options)
    assert rendered.startswith("付けたくない所は <code>`60 km/h`</code> とコードで書きます。図の札の <code>5 kg</code> はそのまま。 ")
    assert rendered.count('class="md-unit"') == 1
    assert rendered.count('class="md-unit-si"') == 1
    plain = md.markdown_inline_to_terminal(source, color=False, **options)
    assert plain == "付けたくない所は `60 km/h` とコードで書きます。図の札の 5 kg はそのまま。 60 km/h（≈ 16.667 m·s⁻¹）"


@pytest.mark.parametrize("source,shown,html", [
    ("``x``` y``", "x``` y", "<code>x``` y</code>"),
    ("```x`y```", "x`y", "<code>x`y</code>"),
    ("`` ` ``", "`", "<code>`</code>"),
    ("` a `", "a", "<code>a</code>"),
    ("`  `", "  ", "<code>  </code>"),
    ("`x```", "`x```", "`x```"),
    ("``x``` `y`", "``x``` y", "``x``` <code>y</code>"),
    ("`` [x](https://example.org) ``", "[x](https://example.org)", "<code>[x](https://example.org)</code>"),
])
def test_code_span_requires_matching_complete_delimiter_run(source, shown, html):
    assert md.markdown_inline_to_html(source) == html
    assert md.markdown_inline_to_terminal(source, color=False) == shown


def test_table_cell_highlights_keep_quantity_and_escaped_text_in_all_projections():
    source = ("| 量 | 値 | 注記 |\n| --- | --- | --- |\n"
              "| [圧力]{青 太字} | [101325 Pa]{赤 マーカー} | ==確認== |\n"
              "| [周波数]{下線} | ==261.63 Hz== | [<img src=x onerror=x>]{黄 マーカー} |\n"
              "| 秒 | [0.5 s]{緑 マーカー} | [文]{style=evil} |\n")
    options = dict(bracketed_spans=True, inline_marks=True, units={"Pa", "Hz", "s"}.__contains__)
    html = md.markdown_to_html(source, **options)
    assert '<span class="md-tone-info md-bold">圧力</span>' in html
    assert '<span class="md-tone-danger md-marker">101325 <span class="md-unit">Pa</span></span>' in html
    assert '<mark>261.63 <span class="md-unit">Hz</span></mark>' in html
    assert '<span class="md-tone-success md-marker">0.5 <span class="md-unit">s</span></span>' in html
    assert "&lt;img src=x onerror=x&gt;" in html and "<img" not in html
    assert "[文]{style=evil}" in html
    assert html.count('class="md-unit"') == 3
    terminal = md.markdown_to_terminal(source, color=False, **options)
    assert all(value in terminal for value in ("101325 Pa", "261.63 Hz", "0.5 s", "確認", "[文]{style=evil}"))
    assert "\x1b" not in terminal and "{赤 マーカー}" not in terminal
    # Terminal color and the inverse-video highlighter are native SGR;
    # per-unit color/weight is still present in each quantity.
    colored = md.markdown_to_terminal(source, color=True, **options)
    assert "\x1b[31;7m101325 " in colored and "\x1b[7m261.63 " in colored
    assert all("\x1b[1;38;5;30m" + unit in colored for unit in ("Pa", "Hz", "s"))
    assert md.markdown_inline_to_html("`[5 kg]{赤}`", **options) == "<code>[5 kg]{赤}</code>"
