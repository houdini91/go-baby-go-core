# Item 9: channel skin 1.00 (rule >= 1.2) and "THROUGH at t' 9"
**THROUGH = TOOL ARTEFACT (not a hole).** channel_skin.py casts -d' from d' 10 for t' -5..9; the bolt channel ends at
t' BOLT[1] + CH_CLR = 8.95. Containment on stl_l51 (tools_C/ch.py): at t' 9.0 / 9.5 the ray ORIGIN (d' 10) is inside solid;
the one hit (d' 4.05 / 4.53) is the plug inner face (formula 2.85 + 0.11 (t'+1) = 3.95..4.5); from d' -5 going +d' the solid is
continuous 4.05..17.63. At t' 8.9 the two hits (4.94 floor / 3.98 inner) are normal. Fix the check: skip / mark "solid" when the
origin is inside (`c.contains`) or stop at t' 8.95. (Not changed in the skill by this lane.)

**Skin 1.00 = REAL, by design value.** Measured (tools_C/inner.py, rays +d' from d' -5): flat floor 3.70 over inner 2.50 = 1.20 to
t' -2.5; from t' -1.5 to 8.5 floor - inner = **1.00** exactly. Calc of the FS formula reproduces it (chcalc.log: CH_SKIN 1.0 -> 0.99).
**Cause:** `gbg_sidepad_r5c.fs:2139 const CH_SKIN = 1.0;` (lane 28 d539a0c: floor follows the plug's tapered inner face with >= 1.0),
used by chFloor/chT (2341-2342), the channel prism (2393), the bolt underside (2614-2615) and the bolt spring seat (2448, 2663).

**Fix (C.diff):**
1. `CH_SKIN = 1.25` (1.2 + 0.05 tessellation margin).
2. `BSPR[2]` 20.83 -> 21.08: the spring seat chFloor(3.4) rises 0.25, so the bore top follows: installed length stays 16.5 -> bolt
   spring force, return, re-latch (1.675) and press UNCHANGED.
3. Bolt underside (2614-2615): with 1.25 the floor's rise starts at t' -3.73, in front of the bolt (t' -2), so the old polygon's last
   point [BOLT[2], bRise] would fold back (bRise < BOLT[0]). New: front-bottom d' = max(BOLT[2], chFloor(BOLT[0]) + STROKE + 0.2) = 13.09
   (was 12.9) and the bRise point only when bRise > BOLT[0]. The bolt loses a <= 0.19 mm wedge under its body; the foot (d' 14.6, t' < -2) is untouched.

**Proof (calc on the measured inner face, tools_C/chcalc.py -> chcalc.log):**
| CH_SKIN | skin min over measured inner | pressed bolt underside - floor (rule >= 0.2) |
| 1.0 (fs47i) | 0.99 (mesh 1.00: calc matches) | 0.200 |
| 1.25 (fs52d) | 1.20 | 0.200 |
Foot pressed bottom 14.6 - 8.9 = 5.7 vs floor <= 3.99 at t' -2: clear. Plug: floor up = more plug material, plug sweep can only rise.
chT(CH_FLOOR) = -4.64 > RIB_T1 -5.45: the channel polygon (2393) stays valid. |x|, D3b: untouched (internal).
CAD acceptance: channel_skin >= 1.2 at t' -5..8.9 (artefact row t' 9 ignored or check fixed); latch_checks §2 press sweep 0 overlaps
(bolt x carrier), §4 drop-in unchanged; plug sweep REV >= 2.0; forces unchanged (installed 16.5).

**Status: CAD-READY** (skin). THROUGH: close as artefact; check fix suggested (skill owner).
