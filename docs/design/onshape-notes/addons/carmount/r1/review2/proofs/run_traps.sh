#!/bin/bash
# Kit-off trap probes, corrected boxes (>= 14 mm of open air around the parts so a 12 finger can sweep the box edges;
# the axial cap box ends 12 mm inside the foot face, per safety r2). Logs in logs/.
PY=models/seating/laterals/viewer/.venv/bin/python; S=docs/agents/skills/gobabygo-design-cycle/scripts
timeout 1200 $PY $S/probe.py trap meshes/foot --fixed foot --box=-46,-32,-32:-16,32,32 --step 0.75 --into 1,0,0 --ctl-at=-28,0,0 --concept "rail end in the foot, axial, box ends 12 inside the foot face" > logs/trap_foot_axial.log 2>&1
timeout 1200 $PY $S/probe.py trap meshes/foot --fixed rail --box=14,-30,-30:60,30,40 --step 0.75 --into 0,0,-1 --ctl-at 40,0,10 --concept "rail top T-slot beyond the foot, from above" > logs/trap_groove_top.log 2>&1
timeout 1200 $PY $S/probe.py trap meshes/foot --fixed rail --box=14,-40,-30:60,30,30 --step 0.75 --into 0,1,0 --ctl-at=40,-10,0 --concept "rail side T-slot beyond the foot, from the side" > logs/trap_groove_side.log 2>&1
timeout 1200 $PY $S/probe.py trap meshes/asm_0 --fixed footbar,rail_l,rail_r --box=-125,-185,-40:130,-100,45 --step 1.0 --into 0,0,-1 --ctl-at 0,-150,20 --concept "empty deck landing at the foot bar (wedge off), from above" > logs/trap_landing.log 2>&1
echo fin
