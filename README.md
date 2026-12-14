# Blog

Lives at https://vskogstad.github.io. Every push to `main` rebuilds the site (takes about a minute).
The repo is public, so anything committed here can be read by anyone, even before it is a post.

## Publish a post

1. Make a file in `_posts/` named `YYYY-MM-DD-short-name.md`. The date is the post's publish date.
2. Start it with:

   ```
   ---
   title: "The title"
   ---
   ```

3. Write. Commit and push:

   ```bash
   git add -A && git commit -m "Post: short name" && git push
   ```

Drafts: work on a post anywhere outside the repo (or uncommitted) until you want it out.
`_drafts/` is not shown on the site, but it is visible on GitHub.

## Markdown cheat sheet

| You write | You get |
|---|---|
| `## Section` | a section heading (`###` for a smaller one) |
| a blank line | a new paragraph |
| `**bold**`, `*italic*` | **bold**, *italic* |
| `[text](https://...)` | a link |
| `- item` | a bullet list |
| `1. item` | a numbered list |
| `` `code` `` | inline code |
| ` ``` ` on lines before and after | a code block (` ```python ` for colours) |
| `> quote` | a quote |
| `$$x^2$$` inside a sentence | inline math |
| `$$` on its own line, the equation, `$$` again (blank lines around) | a centred equation |

Math is LaTeX. Use `$$` for inline math too: a single `$` is just a dollar sign.

## Figures

Write a placeholder where a figure should go, describing it in plain words:

```
<!-- FIGURE: loss vs step for runs A and B; data in ~/runs/a.csv and ~/runs/b.csv -->
```

It is an HTML comment, so it never shows on the site. Then ask a model (from this folder):
"fill the figure placeholders in `_posts/2026-12-14-short-name.md`". It saves the figure and the
script that made it in `assets/short-name/` and swaps the placeholder for one line like:

```
{% include figure.html src="loss.svg" caption="Loss flattens once warmup ends." %}
```

`CLAUDE.md` tells models not to touch any of your text. Captions they write are drafts: rewrite them.
A `.html` figure is interactive; add `height=480` (pixels) if it needs more room.

## Preview before publishing (optional)

Pushing is the simplest preview. If you want a local one, ask a model to set up
`bundle exec jekyll serve` with the `github-pages` gem.
