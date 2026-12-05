# Car mount: CAD prep plan (lead, 2026-12-04)
Goal: one short Onshape session with few regens, built on frozen numbers.
Lessons from the side-pad retro: 32 agent-hours, of which 8.9 h were regen polling, 10 h churn inside Onshape, 3.7 h API stalls and 3.5 h browser REST.

## Order
1. Freeze the design. Round 12 build plus re-proof (r1/round12) gives the constants in HANDOFF/constants.json. Owner review page, then gate 5. Nothing goes to Onshape before gate 5.
2. Test coupons, printed by the owner in parallel with steps 3–4: rail slide/click with 45° flanks, lock pocket (washers + nut flats), parked-bolt snap, tack well. These are the only numbers that physical tests can change. Feed the results into constants.json before the final push.
3. FS written offline (cadprep/fs): modules form a DAG from day one, each ≤ 40 KB. Constants are generated from constants.json and never retyped.
4. Onshape setup and checks written offline (cadprep/setup): branch plan, kit-only Part Studio with a Derived chair base (no 236-feature chair regen per push), interface sheet measured from local chair STLs, and an acceptance-check runner on STL export. The runner is proven on round-11 meshes first.
5. MCP inner loop, one lane per module in parallel, MCP only, no regens. Each module passes its stub (all tilt × side × position cases in ONE test_feature).
6. Integration: ONE lane, owner signed in to Chrome. Branch carmount-v1 from Main V17, put the modules, add the Derived base plus the kit feature, one settle, postPush, review assembly.
7. ONE export, then the local acceptance checks with controls, then 3 reviewers vs the approved round-12 renders, then a fix pass with ONE more push.
8. Owner review in Onshape. No Main merge without the owner's OK.

## API
MCP: 1,133 left (2026-12-04). Browser REST via the governor (STOP: none, lock free). Budgets: see setup/BUDGET.md.
