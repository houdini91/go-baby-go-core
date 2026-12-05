# Item 3: slot zone pressed 5.59 against < 5 (latch_checks §5)

**Real? The geometry is real. As a hazard it does not fail any binding rule; the strict lane-29 proxy is what fails.**
- Control: CTL5 (a 6 x 6 notch cut in a rib) gives 6.60 and goes red (latch_checks_CTL5_l51.log). The instrument sees.
- Location: max inscribed 5.59 at t' -4.25, z 238.0, depth 9.20 (from the plug face d' 19.5).
  The log reports it in the zone "kit-off only (plug face)". t' -4.25 is about 10 mm inside the socket mouth (T_FRONT -14.27), so it is unreachable with the kit on.
- Section z 238, pressed (scratchpad l52dA/sz238p.png): two slots meet in a T.
  - The web slot runs along t' and is 4.9 wide in z (WEBS ± WEB_CLR).
  - The tip-block / bolt-channel slot runs along z, between the rib end RIB_T1 -5.45 and the bolt at ~-2.0 (about 3.45 wide in t').
  - Each slot is < 5 on its own. At the T junction the inscribed circle is ~5.2-5.6 (geometry: r = (a²/4 + b²)/(2b) with a 4.9, b 3.45 gives 5.19; the mesh measures 5.59).
  - Depth at the junction is 9.2: the pressed web / tip-block top sits at d' 10.3.

**Cause (fs47i):**
- `gbg_sidepad_r5c.fs:2063`: WEBS / WEB_T / WEB_CLR.
- `gbg_sidepad_r5c.fs:2065`: RIB_T1.
- `gbg_sidepad_r5c.fs:2383` / `2393`: the web slots and the bolt channel meet at t' RIB_T1.

These must meet: the webs are joined to the tip block.

**Measured against the binding rules (scripts/rules.json):**
- TRAP-KITOFF (an opening 5.5-12 wide must be < 10 deep): 9.20 → PASS (margin 0.8).
- PROBE-CLOSE (no 5.5 probe centre in a space a returning part closes into): pinch_probe at u 8.9 gives 0 centres; its control on ps1d gives 13 → PASS.
  The returning web rises along the slot axis, so it pushes a finger out rather than shearing it.
- PINCH-5 (pinch_push): 0 mm² → PASS.

**Fix: none in the geometry.**
- Getting the junction under 5 needs the bar slot b < ~1 mm (impossible: the tip block is 3.0 + 2 x 0.15), or a web top at d' >= 14 when pressed (above the face when latched).
- The cheap change is in the tool: latch_checks §5 should judge the kit-off zone (t' >= T_FRONT+0.3) by TRAP-KITOFF (depth < 10 or width > 12) and keep < 5 only for the seated-exposed zone. The seated zone is empty since lane 29.

**Status: ACCEPT-DEVIATION.**
- It is a lead/tool ruling, not a rule change: it meets PINCH-5, PROBE-CLOSE and TRAP-KITOFF.
- No FS change. The CAD lane re-runs the check and quotes "kit-off 5.59 @ depth 9.20 < 10".
- Watch item: any change that lowers the pressed web top by more than 0.8 mm (WEB_FLOOR, STROKE, RIB_LO) would turn TRAP-KITOFF red.
