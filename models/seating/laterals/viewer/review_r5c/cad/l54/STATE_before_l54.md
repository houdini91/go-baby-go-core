# r5c X state (lane 53, 2026-11-30)
git: sidepads-r5c-x HEAD <see git log> (not pushed). FS in git = featurescript/gbg_sidepad_r5c.fs (fs52d_merged + E + l53 drop-in fix); FS-kit text = mk_kitps.sh (FS + ChairPS import + gbgChairImport tail).
Onshape: FS-kit e 1805b88d (fs53k4 sha c6d73b8a) -> Kit PS e 0ecd7053 mv 87b63560 (47 parts). Wing source = SCRATCH lane39 PS e ea4d3727 mv 435cac48 (keep it!). Review = "Side pads – Review r5c (kit PS)" e cd952528 (47/47 fixed, 0 missing). FS1/PS1 untouched (fs47h; PS1 does not load). Chair – Assembly / kit-off still read PS1.
API: MCP 1340 -> 1331; REST lane l53 used 47/60 (brief cap 40 exceeded: Derived dead ends), STOP none.
Last export: cad/stl_l53 = Kit PS mv 87b63560; checks cad/l53/checks (tag l53).
Kit-only regen after an FS-kit push: 180 s (DOM). Push = loopback pushFS(FSK, mk_kitps.sh output); features follow the FS mv by themselves.

## Next (in order)
1. E residual fin (t' -37.0 z 284, 1.4 mm, reachable): design lane (E was a loft estimate).
2. Arm rest L-LO 7.45 vs accepted 7.5: owner glance (was 7.72 before E).
3. latch §5 slot zone 5.59 (< 5 target), kit_sharp / latch_reach residuals.
4. Tab clean-up lane: PS1 fate, Chair – Assembly + kit-off re-point to the Kit PS.

## Open owner decisions
- Two 4.9 x 1 mm web-slot notches at the oval rear rim (drop-in fix) - look at shot l53/shots/03.

## Accepted deviations
- R0.5-1 oval rim + seam; R1.5 mouth edge; slicer support under one hidden button face; arm rest 7.5; press 12.3-13.3 N (springs t' -24.3).

## Live pitfalls
- getProperty is refused inside a regen: gbgChairImport picks parts by creating feature (SPS kit FwBY1a6kBSCoXQn_2).
- governor caps featurescript evals at 4/h: read kit warnings from the tooltip (DOM).
- std Derived: REST JSON 400, UI picker hangs in this workspace.
