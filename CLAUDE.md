# Postmillennium Renaissance (PMR) website - Claude instructions

## Project context
This is `pmr-website`, the source of [postmillenniumrenaissance.com](https://www.postmillenniumrenaissance.com):
Jon Lontai's hub of interactive mountain bike engineering and trail-economics tools.
Prioritize mobile-first responsiveness, fast loading for media (MTB photos and video), and
accessible navigation. The root `README.md` describes the site; this file says how to work in it.

## Stack: plain static HTML, no build step
* Static HTML, CSS and JavaScript, served by GitHub Pages from the repo root (`CNAME` pins the
  domain). There is no `package.json`, framework, bundler, linter or CI: **what is committed is
  what ships.** Do not add npm, Tailwind, TypeScript or a framework, and do not report running
  `npm` commands: none exist.
* One folder per tool or page, each with its own `index.html`. Tools are single self-contained files
  (styles and script inline or in the same folder, data in one contiguous block at the top of the
  script, mobile-first CSS). The PMR build standard (the `pmr-build-standard` skill, where it is
  installed) covers the structure, the registry pattern, confidence-tiering for anything factual,
  and the audit.
* A new public tool also needs a card on the homepage (`index.html`) and an entry in
  `sitemap.xml`. `weagle/` (Dave Weagle Patent Widget) is out of date and no longer maintained: never link to it
  from any page or tool; it stays up only so old links open. An unlisted page (for example `dirt-bike/`, `JBike6/`) gets neither, and neither does an old-address
  redirect (the root `autonomy-paradox.html` forwards to `autonomy-paradox/`): keep it so the old link opens. One
  deliberate exception to the card rule: `random/` (STOCHASTIC_OS V7) has no card; it is reached by the small dice
  icon link in the homepage header (`.random-link`) and is listed in `sitemap.xml`.
* Shared assets live in `images/`. Prefer WebP for new photos and artwork.
* Match the style of the file you are editing. Folder and file names are `kebab-case` for new work
  (older ones such as `MTB-inflation/` and `JBike6/` keep their names, since the URLs are public).
  Colors come from CSS variables per theme (`--bg`, `--accent`, ...): day, spring, autumn, winter, 2049.
* Wrap async operations (fetch, image decode, clipboard) in `try/catch` and show a plain fallback
  message instead of failing silently.

## Red Dirt MX (`dirt-bike/index.html`)
A single-file 2D dirt-bike game, unlisted (no homepage card, no sitemap entry). Phones run it as a
home-screen web app, so a few rules keep players' saves and updates working:
* **Bump `const BUILD` on every change.** The app compares it with the live file and only updates when it
  differs. Players update by closing and reopening the app; **never tell them to delete the home-screen
  icon**, because that erases the save (coins, upgrades, best times).
* **Save codes (`RD2-`) are append-only.** New shop items, paints and upgrades go at the **end** of their
  list (`SHOP`, `BIKE_COLORS`/`PAINT_COST`, `UPGRADES`), and new fields at the end of `saveCode()`;
  the reader must tolerate missing trailing fields so older codes still load. Check a code from the
  previous build still loads. Stars are saved by slot: append a new track or world level's id to
  `STAR_IDS` (never insert), and leave `XU_N` at 9.
* **Par:** a new hand-built or world level gets its own `par:`, a clean scripted ride on a stock bike with no
  turbo plus 5%. Difficulty par is `finish / PAR_SPEED`. Earned stars are stored with the best time, so
  changing a par takes none away.
* **Never rename a track or level id** (`d<n>v3` etc.): best times and stars are keyed by it.
* **Test with the game's own step.** Scripted rides must call `update(STEP)` (STEP = 1/120 s), and call
  `render()` if the camera matters. A bot ride says nothing about how hard a level feels to a person.
* Say in the PR what was not tested: real iPhone/Safari, sound and haptics, and human difficulty.

## Running and checking
* Open `index.html` directly, or serve the folder: `python3 -m http.server 8000`.
* There is no test suite. Check a change in a browser at phone width (about 390 px) and at desktop
  width: no sideways scroll, no console errors, controls reachable by keyboard. Say what you could
  not test (Safari and iPhone are the usual gap) instead of implying it was checked.
* In a cloud session, headless Chromium with Playwright is installed (set
  `executablePath: '/opt/pw-browsers/chromium'`; do not run `playwright install`). Opening a page
  from `file://` logs harmless "Failed to load resource" errors for root-relative assets (`/images/...`);
  count only page errors, or serve the folder as above.

## Textures (`textures/`)
Read `textures/README.md` first; `textures/ADD-A-PATTERN.md` is the step-by-step for a new pattern.
* **The studio is built.** `textures/patterns.json` (the registry) plus `textures/masks/` plus
  `textures/tools/studio_template.html` are the sources; `python3 textures/tools/build_studio.py`
  writes `textures/studio/index.html` with every mask embedded. Edit the template or the registry,
  never the built file, and **rebuild and commit `studio/index.html` after any such edit**.
  The tools need Python 3 with Pillow and numpy. `tools/make_procedural.py` regenerates the
  generated masks and is deterministic.
* **Mask file names are a public contract.** The homepage loads
  `textures/masks/crowe-1882-13106.webp` by its full URL (`index.html`, the `.texture` rule), and
  the studio's Short CSS links to `masks/<id>.webp` on the live site. Never rename, move or delete
  a mask file; add new ones.
* **Provenance.** `kind` is `patent-drawing` only for a patent's own drawing (2 of 11 patent
  patterns). A drawing redrawn with an AI model is `adapted`: never describe it as the patent's
  drawing. Procedural patterns have no patent and need no credit. The site's own artwork (the moose
  tiles, the PMR logos) is `artwork` and is not licensed by the repo `LICENSE`.
* The studio's image export (Download as an image) and its copied CSS read the same layers; a layer's
  ink goes through `inkOf()` in the template so the preview, the image and the CSS cannot disagree.
* **Design links are a public format.** The studio keeps the design in the page address after `#`
  (`designParams()` / `readDesign()` in the template). People bookmark and share these, so keep old
  links opening: add fields at the end, never reorder or rename them. A generated pattern is stored
  as `g-<generator>-<seed>-<shape>` and redrawn from it (`GENERATORS` / `GEN_DRAW` in the template), so
  never change what an existing generator draws for a given seed and shape: add a new generator instead.


## STOCHASTIC_OS V7 (`random/`)
Single-file tool plus `random/README.md`, the reference for every model (formula, origin, confidence tag).
* **The name is fixed: "STOCHASTIC_OS V7"**, through every later revision. Never bump the number. Use
  it in the page title, `og:title`, headings, README and disclaimer text.
* **The README moves with the code.** Adding or changing a model, dial, core or control means updating
  `random/README.md` in the same change, with a confidence tag: **[N]** only after a numeric check was
  actually run, **[V]** only when a source was opened, otherwise **[R]**. Never invent or "improve" a
  citation from memory; if it is unverified, say so. The README's "Adding a model" lists the steps.
* **The financial models stay behind the disclaimer gate.** The `fin` group is hidden until the visitor
  accepts the six points (`FIN_TERMS`). While hidden it must stay out of Core 1, the Advanced menu, Core 2,
  Surprise me, Core 4 and share links, and a share link must never unlock it. Any new financial model
  inherits this; re-test the gate after touching the model registry or share-link code.
* **Disclaimer text lives in three places that must match:** the page footer, `FIN_TERMS` in
  `random/index.html`, and the Disclaimer section of the README. Spell it "adviser". Do not change the
  wording without Jon's go-ahead: it is reviewed by compliance. Keep the outputs described as hypothetical
  and simulated, never as forecasts.
* **The guided tour (`TOUR`) drives the real controls.** Never put a financial model in it, and never let it open or unlock
  the gate. A new control must be covered by `saveSetup()` / `restoreSetup()`, so "Put my setup back" stays exact. If you rename a
  model, dial or control id, check `TOUR`: its stops name them directly.
* **Colors:** each model's own color is an identity hint, not the only cue: every plot has a name label and
  Overlay adds a marker shape. Overlay's first six layers use the checked `OVERLAY_COLORS`
  (a color the visitor picked, `pickedColor`, always wins; the list swatches must match the plot), and Core 5 has its
  own checked palette; re-run the color check (rules below) if you change either.

## Icons

**When an icon is called for or requested, check Lucide first**
(https://lucide.dev/icons/). Lucide is the default set for every PMR tool and for
this site. **If Lucide has no suitable icon, look in Google's Material Symbols**
(https://fonts.google.com/icons) before asking. (The README describes the site's real
stack, plain static HTML; this applies to every page and tool folder.) Examples:
Lucide has no skateboard, only a scooter; Material Symbols has "skateboarding".

* **Inline SVG only, from either set.** Paste the icon's SVG into the page. No CDN
  script, icon font or npm package, and no separate icon image file: pages stay
  self-contained.
* **Lucide: copy the SVG from lucide.dev and keep its attributes**: `xmlns`,
  `width="24" height="24" viewBox="0 0 24 24"`, `fill="none"`, `stroke="currentColor"`,
  `stroke-width="2"`, `stroke-linecap="round"`, `stroke-linejoin="round"`. Add
  `class="lucide lucide-<icon-name>"`, `aria-hidden="true"` and `focusable="false"`.
  Do not edit the path data.
* **Material Symbols: download the SVG from fonts.google.com/icons** (Weight 400,
  Fill off, 24px, unless Jon picks otherwise). It arrives with a fixed colour
  (`fill="#e3e3e3"`) and `viewBox="0 -960 960 960"`. Keep the viewBox and the path
  data. Change only: `fill` to `currentColor`, `height`/`width` from `24px` to
  `24`, and add `class="material-symbol material-symbol-<icon-name>"`,
  `aria-hidden="true"` and `focusable="false"`. Never leave the hard-coded colour:
  it would ignore every theme. Material Symbols is Apache 2.0 licensed.
* **Do not mix the two sets inside one row of controls.** Lucide is an outline
  (stroked) set and Material Symbols is a filled shape set, so side by side they read
  as two different icon families. Use a Material Symbol only where Lucide has no
  match, and say in the handover which set each icon came from.
* **Color and size come from CSS.** The icon is `currentColor`, so it follows the
  text color and every theme (day, spring, autumn, winter, 2049) automatically.
* **Accessibility:** the SVG is decorative; the button or link carries the name
  (`aria-label`), never the icon.
* **Never hand-draw an icon or invent path data.** If neither Lucide nor Material
  Symbols has a suitable icon, say so and ask Jon.
* **No emoji as icons** in new UI; use Lucide, or Material Symbols where Lucide has no
  match.

## Color accessibility (colorblind-safe)

Every color scheme and theme must stay readable for colorblind viewers
(about 1 in 12 men, mostly red-green). This covers charts, graphs, diagrams,
text and fonts, icons, badges, buttons and sliders, in every theme, not just
the default one.

- **Check with numbers, not by eye.** Any two colors that must be told apart
  in the same view (two series, the two hubs, a hub vs a failure line, status
  colors) need an OKLab ΔE×100 of at least **15 for normal vision** and at
  least **8 under simulated deuteranopia, protanopia and tritanopia**. Check
  every theme against that theme's own background, e.g. with the `dataviz`
  skill's `scripts/validate_palette.js` (`--pairs all` when everything is on
  screen at once) or any OKLab + color-vision-simulation tool.
- **One color, one meaning per view.** A color that marks a hub or series is
  never reused for something else (a failure line, a status) in the same chart.
- **Never color alone.** Pair color with a second cue: a text label, line
  style (solid / dashed / dotted), marker shape, icon, or position. Charts with
  two or more series keep a legend or direct labels.
- **Watch the risky pairs:** red/green, red/orange, pink/teal, blue/purple and
  cyan/light blue are easy to confuse when their lightness is similar. A clear
  lightness difference between the two is the most reliable fix.
- **Text contrast (WCAG 2.x):** normal text at least 4.5:1 against its
  background; large text (24px+, or 18.7px+ bold) and chart lines, marks and
  icons at least 3:1. Colored text, such as a value printed in its series
  color, counts too.
- **Text over lines or fills** gets a halo or backing box in the background
  color (SVG: `stroke` = background, `paint-order: stroke`) so it is never
  struck through.
- **Fix with the smallest change that keeps the existing look:** adjust one
  color's shade, or add a line style or label. Don't restyle a chart to fix a
  color problem unless Jon asks for a redesign.
- **When adding or changing a theme or palette,** re-run the check for every
  pair in that theme and put the results (pairs and ΔE values) in the PR
  description.

## Git and PR guidelines
* Claude's work goes on a `claude/<topic>` branch and reaches `main` through a PR (merged with a merge
  commit or squashed; both appear in the history). Open a PR when Jon asks for one.
* Commit messages are concise and descriptive with a type prefix, for example `feat: add race
  registration form`, `fix: mobile menu toggle`, `docs: correct the texture README`.
* Before suggesting a PR: open every page you changed in a browser (see "Running and checking"), rebuild
  `textures/studio/index.html` if you touched the registry, a mask or the studio template, and keep
  `sitemap.xml` and the homepage directory in step with any new public page.
* In the PR description say what changed, how it was checked, and what was not (and, for a theme or
  palette change, the pairs and their numbers: see the color section).
* A change that renames or removes a public URL (a page, a mask, an image the homepage uses) needs
  Jon's explicit go-ahead.

## License and notice (do not remove)

The repo is all rights reserved (`LICENSE`; Jon switched from PolyForm Noncommercial on 2026-12-28). The notice, word for word, on every page and in `LICENSE`: "© 2026 Post Millennium Renaissance. All rights reserved. Patent documents and third-party images are not covered." Keep: that line at the top of `LICENSE`; the © comment after the doctype of `index.html`, `wheel-lab/index.html` and `random/index.html`; the license line in the homepage footer (`.footer-license`) and the `.pmr-license` footer in `wheel-lab/index.html`. The tool wrapper pages are thin iframes and carry no footer: the tool inside shows its own notice. `random/` keeps its own copy of `LICENSE` (it was MIT/CC BY 4.0 before; keep its license line in the page footer and README in step); images, artwork and stickers are not licensed by this repo's `LICENSE`. Third-party material keeps its own license: never relicense it. Jon holds the copyright and decides any license change.
