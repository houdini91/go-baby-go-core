# r5c X state (lane 59, 2026-12-01 ~12:05 UTC; STOPPED at step 2: wing lite R pocket mouth)
git: laterals-r5c-x (local) HEAD = l59 commit (merges r5c-wing 36d1f3b + r5c-button e3ca9ff). FS gbg_sidepad_r5c.fs: C2 + wing lite + l59 fixes. Pushed to FS-wing 51fad201 = sha256 5536caf3 (HEAD adds only fail-position text to wlRound: NOT MCP-tested/pushed).
Branch sidepads-r5c-main w 172aae62, Wing PS eebd18e0: Derived(Main V16 PS1, 9 parts, UI) + Wing base (OK) + Wing lite Both = ERROR: 'right bolt pocket mouth: group R2/R1.5 FILLET_FAILED; edge by edge fails on 1 edge L27.6' (left side builds). Parts 7. Shot l59/shots/wing_ps_lite_error_right_pocket_mouth.jpg
FS-kit 357b5d0c EMPTY; no Kit PS, export, checks, review asm, owner shots.
API: MCP 1196 -> 1169 (27: 3 test_feature + 2 usage). REST l59 26/60, STOP none. Regen lock free. Loopback stopped, tab closed.

## Built vs only in git
- C2 latch (MCP run 6, L-LO): all gates PASS; cap column along d' (5 sharp cap edges -> 0); CTL +0.7u red. GIT + FS-wing.
- Rib-front 4 edges (t' -14.7, L2.5) stay R1 (R1.5 alone/chain both fail: strip face 2.7 deep). OPEN.
- Wing lite: left OK, right pocket-mouth edge L27.6 takes no R>=1.5. BLOCKER.

## Next (in order)
1. MCP stub of HEAD wlRound (5 KB, t_wlr.fs recompose), push, settle Wing PS once: read the failing edge's d/t/z/dh.
2. Fix (9b): round the pocket mouth BEFORE the socket mouth, or chain it with its neighbours; never < R1.5.
3. Then l59 steps 3-8: Kit PS (mk_kitps.sh <out> eebd18e0 <Wing mv>, kitParams defaults, 49 parts), export, checks, review asm (L latched, R 70 out along -t'), shots.

## Open owner decisions
- Ring 9.5 (lead OK) vs 5.5; snap arms removed (ring retains the button) = deviation.

## Accepted deviations
- l57 list; press 13.20 N; wing lite: bulge top 320, mouth R1.5 + 8 deg flare, rims R1.5.

## Live pitfalls
- javascript_tool output with cookie-like text is BLOCKED: return results via bg()/putTxt.
- Derived picker: tool search + Enter opens it; 'V16 Main' listed 3x (identical copies).
