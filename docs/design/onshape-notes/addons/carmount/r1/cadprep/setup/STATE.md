# carmount r1 CAD state (lane --, 2026-12-04 --:-- UTC)
<!-- OVERWRITE at every commit point; <= 2 KB (wc -c). Ids: ONSHAPE_PLAN.md §4. Detail: lane dirs. -->
git: research tree (no repo) | FS in r1/cadprep/fs/ = <files> (built? mv).
Onshape: doc 3dffc9f60676d33d64824a88, branch carmount-v1 W <--> from V17 c3f304eec5c9de8b1d78a4a3 (Main untouched).
Ids: chair PS@V17 1c89007ad952836e45a389e2 (U1 confirm) base partId <J/H?>; KIT <--> mv <--> (<n> parts); studios const <-> geom <-> chairmods <-> runner <-> back <-> spool <-> features <->; REV <-->, KOFF <-->; View cfg EXPORT_ALL/REVIEW_T0/T15/T30/DROP/KITOFF <ids>.
API: MCP 1133 at prep -> <now> (lane used <n>); governor: <`governor.py status --lane lNN` line>.
Scratch elements alive: none.
Last export: <stl dir> = KIT mv <8>; checks <out dir> tag <t>: PASS n / FAIL n / UNDET n.

## Built vs only in git
1. modules (constants geom chairmods runner back spool features): MCP PASS <hash8 each> | NOT STARTED
2. branch + kit PS + Derived + features: NOT STARTED
3. review / kit-off assemblies: NOT STARTED
4. milestone export + run_cm_checks: NOT STARTED

## Next (in order)
1. Round-12 re-proof PASS (builder), incl. the x-axis bore resolution (INTERFACE.md).
2. Owner: OWNER_ACTIONS.md 1-4 (sign in, coupons, hardware).
3. L1 x4 (parallel) -> L2 -> L3 -> L4 -> fix pass (one push) -> owner review.

## Open owner decisions
- U3: what the x-axis Ø6.16 bore at y -17.77 is for (and can it move/fill in the runner bands).
- Coupon results -> constants (OWNER_ACTIONS.md).

## Accepted deviations
- none yet

## Live pitfalls (<= 5)
- API: OK. Chrome: <signed in | out since>. Disk nearly full: delete canon/ after each check run.
- postPush reads `gbgKitErr`: the FS must write kit failures there.
- trStartF needs the EXPORT_ALL configuration for the export.
