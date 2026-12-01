# l63m (release lane): build-pack assembly images from the FINAL lane 62 export (cad/stl_l62, chair coordinates in metres).
#   review/assembly_parts.png    every part of one (left) side, laid out with its part number
#   review/assembly_carrier.png  the carrier with its latch parts pulled out along the press axis, in assembly order
#   review/assembly_pad.png      depth piece, clip ring, pad shell, foam and cover pulled apart along x
# Renderer: cad/l47/render/rlib.py (pyrender EGL). usage: GBG_STL_L62=<stl_l62> <venv>/python l63m/render_l63.py <out dir>
import os, sys, glob, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l47', 'render'))
import rlib
from PIL import Image, ImageDraw
D = os.environ.get('GBG_STL_L62', os.path.join(H, '..', 'stl_l62')); OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CH = (0xa9, 0xcd, 0xe0); KIT = rlib.KIT; BTN = rlib.BTN; OR = rlib.ORANGE; ST = rlib.STEEL; FOAM = rlib.FOAM; CF = (0x30, 0x30, 0x30); CV = (0x22, 0x2a, 0x44)
def load(p): m = trimesh.load(p, force='mesh'); m.apply_scale(1000.0); return m
def left(pat):
    fs = [f for f in glob.glob(os.path.join(D, pat)) if 'carriers' not in f]
    ms = [(f, load(f)) for f in fs]; ms = [(f, m) for f, m in ms if m.vertices[:, 0].mean() > 0]
    assert ms, pat; return [m for f, m in ms]
car = load(os.path.join(D, 'GBG-SP-AR-L-L-LO-r5c carrier.stl')); assert car.vertices[:, 0].mean() > 0
P = {
 'carrier': ('GBG-SP-AR-L-L-LO-r5c', 'carrier (1 of 4 per side)', [car], KIT),
 'button': ('GBG-SP-BT-r5c', 'button (charcoal)', left('GBG-SP-BT-r5c button*.stl'), BTN),
 'ring': ('GBG-SP-TR-r5c', 'trim ring', left('GBG-SP-TR-r5c trim ring*.stl'), KIT),
 'bolt': ('GBG-SP-BL-r5c', 'bolt', left('GBG-SP-BL-r5c bolt*.stl'), KIT),
 'tell': ('GBG-SP-TS-r5c', 'tell strip (orange)', left('GBG-SP-TS-r5c tell*.stl'), OR),
 'springs': ('GBG-SP-SP-r5c', 'springs x 3 (bought, sorted)', left('GBG-SP-SP-r5c spring*.stl'), ST),
 'pins': ('GBG-SP-CF2-r5c', 'carbon pins Ø2 x 22 x 4', left('GBG-SP-CF2-r5c*.stl'), CF),
 'm3': ('GBG-SP-HW-M3x20K / M3N', 'static pins M3 x 20 + nuts (stock)', left('GBG-SP-HW-M3*.stl'), ST),
 'depth': ('GBG-SP-DP-D1-T0-r5c', 'depth piece (D1, tilt 0)', left('GBG-SP-DP-*.stl'), KIT),
 'pad': ('GBG-SP-PD-r5c', 'pad shell', left('GBG-SP-PD-r5c*.stl'), KIT),
 'clip': ('GBG-SP-RG-r5c', 'clip ring', left('GBG-SP-RG-r5c*.stl'), KIT),
 'foam': ('GBG-SP-FM-20-r5c', 'foam 10 firm + 10 soft EVA (bought)', left('GBG-SP-FM-*.stl'), FOAM),
 'cover': ('GBG-SP-CV-r5c', 'neoprene cover 3 mm (bought)', left('GBG-SP-CV-*.stl'), CV),
}
VIEW = (-0.55, 0.75, -0.45)     # from the parent side (+x of the left kit), the front and above
def fit(ms, dirn=VIEW, pad=1.12):
    v = np.vstack([m.vertices for m in ms]); R = rlib.look(dirn); c = v @ R; lo, hi = c.min(0), c.max(0)
    ctr = ((lo + hi) / 2) @ R.T; return ctr, max((hi[1] - lo[1]) / 2, (hi[0] - lo[0]) / 2 * 0.75) * pad
def card(key, W=420, Hh=360):
    pn, what, ms, col = P[key]; ctr, hh = fit(ms)
    img = rlib.render([(m, col) for m in ms], ctr, VIEW, hh, W=W, H=Hh - 64, ss=2)
    c = Image.new('RGB', (W, Hh), 'white'); c.paste(img, (0, 0)); d = ImageDraw.Draw(c)
    d.text((12, Hh - 60), pn, fill=(20, 24, 28), font=rlib.font(19, True)); d.text((12, Hh - 34), what, fill=(70, 78, 86), font=rlib.font(17))
    d.rectangle([0, 0, W - 1, Hh - 1], outline=(200, 204, 210)); return c
def grid(keys, cols, title, out):
    cs = [card(k) for k in keys]; W, Hh = cs[0].size; rows = (len(cs) + cols - 1) // cols
    g = Image.new('RGB', (cols * W, rows * Hh + 56), 'white'); d = ImageDraw.Draw(g); d.text((14, 12), title, fill=(20, 24, 28), font=rlib.font(26, True))
    for i, c in enumerate(cs): g.paste(c, ((i % cols) * W, 56 + (i // cols) * Hh))
    g.save(out, optimize=True); print(out, g.size, os.path.getsize(out))
def explode(groups, axis, title, sub, out, dirn=VIEW, W=1300, Hh=900, zoom=1.0):
    parts = []
    for keys, off in groups:
        for k in keys:
            for m in P[k][2]:
                mm = m.copy(); mm.apply_translation(np.asarray(axis) * off); parts.append((mm, P[k][3], P[k][0] if m is P[k][2][0] else None))
    ctr, hh = fit([p[0] for p in parts], dirn, 1.08 * zoom); ctr = ctr + np.asarray(rlib.look(dirn))[:, 1] * hh * 0.08   # room for the title
    img = rlib.render([(m, c) for m, c, _ in parts], ctr, dirn, hh, W=W, H=Hh, ss=2, label=title, sub=sub)
    # part-number tags at each part's projected centre
    R = rlib.look(dirn); d = ImageDraw.Draw(img); f = rlib.font(17, True); half_w = hh * W / Hh
    seen = set(); boxes = []
    for m, c, pn in parts:
        if not pn or pn in seen: continue
        seen.add(pn); p = (m.bounds.mean(0) - ctr) @ R
        x = W / 2 + p[0] / half_w * W / 2; y = Hh / 2 - p[1] / hh * Hh / 2
        tw = d.textlength(pn, font=f)
        while any(x < bx1 + 4 and x + tw > bx0 - 4 and y < by1 + 2 and y + 22 > by0 - 2 for bx0, by0, bx1, by1 in boxes): y += 26   # no overlapping tags
        boxes.append((x, y, x + tw, y + 22)); d.rectangle([x - 4, y - 2, x + tw + 4, y + 22], fill=(255, 255, 255), outline=(120, 126, 134)); d.text((x, y), pn, fill=(20, 24, 28), font=f)
    img.save(out, optimize=True); print(out, img.size, os.path.getsize(out))
grid(['carrier', 'button', 'ring', 'bolt', 'tell', 'springs', 'pins', 'm3', 'depth', 'pad', 'clip', 'foam', 'cover'], 5,
     'Side pads r5c: the parts of one side (left shown; lane 62 export, not to scale)', os.path.join(OUT, 'assembly_parts.png'))
explode([(['carrier', 'pins', 'm3'], 0), (['tell'], 22), (['springs'], 40), (['bolt'], 54), (['button'], 72), (['ring'], 96)], (1, 0, 0),
        'Carrier and latch (left side, pulled out along the press axis)',
        'Assembly order, inside out: tell strip, springs on bolt + button, the pair, then the trim ring',
        os.path.join(OUT, 'assembly_carrier.png'), zoom=1.15)
explode([(['depth'], 70), (['clip'], 35), (['pad'], 0), (['foam'], -35), (['cover'], -75)], (1, 0, 0),
        'Depth piece, pad, foam, cover and clip ring (left side, pulled apart along x)',
        'The cover edge is glued to the clip ring: cover + ring are one washable unit',
        os.path.join(OUT, 'assembly_pad.png'), dirn=(0.55, 0.8, -0.35))
