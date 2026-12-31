"""linkify=True: GFM-style bare links, stdlib only (no linkify-it-py)."""

import markdown


def test_bare_url_stays_literal_by_default():
    assert markdown.markdown_to_html("see https://example.com") == "<p>see https://example.com</p>\n"


def test_linkify_links_bare_www_and_email():
    html = markdown.markdown_to_html(
        "see https://example.com/a_(b), www.example.com/x. mail name@example.com.",
        linkify=True)
    assert '<a href="https://example.com/a_(b)">https://example.com/a_(b)</a>,' in html
    assert '<a href="http://www.example.com/x">www.example.com/x</a>.' in html
    assert '<a href="mailto:name@example.com">name@example.com</a>.' in html


def test_linkify_trims_punctuation_and_unmatched_brackets():
    html = markdown.markdown_to_html("(https://example.com/a) 日本語https://example.com/パス。次", linkify=True)
    assert '(<a href="https://example.com/a">https://example.com/a</a>)' in html
    assert '<a href="https://example.com/パス">https://example.com/パス</a>。次' in html


def test_linkify_leaves_code_links_and_angle_autolinks_alone():
    source = "`https://example.com` [x](https://example.com) <https://example.com>"
    assert markdown.markdown_to_html(source, linkify=True) == markdown.markdown_to_html(source)


def test_linkify_refuses_non_links():
    source = "not www.example or https://localhost/x or a@b"
    assert markdown.markdown_to_html(source, linkify=True) == f"<p>{source}</p>\n"


def test_linkify_terminal_osc8_without_duplicate_href():
    out = markdown.markdown_to_terminal("www.example.com name@example.com", linkify=True)
    assert "\x1b]8;;http://www.example.com\x1b\\" in out
    assert "\x1b]8;;mailto:name@example.com\x1b\\" in out
    assert "<http://www.example.com>" not in out
    assert markdown.markdown_to_terminal("www.example.com", linkify=True, color=False) == "www.example.com\n"


def test_linkify_inline_entry_points():
    assert markdown.markdown_inline_to_html("www.example.com", linkify=True) == \
        '<a href="http://www.example.com">www.example.com</a>'
    assert markdown.markdown_inline_to_html("www.example.com", linkify=True, links=False) == "www.example.com"


def test_linkify_ends_at_cjk_punctuation():
    for mark in "、。・：；！？，．‥…」』）】〉》〕〗〟’”］｝｡､":
        html = markdown.markdown_to_html(f"https://example.com/a{mark}次", linkify=True)
        assert '<a href="https://example.com/a">https://example.com/a</a>' + mark + "次" in html, mark
    html = markdown.markdown_to_html("https://example.com/パス，次", linkify=True)
    assert '<a href="https://example.com/パス">https://example.com/パス</a>，次' in html


def test_linkify_keeps_emphasis_around_cjk_punctuation():
    html = markdown.markdown_to_html(
        "**https://example.com/**、続き **https://example.com/a**、**https://example.com/b**。 ~~https://example.com/c~~、次",
        linkify=True)
    assert '<strong><a href="https://example.com/">https://example.com/</a></strong>、続き' in html
    assert '<strong><a href="https://example.com/a">https://example.com/a</a></strong>、' in html
    assert '<strong><a href="https://example.com/b">https://example.com/b</a></strong>。' in html
    assert '<del><a href="https://example.com/c">https://example.com/c</a></del>、次' in html
    out = markdown.markdown_to_terminal("https://example.com/a，次", linkify=True)
    assert "\x1b]8;;https://example.com/a\x1b\\" in out and "，次" in out
