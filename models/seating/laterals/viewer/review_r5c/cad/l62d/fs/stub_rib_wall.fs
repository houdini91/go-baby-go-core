// ---- l62d MCP stub: (A) the rib-end construction (ribEndTools) on a STAND-IN lip built from the l61-measured S geometry (rear face
// S t' -14.2 = SEAM_T[1] - SEAM, top S d' 22.86, R SEAM_EDGE_R seam round, lip front -15.88 over the ring recess d' > 20.9, plug face
// XD[1], web slots WEBS +- WEB_CLR): the same tools + one subtraction as latchX's wc; then the convex-edge scan in the 4 rib-end boxes,
// the blend faces, and the CONTROL = the same stand-in WITHOUT the rib-end tools (the scan must find the sharp ends: RED).
// (B) the wing-lite wall: the exact bulge loft (wlBulge) vs the socket sections (wlSecPts), parent + roof sectors.
export function standIn(context is Context, id is Id, withEnds is boolean) returns Query
{
    tipBox(context, id + "a", 15.0, 22.86, -18.0, SEAM_T[1] - SEAM, 226.0, 262.0);
    tipBox(context, id + "b", 15.0, XD[1], SEAM_T[1] - SEAM - 0.5, -5.0, 226.0, 262.0);
    opTransform(context, id + "sh", { "bodies" : qCreatedBy(id, EntityType.BODY), "transform" : shearS() });
    opBoolean(context, id + "u", { "tools" : qCreatedBy(id, EntityType.BODY), "operationType" : BooleanOperationType.UNION });
    const body = qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID);
    var re = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        const q = toS(evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5, "arcLengthParameterization" : false }).origin / millimeter);
        if (abs(q[0] - 22.86) < 0.05 && abs(q[1] - (SEAM_T[1] - SEAM)) < 0.05) re = append(re, e);
    }
    opFillet(context, id + "sr", { "entities" : qUnion(re), "radius" : SEAM_EDGE_R[0] * millimeter });
    const T = id + "t";
    for (var i = 0; i < size(WEBS); i += 1) tipBox(context, T + ("s" ~ i), WEB_FLOOR, 30.0, -19.0, RIB_T1 + 0.1, WEBS[i][0] - WEB_CLR, WEBS[i][1] + WEB_CLR);
    tipBox(context, T + "rc", 20.9, 30.0, -19.0, -15.88, 220.0, 268.0);
    opTransform(context, T + "sh", { "bodies" : qCreatedBy(T, EntityType.BODY), "transform" : shearS() });
    var info = "";
    if (withEnds)
    {
        const ce = [[WEBS[0][0] - WEB_CLR, -1], [WEBS[0][1] + WEB_CLR, 1], [WEBS[1][0] - WEB_CLR, -1], [WEBS[1][1] + WEB_CLR, 1]];
        for (var k = 0; k < size(ce); k += 1)
        {
            var ok = false;
            try silent { ribEndTools(context, T + ("re" ~ k), body, ce[k][0], ce[k][1]);  ok = true; }
            var stg = "?";  try silent { stg = getVariable(context, "gbgReStage"); }
            info = info ~ (ok ? " ok" : " FAIL@" ~ stg);
            if (!ok) try silent { opDeleteBodies(context, T + ("red" ~ k), { "entities" : qCreatedBy(T + ("re" ~ k), EntityType.BODY) }); }
        }
    }
    setVariable(context, "gbgRibEnd", info ~ " (wc pending)");
    opBoolean(context, id + "wc", { "tools" : qBodyType(qCreatedBy(T, EntityType.BODY), BodyType.SOLID), "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    setVariable(context, "gbgRibEnd", info);
    return body;
}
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
            n += 1;  if (n <= 5) w = w ~ " (" ~ r1(q[0]) ~ " " ~ r1(q[1]) ~ " " ~ r1(q[2]) ~ " L" ~ r1(l) ~ " " ~ round(a) ~ "d)";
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
        out = out ~ "\n   z " ~ zw ~ ": convex>=10deg " ~ n ~ w ~ " | blends" ~ bl;
    }
    return out;
}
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
    return "side faces " ~ size(side) ~ ", points " ~ np ~ " | PARENT min " ~ roundToPrecision(best[0], 2) ~ " at S " ~ r1(best[1]) ~ " " ~ r1(best[2]) ~ " " ~ r1(best[3])
         ~ " | ROOF min " ~ roundToPrecision(bestR[0], 2) ~ " at S " ~ r1(bestR[1]) ~ " " ~ r1(bestR[2]) ~ " " ~ r1(bestR[3]) ~ "\n   per t' min:" ~ per ~ "\n   export-vertex probes:" ~ pr;
}
annotation { "Feature Type Name" : "GbG stub l62d" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        for (var m in [true, false])
        {
            var res = "THROW";
            setVariable(context, "gbgRibEnd", "-");
            try silent
            {
                const b = standIn(context, id + (m ? "w" : "c"), m);
                res = "THROW in scan";
                var v = -1;  try silent { v = evVolume(context, { "entities" : b }) / millimeter ^ 3; }
                res = "solids " ~ size(evaluateQuery(context, b)) ~ " vol " ~ roundToPrecision(v, 2) ~ " ends [" ~ getVariable(context, "gbgRibEnd") ~ "]" ~ ribScan(context, b, 1) ~ (m ? "\n   front-box CTL (t' from -16.1)" ~ ribScan(context, b, -1) : "");
                opDeleteBodies(context, id + (m ? "wd" : "cd"), { "entities" : qCreatedBy(id + (m ? "w" : "c"), EntityType.BODY) });
            }
            var ri = "";  try silent { ri = getVariable(context, "gbgRibEnd"); }
            println((m ? "RIBEND " : "CONTROL(no ends) ") ~ res ~ " || ends: " ~ ri);
        }
        var w = "THROW";
        try silent { w = wallCheck(context, id + "wall"); }
        println("WALL " ~ w);
    }, { "caseN" : -1 });
