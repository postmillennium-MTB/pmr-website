"""Make the 1200x630 link-preview images in images/share/, one per page, in the site's day theme.

Run from anywhere:  python3 images/share/make-share-images.py [slug ...]
With no slugs it rebuilds every image in TOOLS. Needs Pillow (pip install pillow).
Fonts: put Audiowide-Regular.ttf, SpaceGrotesk[wght].ttf and SpaceMono-Regular.ttf from
github.com/google/fonts (ofl/audiowide, ofl/spacegrotesk, ofl/spacemono) in a folder and
point PMR_FONTS at it (default ~/fonts). Inter Regular comes from PMR_INTER, or the system.
To add a page: add one line to TOOLS, run the script, and point that page's og:image and
twitter:image at images/share/<slug>.jpg. The script stops if the text would not fit.
"""
import math, os, re, sys, pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONTS = pathlib.Path(os.environ.get('PMR_FONTS', pathlib.Path.home() / 'fonts'))
OUT = ROOT / 'images' / 'share'
W, H = 1200, 630
SS = 2  # supersample, then downscale for smooth edges

BG, CARD, TEXT, MUTED, RULE, ACCENT, CASTLE = '#ECEAE4', '#F4F1EC', '#1A1814', '#5C574E', '#CECCCA', '#7A3828', '#2E2416'
TEX_INK, TEX_OPACITY, TEX_TILE = (0x7A, 0x38, 0x28), 0.11, 170

def font(name, size, wght=None):
    f = ImageFont.truetype(str(FONTS / name) if (FONTS / name).exists() else name, size * SS)
    if wght is not None:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f

DISPLAY = lambda s: font('Audiowide-Regular.ttf', s)
GROTESK = lambda s: font('SpaceGrotesk[wght].ttf' if (FONTS / 'SpaceGrotesk[wght].ttf').exists() else 'SpaceGrotesk%5Bwght%5D.ttf', s, 700)
MONO = lambda s: font('SpaceMono-Regular.ttf', s)
BODY = lambda s: font(os.environ.get('PMR_INTER', '/usr/share/fonts/opentype/inter/Inter-Regular.otf'), s)

CASTLE_PTS = [(382,222),(372,215),(358,219),(344,210),(330,203),(318,208),(304,199),(290,192),(276,187),(262,183),(247,180),(232,176),(218,172),(206,168),(196,161),(186,154),(177,149),(168,145),(158,143),(148,143),(138,146),(128,155),(119,164),(110,173),(100,179),(89,184),(78,189),(67,195),(56,202),(45,210),(33,218),(20,225),(10,230)]

def castle_polygon(x, y, h):
    s = h / 240
    arc = [(200 - 190 * math.cos(t), 230 - 190 * math.sin(t)) for t in [math.pi * i / 64 for i in range(65)]]
    return [((x + px * s) * SS, (y + py * s) * SS) for px, py in arc + CASTLE_PTS]

def texture_layer():
    mask = Image.open(ROOT / 'textures/masks/crowe-1882-13106.webp').getchannel('A')
    mask = mask.resize((TEX_TILE * SS, TEX_TILE * SS), Image.LANCZOS)
    full = Image.new('L', (W * SS, H * SS), 0)
    for ty in range(0, H * SS, mask.height):
        for tx in range(0, W * SS, mask.width):
            full.paste(mask, (tx, ty))
    return full.point(lambda a: int(a * TEX_OPACITY))

def wrap(draw, text, f, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    return lines

def make(slug, tag, title, desc, path=None):
    img = Image.new('RGB', (W * SS, H * SS), BG)
    img.paste(Image.new('RGB', img.size, TEX_INK), (0, 0), texture_layer())
    d = ImageDraw.Draw(img)
    cx0, cy0, cx1, cy1 = 64, 64, W - 64, H - 64
    d.rectangle([cx0 * SS, cy0 * SS, cx1 * SS, cy1 * SS], fill=CARD, outline=RULE, width=SS)
    d.rectangle([cx0 * SS, cy0 * SS, (cx0 + 8) * SS, cy1 * SS], fill=ACCENT)
    left, inner = cx0 + 64, cx1 - cx0 - 128
    # brand row
    d.polygon(castle_polygon(left, cy0 + 44, 30), fill=CASTLE)
    gf = GROTESK(22)
    bx = left + 62
    by = cy0 + 50
    for ch in 'PMR':
        d.text((bx * SS, by * SS), ch, font=gf, fill=TEXT); bx += d.textlength(ch, font=gf) / SS + 3
    d.text((bx * SS, by * SS), '.', font=gf, fill=ACCENT)
    mf = MONO(19)
    tw = d.textlength(tag, font=mf) / SS + 0.18 * 19 * (len(tag) - 1)
    tx = cx1 - 64 - tw
    for ch in tag:
        d.text((tx * SS, (by + 2) * SS), ch, font=mf, fill=ACCENT); tx += d.textlength(ch, font=mf) / SS + 0.18 * 19
    # title: largest size that fits in two lines
    t = title.upper()
    for size in range(64, 30, -2):
        tf = DISPLAY(size)
        lines = wrap(d, t, tf, inner * SS)
        if len(lines) <= 2: break
    y = cy0 + 128
    for ln in lines:
        d.text((left * SS, y * SS), ln, font=tf, fill=TEXT); y += size * 1.22
    y += 18
    d.rectangle([left * SS, y * SS, (left + 72) * SS, (y + 4) * SS], fill=ACCENT)
    y += 30
    bf = BODY(29)
    dl = wrap(d, desc, bf, inner * SS)
    assert len(dl) <= 3, (slug, dl)
    for ln in dl:
        d.text((left * SS, y * SS), ln, font=bf, fill=MUTED); y += 42
    url = 'POSTMILLENNIUMRENAISSANCE.COM' + ('/' + path.strip('/').upper() if path else '')
    uf = MONO(18)
    d.text((left * SS, (cy1 - 58) * SS), url, font=uf, fill=MUTED)
    assert y < cy1 - 70, (slug, 'text runs into the address line', y)
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f'{slug}.jpg'
    img.resize((W, H), Image.LANCZOS).save(out, quality=88, optimize=True, progressive=True)
    return out

TOOLS = [
    # slug (= page folder), tag, title, short description
    ('roi', 'TRAIL ECONOMICS', 'Trail Investment ROI Calculator', 'Economic impact modeling for trail projects, built on 50+ published trail economic studies.'),
    ('studies', 'TRAIL ECONOMICS', 'Trail Visitor Spending Ledger', 'What local and visiting mountain bikers spend, according to published studies.'),
    ('pump-track', 'TRAIL ECONOMICS', 'Skatepark and Pump Track ROI Calculator', 'The yearly economic value of a public skatepark or pump track, with every assumption shown and editable.'),
    ('singletrack-density', 'TRAIL ACCESS', 'Singletrack Density', 'Trail miles per resident across 40+ destinations, from Moab to Squamish.'),
    ('trail-partnership-atlas', 'TRAIL ADVOCACY', 'Trail Partnership Atlas', 'Front Range Colorado towns compared on their partnerships with nonprofit trail groups.'),
    ('usa', 'BIKE PARKS', 'US Lift-Served Bike Parks', 'Lift-served bike parks across the USA, from sea to shining sea.'),
    ('canada', 'BIKE PARKS', 'Canadian Bike Parks', '30 lift-served bike parks across Canada, in English and French, with a map and a road-trip planner.'),
    ('kiwi', 'BIKE PARKS', 'New Zealand Bike Parks', 'All five lift-served bike parks in New Zealand, with a map, stats and a mountain view.'),
    ('euro', 'BIKE PARKS', 'Europe Bike Parks', 'Lift-served bike parks in Europe, from the Alps to Scandinavia.'),
    ('suspension-lab', 'ENGINEERING', 'Interactive Suspension Dynamics Laboratory', 'High- and low-speed compression damping over different terrain, with a fork schematic.'),
    ('viscosity-ledger', 'ENGINEERING', 'The Viscosity Ledger', "What oil choice and temperature do to a mountain bike fork's damping curve."),
    ('geometry', 'ENGINEERING', 'MTB Steering Geometry', 'A six-axis radar chart of steering geometry, with bike presets and a bar sweep correction.'),
    ('tire-sim', 'ENGINEERING', 'MTB Tire Tread Simulator', 'Cornering, camber and twisting stiffness from measured data on five mountain bike tire sizes.'),
    ('wheel-compare', 'ENGINEERING', 'Wheel Strength Comparison Tool', "148×12 versus 157×12 hubs, compared using Matt Ford's academic research."),
    ('atlas', 'PATENTS', 'MTB Patent Atlas', 'Mountain bike patents from 1869 to today: who filed them, how the ideas work and when they expire.'),
    ('weagle', 'PATENTS', 'Dave Weagle Patent Widget', '35 suspension patent filings, each with a live countdown to its expiration.'),
    ('MTB-inflation', 'ECONOMICS', 'MTB Inflation Dashboard', 'Mountain bike prices tracked against CPI with FRED data, by component and complete-bike category.'),
    ('maintenance', 'RIDER COSTS', 'MTB Annual Maintenance Cost Calculator', 'Yearly costs for suspension, drivetrain and consumables, based on how you actually ride.'),
    ('mtb-weight-price', 'RIDER COSTS', 'Weight vs. Price MTB Scatterplot', 'Flagship XC, trail, enduro, downhill and eMTB bikes plotted by price and weight.'),
    ('headwaters-ledger', 'WATER', 'The Headwaters Ledger', 'A map of Rocky Mountain water rights: where the water goes, and the compacts that divide it.'),
    ('autonomy-paradox', 'TRANSPORTATION', 'The Rail Automation Paradox', 'Robotaxis carry riders with no driver every day in the US, yet almost no train runs that way.'),
    ('metric-clock', 'CURIOSITIES', 'Analogue Metric Clock', 'Decimal time on a live clock face: 10 metric hours and 100 metric minutes a day.'),
    ('random', 'CURIOSITIES', 'STOCHASTIC_OS V7', 'Random number generators, chaos maps and financial random processes, compared side by side.'),
    ('stickers', 'STICKERS', 'A Catalogue of Fine Vinyl Stickers', 'Weatherproof die-cut MTB stickers, printed in small batches and shipped from Castle Rock, Colorado.'),
    ('methodology', 'ABOUT', 'Methodology', 'How the PMR tools are built: sources, confidence tiers, limits and how to cite them.'),
    ('changelog', 'ABOUT', 'Changelog', 'What changed on postmillenniumrenaissance.com, and when.'),
]

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for slug, tag, title, desc in TOOLS:
        if only and slug not in only: continue
        p = make(slug, tag, title, desc, slug)
        print(p.name, p.stat().st_size // 1024, 'KB')
