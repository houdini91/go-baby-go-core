FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
//@cm-import cm_back

// ================================================================================================================
// cm_labels: engraved marks and labels (D-cm-050 #12 / #13; round12 d12.py runner_marks, key/layer/foot labels).
// Applied to finished bodies in their BUILD frame (runner: chair frame at position 0, after the mirror, so text reads
// right on both sides; spool / layer / foot: their local frames; key: chair frame via the stack frame).
// Side +1 = +x = the child's LEFT (chair part names: left_arm_rest is at +x; the side-pad enum says "Left (+x)").
// NOTE: round12 d12.py labels +x "R" -> flagged in MISSING_CONSTANTS / ARCH.
// ================================================================================================================

export function sideCode(side is number) returns string { return side > 0 ? "L" : "R"; }
export function tiltCode(tilt is number) returns string { return toString(round(tilt)) ~ "°"; }

// engraved planar outline on the runner outboard face (side s): P in (y, z), depth into the face
export function runnerFaceCut(context is Context, id is Id, body is Query, s is number, P is array, depth is number)
{
    const x0 = s > 0 ? RUN_XO - depth : -RUN_XO - OVR;
    const tool = polyPrism(context, id + "p", vector(x0, 0, 0), vector(0, 1, 0), vector(0, 0, 1), P, undefined, depth + OVR);
    cutAway(context, id + "c", body, tool, "runner face mark");
}
// FRONT arrow (pointing -y) centred at (yc, zc) in the face plane
export function arrowPts(yc is number, zc is number, a is array) returns array
{
    const L = a[0];  const sw = a[1] / 2;  const hw = a[2] / 2;  const hl = a[3];
    const yt = yc - L / 2;  const yh = yt + hl;  const ye = yc + L / 2;
    return [pt(ye, zc - sw, 0, 0), pt(yh, zc - sw, 0, 0), pt(yh, zc - hw, 0, 0), pt(yt, zc, 0, 0), pt(yh, zc + hw, 0, 0), pt(yh, zc + sw, 0, 0), pt(ye, zc + sw, 0, 0)];
}

// runner: position lines 0 / 25 / DROP (the chair rear-bottom edge lines up), angle + side label, FRONT arrow
export function runnerLabels(context is Context, id is Id, body is Query, tilt is number, side is number)
{
    const s = side > 0 ? 1 : -1;
    const n = vector(s, 0, 0);  const xd = vector(0, s, 0);
    const lw = MARK_LINE[0] / 2;
    for (var i = 0; i < size(MARK_Y); i += 1)
    {
        const y = MARK_Y[i];
        const sid = id + ("m" ~ i);
        runnerFaceCut(context, sid + "l", body, s, rectPts(y - lw, MARK_LINE[1], y + lw, MARK_LINE[2], lw), MARK_LINE[3]);
        const h = MARK_TXT_H[0];
        const w = h * TEXT_ASPECT * length(MARK_TXT[i]);
        const yc = i == 0 ? y - lw - MARK_TXT_H[1] - w / 2 : y + lw + MARK_TXT_H[1] + w / 2;   // "0" sits ahead of its line (the tail is round)
        engraveText(context, sid + "t", body, vector(s * RUN_XO, yc, MARK_LINE[1] + h / 2), xd, n, MARK_TXT[i], h, ENGRAVE_D);
    }
    const flat = abs(tilt) < EPS;
    const zl = flat ? LABEL_POS[2] : LABEL_POS[3];
    engraveText(context, id + "lb", body, vector(s * RUN_XO, LABEL_POS[0], zl), xd, n, tiltCode(tilt) ~ " " ~ sideCode(s), flat ? LABEL_H[0] : LABEL_H[1], ENGRAVE_D);
    runnerFaceCut(context, id + "ar", body, s, arrowPts(LABEL_POS[1], zl, flat ? ARROW[0] : ARROW[1]), ENGRAVE_D);
}

// spool: part code on the plate's bed face (reads from below)
export function spoolLabel(context is Context, id is Id, body is Query, code is string)
{
    engraveText(context, id, body, vector(0, -(SPOOL_PLATE[0] / 2 + NUT_SLOT_Y / 2) / 2, 0), vector(-1, 0, 0), vector(0, 0, -1), code, LABEL_H[0], ENGRAVE_D);
}
// layer: "<t>/<tilt>" on the +Y side face (flat strip of the stadium), local frame
export function layerLabel(context is Context, id is Id, body is Query, t is number, tilt is number)
{
    const txt = toString(round(t)) ~ "/" ~ tiltCode(tilt);
    engraveText(context, id, body, vector(t / 2, SPINE[2] / 2, 0), vector(0, 0, 1), vector(0, 1, 0), txt, min(LABEL_H[0], t - 2 * LAYER_R), ENGRAVE_D);
}
// foot: the tilt on the front face of the +Y lobe, between the screw rows
export function footLabel(context is Context, id is Id, body is Query, tilt is number)
{
    engraveText(context, id, body, vector(0, FOOT[2], (FOOT_SCREW[0][1] + FOOT_SCREW[0][2]) / 2), vector(0, -1, 0), vector(-1, 0, 0), tiltCode(tilt), LABEL_H[1], ENGRAVE_D);
}
// key (chair frame): the tilt on its +Y side face (local), reading along the car vertical
export function keyLabel(context is Context, id is Id, body is Query, tilt is number)
{
    const tr = stackFrame(tilt);
    const o = toChair(tr, vector(-KEY_T_TOP / 2, SPINE[2] / 2, 0));
    const xd = toChair(tr, vector(0, 0, 1)) - toChair(tr, vector(0, 0, 0));
    const n = toChair(tr, vector(0, 1, 0)) - toChair(tr, vector(0, 0, 0));
    engraveText(context, id, body, o, xd, n, tiltCode(tilt), LABEL_H[1], ENGRAVE_D);
}
