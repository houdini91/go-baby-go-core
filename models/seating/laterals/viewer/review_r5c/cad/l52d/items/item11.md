# Item 11: small non-deliberate interferences (fork D, l52d)
**Real?** No. These are expected contacts, all shallow. The l51 table flagged them because interfere_l51.json (10:42) was written BEFORE
the skill's interfere.py got its depth-bounded contact rules (file mtime 10:57: `deliberate()` pairs + CONTACT = 0.2 mm penetration).
Every pair below has a rule in that table, and all fall under 0.2.
Penetration = max over the intersection's vertices of max(dist to A, dist to B). Command: `proofs/pen.py stl_l51` (core venv).
| pair (L; R mirrors) | vol mm3 | depth mm | at S (d t z) | rule (interfere.py) |
|---|---|---|---|---|
| button x button spring 1 / 2 | 1.760 / 1.762 | 0.149 / 0.149 | 8.3 -25.3 235.5 / 8.2 -29.1 254.5 | end-coil grip in the button bore |
| bolt x bolt spring | 1.733 | 0.152 | 20.8 0.6 244.0 | end-coil grip in the bolt bore |
| M3 static pin z266 / z222 x wing | 1.120 / 1.095 | 0.085 / 0.085 | 27.8 3.4 265.6 / 27.8 6.2 222.8 | countersunk head on the spot-face |
| carrier x wing | 1.071 | 0.165 | 13.8 6.0 210.7 | contact band (bearing / seam) |
| depth piece x clip ring | 0.645 | 0.031 | -56.7 -6.4 199.9 | contact film |
| carrier x M3 nut z266 / z222 | 0.264 / 0.262 | 0.001 / 0.001 | 11.5 5.2 263.3 / 219.3 | crush-rib press fit |
**Controls (the instrument sees a clash):**
- Button x spring with the spring shifted +/-0.3 in x: depth 0.369 / 0.328 (> 0.2, red). M3 pin x wing +0.3: 4.97 mm3, depth 0.374 (red).
- Known deliberate deeper fits read deeper: carrier x bolt-spring seat 0.293, clip-ring barb x shell 0.449.
- l47's real carrier x wing clash read 9.54 (from interfere.py's own note).
**Cause:** tool version. The run predates the l51 depth rules. Springs and nuts are reference parts (bought / stock, not printed).
The pin-head and nut contacts are coincident by design (depth <= 0.085).
**Fix:** none in the FS. The next CAD lane re-runs the current `interfere.py` on its export. Expect 0 UNEXPLAINED, since all six pairs come back
"deliberate: ..., depth <= 0.2". Not re-run here on stl_l51: the full run takes 19 min for the exposure pass. The classification above
follows the script's own rule table and kind() mapping, read by hand.
**Watch (not a fail):** carrier x wing at 0.165 is the deepest printed-on-printed contact, 0.035 under the gate. If the CAD build moves it past 0.2, that is a clash.
**Status: ACCEPT** (expected contacts, depth 0.001-0.165 against CONTACT 0.2). No owner question.
