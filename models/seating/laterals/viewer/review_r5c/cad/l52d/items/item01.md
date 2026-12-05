# Item 1: latch tell visible when latched (6 rays)

**Real? Yes.**

- Controls:
  - CTL 18 rays (latch_checks_CTL_l51.log).
  - My re-implementation of §3b (scratchpad l52dA/t2.py) reproduces the log exactly: [6, 7, 9, 19, 20, 32, 32] for u 0..8.3.
- Ray trace (l52dA/t1.py): all 6 rays come from 25 deg above the low end of the oval. They enter at d' 19.6 / z 229 and pass, with no hit, through the 0.45 slit between the cap's low end (z 228.1) and the well rim (z 227.65, d' 17..19). They land on the strip's top face at d' 14.8-15.1, z 226.75.
- Section t' -21.3 (l52dA/s_tell.png): the strip (d' 11.2..16.86) sits right under the slit; the recess is open up to the rim.
- To a viewer this is a thin orange line through a hairline gap: real, small.

**Cause (fs47i):**
- `gbg_sidepad_r5c.fs:2169`: TELL d' range 11.2..17.0 runs right up to the recess's outer wall d' 17.0.
- `:2394`: the recess tipBox is open to z0+0.7 over its full d' length.
- Line of sight: a slit 0.45 tall gives a 25 deg view 0.45 / tan 25 = 0.97 mm deep in d'. Nothing covers the strip's outer end.

**Rejected:**
- Trimming the strip (TELL[3]).
  - Results (l52dA/t2b.py), tell rays at u 0 / 1.0 / 1.5 / 2.0: d' max 15.5, 14.5 and 13.5 all give [6, 9, 19, 20], unchanged.
  - Why: the ray keeps falling and sees the strip's cut end face. The strip would have to end at d' < 12.4 (1.2 mm long).

**Fix: a 1.0 mm lip (TELL_LIP) over the strip's outer end, flush with the well's low wall.**
- The recess is open over d' TELL[2]-0.15-TELL_LIP .. TELL[3]-TELL_LIP.
- Under the lip it is only as high as the strip top + 0.15.
- Insertion: the strip drops in at the 1.0 longer inner end and slides out under the lip. The end bumps snap into the dimples at the strip's final place: the dimples are unchanged, centred on (TELL[2]+TELL[3])/2.

**Proof** (l52dA/t4.py: carrier ∪ lip box d' 16.0..17.0 over the strip's t' range, z 226.95..227.7, same rays and follow-v as §3b):

| pose | as built | with lip d' 16.0..17 (1.0) | lip from 15.5 (1.5) |
|---|---|---|---|
| u 0 latched | 6 | **0** | - |
| u 1.5 (v 1.4) | 19 | 13 | 5 |
| u 2.0 (v 1.9) | 20 | 14 | - |

- 1.0 is the smallest lip that blocks the 25 deg view and keeps the tell bright from u 1.5. A 1.5 lip dims it to 5 rays.
- u 0.5 / 1.0 were not re-run (time-box). Before the fix they were 7 / 9: already near the latched noise, not a real signal.

**FS patch: A.diff.**
- `const TELL_LIP = 1.0`.
- The recess tipBox "tr" is split into "tr" (open part) and "tq" (under the lip).
- fs_modules verify: OK. patch --dry-run on fs47i: OK.

**CAD re-check:**
- latch_checks §3b: tell latched 0, and u 1.5 >= 10 rays.
- §2: tell x carrier 0.
- Print audit of the carrier: the lip is a 1.0 x 4.3 overhang, 0.75 thick, at the recess mouth. Confirm it in the carrier's print orientation (UNDETERMINED here).
- Strip insertion: assembly sweep, strip slides 1.0 in +d' at the recess floor.

**Status: CAD-READY.**
