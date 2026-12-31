"""🌙 span_stylesheet(): every tone and the unit color is a pair, one for light and one for dark grounds, chosen by the used
color-scheme. Contrast is computed from the declared colors (WCAG 2.x)."""
from __future__ import annotations

import markdown as md

AA = 4.5
PAIRS = {**md._SPAN_TONES, "unit": md._UNIT_COLORS}


def luminance(color: str) -> float:
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a: str, b: str) -> float:
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def test_each_pair_is_declared_light_first_and_then_by_color_scheme():
    css = md.span_stylesheet()
    plain, scheme = css.split("@supports (color: light-dark(#000, #fff)) {")
    for name, (light, dark) in PAIRS.items():
        rule = ".md-unit" if name == "unit" else f".md-tone-{name}"
        assert f"{rule} {{ --md-tone: {light}; }}" in plain
        assert f"{rule} {{ --md-tone: light-dark({light}, {dark}); }}" in scheme
    # A light page stays light when the browser prefers dark, and a dark page that follows the browser declares color-scheme.
    assert "prefers-color-scheme" not in css


def test_both_colors_read_at_aa_on_their_grounds_and_alerts_follow_the_scheme():
    assert "background: light-dark(#f6f8fa, #161b22)" in md.alert_stylesheet()
    for name, (light, dark) in PAIRS.items():
        for ground in ("#0d1117", "#0a0e10", "#000000", "#161b22", "#221a12"):
            assert contrast(dark, ground) >= AA, (name, ground)
        for ground in ("#ffffff", "#f6f8fa", "#fff8f0"):
            assert contrast(light, ground) >= AA, (name, ground)
    assert len({light for light, _ in PAIRS.values()}) == len({dark for _, dark in PAIRS.values()}) == len(PAIRS) == 7


def test_a_color_word_sets_only_the_color_and_a_unit_is_bold_by_itself():
    css = md.span_stylesheet()
    assert '[class*="md-tone-"], .md-unit { color: var(--md-tone); }' in css and ".md-bold, .md-unit { font-weight: 700; }" in css


def blend(tone: str, ground: str, fraction: float) -> str:
    """Opaque result of a tone mixed with transparent over a page (sRGB)."""
    return "#" + "".join(f"{round(int(tone[i:i + 2], 16) * fraction + int(ground[i:i + 2], 16) * (1 - fraction)):02x}"
                         for i in (1, 3, 5))


def test_highlight_keeps_nested_unit_and_tone_colors_legible_on_both_schemes():
    # The green and purple PSWB surfaces, the terminal and common/alert
    # surfaces: the same highlight must work for all document/table text.
    css = md.span_stylesheet()
    assert "mark, .md-marker {" in css
    assert "background: rgba(227, 179, 65, 0.10);" in css
    assert "background: color-mix(in srgb, var(--md-tone, #e3b341) 10%, transparent);" in css
    grounds = (
        ("#ffffff", "#f6f8fa", "#fff8f0", "#edf0ec", "#fffbfe", "#f7f2fa"),
        ("#0d1117", "#0a0e10", "#000000", "#161b22", "#221a12", "#11171a"),
    )
    for scheme, surfaces in enumerate(grounds):
        for ground in surfaces:
            colors = [pair[scheme] for pair in PAIRS.values()]
            for marker in [*colors, "#e3b341"]:
                highlight = blend(marker, ground, 0.10)
                for color in colors:
                    assert contrast(highlight, color) >= AA, (scheme, ground, marker, color)
    # Before: the 30% danger tint reduces the unit foreground below AA on the
    # light green page; the native yellow mark reduces it on a dark page.
    assert contrast(blend(PAIRS["danger"][0], "#edf0ec", 0.30), PAIRS["unit"][0]) < AA
    assert contrast("#ffff00", PAIRS["unit"][1]) < AA
