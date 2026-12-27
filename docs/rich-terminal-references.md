# Rich-terminal references (external viewers)

`markdown_to_terminal()` and `md-market to-terminal` draw the same rich
Markdown source with characters: ANSI SGR, OSC 8 links and box-drawing
tables that also work through a pipe (`color=False`). Two external Rust
viewers are worth keeping next to that design as references. Neither is a
dependency, neither is vendored, and neither replaces the renderer here:
they are interactive viewers, while this repository owns the portable
Markdown/TOON source and its HTML and character-terminal projections.

| Viewer | Drawing route | License | Getting it | Terminal requirement |
| --- | --- | --- | --- | --- |
| [mdterm](https://github.com/bahdotsh/mdterm) | Characters in a TUI | MIT | crates.io (`cargo install mdterm`); 2.5.0 recorded 2026-12-27 | A terminal; interactive TUI |
| [mddog](https://github.com/qu8n/mddog) | Images: real fonts, Mermaid, math and images sent as kitty-graphics strips | MIT (logo excluded) | `brew install mddog`, `cargo install mddog` / `cargo binstall mddog`, install script, Nix; command `mdd`; 2.0.4 recorded 2026-12-27 | macOS/Linux plus a kitty-graphics terminal (Ghostty, iTerm2, kitty, WezTerm, Konsole, …); no Windows |

## Why both are listed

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

## Placement note

Both viewers were considered for the MAKIMONO source registry and left
out: that registry holds providers whose public data is read over GET,
while these tools execute rendering and hold no data to read. Their
reference home is here, next to the rich-terminal renderer they are
compared against.
