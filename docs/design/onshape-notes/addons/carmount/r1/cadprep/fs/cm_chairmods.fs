FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
//@cm-import cm_geom

// ================================================================================================================
// cm_chairmods: the CAR-READY BASE (GBG-CH-BASE-CR), applied to the chair base body DERIVED into the kit-only Part
// Studio (never to chair Main). Source: round12 d12.py chair12() + D-cm-046/050:
//  - per side: channel SLOT_HW wide x CHANNEL_H under the pan, front to back, minus the two 18 mm TEETH (the chair material
//    left under the rail's 45 deg lip) with a click bump on the slot wall at each tooth centre;
//  - round 13: today's 4 holes (x +-45) and the x-axis bore inside the runner bands filled (fillTools), then the LOCK holes
//    at x +-RUN_X: Ø5.8 detent at the bottom (parked bolt), Ø6.6 bore, snug counterbore (2 washers bear on its wall);
//  - Ø13 ACCESS hole(s) over the tack point(s) (ACCESS_Y);
//  - back T-SLOT (mouth 20 / head 30 / depth 7, lips 3) open at the bottom with a lead-in, 45 deg roof; no M5 lock slot.
// The base prints pan-down as today (assumed; ID idea 9: the 18.8 channel roof is then a bridge > 11, OPEN).
// ================================================================================================================

// the derived chair base: the one solid containing CHAIR_FIND_PT
export function findBase(context is Context) returns Query
{
    const q = qContainsPoint(qBodyType(qAllModifiableSolidBodies(), BodyType.SOLID), v3(CHAIR_FIND_PT[0], CHAIR_FIND_PT[1], CHAIR_FIND_PT[2]));
    const b = evaluateQuery(context, q);
    if (size(b) != 1) throw regenError("chair base: expected 1 solid at " ~ toString(CHAIR_FIND_PT) ~ ", found " ~ size(b) ~ " (is the Derived chair base feature above this one?)");
    return b[0];
}

// today's chair holes: measured centre vs (+-CHAIR_HOLE_TODAY_X, CHAIR_HOLE_TODAY_Y) (vertical cylinders of Ø CHAIR_HOLE_TODAY_D).
// A missing hole is a kit error (guardFail): the fills below assume it is there.
export function probeHoles(context is Context, base is Query) returns string
{
    var rep = "";
    const cyls = evaluateQuery(context, qGeometry(qOwnedByBody(base, EntityType.FACE), GeometryType.CYLINDER));
    for (var s in [-1, 1])
        for (var y in CHAIR_HOLE_TODAY_Y)
        {
            const xh = s * CHAIR_HOLE_TODAY_X;
            var best = undefined;  var bd = PROBE[1];
            for (var f in cyls)
            {
                const sd = evSurfaceDefinition(context, { "face" : f });
                if (abs(sd.radius / millimeter - CHAIR_HOLE_TODAY_D / 2) > PROBE[0]) continue;
                if (abs(dot(sd.coordSystem.zAxis, vector(0, 0, 1))) < 1 - MERGE_TOL) continue;
                const o = sd.coordSystem.origin / millimeter;
                const d = norm(vector(o[0] - xh, o[1] - y));
                if (d < bd) { bd = d;  best = o; }
            }
            if (best == undefined) guardFail(context, "chair hole probe: no Ø" ~ CHAIR_HOLE_TODAY_D ~ " hole within " ~ PROBE[1] ~ " of (" ~ xh ~ ", " ~ y ~ ")");
            rep = rep ~ "hole (" ~ xh ~ ", " ~ y ~ ") at (" ~ roundToPrecision(best[0], 2) ~ ", " ~ roundToPrecision(best[1], 2) ~ ") d " ~ roundToPrecision(bd, 2) ~ "; ";
        }
    return rep;
}

// round 13 fills (united BEFORE the cuts): today's 4 holes at (+-CHAIR_HOLE_TODAY_X, CHAIR_HOLE_TODAY_Y), Ø CHAIR_FILL[0]
// z CHAIR_FILL[1..2] (the new lock holes are at +-RUN_X); D-cm-054 x-axis bore filled in the runner BANDS only:
// x = +-RUN_X -+ BORE_FILL[4], y BORE_FILL[0] +- BORE_FILL[1] / 2, z BORE_FILL[2..3] (outboard / centre stays as exported)
export function fillTools(context is Context, id is Id) returns Query
{
    var fills = [];
    var k = 0;
    for (var s in [-1, 1])
    {
        for (var y in CHAIR_HOLE_TODAY_Y)
        {
            fills = append(fills, cylW(context, id + ("fi" ~ k), vector(s * CHAIR_HOLE_TODAY_X, y, CHAIR_FILL[1]), vector(s * CHAIR_HOLE_TODAY_X, y, CHAIR_FILL[2]), CHAIR_FILL[0] / 2));
            k += 1;
        }
        const xc = s * RUN_X;
        fills = append(fills, boxW(context, id + ("bf" ~ (s + 1)), vector(xc - BORE_FILL[4], BORE_FILL[0] - BORE_FILL[1] / 2, BORE_FILL[2]),
                                   vector(xc + BORE_FILL[4], BORE_FILL[0] + BORE_FILL[1] / 2, BORE_FILL[3])));
    }
    return qUnion(fills);
}

// one tooth lip [x, z] (x >= 0 about the rail centre): between the rail's lip flank grown by RAIL_C and the slot wall
export function lipPts(inset is number) returns array
{
    const A = RAIL_PROF[2];  const B = RAIL_PROF[3];         // flank from (root/2, 0) to (top/2, lip)
    const dx = B[0] - A[0];  const dz = B[1] - A[1];  const L = sqrt(dx * dx + dz * dz);
    const nx = dz / L;  const nz = -dx / L;                   // outward normal of the flank (+x, -z)
    const ax = A[0] + nx * RAIL_C;  const az = A[1] + nz * RAIL_C;
    const x0 = ax + (0 - az) * dx / dz;                       // offset flank at z 0
    const z1 = az + (SLOT_HW - ax) * dz / dx;                 // offset flank at the slot wall
    if (z1 <= inset || x0 + inset >= SLOT_HW) throw regenError("tooth lip: the rail lip leaves no tooth (lip z " ~ r1(z1) ~ ")");
    return [pt(x0 + inset, 0, 0, 0), pt(SLOT_HW, 0, 0, 0), pt(SLOT_HW, z1 - inset, 0, 0)];
}
export function mirrorPts(P is array) returns array
{
    var o = [];
    for (var p in P) o = append(o, [-p[0], p[1], p[2], p[3]]);
    return o;
}
// chair click bump centre [x, z] about the rail centre on flank side sx (round 13, d13 click_bump_centres): on the tooth's 45 deg
// face at the flank midpoint (RAIL_PROF[2]..[3]), apex CLICK_BUMP_H proud of the tooth face (= the flank offset RAIL_C), so the
// centre is (RAIL_C - CLICK_BUMP_H + DIMPLE_R) along the flank's outward normal. Sliding it presses CLICK_BUMP_H - RAIL_C into the
// rail flank; at a position it sits free in the rail dimple (DIMPLE_R, same flank point).
export function clickBumpXZ(sx is number) returns array
{
    const A = RAIL_PROF[2];  const B = RAIL_PROF[3];
    const dx = B[0] - A[0];  const dz = B[1] - A[1];  const L = sqrt(dx * dx + dz * dz);
    const k = RAIL_C - CLICK_BUMP_H + DIMPLE_R;
    return [sx * ((A[0] + B[0]) / 2 + k * dz / L), (A[1] + B[1]) / 2 - k * dx / L];
}
// the teeth of one side (chair material kept inside the channel tool) with TOOTH_LEADIN lofts at both ends + click bumps
export function teethTools(context is Context, id is Id, xc is number) returns Query
{
    var tl = [];
    var k = 0;
    for (var tooth in TEETH_Y)
    {
        const y0 = tooth[0];  const y1 = tooth[1];
        for (var sx in [-1, 1])
        {
            const full = sx > 0 ? lipPts(0) : mirrorPts(lipPts(0));
            const thin = sx > 0 ? lipPts(TOOTH_LEADIN) : mirrorPts(lipPts(TOOTH_LEADIN));
            const sid = id + ("t" ~ k);
            const mid = xzPrism(context, sid + "m", xc, y0 + TOOTH_LEADIN, full, y1 - y0 - 2 * TOOTH_LEADIN);
            const a = xzLoft(context, sid + "a", xc, y0, thin, y0 + TOOTH_LEADIN, full);
            const b = xzLoft(context, sid + "b", xc, y1 - TOOTH_LEADIN, full, y1, thin);
            tl = append(tl, unite(context, sid + "u", mid, qUnion([a, b]), "tooth " ~ y0));
            // click bump at the tooth centre on the tooth's 45 deg face (review #27 #1: the old slot-wall bump was buried in solid)
            const cb = clickBumpXZ(sx);
            tl = append(tl, sphereW(context, sid + "bp", vector(xc + cb[0], (y0 + y1) / 2, cb[1]), DIMPLE_R));
            k += 1;
        }
    }
    return qUnion(tl);
}

// T profile [u = x, v = -d] (d = depth into the chair from the rear plane), grown by g (g < 0 = the key with clearance)
export function tPts(g is number, vOut is number) returns array
{
    const hn = TSLOT[0] / 2 + g;  const hh = TSLOT[1] / 2 + g;  const dl = TSLOT[2] - g;  const dd = TSLOT[3] + g;
    return [pt(-hn, vOut, 0, 0), pt(hn, vOut, 0, 0), pt(hn, -dl, 0, 0), pt(hh, -dl, 0, 0), pt(hh, -dd, 0, 0), pt(-hh, -dd, 0, 0), pt(-hh, -dl, 0, 0), pt(-hn, -dl, 0, 0)];
}
// back T-slot tool: sheared along the slot axis, lead-in loft at the open bottom, 45 deg roof at the top
export function tSlotTool(context is Context, id is Id) returns Query
{
    const z0 = TSLOT_Z[0];  const z1 = TSLOT_Z[1];  const zl = z0 + TSLOT_LEADIN;
    const ax = slotAxis();
    const body = polyPrism(context, id + "m", vector(0, rearY(zl), zl), vector(1, 0, 0), vector(0, 1, 0), tPts(0, OVR), ax, (z1 + TSLOT[3] - zl) / ax[2]);
    const lead = polyLoft(context, id + "l", vector(0, rearY(z0), z0), tPts(TSLOT_LEADIN, OVR + TSLOT_LEADIN), vector(0, rearY(zl), zl), tPts(0, OVR), vector(1, 0, 0), vector(0, 1, 0));
    const t = unite(context, id + "u", body, lead, "T-slot tool");
    cutAway(context, id + "roof", t, halfSpace(context, id + "hs", vector(0, rearY(z1), z1), vector(0, 1, 1 - CHAIR_REAR_LEAN)), "T-slot roof");
    return t;
}

// all car-ready changes on the derived base; returns a report line (probe + counts)
export function chairMods(context is Context, id is Id, base is Query) returns map
{
    stage(context, "chair: probe today's holes");
    const rep = probeHoles(context, base);
    stage(context, "chair: fill today's holes + the x-axis bore bands");
    const b = unite(context, id + "fu", base, fillTools(context, id + "fl"), "chair base + fills");
    var tools = [];
    for (var s in [-1, 1])
    {
        const xc = s * RUN_X;
        const sid = id + ("s" ~ (s + 1));
        stage(context, "chair: channel " ~ s);
        const ch = boxW(context, sid + "ch", vector(xc - SLOT_HW, CHANNEL_Y[0], -OVR), vector(xc + SLOT_HW, CHANNEL_Y[1], CHANNEL_H));
        cutAway(context, sid + "tc", ch, teethTools(context, sid + "tt", xc), "channel minus teeth");
        tools = append(tools, ch);
        stage(context, "chair: lock + access holes " ~ s);
        var j = 0;
        for (var y in LOCK_CHAIR_Y)
        {
            tools = append(tools, cylW(context, sid + ("dt" ~ j), vector(xc, y, -OVR), vector(xc, y, PARK_DETENT[1]), PARK_DETENT[2] / 2));
            tools = append(tools, cylW(context, sid + ("bo" ~ j), vector(xc, y, PARK_DETENT[1]), vector(xc, y, PAN_TOP_Z + OVR), M6_BORE / 2));
            tools = append(tools, cylW(context, sid + ("cb" ~ j), vector(xc, y, CB_FLOOR), vector(xc, y, PAN_TOP_Z + OVR), CB_D / 2));
            j += 1;
        }
        for (var y in ACCESS_Y)
        {
            tools = append(tools, cylW(context, sid + ("ac" ~ j), vector(xc, y, -OVR), vector(xc, y, PAN_TOP_Z + OVR), ACCESS_D / 2));
            j += 1;
        }
    }
    stage(context, "chair: T-slot");
    tools = append(tools, tSlotTool(context, id + "ts"));
    stage(context, "chair: cut");
    cutAway(context, id + "cut", b, qUnion(tools), "car-ready base");
    // TODO (modelling session): R1 on the T-slot lips and the access-hole mouths (pan top: under the cushion), R0.5 on the
    // tooth ends; the channel mouth stays sharp (bed face when printed pan-down).
    return { "base" : b, "info" : "chair mods: " ~ size(tools) ~ " tools; probe " ~ rep };
}
