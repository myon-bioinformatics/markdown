"""📖 markdown_to_html(definition_lists=True): ``term`` + ``: definition`` lines become ``<dl>``; without the option the output is unchanged."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

import pytest

import markdown as md

ROOT = Path(__file__).resolve().parents[1]
GOLDEN = json.loads((ROOT / "tests/fixtures/heading_ids_golden.json").read_text(encoding="utf-8"))["cases"]
SOURCE = "merge commit\n: keeps the branch\n: `git merge --no-ff`\n\nsquash\n: one commit\n"
DL = ("<dl>\n<dt>merge commit</dt>\n<dd>keeps the branch</dd>\n<dd><code>git merge --no-ff</code></dd>\n"
      "<dt>squash</dt>\n<dd>one commit</dd>\n</dl>\n")


def dl(source: str, **options) -> str:
    return md.markdown_to_html(source, definition_lists=True, **options)


def test_the_default_output_is_unchanged_and_the_option_is_off_by_default():
    paragraphs = "<p>merge commit : keeps the branch : <code>git merge --no-ff</code></p>\n<p>squash : one commit</p>\n"
    assert md.markdown_to_html(SOURCE) == paragraphs
    assert md.markdown_to_html(SOURCE, definition_lists=False) == paragraphs
    assert md.markdown_to_html(SOURCE, raw_html=True) == paragraphs


def test_a_term_with_definitions_and_groups_share_one_dl():
    assert dl(SOURCE) == DL
    assert dl(SOURCE.replace("\n\nsquash", "\nsquash")) == DL
    assert dl("a\n: b\n\n\n\nc\n: d\n") == "<dl>\n<dt>a</dt>\n<dd>b</dd>\n<dt>c</dt>\n<dd>d</dd>\n</dl>\n"


def test_tab_after_the_colon_and_an_indented_term_are_accepted():
    assert dl("  a  \n:\tb  \n") == "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>\n"


def test_term_and_definition_get_inline_rendering_and_escaping():
    assert dl("**a** <b>\n: [x](https://e.com) & `c` ~~d~~\n") == (
        "<dl>\n<dt><strong>a</strong> &lt;b&gt;</dt>\n"
        '<dd><a href="https://e.com">x</a> &amp; <code>c</code> <del>d</del></dd>\n</dl>\n')


def test_the_dl_ends_where_the_next_block_starts_and_blank_lines_are_not_swallowed():
    assert dl("a\n: b\nplain\n") == "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>\n<p>plain</p>\n"
    assert dl("a\n: b\n\nplain\n") == "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>\n<p>plain</p>\n"
    assert dl("a\n: b\n\n\n") == "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>\n"
    assert dl("a\n: b\n\n# h\n") == "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>\n<h1>h</h1>\n"
    assert dl("a\n: b\n- x\n") == "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>\n<ul>\n<li>x</li>\n</ul>\n"


def test_a_definition_line_without_a_term_stays_a_paragraph():
    assert dl(": orphan\n") == "<p>: orphan</p>\n"
    assert dl(": a\n: b\n") == "<p>: a : b</p>\n"
    assert dl("a\n:b\n") == "<p>a :b</p>\n"
    assert dl("a\n:\n") == "<p>a :</p>\n"
    assert dl("a\n: \n") == "<p>a :</p>\n"
    assert dl("a\n::: x\n") == "<p>a ::: x</p>\n"


def test_the_term_must_start_its_own_block():
    assert dl("para\nterm\n: def\n") == "<p>para term : def</p>\n"
    assert dl("para\n\nterm\n: def\n") == "<p>para</p>\n<dl>\n<dt>term</dt>\n<dd>def</dd>\n</dl>\n"


@pytest.mark.parametrize("opener", ["# h", "---", "> q", "- x", "1. x", "```\nx\n```", "| a | b |\n| - | - |", ":::note\nx\n:::"])
def test_other_block_lines_are_never_terms(opener):
    plain = md.markdown_to_html(opener + "\n: def\n")
    shown = dl(opener + "\n: def\n")
    assert shown == plain
    assert "<dl>" not in shown


def test_the_option_reaches_alert_bodies_and_raw_html_runs():
    note = ":::note\na\n: b\n:::\n"
    assert "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>" in dl(note)
    assert "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>" in dl("> [!NOTE]\n> a\n> : b\n")
    assert "<dl>" not in md.markdown_to_html(note)
    mixed = "<div>x</div>\n\na\n: b\n"
    assert dl(mixed, raw_html=True) == "<div>x</div>\n<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>\n"
    assert dl(SOURCE, raw_html=True) == DL
    assert dl(SOURCE, attr_list=True) == DL


@pytest.mark.parametrize("opener", ["# h", "---", "> q", "- x", "1. x", "```\nx\n```", "| a | b |\n| - | - |", ":::note\nx\n:::"])
@pytest.mark.parametrize("gap", ["", "\n"])
def test_a_following_block_line_is_never_a_term_even_after_a_dl(opener, gap):
    shown = dl("a\n: b\n" + gap + opener + "\n: def\n")
    assert shown == "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>\n" + md.markdown_to_html(opener + "\n: def\n")


def test_a_list_before_a_dl_is_closed():
    assert dl("- x\n\nterm\n: d\n") == "<ul>\n<li>x</li>\n</ul>\n<dl>\n<dt>term</dt>\n<dd>d</dd>\n</dl>\n"
    assert dl("1. x\nterm\n: d\n") == "<ol>\n<li>x</li>\n</ol>\n<dl>\n<dt>term</dt>\n<dd>d</dd>\n</dl>\n"


def test_the_other_options_still_apply_with_definition_lists():
    group = "<dl>\n<dt>a</dt>\n<dd>b</dd>\n</dl>\n"
    assert dl("# h {#myid}\n\na\n: b\n", attr_list=True) == '<h1 id="myid">h</h1>\n' + group
    assert dl("# h\n\na\n: b\n", heading_ids=True, reserved_ids=["h"]) == '<h1 id="h-1">h</h1>\n' + group
    assert dl("```x\ny\n```\n\na\n: b\n", fence_renderers={"x": lambda code: "<i>R</i>"}) == "<i>R</i>\n" + group


def test_the_option_does_not_leak_into_later_calls():
    assert dl(SOURCE) == DL
    assert md.markdown_to_html(SOURCE) != DL
    assert md._DEFINITION_LISTS.get() is False


def test_headings_ids_and_the_table_of_contents_are_unchanged():
    source = "# a\n\nterm\n: def\n\n## b\n"
    assert dl(source, heading_ids=True) == (
        '<h1 id="a">a</h1>\n<dl>\n<dt>term</dt>\n<dd>def</dd>\n</dl>\n<h2 id="b">b</h2>\n')
    assert md.table_of_contents(source) == "- [a](#a)\n  - [b](#b)\n"


@pytest.mark.parametrize("case", sorted(GOLDEN))
def test_the_golden_corpus_is_byte_identical_without_the_option_and_with_it_unless_it_has_a_definition(case):
    source = GOLDEN[case]["source"]
    assert md.markdown_to_html(source) == GOLDEN[case]["html"]
    assert md.markdown_to_html(source, definition_lists=False) == GOLDEN[case]["html"]
    if not any(re.match(r"^:[ \t]+\S", line) for line in source.splitlines()):
        assert dl(source) == GOLDEN[case]["html"]


FRAGMENTS = [
    "term", "other term", "**bold** term", ": def", ": `code` def", ":\tdef", ":bad", ":", ": ", "::: x", ":::note", ":::", ":::details S",
    "", "", "para", "# h", "---", "> q", "> [!NOTE]", "- l", "1. l", "```", "| a | b |", "| - | - |", "[^1]: n", "  indented",
]


def documents(count: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return ["\n".join(rng.choice(FRAGMENTS) for _ in range(rng.randint(1, 14))) for _ in range(count)]


def test_property_the_option_changes_only_documents_with_a_definition_line_and_always_yields_wellformed_dls():
    shape = re.compile(r"<dl>\n(?:<dt>[^\n]*</dt>\n(?:<dd>[^\n]*</dd>\n)+)+</dl>\n")
    seen = {"dl": 0, "same": 0}
    for source in documents(4000, 20261213):
        default = md.markdown_to_html(source)
        shown = dl(source)
        assert md.markdown_to_html(source, definition_lists=False) == default, repr(source)
        if "<dl>" not in shown:
            assert shown == default, repr(source)
            seen["same"] += 1
            continue
        seen["dl"] += 1
        assert re.search(r"^:[ \t]+\S", source, re.M), repr(source)
        assert shown.count("<dl>") == shown.count("</dl>") == len(shape.findall(shown)), repr(source)
    assert seen["dl"] > 100 and seen["same"] > 100, seen
