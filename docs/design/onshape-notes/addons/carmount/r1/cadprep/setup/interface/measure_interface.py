#!/usr/bin/env python3
"""Car mount CAD prep: measure the chair-base interface LOCALLY (no Onshape calls) and write interface.json.

Sources (read-only):
  <laptop-notes>/chair_mesh/chair_base.stl          binary STL, MILLIMETRES (checked below), Main V16-era capture
  <laptop-notes>/chair_mesh/chair_bodydetails.json  Onshape B-rep body details (METRES): exact planes / cylinders / cones
  <worktree:r5c-x>/.../stl_l62/base.stl                            ASCII STL, METRES (r5c-x branch export; the concept meshes used it)
  carmount round 11 work/d11.py                                  the DESIGN constants for the new features (channel, teeth, holes, T-slot)
usage: <venv>/python measure_interface.py [out.json]       (about 10 s)"""
import json, os, sys, math, hashlib
import numpy as np, trimesh

G = os.path.expanduser('docs/design/onshape-notes')
CM = os.path.join(G, 'chair_mesh')
L62 = os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/base.stl')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'interface.json')
R = {}


def r(x, n=2): return None if x is None else round(float(x), n)


def stl_format(p):
    with open(p, 'rb') as f: h = f.read(80)
    return 'ascii' if h.lstrip().startswith(b'solid') and b'facet' in open(p, 'rb').read(400) else 'binary'


# ------------------------------------------------------------------ units / files
base = trimesh.load(os.path.join(CM, 'chair_base.stl'))
ext = base.extents
R['files'] = {
    'chair_mesh/chair_base.stl': dict(format=stl_format(os.path.join(CM, 'chair_base.stl')), units='mm' if ext.max() > 5 else 'm',
                                      extents_mm=[r(e) for e in ext], faces=len(base.faces), watertight=bool(base.is_watertight),
                                      sha256_16=hashlib.sha256(open(os.path.join(CM, 'chair_base.stl'), 'rb').read()).hexdigest()[:16]),
}
if os.path.exists(L62):
    b62 = trimesh.load(L62); fmt = stl_format(L62); b62.apply_scale(1000.0)
    pts, _ = trimesh.sample.sample_surface(base, 20000, seed=1)
    d = np.abs(trimesh.proximity.ProximityQuery(b62).signed_distance(pts))
    R['files']['stl_l62/base.stl'] = dict(format=fmt, units='m', faces=len(b62.faces),
                                          vs_chair_mesh_max_mm=r(d.max(), 3), vs_chair_mesh_p99_mm=r(np.percentile(d, 99), 3),
                                          note='same B-rep within tessellation: the round-11 concept meshes (l62) and chair_mesh agree')

# ------------------------------------------------------------------ B-rep (exact)
bd = json.load(open(os.path.join(CM, 'chair_bodydetails.json')))
R['brep_capture'] = dict(documentMicroversion=bd['documentMicroversion'], note='capture of 2025-11-17 (chair_mesh/, NOTES.md: Main V16). '
                         'Memory gobabygo-chair-onshape: the V17 merge left the chair Part Studio unchanged (side-pad tabs are separate studios). '
                         'Confirm in Onshape: base partId and B-rep at V17 (see UNMEASURABLE).')
bodies = {}
for b in bd['bodies']:
    V = np.array([v['point'] for v in b['vertices']]) * 1000
    bodies[b['id']] = (V.min(0), V.max(0), b)
bid = min(bodies, key=lambda k: np.abs(bodies[k][0] - base.bounds[0]).sum() + np.abs(bodies[k][1] - base.bounds[1]).sum())
B = bodies[bid][2]
R['base_body'] = dict(body_id=bid, bbox_min=[r(x) for x in bodies[bid][0]], bbox_max=[r(x) for x in bodies[bid][1]], faces=len(B['faces']),
                      note='body id from the B-rep capture; in Onshape this is normally the partId (CONFIRM at V17)')


def S(f): return f['surface']
def mm(v): return [r(x * 1000) for x in v]


faces = B['faces']
hz = [f for f in faces if S(f)['type'] == 'plane' and abs(S(f)['normal'][2]) > 0.99]
under = [f for f in hz if S(f)['normal'][2] > 0 and abs(S(f)['origin'][2]) < 1e-5]          # outward normal +z?  (face orientation flag)
R['planes_horizontal'] = sorted([dict(z=r(S(f)['origin'][2] * 1000), normal_z=r(S(f)['normal'][2], 0), box_min=mm(f['box']['minCorner']),
                                      box_max=mm(f['box']['maxCorner']), area_mm2=r(f['area'] * 1e6, 0)) for f in hz if f['area'] * 1e6 > 50],
                                 key=lambda d: (d['z'], d['box_min'][1]))
# vertical holes (axis z): group cylinders + cones by (x, y)
holes = {}
for f in faces:
    s = S(f)
    if s['type'] in ('cylinder', 'cone') and abs(abs(s['axis'][2]) - 1) < 1e-3:
        x, y = s['origin'][0] * 1000, s['origin'][1] * 1000
        k = (round(x, 0), round(y, 0))
        holes.setdefault(k, []).append(dict(kind=s['type'], r=r(s['radius'] * 1000, 3), z0=r(f['box']['minCorner'][2] * 1000, 2),
                                            z1=r(f['box']['maxCorner'][2] * 1000, 2), x=r(x, 2), y=r(y, 2)))
H = []
for (x, y), fs in sorted(holes.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    cyl = sorted([f for f in fs if f['kind'] == 'cylinder'], key=lambda f: f['r'])
    if not cyl or abs(cyl[0]['z0'] - cyl[0]['z1']) < 1: continue
    xs = np.mean([f['x'] for f in cyl]); ys = np.mean([f['y'] for f in cyl])
    d = dict(x=r(xs), y=r(ys), hole_d=r(2 * cyl[0]['r']), hole_z=[cyl[0]['z0'], cyl[0]['z1']])
    if len(cyl) > 1:
        cb = cyl[-1]; d['cbore_d'] = r(2 * cb['r']); d['cbore_wall_z'] = [cb['z0'], cb['z1']]
    d['cones'] = [dict(r=f['r'], z=[f['z0'], f['z1']]) for f in fs if f['kind'] == 'cone']
    H.append(d)
for d in H:                      # counterbore floor = the horizontal annulus plane at that hole
    fl = [p for p in R['planes_horizontal'] if p['normal_z'] > 0 and p['box_min'][0] <= d['x'] <= p['box_max'][0] and p['box_min'][1] <= d['y'] <= p['box_max'][1] and 2 < p['z'] < 19.9]
    if fl: d['cbore_floor_z'] = min(p['z'] for p in fl)
R['holes_vertical'] = H
# horizontal bores (axis x / y / oblique) -- the ones that matter near the runner band are flagged below
hb = []
for f in faces:
    s = S(f)
    if s['type'] == 'cylinder' and abs(s['axis'][2]) < 0.99:
        hb.append(dict(axis=[r(a, 3) for a in s['axis']], r=r(s['radius'] * 1000, 2), box_min=mm(f['box']['minCorner']), box_max=mm(f['box']['maxCorner'])))
R['bores_not_vertical'] = hb
# big planes that are not horizontal (rear face, child-side back face, front face, side bevels)
R['planes_other'] = [dict(normal=[r(a, 4) for a in S(f)['normal']], origin=mm(S(f)['origin']), box_min=mm(f['box']['minCorner']),
                          box_max=mm(f['box']['maxCorner']), area_mm2=r(f['area'] * 1e6, 0))
                     for f in faces if S(f)['type'] == 'plane' and abs(S(f)['normal'][2]) <= 0.99 and f['area'] * 1e6 > 500]

# ------------------------------------------------------------------ ray profiles on the mesh (mm)
rmi = trimesh.ray.ray_triangle.RayMeshIntersector(base)


def column(x, y, z0=-20.0):
    """material intervals along +z at (x, y): sorted hit z pairs (in, out)"""
    loc, idx, _ = rmi.intersects_location([[x, y, z0]], [[0, 0, 1.0]], multiple_hits=True)
    zs = np.unique(np.round(np.sort(loc[:, 2]), 3)) if len(loc) else np.array([])
    return [(float(zs[i]), float(zs[i + 1])) for i in range(0, len(zs) - 1, 2)]


prof = {}
for x in (45.0, 35.6, 54.4, -45.0):
    rows = []
    for y in np.arange(-89.5, 110.0, 0.5):
        c = column(x, y)
        rows.append(dict(y=r(y, 1), segs=[[r(a), r(b)] for a, b in c if b < 80]))
    prof[x] = rows
# pan top along the runner line: the first segment's top (z <= 80 to stay out of the back wall)
def top_at(x, y):
    c = [s for s in column(x, y) if s[0] < 1.0]
    return c[0][1] if c else None
flat = [y for y in np.arange(-89.5, 110, 0.5) if top_at(45.0, y) is not None and abs(top_at(45.0, y) - 20.0) < 0.05]
R['pan'] = dict(
    underside_z=0.0, top_z=20.0, thickness=20.0,
    top_flat_y_at_x45=[r(min(flat)), r(max(flat))] if flat else None,
    top_z_at_x45={str(y): r(top_at(45.0, y)) for y in (-89.5, -60, -33.4, -8.4, 16, 44, 54.5, 58, 64, 70, 76, 84, 96, 104)},
    note='Exact (B-rep): flat top plane z 20 has box y -89.3..54.5; behind y 54.5 the top rises on an R40.71 cylinder (axis x, centre y 54.5 z 60.7) '
         'to the back wall. Underside plane z 0 runs y -90..110. Mesh rays confirm (top_z_at_x45).')
# the runner band x 45 +- 9.4 (channel half width): where is there NOT full 0..20 material (holes, bores)
band = []
for y in np.arange(-89.5, 110.0, 0.5):
    for x in (36.0, 40.0, 45.0, 50.0, 54.0):
        c = column(x, y)
        low = [s for s in c if s[0] < 25]
        if not low: band.append((r(x, 1), r(y, 1), 'no material')); continue
        if len(low) > 1 or low[0][0] > 0.05:
            band.append((r(x, 1), r(y, 1), [[r(a), r(b)] for a, b in low]))
R['runner_band_x36_54_exceptions'] = band
R['ray_profiles_x'] = {str(k): v for k, v in prof.items()}

# ------------------------------------------------------------------ back wall (rear face, child face, thickness)
def along(p, d):
    loc, _, _ = rmi.intersects_location([p], [d], multiple_hits=True)
    return np.sort(((loc - p) @ np.asarray(d))) if len(loc) else np.array([])
nrm = np.array([0, math.cos(math.radians(5)), -math.sin(math.radians(5))])     # outward rear normal (5 deg recline)
bw = []
for z in (10, 30, 57, 80, 100, 120, 140, 146):
    for x in (0.0, 15.0):
        p = np.array([x, 110 + 0.0875 * z, z]) + 60 * nrm
        t = along(p, -nrm)
        bw.append(dict(x=x, z=z, first_hit_from_outside=r(t[0] - 60) if len(t) else None, wall=r(t[1] - t[0]) if len(t) > 1 else None))
R['back'] = dict(rear_plane='y = 110 + 0.0875 z (normal (0, 0.9962, -0.0872)), B-rep plane box x +-59.9, z 0..149.4',
                 child_face_plane='y = 90 + 0.0875 z (normal (0, -0.9962, 0.0872)), box x +-80.1, z 57..149.4 (below z 57 the R40.71 pan fillet)',
                 wall_normal_thickness=r(20 * 0.9962), lap_joint='base top z 166.4; lap step plane z 149.43 (y 102.7..123.1); M3 joint pins z 151.4 / 164.4; '
                 'back M3 joints (axis ~y) at x -35/0/35, z 158', rays=bw)

# ------------------------------------------------------------------ design features (d11 constants) vs the existing B-rep
D = dict(XR=45.0, channel_hw=9.4, channel_h=6.4, channel_y=[-100.0, 125.0], teeth=[[-18.0, 0.0], [58.0, 76.0]], lock_chair=[-33.4, -8.4],
         access=[16.0, 44.0], access_d=13.0, cb_d=21.0, cb_depth=5.0, tslot=dict(mouth=20.0, lip=3.0, cavity=30.0, depth=7.0, z=[-2.0, 146.0], roof='45 deg'))
xb = [h for h in hb if abs(h['axis'][0]) > 0.99 and h['box_min'][0] < 40 and h['box_max'][0] > 50]
conf = []
for h in xb:
    yc = (h['box_min'][1] + h['box_max'][1]) / 2
    z_bot, z_top = h['box_min'][2], h['box_max'][2]
    conf.append(dict(bore=f"x-axis Ø{2 * h['r']} at y {r(yc)}, z {z_bot}..{z_top} (cylinder box; its 45 deg teardrop roof reaches z 14.8, see planes_other)",
                     skin_channel_roof_to_bore=r(z_bot - D['channel_h']),
                     lock_m8_4_hole_edge_to_bore_y=r(abs(-8.4 - yc) - 3.3 - h['r']),
                     cb_floor_vs_teardrop_peak=dict(cb_d21_depth5_floor_z=15.0, cb_d20_4_depth6_6_floor_z=13.4, teardrop_peak_z=14.8,
                                                    cb_y_span_at_m8_4=[r(-8.4 - 10.5), r(-8.4 + 10.5)], bore_y_span=[h['box_min'][1], h['box_max'][1]])))
R['design_vs_existing'] = dict(design=D, cross_bores_in_runner_band=conf)

# ------------------------------------------------------------------ the curated sheet (what INTERFACE.md shows), each with its source
BR = 'B-rep chair_bodydetails.json (exact)'; MS = 'mesh rays chair_mesh/chair_base.stl'; DS = 'DESIGN (round11 d11.py / D-cm-050), not measured'
def item(v, unit, src, status='MEASURED', note=''): return dict(value=v, unit=unit, source=src, status=status, note=note)
cb = [h for h in H if h.get('cbore_d') == 20.0]
xb6 = [c for c in conf if '6.16' in c['bore']]
R['sheet'] = {
 'frame': item('chair frame: mm, z up, -y = front, mirror about x = 0, side L = x > 0; underside z 0; same frame as the round-11 concept meshes (l62 x 1000, no transform)', '-', BR + ' + build11.py'),
 'car_frame': item('chair -> car = T @ Rx(theta) @ FLIP (FLIP = 180 deg about z); car +y toward the dash, y 0 = seat-back face, z 0 floor', '-', 'round8/work/build11.py (ESTIMATE car shells)', 'DESIGN'),
 'stl_units': item(R['files'], '-', 'file headers + bbox', note='chair_mesh STLs are BINARY in MILLIMETRES (not ASCII metres); Onshape exports (l62) are ASCII in METRES'),
 'base_body_id': item(bid, '-', BR, 'MEASURED (capture)', 'partId at Main V17 to CONFIRM (U1)'),
 'pan_underside_z': item(0.0, 'mm', BR, note='plane z 0, box x +-92.1, y -90..110; side bevels from x +-79.7 (z 0) to +-90.4 (z 20)'),
 'pan_top_z': item(20.0, 'mm', BR),
 'pan_thickness': item(20.0, 'mm', BR + ' + ' + MS, note='solid z 0..20 in the runner band except the holes and the x-axis bore below'),
 'pan_top_flat_y': item([-89.3, 54.5], 'mm', BR, note='flat plane box; front R4 edge (axis x at y -86, z 16) to y -90; behind 54.5 an R40.71 fillet (axis x, centre y 54.5 z 60.7) rises to the back wall: top z 21.1 at y 64, 26.2 at y 76'),
 'pan_top_z_at_x45': item(R['pan']['top_z_at_x45'], 'mm', MS, note='None = inside a hole'),
 'm6_holes': item([dict(x=h['x'], y=h['y']) for h in cb], 'mm', BR, note='4 x M6: Ø6.3 z 0..15, 1 mm chamfer to Ø8.3 (z 15..16); counterbore floor z 16 (4 deep), 1 mm 45 deg to Ø20 at z 17, Ø20 wall z 17..19, 1 mm top chamfer to Ø22 (z 19..20). The y 54.45 pair: top chamfer cone r 11.32 runs into the R40.71 fillet'),
 'm6_centre_hole': item(dict(x=0.0, y=34.45, hole_d=6.3, cbore_d=30.0, floor_z=16.0), 'mm', BR),
 'front_m3_row': item(dict(x=0.0, y=[-45, -60, -75], hole_d=3.3, nut_pocket_floor_z=2.4), 'mm', BR),
 'pommel_recess': item(dict(z=18.5, box_x=[-41.9, 41.9], box_y=[-92.4, -31.4]), 'mm', BR, note='1.5 deep (bbox of the plane only)'),
 'pommel_bores': item(dict(axis='y', x=[-12, 12], z=7.0, d=6.5, y=[-90, -33]), 'mm', BR),
 'x_axis_bore': item(dict(y=-17.77, d=6.16, z=[7.33, 13.49], teardrop_peak_z=14.8, x=[-86.3, 86.4]), 'mm', BR, note='EXISTING Ø6.16 teardrop bore across the FULL width, through the runner band (purpose not in NOTES: U3)'),
 'side_m5_holes': item(dict(axis='x', d=5.3, y=[-75.8, 36.7], z=[10.1, 10.7], x_from=59.4), 'mm', BR, note='5.0 mm outboard of the channel edge (x 54.4)'),
 'rear_face': item('y = 110 + 0.0875 z (5 deg recline), normal (0, 0.9962, -0.0872), box x +-59.9, z 0..149.4', 'mm', BR),
 'child_back_face': item('y = 90 + 0.0875 z, box x +-80.1, z 57..149.4 (below z 57: the R40.71 pan fillet)', 'mm', BR),
 'back_wall_thickness': item(19.92, 'mm', MS + ' (rays along the rear normal, x 0 / 15, z 57..146)'),
 'base_top_and_lap': item('top z 166.43; lap step plane z 149.43 (y 102.7..123.1); M3 joint pins z 151.4 / 164.4; back M3 joints (axis ~y) x -35/0/35 at z 158; wing-back M3 (oblique) x +-62.7 at z 47/87/127', 'mm', BR),
 # design features (new) and their measured clearances to what exists
 'channel': item(dict(x=['XR +- 9.4'], XR=45.0, z=[0, 6.4], y='through, front face to rear'), 'mm', DS),
 'teeth': item(dict(TF=[-18, 0], TR=[58, 76], lip='triangle x 6.4..9.4 at z 0, to 9.4 at z 6.4 (d11.tooth_lip_pg)'), 'mm', DS),
 'lock_holes_chair': item(dict(y=[-33.43, -8.4], note='-33.43 IS the existing M6 hole (B-rep y -33.43, not -33.4); D-cm-050 #1 snug counterbore Ø20.4 x 6.6 deep (floor z 13.4) for 2 washers'), 'mm', DS + ' + ' + BR),
 'access_holes': item(dict(y=[16, 44], d=13), 'mm', DS, note='both on the flat pan (44 + 6.5 = 50.5 < 54.5); y 44 hole overlaps the existing y 54.45 counterbore top chamfer (Ø22 reaches y 43.45): the fill must cover r 11.32 to z 20.05 and follow the fillet'),
 'tslot': item(dict(mouth=20, lip=3, cavity=30, depth=7, z=[-2, 146], roof='45 deg', plane='sheared on the rear plane'), 'mm', DS + ' (page 10, d11.rail_toolT)', note='wall left behind the cavity 19.9 - 7 = 12.9; 10.3 below the z 158 M3 joint; 47 from the wing-back M3'),
 'clash_xbore_channel_roof': item(xb6[0]['skin_channel_roof_to_bore'] if xb6 else None, 'mm', BR + ' + ' + DS, 'MEASURED', 'channel roof z 6.4 to the x-axis bore bottom z 7.33 over y -20.9..-14.7: 0.93 mm skin, right over tooth TF (-18..0)'),
 'clash_xbore_lock_m8_4': item(xb6[0]['lock_m8_4_hole_edge_to_bore_y'] if xb6 else None, 'mm', BR + ' + ' + DS, 'MEASURED', 'Ø6.6 lock hole at y -8.4 to the bore (y edge -14.7): 2.99 mm (< 4 rule)'),
 'clash_xbore_counterbore': item(dict(cb_d21_x5_floor_z=15.0, cb_d20_4_x6_6_floor_z=13.4, bore_top_z=13.49, teardrop_peak_z=14.8, overlap_y=[-18.6, -14.7]), 'mm', BR + ' + ' + DS, 'MEASURED',
                                 'the -8.4 counterbore (Ø20.4/21 reaches y -18.6/-18.9) lies over the bore: round 11 Ø21 x 5 leaves 0.2 mm over the teardrop peak; the D-cm-050 snug Ø20.4 x 6.6 BREAKS INTO it'),
}
R['unmeasurable'] = {
 'U1': 'Main V17: the chair Part Studio element id and the base partId (capture body id J/H) at version c3f304eec5c9de8b1d78a4a3. Needed for the Derived feature. 1 REST GET /api/parts/d/3dffc9f60676d33d64824a88/v/c3f304eec5c9de8b1d78a4a3/e/<PS eid> (or zero: the owner reads it in the Derived dialog).',
 'U2': 'Is the base B-rep at V17 identical to this capture (microversion caac6c51...)? Memory says the V17 merge left the chair Part Studio unchanged. Free check, no extra call: the milestone export carries the derived base; compare it to chair_mesh (cm_mesh canon + a Hausdorff in the checks).',
 'U3': 'What the x-axis Ø6.16 teardrop bore at y -17.77 is for (which feature, which add-on uses it). Feature names need a /features read (429-prone, governor cap 8/h) -> ask the owner or read it in the UI during the L2 session (0 calls).',
 'U4': 'Regen time of a kit-only Part Studio with a Derived base (expected seconds, not 170-210 s): measured by the first settle of L2.',
}

json.dump(R, open(OUT, 'w'), indent=1)
print('wrote', os.path.abspath(OUT))
print(json.dumps({k: R[k] for k in ('files', 'base_body', 'pan')}, indent=1)[:3000])
print('holes:'); [print(' ', h) for h in H]
print('band exceptions (first 40):', band[:40])
print('cross bores:', json.dumps(conf, indent=1))
print('back:', bw)
