# r8 safety: probe commands for gate 3 (these go with proposal.md)

`SK=docs/agents/skills/gobabygo-design-cycle/scripts`. `<D>` is the gate-3 concept STL dir: ASCII STL in metres, chair frame, with boxes in mm. Concept parts are APPROXIMATE. Each run must show its built-in control red; otherwise the result is UNDETERMINED.

| id | command | pass |
|---|---|---|
| S1a | `pinch.py <D> --moving base,left_arm_rest,right_arm_rest --fixed key,wedge,ext_*,seatback_proxy,spools --push 0,-0.087,-0.996 --travel 140 --keep <outside designed contact>`. Repeat at 10/20/30° with the push rotated about X by the tilt | 0 mm² |
| S1b | `probe.py close <D> --moving base --fixed key,wedge --dir 0,-0.087,-0.996 --box <rail mouth ±20 around the key top>` | 0 centres |
| S2 | `pinch.py <D> --moving ext_N --fixed ext_N-1 --push <stack axis> --travel 30 --keep <grip faces>` | 0 mm², or the owner answers Q-a |
| S4 | `probe.py trap <D> --fixed wedge_L,wedge_R,seatback_proxy --box <between the wedges> --into 0,1,0` (kit on; the chair-out state too) | depth < 10 |
| S5a | lock slot, kit off, no slider: `probe.py trap <D> --fixed base --box -8,<rail floor y>,52:8,<child face y>,132 --into <−rear-plane normal> --ctl-at <...>` | depth < 10 (5.5 wide today: expect FAIL) |
| S5b | rail, sockets, zip-tie / screw points: the same tool, one box each, `--into` along the opening axis | depth < 10 |
| S5c | H13 rerun on the new base: `probe.py trap <D> --fixed base --box 30,-48,-2:60,-18,22 --step 0.5 --into 0,0,-1` | report (Q2) |
| S6 | key/wedge stack left on the seat back: `probe.py trap` over the nut pocket and screw heads; edge-radius audit | depth < 10; R ≥ 1.5 |
| K1 | Over-stack: BOM screw at max stack + 1, thread engagement (paper + `assembly.py`) | 0 engaged; ≥ 5 mm at each allowed stack |
| K2 | `assembly.py <D> --moving wedge_θ_rot180 --fixed base --dir 0,-0.087,-0.996` and the L/R mixed pair | FAIL, overlap ≥ 5 mm |
| G1 | back gap per angle × stack × 13 cars (section) | ≤ 2 mm; never 5–12 |
| B1 | knee to wheel rim at overhang o, per car (r2 `body_cars.py` with the hip shifted by −o) | ≥ 25 mm, or the wheel off |
| T1 | pitch: pivot y = −90 + o vs CG (5y P95 y −50, z 201 + stack); rear-bolt tension at 1 g static and at 0.5 g; `strength.py` at 60 °C | ≥ 2×; static sustained ≤ creep allowable |
| T2 | front-edge deflection, 2 × 25.6 kg on y −90 | ≤ 2 mm |
| C1 | coupon: M6 + Ø20 washer through 16 mm PETG and the deepest stack, torque, then 70 °C for 8 h, then cool and re-check | play ≤ 0.5 mm, no cracks |
