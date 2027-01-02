# markdown

<p align="center">
  <img src="https://myon-bioinformatics.github.io/markdown/icon.png" alt="markdown icon" width="160" />
</p>

[Icon](https://myon-bioinformatics.github.io/markdown/icon.png) · [Favicon](https://myon-bioinformatics.github.io/markdown/favicon.png)

A function-focused Python Markdown utility that runs on the standard library only.

📘 [利用ガイド / Usage guide](https://myon-bioinformatics.github.io/markdown/) (GitHub Pages)

[Performance evidence](#slotted-internal-scanner-records)

## GitHub About（推奨）

> Stdlib-only Markdown helpers for Python: read/write, section extraction, and HTML↔Markdown utilities for URLs and images. Reusable functions with a small stdio CLI; verified by tests.

## Purpose

This library grows the `markdown.py` module, used earlier in projects such as Ironmate, so it can be published on pip under the same file name.

- **Standard library first** — avoid adding runtime dependencies, and extend features within that limit. Standalone users copy the file from GitHub; the copied `markdown.py` keeps working on its own.
- **Function-focused** — an optional `md-market` CLI delegates to the same library helpers. Behavior is verified by tests. The processing in `demos/*.py` is checked directly as plain function calls that need no browser; optional Streamlit / Gradio front-end checks are also possible.
- **Planned API direction** — beyond the existing read / write / section extraction, expand the HTML↔Markdown helpers (URLs, image files, and so on).
- **ascii_artist** — ASCII art utilities have moved to [`myon-bioinformatics/ascii_artist`](https://github.com/myon-bioinformatics/ascii_artist) and are not bundled here.

<details>
<summary>🇯🇵 日本語</summary>

ironmate などで使っていた `markdown.py` を、同じファイル名のまま pip で配布できるように育てるライブラリです。

- **標準ライブラリ前提**: 実行時の依存関係は増やさず、その範囲で機能を充実させます。スタンドアロンで使う場合は GitHub からファイルをコピーします。コピーした `markdown.py` 単体のまま動きます。
- **関数提供に特化**: `md-market` CLI は同じ関数を呼ぶ最小の入口です。動作はテストで確認します。`demos/*.py` の処理も、ブラウザを使わない通常の関数呼び出しとして直接検証します。任意で Streamlit や Gradio の画面確認もできます。
- **API の方向性**: 既存の read / write / セクション抽出に加えて、HTML と Markdown の相互変換ヘルパ（URL や画像ファイルなど）を広げていきます。
- **ascii_artist**: ASCII アート関連のユーティリティは [`myon-bioinformatics/ascii_artist`](https://github.com/myon-bioinformatics/ascii_artist) に分離しており、このリポジトリには含めていません。
</details>

## Layout

| Path | Role |
| --- | --- |
| `markdown.py` | **Canonical vendoring artifact** — stdlib-only single module. Standalone users copy the file from GitHub; consumers may also pin it as `vendor/markdown.py` |
| `tests/` | pytest = correctness |
| `fixtures/` | Famous-README-inspired offline snippets + 📜 TOON fixture data (`provenance.toon`, `roundtrip.toon`, `meta.toon`) + `benchmark/` (real, sourced Markdown) |
| `demos/gradio_app.py` | Optional: paste/upload → instant analysis. `analyze()` has zero UI deps — call it directly |
| `demos/streamlit_app.py` | Optional: sectioned headings/links/images/HTML/code view. `build_view()` has zero UI deps — call it directly |
| `demos/chat_ui_demo.py` | Optional: generic mock chat screen — assistant replies built with `markdown.py`'s generation helpers, rendered by Gradio's `Chatbot` |
| `docs/antipatterns.md` | Stable library/integration anti-pattern IDs plus concrete CI/Docker/Playwright incidents, root causes, fixes, and regression lessons |
| `scripts/real_world_pages_report.py` | Local, best-effort report (not published; the README benchmark keeps only the counts): original vs. `html_to_markdown()`→`markdown_to_html()` round-trip, screenshotted via Playwright's own CLI, for every real HTML fixture in `fixtures/provenance.toon`. The page shell, stylesheet and table come from PySaiyanWeBoo's `web_ui` (dev group, pinned to a commit) |

## Optional Gradio-only nano environment

The stdlib-only `markdown.py` core needs no environment reduction. For the real
Gradio frontend, see the [opt-in, pinned nano-environment recipe](docs/nano-environment.md).
It keeps Gradio and its native dependencies, omits the separate Streamlit/browser
closure, and leaves all existing dependency groups, tests and CI unchanged.

## Quick use

Browser implementations of `split_slides` can consume the named JSON cases in
[`fixtures/contracts/slide-split.json`](fixtures/contracts/slide-split.json).
Each case contains the Markdown `input` and the expected `level`, `title`, `body`
and `content` for every slide. These cases are checked against this public API;
consumers should pin the fixture's source commit instead of importing test code.
They preserve the existing lexical fence behavior, YAML front matter, setext
underlines and empty middle slides. Import limits and display layout belong to
the consuming application. Change expected output only with an intentional API
contract change.

```python
import markdown as md_market

md_market.save_markdown("# Hello\n", "out.md")
sections = md_market.extract_sections(open("out.md", encoding="utf-8").read())
slides = md_market.split_slides("# One\n\nbody\n\n---\n\n# Two\n")  # pages at ---: title, body, content
inv = md_market.inventory(open("README.md", encoding="utf-8").read())
print(md_market.html_image_to_markdown('<img src="a.png" alt="A" />'))
print(md_market.make_link("Docs", "https://example.com"))

# GitHub alert (also flavor="qiita" / "zenn" / "obsidian" / "gitlab")
print(md_market.alert("NOTE", "Useful information that users should know"))

# build Markdown from scratch
report = md_market.section(
    "Summary",
    [
        md_market.key_value_table({"mode": "train", "epochs": 10}),
        md_market.bullet_list(["loss down", "iou up"]),
        md_market.blockquote("keep the contract small"),
    ],
)
print(report)

# library-side HTML + CSS (no separate .css asset required)
html = "<style>" + md_market.default_stylesheet() + "</style>\n" + md_market.markdown_to_html(report)
print(html)

# thin Markdown ↔ Kramdown IAL (headings / paragraphs only)
print(md_market.with_attributes(md_market.heading("Intro"), id="intro", classes="hero"))
print(md_market.markdown_to_kramdown("# Title {#intro .hero}"))
```




## Rich Markdown: producer-owned diagram rendering

Markdown does not construct a second diagram layout. A producer such as
[ascii_artist](https://github.com/myon-bioinformatics/ascii_artist) owns the
structure, validation, HTML and component CSS. Pass a trusted rendering
function explicitly when converting Markdown:

```python
import markdown as md
from ascii_artist import flow_markdown, flow_fence_html, flow_fragment_css

spec = {"title": "責務の分離", "connector": "both", "align": "start",
        "sources": [{"title": "QueRyu", "note": "取得・保管"}],
        "steps": [{"title": "CCCC", "note": "バイト変換・検証"},
                  {"title": "TalkCompress", "note": "圧縮戦略"}]}
source = "# Architecture\n\n" + flow_markdown(spec)
body = md.markdown_to_html(source, fence_renderers={"ascii-flow": flow_fence_html})
html = "<style>" + flow_fragment_css(theme="modern") + "</style>\n" + body
```

The same generic callback entry point handles bounded numeric-axis figures;
Markdown does not need a figure-specific renderer or a direct dependency on
ascii_artist:

~~~python
from ascii_artist import axis_markdown, axis_fence_html

recorded = {
    "schema": "ascii-artist-axis/1",
    "title": "Recorded interval and candidates",
    "min": 0, "max": 150,
    "direction": "ltr", "align": "center",
    "rows": [
        {"label": "Range", "segments": [{"from": 0, "to": 100}]},
        {"label": "Candidates", "markers": [
            {"value": 20, "tone": "success", "symbol": "dot"},
            {"value": 70, "tone": "warning", "symbol": "ring"},
            {"value": 130, "tone": "danger", "symbol": "cross"}]}
    ]
}
source = axis_markdown(recorded)
rendered = md.markdown_to_html(source, fence_renderers={"ascii-axis": axis_fence_html})
~~~

The figure producer validates its own JSON (including duplicate keys and finite
coordinates), and emits escaped, script-free SVG. The Markdown utility simply
delegates complete exact-language fences. File paths, stdin and cache references
are resolved by callers before supplying the Markdown or JSON source.

The `ascii-flow` fence is the transport format defined by ascii_artist.
Without a registered callback it remains escaped code; Mermaid remains an
alternative for platforms with Mermaid support. The caller can read/write
the Markdown using existing strings, paths, temporary files, or QueRyu cache,
without this library needing to know which storage was used.
Only a complete fence with exactly the registered language delegates; invalid
producer data raises the producer error.
The same registered callbacks work inside `:::details Summary` disclosures,
including `toon`, without enabling raw HTML. Without a callback, the fence
remains readable code. For example, with a host that registers `math`:

~~~~markdown
:::details 数式の詳細

```toon
math:
  frac[2]: x,2
```

:::
~~~~
A `:::details` / `:::cards` body is ordinary block Markdown rendered by the
document's own block renderer: GFM tables, lists, task lists, quotes,
`> [!NOTE]` alerts, rules, definition lists and footnote references work as
they do outside (HTML, terminal, and back through `html_to_markdown()`). A
heading line in a body stays paragraph text (`## x` as typed: no `<h1>`–`<h6>`,
no id, not listed by `table_of_contents()`; use `**bold**` for a title there),
and a block inside must be written with another number of colons (below).

🪆 Containers nest the way fences do (a four-backtick fence holds three-backtick
ones): an opener of N ≥ 3 colons is closed only by an unfenced line of exactly
N colons, and lines with another number of colons belong to the body. This
covers `details`, `cards`, `samples`, `:::note` and `:::message`.

```markdown
::::details 見本と書き方（3）
:::samples 見本
1枚目
---
2枚目
:::
::::
```

renders `<details>` holding the samples row; `::::cards` holds `:::details`
(a `---` inside the nested block stays its own rule and does not start a card),
`:::::details` > `::::cards` > `:::details` works the same, and `:::note` /
`:::message` render inside `::::details`. Limit: a block must use another
number of colons than every container around it. With the same number the
first such line closes the outer container and the inner opener stays text, as
before (`:::note` inside `:::details`). `html_to_markdown()` writes the
innermost container with three colons and each one around it with one more;
`details()`, `cards()` and `samples()` do the same when a body already holds
an unfenced line of three or more colons (otherwise their output is unchanged).
In the terminal each level indents by two more columns.

Callback HTML is trusted by the
caller, not a generic raw-HTML opt-in. Block IAL is supported. For trusted
authored layouts, `raw_html=True` also lets `markdown="1"` containers assemble
Markdown and registered figures into one HTML fragment. Ordinary prose keeps
its entity references; callback HTML passes through verbatim, including
entities in attributes and MathML. The host can embed that completed fragment
without rebuilding its sections or cards. Raw HTML remains escaped by default.

▦ Several examples or figures can share one place instead of stacking down the
page: `:::cards label` holds cards separated by an unfenced `---` line (bodies
follow the `:::details` contract: ordinary block Markdown, registered fences
included; nesting by colon count as above).
`markdown_to_html()` writes one `<div class="markdown-cards">` row of
`<section class="markdown-card">`, each ending with its place (`▦ 1 / 3`).
With `cards_stylesheet()` (part of `default_stylesheet()`) one card shows, the
next peeks at the edge, and the reader swipes or scrolls sideways (CSS
scroll-snap, no script); a tall card scrolls inside itself and print shows them
all. `markdown_to_terminal()` lists every card under `── 1 / 3 ──`,
`html_to_markdown()` restores the container, and `cards(items, label)` builds it:

~~~~markdown
:::cards 見本
1枚目の文。

```toon
math:
  frac[2]: x,2
```
---
2枚目の文。
---
3枚目。
:::
~~~~

✍ A handbook that shows drawn figures can keep the notation behind each one in
the same place: `:::samples label` is `:::cards`, and every card with a fence
that the caller's `fence_renderers` drew is followed by one more card showing
that fence as written (`<p class="markdown-card-source">✍ toon</p>` and an
ordinary `<pre><code class="language-toon">`), with its own place in `n / N`.
The source is written once: a card without a drawn fence gets no source card,
a fence with no renderer is code already and is not repeated, and with no
renderers the row is `:::cards`. The row is
`<div class="markdown-cards markdown-samples">` (same `cards_stylesheet()`),
the terminal prints `── 2 / 4 ✍ toon ──` and the fence as code,
`html_to_markdown()` restores `:::samples` and drops the source cards, and
`samples(items, label)` builds it:

~~~~markdown
:::samples 図と書き方
```toon
math:
  frac[2]: x,2
```
---
```toon
math:
  sqrt: x
```
:::
~~~~

This optional example requires a revision of ascii_artist providing
`flow_markdown`, `flow_fence_html`, and `flow_fragment_css`; neither
library imports the other automatically or adds a runtime dependency.


### Structured rich Markdown input (TOON)

The caller supplies the official TOON codec and chooses trusted callbacks.
Markdown owns bounded decoding and dispatch, not producer schemas,
HTML/CSS or codec implementation:

~~~python
import markdown as md
import toon_format
from ascii_artist import figure_fence_html

source = md.code_block(toon_format.dumps({"ascii-figure": figure_spec}), "toon")
render = md.toon_fence_renderer(
    toon_format, text_renderers={"ascii-figure": figure_fence_html},
)
body = md.markdown_to_html(source, fence_renderers={"toon": render})
~~~

A document selects its display once, as its only top-level key. For example,
`math:\n  frac[2]: x,2` needs no `renderer` or `value` fields. Unknown names,
multiple top-level keys and the retired `renderer`/`value` envelope are rejected.
When the host supplies `plain_renderer`, a fence with no top-level key is passed
to that callback as written. Quoted formula text is not decoded as TOON.
Keyed documents keep the existing dispatch.
The host can register short figure names against the producer's existing APIs;
Markdown does not infer a chart type from its data.

A value renderer receives the decoded value directly (for example a math
formula constructor). A text renderer receives bounded JSON for an existing
fence API. Only the caller's selected names are accepted; the input cannot
register code or import providers. The codec is optional and never imported
by Markdown. The transport limits are 64 KiB UTF-8 input, 8,192 completed
object/member units and 256 KiB UTF-8 JSON transfer to text callbacks.
For a large asset, register its value callback as
`ToonValueRenderer(draw, max_bytes=source_budget)`. Only that key in plain
`key:` or `key[n]:` form gets the larger input budget. The strict codec,
object count and all other callbacks keep their existing checks.
The producer remains responsible for its own data bounds and validation.

## Distribution and vendoring names

This repository intentionally separates the **vendored filename** from the planned **PyPI/import name**.

- Source/vendoring artifact: `markdown.py`
- Typical vendored destination: `vendor/markdown.py`
- Planned PyPI distribution name: `md-market`
- uv git distribution name: `md-market` (no runtime dependencies)
- Python module/file name: `markdown.py`

`md-market` is only the distribution name. The actual module remains the single-file `markdown.py`, preserving the project's stdlib-only, copy-one-file vendoring model. The repository root is an installable uv project; wheel and source distribution package that same one file, so local copying, installation and vendoring have one source of truth. Consumers can audit its exact source revision without a runtime package dependency.

Standalone users copy the file from GitHub. That copy stays standard-library only and keeps working on its own. Environments that install through uv use the repository URL below, which installs the same module and adds no runtime dependencies:

```sh
uv pip install git+https://github.com/myon-bioinformatics/markdown
```

Ironmate is a vendored consumer: changes are developed here first, then a reviewed snapshot of `markdown.py` is refreshed in Ironmate.


## Lightweight HTML DOM helpers

`HtmlNode` is a small, stdlib-only normalized tree for conversion work. It is
**not** a browser DOM and does not claim HTML5 tree-construction fidelity.

- `parse_html_dom(html)` builds a root/element/text tree with lowercase tags.
- `dom_to_html(node)` serializes only the supported safe tag subset.
- `dom_to_markdown(node)` reuses the existing conservative HTML→Markdown
  contract; `<details><summary>` is preserved as the repository's
  `:::details` form.
- `markdown_to_dom(markdown)` converts through the existing
  `markdown_to_html()` subset and then parses the sanitized tree.
- `markdown_to_blocks(markdown)` / `blocks_to_markdown(blocks)` give and take a flat list of blocks (heading, text, quote,
  item, table, code, rule; text in `runs` with bold, italic, strike, code and href) for a writer that knows no Markdown,
  such as Ironmate's `page_ooxml` (Word, PowerPoint, Excel). What a block cannot say (an image, a footnote, an alert's
  marker, a fence of any language) stays as the Markdown that was typed, so it comes back.

The boundary is intentionally conservative: `script` / `style` subtrees,
event attributes such as `onclick`, inline `style=`, and unsafe absolute URL
schemes are dropped. `http`, `https`, `mailto`, and relative URLs remain
allowed; unambiguous `host:port` references such as `example.com:8080/path`
are normalized to network-path form (`//example.com:8080/path`) so they are
not mistaken for custom schemes. This is a dangerous-scheme rejection policy,
not an absolute-URL-only allowlist. The same URL policy is shared by DOM
serialization and the existing Markdown link/image/autolink HTML helpers.
Rejected links degrade to plain text
and rejected images to alt text rather than leaving empty `href` / `src`
attributes or `[text]()` intermediates. Unknown tags degrade to transparent
containers so safe text and supported descendants remain available. Existing
`html_to_markdown()` and `markdown_to_html()` are not rewritten around the DOM
layer in this first contract-focused step.


### Code-block newline round trips

HTML-to-Markdown conversion reuses a code block's terminal LF as the fence
separator. It preserves multiple terminal/internal blank lines instead of
collapsing them as paragraph spacing. Regression checks compare restored code
text to the original, including indentation and trailing spaces; stable
Markdown alone does not establish a lossless round trip.

Fenced Markdown remains line-oriented: HTML code with **no terminal LF** is
rendered with one terminal LF by the existing Markdown renderer. This known
normalization is explicitly tested, and is not counted as exact preservation.
This change does not promise arbitrary HTML/CSS reversibility.

Code inside `<details>` now preserves its pre/code structure and literal blank
lines through the repository's `:::details` form. For example,
`<details><summary>Code</summary><pre><code>a\n\n\n\n</code></pre></details>`
(where `\n` denotes LF) retains all four linefeeds. The details reader uses the
shared fence scanner and code renderer; a literal `:::` inside code does not
close the container. Unclosed code fences consume through EOF like standalone
code. Other nested block types retain the existing paragraph-only contract.
No metadata for restoring absent terminal linefeeds is added.

## Converter contract audit

`html_to_markdown()` owns the single HTML conversion engine directly. The
lightweight DOM path delegates to it after DOM serialization. The HTML engine
does not call the DOM adapter.

Both paths reuse the same URL policy: unsafe absolute schemes degrade to
visible link text or image alt text, while safe URLs remain links/images.
An unambiguous host:port value such as `example.com:8080/path` becomes
`//example.com:8080/path`. Empty or fully suppressed input returns `""`;
non-empty Markdown has exactly one trailing newline. Details/summary uses
the `:::details Summary ... :::` contract.

The single converter-contract audit records direct-vs-DOM HTML→Markdown
parity, output lengths, hashes and previews, plus Markdown/HTML/DOM round-trip
stability and structured format cycles. Distinct synthetic HTML inputs and
vendored real-world fixtures are evaluated once per case. The `html_parity`
summary distinguishes parity failures from other round-trip divergence.
Fewer than two real-world HTML fixtures is too thin for a DOM-first decision;
selection of only some cases is explicitly marked as such.

Schema v4 separates exact-round-trip mismatches (`raw_divergent_case_ids`)
from documented irreversible contracts (`expected_lossy_case_ids`) and
unexplained divergence (`divergent_case_ids`). Markdown footnotes are
intentionally lowered to HTML anchors and a footnotes section; original
`[^id]` syntax is not reconstructed. Observed divergence is not automatically
a bug, and the report does not switch conversion paths.

```bash
python scripts/converter_contract_audit.py --out converter_contract_audit.json
```

URL scheme safety for conversion paths is centralized in
`_sanitize_url_scheme()`: new HTML→Markdown or Markdown→HTML URL-consuming
conversion code must reuse that helper rather than introduce an independent
scheme check. Extraction helpers such as `extract_links()` /
`extract_images()` only report source content, and builders such as
`make_link()` / `make_image()` continue to treat the caller-supplied URL as
caller responsibility; changing those contracts is a separate design decision.

DOM-specific preprocessing such as `details` handling stays in
`dom_to_markdown()`; the internal HTML engine remains DOM-agnostic. Nested-list
behavior, whitespace normalization, safe-tag expansion, and any eventual
DOM-first switch are intentionally deferred to later PRs after this scaffold
has made their effects measurable.

## Context helpers

PR #12 adds small, deterministic helpers for preparing Markdown before it
is shown to an LLM or a chat UI. They are intentionally heuristic utilities,
not a CommonMark parser and not a summarizer.

- extract_section(content, heading_name, *, level=None, partial=False) returns
  one ATX heading and its nested children, stopping at the next heading at the
  same or a higher level.
- strip_prose_keep_structure(content) keeps headings, lists, blockquotes,
  thematic breaks, recognized pipe tables, complete standalone display math,
  and fenced code while dropping ordinary prose lines.
- extract_display_math(content) returns complete standalone `$$ ... $$` or
  `\[ ... \]` blocks with original source and inclusive one-based line ranges.
  It does not render TeX or infer mathematical meaning. It does
  not call an LLM or summarize text.
- minify_markdown(content, strip_html=True) removes HTML comments when
  requested, collapses runs of blank lines, and strips surrounding whitespace.
- safe_truncate(content, max_chars) enforces a hard character limit and closes
  an open fenced block when there is room to do so.

These helpers do not add runtime dependencies, fetch URLs, define a chat
history format, or introduce a protocol/schema. Conversation compression,
key/value parsing rules, and broader HTML conversion remain separate future
design topics.

## Dialects, system formats, directory trees, LLM output

All stdlib-only; `SUPPORTED` lists them machine-readably and each docstring
states its contract.

- Wiki/chat dialects (both directions): `markdown_to_slack_mrkdwn` /
  `slack_mrkdwn_to_markdown`, `markdown_to_org` / `org_to_markdown`,
  `markdown_to_mediawiki` / `mediawiki_to_markdown`, `markdown_to_jira` /
  `jira_to_markdown`, and `markdown_to_chat_messages` /
  `chat_messages_to_markdown` (roles in `CHAT_ROLES`).
- System formats: `calendar_to_markdown`, `platform_to_markdown`,
  `email_to_markdown` / `markdown_to_email` (header injection is rejected), and
  the one-way `markdown_to_man` (troff requests cannot be injected from text or
  `.TH` fields), and `markdown_to_terminal` — the rich-terminal counterpart of
  `markdown_to_html` (ANSI SGR whose colours read on a black and on a white terminal, OSC 8 links,
  box-drawing tables aligned by display width; source text cannot inject escapes; `color=False` for pipes).
  Same source, two renderers: semantics in the Markdown/TOON, presentation in
  the renderer. Figures are drawn by their owners through `fence_renderers`,
  the same hook as `markdown_to_html`: pass, for example, ascii_artist's
  `figure_fence_renderer("ansi")` for `ascii-figure` fences, or a
  `toon_fence_renderer` whose callbacks return text, and the terminal shows
  what the owner drew; a renderer returns `None` for a fence its owner has no text form for, and such a fence, like one with no renderer, stays source. Footnotes
  are numbered in reference order and collected at the end, `:::details`
  becomes a `▸ summary` line with an indented body, `:::cards` a `▦ label（N）`
  line with every card under `── n / N ──` (`:::samples` adds `── n / N ✍ toon ──` and the
  fence as code after a card whose fence was drawn), and inline/display
  math plus `latex` fences go to the caller's `inline_math` renderer for their
  text form (this module finds where a formula starts and ends and keeps no
  symbol table: with no renderer a formula stays as written). Not
  yet: Mermaid figures (shown as source) and raw HTML.
- Plain text: `markdown_to_plain_text` drops block markers, unwraps inline marks
  and writes a link as `words (url)`, keeping fenced code as written (a clipboard's
  "copy as plain", a notification, a search index).
- Reading aloud: `markdown_to_spoken` gives what a voice reads, paragraph by paragraph, with the reading of each
  ruby (`{東雲|しののめ}`, `{Python|/ˈpaɪθən/}`). `markdown_readings` takes the words a document registers once in a
  `readings[n]{text,reading}:` TOON fence, and `ruby=` draws them wherever they stand: one table for the page and the voice
- Directory trees: `markdown_to_directory_tree` / `directory_tree_to_markdown`,
  `tree_text_to_markdown` / `markdown_to_tree_text`, `directory_to_markdown`,
  and `scaffold_from_markdown`. Listings accept any name the tree format can
  represent; `scaffold_from_markdown` only creates names valid on POSIX and
  Windows alike, and never outside the root or over an existing file.
- LLM output: `split_reasoning`, `compact_llm_output`, `llm_output_digest`,
  `extract_identifiers` (see the `llm io` section marker in `markdown.py`).

## 🎞️ Browser evidence

![The chat UI demo rendering a table, code and a list at desktop and phone widths, then the repository diagnostics page](docs/evidence/browser.gif)

Recorded 2026-11-24 at Markdown commit `583589b` with BrowserTestKit's `evidence_gif.py`. The same GIF is the 🎞 tab of the [usage guide](https://myon-bioinformatics.github.io/markdown/).

🗓️ 2026-11-24 · 🧭 Chromium 153 · 🐧 Linux · receipt [`docs/evidence/browser.json`](docs/evidence/browser.json)

| 🧪 Shot | ✅ |
| --- | :-: |
| 💬 chat UI demo (Gradio, 1280×800 px): table → code → list | ✅ |
| 📱 chat UI demo (392×848 px) | ✅ |
| 🩺 repository diagnostics | ✅ |

🚫 Not in the GIF: the real-world page (vendored for parser benchmarks only, not redistribution). Firefox / WebKit not installed.

🔁 Re-record (the 💬 chat demo on :7861, then the Pages tree as CI builds it: 📘 guide + icons, 🩺 diagnostics):

```sh
GRADIO_SERVER_PORT=7861 uv run --locked --only-group frontend-gradio python demos/chat_ui_demo.py &
uv run --no-project --with git+https://github.com/myon-bioinformatics/PySaiyanWeBoo python -c "from pswlib import guide as p; p.guide_site(site='/tmp/site', repository='myon-bioinformatics/markdown', **p.guide_inputs())"
uv run --locked --only-group pages python scripts/markdown_repository_diagnostics.py /tmp/site
uvx --from git+https://github.com/myon-bioinformatics/BrowserTestKit evidence-gif docs/evidence/browser.gif --serve /tmp/site --force   # 🧾 plan: browser.json
```

## Benchmark: how far does this get on real Markdown?

`tests/test_benchmarks.py` runs real, published Markdown — not just this repo's own
README — through `markdown.py` and records, reproducibly, what works and what doesn't. The goal
isn't "pass everything" (this is explicitly not a full CommonMark/GFM engine — see Capability
stance below); it's knowing exactly where the edges are, and pinning that down so a real change
is a deliberate decision, not a silent regression.

Sources (full provenance — commit SHA, license, exact excerpted line ranges — in
[`fixtures/provenance.toon`](fixtures/provenance.toon)). Excerpts are fetched verbatim from the pinned commit, with only GitHub Docs' own
Liquid templating stripped from prose lines (never from fenced code); `fetched_at` is when the benchmark was built.
A plain website has no commit, so its provenance is `fetched_at` plus the SHA-256 of the vendored bytes):

- **CommonMark spec** (`fixtures/benchmark/commonmark_examples.toon`) — 13 of the spec's own 655
  numbered examples (spec version 0.31.2), covering headings, emphasis, nested emphasis, escaping,
  blockquotes, nested lists, fenced/inline code, horizontal rules, links, and two emphasis edge cases
- **GitHub Docs** (`fixtures/benchmark/github_docs_markdown.md`) — real excerpts from
  [github/docs](https://github.com/github/docs)'s own Markdown-writing documentation, covering
  headings, links, images, fenced code (including a fence nested inside a fence), nested lists,
  tables, task lists, autolinks, alerts, footnotes, and inline HTML
- **nodejs/node's `CONTRIBUTING.md`** (`fixtures/benchmark/contributing_example.md`) — a real OSS
  contributing guide, close to verbatim
- **axios/axios's `CHANGELOG.md`** (`fixtures/benchmark/changelog_example.md`) — the real first 400
  (of 1416) lines, for long-input stability with many headings/links/lists/version strings
- **とほほのWWW入門** (`fixtures/benchmark/tohoho_web_home.html`) — the real, live top page (not a git
  repo, so provenance is `fetched_at` + sha256 instead of a commit SHA): 1 `<h1>`, 24 `<h2>`, 263
  `<a href>`, `<header>`/`<aside>`/`<main>`/`<footer>` semantic wrappers, a `<form>`, and inline
  `<script>` ad blocks — a real, dense page for `html_to_markdown()` (the *other* direction), not
  just the small synthetic snippet `test_benchmarks.py` used to rely on alone

Results, CommonMark spec examples:

| Construct | Classification |
| --- | --- |
| ATX headings, emphasis (basic), fenced code, inline code, horizontal rule, links | PASS |
| nested emphasis (`**foo *bar* baz**`) | DEGRADED — the inner `*bar*` parses, the outer `**` doesn't |
| nested lists | PASS — simple indentation-based nested ul/ol structure is preserved |
| blockquotes | DEGRADED — consecutive `>` lines become `<blockquote><p>…</p></blockquote>`; inner ATX headings/lists/tables stay paragraph text; blank `>` lines split paragraphs |
| backslash escaping | FAIL — not implemented; `\*` stays literal instead of suppressing emphasis |
| emphasis edge cases (asymmetric delimiter runs, whitespace-adjacent delimiters) | FAIL |

Results, GitHub-flavored constructs found inside the real GitHub Docs excerpt:

| Construct | Classification |
| --- | --- |
| headings, links, images, fenced code (incl. fence-in-fence), inline code | PASS |
| nested lists | PASS — simple indentation-based nested ul/ol structure is preserved |
| tables | PASS — simple GFM pipe tables (header + `\| --- \|` delimiter) render as `<table>/<thead>/<th>/<tbody>/<td>`; cell text is escaped and reuses the inline renderer. Alignment colons are accepted, not emitted as attributes. Pipe rows without a delimiter stay paragraphs. |
| strikethrough (`~~text~~`) | PASS — renders as `<del>text</del>`; unmatched `~~` stays literal |
| task lists | PASS — `- [ ]` / `- [x]` / `- [X]` (also `*` / `+`) become `<li>` with a disabled checkbox; mixed with ordinary bullets in one `<ul>`. This fixture's Task lists section only shows the syntax in inline code, so it stays literal there. `1. [ ]` is not a task. |
| footnotes | PASS — live `[^id]` plus `[^id]:` definitions become superscript links and a trailing `<section class="footnotes">`. This fixture's Footnotes section only shows the syntax in a fenced example, so it stays code there. Undefined refs stay literal; duplicate ids: first definition wins. |
| autolinks | DEGRADED — `<https://…>` / `<http://…>` become `<a href>`; bare URLs stay literal by default (`linkify=True` links bare http(s)/www./email, stdlib only). Arbitrary `<tag>` (including `<script>`) is escaped, not linked. |
| alerts (`> [!NOTE]`) | PASS — GitHub uppercase `[!NOTE]`/`[!TIP]`/`[!IMPORTANT]`/`[!WARNING]`/`[!CAUTION]` (no same-line title) render as `<aside class="markdown-alert">`. Qiita `:::note`, Zenn `:::message`, and Obsidian callouts are also supported. Ordinary `>` quotes render as `<blockquote>`; alerts still win when the opener is `[!TYPE]`. |
| inline HTML | UNSUPPORTED — escaped, not passed through |

```bash
uv run pytest tests/test_benchmarks.py -v
```

All three run in the default `pytest` — no extra dependency installs. `test_benchmarks.py`
is a separate, exploratory HTML → Markdown → HTML round trip; it's deliberately not part of the
PASS/DEGRADED/UNSUPPORTED/FAIL grading above.

Results, `html_to_markdown()` on the real とほほのWWW入門 page: every one of its 25 headings and 263
links survives as a real Markdown construct (`test_tohoho_headings_and_links_survive_html_to_markdown`),
and the round trip back to HTML keeps all of them too. `<header>`/`<aside>`/`<main>`/`<footer>` aren't
in `_HTMLToMarkdownParser`'s handled-tag list, so they contribute no Markdown syntax of their own, but
the real text they wrap still survives (same "unsupported tag, text not data" fallback as unhandled wrapper tags; simple ``<table>`` is now converted to GFM pipes).
`<script>` content is suppressed, not leaked, same as `<style>`.

Construct counts on [とほほのWWW入門](https://www.tohoho-web.com/) (the vendored copy fetched 2026-09-19, `html_to_markdown()` → `markdown_to_html()`):

| 🏷️ Tag | 📄 Original HTML | 🔁 Round trip |
| --- | ---: | ---: |
| `<h1>` | 1 | 1 |
| `<h2>` | 24 | 24 |
| `<a>` | 263 | 263 |
| `<img>` | 2 | 2 |

Only these counts are shown here. The page's HTML and screenshots are not published (all rights reserved by its author; vendored for parser benchmarks only). `python scripts/real_world_pages_report.py --out /tmp/site` rebuilds the side-by-side report locally.

## Capability stance

This is **not** a full CommonMark/GFM engine (see `SUPPORTED` / `UNSUPPORTED` in `markdown.py`, and
the benchmark above for what that looks like on real documents).
It shines at I/O, inventory, URL/image/HTML helpers, conservative conversions, and generating
Markdown from scratch (`heading`, `bold`/`italic`/`strikethrough`, `blockquote`, `alert`, `horizontal_rule`,
`bullet_list`/`numbered_list`/`task_item`/`task_list`, `inline_code`/`code_block`/`json_block`, `table`/`key_value_table`,
`md_table`/`md_kv` (`*args`-friendly, no list/dict pre-building needed), `status_line`,
`section`/`wrap_section`, `details`, `footnote`/`footnote_ref`) — all of which you can reason about.

`alert()` emits GitHub `> [!NOTE]` by default (`kind` is case-insensitive, emitted uppercase).
Pass `flavor="qiita"` for `:::note info|warn|alert`, `flavor="zenn"` for `:::message` /
`:::message alert`, `flavor="obsidian"` for lowercase callouts with optional `title=` / `fold=`,
or `flavor="gitlab"` for GitLab's lowercase five-kind form (optional `title=`). Unknown GitHub /
Qiita / Zenn / GitLab kinds raise `ValueError`. `markdown_to_html()` renders those blocks to a
shared `<aside class="markdown-alert" data-alert-flavor="…">` shape. Embed
`<style>{md_market.default_stylesheet()}</style>` (or `md_market.alert_stylesheet()`) next to
`markdown_to_html(...)` output — compact stdlib CSS, no separate `.css` file and
no external URLs. Ordinary `>` blockquotes render as `<blockquote>` (multi-line;
blank `>` lines split paragraphs). Simple GFM pipe tables from `table()` /
`key_value_table()` / `md_table()` round-trip through `markdown_to_html()` into
`<table>`. `~~text~~` becomes `<del>`. GFM task lists (`task_item()` /
`task_list()`, or hand-written `- [ ]` / `- [x]`) render as disabled
checkboxes. Angle-bracket `<https://…>` / `<http://…>` autolinks become
`<a href>` (bare URLs stay literal). `details(summary, body)` emits
Zenn-style `:::details` which `markdown_to_html()` turns into
`<details><summary>` (raw HTML `<details>` in Markdown stays escaped by default).
`cards(items, label)` emits `:::cards` (bodies joined by `---`), one sideways row of cards;
`samples(items, label)` emits `:::samples`, the same row where a drawn figure is followed by its source card.
🔓 For trusted input, `markdown_to_html(text, raw_html=True)` passes CommonMark HTML blocks through
(`<div>` / `<p>` / `<details>` … up to a blank line, `<script>` / `<style>` / `<pre>` up to the
closing tag), renders the inside of a `markdown="1"` tag as Markdown, and keeps `&lt;`-style
entities outside code. `attr_list=True` reads a Kramdown block IAL (`{: #id .class key="v"}`)
on the line after a paragraph, heading, table or list, and a trailing `{#id}` on a heading. Both are off by default; they cover
the parts of Python-Markdown's `md_in_html` / `attr_list` that pages built from Python use.
`[^id]` plus `[^id]:` definitions become superscript footnote links and
a `.footnotes` section. `html_to_markdown()` maps simple `<table>` trees
back to GFM pipes, `<del>` to `~~…~~`, and checkbox `<li><input>` to
`- [ ]` / `- [x]`. Heading / paragraph `id` / `class` become a trailing
Pandoc-style `{#id .class}`; `markdown_to_kramdown()` turns that into a
Kramdown block IAL (`{: #id .class key="value"}`), and
`kramdown_to_markdown()` strips known IAL back to plain Markdown
(attributes dropped). `ial()` / `with_attributes()` write those IAL
lines. Wikipedia infoboxes, Math, mermaid, Liquid `{% %}` / `{{ }}`,
YAML front matter, Jekyll includes / tags / baseurl, and full Kramdown
(extensions, math, TOC macros, span IAL) remain out of scope, as does
full CommonMark/GFM.

`code_block()`'s fence length is adaptive: plain content still gets a triple-backtick fence, but
content that itself contains a run of backticks (e.g. Markdown-about-Markdown, like a fenced example
inside a doc — see the GitHub Docs benchmark fixture above for a real one) gets a longer fence, just
enough to stay unambiguous, matching what CommonMark itself requires. Pass `fence_char="~"` for a
tilde fence instead. See `tests/test_syntax.py`.

`lang` is a single-line info string: language names, metadata, Japanese and other Unicode,
spaces and tabs remain supported. The builder raises `ValueError` for line separators
recognized by its reader, or for backticks anywhere in a backtick fence's info string, following
[CommonMark 0.31.2 §4.5](https://spec.commonmark.org/0.31.2/#fenced-code-blocks).
Tilde-fence info may contain backticks and tildes. If it starts with a tilde, separate it from
the fence with whitespace (`lang=" ~tag", fence_char="~"`); an unseparated leading tilde raises
`ValueError` because it would lengthen only the opening fence and corrupt the extracted body.
Valid info strings retain their existing output, including whitespace and metadata.

## License

MIT


## PySaiyanWeBoo contract v1

`markdown_to_pswb_v1()` wraps the existing conservative Markdown-to-HTML
subset in the stable semantic surface defined by
[`myon-bioinformatics/PySaiyanWeBoo/contract/v1`](https://github.com/myon-bioinformatics/PySaiyanWeBoo/tree/4f43617465a92c912efcd441208e1789b3508d32/contract/v1) (pinned reference: `4f436174`).

The helper emits semantic HTML only:

- `body[data-ui-theme]`
- `ui-page`
- optional `ui-title`
- `ui-panel`

It does **not** fetch, vendor, or embed PySaiyanWeBoo CSS. Consumers should pin the
PySaiyanWeBoo revision they load separately. Theme names are case-sensitive.

Future breaking contract support should use a separate versioned emitter such as
`markdown_to_pswb_v2()` rather than silently changing v1 output semantics.

This keeps `markdown.py` single-file and standard-library-only.


## Repository diagnostics

GitHub Pages publishes the shared repository metadata contract as
`repository-diagnostics.json`, a one-record `repository-diagnostics.jsonl`,
and `repository-diagnostics.html`. The metadata contract is pinned from
Ironmate, anonymous public GitHub observations are pinned from
MAKIMONO, and the HTML renderer is the PySaiyanWeBoo commit pinned by
the parent's `reusable-pages-static.yml` (the same one that renders the guide). Network failures remain `unverified`; no GitHub token is used
by the public resolver.

The metadata contract and generator are vendored together from Ironmate commit
`0aee64da2f8d0119a3ef9b955e5c3818f28aaf92`. Refresh both files and their
provenance records from the same pinned commit. The generator reads the
checked-out Git HEAD for commit identity; Actions refs supply branch context.
The Pages workflow checks out the PR head before generating diagnostics.

## Shared screenshot evidence

`scripts/real_world_pages_report.py` and `scripts/check_report_screenshots.py` stay as a local, best-effort lane:
every HTML entry in `fixtures/provenance.toon` gets `original.png` and `roundtrip.png`, checked with BrowserTestKit's
shared stdlib `check_png.py` and current-run receipts (`tests/test_report_screenshot_evidence.py`, which runs when
`BROWSER_TEST_KIT` points at a checkout). CI no longer captures or publishes them, because the real-world page is
vendored for parser benchmarks only, not redistribution. See the
[shared guide](https://github.com/myon-bioinformatics/BrowserTestKit/blob/6a2e32a4bbe49be5268e6b30040d665a89eecf66/docs/screenshot-evidence.md).

Public source placement and automatic Python CI updates: [vendor automation](docs/vendor-automation.md).

## In-memory structured data to TOML

Use `structured_to_toml(mapping)` to generate TOML text directly from Python
without a file or a Markdown round trip. It reuses the writer behind
`markdown_to_toml()`; nested mappings are emitted as inline tables.
The supported subset is finite JSON-compatible values except null, with string keys.
Use `tomllib.loads()` for reading; consumers own schema validation and execution.

```python
from markdown import structured_to_toml

text = structured_to_toml({"entry": "check.py", "files": {"check.py": "check.py"}})
```

## Runtime and development Python policy

The standard-library source runtime requires Python 3.12 or newer, matching the
installable project's Python floor, so TOML is read with the standard `tomllib` alone.
Implementation and tests run on the newest Python (3.15 today, following 3.x).
Python 3.12 is confirmed on every change by a SHA-256 comparison of the converter
report against the newest version (`python-result-parity`); 3.11 is declared, not re-tested.
Recommended: the newest 3.x.
The separate `runtime-compatibility` CI lane executes those checks with
`python -S -m unittest`, without installing pytest or any third-party package.
The uv project requires Python >=3.12 and has no runtime dependencies.
pytest is a dev dependency with a lower bound only, and every pytest lane
runs through `uv run pytest` against the committed lock. Standalone users
copy the file from GitHub; that copy does not need this uv project:

```sh
uv sync --locked --group dev --python 3.15
uv run pytest
uv sync --locked --group dev --group frontend-gradio --group frontend-streamlit --group frontend-browser --python 3.15  # opt-in frontends
python -S -m unittest discover -s tests -p test_runtime_compatibility.py -v
```

`pyproject.toml` is the only development dependency definition (no
requirements files). The unittest lane does not
install that uv environment, so the newest-Python runtime check stays
independent of the development dependencies.

`[tool.uv] override-dependencies` lifts transitive pins that upstream frontends
still cap below current PyPI releases (remove each line when the cap is gone):

- `pillow>=13.0.0` — Gradio / Streamlit declare `pillow<13` (Pillow 13.0.0+ security fixes).
- `safehttpx>=0.2.0` — Gradio declares `safehttpx<0.2.0`.
- `tomlkit>=0.15.2` — Gradio declares `tomlkit<0.15.0`.

CI pins astral-sh/setup-uv to full commit 36300bab3f61b84e19f32b6bd26b7897f3c7e951
(v10.4.2) and installs uv version latest. Every other action, including those
from the actions organization, is also pinned to a full commit SHA with its
release tag as a comment. Setup actions using Node 24 require runner
2.327.1 or newer (GitHub-hosted runners are used).

## Select converter evaluation cases

```sh
python -S scripts/converter_contract_audit.py --case 'html:*' --exclude '*unsafe*' --list
python -S scripts/converter_contract_audit.py --case 'html:table' --out table-audit.json
```

The converter audit provides `--case` (repeatable OR), `--exclude`, and
`--list`. Patterns match a case key or its id, case-sensitively. Keys use
`html:`, `markdown:` or `structured_cycle:` prefixes; an unqualified id may
select multiple kinds. Selection precedes fixture reading and conversion.
Listing creates no report and cannot be combined with `--out`; invalid rules
or empty selections return 2. With no rules, the full schema-v4 report is generated. Subsets report their explicit selection scope/counts;
the parity decision hint is `selected_cases_only`, never a whole-corpus claim.

## Focused test discovery

[Formal fenced-block checks](docs/formal-verification.md) prove that adaptive
fences keep body lines from closing a block early and preserve the following
suffix. Tests connect the line model to the actual wrapper and scanner.

See [standard-library discovery commands](docs/unittest-discovery.md) for
validated `python -S -m unittest discover` recipes, filename/name filtering,
and the boundary with the full pytest suite.


## uv command

```sh
uv tool install .
md-market --help
printf '# Hello\n' | md-market to-html
printf '# Hello\n' | md-market to-terminal
```

`md-market` supports `inventory`, `to-html`, `to-terminal`, `to-markdown`, and
`toc`, so the same rich Markdown source renders to HTML or to a rich terminal
(through olnm: `olnm markdown to-html FILE` / `olnm markdown to-terminal FILE`).
`to-terminal` takes `--width N` (default 80 columns) and `--color` / `--no-color`
(default: colour on a tty, plain layout through a pipe). Input is
UTF-8 from stdin or an optional filename; output goes to stdout.
Use `uvx --from 'git+https://github.com/myon-bioinformatics/markdown.git@main' md-market --help`
for one-time use, or `uv add /absolute/path/to/markdown` for Python imports.
Replace main with a reviewed full SHA for reproducibility. No frontend dependencies are installed.

External character- and image-route terminal viewers (mdterm, mddog) are
kept as references, not dependencies: see
[rich-terminal references](docs/rich-terminal-references.md).

## Slotted internal scanner records

The private frozen `_ScannedLine` record now uses dataclass slots. Its four fields,
field defaults, equality and immutability remain unchanged; per-instance attribute
dictionaries are removed. No dependencies or public API changes. Code relying on
the private record's `__dict__` would need adaptation.

The source runtime now requires Python 3.12 or newer, matching the installable
project. Python 3.9 and 3.10 are no longer supported; the dependency-free CI lane
continues to run the same behavior tests on Python 3.12-3.14.

```sh
uv run pytest -q tests/test_syntax.py -k ScannedLineStorageTests
python -S -m scripts.benchmark_scanned_lines
```

The regression checks fence context, text, opening/closing flags, copy, pickle and
frozen mutation errors. The pinned-baseline benchmark compares all field values on
50000 lines and verifies a table-of-contents output with fenced headings.
CPython 3.12.14/Linux, three traced allocation samples: baseline
5248354/5246018/5246018 bytes versus 3646050 bytes each for slots (~30.5% lower).
Input lines and imports excluded; raw evidence in the TOON below.
This is scanner allocation reduction, not total RSS, faster parsing or build-time
improvement. Full pytest remains in CI.

~~~toon performance-evidence
python: "3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]"
baseline_sha: cac8b72597e6b75d67653ee86a684707812406ca
lines: 50000
peak_bytes:
  baseline[3]: 5248354,5246018,5246018
  slotted[3]: 3646050,3646050,3646050
scope: scanner allocations only; source lines/import excluded
~~~
