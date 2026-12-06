# v0.7b design sketch: saddle + 90 deg hook + triangulated short/long pommels. Chair coordinates, mm.
import html, importlib.util, os
here = os.path.dirname(__file__)
def load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(here, n + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
c1 = load("concepts_page"); c2 = load("concepts2_page"); d7 = load("design_v07_page")
View, dim, svg = c2.View, d7.dim, d7.svg
LIP = 96; BOLTS = [45, 60, 75]; REC = 3          # recess depth
HOOK_W = 80; REAR_W = 30; PLATE_U0 = 36         # saddle plan: 30 wide at rear (u 36) -> 80 at the lip
BORE_X, BORE_Z = 12, 8

def pan_side(v, recess=True):
    v.rect(v.u0, v.u1, v.a0, 0, "keep")
    if recess:
        v.path([("M", [(v.u0, 0)]), ("L", [(LIP - REC, 0), (LIP - REC, 10)]), ("C", [(LIP - REC, 14), (90, 17 - REC), (86, 20 - REC)]),
                ("L", [(PLATE_U0, 20 - REC), (PLATE_U0, 20), (v.u0, 20)]), ("Z", [])], "chair")
    else:
        v.path([("M", [(v.u0, 0)]), ("L", [(LIP, 0), (LIP, 10)]), ("C", [(LIP, 15), (92, 19), (86, 20)]), ("L", [(v.u0, 20)]), ("Z", [])], "chair")
    v.line((LIP, v.a0), (LIP, v.a1), "edge")

def saddle_path(lip_top=30):
    # plate on the seat (flush at the rear), thickening to the lip, hook 90 deg down the front face to z 0
    return [("M", [(PLATE_U0, 20 - REC)]), ("L", [(PLATE_U0, 20.5)]), ("C", [(60, 21), (80, 24), (LIP - 4, lip_top)]),
            ("L", [(LIP + 6, lip_top)]), ("L", [(LIP + 6, 0)]), ("L", [(LIP - REC, 0)]), ("L", [(LIP - REC, 10)]),
            ("C", [(LIP - REC, 14), (90, 17 - REC), (86, 20 - REC)]), ("Z", [])]

def side(kind):
    v = View(20, 280 if kind == "long" else 200, -10, 110, 2.0 if kind == "short" else 1.6)
    pan_side(v)
    for b in BOLTS:
        v.line((b, 0), (b, 22), "boltb")
    if kind == "short":
        top, front = 80, 172
        v.path([("M", [(LIP - 4, 30)]), ("C", [(110, 40), (118, 70), (130, top - 2)]), ("C", [(140, top + 4), (164, top + 4), (172, top - 10)]),
                ("C", [(178, 60), (176, 40), (168, 30)]), ("L", [(LIP + 6, 0)]), ("L", [(LIP + 6, 30)]), ("Z", [])], "pom")
        v.path(saddle_path(), "print")
        # triangle highlight
        v.poly([(LIP + 6, 0), (LIP + 6, 30), (168, 30)], "tri")
        v.text((134, 14), "brace", "lbl", "middle")
        dim(v, (LIP, top + 10), (front, top + 10), 0, "reaches ~75 past the seat edge")
        dim(v, (front + 8, 20), (front + 8, top), 0, "H 60", vertical=True)
        cap = "SHORT pommel (side). Saddle + hook + pommel = one printed part. The brace (triangle) sends downward pushes into the chair's front face."
    else:
        top, a, L = 98, 181, 70
        b_ = a + L
        v.rect(LIP - 60, b_ - 15, BORE_Z - 3, BORE_Z + 3, "rod")
        # one continuous pommel: hook -> neck (dips to the seat line, under the thighs) -> rises into the knee pommel
        v.path([("M", [(LIP + 6, 0)]), ("L", [(LIP + 6, 30)]), ("C", [(LIP + 30, 28), (a - 45, 21), (a - 14, 21)]),
                ("C", [(a - 2, 21), (a + 8, 48), (a + 18, 68)]), ("C", [(a + 26, top + 6), (b_ - 10, top + 6), (b_ - 4, top - 12)]),
                ("C", [(b_ + 4, 60), (b_ + 4, 10), (b_ - 8, 1)]), ("L", [(LIP + 6, 0)]), ("Z", [])], "pom")
        v.path(saddle_path(), "print")
        v.rect(LIP - 60, b_ - 15, BORE_Z - 3, BORE_Z + 3, "rodo")
        v.poly([(LIP + 6, 0), (LIP + 6, 30), (a - 14, 21), (a - 14, 0)], "tri")
        v.text((140, 30), "neck (truss over the 2 rods)", "lbl", "middle")
        dim(v, (b_ + 8, 20), (b_ + 8, top), 0, "H 78", vertical=True)
        dim(v, (LIP, top + 10), (b_, top + 10), 0, "K45: reaches ~155 past the seat edge")
        cap = "LONG pommel K45 (side). Same saddle + hook; 2× 6 mm carbon rods go through the hook into the pan front and out to the pommel."
    dim(v, (PLATE_U0, -4), (LIP, -4), 0, "saddle on the seat, 3 existing M3")
    return svg(v, cap)

def top(kind):
    v = View(20, 280 if kind == "long" else 200, -80, 80, 2.0 if kind == "short" else 1.6, top=True)
    v.poly([(v.u0, -80), (LIP, -80), (LIP, 80), (v.u0, 80)], "pan")
    v.poly([(PLATE_U0, -REAR_W / 2), (PLATE_U0, REAR_W / 2), (LIP, HOOK_W / 2), (LIP + 6, HOOK_W / 2), (LIP + 6, -HOOK_W / 2), (LIP, -HOOK_W / 2)], "print")
    if kind == "short":
        wR, wF, front = 58, 70, 172
        v.path([("M", [(LIP + 6, -HOOK_W / 2)]), ("C", [(112, -HOOK_W / 2), (118, -wR / 2), (126, -wR / 2)]), ("L", [(front - 8, -wF / 2)]),
                ("C", [(front + 4, -wF / 2), (front + 4, wF / 2), (front - 8, wF / 2)]), ("L", [(126, wR / 2)]), ("C", [(118, wR / 2), (112, HOOK_W / 2), (LIP + 6, HOOK_W / 2)]), ("Z", [])], "pom")
    else:
        wR, wF, a, L = 68, 80, 181, 70
        b_ = a + L
        for s in (-1, 1):
            v.rect(LIP - 60, b_ - 15, s * BORE_X - 3, s * BORE_X + 3, "rod")
        v.path([("M", [(LIP + 6, -HOOK_W / 2)]), ("C", [(116, -30), (124, -18), (140, -18)]), ("L", [(a - 14, -18)]), ("C", [(a - 4, -18), (a, -wR / 2), (a + 10, -wR / 2)]), ("L", [(b_ - 8, -wF / 2)]),
                ("C", [(b_ + 4, -wF / 2), (b_ + 4, wF / 2), (b_ - 8, wF / 2)]), ("L", [(a + 10, wR / 2)]), ("C", [(a, wR / 2), (a - 4, 18), (a - 14, 18)]),
                ("L", [(140, 18)]), ("C", [(124, 18), (116, 30), (LIP + 6, HOOK_W / 2)]), ("Z", [])], "pom")
        for s in (-1, 1):
            v.rect(LIP - 60, b_ - 15, s * BORE_X - 3, s * BORE_X + 3, "rodo")
    v.poly([(PLATE_U0, 0), (LIP, -HOOK_W / 2), (LIP, HOOK_W / 2)], "tri")
    for b in BOLTS:
        v.circ((b, 0), 1.7, "boltb2")
    v.line((LIP, -80), (LIP, 80), "edge")
    dim(v, (LIP + 2, -HOOK_W / 2), (LIP + 2, HOOK_W / 2), 0, "hook 80 wide")
    dim(v, (PLATE_U0 + 2, -REAR_W / 2), (PLATE_U0 + 2, REAR_W / 2), 0, "30")
    return svg(v, "Top view (front down). Triangle footprint: narrow at the rear bolt, 80 wide where it hooks the seat edge.")

def neck_section():
    # cross-section through the neck, looking from the front: horizontal = x, vertical = z
    v = View(-26, 26, -6, 28, 7.0)
    v.path([("M", [(-15, 0)]), ("L", [(15, 0)]), ("C", [(18, 0), (18, 3), (18, 6)]), ("L", [(18, 15)]), ("C", [(18, 22), (13, 23), (8, 23)]),
            ("L", [(-8, 23)]), ("C", [(-13, 23), (-18, 22), (-18, 15)]), ("L", [(-18, 6)]), ("C", [(-18, 3), (-18, 0), (-15, 0)]), ("Z", [])], "pom")
    v.rect(-18, 18, 7.7, 8.3, "slit")
    for sx in (-1, 1):
        v.circ((sx * BORE_X, BORE_Z), 3, "rodc")
        for ang in (90, 210, 330):
            import math
            v.circ((sx * BORE_X + 3.1 * math.cos(math.radians(ang)), BORE_Z + 3.1 * math.sin(math.radians(ang))), 0.45, "rib")
    v.rect(-1.7, 1.7, 0, 23, "boltv")
    v.rect(-3.2, 3.2, 0, 2.6, "nut")
    v.rect(-2.8, 2.8, 23, 25, "head")
    v.text((0, 26.5), "M3 pinch bolt", "lbl", "middle")
    v.text((-25, 8.6), "slit", "lbl")
    dim(v, (-18, -2), (18, -2), 0, "36")
    v.text((12, -4), "6 mm carbon rod + 3 crush ribs", "lbl", "middle")
    return svg(v, "Neck cross-section (looking from the front): one M3 bolt squeezes the slit shut and clamps both rods")

def chair_change():
    v = View(20, 110, -8, 30, 4.0)
    pan_side(v)
    v.path([("M", [(PLATE_U0, 20 - REC)]), ("L", [(PLATE_U0, 20)]), ("L", [(86, 20)]), ("C", [(92, 19), (LIP, 15), (LIP, 10)]), ("L", [(LIP, 0)]),
            ("L", [(LIP - REC, 0)]), ("L", [(LIP - REC, 10)]), ("C", [(LIP - REC, 14), (90, 17 - REC), (86, 20 - REC)]), ("Z", [])], "cut")
    v.rect(LIP - 60, LIP - REC, BORE_Z - 3.1, BORE_Z + 3.1, "cut")
    for b in BOLTS:
        v.line((b, 0), (b, 20 - REC), "bolt")
    dim(v, (PLATE_U0, 24), (LIP, 24), 0, "recess 3 deep on top, 60 long")
    dim(v, (LIP - 60, BORE_Z - 6), (LIP - REC, BORE_Z - 6), 0, "2× Ø6.2 rod holes, 57 deep (long pommels)")
    v.text((60, -6), "existing M3 holes + nut pockets underneath: unchanged", "lbl", "middle")
    return svg(v, "Chair change, side section (optional recess + 2 rod holes)")

def page():
    css = c1.css + """
.bolt{stroke:#8f897d;stroke-width:1}.boltb{stroke:#c33;stroke-width:2.5}.boltb2{fill:#c33}
.pom{fill:#e0862f;stroke:#9a5512;stroke-width:1.2}.rod{fill:#222;stroke:#000}.rodo{fill:none;stroke:#000;stroke-dasharray:3 2}
.fam{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:760px){.fam{grid-template-columns:1fr}}
.slit{fill:#fff;stroke:#9a5512}.rodc{fill:#222}.rib{fill:#e0862f}.boltv{fill:#c33;fill-opacity:.8}.nut{fill:#555}.head{fill:#c33}
.tri{fill:#ffffff22;stroke:#1b7f3b;stroke-width:2.2;stroke-dasharray:6 3}
""" + d7.CSS_EXTRA
    o = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         '<title>GbG pommel v0.7b: saddle + hook + triangle</title><style>%s</style></head><body><main>' % css,
         '<h1>GbG pommel v0.7b: saddle, 90° hook and triangle bracing</h1>',
         '<p class="sub">Replaces the slot-and-tongue sketch. Dimensions in mm, chair coordinates. Blue = saddle, orange = pommel, black = carbon rod, green dashed = the load-carrying triangles, red = bolts / cuts into the chair.</p>',
         '<div class="card"><h2>Why this is stronger</h2><ul>'
         '<li><b>Pressing down</b> on the pommel pushes the hook against the chair\'s front face and the brace (triangle) carries it there in compression. Plastic is strong in compression; nothing bends out of a slot.</li>'
         '<li><b>The 3 existing M3 bolts</b> are only pulled straight up (estimated 100-200 N each, against well over 2,000 N capacity), into the existing nut pockets under the seat.</li>'
         '<li><b>Pushing sideways</b>: the saddle is a triangle in plan, 80 mm wide where it hooks the seat edge, so the twist is spread across the whole hook (and the shallow recess walls, if added), not three bolts in a line.</li>'
         '<li><b>Groin</b>: the saddle is only 3-4 mm tall at the rear bolt (nearly flush in the recess) and gets thick only at the seat edge, ~177 mm from the backrest.</li></ul></div>',
         '<h2 style="margin-top:24px">Short pommel (one printed part, no rod)</h2><div class="card"><div class="fam">%s%s</div></div>' % (side("short"), top("short")),
         '<h2 style="margin-top:24px">Long pommel (same saddle + 2 carbon rods)</h2><div class="card"><div class="fam">%s%s</div>' % (side("long"), top("long")),
         '<ul><li>The neck and the rods form a truss: the rods are the bottom chord, the printed neck the top. The rods also go 57 mm into the chair, so the chair carries the reach, as you wanted.</li></ul>',
         '<h3>How it becomes one solid piece (nothing loose on the rods)</h3><div class="fam">%s<div><ul>' % neck_section(),
         '<li><b>The pommel is one print</b>: saddle, hook, neck and knee pad together (~215 mm long, fits the P1S bed). The rods are not a joint between parts; they are stiffeners inside one part.</li>'
         '<li><b>Press fit</b>: each rod channel has 3 small crush ribs. The rod is pushed in by hand (or tapped with a mallet) and the ribs deform to grip it with zero play. No glue, nothing to measure.</li>'
         '<li><b>Locked</b>: the neck has a slit through both rod channels and one M3 bolt (kit hardware) across it. Tighten it and the slit closes and clamps both rods, like a bike seat-post clamp. Pommel + rods are now one rigid piece.</li>'
         '<li><b>Into the chair</b>: the rod ends slide into the chair holes (slip fit) as the hook goes over the seat edge, then the 3 seat bolts go in. The rods are now trapped at both ends and can\'t move in or out.</li>'
         '<li>Optional, for a permanent build: a drop of epoxy in the channels. Not needed with the clamp.</li></ul></div></div></div>',
         '<h2 style="margin-top:24px">Chair change (optional, on a branch)</h2><div class="card"><div class="fam">%s<div><ul>' % chair_change(),
         '<li><b>Shallow recess</b>, 3 mm deep, on the seat top from the bolt row to the edge and down the front face, in the triangle shape. The saddle nests flush and the recess walls take the sideways twist.</li>'
         '<li><b>2× Ø6.2 rod holes</b>, 57 deep, in the pan front face at x = ±12, z = 8 (clear of the M3 bolts and nut pockets). Only used by long pommels.</li>'
         '<li>The 3 M3 holes and their nut pockets stay exactly as they are.</li>'
         '<li>Without any chair change, the short pommel still fits today\'s chair (no recess: a little less twist resistance; test it).</li></ul></div></div></div>',
         '<div class="card"><h2>Sizes (unchanged)</h2><p>S23A / S23B short; K23A / K23B / K45A / K45B long. Widths thigh → knee 58→70 (A, 2-3 y), 80→105 (B, 2-3 y), 68→80 (A, 4-5 y), 100→125 (B, 4-5 y); height 60-78 above the seat. Hardware per pommel: the chair\'s 3 M3 bolts (longer: M3×20-25 through saddle + pan) and, for long, 2× 6 mm carbon rods cut to 150 / 195 mm.</p></div>',
         '<div class="card"><h2>Please confirm</h2><ol><li>Saddle + hook + triangle brace for the short pommel, same saddle + 2 rods for the long.</li><li>The optional chair change: 3 mm recess and 2 rod holes, on a branch.</li><li>Then I model it in Onshape and check it against the chair.</li></ol><p class="note">Hand estimates, not tested. Shapes are sketches; the CAD will round every edge and keep walls leaning inward for support-free printing.</p></div>',
         '</main></body></html>']
    return "".join(o)

if __name__ == "__main__":
    import sys
    open(sys.argv[1], "w").write(page())
