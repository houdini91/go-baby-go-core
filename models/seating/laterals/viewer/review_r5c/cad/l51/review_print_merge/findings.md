# r5c X l51 review: print_merge (fs47i, cad/stl_l51) - saved by lead from the reviewer's report
NOT merge-ready: 2 blockers, 6 should-fix.
1 BLOCKER: merge content != built CAD. git FS = fs47i; FS1/PS1 still fs47h; stl_l51 from SCRATCH; no HI carriers exported (fs47i changes HI collar start -35); HI plug sweep UNDETERMINED; 11 FAIL rows in ACCEPTANCE.
2 BLOCKER: r5c-docs say M5x20 static pins (what_it_is.md:22, connect_release.md:12, safety.md:22); CAD/BOM = M3x20 DIN 7991 + M3 nut. --check 48 problems; docs branch 44 commits behind, merge-tree conflicts PRINT_GUIDE.md, BOM_r5c.md; --check rewrites tracked PDFs.
3 SHOULD: carrier upright: 920 mm2 support on part (latch-cavity 0deg roofs 13.7-16 wide at S(11.4,-23.8,258.7), (19.5,-12.6,240.4/252.5), (12.6,0.1,257.7)); l14 had 98. Fix 45deg/teardrop roofs.
4 SHOULD: button audited in wrong orientation (7 regions). Stated -t' face down: 1 region, front face floats 3.0 above bed, only lugs (13.5 mm2) touch for a 28.7 tall part. Fix: lug undersides flush with -t' face.
5 SHOULD: interference pairs are expected contacts (max penetration 0.001-0.165; control 9.54). Add to interfere.py deliberate(). M3 nut pocket has no crush ribs though PRINT_GUIDE step 2 claims them.
6 SHOULD: BOM/PRINT_GUIDE stale: spring count 2 vs 3/carrier (16+8 vs 24), old 37deg button, M5 static pins, sleeves 19.4/14.5 vs 16.5/14.3; PRINT_GUIDE has TF tell flag, one spring, 12x24 stadium, collar-top window, step 9 two M5 nuts vs BOM one, stale headers.
7 SHOULD: carbon-pin skin 1.00 and channel skin 1.00 < 1.2; channel THROUGH at t' 9 likely artefact (UNDETERMINED).
8 SHOULD: branch weight: 1406 files 126 MB (499 .log, 22 .stl, 3 .pkl, 4 geodata.json), history blobs 309 MB; headrest gauge (a6bec8e) off-topic; untracked stl_l51/stl_l47/pkl need .gitignore.
9 NIT: bolt 3.3 mm2 at 43.1deg; pad shell 93 mm2 internal UNDETERMINED; left carrier + buttons non-manifold; button bridge 10.17.
Fine: |x| 161.40/161.59; hardware real stock; one spring type (Lee CI 012EG 13 M); bolt/tell/clip/depth no support; wing socket 1 outside region; fs47h->fs47i diff clean (stale nose comments ~l.2859).
Scripts/logs: audit_pm.*, carrier_ctl.*, mesh_ck.*, interf_depth.* in this folder.
