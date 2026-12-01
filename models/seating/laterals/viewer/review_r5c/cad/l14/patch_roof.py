# lane 14, F2b: the socket's teardrop roof flanks at 45 deg in the WORLD (the wing prints upright): the S-frame section is
# sheared by the blade's lean (d' += LD z), which turned the symmetric 45 deg flanks into 43.4 (child side) / 46.7 deg.
# The S-frame flank slopes are now 1 / (1 - LD) (child side) and 1 / (1 + LD), each tangent to the arch; the apex moves
# -0.04 a in d' and stays at a sqrt2 (+0.005 a); the ridge round R ROOF_RR is fitted to the two flanks.
# usage: python3 l14/patch_roof.py <in.fs> <out.fs>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
a = s.index('// teardrop roof section at t\': pentagon above the stadium centre')
b = s.index('// largest angle (deg) between the two faces\' normals along an edge')
new = '''// teardrop roof section at t': pentagon above the stadium centre zc = top - a; f scales its top (1 = full roof, apex ~ a*sqrt2).
// lane 14 (F2b): the flanks print at 45 deg in the WORLD: the section is sheared by the lean (d' += LD z) afterwards, so the
// S-frame slopes are mL = 1 / (1 - LD) on the child side (-d') and mR = 1 / (1 + LD) on the parent side, each tangent to the arch.
function roofSection(context is Context, id is Id, t is number, e is array, a is number, f is number) returns Query
{
    const zc = e[1] - a;
    const mL = 1 / (1 - LD);  const mR = 1 / (1 + LD);
    const xL = -a * mL / sqrt(1 + mL * mL);  const yL0 = a / sqrt(1 + mL * mL);      // tangent points on the arch
    const xR = a * mR / sqrt(1 + mR * mR);  const yR0 = a / sqrt(1 + mR * mR);
    const xA = (yR0 - yL0 + mR * xR + mL * xL) / (mL + mR);  const yA0 = yL0 + mL * (xA - xL);
    const yb = a * sqrt(0.5) * 0.5;
    const yL = yb + f * (yL0 - yb);  const yR = yb + f * (yR0 - yb);  const ya = yb + f * (yA0 - yb);
    // ridge rounded R ROOF_RR in the section (D1; a sharp ridge that dies into the ramp cannot be filleted afterwards)
    const uL = normalize(vector(xL - xA, yL - ya));  const uR = normalize(vector(xR - xA, yR - ya));
    const beta = acos(dot(uL, uR)) / 2;
    const Lt = ROOF_RR / tan(beta);
    const tR = vector(xA, ya) + uR * Lt;  const tL = vector(xA, ya) + uL * Lt;
    const bis = normalize(uL + uR);
    const cc = vector(xA, ya) + bis * (ROOF_RR / sin(beta));
    const md = cc - bis * ROOF_RR;
    const sk = newSketchOnPlane(context, id, { "sketchPlane" : plane(Q(XDC, t, zc) * millimeter, -dirT(), dirD()) });
    skLineSegment(sk, "a", { "start" : vector(xL, yb) * millimeter, "end" : vector(xR, yb) * millimeter });
    skLineSegment(sk, "b", { "start" : vector(xR, yb) * millimeter, "end" : vector(xR, yR) * millimeter });
    skLineSegment(sk, "c", { "start" : vector(xR, yR) * millimeter, "end" : tR * millimeter });
    skArc(sk, "ap", { "start" : tR * millimeter, "mid" : md * millimeter, "end" : tL * millimeter });
    skLineSegment(sk, "d", { "start" : tL * millimeter, "end" : vector(xL, yL) * millimeter });
    skLineSegment(sk, "e", { "start" : vector(xL, yL) * millimeter, "end" : vector(xL, yb) * millimeter });
    skSolve(sk);
    return qSketchRegion(id);
}
'''
s = s[:a] + new + s[b:]
# the child-side tooth's 45 deg underside: same lean correction (dir +1: S slope 1 / (1 - LD) -> 45 deg in the world; the
# parent-side tooth (dir -1) prints at 46.7 deg as it is). The tip corner stays; the root on the wall moves down <= 0.4.
old = '''    const pts = [[wall - dir * 3.0, z1], [wall + dir * p, z1], [wall + dir * p, z0 + p], [wall - dir * 3.0, z0 - 3.0]];'''
assert s.count(old) == 1
s = s.replace(old, '''    const mu = dir > 0 ? 1 / (1 - LD) : 1.0;                     // lane 14 (F2b): underside 45 deg in the WORLD after the lean (child side)
    const pts = [[wall - dir * 3.0, z1], [wall + dir * p, z1], [wall + dir * p, z0 + p], [wall - dir * 3.0, z0 + p - mu * (p + 3.0)]];''')
open(dst, 'w').write(s)
