"""Headless Onshape-look renderer: pyrender (EGL) gives normal / depth / id buffers, shading + edges done in numpy.
Orthographic camera like Onshape's default. Units mm, world frame of the STLs."""
import os
os.environ.setdefault('PYOPENGL_PLATFORM', 'egl')
import numpy as np, trimesh, pyrender
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

WING = (0xa9, 0xcd, 0xe0); KIT = (0xcc, 0xcf, 0xd4); BTN = (0x2e, 0x32, 0x38); CHAIR = (0xa9, 0xcd, 0xe0)
ORANGE = (0xe8, 0x8a, 0x2c); STEEL = (0x9a, 0x9e, 0xa4); FOAM = (0x55, 0x5a, 0x62)


def smooth(m, angle=50):
    """split vertices at creases > angle so normals are smooth on curved faces and sharp on edges."""
    m = m.copy(); m.merge_vertices();
    try:
        s = trimesh.graph.smooth_shade(m, angle=np.radians(angle), facet_minarea=None)
    except Exception:
        s = m
    return s


def look(dirn, up=(0, 0, 1)):
    """rotation (cam->world) for a camera looking along dirn."""
    f = np.asarray(dirn, float); f /= np.linalg.norm(f)
    u = np.asarray(up, float); r = np.cross(f, u); r /= np.linalg.norm(r); u = np.cross(r, f)
    R = np.eye(3); R[:, 0] = r; R[:, 1] = u; R[:, 2] = -f
    return R


def render(parts, target, dirn, half_h, W=1200, H=900, up=(0, 0, 1), ss=2, light=None, edge_crease=38.0,
           label=None, sub=None, line=1.0):
    """parts: list of (trimesh in world mm, rgb). target: point at image centre. dirn: view direction.
    half_h: half of the visible height in mm."""
    w, h = W * ss, H * ss
    R = look(dirn, up)
    sc = pyrender.Scene(bg_color=[0, 0, 0, 0], ambient_light=[0, 0, 0])
    nodes = {}
    cols = [np.array([255, 255, 255])]
    dist = 2000.0
    pose = np.eye(4); pose[:3, :3] = R; pose[:3, 3] = np.asarray(target, float) - np.asarray(dirn, float) / np.linalg.norm(dirn) * dist
    cam = pyrender.OrthographicCamera(xmag=half_h * W / H, ymag=half_h, znear=1.0, zfar=4000.0)
    sc.add(cam, pose=pose)
    Rinv = R.T
    for i, (m, c) in enumerate(parts):
        s = smooth(m)
        n = s.vertex_normals @ Rinv.T          # camera-space normals
        vc = np.clip((n * 0.5 + 0.5) * 255, 0, 255).astype(np.uint8)
        t = trimesh.Trimesh(s.vertices, s.faces, vertex_colors=np.c_[vc, np.full(len(vc), 255, np.uint8)], process=False)
        node = sc.add(pyrender.Mesh.from_trimesh(t, smooth=True))
        nodes[node] = i + 1
        cols.append(np.array(c, float))
    r = pyrender.OffscreenRenderer(w, h)
    nimg, depth = r.render(sc, flags=pyrender.RenderFlags.FLAT | pyrender.RenderFlags.SKIP_CULL_FACES)
    segmap = {nd: [k % 256, k // 256, 0] for nd, k in nodes.items()}
    seg, _ = r.render(sc, flags=pyrender.RenderFlags.SEG | pyrender.RenderFlags.SKIP_CULL_FACES, seg_node_map=segmap)
    r.delete()
    ids = seg[..., 0].astype(int) + 256 * seg[..., 1].astype(int)
    bg = depth <= 0
    ids[bg] = 0
    n = nimg[..., :3].astype(float) / 255 * 2 - 1
    n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9
    # back faces (normal pointing away) -> flip so open STLs do not render black
    flip = n[..., 2] < 0
    n[flip] *= -1
    # ---- shading (camera space: x right, y up, z toward viewer)
    L1 = np.array([-0.35, 0.55, 0.76]); L1 /= np.linalg.norm(L1)
    L2 = np.array([0.6, -0.2, 0.77]); L2 /= np.linalg.norm(L2)
    d1 = np.clip(n @ L1, 0, 1); d2 = np.clip(n @ L2, 0, 1)
    V = np.array([0, 0, 1.0]); Hh = (L1 + V); Hh /= np.linalg.norm(Hh)
    spec = np.clip(n @ Hh, 0, 1) ** 40
    base = np.stack([c for c in cols])[ids] / 255.0
    lum = 0.50 + 0.42 * d1 + 0.16 * d2
    # cheap ambient occlusion from the depth buffer (darken creases / gaps)
    dz = np.where(bg, depth[~bg].max() if (~bg).any() else 0, depth)
    blur = ndimage.gaussian_filter(dz, 6 * ss)
    ao = np.clip((dz - blur) * 0.06 / max(half_h / 60, 0.3), 0, 0.35)   # deeper than surroundings -> darker
    lum = lum - ao
    rgb = base * lum[..., None] + 0.28 * spec[..., None]
    isbtn = np.zeros_like(bg)
    rgb = np.clip(rgb, 0, 1)
    rgb[bg] = 1.0
    # ---- edges: id change, depth jump, normal crease
    e = np.zeros(bg.shape, bool)
    for ax in (0, 1):
        for sh in (1,):
            a = np.roll(ids, sh, ax); e |= (a != ids)
    px_mm = (2 * half_h) / h
    dd = np.maximum(np.abs(np.roll(dz, 1, 0) - dz), np.abs(np.roll(dz, 1, 1) - dz))
    e |= (dd > max(0.6, 6 * px_mm)) & ~bg
    cang = np.cos(np.radians(edge_crease))
    nn = n.copy(); nn[flip] *= -1      # crease on true normals
    for ax in (0, 1):
        dot = (np.roll(nn, 1, ax) * nn).sum(2)
        e |= (dot < cang) & ~bg & ~np.roll(bg, 1, ax)
    e[0, :] = False; e[:, 0] = False
    if line > 1:
        e = ndimage.binary_dilation(e, iterations=int(line))
    out = rgb.copy(); ec = np.array([0.08, 0.09, 0.1])
    out[e] = out[e] * 0.1 + ec * 0.9
    img = Image.fromarray((out * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
    if label or sub:
        annotate(img, label, sub)
    return img


def font(sz, bold=False):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def annotate(img, label, sub=None):
    d = ImageDraw.Draw(img)
    y = 12
    if label:
        f = font(26, True)
        tw = d.textlength(label, font=f)
        d.rectangle([10, y - 4, 22 + tw, y + 32], fill=(255, 255, 255))
        d.text((16, y), label, fill=(20, 24, 28), font=f); y += 38
    if sub:
        f = font(20)
        for ln in sub.split('\n'):
            tw = d.textlength(ln, font=f)
            col = (200, 40, 36) if 'APPROX' in ln.upper() or 'mock-up' in ln else (70, 78, 86)
            d.rectangle([10, y - 2, 22 + tw, y + 26], fill=(255, 255, 255))
            d.text((16, y), ln, fill=col, font=f); y += 28


def side_by_side(a, b, title=None, gap=24):
    W = a.width + b.width + gap; Hh = max(a.height, b.height) + (60 if title else 0)
    c = Image.new('RGB', (W, Hh), 'white')
    y0 = 60 if title else 0
    c.paste(a, (0, y0)); c.paste(b, (a.width + gap, y0))
    d = ImageDraw.Draw(c); d.line([(a.width + gap // 2, y0), (a.width + gap // 2, Hh)], fill=(180, 180, 180), width=2)
    if title:
        d.text((16, 14), title, fill=(20, 24, 28), font=font(28, True))
    return c
