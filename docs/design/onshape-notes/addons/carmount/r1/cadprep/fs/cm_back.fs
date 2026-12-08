FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
//@cm-import cm_geom

// ================================================================================================================
// cm_back: the BACK. KEY (GBG-CM-KEY<tilt>): T tongue that rides in the chair T-slot (top lip cut) + a wedge body + the
// tilt-coded 20 deg tapered tongue on its car-vertical rear face; relief channels for the stack's domino tongues.
// LAYERS 11/25/44 (GBG-CM-LAY<t>-<tilt>) and FOOT (GBG-CM-FOOT-<tilt>): kit8 domino lanes (front tongue code, rear sockets:
// ascending order only), the tilt-coded groove on the front face, M6 ISO 7380 stack screw at w STACK_SCREW[0] into a nut
// hidden in the foot, side vents in 25 / a diamond window in 44, 4 + 2 pan-head points and 2 zip slots in the foot.
// Source: round 13 d13.py (layer12_sdf / foot12_sdf / stack_part with the lane A print fixes).
// STACK frame (local): X = u (car-horizontal, toward the seat back), Z = w (car up), Y = Z x X (= chair -x);
// origin on the key rear face at the key centre height. Layers/foot are built with their FRONT face at X = 0.
// ================================================================================================================

// local stack frame -> chair frame (position 0)
export function stackFrame(tilt is number) returns Transform
{
    const u = carBack(tilt);
    const rc = rearPt(0, 0, SPINE[0]);
    const rt = rearPt(0, 0, KEY_TOP_S) + u * KEY_T_TOP;
    const o = rc + u * dot(rt - rc, u);
    return toWorld(coordSystem(o * millimeter, u, carUp(tilt)));
}
export function toChair(tr is Transform, p is Vector) returns Vector { return (tr * (p * millimeter)) / millimeter; }
// layer sequence from the key for a stack depth (each layer once, ascending); throws if the depth cannot be built
export function stackSeq(depth is number) returns array
{
    const n = size(LAYERS);
    for (var m = 0; m < 2 ^ n; m += 1)
    {
        var s = 0;  var seq = [];
        for (var i = 0; i < n; i += 1) if (floor(m / 2 ^ i) % 2 == 1) { s += LAYERS[i];  seq = append(seq, LAYERS[i]); }
        if (abs(s - depth) < EPS) return seq;
    }
    throw regenError("stack depth " ~ depth ~ " cannot be built from the layers " ~ toString(LAYERS));
}
export function layerIx(t is number) returns number
{
    for (var i = 0; i < size(LAYERS); i += 1) if (abs(LAYERS[i] - t) < EPS) return i;
    throw regenError("layer " ~ t ~ " is not one of " ~ toString(LAYERS));
}
// spine outline (stadium SPINE[2] wide x SPINE[1] tall) in (Y, Z), extruded along +X from x0 by len
export function spinePrism(context is Context, id is Id, x0 is number, len is number) returns Query
{
    const hw = SPINE[2] / 2;  const hh = SPINE[1] / 2;
    return polyPrism(context, id, vector(x0, 0, 0), vector(0, 1, 0), vector(0, 0, 1), rectPts(-hw, -hh, hw, hh, hw), undefined, len);
}
// top of the stadium at lateral position |y| (minus a margin), for tongues that must stay inside the outline
export function spineTopAt(y is number, margin is number) returns number
{
    const hw = SPINE[2] / 2;
    return SPINE[1] / 2 - hw + sqrt(max(hw * hw - y * y, 0)) - margin;
}
// section in the (X, Y) plane at Z = z0, extruded along +Z by len
export function xyPrismZ(context is Context, id is Id, z0 is number, P is array, len is number) returns Query
{
    return polyPrism(context, id, vector(0, 0, z0), vector(1, 0, 0), vector(0, 1, 0), P, undefined, len);
}
// domino tongue on a FRONT face (X = 0) pointing -X, lane index i: neck at the face, head at -LANE height
export function laneTongue(context is Context, id is Id, i is number) returns Query
{
    const v = LANE[0][i];  const nk = LANE[1][0] / 2;  const hd = LANE[1][1] / 2;  const lh = LANE[1][2];
    const z1 = spineTopAt(abs(v) + hd, LAYER_R);
    return xyPrismZ(context, id, LANE[1][3], [pt(OVR, v - nk, 0, 0), pt(OVR, v + nk, 0, 0), pt(-lh, v + hd, 0, 0), pt(-lh, v - hd, 0, 0)], z1 - LANE[1][3]);
}
// domino socket in a REAR face (X = t) going -X, lane index i: closed at the bottom (stop), open at the top. Round 13 print
// fix (d13 groove_tent): its roof (the -X face, down in print: rear face on the bed) is a tent, flanks TD_BETA from -X
export function laneSocket(context is Context, id is Id, i is number, t is number) returns Query
{
    const v = LANE[0][i];  const c = LANE[1][4];
    const nk = LANE[1][0] / 2 + c;  const hd = LANE[1][1] / 2 + c;  const lh = LANE[1][2] + c;
    const z0 = LANE[1][3] - c;
    return xyPrismZ(context, id, z0, [pt(t + OVR, v - nk, 0, 0), pt(t + OVR, v + nk, 0, 0), pt(t - lh, v + hd, 0, 0),
                    pt(t - lh - hd * tanD(RIGHT_ANGLE - TD_BETA), v, 0, 0), pt(t - lh, v - hd, 0, 0)], SPINE[1] / 2 + OVR - z0);
}
// thickness of layer t at a tilt (D-cm-050 #10 + round-12 fix): the layer as thick as the slide (POSITIONS last) is that times
// cos(tilt), so the slide along the tilted rail stops exactly there
export function layerT(t is number, tilt is number) returns number
{
    return abs(t - POSITIONS[size(POSITIONS) - 1]) < EPS ? t * cosD(tilt) : t;
}
// tilt-coded tapered tongue (grow 0) or groove (grow GROOVE_C): root at X = 0, tip at X = depth (+X), z range zr
export function taperSection(tilt is number, grow is number) returns array
{
    const td = TONGUE_TILT[tiltIx(tilt)];
    const w = td[0] / 2;  const d = td[1];  const tn = tanD(TAPER_DEG);
    return [pt(-OVR, -(w + OVR * tn + grow), 0, 0), pt(d + grow, -(w - d * tn + grow), 0, 0), pt(d + grow, w - d * tn + grow, 0, 0), pt(-OVR, w + OVR * tn + grow, 0, 0)];
}

// ---------------- KEY (chair frame, position 0; prints standing on its flat bottom, slot axis 5 + tilt deg off vertical)
export function buildKey(context is Context, id is Id, tilt is number) returns Query
{
    stage(context, "key " ~ tilt ~ ": body");
    const tr = stackFrame(tilt);
    const ext = KEY_T_TOP + SPINE[1];                       // generous wedge, trimmed by the chair rear plane below
    var body = spinePrism(context, id + "b", -ext, ext);
    roundTry(context, id + "br", edgesOf(faceOn(context, body, vector(0, 0, 0), vector(1, 0, 0))), [LAYER_R], "key rear face edges");
    opTransform(context, id + "bt", { "bodies" : body, "transform" : tr });
    // trim: keep y - LEAN z >= Y0 + gap (outside the chair rear plane)
    const hs = halfSpace(context, id + "hs", vector(0, CHAIR_REAR_Y0 + KEY_FRONT_GAP, 0), vector(0, -1, CHAIR_REAR_LEAN));
    cutAway(context, id + "trim", body, hs, "key trim at the chair rear plane");
    // the trimmed front face edges stand proud of the chair's rear plane only by KEY_FRONT_GAP, but the key is handled loose
    // (child-reachable when off): R >= R_MIN is the owner rule, so a failed round is a kit error (#27 review), not a warning
    const fe = edgesOf(faceOn(context, body, vector(0, CHAIR_REAR_Y0 + KEY_FRONT_GAP, 0), vector(0, -1, CHAIR_REAR_LEAN)));
    if (nOf(context, fe) == 0) guardFail(context, "key " ~ tilt ~ ": front face (trim plane) edges not found");
    roundTry(context, id + "fr", fe, [LAYER_R, R_MIN], "key front face edges");
    stage(context, "key " ~ tilt ~ ": T tongue");
    // T in the slot, KEY_C clearance: neck through the lips, head behind them; swept along the (sheared) slot axis
    const s0 = SPINE[0] - SPINE[1] / 2;  const s1 = SPINE[0] + SPINE[1] / 2;
    const hn = TSLOT[0] / 2 - KEY_C;  const hh = TSLOT[1] / 2 - KEY_C;  const dl = TSLOT[2] + KEY_C;  const dd = TSLOT[3] - KEY_C;
    const T = polyPrism(context, id + "t", vector(0, rearY(s0), s0), vector(1, 0, 0), vector(0, 1, 0),
              [pt(-hn, OVR, 0, 0), pt(hn, OVR, 0, 0), pt(hn, -dl, 0, 0), pt(hh, -dl, 0, 0), pt(hh, -dd, 0, 0), pt(-hh, -dd, 0, 0), pt(-hh, -dl, 0, 0), pt(-hn, -dl, 0, 0)],
              slotAxis(), (s1 - s0) / slotAxis()[2]);
    body = unite(context, id + "tu", body, T, "key + T");
    stage(context, "key " ~ tilt ~ ": tapered tongue + lane relief");
    const tg = xyPrismZ(context, id + "tg", TONGUE_WR[0], taperSection(tilt, 0), TONGUE_WR[1] - TONGUE_WR[0]);
    opTransform(context, id + "tgt", { "bodies" : tg, "transform" : tr });
    body = unite(context, id + "tgu", body, tg, "key + tapered tongue");
    var rl = [];
    const rw = LANE[1][1] / 2 + LANE[1][5];  const rd = LANE[1][2] + LANE[1][5];
    for (var i = 0; i < size(LANE[0]); i += 1)
        rl = append(rl, boxW(context, id + ("rl" ~ i), vector(-rd, LANE[0][i] - rw, -SPINE[1]), vector(OVR, LANE[0][i] + rw, SPINE[1])));
    opTransform(context, id + "rlt", { "bodies" : qUnion(rl), "transform" : tr });
    cutAway(context, id + "rlc", body, qUnion(rl), "key lane relief");
    return body;
}

// side relief through Y (round 13, prints rear face down, up = -X): 25 = VENT25 pills (5 wide, below the trap band) with a
// teardrop roof toward -X; 44 = the DIAMOND44 window (flanks 50 deg from the bed), its mouths rounded DIAMOND44[4]
export function ventTools(context is Context, id is Id) returns Query
{
    const hw = SPINE[2] / 2 + OVR;
    var tl = [];
    var k = 0;
    for (var wc in VENT25[1])
    {
        tl = append(tl, polyPrism(context, id + ("v" ~ k), vector(VENT25[0][0], -hw, wc), vector(-1, 0, 0), vector(0, 0, 1), pillTdPts(VENT25[0][1], VENT25[0][2]), undefined, 2 * hw));
        k += 1;
    }
    return qUnion(tl);
}
export function diamondPts() returns array
{
    const du = DIAMOND44[0];  const dw = DIAMOND44[1];  const hu = DIAMOND44[2];  const hw = DIAMOND44[3];
    return [pt(du - hu, dw, 0, 0), pt(du, dw - hw, 0, 0), pt(du + hu, dw, 0, 0), pt(du, dw + hw, 0, 0)];   // (X, Z)
}

// ---------------- LAYER t (local: front face X = 0, rear X = layerT; PRINTS ON ITS REAR FACE)
export function buildLayer(context is Context, id is Id, t is number, tilt is number) returns Query
{
    const li = layerIx(t);
    const tt = layerT(t, tilt);
    stage(context, "layer " ~ t ~ ": body");
    var body = spinePrism(context, id + "b", 0, tt);
    roundTry(context, id + "rf", edgesOf(faceOn(context, body, vector(0, 0, 0), vector(-1, 0, 0))), [LAYER_R], "layer front edges");
    bedChamfer(context, id + "rr", edgesOf(faceOn(context, body, vector(tt, 0, 0), vector(1, 0, 0))), KIT_CHAMFER_DEG, "layer " ~ t ~ " rear (bed) edges");
    body = unite(context, id + "tu", body, laneTongue(context, id + "tg", LAYER_CODE[0][li]), "layer + lane tongue");
    stage(context, "layer " ~ t ~ ": sockets, groove, screw, relief");
    var tl = [];
    var k = 0;
    for (var lane in LAYER_CODE[1][li]) { tl = append(tl, laneSocket(context, id + ("so" ~ k), lane, tt));  k += 1; }
    tl = append(tl, xyPrismZ(context, id + "gr", GROOVE_WR[0], taperSection(tilt, GROOVE_C), GROOVE_WR[1] - GROOVE_WR[0]));
    tl = append(tl, stackScrewTools(context, id + "ss", tt + OVR));
    const hw = SPINE[2] / 2 + OVR;
    if (li == 1) tl = append(tl, ventTools(context, id + "vt"));
    if (li == 2) tl = append(tl, polyPrism(context, id + "dm", vector(0, -hw, 0), vector(0, 0, 1), vector(1, 0, 0), swapUV(diamondPts()), undefined, 2 * hw));
    cutAway(context, id + "c", body, qUnion(tl), "layer " ~ t ~ " cuts");
    if (li == 2)
    {
        var me = [];
        for (var s in [-1, 1])
            for (var e in evaluateQuery(context, edgesOf(faceOn(context, body, vector(0, s * SPINE[2] / 2, 0), vector(0, s, 0)))))
            {
                const m = edgeMid(context, e);
                if (inOutline(diamondPts(), m[0], m[2], MERGE_TOL)) me = append(me, e);
            }
        if (size(me) == 0) guardFail(context, "layer " ~ t ~ ": diamond window mouth edges not found");
        roundTry(context, id + "dr", qUnion(me), [DIAMOND44[4], R_MIN], "layer " ~ t ~ " diamond mouths");
    }
    return body;
}
// M6 stack screw along X at (Y 0, Z STACK_SCREW[0]): clearance to xEnd + the ISO 7380 head pocket in the front face
export function stackScrewTools(context is Context, id is Id, xEnd is number) returns Query
{
    const zs = STACK_SCREW[0];
    return qUnion([cylW(context, id + "b", vector(-OVR, 0, zs), vector(xEnd, 0, zs), M6_BORE / 2),
                   cylW(context, id + "h", vector(-OVR, 0, zs), vector(STACK_SCREW[2], 0, zs), STACK_SCREW[1] / 2)]);
}

// ---------------- FOOT (local: front face X = 0, rear X = FOOT[0] = the seat-back face; PRINTS ON ITS REAR FACE)
export function buildFoot(context is Context, id is Id, tilt is number) returns Query
{
    const T = FOOT[0];  const H = FOOT[1];  const lx = FOOT[2];  const lw = FOOT[3] / 2;
    stage(context, "foot: outline");
    var parts = [];
    for (var s in [-1, 1])
        parts = append(parts, polyPrism(context, id + ("lb" ~ (s + 1)), vector(0, 0, 0), vector(0, 1, 0), vector(0, 0, 1), rectPts(s * lx - lw, -H / 2, s * lx + lw, H / 2, lw), undefined, T));
    parts = append(parts, polyPrism(context, id + "wa", vector(0, 0, 0), vector(0, 1, 0), vector(0, 0, 1), rectPts(-lx, -H / 2 + FOOT[4], lx, H / 2 - FOOT[4], 0), undefined, T));
    parts = append(parts, spinePrism(context, id + "sp", 0, T));
    var body = unite(context, id + "u", parts[0], qUnion(parts), "foot outline");
    var soft = [];
    for (var e in evaluateQuery(context, qOwnedByBody(body, EntityType.EDGE)))
    {
        const tl = evEdgeTangentLine(context, { "edge" : e, "parameter" : 0.5 });
        if (abs(dot(tl.direction, vector(1, 0, 0))) < 1 - MERGE_TOL) continue;
        if (evEdgeConvexity(context, { "edge" : e }) == EdgeConvexityType.CONCAVE) soft = append(soft, e);
    }
    if (size(soft) == 0) throw regenError("foot: no concave outline corners found to soften");
    roundTry(context, id + "so", qUnion(soft), [FOOT_R[0], R_GEN, R_PROF_CONVEX], "foot outline corners");
    roundTry(context, id + "fr", edgesOf(faceOn(context, body, vector(0, 0, 0), vector(-1, 0, 0))), [FOOT_R[1], R_PROF_CONVEX, R_MIN], "foot front edges");
    bedChamfer(context, id + "bc", edgesOf(faceOn(context, body, vector(T, 0, 0), vector(1, 0, 0))), BED_CHAMFER_DEG, "foot");
    body = unite(context, id + "tu", body, laneTongue(context, id + "tg", size(LANE[0]) - 1), "foot + lane tongue F");
    stage(context, "foot: groove, stack nut, screws, zip slots");
    var tl = [xyPrismZ(context, id + "gr", GROOVE_WR[0], taperSection(tilt, GROOVE_C), GROOVE_WR[1] - GROOVE_WR[0])];
    const zs = STACK_SCREW[0];
    // stack screw bore, SPLIT by the explicit sacrificial membrane u FOOT_MEMBRANE[0..1] (round 13: the nut pocket ceiling
    // prints as one flat bridge; pierced at assembly), blind behind: FOOT_BLIND_WALL to the seat-back (bed) face
    if (FOOT_MEMBRANE[2] < M6_BORE || FOOT_MEMBRANE[1] > FOOT_NUT_U[0] + EPS) guardFail(context, "foot membrane " ~ toString(FOOT_MEMBRANE) ~ " does not cover the bore / meet the nut pocket");
    tl = append(tl, cylW(context, id + "sb", vector(-OVR, 0, zs), vector(FOOT_MEMBRANE[0], 0, zs), M6_BORE / 2));
    tl = append(tl, cylW(context, id + "sb2", vector(FOOT_MEMBRANE[1], 0, zs), vector(T - FOOT_BLIND_WALL, 0, zs), M6_BORE / 2));
    // M6 nut pocket u FOOT_NUT_U, AF FOOT_NUT_AF, flats facing +-Y, corners +-Z; the nut drops in from the TOP (round 13)
    const h = FOOT_NUT_AF / 2;  const rc = FOOT_NUT_AF * HEX_R_PER_AF;
    tl = append(tl, polyPrism(context, id + "nu", vector(FOOT_NUT_U[0], 0, 0), vector(0, 1, 0), vector(0, 0, 1),
                [pt(-h, H / 2 + OVR, 0, 0), pt(-h, zs - rc / 2, 0, 0), pt(0, zs - rc, 0, 0), pt(h, zs - rc / 2, 0, 0), pt(h, H / 2 + OVR, 0, 0)], undefined, FOOT_NUT_U[1] - FOOT_NUT_U[0]));
    var k = 0;
    for (var s in [-1, 1])
        for (var z in FOOT_SCREW[0])
        {
            tl = append(tl, cylW(context, id + ("fs" ~ k), vector(-OVR, s * lx, z), vector(T + OVR, s * lx, z), FOOT_SCREW[1][0] / 2));
            tl = append(tl, cylW(context, id + ("fp" ~ k), vector(-OVR, s * lx, z), vector(FOOT_SCREW[1][2], s * lx, z), FOOT_SCREW[1][1] / 2));
            k += 1;
        }
    // vertical zip slots (4.5 wide in X: below the trap band), centre FOOT_ZIP_DEEPER behind mid-thickness, with a tent roof
    // toward -X (up in print) tangent to the R ends (round 13: flanks 50 deg from the bed)
    const zr = FOOT_ZIP[2];  const zh = FOOT_ZIP[1];
    for (var s in [-1, 1])
        tl = append(tl, polyPrism(context, id + ("z" ~ (s + 1)), vector(T / 2 + FOOT_ZIP_DEEPER, s * FOOT_ZIP[0], -H / 2 - OVR), vector(-1, 0, 0), vector(0, 1, 0),
                    slotTentPts(zh, zr), vector(0, 0, 1), H + 2 * OVR));
    cutAway(context, id + "c", body, qUnion(tl), "foot cuts");
    return body;
}
