# Item 12: edge_probe target list stale for fs47i
**Real?** Yes. The tool is fine; its target list is out of date.
- edge_probe.py has a hard-coded list T (9 targets from lane 30 on ps1d).
- On stl_l51, 8 of the 9 find 0 mesh edges (`edge_probe_l51.log`), so for those the check could not look.
- The one that hits, the "cap edge at the jog R1", is stale too. JOG = 0 since lane 37 (fs47i.orig.fs:2080), and `spread.py` gives 0° within 0.35 mm, so its 4 "edges" (8.7° max) are the facets of a real round.
- The l51 CTL (contact only) shows 2/4 more reachable pressed. The sweep works; the targets are what's stale.
**Cause:** the lane 30 targets came from B-rep names (gbgLowR / named warnings on PS1). fs47i moved the oval (15 x 32) and the seam, and dropped the jog and the flag. The list was never refreshed. checks.md:21 says "update it per round".
**Fix (done here, no skill edit):**
- `cad/l52d/edge_probe_targets_fs47i.json`: 18 targets. These are the 17 LOW-R, swept-reachable clusters in the latch box (S d' > 12, t' -31..-4, z 226..262) on the left carrier and button, from `ks3.log` on stl_l51, plus the old cap-jog target kept as a known reference.
- `cad/l52d/evidence_B/ep_targets.py`: a wrapper that runs the skill's edge_probe.py unchanged, with T swapped in from the JSON. Usage: `[CTL=1] <venv>/python ep_targets.py <stl dir> <targets.json>`.
**Proof:** see the RESULT block below (every new target must find ≥ 1 mesh edge; the CTL must read ≥ the main run).
**For the skill owner:** let edge_probe.py read `EDGE_PROBE_TARGETS=<json>` (5 lines; the same splice as the wrapper). In the CAD lane, rebuild the list from the build's gbgLowR string. After the B.diff instrument patch, that string is in the kit's Finish warning, which is exact B-rep places rather than mesh clusters.
**Status: CAD-READY** (tool and targets). The reachable low-R edges it lists are item 6 (OWNER Q-B2).
**RESULT** (`evidence_B/edge_probe_fs47i_targets.log`, stl_l51): **18 of 18 targets find mesh edges.** The old list found them at 1 of 9.
- Every target is reachable kit on latched (1-14 edges each). Pressed and kit-off reach is higher, e.g. the rear rim at t' -16.3 z 231.6 reaches 12/23 latched and 21/23 pressed.
- The check now LOOKS, and it FAILS on real low-R places (item 6, clusters 1, 3, 4).
- Old cap-jog reference: 4/4 latched. It is a facet artefact (`spread.py`), so drop it in the next list.
- Control (CTL=1, contact only, `edge_probe_fs47i_targets_CTL.log`): 603/890 target-state edges reachable against 529/890 in the main run, and no target or state reads lower. The 30 mm sweep is doing work. **PASS.**
