"""🌙 span_stylesheet(): tones and badges get colors for dark backgrounds where the used color-scheme is dark, or where
``data-md-scheme="dark"`` is set, and keep the light-background colors otherwise. Contrast is computed from the declared colors
(WCAG 2.x); the Chromium measurement is recorded in the pull request."""
from __future__ import annotations

import re

import markdown as md

LIGHT = {"neutral": "#57606a", "accent": "#8250df", "info": "#0969da", "success": "#1a7f37", "warning": "#9a6700", "danger": "#cf222e"}
DARK = {"neutral": "#9ea7b0", "accent": "#bf9bff", "info": "#6cb6ff", "success": "#4cc260", "warning": "#e3b341", "danger": "#ff8a80"}
DARK_GROUND = "#0d1117"  # the span's own background in the dark scheme, and GitHub's dark canvas
AA = 4.5


def luminance(color: str) -> float:
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a: str, b: str) -> float:
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def rules(css: str) -> list[tuple[str, str]]:
    return [(sel.strip(), body.strip()) for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css)]


def test_the_light_rules_are_unchanged_and_come_first():
    css = md.span_stylesheet()
    head = css[:css.index("@supports")]
    assert head == (
        ".md-tone, .md-badge { --md-tone: #57606a; }\n"
        ".md-tone { color: var(--md-tone); font-weight: 600; }\n"
        ".md-badge {\n  display: inline-block;\n  max-width: 100%;\n  box-sizing: border-box;\n  padding: 0 0.5em;\n"
        "  border: 1px solid currentColor;\n  border-radius: 999px;\n  color: var(--md-tone);\n  font-size: 0.85em;\n"
        "  line-height: 1.5;\n  overflow-wrap: anywhere;\n}\n"
        + "".join(f".md-tone-{tone} {{ --md-tone: {color}; }}\n" for tone, color in LIGHT.items())
    )


def test_light_dark_rules_are_guarded_by_supports_and_keep_the_light_color_first():
    css = md.span_stylesheet()
    block = css[css.index("@supports (color: light-dark(#000, #fff)) {"):css.index("\n}\n", css.index("@supports"))]
    assert ".md-tone, .md-badge { --md-tone: light-dark(#57606a, #9ea7b0); background-color: light-dark(transparent, #0d1117); }" in block
    for tone in LIGHT:
        assert f".md-tone-{tone} {{ --md-tone: light-dark({LIGHT[tone]}, {DARK[tone]}); }}" in block
    assert block.count("light-dark(") == 9  # the @supports condition and eight color pairs


def test_the_opt_in_attribute_rules_follow_the_light_dark_rules_with_no_added_specificity():
    css = md.span_stylesheet()
    tail = css[css.index("\n}\n", css.index("@supports")) + 3:]
    lines = tail.strip().splitlines()
    assert len(lines) == 7
    assert lines[0] == (':where([data-md-scheme="dark"]) :is(.md-tone, .md-badge), '
                        ':is(.md-tone, .md-badge):where([data-md-scheme="dark"]) { --md-tone: #9ea7b0; background-color: #0d1117; }')
    for line, tone in zip(lines[1:], LIGHT):
        assert line == (f':where([data-md-scheme="dark"]) .md-tone-{tone}, .md-tone-{tone}:where([data-md-scheme="dark"]) '
                        f"{{ --md-tone: {DARK[tone]}; }}")
    # :where() adds no specificity, so a consumer rule of one class placed after the stylesheet still wins, as before.
    assert all(sel.count(":where(") == sel.count("[data-md-scheme") for sel, _ in rules(tail))


def test_no_rule_depends_on_prefers_color_scheme():
    # A light page stays light when the browser prefers dark, and a dark page that follows the browser declares color-scheme.
    assert "prefers-color-scheme" not in md.span_stylesheet()
    assert md.span_stylesheet().count("{") == md.span_stylesheet().count("}")


def test_dark_colors_read_at_aa_on_dark_grounds_and_light_colors_on_white():
    for tone in LIGHT:
        for ground in (DARK_GROUND, "#0a0e10", "#000000", "#161b22"):
            assert contrast(DARK[tone], ground) >= AA, (tone, ground)
        assert contrast(LIGHT[tone], "#ffffff") >= AA, tone
        # A single color cannot serve both: the light colors fail on the dark grounds, which is why the dark set exists.
        assert contrast(LIGHT[tone], DARK_GROUND) < AA, tone
        assert contrast(DARK[tone], "#ffffff") < AA, tone


def test_the_dark_background_of_the_span_keeps_alerts_readable():
    # alert_stylesheet() paints #f6f8fa even on a dark page; the span's own dark background sits between them.
    for tone in DARK:
        assert contrast(DARK[tone], DARK_GROUND) >= AA
        assert contrast(DARK[tone], "#f6f8fa") < AA
