"""🏷️ markdown_to_html(bracketed_spans=True): [text]{.tone} / [text]{.badge .tone} become md-tone / md-badge spans; without the option the output is unchanged."""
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
GOLDEN = json.loads((ROOT / "tests/fixtures/bracketed_spans_golden.json").read_text(encoding="utf-8"))["cases"]
HEADING_GOLDEN = json.loads((ROOT / "tests/fixtures/heading_ids_golden.json").read_text(encoding="utf-8"))["cases"]
TONES = ("neutral", "accent", "info", "success", "warning", "danger")
STATIC_BANNED = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.I)


def bs(source: str, **options) -> str:
    return md.markdown_to_html(source, bracketed_spans=True, **options)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def test_the_default_output_is_unchanged_and_the_option_is_off_by_default():
    source = "[低]{.success} [Single]{.badge .info}\n"
    plain = "<p>[低]{.success} [Single]{.badge .info}</p>\n"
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
    assert bs("[低]{.success}") == '<p><span class="md-tone md-tone-success">低</span></p>\n'
    assert bs("[Single]{.badge .info}") == '<p><span class="md-badge md-tone-info">Single</span></p>\n'


@pytest.mark.parametrize("tone", TONES)
def test_every_tone_alone_with_a_badge_in_either_order(tone):
    assert bs(f"[a]{{.{tone}}}") == f'<p><span class="md-tone md-tone-{tone}">a</span></p>\n'
    badge = f'<p><span class="md-badge md-tone-{tone}">a</span></p>\n'
    assert bs(f"[a]{{.badge .{tone}}}") == badge
    assert bs(f"[a]{{.{tone}\t.badge}}") == badge
    assert bs(f"[a]{{ .{tone} }}") == f'<p><span class="md-tone md-tone-{tone}">a</span></p>\n'


def test_a_bare_badge_has_no_tone():
    assert bs("[b]{.badge}") == '<p><span class="md-badge">b</span></p>\n'


@pytest.mark.parametrize("attrs", [
    "{.bad}", "{.info .success}", "{.badge .badge}", "{#id}", "{.info key=v}", "{.infox}", "{.Info}", "{info}",
    "{.info.badge}", "{}", "{ }", "{.badge .info .badge}", "{: .info}", "{.info", "{.info #x}", '{.info title="t"}',
])
def test_any_other_class_or_attribute_stays_literal_text(attrs):
    source = "[a]" + attrs
    assert bs(source) == md.markdown_to_html(source)
    assert "<span" not in bs(source)


@pytest.mark.parametrize("source", ["![a]{.info}", "[a][b]{.info}", "[a] {.info}", "[a\nb]{.info}", "[]{.info}", "[a]{.info\n}",
                                    "[a]\n{.info}", "\\[a]{.info}x"[2:]])
def test_unclosed_or_split_syntax_stays_literal(source):
    if source.startswith("[a]{.info}"):
        assert bs(source).startswith('<p><span class="md-tone md-tone-info">a</span>')
        return
    assert "<span" not in bs(source)
    assert bs(source) == md.markdown_to_html(source)


def test_the_text_gets_inline_rendering_and_escaping_and_code_is_untouched():
    shown = bs("**[太字 *斜体*]{.warning}** [<img src=x onerror=alert(1)>]{.danger}")
    assert shown == ('<p><strong><span class="md-tone md-tone-warning">太字 <em>斜体</em></span></strong> '
                     '<span class="md-tone md-tone-danger">&lt;img src=x onerror=alert(1)&gt;</span></p>\n')
    assert bs("[`c` & ~~d~~]{.info}") == '<p><span class="md-tone md-tone-info"><code>c</code> &amp; <del>d</del></span></p>\n'
    assert bs("`[a]{.info}`") == "<p><code>[a]{.info}</code></p>\n"
    assert bs("```\n[a]{.info}\n```\n") == md.markdown_to_html("```\n[a]{.info}\n```\n")
    assert bs('[a"><script>]{.info}') == '<p><span class="md-tone md-tone-info">a"&gt;&lt;script&gt;</span></p>\n'


def test_footnote_references_stay():
    source = "x[^1] and [^1]{.info}\n\n[^1]: note\n"
    assert bs(source) == md.markdown_to_html(source)


def test_spans_in_tables_lists_headings_details_and_alert_titles():
    assert '<td><span class="md-tone md-tone-success">低</span></td>' in bs("| a |\n| --- |\n| [低]{.success} |\n")
    assert '<li><span class="md-badge md-tone-info">S</span></li>' in bs("- [S]{.badge .info}\n")
    assert '<summary><span class="md-tone md-tone-info">s</span></summary>' in bs(":::details [s]{.info}\nx\n:::\n")
    assert '<p class="markdown-alert-title"><span class="md-tone md-tone-danger">t</span></p>' in bs("> [!faq] [t]{.danger}\n> x\n")


def test_the_option_reaches_alert_bodies_and_raw_html_runs():
    span = '<span class="md-tone md-tone-info">a</span>'
    for source in ("> [!NOTE]\n> [a]{.info}\n", ":::note\n[a]{.info}\n:::\n", ":::message\n[a]{.info}\n:::\n",
                   ":::details S\n[a]{.info}\n:::\n"):
        assert span in bs(source), source
        assert "<span" not in md.markdown_to_html(source)
    mixed = '<div markdown="1">\n\n[a]{.info}\n\n</div>\n\n[b]{.badge}\n'
    assert bs(mixed, raw_html=True) == '<div>\n<p>' + span + '</p>\n</div>\n<p><span class="md-badge">b</span></p>\n'


def test_heading_ids_combine_and_agree_with_the_table_of_contents():
    source = "# h [a]{.info}\n\n## [b]{.badge .danger}\n"
    shown = bs(source, heading_ids=True)
    assert shown == ('<h1 id="h-ainfo">h <span class="md-tone md-tone-info">a</span></h1>\n'
                     '<h2 id="bbadge-danger"><span class="md-badge md-tone-danger">b</span></h2>\n')
    assert md.table_of_contents(source).count("](#h-ainfo)") == 1
    assert md.table_of_contents(source).count("](#bbadge-danger)") == 1


def test_the_other_options_still_apply_with_bracketed_spans():
    span = '<span class="md-tone md-tone-info">a</span>'
    assert bs("# h {#k}\n\n[a]{.info}\n", attr_list=True) == f'<h1 id="k">h</h1>\n<p>{span}</p>\n'
    assert bs("# h [a]{.info}\n", attr_list=True) == md.markdown_to_html("# h [a]{.info}\n", attr_list=True)
    assert bs("[a]{.info}\n: [b]{.badge}\n", definition_lists=True) == (
        f'<dl>\n<dt>{span}</dt>\n<dd><span class="md-badge">b</span></dd>\n</dl>\n')
    assert bs("```x\n[a]{.info}\n```\n\n[a]{.info}\n", fence_renderers={"x": lambda code: "<i>R</i>"}) == (
        f"<i>R</i>\n<p>{span}</p>\n")


def test_the_option_does_not_leak_into_later_calls():
    assert "<span" in bs("[a]{.info}")
    assert "<span" not in md.markdown_to_html("[a]{.info}")
    assert md._BRACKETED_SPANS.get() is False


def test_span_stylesheet_covers_every_tone_and_is_static_and_separate():
    css = md.span_stylesheet()
    assert "span_stylesheet" in md.__all__
    for tone in TONES:
        assert f".md-tone-{tone} {{" in css
    assert ".md-badge {" in css and ".md-tone {" in css and "overflow-wrap: anywhere" in css and "max-width: 100%" in css
    assert not STATIC_BANNED.search(css)
    assert "url(" not in css and "@import" not in css
    assert css not in md.default_stylesheet()
    assert css.count("{") == css.count("}")


def test_the_output_is_static():
    assert not STATIC_BANNED.search(bs(GOLDEN["long-label"]["source"] + GOLDEN["nested"]["source"]))


FRAGMENTS = [
    "[a]{.info}", "[b]{.badge .success}", "[c]{.bad}", "[d]{.badge}", "[e]{.info", "`[f]{.info}`", "**[g]{.danger}**", "x",
    "", "", "# h", "- l", "> q", "> [!NOTE]", ":::note", ":::", "```", "| a |", "| --- |", "[^1]", "[^1]: n", "[x](https://e.com)",
]


def documents(count: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return [" ".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 4))) + "\n" +
            "\n".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(0, 10))) for _ in range(count)]


def test_property_only_documents_with_a_span_change_and_every_span_class_is_allowed():
    allowed = {"md-tone md-tone-" + tone for tone in TONES} | {"md-badge md-tone-" + tone for tone in TONES} | {"md-badge"}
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
        assert set(re.findall(r'<span class="([^"]*)">', shown)) <= allowed, repr(source)
        assert shown.count("<span") == shown.count("</span>"), repr(source)
        assert shown.replace("<span", "").replace("</span>", "") != shown
    assert seen["changed"] > 100 and seen["same"] > 100, seen


def test_table_alignment_passes_through_with_bracketed_spans():
    shown = bs("| a |\n|:-:|\n| [低]{.success} |\n", table_alignment=True)
    assert '<td style="text-align:center"><span class="md-tone md-tone-success">低</span></td>' in shown
