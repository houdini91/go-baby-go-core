# sidepads r5c-flush-oval: DESIGN -> CAD handoff (2026-11-26 23:00 UTC) - GO (owner directed, D-sp-012 CLOSED)
Gate 5: (1) owner directed GO (D-sp-012 CLOSED); (2) CAD must fix the pre-existing
child-side lip spot (d' 2.8, t' -17.1, z 236), same as today - fix it in CAD, re-run 3 seeds; (3) owner-eye renders not made.
Proofs: concepts/A1/PROOFS.md (approx meshes), concepts/B/PROOFS.md (forces + stall PASS, controls red), concepts/A2 REJECTED.
Constants (DRAFT): HANDOFF/constants.json. Part D (static pin M3 at t' +5): paper ESTIMATE, needs the CAD plug sweep >= 2.0.
Acceptance on the built export: run_proofs.py concepts/A1/proofs.json + B/proofs.json; pinch 3 seeds 0 mm2; R1.5; D3b 0; |x| <= 165;
plug >= 2.02x at t' -11.8/-13.27; assembly through the stadium; print audit; tell strip + flag visibility; renders from the owner eye point.
NOT decided: groove radius 3 vs 4; bulge fade lengths; tell-flag window move to t' -26..-23.
