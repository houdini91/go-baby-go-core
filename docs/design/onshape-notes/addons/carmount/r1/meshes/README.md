# Car mount meshes, synced from the laptop for LEOS

- `stl_l62/` holds the real-chair and r5c kit STLs that `page4/work/build.py` reads as `CHAIR_DIR`. On the laptop they lived in `<worktree r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/`. They were exported from Onshape Main V17 (side pads r5c). The format is ASCII STL in metres. Right-side duplicates end in " (1)".
- The car estimate STLs are in `../research/cars/estimates/stl/`, the same path they had on the laptop. `build.py` there regenerates them.

Point `CHAIR_DIR` at this folder.
