# Car mount checks: r11concept

Source: `docs/design/onshape-notes/addons/carmount/r1/cadprep/setup/test_r11/export`. Wall time 1672 s. **PASS 5 / FAIL 47 / UNDETERMINED 0** of 52 judged jobs (+1 reference rows).

| check | verdict | measured (gate) | negative control | s | log |
|---|---|---|---|---|---|
| ahead | **PASS** | T0 pos +0: chair front - runner front (car forward): 3.6 (>= 0 (nothing ahead)); T0 pos +25: chair front - runner front (car forward): 28.6 (>= 0 (nothing ahead)); T15 pos +0: chair front - runner front (car forward): 2.0 (>= 0 (nothing ahead)) (+3 more) | T0: chair 25 mm BEHIND position 0: RED; T15: chair 25 mm BEHIND position 0: RED (+1) | 13 | logs/ahead.log |
| backgap | **FAIL** | car S T0: gap at +25 (step room 25.0): 3.0 (0..2.0); car S T15: gap at +25 (step room 25.0): 3.0 (0..2.0); car S T30: gap at +25 (step room 25.0): 3.0 (0..2.0) (+6 more) | round-11 layer set [11.0, 22.0, 44.0]: RED | 13 | logs/backgap.log |
| baseref | **PASS** | export base vs chair_mesh capture, outside the mod zones: 0.845 (< 1.0 mm (tessellation: l62 vs chair_mesh differ by 0.85)) | export base moved 2 mm in x: RED | 15 | logs/baseref.log |
| clash | **FAIL** | T0: key vs base (rides with the chair): 453.6 (<= 1.0 mm3); T15: key vs base (rides with the chair): 479.5 (<= 1.0 mm3); T30: key vs base (rides with the chair): 551.2 (<= 1.0 mm3) | T0: runner L raised 2 mm into the chair: RED | 63 | logs/clash.log |
| drop | **PASS** | T0: drop at +50 from 80 mm, slide back to 0: 0 (<= 1.0 mm3 at every step); T15: drop at +50 from 80 mm, slide back to 0: 0 (<= 1.0 mm3 at every step); T30: drop at +50 from 80 mm, slide back to 0: 0 (<= 1.0 mm3 at every step) | T0: drop at +25 instead (teeth onto the rail heads): RED | 96 | logs/drop.log |
| edges_T0 | **FAIL** | reachable below R1.45: 15267.1 mm (8866 flagged features, 54621.6 mm) | --rmin 3 flags 85084.0 mm vs 54621.6: RED | 374 | logs/edges_T0.log |
| edges_T15 | **FAIL** | reachable below R1.45: 16028.0 mm (7360 flagged features, 46495.7 mm) | --rmin 3 flags 71374.3 mm vs 46495.7: RED | 276 | logs/edges_T15.log |
| edges_T30 | **FAIL** | reachable below R1.45: 16066.1 mm (7298 flagged features, 49374.8 mm) | --rmin 3 flags 75905.6 mm vs 49374.8: RED | 244 | logs/edges_T30.log |
| ligaments | **FAIL** | base, horizontal (runner band x 25..65, z 6.7..19.8): 3.06 (>= 4.0); base, vertical columns (internal skins between two voids): 0.93 (>= 4.0); runner T15, horizontal sections (hole to hole): 0.48 (>= 4.0) (+1 more) | Ø6.6 hole drilled 2 mm from the rear access hole (x 45.0, y 55.8): RED | 46 | logs/ligaments.log |
| pinch_dock_T0 | **FAIL** | PINCH-5: 2768.2 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 667 | logs/pinch_dock_T0.log |
| pinch_drop_T0_L | **FAIL** | PINCH-5: 2606.5 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 972 | logs/pinch_drop_T0_L.log |
| pinch_drop_T0_R | **FAIL** | PINCH-5: 2632.4 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 971 | logs/pinch_drop_T0_R.log |
| pinch_drop_T15_L | **FAIL** | PINCH-5: 2598.0 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 802 | logs/pinch_drop_T15_L.log |
| pinch_drop_T15_R | **FAIL** | PINCH-5: 2649.6 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 616 | logs/pinch_drop_T15_R.log |
| pinch_drop_T30_L | **FAIL** | PINCH-5: 2592.5 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 581 | logs/pinch_drop_T30_L.log |
| pinch_drop_T30_R | **FAIL** | PINCH-5: 2619.4 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 519 | logs/pinch_drop_T30_R.log |
| pinch_slide_T0_L | **FAIL** | PINCH-5: 261.0 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 540 | logs/pinch_slide_T0_L.log |
| pinch_slide_T0_R | **FAIL** | PINCH-5: 255.8 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 519 | logs/pinch_slide_T0_R.log |
| pinch_slide_T15_L | **FAIL** | PINCH-5: 244.3 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 433 | logs/pinch_slide_T15_L.log |
| pinch_slide_T15_R | **FAIL** | PINCH-5: 258.2 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 427 | logs/pinch_slide_T15_R.log |
| pinch_slide_T30_L | **FAIL** | PINCH-5: 265.8 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 273 | logs/pinch_slide_T30_L.log |
| pinch_slide_T30_R | **FAIL** | PINCH-5: 252.2 (<= 0.0 mm2) | overtravel 0.25 mm past the seat (closest point < 4 mm): RED | 307 | logs/pinch_slide_T30_R.log |
| print_chair_base | **FAIL** | PRINT-UNSUP: 3 (<= 0 patches); PRINT-OVH: 212.6 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 3 | logs/print_chair_base.log |
| print_chair_base_ORIG_REF | **REF (FAIL)** | PRINT-OVH: 240.1 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED [reference row, not counted] | 4 | logs/print_chair_base_ORIG_REF.log |
| print_foot | **FAIL** | PRINT-OVH: 81.5 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 34 | logs/print_foot.log |
| print_key_T0 | **FAIL** | PRINT-OVH: 370.9 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 14 | logs/print_key_T0.log |
| print_key_T15 | **FAIL** | PRINT-UNSUP: 3 (<= 0 patches); PRINT-OVH: 2490.5 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 17 | logs/print_key_T15.log |
| print_key_T30 | **FAIL** | PRINT-OVH: 2527.9 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 17 | logs/print_key_T30.log |
| print_layer_11 | **FAIL** | PRINT-OVH: 91.0 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 11 | logs/print_layer_11.log |
| print_layer_22 | **FAIL** | PRINT-OVH: 121.3 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 13 | logs/print_layer_22.log |
| print_layer_44 | **FAIL** | PRINT-OVH: 86.1 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 17 | logs/print_layer_44.log |
| print_runner_T0_L | **FAIL** | PRINT-UNSUP: 3 (<= 0 patches); PRINT-OVH: 2688.6 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 24 | logs/print_runner_T0_L.log |
| print_runner_T0_R | **FAIL** | PRINT-UNSUP: 3 (<= 0 patches); PRINT-OVH: 2688.6 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 25 | logs/print_runner_T0_R.log |
| print_runner_T15_L | **FAIL** | PRINT-UNSUP: 2 (<= 0 patches); PRINT-OVH: 3813.5 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 28 | logs/print_runner_T15_L.log |
| print_runner_T15_R | **FAIL** | PRINT-UNSUP: 2 (<= 0 patches); PRINT-OVH: 3813.5 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 33 | logs/print_runner_T15_R.log |
| print_runner_T30_L | **FAIL** | PRINT-UNSUP: 2 (<= 0 patches); PRINT-OVH: 4067.2 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 46 | logs/print_runner_T30_L.log |
| print_runner_T30_R | **FAIL** | PRINT-UNSUP: 2 (<= 0 patches); PRINT-OVH: 4067.2 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 45 | logs/print_runner_T30_R.log |
| print_spool_0 | **FAIL** | PRINT-UNSUP: 2 (<= 0 patches); PRINT-OVH: 809.5 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 7 | logs/print_spool_0.log |
| print_spool_1 | **FAIL** | PRINT-UNSUP: 2 (<= 0 patches); PRINT-OVH: 836.0 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 6 | logs/print_spool_1.log |
| print_spool_2 | **FAIL** | PRINT-UNSUP: 2 (<= 0 patches); PRINT-OVH: 840.2 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 5 | logs/print_spool_2.log |
| print_spool_3 | **FAIL** | PRINT-UNSUP: 2 (<= 0 patches); PRINT-OVH: 807.6 (<= 50.0 mm2) | 14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8): RED | 5 | logs/print_spool_3.log |
| teeth | **FAIL** | T0: rail heads clear of spool spot faces (+1.5): spots [(-64.62, -59.38), (4.12, 29.62), (83.88, 110.88), (113.12, 114.12)] (no overlap); T15: rail heads clear of spool spot faces (+1.5): spots [(-64.62, -59.38), (4.12, 29.62), (83.88, 110.88), (113.12, 114.38)] (no overlap); T30: rail heads clear of spool spot faces (+1.5): spots [(-64.62, -59.38), (4.12, 29.62), (83.88, 110.12), (113.12, 114.12)] (no overlap) | T0: chair base shifted +12.5 mm (teeth between positions): RED; T0: one continuous rail (-46.88, 83.88): RED (+4) | 32 | logs/teeth.log |
| trap_base_y16 | **PASS** | TRAP-KITOFF: 1.0 (< 10.0 mm) | 7.5 x 40 slot cut at 23.0,16.0,26: RED | 72 | logs/trap_base_y16.log |
| trap_base_y44 | **PASS** | TRAP-KITOFF: 1.0 (< 10.0 mm) | 7.5 x 40 slot cut at 23.0,44.0,26: RED | 59 | logs/trap_base_y44.log |
| trap_runT0_y-33 | **FAIL** | TRAP-KITOFF: 45.0 (< 10.0 mm) | 7.5 x 40 slot cut at 35.0,-33.4,3: RED | 57 | logs/trap_runT0_y-33.log |
| trap_runT0_y-58 | **FAIL** | TRAP-KITOFF: 37.5 (< 10.0 mm) | 7.5 x 40 slot cut at 35.0,-58.4,3: RED | 64 | logs/trap_runT0_y-58.log |
| trap_runT0_y-8 | **FAIL** | TRAP-KITOFF: 45.0 (< 10.0 mm) | 7.5 x 40 slot cut at 35.0,-8.4,3: RED | 43 | logs/trap_runT0_y-8.log |
| trap_runT15_y-33 | **FAIL** | TRAP-KITOFF: 32.0 (< 10.0 mm) | 7.5 x 40 slot cut at 35.0,-33.4,3: RED | 60 | logs/trap_runT15_y-33.log |
| trap_runT15_y-58 | **FAIL** | TRAP-KITOFF: 24.5 (< 10.0 mm) | 7.5 x 40 slot cut at 35.0,-58.4,3: RED | 63 | logs/trap_runT15_y-58.log |
| trap_runT15_y-8 | **FAIL** | TRAP-KITOFF: 35.5 (< 10.0 mm) | 7.5 x 40 slot cut at 35.0,-8.4,3: RED | 65 | logs/trap_runT15_y-8.log |
| trap_runT30_y-33 | **FAIL** | TRAP-KITOFF: 32.0 (< 10.0 mm) | 7.5 x 40 slot cut at 35.0,-33.4,3: RED | 66 | logs/trap_runT30_y-33.log |
| trap_runT30_y-58 | **FAIL** | TRAP-KITOFF: 24.5 (< 10.0 mm) | 7.5 x 40 slot cut at 35.0,-58.4,3: RED | 68 | logs/trap_runT30_y-58.log |
| trap_runT30_y-8 | **FAIL** | TRAP-KITOFF: 45.0 (< 10.0 mm) | 7.5 x 40 slot cut at 35.0,-8.4,3: RED | 58 | logs/trap_runT30_y-8.log |

A PASS counts only with its control RED. UNDETERMINED = blind control, missing part, crash or timeout: never a pass.
canon:   tilts [0, 15, 30]; unmapped []; ignored 1; missing []; constants from roles.json
