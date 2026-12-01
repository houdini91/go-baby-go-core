# Lane 52 brief: push fs47i to FS1 so the owner can see it in the review assembly (r5c X)
Owner asked (30 Nov): "get it to the review line so i can see the assembly". You are the ONLY Onshape editor. ONE regen.
Read: skill gobabygo-onshape-cad SKILL.md + references/api-budget.md; cad/STATE.md; cad/l50/BRIEF.md (steps 2-4, binding rules, the 6 pre-existing errors); cad/l49/progress.txt (UI-editor hunk route + revert) ; cad/l51/progress.txt.
Facts: git FS = fs47i sha 84fe00ce...e370 (do NOT change it). Governor gate fs1 = PASS (mcp + scratch recorded). FS1 = fs47h (405ab658...). Scratch built fs47i clean: 47 parts, only Sweep 3 + Fillet 13/14/15/18 in ERROR (Sketch 33 now a warning), no kit error.
Steps:
0. governor status (STOP none, lock free); check sign-in by one UI look. Budget <= 30 REST, 0 MCP. window.LANE='l52'.
1. Push fs47i to FS1 via pushFS (byte-checked, gated) or the l49 UI-editor hunk route; sha after reload == 84fe00ce.
2. Open PS1 alone; wait for its regen in the background (bg() + wait_result.sh, <= 45 min cap, no model polling). postPush(PS1): OK = only the pre-existing Main errors by name, gbgKitErr empty, part count stated. Else revert FS1 to fs47h (sha-checked) within 2 min and report.
   Any 429/5xx/504: STOP. If FS1 already holds fs47i and PS1 has not finished: leave FS1 as is (the regen may finish server-side), report; do not retry.
3. Open Chair - Assembly (e/88a86efd05bd47afe857cda0): 56 instances, 0 missing, kit shown; kit-off assembly (b6514e54...) 16 instances. Screenshots of both (owner's angles: parent-side latch close-up, collar top, front, full chair) into cad/l52/shots/.
4. Leave the assembly tab open on a good view for the owner. STATE.md, ACCEPTANCE (lane 52 block: FS1 = fs47i, PS1 regen time), commit locally. No git push, no version, no merge.
Report: FS1 sha, PS1 regen time, postPush verdict, assembly counts, shot paths, governor line.
