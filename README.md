# Post Millennium Renaissance (PMR)

Source for [postmillenniumrenaissance.com](https://www.postmillenniumrenaissance.com) —
Jon Lontai's (RedFoxRun) hub of interactive mountain bike engineering and
trail-economics tools.

## Stack

Static HTML/CSS/JS, no build step, no framework, no `package.json`. Served
by GitHub Pages (see `CNAME`) at the custom domain.

**Most tools are not in this repo.** Each has its own repo in the
[postmillennium-MTB organization](https://github.com/postmillennium-MTB), and its folder here is a
small page that shows the tool in a frame. To change a tool, edit its own repo (listed below); to
change its address, tab title or link preview, edit its folder here.

The tools follow the same pattern across the organization: a single file, mobile-first CSS, a
contiguous data block, and confidence-tiered sourcing for anything factual.

`CLAUDE.md` holds the working instructions for Claude Code sessions in this repo
(conventions, the texture workflow, color and icon rules, the PR routine).

## Structure

### Homepage

`index.html` — hero, tool directory, about and advocacy sections. Three settings blocks sit in its
`<head>`, each explained in its own comment:

- **Color themes** (`THEME BOOTSTRAP`): day, spring, autumn and winter follow the day of the week; 2049 is
  chosen by hand.
- **Corner mark** (`DAILY CORNER MARK`): the drawing at the top left changes by day of the month, with
  seasonal extras, and opens with the script logo. Lists, months and the on/off switch for the opening
  animation are there. Preview any mark with `/?mark=` and its name, for example `/?mark=oak`.
- **Holiday carpet** (`HOLIDAY CARPET`): swaps the background pattern through January 7, 2027.

### Tools shown from their own repos

| Folder | Tool | Repo |
| --- | --- | --- |
| `usa/` | US bike parks | [USA-bike-parks](https://github.com/postmillennium-MTB/USA-bike-parks) |
| `canada/` | Canadian bike parks | [Canada-mtb-parks](https://github.com/postmillennium-MTB/Canada-mtb-parks) |
| `euro/` | Europe bike parks | [euro](https://github.com/postmillennium-MTB/euro) |
| `kiwi/` | New Zealand bike parks | [kiwi](https://github.com/postmillennium-MTB/kiwi) |
| `atlas/` | MTB Patent Atlas | [MTB-PATENT-ATLAS](https://github.com/postmillennium-MTB/MTB-PATENT-ATLAS) |
| `atlas/match/` | Patent Match, part of the Patent Atlas | [MTB-PATENT-ATLAS](https://github.com/postmillennium-MTB/MTB-PATENT-ATLAS) |
| `wheel-compare/` | Wheel Strength Comparison Tool | [wheel-comparison-widget2](https://github.com/postmillennium-MTB/wheel-comparison-widget2) |
| `suspension-lab/` | Interactive Suspension Dynamics Laboratory | [suspension-lab](https://github.com/postmillennium-MTB/suspension-lab) |
| `geometry/` | MTB Steering Geometry | [MTB-Geometry](https://github.com/postmillennium-MTB/MTB-Geometry) |
| `tire-sim/` | MTB Tire Tread Simulator | [MTB-Tire-Tread-Knobs-Air-Pressure](https://github.com/postmillennium-MTB/MTB-Tire-Tread-Knobs-Air-Pressure) |
| `viscosity-ledger/` | The Viscosity Ledger | [the-viscosity-ledger](https://github.com/postmillennium-MTB/the-viscosity-ledger) |
| `maintenance/` | MTB Annual Maintenance Cost Calculator | [maintenance-mtb](https://github.com/postmillennium-MTB/maintenance-mtb) |
| `mtb-weight-price/` | Weight vs. Price MTB Scatterplot | [mtb-weight-price](https://github.com/postmillennium-MTB/mtb-weight-price) |
| `MTB-inflation/` | MTB Inflation Dashboard | [MTB-inflation](https://github.com/postmillennium-MTB/MTB-inflation) |
| `roi/` | Trail Investment ROI Calculator | [mtb-economic-studies](https://github.com/postmillennium-MTB/mtb-economic-studies) |
| `studies/` | Trail Visitor Spending Ledger | [studies](https://github.com/postmillennium-MTB/studies) |
| `pump-track/` | Skatepark and Pump Track ROI Calculator | [skate-park-calc](https://github.com/postmillennium-MTB/skate-park-calc) |
| `trail-advocacy-atlas/` | Trail Advocacy Atlas | [Trail-Advocacy-Atlas](https://github.com/postmillennium-MTB/Trail-Advocacy-Atlas) |
| `trail-partnership-atlas/` | Trail Partnership Atlas | [trail-partnership-atlas](https://github.com/postmillennium-MTB/trail-partnership-atlas) |
| `headwaters-ledger/` | The Headwaters Ledger | [headwaters-ledger](https://github.com/postmillennium-MTB/headwaters-ledger) |
| `singletrack-density/` | Singletrack Density | [Singletrack-Density](https://github.com/postmillennium-MTB/Singletrack-Density) |
| `sports-popularity/` | Sports Popularity Over Time | [Sports-Popularity-Over-Time](https://github.com/postmillennium-MTB/Sports-Popularity-Over-Time) |
| `autonomy-paradox/` | The Rail Automation Paradox | [ground-transportation-autonomy-paradox](https://github.com/postmillennium-MTB/ground-transportation-autonomy-paradox) |
| `metric-clock/` | Analogue Metric Clock | [metric-clock](https://github.com/postmillennium-MTB/metric-clock) |

### Pages that live in this repo

| Folder | Page |
| --- | --- |
| `wheel-lab/` | Wheel Strength Lab. This is its own copy: a change in the `MTB-wheel-lab` repo has to be made here too |
| `random/` | STOCHASTIC_OS V7, reached by the small icon in the homepage header. See `random/README.md` |
| `stickers/` | Sticker catalogue |
| `methodology/`, `changelog/`, `privacy/` | How the numbers are made, what changed and when, and the privacy policy |
| `404.html` | Shown when an address doesn't exist |

### Unlisted pages

These open by address but have no homepage card and no sitemap entry. Keep them that way.

| Folder | Page |
| --- | --- |
| `JBike6/` | Bicycle dynamics workbench |
| `dirt-bike/` | Red Dirt MX, a game that lives in this repo. Read its section in `CLAUDE.md` before any change |
| `quill/` | The Quill and the Compass, an adventure game |
| `1977/`, `bmx/`, `dst/` | Smaller side pages |
| `weagle/` | Dave Weagle Patent Widget. Out of date and no longer maintained; never link to it |

### Old addresses that forward

Kept so earlier links still open: `parks-us/` to `usa/`, `parks-ca/` to `canada/`, `parks-nz/` to `kiwi/`,
`wheel-comparison-widget2/` to `wheel-compare/`, `autonomy-paradox.html` to `autonomy-paradox/`, and
`dirtbike/`, a short address for `dirt-bike/`.

### Shared files

- `images/` — shared site assets, including the carpet texture (below).
- `brand/` — finished PMR logo artwork, pixel icon sheets and four repeating logo tiles. See `brand/README.md`.
- `textures/` — recolorable background patterns (patterns from expired design patents, most of them
  redrawn, plus generated patterns and the site's own artwork, PMR logos included) and the
  Texture Studio (`textures/studio/`), which recolors them, copies the CSS and downloads
  a wallpaper or social image. See `textures/README.md`. The studio is not linked from
  the site or the sitemap, but the homepage loads masks from `textures/masks/`
  (`crowe-1882-13106.webp`, and `moose-train-glove-tree.webp` for the holiday carpet), so do not rename or
  move a mask file.
- Browser tab icons (the 8-bit rider), in the root and shared by every page except `1977/`, which has its own:
  `favicon-light-32x32.png` (transparent) for light tabs, `favicon-32x32.png` (cream tile) for dark tabs, picked
  by the `media` attribute on each page's icon tags. The cream tag is there twice, first and last, on purpose:
  browsers that ignore `media` use either the first icon (Safari) or the last one (Firefox), and cream reads on
  any tab. `favicon.ico` (for pages with no icon tags) and `apple-touch-icon.png` are the cream version too.
- `sitemap.xml` / `robots.txt` — for search engines. Every public page belongs in the sitemap; unlisted pages
  and forwarding addresses stay out.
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

Applied at low opacity (about 5.5% to 6.5%, set by each theme's `--carpet-ink`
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
