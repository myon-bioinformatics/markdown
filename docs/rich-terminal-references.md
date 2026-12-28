# Rich-terminal references (external viewers)

`markdown_to_terminal()` and `md-market to-terminal` draw the same rich
Markdown source with characters: ANSI SGR, OSC 8 links and box-drawing
tables that also work through a pipe (`color=False`). Three external Rust
viewers, one GUI viewer kept for its streaming design, and one
editor-integrated Neovim viewer kept for its CJK line breaking, are worth
keeping next to that design as references. None is a
dependency, none is vendored, and none replaces the renderer here:
they are interactive viewers, while this repository owns the portable
Markdown/TOON source and its HTML and character-terminal projections.

| Viewer | Drawing route | License | Getting it | Terminal requirement |
| --- | --- | --- | --- | --- |
| [mdterm](https://github.com/bahdotsh/mdterm) | Characters in a TUI | MIT | crates.io (`cargo install mdterm`); 2.5.0 recorded 2026-12-27 | A terminal; interactive TUI |
| [mddog](https://github.com/qu8n/mddog) | Images: real fonts, Mermaid, math and images sent as kitty-graphics strips | MIT (logo excluded) | `brew install mddog`, `cargo install mddog` / `cargo binstall mddog`, install script, Nix; command `mdd`; 2.0.4 recorded 2026-12-27 | macOS/Linux plus a kitty-graphics terminal (Ghostty, iTerm2, kitty, WezTerm, Konsole, …); no Windows |
| [mdroll](https://github.com/tokuhirom/mdroll) | Characters, with big headings (DECDHL double-height or a kitty-graphics bitmap) and box-drawing Mermaid; images only where the terminal has graphics | MIT | mise (`github:tokuhirom/mdroll`), prebuilt binaries (macOS arm64/x86-64, Linux x86-64/arm64, Windows x86-64), `cargo install --locked --git …`; 0.4.3 recorded 2026-12-27 | Any terminal (WezTerm is the reference); big headings need DECDHL (WezTerm, xterm, foot) or kitty graphics (kitty, ghostty), otherwise colour and weight; inline images need kitty graphics, otherwise alt text |
| [guiraffe-markdown](https://crates.io/crates/guiraffe-markdown) | GUI (GPUI `TextView`), not a terminal | not stated on the crates.io page checked 2026-12-28 | crates.io; 0.3.0 recorded 2026-12-28 | A GPUI window; listed for streaming design, not drawing |
| [md-render.nvim](https://github.com/delphinus/md-render.nvim) | Editor-integrated: rendered preview in a Neovim floating window, tab, split, in place, or pager; the edit buffer is untouched; images/video/Mermaid via kitty graphics | MIT (vendored Neovim `vim.async` copy is Apache-2.0) | Neovim plugin (lazy.nvim / vim.pack / mini.deps); v3.18.2 recorded 2026-12-29 | Neovim 0.12+; images/video need a kitty-graphics terminal (WezTerm, kitty, Ghostty, …); Mermaid needs `mmdc`, video `ffmpeg`, BudouX phrase breaking is an optional plugin |

## Why these are listed

- **mdterm** is the closest external neighbour to `markdown_to_terminal()`:
  the same "draw with characters" route, packaged as a viewer. A
  same-manuscript comparison on 2026-12-27 (width 80 columns, pipe output) found
  its GFM table rendering comparable, math and footnotes weaker than this
  repository's renderer, and Mermaid drawn where this renderer still shows
  source. Its interactive TUI behaviour (checkbox saving, label jumps) was
  not verified in that comparison.
- **mddog** is the opposite route: it renders like HTML and ships the
  result as images, so the look is closest to the HTML projection while
  the terminal dependency is the strongest. It does not compete with the
  character route's strengths (footnote collection, CJK-aligned tables,
  pipe output, meaning preserved as text). Footnote and `:::cards` frame
  rendering in mddog are unverified.
- **mdroll** is the character route again, but aimed at GitHub parity
  (GFM tables, task lists, footnotes, alerts, raw HTML, front matter)
  with headings actually drawn large. Only `flowchart` and
  `sequenceDiagram` are box-drawn; other Mermaid types go through
  `mmdc` as a picture where graphics exist, and show as source
  otherwise — narrower than Mermaid 13's own text output, which covers
  every built-in diagram type. A same-manuscript trial on 2026-12-27
  (width 80 columns, pipe output, `--no-color --mermaid text`, built
  from source at v0.4.3 because the prebuilt Linux x86-64 binary
  requires glibc 2.43) found: flowchart and sequence diagrams
  box-drawn with Japanese node, edge and message labels and a diamond
  decision node; a `pie` chart falling back to source; a CJK-aligned
  box table; the footnote definition collected at the end with the
  reference left literal; math shown as its LaTeX source; and a
  `:::cards` frame left literal. Big headings, inline images and the
  interactive pager were not verified in that trial (pipe output draws
  headings at normal size with a rule).

- **guiraffe-markdown** is not a terminal viewer; it is listed for its
  streaming split, read from its 0.3.0 documentation on 2026-12-28 (not
  run here). A pure `streaming` module classifies each update as append,
  wholesale replace, or mid-document rewrite (only the last falls back to
  a full re-parse), coalesces renders so a fast stream costs one layout
  per frame, and answers `settled_prefix(source)`: the longest prefix
  whose blocks are closed — a paragraph by a blank line, a fence by its
  closing run, a table by a blank line after its rows, a heading by its
  newline. The heuristic is deliberately conservative: it may return less
  than the true settled length (one extra re-parse), never more (a stale
  diagram). `unfinished_mermaid_fence` keeps a half-streamed diagram from
  being re-laid out per token, and a finished diagram keeps one identity
  keyed by the hash of its source at a fixed height. Appends touch only
  the text view's tail, so settled blocks keep their layout and selection.
  This repository has no equivalent: `markdown_to_html()` and
  `markdown_to_terminal()` take a whole document and return a whole
  projection, with no settled/append API, so a streaming consumer
  re-renders everything per chunk and an unfinished Mermaid fence is
  just an unclosed fence in that pass. The borrowable part is the pure
  decision layer, not the viewer: a `settled_prefix`-style function here
  would serve HTML and terminal consumers alike, but it must stay
  conservative around constructs whose later lines reinterpret earlier
  ones (setext underlines, table delimiter rows, loose lists, reference
  and footnote definitions, `:::cards` containers). No consumer streams
  through this renderer yet, so this is recorded as a reference, not
  implemented speculatively.

- **md-render.nvim** is the editor-integrated route, read from its
  README at v3.18.2 on 2026-12-29 (not run here): the preview lives in a
  floating window, tab, split (edits and cursor follow live), in place
  of the source, or a `less`-like pager, and the buffer being edited is
  never modified — source and projection stay separate, the same split
  this repository keeps between the Markdown/TOON source and its HTML
  and terminal projections, except that here the projection is a pure
  function other tools call, not a window inside one editor. Images,
  video and Mermaid/PlantUML fences are drawn with the kitty graphics
  protocol (Mermaid through `mmdc`), which is the mddog route's
  terminal dependency again, not the character route's. The reason it
  is listed is CJK wrapping: JIS X 4051 line breaking, optional BudouX
  phrase segmentation, and no stray spaces where joined lines meet.
  That is the part worth comparing against `markdown_to_terminal()`'s
  own wrapping — where a Japanese line may break (kinsoku rules,
  phrase boundaries) decides perceived quality more than column-count
  correctness alone, and a pure line-breaking decision layer would
  serve the HTML projection too. What not to adopt: the Neovim/kitty
  coupling itself, and BudouX as a dependency rather than an optional
  refinement — the portable renderer must keep working through a pipe
  with no editor and no graphics protocol. Its rendering quality,
  table/callout handling and actual JIS X 4051 conformance are
  unverified here.

## Placement note

All five viewers were considered for the MAKIMONO source registry and left
out: that registry holds providers whose public data is read over GET,
while these tools execute rendering and hold no data to read. Their
reference home is here, next to the rich-terminal renderer they are
compared against.
