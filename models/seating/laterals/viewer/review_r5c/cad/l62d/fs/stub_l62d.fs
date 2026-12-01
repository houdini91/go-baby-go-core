// ---- l62d stub (from l59/fs/stub_c2.fs): + the rib-end scan + the wing-lite wall check. l59b stub: the l56d/l57 collar chain (l57/fs/stub_a.fs stubCarrier, unchanged) + latchX C2 + in-feature checks ----
// The carrier's collar chain of buildCarrierX up to collar round 2 (before the latch): plug (no K cuts / pins / bands), collar loft
// (+ the l56d nose cut), arm, union, arm root round, rear seam prism + x skin trim, plug union, skin cut, collar round, seam round,
// neck-cut round, round 2. Then: every convex edge >= 10 deg left in the collar box (= the D1 re-check, latch not built), the
// low-R list, the top profile (rays down at d' 8.3 / 0 / 20, t' -40..-14) and the world x max. mode "old" = the l53/l54 collar
// (COL_OUT top 333.6, blend stations from t' -37 / -35): the negative control (l54 t_fin A: the LO cap edge takes no round).
export const O_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 306.7, 2.0], [8.3, 333.6, 3.0], [-7.05, 328.8, 3.0]];
export function oHold() returns array
{
    var k = [];
    for (var j = 0; j < size(O_OUT); j += 1) { const p = O_OUT[j];  k = append(k, (j == 0 || j == size(O_OUT) - 1) ? [COL_D3B[0] + COL_D3B[1] * p[1] + COL_D3B_IN, p[1], p[2]] : p); }
    return k;
}
export function oStations(zs is number) returns array
{
    const t0 = zs < 0 ? -35.0 : -37.0;
    var cs = [];
    for (var b in [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]]) if (b[0] >= t0 - 0.01)
    {
        var k = [];  for (var p in oHold()) k = append(k, [5.0 + (p[0] - 5.0) * b[1], 245.0 + (p[1] - 245.0) * b[1], max(1.5, p[2] * b[1])]);
        cs = append(cs, { "t" : b[0], "cs" : k });
    }
    for (var t in COL_HOLD_TS) cs = append(cs, { "t" : t, "cs" : oHold() });
    for (var t in COL_OUT_T) cs = append(cs, { "t" : t, "cs" : O_OUT });
    return cs;
}
export function sEdges(context is Context, es is array, n is number) returns string
{
    var s = "";  var k = 0;
    for (var e in es)
    {
        k += 1;  if (k > n) break;
        var q = [0, 0, 0];  var a = -1;  var l = 0;
        try silent { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);  a = edgeDihedral(context, e);  l = evLength(context, { "entities" : e }) / millimeter; }
        s = s ~ "(" ~ r1(q[0]) ~ " " ~ r1(q[1]) ~ " " ~ r1(q[2]) ~ " L" ~ r1(l) ~ " " ~ round(a) ~ "d)";
    }
    return s;
}
export function topZ(context is Context, body is Query, d is number, t is number) returns number
{
    const o = QS(d, t, 360.0);  const u = normalize(QS(d, t, 200.0) - o);
    var zt = -1;
    try silent { for (var h in evRaycast(context, { "entities" : body, "ray" : line(o * millimeter, u), "closest" : false })) zt = max(zt, h.intersection[2] / millimeter); }
    return zt;
}
// l56d CAD run 2: re-resolve the carrier after each round stage (run 2: evBox3d(body) CANNOT_COMPUTE_BBOX = stale query; a stale
// body also makes convexInK return 0 edges, i.e. a FALSE "LEFT 0")
export function carrierAt(context is Context, id is Id) returns Query
{
    return one(context, qContainsPoint(qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter), "carrier after rounds");
}
export function stubCarrier(context is Context, id is Id, zs is number, drop is number, mode is string) returns string
{
    const zp = C - zs * drop;
    const plug = plugBody(context, id + "plug", PLUG_T0, 0.0, false);
    opTransform(context, id + "pks", { "bodies" : plug, "transform" : shearS() });
    if (mode == "old") colLoft(context, id + "col", oStations(zs));
    else
    {
        colLoft(context, id + "col", colStations(zs));
        opBoolean(context, id + "ncx", { "tools" : colNoseCutter(context, id + "ncut", zs), "targets" : solids(context, id + "col"), "operationType" : BooleanOperationType.SUBTRACTION });
        if (size(evaluateQuery(context, solids(context, id + "col"))) != 1) throw regenError("nose cut: " ~ size(evaluateQuery(context, solids(context, id + "col"))) ~ " solids");
    }
    opTransform(context, id + "cps", { "bodies" : solids(context, id + "col"), "transform" : shearS() });
    const p = armPath(C, zp);
    var secs = [];
    const us = [-5.0, 0.0, p.L / 6, 2 * p.L / 6, 3 * p.L / 6, 4 * p.L / 6, 5 * p.L / 6, p.L];
    for (var i = 0; i < size(us); i += 1) secs = append(secs, sec(armCentre(p, us[i]), armAt(p, us[i]).t, ARM_W, i <= 3 ? ARM_H : ARM_H_END, ARM_R));
    rrLoft(context, id + "arm", secs, true, true);
    const oq = qUnion([solids(context, id + "col"), solids(context, id + "arm")]);
    opBoolean(context, id + "ou", { "tools" : oq, "operationType" : BooleanOperationType.UNION });
    const outer = one(context, oq, "collar + arm");
    var rootE = [];
    for (var e in evaluateQuery(context, qIntersection([qOwnedByBody(outer, EntityType.EDGE), qAdjacent(qCreatedBy(id + "arm", EntityType.FACE), AdjacencyType.EDGE, EntityType.EDGE)])))
        if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE) rootE = append(rootE, e);
    const rr = size(rootE) > 0 ? roundEdgesR(context, id + "ar", rootE, "arm root round", 1, zs > 0 ? ARM_ROOT_RS : [ROOT_R, 2.0, 1.5]) : 0;
    const tCut = T_FRONT - 0.3;   // stub: the wing's front at the mouth (rayS on the wing in the build)
    {
        const tC = SEAM_T[0] - SEAM;  const tP = SEAM_T[1] - SEAM;
        dtPrism(context, id + "rp", [[-90.0, SEAM_ARM_T], [SEAM_ARM_D, SEAM_ARM_T], [SEAM_ARM_D, tC], [SEAM_DSTEP[0], tC], [SEAM_DSTEP[1], tP], [90.0, tP], [90.0, 80.0], [-90.0, 80.0]], 100.0, 420.0);
        opTransform(context, id + "rpt", { "bodies" : solids(context, id + "rp"), "transform" : shearS() });
        fCuboid(context, id + "xt", { "corner1" : v3(SKIN_X, -400, -400), "corner2" : v3(400, 400, 800) });
        opBoolean(context, id + "trm", { "tools" : qUnion([solids(context, id + "rp"), solids(context, id + "xt")]), "targets" : outer, "operationType" : BooleanOperationType.SUBTRACTION });
    }
    var outerB = outer;
    {
        var big = undefined;  var bv = 0;  var crumbs = [];
        for (var b in evaluateQuery(context, qBodyType(qUnion([outer, qCreatedBy(id + "col", EntityType.BODY), qCreatedBy(id + "arm", EntityType.BODY)]), BodyType.SOLID)))
        { const v = evVolume(context, { "entities" : b }) / millimeter ^ 3;  if (v > bv) { if (big != undefined) crumbs = append(crumbs, big);  big = b;  bv = v; } else crumbs = append(crumbs, b); }
        if (size(crumbs) > 0) opDeleteBodies(context, id + "dcr", { "entities" : qUnion(crumbs) });
        outerB = big;
    }
    opBoolean(context, id + "cu", { "tools" : qUnion([outerB, plug]), "operationType" : BooleanOperationType.UNION });
    var body = one(context, qContainsPoint(qBodyType(qUnion([outerB, plug]), BodyType.SOLID), QS(15.0, -8.0, 228.0) * millimeter), "carrier");
    {
        const SK = id + "skc";
        const cut = skinCutter(context, SK);
        opBoolean(context, SK + "c", { "tools" : cut, "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
        const all = evaluateQuery(context, qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID));
        const main = evaluateQuery(context, qContainsPoint(qUnion(all), QS(15.0, -8.0, 228.0) * millimeter));
        if (size(main) != 1) throw regenError("after the skin cut " ~ size(main) ~ " solids hold the plug point");
        var crumbs = [];  for (var b in all) if (size(evaluateQuery(context, qIntersection([b, main[0]]))) == 0) crumbs = append(crumbs, b);
        if (size(crumbs) > 0) opDeleteBodies(context, SK + "dcr", { "entities" : qUnion(crumbs) });
        body = main[0];
    }
    const cbx = [-40.0, 30.0, -44.0, tCut + 1.0, 165.0, COL_Z1];   // l56d CAD run: was "box" (FS reserved word: compile "no features found", cf. l41)
    var ce = convexInK(context, body, cbx, 1, id);
    var ceA = [];  var ceC = [];  var ceR = [];
    for (var e in ce) { var q = [0, 0, 0];  try { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "split " ~ toString(err), e); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) ceR = append(ceR, e); else if ((q[0] < -2.0 && q[0] < COL_OUT[0][0] - 0.5) || q[2] < 195.0) ceA = append(ceA, e); else ceC = append(ceC, e); }
    const cr = size(ceC) > 0 ? roundEdgesR(context, id + "cr", ceC, "collar round", 1, [3.0, 2.5, 2.0, 1.5]) : 0;
    body = carrierAt(context, id);
    var rq = [];
    for (var e in convexInK(context, body, cbx, 1, id)) { var q = [0, 0, 0];  try { q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); } catch (err) { guardFail(context, "seam scan " ~ toString(err), e); }  if (q[1] > SEAM_T[0] - SEAM - 0.6) rq = append(rq, e); }
    const seamR = size(rq) > 0 ? roundEdgesR(context, id + "csr", rq, "collar seam edge", 1, SEAM_EDGE_R) : 0;
    body = carrierAt(context, id);
    const crA = size(ceA) > 0 ? roundEdgesR(context, id + "cra", ceA, "neck cut on the arm round", 1, [2.0, 1.5]) : 0;
    body = carrierAt(context, id);
    var post = [];
    for (var e in convexInK(context, body, cbx, 1, id)) { var a = -1;  try { a = edgeDihedral(context, e); } catch (err) { guardFail(context, "dihedral r2 " ~ toString(err), e); }  if (a < 0 || a >= 10) post = append(post, e); }
    const r2 = size(post) > 0 ? roundEdgesR(context, id + "cr2", post, "collar round 2", 1, [1.5, 1.0]) : -1;
    body = carrierAt(context, id);
    var left = [];
    for (var e in convexInK(context, body, cbx, 1, id)) { var a = -1;  try silent { a = edgeDihedral(context, e); }  if (a < 0 || a >= 10) left = append(left, e); }
    var tz = "";
    for (var d in [8.3, 0.0, 20.0])
    {
        tz = tz ~ " d" ~ d ~ ":";
        for (var t = -40.0; t <= -14.0; t += 1.0) { const z = topZ(context, body, d, t);  tz = tz ~ (z < 0 ? " -" : " " ~ r1(z)); }
    }
    var xm = -1;  try silent { xm = evBox3d(context, { "topology" : body }).maxCorner[0] / millimeter; }   // l56d run 3: an uncaught-notice bbox failure dropped the whole console; -1 = could not look
    var vol = -1;  try silent { vol = evVolume(context, { "entities" : body }) / millimeter ^ 3; }
    var low = "";  try silent { low = getVariable(context, "gbgLowR"); }
    var sk = "";  try silent { sk = getVariable(context, "gbgSkipped"); }
    return "root R" ~ rr ~ " (" ~ size(rootE) ~ ") | collar R" ~ cr ~ " (" ~ size(ceC) ~ ") seam R" ~ seamR ~ " (" ~ size(rq) ~ ") neck R" ~ crA ~ " (" ~ size(ceA) ~ ") round2 R" ~ r2 ~ " (" ~ size(post) ~ ") "
         ~ "| LEFT >=10deg " ~ size(left) ~ ": " ~ sEdges(context, left, 14) ~ " | xmax " ~ r1(xm) ~ " vol " ~ r1(vol)
         ~ "\n   lowR [" ~ low ~ "]\n   skipped [" ~ sk ~ "]\n   topZ" ~ tz;
}
annotation { "Feature Type Name" : "GbG stub l56d" }
export function clash(context is Context, a is Query, b is Query) returns boolean
{
    for (var cc in evCollision(context, { "tools" : a, "targets" : b })) if (cc["type"] == ClashType.INTERFERE) return true;
    return false;
}
export function ixS(context is Context, id is Id, a is Query, b is Query) returns string
{
    var r = "";
    try silent
    {
        const ca = copyOf(context, id + "a", a);  const cb = copyOf(context, id + "b", b);
        opBoolean(context, id + "i", { "tools" : qUnion([ca, cb]), "operationType" : BooleanOperationType.INTERSECTION });
        const q = qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID);
        for (var bq in evaluateQuery(context, q))
        {
            const bb = evBox3d(context, { "topology" : bq });  const m = (bb.minCorner + bb.maxCorner) / 2 / millimeter;  const u = c2UVS(m);  const t = toS(m);
            r = r ~ " [v" ~ roundToPrecision(evVolume(context, { "entities" : bq }) / millimeter ^ 3, 3) ~ " uvs " ~ r1(u[0]) ~ "," ~ r1(u[1]) ~ "," ~ r1(u[2]) ~ " S " ~ r1(t[0]) ~ "," ~ r1(t[1]) ~ "," ~ r1(t[2]) ~ " " ~ bboxStr(context, bq) ~ "]";
        }
        opDeleteBodies(context, id + "d", { "entities" : qCreatedBy(id, EntityType.BODY) });
    }
    return r == "" ? " none" : r;
}
export function moved(context is Context, id is Id, q is Query, v is Vector) returns Query
{
    const c = copyOf(context, id, q);
    opTransform(context, id + "t", { "bodies" : c, "transform" : transform(v * millimeter) });
    return c;
}
export function dist(context is Context, a is Query, b is Query) returns number
{
    var d = -1;  try silent { d = evDistance(context, { "side0" : a, "side1" : b }).distance / millimeter; }
    return d;
}
export function volS(context is Context, q is Query) returns string
{
    var v = -1;  var n = -1;  var bb = "?";
    try silent { n = size(evaluateQuery(context, qBodyType(q, BodyType.SOLID)));  v = evVolume(context, { "entities" : q }) / millimeter ^ 3;  bb = bboxStr(context, q); }
    return "n" ~ n ~ " v" ~ r1(v) ~ " " ~ bb;
}
// tell rays: targets on the strip's inner face (window side), eye directions around the parent's view; fraction of rays whose first hit is the tell
export function tellSeen(context is Context, bodies is array, tell is Query) returns string
{
    const rs0 = CAP2[2] + TRIM[4] + TELL2[4];  const ha = TELL2[0] / rs0;
    var out = "";  var tot = 0;  var seen = 0;
    for (var pitch in [20, 35, 50, 70])
    {
        var row = 0;
        for (var yaw in [-30, 0, 14, 30, 45])
        {
            const v = vector(cos(yaw * degree) * cos(pitch * degree), sin(yaw * degree) * cos(pitch * degree), sin(pitch * degree));
            for (var a in [-0.6 * ha, 0, 0.6 * ha]) for (var sd in [6.0, 7.0, 8.0])
            {
                const T = c2SectorPt(rs0 - 0.02, a, sd);
                tot += 1;
                var hits = [];  try silent { hits = evRaycast(context, { "entities" : qUnion(bodies), "ray" : line((T + v * 200) * millimeter, -v), "closest" : true }); }
                if (size(hits) > 0 && size(evaluateQuery(context, qIntersection([qOwnerBody(hits[0].entity), tell]))) > 0) { seen += 1;  row += 1; }
            }
        }
        out = out ~ " p" ~ pitch ~ ":" ~ row;
    }
    return seen ~ "/" ~ tot ~ out;
}
export function stubC2(context is Context, id is Id, zs is number, drop is number) returns string
{
    const cs = stubCarrier(context, id, zs, drop, "new");
    const body = carrierAt(context, id);
    const lt = latchX(context, id + "lx", body);
    const car = carrierAt(context, id);
    const D = dirD();
    var o = "build: " ~ lt.info ~ "\n   car " ~ volS(context, car) ~ "\n   btn " ~ volS(context, lt.button) ~ "\n   trim " ~ volS(context, lt.trim) ~ "\n   tell " ~ volS(context, lt.tell) ~ "\n   bolt " ~ volS(context, lt.bolt);
    var xm = -1;  try silent { xm = evBox3d(context, { "topology" : qUnion([car, lt.button, lt.trim, lt.tell, lt.bolt]) }).maxCorner[0] / millimeter; }
    o = o ~ "\n   xmax " ~ roundToPrecision(xm, 2) ~ " edgeU " ~ roundToPrecision(c2EdgeU(), 3);
    // latched interferences (all must be F)
    o = o ~ "\n   LATCHED clash trim/car " ~ clash(context, lt.trim, car) ~ " trim/btn " ~ clash(context, lt.trim, lt.button) ~ " btn/car " ~ clash(context, lt.button, car)
          ~ " tell/car " ~ clash(context, lt.tell, car) ~ " tell/btn " ~ clash(context, lt.tell, lt.button) ~ " bolt/car " ~ clash(context, lt.bolt, car) ~ " trim/tell " ~ clash(context, lt.trim, lt.tell);
    o = o ~ "\n   IX trim/btn" ~ ixS(context, id + "ix1", lt.trim, lt.button) ~ "\n   IX tell/car" ~ ixS(context, id + "ix2", lt.tell, car);
    {
        const b9 = moved(context, id + "p89", lt.button, -D * STROKE);
        o = o ~ "\n   IX pressed 8.9 btn/car" ~ ixS(context, id + "ix3", b9, car);
        opDeleteBodies(context, id + "p89d", { "entities" : b9 });
    }
    // pressed (REL, STROKE - 0.05, STROKE): F expected (8.9 = the hard stop: contact)
    for (var u in [REL, STROKE - 0.05, STROKE])
    {
        const b = moved(context, id + ("pr" ~ round(u * 100)), lt.button, -D * u);
        o = o ~ "\n   PRESSED " ~ u ~ " btn/car " ~ clash(context, b, car) ~ " btn/trim " ~ clash(context, b, lt.trim) ~ " btn/tell " ~ clash(context, b, lt.tell);
        opDeleteBodies(context, id + ("prd" ~ round(u * 100)), { "entities" : b });
    }
    // kit-off up-stop: the plate rises C2_FREE + 0.05 -> must hit the ring (T); 0.40 -> must not (F)
    {
        const b1 = moved(context, id + "up1", lt.button, D * (C2_FREE + 0.05));  const b0 = moved(context, id + "up0", lt.button, D * (C2_FREE - 0.05));
        o = o ~ "\n   UPSTOP +" ~ (C2_FREE + 0.05) ~ " btn/trim " ~ clash(context, b1, lt.trim) ~ " (want T) | +" ~ (C2_FREE - 0.05) ~ " " ~ clash(context, b0, lt.trim) ~ " (want F) btn/car " ~ clash(context, b0, car);
        opDeleteBodies(context, id + "upd", { "entities" : qUnion([b1, b0]) });
    }
    // ring drop-in AFTER the button (latched, and pressed REL): the ring comes in along -d' from 15 mm out
    {
        var w = "";  const bp = moved(context, id + "dib", lt.button, -D * REL);
        for (var u = 15.0; u >= 0.99; u -= 1.0)
        {
            const r = moved(context, id + ("di" ~ round(u)), lt.trim, D * u);
            w = w ~ " u" ~ u ~ ":" ~ (clash(context, r, car) ? "C" : "") ~ (clash(context, r, lt.button) ? "B" : "") ~ (clash(context, r, bp) ? "P" : "") ~ (clash(context, r, lt.tell) ? "T" : "");
            if (u == 4.0) w = w ~ " IXcar@4" ~ ixS(context, id + "ix4", r, car);
            opDeleteBodies(context, id + ("did" ~ round(u)), { "entities" : r });
        }
        const rc = moved(context, id + "dic", lt.trim, c2U() * 0.7);   // CTL: the ring 0.7 sideways (> the 0.5 gap) must hit the cap
        const rn = moved(context, id + "din", lt.trim, c2U() * -0.7);
        o = o ~ "\n   RING DROP-IN per u (C car / B btn / P pressed btn / T tell; want only C from the snap hooks) [" ~ w ~ " ] | CTL ring +0.7 u: ring/btn " ~ clash(context, rc, lt.button) ~ " -0.7 u: " ~ clash(context, rn, lt.button) ~ " (want T T)";
        opDeleteBodies(context, id + "did", { "entities" : qUnion([rc, rn, bp]) });
    }
    // button drop-in into the ring-less carrier along -d' (with the tell fitted): from 25 out to 0
    {
        var w = "";
        for (var u = 25.0; u >= 0.99; u -= 2.0)
        {
            const b = moved(context, id + ("bi" ~ round(u)), lt.button, D * u);
            if (clash(context, b, car) || clash(context, b, lt.tell)) w = w ~ " u" ~ u;
            opDeleteBodies(context, id + ("bid" ~ round(u)), { "entities" : b });
        }
        o = o ~ "\n   BUTTON DROP-IN clashes at [" ~ w ~ " ] (want none)";
    }
    // pinch: cap-ring min gap along the stroke; CTL: the button moving along -x closes it
    {
        var g = "";
        for (var u in [0.0, 1.0, 2.0, 4.0, 6.0, REL, STROKE])
        {
            const b = moved(context, id + ("pg" ~ round(u * 10)), lt.button, -D * u);
            g = g ~ " " ~ u ~ ":" ~ roundToPrecision(dist(context, b, lt.trim), 3);
            opDeleteBodies(context, id + ("pgd" ~ round(u * 10)), { "entities" : b });
        }
        var gc = "";
        for (var u in [0.5, 1.0])
        {
            const b = moved(context, id + ("pc" ~ round(u * 10)), lt.button, vector(-1, 0, 0) * u);
            gc = gc ~ " " ~ u ~ ":" ~ roundToPrecision(dist(context, b, lt.trim), 3) ~ (clash(context, b, lt.trim) ? "X" : "");
            opDeleteBodies(context, id + ("pcd" ~ round(u * 10)), { "entities" : b });
        }
        o = o ~ "\n   CAP-RING GAP by stroke" ~ g ~ " | CTL along -x" ~ gc;
    }
    // tell by rays: latched 0 wanted; pressed REL > 0 wanted
    {
        o = o ~ "\n   TELL latched " ~ tellSeen(context, [car, lt.button, lt.trim, lt.tell], lt.tell);
        const bp = moved(context, id + "tb", lt.button, -D * REL);
        o = o ~ " | pressed " ~ tellSeen(context, [car, bp, lt.trim, lt.tell], lt.tell);
    }
    {
        var n = 0;  var w = "";
        for (var e in evaluateQuery(context, qOwnedByBody(lt.button, EntityType.EDGE)))
        {
            var p = vector(0, 0, 0);  var a = -1;  var cv = false;
            try silent { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  p = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter;  a = edgeDihedral(context, e); }
            if (!cv || (a >= 0 && a < 10) || c2UVS(p)[2] > 1.0) continue;
            n += 1;  if (n <= 10) w = w ~ " (" ~ r1(p[0]) ~ " " ~ r1(p[1]) ~ " " ~ r1(p[2]) ~ " s" ~ r1(c2UVS(p)[2]) ~ " u" ~ r1(c2UVS(p)[0]) ~ " " ~ round(a) ~ "d)";
        }
        o = o ~ "\n   BUTTON sharp convex edges at s <= 1.0: " ~ n ~ w;
    }
    var low = "";  try silent { low = getVariable(context, "gbgLowR"); }
    var sk = "";  try silent { sk = getVariable(context, "gbgSkipped"); }
    var rfp = "";  try silent { rfp = getVariable(context, "gbgRibFront"); }
    var rbe = "";  try silent { rbe = getVariable(context, "gbgRibEnd"); }
    return o ~ "\n   " ~ rfp ~ " | " ~ rbe ~ "\n   RIB ENDS" ~ ribScan(context, car, 1.5) ~ "\n   CTL (scan radius 0.0 = the bare corner box incl. the ring-seam front edges)" ~ ribScan(context, car, -1)
         ~ "\n   lowR [" ~ low ~ "]\n   skipped [" ~ sk ~ "]\n   collar: " ~ cs;
}

// l62d: convex edges >= 10 deg in each rib-end box (S d' 19.3..23.6, t' -15.75..-13.6 = BEHIND the lip front (ring seam at -15.88),
// 2.4 into the material from the slot wall); mode -1 = the CONTROL box (t' from -16.1: includes the ring-seam front corner, which must
// be found); prints count + each edge (S mid, length, dihedral) + the blend faces (Sphere / Cylinder radii) in the box
export function ribScan(context is Context, car is Query, mode is number) returns string
{
    const ce = [[WEBS[0][0] - WEB_CLR, -1], [WEBS[0][1] + WEB_CLR, 1], [WEBS[1][0] - WEB_CLR, -1], [WEBS[1][1] + WEB_CLR, 1]];
    const t0 = mode < 0 ? -16.1 : -15.75;
    var out = "";
    for (var c in ce)
    {
        const zw = c[0];  const s = c[1];  const za = min(zw - s * 0.3, zw + s * 2.4);  const zb = max(zw - s * 0.3, zw + s * 2.4);
        var n = 0;  var w = "";
        for (var e in evaluateQuery(context, qOwnedByBody(car, EntityType.EDGE)))
        {
            var q = [0, 0, 0];  var cv = false;  var a = -1;  var l = 0;
            try silent { cv = evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONVEX;  q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter); }
            if (!cv || q[0] < 19.3 || q[0] > 23.6 || q[1] < t0 || q[1] > -13.6 || q[2] < za || q[2] > zb) continue;
            try silent { a = edgeDihedral(context, e);  l = evLength(context, { "entities" : e }) / millimeter; }
            if (a >= 0 && a < 10) continue;
            n += 1;  if (n <= 6) w = w ~ " (" ~ r1(q[0]) ~ " " ~ r1(q[1]) ~ " " ~ r1(q[2]) ~ " L" ~ r1(l) ~ " " ~ round(a) ~ "d)";
        }
        var bl = "";
        for (var f in evaluateQuery(context, qOwnedByBody(car, EntityType.FACE)))
        {
            var sd = undefined;  var q = [0, 0, 0];
            try silent { sd = evSurfaceDefinition(context, { "face" : f });  q = toS(evFaceTangentPlane(context, { "face" : f, "parameter" : vector(0.5, 0.5) }).origin / millimeter); }
            if (q[0] < 19.3 || q[0] > 23.6 || q[1] < -16.1 || q[1] > -13.6 || q[2] < za || q[2] > zb) continue;
            if (sd is Sphere) bl = bl ~ " S" ~ roundToPrecision(sd.radius / millimeter, 3);
            else if (sd is Cylinder) bl = bl ~ " C" ~ roundToPrecision(sd.radius / millimeter, 3);
        }
        out = out ~ "\n     z " ~ zw ~ ": convex>=10 " ~ n ~ w ~ " | blends" ~ bl;
    }
    return out;
}
// l62d item 3: the wing-lite wall from the socket to the BULGE's outer face, exact (Onshape loft, not the export mesh). Sample points =
// wlSecPts sections (a = XA + XCLR, roof fraction smoothstep over the ramp) every 0.5 in t' from T_FRONT + 3.05 to the wedge start, in
// the parent (d' > 16) + roof (z > 290) sectors outside the pocket / pin zones (wl_checks zones). Distance = evDistance to the bulge
// loft's non-planar side faces (min distance <= the D5 ray length: a lower bound). + probes: the export vertex that disagreed with the
// local reconstruction, and 2 export vertices that agreed (positive control: ~0).
export function wallCheck(context is Context, id is Id) returns string
{
    const bl = wlBulge(context, id + "bl");
    var side = [];
    for (var f in evaluateQuery(context, qOwnedByBody(bl, EntityType.FACE)))
    {
        var sd = undefined;  try silent { sd = evSurfaceDefinition(context, { "face" : f }); }
        if (sd is Plane) continue;
        var q = [0, 0, 0];  try silent { q = toS(evFaceTangentPlane(context, { "face" : f, "parameter" : vector(0.5, 0.5) }).origin / millimeter); }
        if (q[0] > 9.0) side = append(side, f);
    }
    if (size(side) == 0) return "NO bulge side face";
    const sq = qUnion(side);
    const a = XA + XCLR;  const hz = (XZ[1] - XZ[0]) / 2 + XCLR;  const r0 = T_FRONT + ROOF_T0;  const tA = XT_END - WEDGE_L;
    var best = [99, 0, 0, 0];  var bestR = [99, 0, 0, 0];  var per = "";  var np = 0;
    for (var t = T_FRONT + 3.05; t <= tA + 1e-6; t += 1.0)
    {
        const u = min(1, max(0, (t - r0) / ROOF_RAMP));  const fr = 3 * u * u - 2 * u * u * u;
        var mt = 99;
        for (var p in wlSecPts(a, hz, fr))
        {
            const d = p[0] + XDC;  const z = p[1] + XZC;
            if (!(d > 16 || z > 290)) continue;
            if (d > 15 && t > -4.5 && t < 11 && z > 228 && z < 260) continue;
            if (d > 15 && abs(t - 5.0) < 6.5 && (abs(z - 222.0) < 6.5 || abs(z - 266.0) < 6.5)) continue;
            np += 1;
            var dist = -1;  try silent { dist = evDistance(context, { "side0" : sq, "side1" : QS(d, t, z) * millimeter }).distance / millimeter; }
            if (dist < 0) continue;
            mt = min(mt, dist);
            if (d > 16 && dist < best[0]) best = [dist, d, t, z];
            if (z > 290 && dist < bestR[0]) bestR = [dist, d, t, z];
        }
        per = per ~ " " ~ r1(t) ~ ":" ~ roundToPrecision(mt, 2);
    }
    var pr = "";
    for (var v in [[26.54, -4.78, 288.79], [28.59, 2.85, 288.97], [26.19, -11.19, 288.97]])
    {
        var dist = -1;  try silent { dist = evDistance(context, { "side0" : sq, "side1" : QS(v[0], v[1], v[2]) * millimeter }).distance / millimeter; }
        pr = pr ~ " (" ~ v[0] ~ "," ~ v[1] ~ "," ~ v[2] ~ "):" ~ roundToPrecision(dist, 3);
    }
    opDeleteBodies(context, id + "d", { "entities" : qCreatedBy(id, EntityType.BODY) });
    return "side faces " ~ size(side) ~ ", points " ~ np ~ " | PARENT min " ~ roundToPrecision(best[0], 2) ~ " at S " ~ r1(best[1]) ~ " " ~ r1(best[2]) ~ " " ~ r1(best[3])
         ~ " | ROOF min " ~ roundToPrecision(bestR[0], 2) ~ " at S " ~ r1(bestR[1]) ~ " " ~ r1(bestR[2]) ~ " " ~ r1(bestR[3]) ~ "\n   per t' min:" ~ per ~ "\n   export-vertex probes (dist to the bulge face):" ~ pr;
}
annotation { "Feature Type Name" : "GbG stub l62d" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const cases = [ { "nm" : "L-LO", "zs" : 1, "drop" : 44.0 } ];   // run 3: one case (run 2: the latch is identical on L-LO and S-HI)
        for (var k = 0; k < size(cases); k += 1)
        {
            if (definition.caseN >= 0 && definition.caseN != k) continue;
            const c = cases[k];
            setVariable(context, "gbgLowR", "");  setVariable(context, "gbgSkipped", "");  setVariable(context, "gbgSeams", "");  setVariable(context, "gbgRibFront", "-");  setVariable(context, "gbgRibEnd", "-");
            var res = "";
            try { res = stubC2(context, id + ("c" ~ k), c.zs, c.drop); }
            catch (e) { res = "THROW " ~ toString(e) ~ " stage " ~ stageOf(context); }
            println("CASE " ~ c.nm ~ " -> " ~ res);
        }
        {
            var w = "";
            try { w = wallCheck(context, id + "wall"); } catch (e) { w = "THROW " ~ toString(e); }
            println("WALL " ~ w);
        }
    }, { "caseN" : -1 });
