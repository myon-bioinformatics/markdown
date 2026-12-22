"""Generic fenced-block delegation; Markdown does not own producer schemas."""
import html
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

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

    def test_details_delegate_registered_fences_in_order(self):
        body = "日本語 & <script>\n:::\nvalue"
        rendered = '<figure data-note="&amp;lt;">描画</figure>\n'
        source = (":::details 詳細\n\nBefore\n\n" + fence("custom", body, "~~~~") +
                  "\nAfter\n:::\n\n" + fence("custom", "outside"))
        for options in ({}, {"attr_list": True}, {"raw_html": True},
                        {"raw_html": True, "attr_list": True}):
            calls = []
            def render(value):
                calls.append(value)
                return rendered
            with self.subTest(options=options):
                result = md.markdown_to_html(source, fence_renderers={"custom": render}, **options)
                self.assertEqual(calls, [body, "outside"])
                self.assertIn("<summary>詳細</summary>", result)
                self.assertLess(result.index("<p>Before</p>"), result.index(rendered))
                self.assertLess(result.index(rendered), result.index("<p>After</p>"))
                self.assertLess(result.index("</details>"), result.rindex(rendered))
                self.assertNotIn("<script>", result)
        terminal = md.markdown_to_terminal(source, color=False,
            fence_renderers={"custom": lambda value: "描画: " + value.splitlines()[0]})
        self.assertIn("描画: 日本語", terminal)
        self.assertIn("描画: outside", terminal)

    def test_details_unregistered_and_invalid_fences_remain_escaped(self):
        def no_call(value):
            self.fail("renderer must not be called")
        for block in (fence("unknown", "<script>"),
                      fence("custom extra", "<script>"),
                      "\x60\x60\x60custom\n<script>\n",
                      "\x60\x60\x60custom\n<script>\n\x60\x60\x60extra\n"):
            source = ":::details More\n" + block + ":::\n"
            with self.subTest(block=block):
                result = md.markdown_to_html(source, fence_renderers={"custom": no_call})
                self.assertIn("<pre><code", result)
                self.assertIn("&lt;script&gt;", result)
                self.assertNotIn("<script>", result)
        with self.assertRaises(json.JSONDecodeError):
            md.markdown_to_html(":::details More\n" + fence("custom", "broken") + ":::\n",
                                fence_renderers={"custom": json.loads})

    def test_default_unknown_and_malformed_fences_remain_code(self):
        def no_call(value):
            self.fail("renderer must not be called")
        for raw_html in (False, True):
            for source in (fence("unknown", "<script>"),
                           fence("ascii-flow additional", "<script>"),
                           "\x60\x60\x60ascii-flow\n<script>\n",
                           "\x60\x60\x60ascii-flow\n<script>\n\x60\x60\x60extra\n",
                           fence("text", "\x60\x60\x60ascii-flow\n{}")):
                with self.subTest(raw_html=raw_html, source=source):
                    result = md.markdown_to_html(source, raw_html=raw_html,
                                                 fence_renderers={"ascii-flow": no_call})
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
        for options in ({}, {"attr_list": True}, {"raw_html": True}, {"raw_html": True, "attr_list": True}):
            with self.subTest(options=options):
                with self.assertRaises(json.JSONDecodeError):
                    md.markdown_to_html(source, **options, fence_renderers={"custom": json.loads})
                with self.assertRaisesRegex(TypeError, "fence renderer must return HTML text"):
                    md.markdown_to_html(source, **options, fence_renderers={"custom": lambda _: 123})
                for mapping in ({"bad language": str}, {123: str}, {"custom": None}):
                    with self.assertRaises(ValueError):
                        md.markdown_to_html(source, **options, fence_renderers=mapping)

    def test_attr_list_mode_delegates_with_and_without_raw_html(self):
        source = fence("custom", "body") + "{: #diagram}\n"
        for raw_html in (False, True):
            with self.subTest(raw_html=raw_html):
                result = md.markdown_to_html(source, attr_list=True, raw_html=raw_html,
                                             fence_renderers={"custom": lambda body: "<figure>" + body + "</figure>"})
                self.assertIn('<figure id="diagram">body</figure>', result)

    def test_raw_containers_preserve_provider_html_and_ordinary_entity_rules(self):
        rendered = ('\n<math xmlns="http://www.w3.org/1998/Math/MathML" data-note="&amp;lt; &#60; &#x3c; &quot;">\n'
                    '<mfrac><mi>a</mi><mi>b</mi></mfrac><mtext>&amp;copy; &amp;#60;</mtext>\n</math>\n\n')
        source = ('<div class="grid" markdown="1">\n'
                  '<div class="card" markdown="1">\n'
                  '### Fraction\n\nText &lt;b&gt; &amp; c\n\n'
                  '`&lt;`\n\n' + fence("math", "fraction") +
                  '\n</div>\n\n## After\n\n</div>\n')
        result = md.markdown_to_html(source, raw_html=True, fence_renderers={"math": lambda _: rendered})
        self.assertEqual(result, '<div class="grid">\n<div class="card">\n<h3>Fraction</h3>\n'
                         '<p>Text &lt;b&gt; &amp; c</p>\n<p><code>&amp;lt;</code></p>\n' + rendered +
                         '\n</div>\n<h2>After</h2>\n</div>\n')
        escaped = md.markdown_to_html(source, fence_renderers={"math": lambda _: rendered})
        self.assertNotIn('<div class="grid">', escaped)
        self.assertIn('&lt;div class="grid" markdown="1"&gt;', escaped)
        self.assertIn(rendered, escaped)

    def test_fenced_container_tags_do_not_close_or_nest_raw_containers(self):
        body = '</div>\n<div>\n\x60\x60\x60\n<script> &amp;'
        for language in ("custom", "unknown"):
            for marker in ("~~~~", "\x60\x60\x60\x60"):
                calls = []
                def render(value):
                    calls.append(value)
                    return '<figure>' + html.escape(value) + '</figure>'
                with self.subTest(language=language, marker=marker):
                    source = '<div markdown="1">\n' + fence(language, body, marker) + '\n## After\n</div>\n'
                    result = md.markdown_to_html(source, raw_html=True, fence_renderers={"custom": render})
                    self.assertEqual(calls, [body] if language == "custom" else [])
                    self.assertTrue(result.startswith('<div>\n'), result)
                    self.assertTrue(result.endswith('<h2>After</h2>\n</div>\n'), result)
                    self.assertIn('&lt;/div&gt;', result)
                    self.assertNotIn('<script>', result)

    def test_provider_text_is_not_reinterpreted_during_restoration(self):
        first = '<figure>\x00markdown-fence-1\x00 &amp;lt;</figure>'
        second = '<figure>second &amp;copy;</figure>'
        rendered = {"first": first, "second": second}
        source = '\x00markdown-fence-0\x00\n\n' + fence("custom", "first") + '\n' + fence("custom", "second")
        result = md.markdown_to_html(source, raw_html=True, fence_renderers={"custom": rendered.__getitem__})
        self.assertEqual(result, '<p>\ufffdmarkdown-fence-0\ufffd</p>\n' + first + '\n' + second + '\n')

    def test_callbacks_are_call_local(self):
        source = fence("custom", "hello")
        self.assertIn("<figure>", md.markdown_to_html(
            source, fence_renderers={"custom": lambda body: "<figure>" + body + "</figure>"}))
        self.assertIn("<pre><code", md.markdown_to_html(source))


    @unittest.skipUnless(os.environ.get("ASCII_ARTIST_TEST_FILE"), "explicit producer fixture not supplied")
    def test_real_ascii_artist_markdown_and_temporary_stream(self):
        """Run the actual pinned producer and consumer without site packages."""
        root = Path(__file__).resolve().parents[1]
        producer = Path(os.environ["ASCII_ARTIST_TEST_FILE"]).resolve()
        self.assertTrue(producer.is_file(), producer)
        code = '''
import hashlib, json, sys, tempfile
from pathlib import Path
root, producer = Path(sys.argv[1]), Path(sys.argv[2])
sys.path[:0] = [str(root), str(producer.parent)]
import markdown as md
import ascii_artist as aa
assert Path(md.__file__).resolve() == root / "markdown.py"
assert Path(aa.__file__).resolve() == producer
spec = {"title": "責務の分離", "connector": "both", "align": "start",
        "sources": [{"title": "QueRyu", "note": "取得・保管"}],
        "steps": [{"title": "CCCC", "note": "<script> & 検証"},
                  {"title": "TalkCompress", "note": "圧縮戦略"}]}
with tempfile.SpooledTemporaryFile(max_size=32, mode="w+b") as stream:
    stream.write(json.dumps(spec, ensure_ascii=False).encode())
    stream.seek(0)
    source = aa.flow_markdown(json.load(stream))
with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as stream:
    stream.write(source)
    stream.seek(0)
    body = md.markdown_to_html(stream.read(), fence_renderers={"ascii-flow": aa.flow_fence_html})
assert body.rstrip("\\n") == aa.flow_html(spec)
assert "<script>" not in body and "&lt;script&gt;" in body
assert 'data-flow-connector="both"' in body and 'data-flow-align="start"' in body
assert 'content:"↓↑"' in aa.flow_fragment_css(theme="modern")
assert "<pre><code" in md.markdown_to_html(source)
folded = md.details("図の詳細", source)
folded_body = md.markdown_to_html(folded, fence_renderers={"ascii-flow": aa.flow_fence_html})
assert body.rstrip("\\n") in folded_body
assert folded_body.index("<summary>図の詳細</summary>") < folded_body.index(body.rstrip("\\n"))
assert folded_body.index(body.rstrip("\\n")) < folded_body.index("</details>")
print(hashlib.sha256(body.encode()).hexdigest())
'''
        run = subprocess.run([sys.executable, "-I", "-S", "-c", code, str(root), str(producer)],
                             capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertRegex(run.stdout.strip(), r"^[0-9a-f]{64}$")


class ToonFenceRendererTests(unittest.TestCase):
    def test_strict_codec_and_selected_callbacks(self):
        from types import SimpleNamespace
        from unittest.mock import Mock, ANY

        decoder = Mock(return_value={"math": {"frac": ["x", 2]}})
        value = Mock(return_value="<figure>math</figure>")
        text = Mock(return_value="<figure>blocks</figure>")
        callback = md.toon_fence_renderer(
            SimpleNamespace(loads=decoder), value_renderers={"math": value},
            text_renderers={"blocks": text},
        )
        source = "math:\n  frac[2]: x,2"
        self.assertEqual(md.markdown_to_html(fence("toon", source),
                         fence_renderers={"toon": callback}), "<figure>math</figure>\n")
        decoder.assert_called_once_with(source, strict=True, object_hook=ANY)
        self.assertEqual(md.markdown_to_html(md.details("数式", fence("toon", source)),
                         fence_renderers={"toon": callback}),
                         "<details>\n<summary>数式</summary>\n<figure>math</figure>\n</details>\n")
        self.assertEqual(decoder.call_count, 2)
        decoder.assert_called_with(source, strict=True, object_hook=ANY)
        self.assertEqual(value.call_count, 2)
        value.assert_called_with({"frac": ["x", 2]})
        text.assert_not_called()
        decoder.return_value = {"blocks": [{"text": "日本語"}]}
        self.assertEqual(callback("blocks"), "<figure>blocks</figure>")
        self.assertEqual(json.loads(text.call_args.args[0]), [{"text": "日本語"}])
        for document in (None, [], {}, {"raw": 1}, {1: "math"},
                         {"math": 1, "blocks": 2},
                         {"renderer": "math", "value": {"frac": ["x", 2]}}):
            decoder.return_value = document
            with self.assertRaises(ValueError):
                callback("invalid")
        self.assertEqual(value.call_count, 2)
        self.assertEqual(text.call_count, 1)
        self.assertIn("language-toon", md.markdown_to_html(fence("toon", source)))
        with self.assertRaises(ValueError):
            md.toon_fence_renderer(SimpleNamespace(loads=decoder),
                                   value_renderers={"x": value}, text_renderers={"x": text})

    def test_large_value_budget_is_local_to_one_trusted_renderer(self):
        from types import SimpleNamespace
        from unittest.mock import Mock

        decoder = Mock(return_value={"art": "ok"})
        body = "art[1]: " + "画" * 90000
        limit = len(body.encode())
        for bad in (True, None, 65536, float("inf")):
            with self.assertRaises(ValueError):
                md.ToonValueRenderer(str, bad)
        render = md.toon_fence_renderer(SimpleNamespace(loads=decoder),
            value_renderers={"art": md.ToonValueRenderer(str, limit), "math": str},
            text_renderers={"chart": str})
        for refused in (body + "a", "artist:" + body, "math:" + body, "chart:" + body):
            with self.assertRaisesRegex(ValueError, "byte limit"):
                render(refused)
        decoder.assert_not_called()
        self.assertEqual(render(body), "ok")
        self.assertEqual(render("art: " + "画" * 90000), "ok")
        decoder.return_value = {"math": "wrong"}
        with self.assertRaisesRegex(ValueError, "byte limit"):
            render(body)
        self.assertEqual(render("math: x"), "wrong")

    def test_transport_budgets_and_call_local_reset(self):
        from types import SimpleNamespace
        from unittest.mock import Mock

        decoder = Mock(return_value={"blocks": "ok"})
        consumer = Mock(return_value="ok")
        callback = md.toon_fence_renderer(SimpleNamespace(loads=decoder),
                                          text_renderers={"blocks": consumer})
        for source in (None, b"x", "a" * 65537, "あ" * 21846, "\ud800"):
            with self.assertRaises(ValueError):
                callback(source)
        decoder.assert_not_called()
        self.assertEqual(callback("a" * 65536), "ok")

        def loads(body, *, strict, object_hook):
            self.assertTrue(strict)
            for _ in range(4095):
                object_hook({"x": 1})
            if body == "overflow":
                object_hook({})
            return object_hook({"blocks": "ok"})

        decoder.side_effect = loads
        self.assertEqual(callback("at-limit"), "ok")
        with self.assertRaisesRegex(ValueError, "object/member limit"):
            callback("overflow")
        self.assertEqual(callback("at-limit"), "ok")
        decoder.side_effect = None
        decoder.return_value = {"blocks": "a" * (256 * 1024 - 2)}
        self.assertEqual(callback("boundary"), "ok")
        self.assertEqual(len(consumer.call_args.args[0].encode("utf-8")), 256 * 1024)
        consumer.reset_mock()
        decoder.return_value["blocks"] += "a"
        with self.assertRaisesRegex(ValueError, "decoded byte limit"):
            callback("overflow")
        consumer.assert_not_called()

    def test_keyless_fence_reaches_the_plain_renderer_without_toon_decoding(self):
        from types import SimpleNamespace
        from unittest.mock import Mock

        decoder = Mock(return_value={"math": {"frac": ["x", 2]}})
        math = Mock(return_value="<figure>tree</figure>")
        plain = Mock(return_value="<figure>line</figure>")
        callback = md.toon_fence_renderer(
            SimpleNamespace(loads=decoder), value_renderers={"math": math},
            plain_renderer=plain,
        )
        quoted = '"H"_2"O"'
        self.assertEqual(callback(quoted), "<figure>line</figure>")
        plain.assert_called_once_with(quoted)
        decoder.assert_not_called()
        math.assert_not_called()
        self.assertEqual(callback("# note\nv_T = sqrt(v_0^2)"), "<figure>line</figure>")
        plain.assert_called_with("# note\nv_T = sqrt(v_0^2)")
        decoder.assert_not_called()
        source = "math:\n  frac[2]: x,2"
        self.assertEqual(callback(source), "<figure>tree</figure>")
        decoder.assert_called_once()
        math.assert_called_once_with({"frac": ["x", 2]})
        self.assertEqual(plain.call_count, 2)
        decoder.return_value = {"series": []}
        with self.assertRaisesRegex(ValueError, "not selected"):
            callback("series:")
        # A quoted key is still a key, so the plain renderer does not take it.
        decoder.return_value = {"math": {"frac": ["x", 2]}}
        self.assertEqual(callback('"math":\n  frac[2]: x,2'), "<figure>tree</figure>")
        decoder.return_value = {"hints": [{"target": "#maps"}]}
        with self.assertRaisesRegex(ValueError, "not selected"):
            callback('hints[1]{target,title,text}:\n  "#maps",緯度,案内')
        decoder.return_value = {"diagram": []}
        with self.assertRaisesRegex(ValueError, "not selected"):
            callback("diagram[1]{x{v}}:\n  1")
        self.assertEqual(plain.call_count, 2)
        with self.assertRaises(ValueError):
            md.toon_fence_renderer(SimpleNamespace(loads=decoder), plain_renderer="line")
        bare = md.toon_fence_renderer(SimpleNamespace(loads=decoder),
                                      value_renderers={"math": math})
        decoder.side_effect = ValueError("Unexpected characters after closing quote")
        with self.assertRaises(ValueError):
            bare(quoted)

    def test_keyed_dispatch_handles_escaped_names_and_tabular_delimiters(self):
        from types import SimpleNamespace
        from unittest.mock import ANY, Mock

        render = Mock(return_value="<figure>table</figure>")
        plain = Mock()
        expected = [
            (r'"ta\"ble": 1', 'ta"ble', 1),
            ('table[1]{"{"}:\n  1', "table", [{"{": 1}]),
            ('table[1]{nested{"}",x}}:\n  1,2', "table", [{"nested": {"}": 1, "x": 2}}]),
            ("table[1|]{x|y}:\n  1|2", "table", [{"x": 1, "y": 2}]),
            ("table[1\t]{x\ty}:\n  1\t2", "table", [{"x": 1, "y": 2}]),
            ("table[1:]{x,y}:\n  row: 1,2", "table", {"row": {"x": 1, "y": 2}}),
        ]
        for source, key, value in expected:
            with self.subTest(source=source):
                decoder = Mock(return_value={key: value})
                callback = md.toon_fence_renderer(
                    SimpleNamespace(loads=decoder), value_renderers={key: render},
                    plain_renderer=plain,
                )
                self.assertEqual(callback(source), "<figure>table</figure>")
                decoder.assert_called_once_with(source, strict=True, object_hook=ANY)
                render.assert_called_with(value)
        plain.assert_not_called()


if __name__ == "__main__":
    unittest.main()
