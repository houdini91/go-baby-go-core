# Lane 51 brief: build-verify fs47i in the SCRATCH, export from scratch, checks, shots (r5c X)

You are the ONLY Onshape editor. ONE regen at a time. Do NOT touch FS1 or PS1 in this lane.

## Read first
- Skill gobabygo-onshape-cad: SKILL.md, references/api-budget.md (governor).
- cad/l50/BRIEF.md (context, check list, binding rules), cad/l50/progress.txt (what happened: forced scratch regen -> 504 + STOP), cad/STATE.md.
- r5c-clean/BRIEF_COMMON.md, HANDOFF/constants.json. ACCEPTANCE: review_r5c/ACCEPTANCE.md.

## State at dispatch (30 Nov, owner just signed in again)
- Governor: STOP none, lock free; l50 used 9/60.
- Scratch FS c692bf78c876a7921d2c1a94 holds fs47i (sha 84fe00ce... checked by l50). Scratch PS ea4d3727f798579d2adb1f0e: lead opened it in tab 693427756 - viewport shows geometry, feature list still "Loading" (Features 0). Unknown whether last night's forced regen settled.
- FS1 = fs47h, PS1 untouched. Leave both alone.

## Steps
1. Let the scratch PS finish loading in the UI. Watch with a background script/page watcher (not model polling); cap 30 min. Then read feature states once: expect 236-ish features, 47 parts, no ERROR (record the 6 pre-existing Main errors by name if present: Sweep 3, Sketch 33, Fillet 13/14/15/18), gbgKitErr empty.
   If it never loads in 30 min, or errors, or any 429/5xx: stop, report (lead will move to the kit-only Part Studio).
2. postPush on the scratch (no new push - the bytes are already there) so the governor records the scratch pass for 84fe00ce. If postPush needs a push to record, use `governor.py record scratch <fs> --verdict 'OK ...' --lane l51` with the postPush verdict text.
3. ONE export batch from the SCRATCH PS (export_cache.py) of kit parts + both wings + whatever run_checks.sh needs, into cad/stl_l51/. Note in a README that the source is the scratch PS on fs47i.
4. run_checks.sh (OLD=cad/stl_l47 for kit-part comparison, GBG_NC_STL as l50 found). Full list from l50 BRIEF step 5. Every check needs its control red.
5. Shots from the scratch PS in the browser (cad/l51/shots/): owner's angles (r5c-clean/audit/shots), front, kit-off view if the scratch has it (else skip and say), button close-up, collar front, latch section. Also local renders from STL if the skill has a renderer.
6. Update review_r5c/ACCEPTANCE.md (lane 51 block, source = scratch), STATE.md (<=2 KB). Commit locally. loopback.sh stop.

## Binding
As l50 BRIEF. Any 429/5xx -> stop, no retries, never clear STOP. Never type credentials; signed out -> report BLOCKED. No git push, no Onshape version, no merge. Design-level problems -> report (gate 6), do not fix.

## Report
Table: check / number / target / PASS-FAIL-UNDETERMINED / command + log; scratch load time; part count; export path; shot paths; governor line; MCP start->end; open items.
