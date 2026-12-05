#!/bin/bash
# REVIEW 2 gate-3 re-runs on the APPROXIMATE concept meshes. Logs in logs/.
PY=models/seating/laterals/viewer/.venv/bin/python
S=docs/agents/skills/gobabygo-design-cycle/scripts
mkdir -p logs
for d in 0 10 20 30; do
  timeout 1200 $PY $S/assembly.py meshes/asm_$d --moving wedge --fixed rail_l,rail_r,footbar --dir 0,0,1 --ctl-offset 0,0,-0.6 --concept "R2-A wedge $d" > logs/asm_$d.log 2>&1 &
  timeout 1200 $PY $S/assembly.py meshes/asm_${d}_rot --moving wedge --fixed rail_l,rail_r,footbar --dir 0,0,1 --ctl-offset 0,0,-0.6 --concept "R2-A wedge $d ROTATED 180 (must FAIL)" > logs/asm_${d}_rot.log 2>&1 &
  timeout 1200 $PY $S/printcheck.py meshes/print/wedge_$d.stl --units mm --up 1,0,0 --concept "wedge $d on its side" > logs/print_$d.log 2>&1 &
done
timeout 1200 $PY $S/printcheck.py meshes/print/wedge_30_sq.stl --units mm --up 1,0,0 --concept "wedge 30 square channels on its side" > logs/print_30_sq.log 2>&1 &
timeout 1200 $PY $S/printcheck.py meshes/print/wedge_30.stl --units mm --up 0,0,1 --concept "wedge 30 upright (bottom on bed)" > logs/print_30_upright.log 2>&1 &
wait
# kit-off traps (sequential: heavier)
timeout 1200 $PY $S/probe.py trap meshes/foot --fixed foot,rail --box=-40,-22,-22:12,22,22 --step 0.75 --into 1,0,0 --ctl-at=-28,0,0 --concept "rail end in foot, axial, box 0-12 inside the foot face" > logs/trap_foot_axial.log 2>&1
timeout 1200 $PY $S/probe.py trap meshes/foot --fixed rail --box=14,-14,-12:60,14,24 --step 0.75 --into 0,0,-1 --ctl-at 40,0,10 --concept "rail top T-slot beyond the foot, from above" > logs/trap_groove_top.log 2>&1
timeout 1200 $PY $S/probe.py trap meshes/foot --fixed rail --box=14,-24,-14:60,14,14 --step 0.75 --into 0,1,0 --ctl-at 40,-10,0 --concept "rail side T-slot beyond the foot, from the side" > logs/trap_groove_side.log 2>&1
timeout 1200 $PY $S/probe.py trap meshes/jaw --fixed jaw,rim --box=-40,-25,-45:40,25,20 --step 0.75 --into 0,0,1 --ctl-at 0,10,-60 --concept "jaw throat, no shim, 2.0 rim, from below" > logs/trap_jaw_below.log 2>&1
timeout 1200 $PY $S/probe.py trap meshes/asm_0 --fixed footbar,rail_l,rail_r --box=-100,-175,-25:100,-60,40 --step 1.0 --into 0,0,-1 --ctl-at 0,-150,20 --concept "empty deck landing (wedge off), from above" > logs/trap_landing.log 2>&1
echo done
