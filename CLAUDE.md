# CLAUDE.md

This file gives Claude Code (claude.ai/code) guidance when working in this repository.

## Project Overview

Spoon-Knife is GitHub's canonical teaching repository for the *fork* workflow. It is not
an application — it exists so newcomers can practice forking a repo, making a small edit,
and opening a pull request back to the original. Treat this as a static, single-page demo
site, not a codebase that needs architecture, build tooling, or tests.

## Project Structure

The root of the repo is the original three-file demo site — no build scripts or package
manifests there:

- `index.html` — the single page. Displays the Octocat image and a short greeting.
- `styles.css` — minimal styling for that page (resets margin/padding, sizes the image
  and paragraph, sets the monospace font stack).
- `README.md` — explains what forking is and points contributors at GitHub's forking guide.

There is no JavaScript, no server, and no dependency manifest for the root site.

`remotion-example/` is a separate, self-contained sub-project — a minimal
[Remotion](https://www.remotion.dev/) video composition (`src/Root.tsx` registers a
`HelloWorld` composition, `src/HelloWorld.tsx` animates a title with `interpolate()`/
`spring()`). It has its own `package.json`/`tsconfig.json` and does not affect or depend
on the root static site. See `remotion-example/README.md` for how to run it.

## Working in this Repo

- Changes are typically tiny and cosmetic (e.g. editing the greeting text in `index.html`,
  per the `<!-- Feel free to change this text here -->` comment already in the file).
- Since this is plain HTML/CSS, there is no build or compile step — open `index.html`
  directly in a browser to preview changes.
- There is no linter or test suite configured for this project; don't add one unless the
  user explicitly asks for it, since that would go against the repo's purpose as a minimal
  forking exercise.
- Keep edits small and in the spirit of the demo: this repo's value is its simplicity, so
  avoid introducing frameworks, tooling, or restructuring the file layout.

## Conventions

- Preserve existing formatting style in `index.html`/`styles.css` (2-space indentation,
  existing attribute casing) when editing nearby lines.
- `README.md` is documentation about forking, not project docs — update it only if asked
  to change that explanatory text.
- Remotion components under `remotion-example/` must stay deterministic (no `useState`,
  no event handlers, no `Math.random()`) — animate purely from `useCurrentFrame()`.
