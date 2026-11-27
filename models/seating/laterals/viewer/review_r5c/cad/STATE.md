# r5c X state (lane 46, 2026-11-27) - D-sp-020 pod + flush (iii) in GIT ONLY; BLOCKED: Onshape signed out (no scratch build, no push)
git: HEAD = lane 46 commit. FS git = fs46 (below). FS1 = fs37d, PS1 mv 9a607e8a, 47 parts, assemblies untouched.
Scratch kept: SFS c692bf78c876a7921d2c1a94 / SPS ea4d3727f798579d2adb1f0e (named 'SCRATCH lane39', still fs39d).
## fs46 (git, l46/progress.txt)
- Flush: lane 41 (iii) COL_DL loft sections, roll cutters removed; x trim at KIT_XMAX; skin cut C(161.4) as fs39d.
- Pod: podJoin = UNCUT carrier copy x podFrustum (x-axis stadium: base 28x40 t'xz on skin, crown 16x28 at x 164.6, prism to x 150)
  - C(164.5), unioned after the skin cut; podRounds R5..2 (gbgPod); skinD = A surface over the crown (latch selectors).
- Loose pod crumb (8.95 mm3, d' 19.5 t' -19.9 z 244) deleted if <= POD_LOOSE_MAX 12 (gbgPodVol). Seen in stub calls 4-5 ONLY with the
  stub bug below: may not exist in the real build. Check the export for a notch there.
- Catch vars all used (bundles notice-free). No comment-swallowed declarations.
## MCP stub (l46/stub46.fs, 6 calls): pod NOT yet proven. Call 6 ran clean but measured flush-only (stub bug: lazy b0, fixed, not re-run).
  Flush data (call 6, no arm): forward x-plane x loft edge t' -34.5 z 214 -> R0.75 (fails R1.5); t' -29 one >= R1.5; rear corner all >= R1.5.
## Next (in order)
1. Owner signs Onshape in (browser at cad.onshape.com/signin). 2. Optional: 1 MCP run of the fixed stub46 (PROUD, POD ROUNDS).
3. Push fs46 to SFS, settle SPS, fsVar gbgKitErr/gbgSkipped/gbgPod/gbgPodVol/gbgLowR. 4. Then the lane 46 brief steps 3-8.
## Open owner decisions: none new. Forward edge t' -34.5 R0.75 (stub) = report if the real build agrees (not exempt).
## Deviations to record at build: nose 3.9 d', tell strip 4.0, flag lowered 2.0 (D-sp-017); 4 rear-corner edges R0.5-1 (D-sp-020).
## Pitfalls
- Stub: evaluate a query BEFORE copyOf, else later booleans hit the copy too. opBoolean INTERSECTION result is not tracked by input queries.
- 'skin cutter minus frustum' -> NON_MANIFOLD (spandrel faces on the facet plane): add the pod, never spare it from the cutter.
- ANY notice drops the MCP console. The session banner 'reconnect' goes to the sign-in page.
API: MCP 1547 -> 1493 (54 of 60: 6 test_feature + 3 usage); browser: no 429; signed out mid-lane.
