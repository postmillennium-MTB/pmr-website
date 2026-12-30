# PMR brand artwork

Finished PMR artwork, ready to use. © 2026 Post Millennium Renaissance. All rights reserved.
This artwork is not licensed for reuse.

This folder is served as part of the public site, so any file here can be opened by its address.
Nothing on the site links to it.

| File | What it is |
| --- | --- |
| `pmr-pixel-block-logo.png` | Pixel block logo with the orange stripe and full name, 4096 x 1024, transparent background |
| `homepage-christmas-trees.png` | Reference picture of the two Christmas tree corner marks in each color theme, with the opening animation step by step |
| `icon-sheets/` | Three sheets of pixel icons in green and orange on cream, 2304 x 1728 each: 49 icons on sheet 1, 48 on sheet 2 and 47 on sheet 3, which is shaded. Three squares are left blank on purpose. JPEG, so edges are slightly soft |
| `tile-backgrounds/` | Four repeating logo tiles, each as SVG and PNG, with the color built in and edges that repeat with no seam |

To use a tile as a page background (the SVG stays sharp at any size):

```css
background: url('/brand/tile-backgrounds/pmr-script-green-on-cream.svg') repeat;
```

The Christmas trees themselves are drawn in the homepage's `index.html`, under "DAILY CORNER MARK".
The recolorable versions of the logo patterns are in `textures/`.
