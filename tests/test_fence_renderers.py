"""Generic fenced-block delegation; Markdown does not own producer schemas."""
import html
import json
import unittest

import markdown as md


def fence(language, body, marker="\x60\x60\x60"):
    return marker + language + "\n" + body + "\n" + marker + "\n"


class FenceRendererTests(unittest.TestCase):
    def test_exact_delegation_with_surrounding_markdown_and_footnotes(self):
        body = '{"title":"日本語 & <script>","arbitrary":[1,2]}\n'
        calls = []
        def render(value):
            calls.append(value)
            return '<figure class="producer">' + html.escape(value) + "</figure>"
        source = "# Before\n\nA[^n]\n\n" + fence("ascii-flow", body) + "\nB[^n]\n\n[^n]: footnote\n"
        result = md.markdown_to_html(source, fence_renderers={"ascii-flow": render})
        self.assertEqual(calls, [body])
        self.assertIn("<h1>Before</h1>", result)
        self.assertIn('<figure class="producer">', result)
        self.assertIn("&lt;script&gt;", result)
        self.assertNotIn("<script>", result)
        self.assertEqual(result.count('class="footnotes"'), 1)
        self.assertIn("footnote", result)

    def test_default_unknown_and_malformed_fences_remain_code(self):
        def no_call(value):
            self.fail("renderer must not be called")
        for source in (fence("unknown", "<script>"),
                       fence("ascii-flow additional", "<script>"),
                       "\x60\x60\x60ascii-flow\n<script>\n",
                       "\x60\x60\x60ascii-flow\n<script>\n\x60\x60\x60extra\n",
                       fence("text", "\x60\x60\x60ascii-flow\n{}")):
            with self.subTest(source=source):
                result = md.markdown_to_html(source, fence_renderers={"ascii-flow": no_call})
                self.assertIn("<pre><code", result)
                self.assertNotIn("<figure", result)
                self.assertNotIn("<script>", result)
        source = fence("ascii-flow", "<script>")
        self.assertIn('class="language-ascii-flow"', md.markdown_to_html(source))
        self.assertIn("&lt;script&gt;", md.markdown_to_html(source))

    def test_tilde_and_longer_fences(self):
        calls = []
        def render(value):
            calls.append(value)
            return "<figure>ok</figure>"
        for marker in ("~~~", "\x60\x60\x60\x60"):
            result = md.markdown_to_html(fence("custom", '{"x": 2}', marker),
                                         fence_renderers={"custom": render})
            self.assertEqual(result, "<figure>ok</figure>\n")
        self.assertEqual(calls, ['{"x": 2}', '{"x": 2}'])

    def test_callback_failures_are_explicit(self):
        source = fence("custom", "broken")
        with self.assertRaises(json.JSONDecodeError):
            md.markdown_to_html(source, fence_renderers={"custom": json.loads})
        with self.assertRaises(TypeError):
            md.markdown_to_html(source, fence_renderers={"custom": lambda _: 123})
        for mapping in ({"bad language": str}, {123: str}, {"custom": None}):
            with self.assertRaises(ValueError):
                md.markdown_to_html(source, fence_renderers=mapping)

    def test_attr_list_mode_delegates_and_raw_html_is_explicitly_incompatible(self):
        source = fence("custom", "body") + "{: #diagram}\n"
        result = md.markdown_to_html(source, attr_list=True,
                                     fence_renderers={"custom": lambda body: "<figure>" + body + "</figure>"})
        self.assertIn('<figure id="diagram">body</figure>', result)
        with self.assertRaisesRegex(ValueError, "raw_html"):
            md.markdown_to_html(source, raw_html=True, fence_renderers={"custom": str})

    def test_callbacks_are_call_local(self):
        source = fence("custom", "hello")
        self.assertIn("<figure>", md.markdown_to_html(
            source, fence_renderers={"custom": lambda body: "<figure>" + body + "</figure>"}))
        self.assertIn("<pre><code", md.markdown_to_html(source))


if __name__ == "__main__":
    unittest.main()
