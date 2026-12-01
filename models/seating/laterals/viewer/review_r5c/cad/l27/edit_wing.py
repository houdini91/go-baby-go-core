# lane 27: wing-side FS edits (turn mechanism out, E8 bolt pocket + bulge growth in). Run once on the git FS.
import re, sys
import os; P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'featurescript', 'gbg_sidepad_r5c.fs')
s = open(P).read()
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit(f'expected {cnt} x, found {n}: {old[:90]!r}')
    s = s.replace(old, new)
def cut_between(a, b, keep_b=True, new=''):
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + new + (s[j:] if keep_b else s[j + len(b):])
# 1 constants: teeth / bosses / catch / D1 control -> bolt + pocket + growth
cut_between('const BOSS = [', 'const BULGE = 13.5;', new=
"""// ---- lane 27 (Concept A E8, lanes 20-26): straight push, ONE bolt square to the socket's parent wall into a pocket in the grown
// parent-side bulge. S frame, latched: bolt t' BOLT[0..1], d' BOLT[2..3] (8.0 past the wall d' 19.85), z BOLT[4..5].
const BOLT = [-2.0, 8.8, 12.9, 27.85, 230.5, 257.5];
const POCKET = [0.2, 0.5, 0.35, 0.25];                           // pocket clearance: front t', rear t', tip d', z (l22/pocket_all.py)
const GROW_P = 2.82;  const GROW_T = [-3.2, 10.3];  const GROW_Z = [229.25, 258.75];  const GROW_F = [10.0, 12.0, 12.0];  const GROW_D = [20.3, 3.0];   // lane 22 bulge growth over the pocket: plateau + C2 quintic fades (front / rear / z); parent wall only (weight 0 at d' <= 20.3, 1 at 23.3)
""")
rep('const BULGE_ST = [199.0, 202.0, 206.0, 210.0, 214.0, 220.0, 230.0, 240.0, 255.0, 270.0, 285.0,',
    'const BULGE_ST = [199.0, 202.0, 206.0, 210.0, 214.0, 220.0, 225.0, 229.25, 240.0, 248.0, 258.75, 264.0, 270.0, 285.0,')
# 2 header comment
rep("//   4 TEETH + BOSSES added back as solids (45 deg undersides, R1.5 edges); CATCH NOTCH in the floor.",
    "//   4 BOLT POCKET (lane 27) in the parent wall, in the bulge grown locally by GROW_P (lane 22).")
# 3 bulge growth in the profile
rep("""        const e = B * bulgeW(clean[i][0], clean[i][1]);
        off = append(off,""", """        const e0 = B * bulgeW(clean[i][0], clean[i][1]);
        const e = e0 + growG(clean[i][1], z) * min(1, max(0, (clean[i][0] + e0 - GROW_D[0]) / GROW_D[1]));
        off = append(off,""")
rep("function bulgeW(d is number, t is number) returns number { return ss5((d - 3.0) / 5.0) * ss5((36.0 - t) / 20.0); }",
    """function bulgeW(d is number, t is number) returns number { return ss5((d - 3.0) / 5.0) * ss5((36.0 - t) / 20.0); }
// lane 27: the lane-22 growth over the bolt pocket (l22/bulge_grow.py): GROW_P on the plateau, C2 quintic fades
function fade1(x is number, a is number, b is number, fa is number, fb is number) returns number { return x < a ? ss5(1 - (a - x) / fa) : (x > b ? ss5(1 - (x - b) / fb) : 1.0); }
function growG(t is number, z is number) returns number { return GROW_P * fade1(t, GROW_T[0], GROW_T[1], GROW_F[0], GROW_F[1]) * fade1(z, GROW_Z[0], GROW_Z[1], GROW_F[2], GROW_F[2]); }""")
# 4 teeth / bosses / inserts bodies out
cut_between("// side tooth (UNSHEARED) on the wall at d' = wall", "// ray hit (first) from the S point")
# 5 wingX: notch + inserts -> bolt pocket
cut_between("    // catch notch in the floor (seated pose), 0.2 per side", "    // the old cheek (clamp flap", new=
"""    // lane 27: bolt pocket in the parent wall (from inside the socket wall to the bolt tip + clearance)
    const pocket = sBox(context, id + "bpk", XD[1] + XCLR - 1.0, BOLT[3] + POCKET[2], BOLT[0] - POCKET[0], BOLT[1] + POCKET[1], BOLT[4] - POCKET[3], BOLT[5] + POCKET[3]);
""")
rep('return { "bulge" : solids(context, id + "bl"), "socket" : tool, "notch" : notch, "inserts" : ins, "cheek" : cheek };',
    'return { "bulge" : solids(context, id + "bl"), "socket" : tool, "pocket" : pocket, "cheek" : cheek };')
rep('opTransform(context, sid + "tm", { "bodies" : qUnion([t.bulge, t.socket, t.notch, t.inserts, t.cheek]), "transform" : mirX() });',
    'opTransform(context, sid + "tm", { "bodies" : qUnion([t.bulge, t.socket, t.pocket, t.cheek]), "transform" : mirX() });')
rep('name(context, t.inserts, "DEBUG inserts");  name(context, t.notch, "DEBUG notch");', 'name(context, t.pocket, "DEBUG bolt pocket");')
rep("""                           ["socket", t.socket, BooleanOperationType.SUBTRACTION], ["catch notch", t.notch, BooleanOperationType.SUBTRACTION],
                           ["teeth + bosses", t.inserts, BooleanOperationType.UNION]];""",
    """                           ["socket", t.socket, BooleanOperationType.SUBTRACTION], ["bolt pocket", t.pocket, BooleanOperationType.SUBTRACTION]];""")
rep("const nSteps = definition.stop == XStop.BULGE ? 1 : (definition.stop == XStop.SOCKET ? 2 : (definition.stop == XStop.NOTCH ? 3 : size(steps)));",
    "const nSteps = definition.stop == XStop.BULGE ? 1 : (definition.stop == XStop.SOCKET ? 2 : size(steps));")
rep('annotation { "Name" : "Debug: stop after the notch" } NOTCH, ', '')
# 6 check helpers
cut_between("    const side = q[0] < 6 || q[0] > 16;\n    if (side && q[1] > 0.5", "function socketWalls(", new=
"""    // lane 27: the bolt pocket (its mouth edges on the parent wall)
    return q[0] > XD[1] && q[1] > BOLT[0] - POCKET[0] - 1.0 && q[1] < BOLT[1] + POCKET[1] + 1.0 && q[2] > BOLT[4] - 1.5 && q[2] < BOLT[5] + 1.5;
}
""")
rep("""            else if (side && q[1] > 0 && q[1] < 10.5 && q[2] > 275 && q[2] < 291) k = "teeth";
            else if (side && (q[1] - BOSS[0]) * (q[1] - BOSS[0]) + (q[2] - BOSS[1]) * (q[2] - BOSS[1]) < 25) k = "bosses";
            else if (q[2] < XZ[0] + 3.5 && q[0] > CATCH[0] - 1 && q[0] < CATCH[1] + 1 && q[1] > CATCH[2] - 1 && q[1] < CATCH[3] + 1) k = "catch notch";""",
    """            else if (q[0] > XD[1] && q[1] > BOLT[0] - 1.5 && q[1] < BOLT[1] + 1.5 && q[2] > BOLT[4] - 1.5 && q[2] < BOLT[5] + 1.5) k = "bolt pocket";""")
cut_between("    const cz = XZ[0] - XCLR - 1.5;\n", "    return out;\n}\n// W2 report", new="")
cut_between("function d1Todo(", "function sharpAudit(")
s = s.replace("d1Todo(context, sh.edges, s)", "sh.edges")
open(P, 'w').write(s)
print('ok')
