# Postmillennium Renaissance (PMR)

Source for [postmillenniumrenaissance.com](https://www.postmillenniumrenaissance.com) —
Jon Lontai's (RedFoxRun) hub of interactive mountain bike engineering and
trail-economics tools.

## Stack

Static HTML/CSS/JS, no build step, no framework, no `package.json`. Served
by GitHub Pages (see `CNAME`) at the custom domain. Each tool is a
self-contained `index.html` (styles and script inline or same-folder),
following the [PMR build standard](https://github.com/postmillennium-MTB) used
across the org: single file, mobile-first CSS, a contiguous data block, and
confidence-tiered sourcing for anything factual.

`CLAUDE.md` holds the working instructions for Claude Code sessions in this repo
(conventions, the texture workflow, color and icon rules, the PR routine).

## Structure

- `index.html` — homepage: hero, tool directory, about/advocacy sections.
- One folder per tool/page (`atlas/`, `wheel-lab/`, `suspension-lab/`,
  `roi/`, `geometry/`, `tire-sim/`, `usa/`, `canada/`,
  `trail-advocacy-atlas/`, `trail-partnership-atlas/`, `viscosity-ledger/`,
  `headwaters-ledger/`, `weagle/`, `pump-track/`, `metric-clock/`,
  `sports-popularity/`, `singletrack-density/`, `mtb-weight-price/`,
  `MTB-inflation/`, `wheel-compare/`, `maintenance/`, `bmx/`,
  `dst/`, `1977/`, `autonomy-paradox/`, `studies/`, `stickers/`, `privacy/`,
  `JBike6/` (bicycle dynamics workbench), `dirt-bike/` (Red Dirt MX, a game; `dirtbike/` is a short-address redirect to it),
  `quill/` (The Quill and the Compass), `random/` (STOCHASTIC_OS), `changelog/`,
  `euro/`, `kiwi/`, `methodology/`; the root `autonomy-paradox.html` is only a redirect to
  `autonomy-paradox/`, kept so the old link still opens, and `parks-us/`, `parks-ca/`, `parks-nz/` and
  `wheel-comparison-widget2/` are redirects to `usa/`, `canada/`, `kiwi/` and `wheel-compare/` for the same reason),
  each with its own `index.html`.
- `images/` — shared site assets, including the carpet texture (below).
- `brand/` — finished PMR logo artwork and four repeating logo tiles. See `brand/README.md`.
- `textures/` — twenty-eight recolorable background patterns (carpets and a tire tread from
  expired design patents, generated patterns, and the site's own artwork) plus the
  Texture Studio (`textures/studio/`), which recolors them, copies the CSS and downloads
  a wallpaper or social image. See `textures/README.md`. The studio is not linked from
  the site or the sitemap, but the homepage loads one mask by URL
  (`textures/masks/crowe-1882-13106.webp`), so do not rename or move a mask file.
- Browser tab icons (the 8-bit rider), in the root and shared by every page except `1977/`, which has its own:
  `favicon-light-32x32.png` (transparent) for light tabs, `favicon-32x32.png` (cream tile) for dark tabs, picked
  by the `media` attribute on each page's icon tags. The cream tag is there twice, first and last, on purpose:
  browsers that ignore `media` use either the first icon (Safari) or the last one (Firefox), and cream reads on
  any tab. `favicon.ico` (for pages with no icon tags) and `apple-touch-icon.png` are the cream version too.
- `sitemap.xml` / `robots.txt` — SEO, kept in sync with the tool directory.
- `CNAME` — GitHub Pages custom domain pin (`www.postmillenniumrenaissance.com`).

## The carpet texture

The page-wide background weave (`.page-carpet` in `index.html`, and
`.carpet-field` in the plate-archive section) is drawn from an actual
**public-domain patent**:

- **Source:** US Design Patent No. 28,278 — Eugene A. Crowe, assignor to
  the E. S. Higgins Carpet Company. "Design for Carpet." Filed December 27,
  1897; granted February 8, 1898.
- **Status:** design patents of that era ran a 3½/7/14-year term (this one
  elected the 3½-year term), so protection lapsed by 1901 — public domain
  for well over a century. The scan is the USPTO/Google Patents
  reproduction of the drawing, not a rights-managed image.
- **Assets:** `images/pmr-carpet-1898-mask.png` (the transparent alpha mask
  actually used — RGB zeroed, ink opaque/paper transparent — so any element
  can tint it via `mask-image` + `background-color`, which is how it
  re-tints automatically per theme) and `images/pmr-carpet-1898-reference.png`
  (the same crop, kept as a plain near-black reference).
- **Full derivation notes** (DPI, crop boundaries, thresholding, tiling
  verification): `images/pmr-carpet-1898-SOURCE.md`.

Applied at low opacity (5% in current use — see each theme's `--carpet-ink`
token) since the source pattern is dense (~45% ink coverage at native res),
drawn to be walked on, not read as a watermark.

## Local development

No install step. Open `index.html` (or any tool's `index.html`) directly in
a browser, or serve the directory with any static file server, e.g.:

```bash
python3 -m http.server 8000
```

## Deployment

Merge to `main` (Claude's work arrives through a PR from a `claude/<topic>` branch); GitHub Pages
serves the repo root directly using `CNAME` for the custom domain. No CI build step — what's committed is
what ships.

## License

© 2026 Post Millennium Renaissance. All rights reserved. Patent documents and third-party images are not covered.

The site's own code, text, data compilations, graphics and original analysis are copyrighted by Post Millennium Renaissance, all rights reserved (see [LICENSE](LICENSE)). You may view the site and use the tools personally, quote short excerpts with credit, and link to it. Anything else, including commercial use, republishing and embedding, needs written permission; ask through postmillenniumrenaissance.com. Third-party material keeps its own license (see `THIRD-PARTY-NOTICES.md`). The license text controls over this summary.

Exceptions and limits:

- `random/` is covered by the same license and keeps its own copy of `LICENSE` so the folder is self-contained. It was previously MIT (code) and CC BY 4.0 (docs); copies already obtained under those terms keep them.
- `wheel-lab/` builds on Matt Ford's MIT-licensed `bike-wheel-calc`; see `THIRD-PARTY-NOTICES.md`. Bundled libraries (React and others) keep their own notices inside the page.
- Images, artwork, stickers and photographs (`images/`, `brand/`, `stickers/`, `textures/`, the hero art and Open Graph images) are **not** licensed by this file. They are reserved unless a file says otherwise. Textures adapted from expired design patents are public-domain source material.
- Facts, figures and quotations taken from third-party studies and sources remain the property of their authors.
- The tool pages in the site's folders are thin wrappers around the tool repositories, which carry the same notice in their own `LICENSE`.
