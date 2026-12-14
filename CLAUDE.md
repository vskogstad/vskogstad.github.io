# Rules for models working in this repo

This is a personal blog. The author writes every word of every post. Models make figures only.

## Never touch the prose
- Do not edit, rephrase, fix typos in, reorder, summarize or "improve" any text in `_posts/`,
  `_drafts/`, `about.md` or `index.md`, even when asked to "clean up" a post. If you see an error
  in the text, say so in chat and leave the file alone.
- Do not write new posts or new paragraphs. Do not add front matter fields beyond what a figure needs.
- The one edit allowed in a post: replacing a `<!-- FIGURE: ... -->` placeholder with a figure line.

## Filling a figure placeholder
The author writes a placeholder where a figure belongs:

    <!-- FIGURE: what to show, and where the data is -->

To fill it:
1. Find the post's slug: the filename without the date and `.md`
   (`_posts/2026-12-14-my-post.md` → `my-post`).
2. Put everything for the figure in `assets/<slug>/`:
   - the figure itself (`.svg` preferred for plots, `.png` for photos/heatmaps, `.html` for interactive)
   - the script that made it (e.g. `make_loss.py`) and any small data file it reads, so it can be redone.
     Large data stays out of the repo; note in the script where it came from.
3. Replace only the placeholder line with:

       {% include figure.html src="loss.svg" caption="One sentence on what to see." %}

   For an interactive figure: `{% include figure.html src="explorer.html" caption="..." height=480 %}`.
   The caption is a draft: tell the author it is yours so they can rewrite it.
4. If the placeholder is unclear or the data is missing, ask instead of guessing.

## Figure style
- Readable on a phone: no tiny text, at most ~5 colours, labelled axes with units.
- Interactive `.html` figures must be a single self-contained file (inline JS/CSS, no build step).
  Loading one library from a CDN is fine if it is really needed; plain JS + SVG is preferred.
- Plot scripts: run with `uv run --with matplotlib python assets/<slug>/make_x.py` (no global installs).

## Site mechanics (only change when asked)
- Jekyll, built by GitHub Pages from `main`. Theme: minima. Math: MathJax via `_includes/head.html`.
- `_includes/figure.html` is the figure helper. `assets/main.scss` holds the small style overrides.
- Commits use the repo-local GitHub noreply identity; do not change it.
