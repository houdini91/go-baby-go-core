# lane 11: captive-button kinematics on the exported STLs (left side): (1) static clash of button / arm / shaft / sleeve vs carrier
# and each other; (2) the arm swept along +x (its insertion path with the button) vs the carrier; (3) the button pushed to full
# press (-x 3.5) with the arm turned 30 deg to vertical about the shaft axis, and the lug turned 1.5 deg past rest, vs the carrier.
import sys, numpy as np, trimesh, manifold3d as mf
sys.path.insert(0, 'l9'); import sframe
S = (sys.argv[1] if len(sys.argv) > 1 else 'stl') + '/'
def M(n):
    m = trimesh.load(S + n, force='mesh'); m.apply_scale(1000.)
    return mf.Manifold(mesh=mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
car = M('GBG-SP-AR-L-L-LO-r5c carrier.stl'); bt = M('GBG-SP-BT-r5c button.stl'); arm = M('GBG-SP-RA-r5c release arm.stl')
sh = M('GBG-SP-RD-r5c release shaft.stl'); sl = M('GBG-SP-TS-r5c tell sleeve (orange).stl')
v = lambda a: (a).volume()
print('static: button^car %.3f arm^car %.3f shaft^car %.3f sleeve^car %.3f button^arm %.3f arm^shaft %.3f button^sleeve %.3f' % (
    v(bt ^ car), v(arm ^ car), v(sh ^ car), v(sl ^ car), v(bt ^ arm), v(arm ^ sh), v(bt ^ sl)))
print('insertion (arm + button along +x):', ' '.join('%.1f:%.2f/%.2f' % (s, v(arm.translate([s, 0, 0]) ^ car), v(bt.translate([s, 0, 0]) ^ car)) for s in np.arange(0.5, 8.01, 0.5)))
# shaft axis (world): through the S point (6.7, tArm, 237.5) along t' (sheared kit: use QS at two t')
tArm = -25.35980178042135
a0 = sframe.QS(6.7, tArm - 5, 237.5); a1 = sframe.QS(6.7, tArm + 5, 237.5); ax = (a1 - a0) / np.linalg.norm(a1 - a0)
def rot(m, deg):
    c, s_ = np.cos(np.radians(deg)), np.sin(np.radians(deg)); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    Rm = np.eye(3) + s_ * K + (1 - c) * K @ K; t = a0 - Rm @ a0
    return m.transform([[Rm[0, 0], Rm[0, 1], Rm[0, 2], t[0]], [Rm[1, 0], Rm[1, 1], Rm[1, 2], t[1]], [Rm[2, 0], Rm[2, 1], Rm[2, 2], t[2]]])
# sign: pressing turns the tip toward -d'; find the sign that moves the tip's x down
tipc = np.array(arm.bounding_box()).reshape(2, 3).mean(0)
for sg in (1, -1):
    r = rot(arm, sg * 10); 
    if np.array(r.bounding_box()).reshape(2, 3)[0, 0] < np.array(arm.bounding_box()).reshape(2, 3)[0, 0] or True: pass
def press(f):
    return bt.translate([-3.5 * f, 0, 0])
for sg in (1, -1):
    r = rot(arm, sg * 30); bb0 = np.array(arm.bounding_box()); bb1 = np.array(r.bounding_box())
    print('turn sign %+d: arm x max %.2f -> %.2f' % (sg, bb0[3], bb1[3]))
sgn = 1 if np.array(rot(arm, 30).bounding_box())[3] < np.array(arm.bounding_box())[3] else -1
for f in (0.25, 0.5, 0.75, 1.0):
    r = rot(arm, sgn * 30 * f); b = press(f)
    print('press %3.0f%%: arm^car %.3f button^car %.3f arm^button %.3f' % (f * 100, v(r ^ car), v(b ^ car), v(r ^ b)))
r = rot(arm, -sgn * 1.5); print('past rest 1.5 deg: arm^car %.3f (lug on the stop wall expected ~0)' % v(r ^ car))
r = rot(arm, -sgn * 3.0); print('past rest 3.0 deg: arm^car %.3f (> 0 = the stop wall stops it)' % v(r ^ car))
