"""∑ markdown_to_html / markdown_to_terminal(inline_math=renderer): a formula inside a sentence is drawn by the caller's owner; without the option nothing changes."""
from __future__ import annotations

import pytest

import markdown as md


def drawn(source):
    if "refuse" in source:
        raise ValueError("not a formula")
    return None if "none" in source else f"<math>{source}</math>"


@pytest.mark.parametrize("source, html", [
    ("質量 $m$ の物体、$N = -kx/2$。", "<p>質量 <math>m</math> の物体、<math>N = -kx/2</math>。</p>"),
    (r"\(a+b\) is the same", "<p><math>a+b</math> is the same</p>"),
    ("It costs $5 and $10.", "<p>It costs $5 and $10.</p>"),                     # prices: a digit follows the second sign
    ("$ x $ and 100$ $", "<p>$ x $ and 100$ $</p>"),                             # a space just inside the signs
    ("`$x$` and [a$b$](https://example.invalid/)", '<p><code>$x$</code> and <a href="https://example.invalid/">a$b$</a></p>'),
    ("$refuse$ and $none$ stay", "<p>$refuse$ and $none$ stay</p>"),           # the owner has no drawing: the source as written
    ("**$x$** and $a<b$", "<p><strong><math>x</math></strong> and <math>a<b</math></p>"),   # the renderer's HTML is trusted, as a fence renderer's is
    ("- item $E=mc^2$", "<ul>\n<li>item <math>E=mc^2</math></li>\n</ul>"),
])
def test_inline_math_is_drawn_by_the_callers_renderer(source, html):
    assert md.markdown_to_html(source, inline_math=drawn).strip() == html


def test_table_cells_headings_and_alerts_use_the_same_renderer():
    table = md.markdown_to_html("| a | $x^2$ |\n|---|---|\n| $y$ | 2 |", inline_math=drawn)
    assert "<th><math>x^2</math></th>" in table and "<td><math>y</math></td>" in table
    assert "<math>v</math>" in md.markdown_to_html("## 速さ $v$", inline_math=drawn)
    assert "<math>k</math>" in md.markdown_to_html("> [!NOTE]\n> ばね定数 $k$", inline_math=drawn)


@pytest.mark.parametrize("source", ["質量 $m$ の物体", r"\(a+b\)", "| $x$ |\n|---|\n| 1 |", "`$x$`", "$5 and $10"])
def test_without_the_option_the_output_is_unchanged(source):
    assert md.markdown_to_html(source) == md.markdown_to_html(source, inline_math=None)
    assert "<math>" not in md.markdown_to_html(source)


def test_terminal_takes_the_same_renderer_and_keeps_what_it_has_no_text_for():
    text = lambda source: None if "none" in source else "⟦" + source + "⟧"
    out = md.markdown_to_terminal(r"質量 $m$、$none_1$、$5 and $10、`$x$`", color=False, inline_math=text)
    assert out == "質量 ⟦m⟧、$none_1$、$5 and $10、$x$\n"
    assert md.markdown_to_terminal(r"$N = -\frac{1}{2}kx$", color=False) == "$N = -\\frac{1}{2}kx$\n"   # no renderer, no table here: as written
    assert not hasattr(md, "_TERMINAL_TEX_SYMBOLS") and not hasattr(md, "_terminal_math_text")
    assert md.markdown_to_terminal("$x$", color=False, inline_math=lambda source: "\x1b[31m" + source) == "\ufffd[31mx\n"   # no terminal escapes from a renderer


@pytest.mark.parametrize("bad", [1, "renderer", {}])
def test_a_renderer_must_be_callable(bad):
    with pytest.raises(ValueError):
        md.markdown_to_html("$x$", inline_math=bad)
    with pytest.raises(ValueError):
        md.markdown_to_terminal("$x$", inline_math=bad)


def test_a_renderer_returns_text():
    with pytest.raises(TypeError):
        md.markdown_to_html("$x$", inline_math=lambda source: 3)
