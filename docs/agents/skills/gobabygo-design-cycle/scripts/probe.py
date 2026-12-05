#!/usr/bin/env python3
"""Finger probes on real meshes: (1) the space a returning part closes into, (2) kit-off finger traps.

mode close (generalises cad/l33/pinch_probe.py, the reviews2 probe): the moving part is displaced by --u along --dir (e.g. a
  button pressed to its stop). Count the 5.5 mm probe centres (clearance >= 2.75 to every surface) that sit in the space the part
  returns into (its resting volume). Rule PROBE-CLOSE: 0 centres. Control: --u 0 must give 0 centres AND the displaced run is
  the real one; report both. (Lane 33 ran its NC on the ps1d export: U 8.9 -> 6642 centres, a known FAIL.)
mode trap (kit off): a 5.5 finger reaches the union of 5.5 balls that fit; a 12 finger reaches the union of 12 balls that fit.
  A 5.5-12 opening = grid points where a 5.5 finger's CENTRE fits and no fitting 12 finger covers the point (corners of a
  wide bore drop out: the 12 ball covers them; a slot between two teeth stays). Both fingers must be able to GET there from
  the mouth = the box face at the lowest --into coordinate (flood fill). Depth = each region's extent along --into.
  Rule TRAP-KITOFF: the deepest region < 10 mm. Control: the same grid with a 7.5 mm-wide, 20 tall, 40 mm-long slot cut into
  the first fixed part, its mouth at --ctl-at (frame coords, slot axis = --into): it must FAIL. Put the box's low --into face
  in the open air in front of the mouth: that face is where fingers come from.
All distances are true mm in world coordinates; the grid box is given in frame coordinates.

usage: python probe.py close <stl dir> --moving STEM[@L] --fixed STEM,... --dir a,b,c --u 8.9 --box lo:hi --step sd,st,sz [--frame r5c_S]
       python probe.py trap  <stl dir> --fixed STEM,... --box lo:hi --step s [--into 0,1,0] [--ctl-at d,t,z] [--frame r5c_S]
"""
import os, sys, argparse
import numpy as np, trimesh
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbg.common import part, frame, Report, vec3, man, from_man, box_man


def grid(F, lo, hi, step):
    ax = [np.arange(lo[i], hi[i], step[i]) for i in range(3)]
    G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3)
    Fi = np.linalg.inv(F)
    return trimesh.transform_points(G, Fi), G, [len(a) for a in ax]


def contains(m, P):
    return np.concatenate([m.contains(P[i:i + 4000]) for i in range(0, len(P), 4000)]) if len(P) else np.zeros(0, bool)


def fast_inside(m, P, pitch):
    """inside test for many points: crop the mesh to the points' bbox (+8 mm), voxel-fill it at `pitch`, look the points up.
    mesh.contains on ~10^5-10^6 points took > 14 CPU-min per run. Only points with clearance >= 2.75 are tested, so a
    voxel-rounding error (< pitch) can't flip one."""
    if not len(P): return np.zeros(0, bool)
    lo, hi = P.min(0) - 8, P.max(0) + 8
    try:
        c = from_man(man(m) ^ box_man(lo, hi))
        if len(c.faces) == 0: return np.zeros(len(P), bool)
        return np.asarray(c.voxelized(pitch).fill().is_filled(P), bool)
    except Exception as e:
        print('fast_inside fallback:', e); return contains(m, P)


def column_inside(m, G, shape):
    """inside test for a whole regular grid: one ray per grid column (the grid's last axis), hit parity along it.
    ~4k rays instead of 10^5-10^6 point-in-mesh tests (those took > 14 CPU-min). Needs a closed mesh, as contains() does."""
    from trimesh.ray.ray_triangle import RayMeshIntersector
    Gc = G.reshape(shape[0] * shape[1], shape[2], 3)
    d = Gc[0, -1] - Gc[0, 0]; d /= np.linalg.norm(d)
    O = Gc[:, 0] - 1000.0 * d
    loc, ri, _ = RayMeshIntersector(m).intersects_location(O, np.tile(d, (len(O), 1)), multiple_hits=True)
    sh = (loc - O[ri]) @ d
    sp = (Gc - O[:, None, :]) @ d                       # param of every grid point along its column
    out = np.zeros(Gc.shape[:2], bool)
    order = np.argsort(ri, kind='stable'); ri, sh = ri[order], sh[order]
    starts = np.searchsorted(ri, np.arange(len(O))); ends = np.searchsorted(ri, np.arange(len(O)), side='right')
    for c in np.nonzero(ends > starts)[0]:
        h = np.sort(sh[starts[c]:ends[c]])
        out[c] = (np.searchsorted(h, sp[c]) % 2) == 1
    return out.ravel()


def close_mode(a, F):
    _, b0 = part(a.dir, a.moving); fixed = [part(a.dir, s)[1] for s in a.fixed.split(',')]
    d = (np.linalg.inv(F)[:3, :3] @ vec3(a.dir_)); d /= np.linalg.norm(d)
    lo, hi = (vec3(x) for x in a.box.split(':')); step = vec3(a.step)
    G, Gf, _ = grid(F, lo, hi, step)
    rest = trimesh.sample.sample_surface_even(b0, 60000, seed=2)[0]
    def run(U):
        b = b0.copy(); b.apply_translation(-U * d)
        pts = np.vstack([trimesh.sample.sample_surface_even(m, 300000, seed=1)[0] for m in fixed] + [trimesh.sample.sample_surface_even(b, 60000, seed=1)[0]])
        cl, _ = cKDTree(pts).query(G); ok = cl >= 2.75
        swept = cKDTree(rest).query(G)[0] < 0.3
        c2 = np.where(ok & ~swept)[0]; swept[c2[contains(b0, G[c2])]] = True
        hit = ok & swept; idx = np.where(hit)[0]
        bad = np.zeros(len(idx), bool)
        for m in fixed + [b]: bad |= contains(m, G[idx])
        hit[idx[bad]] = False
        return int(ok.sum()), int(hit.sum()), Gf[hit]
    nf, nh, H = run(a.u)
    print(f'U {a.u}: probe-5.5 centres free {nf}, of which in the space the part returns into: {nh}')
    if nh: print('   frame', np.round(H.min(0), 1), '..', np.round(H.max(0), 1))
    rep = Report('probe close', a.concept)
    rep.add('PROBE-CLOSE', nh, f'U {a.u} along {a.dir_}')
    _, n0, _ = run(0.0)
    rep.info['u0_hits'] = n0
    print(f'U 0 (part at rest): {n0} centres (must be 0: the resting part fills its own space)')
    if n0 != 0:
        rep.control('U 0 gives 0 centres', 'NOT 0', f'{n0} centres: the swept-volume test is leaking', expect='0')
    else:
        rep.control('U 0 gives 0 centres', '0', 'sanity: the resting part fills its own space', expect='0')
    rep.finish()


def trap_mode(a, F):
    fixed = [part(a.dir, s)[1] for s in a.fixed.split(',')]
    lo, hi = (vec3(x) for x in a.box.split(':')); s = float(a.step); into = vec3(a.into); into /= np.linalg.norm(into)
    G, Gf, shape = grid(F, lo, hi, (s, s, s))

    def measure(meshes):
        pts = np.vstack([trimesh.sample.sample_surface_even(m, 400000, seed=1)[0] for m in meshes])
        cl, _ = cKDTree(pts).query(G)
        inside = np.zeros(len(G), bool)
        cand = np.where(cl >= 2.75)[0]
        for m in meshes: inside |= column_inside(m, G, shape)
        c5 = (cl >= 2.75) & ~inside; c12 = (cl >= 6.0) & ~inside
        # reachability: a finger only counts where it can GET from the mouth (the box face at the lowest --into coordinate).
        # Without this, a 12 ball that merely fits in a chamber behind two teeth hides the 7.7 gap in front of it.
        from scipy import ndimage
        pr = Gf @ into; entry = pr <= pr.min() + s + 1e-6
        def reachable(C):
            lab, _ = ndimage.label(C.reshape(shape), structure=np.ones((3, 3, 3)))
            lab = lab.ravel(); keep = np.unique(lab[entry & C]); keep = keep[keep > 0]
            return np.isin(lab, keep)
        c5, c12 = reachable(c5), reachable(c12)
        reach = lambda C, r: (cKDTree(G[C]).query(G, distance_upper_bound=r + 1e-6)[0] <= r) if C.any() else np.zeros(len(G), bool)
        big = reach(c12, 6.0)
        # where the CENTRE of a 5.5 finger can be, and no fitting 12 finger covers it: a 5.5-12 opening. Corners of a wide bore
        # drop out (the 12 ball covers the corner centres); a 7.7 slot between teeth does not. Depth = extent along --into.
        small = c5 & ~big
        from scipy import ndimage
        lab, nl = ndimage.label(small.reshape(shape))
        lab = lab.ravel(); best = (0.0, None)
        for k in range(1, nl + 1):
            sel = lab == k; P = Gf[sel]
            dep = float((P @ into).max() - (P @ into).min()) if len(P) > 1 else 0.0
            if dep > best[0]:
                best = (dep, (np.round(P.min(0), 1).tolist(), np.round(P.max(0), 1).tolist(), int(sel.sum()), round(dep, 1)))
        return nl, best
    nl, (dep, where) = measure(fixed)
    print(f'kit-off: {nl} regions only a 5.5 finger reaches; deepest along --into: {dep:.1f} mm' + (f' at frame {where[0]}..{where[1]} ({where[2]} cells, extent along {a.into}: {where[3]})' if where else ''))
    rep = Report('probe trap', a.concept)
    rep.add('TRAP-KITOFF', round(dep, 1), f'{nl} regions' + (f'; deepest at {where[0]}..{where[1]}' if where else ''))
    if a.ctl_at:
        c = vec3(a.ctl_at); Fi = np.linalg.inv(F)
        # a 7.5 wide x 20 tall x 40 long slot, its mouth at ctl_at, axis = into (built in frame coords, mapped to world)
        perp = np.cross(into, [0, 0, 1.0]); perp = perp / np.linalg.norm(perp) if np.linalg.norm(perp) > 1e-6 else np.array([1.0, 0, 0])
        A = np.c_[perp, np.cross(into, perp), into]; T = np.eye(4); T[:3, :3] = A; T[:3, 3] = c
        slot = trimesh.creation.box(extents=[7.5, 20.0, 40.0]); slot.apply_translation([0, 0, 20.0]); slot.apply_transform(T); slot.apply_transform(Fi)
        cut = from_man(man(fixed[0]) - man(slot))
        nl2, (dep2, _) = measure([cut] + fixed[1:])
        rep.control(f'7.5 x 40 slot cut at {a.ctl_at}', 'FAIL' if dep2 >= 10.0 else 'PASS', f'deepest {dep2:.1f} mm')
    rep.finish()


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['close', 'trap']); ap.add_argument('dir')
    ap.add_argument('--moving'); ap.add_argument('--fixed', required=True); ap.add_argument('--dir', dest='dir_', default='1,0,0')
    ap.add_argument('--u', type=float, default=0.0); ap.add_argument('--box', required=True); ap.add_argument('--step', default='0.5')
    ap.add_argument('--into', default='0,1,0'); ap.add_argument('--ctl-at'); ap.add_argument('--frame', default='world'); ap.add_argument('--concept', default='')
    a = ap.parse_args(); F = frame(a.frame)
    (close_mode if a.mode == 'close' else trap_mode)(a, F)
