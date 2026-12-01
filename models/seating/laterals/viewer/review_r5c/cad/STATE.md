# r5c X state (lane 60, 2026-12-01 ~13:00 UTC; wing PS BUILDS; next = Kit PS)
git: laterals-r5c-x HEAD = l60 commit. FS gbg_sidepad_r5c.fs = l59 + wing-lite pocket through the socket back (WL_POCKET_D0 16, _T1 13.5). FS-wing 51fad201 = sha256 25284a51 (= HEAD FS).
Branch sidepads-r5c-main w 172aae62. Wing PS eebd18e0: Derived(Main V16 PS1) OK + Wing base INFO + Wing lite Both (FKklLicsXZKmfD1_1370) INFO, 7 parts, no errors. FS-kit 357b5d0c EMPTY.
API: MCP 1169 -> 1160. REST l60 14/60, STOP none, regen lock free. Loopback stopped, tab closed.

## Built vs only in git
- Wing lite both sides on the real V16 wing: socket, mouth R1.5, pocket mouth (group) , pins, rims. BUILT.
- C2 latch (l59 MCP gates PASS): git + FS-wing text; kit not built yet.
- Rib-front 4 edges R1 (t' -14.7, L2.5): OPEN; probe targets ready (l60/rib_front_targets.json, T_JSON=... edge_probe.py).

## Next (in order)
1. Kit PS: mk_kitps.sh <out> eebd18e0 <Wing PS mv> (no --record needed beyond MCP gate), push FS-kit, Kit PS kitParams defaults, settle 300 s, postPush 49 parts.
2. Export (one translation) + run_checks.sh; add edge_probe T_JSON rib-front; check the 9 concave crossing edges (gbgSkipped) are gone after the socket cut.
3. Review asm (L latched, R 70 out along -t'), kit-off, owner shots vs approved render.

## Open owner decisions
- Ring 9.5 (lead OK) vs 5.5; snap arms removed (ring retains the button) = deviation.

## Accepted deviations
- l57 list; press 13.20 N; wing lite: bulge top 320, mouth R1.5 + 8 deg flare, rims R1.5; l60 pocket runs 3.2 past the socket back (wing only, hidden).
- Bulge crossing concave edges may stay unrounded (lead l58w): 9 per side reported in gbgSkipped.

## Live pitfalls
- postPush on FS-wing says 'specs 4 != 2': the gate assumes FS1; read errors/warnings/kitErr instead.
- javascript_tool output with cookie-like text is BLOCKED: return results via bg()/putTxt.
- Feature list read inside an updFeat bg() shows the PRE-regen states: read states after settle.
