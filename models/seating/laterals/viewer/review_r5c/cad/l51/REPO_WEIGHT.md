# Branch weight: bulky tracked files (owner decides; nothing removed)

Measured 2026-11-30 by the l51 docs lane on `laterals-r5c-x` (print_merge review #8). Nothing was deleted or rewritten here;
`review_r5c/.gitignore` now keeps the new local exports (`cad/stl_l*/` except README, `cad/l47/render/*.pkl`) out of git.

Branch vs `main` (merge-base 48ff73e): 1399 files added, 126 MB in the working tree (AM files, `du -b`); 499 of them `.log`
(1.5 MB in total, none over 1 MB). The object store is 265 MiB (`git count-objects -vH`, loose objects, shared by all worktrees).

| Size | File (under models/seating/laterals/viewer/) | Kind |
|---:|---|---|
| 15.9 MB | review_r5/final/strength_work/cases_zero.pkl | pkl |
| 15.9 MB | review_r5/final/strength_work/cases_cad.pkl | pkl |
| 2 KB | review_r5/final/strength_work/slices_zero.pkl | pkl |
| 8.7 MB | site/geodata.json | geodata |
| 7.2 MB | options/geodata.json | geodata |
| 3.6 MB | exhaust/geodata.json | geodata |
| 7.5 MB | review_r5c/cad/l22/left_wing_grown_E8.stl | STL |
| 2.7 MB | mock5b/main_carH.stl | STL |
| 1.9 MB | mock5b/main_wing.stl | STL |
| 1.7 MB | r5mesh/nose_arm_r5_S.stl | STL |
| 1.7 MB | r5mesh/nose_arm_r5_L.stl | STL |
| 1.2 MB | r5mesh/option_wing_r5_W1closed.stl | STL |
| 1.1 MB | r5mesh/wing_r5.stl | STL |
| 1.1 MB | r5mesh/work/wing0_fixed.stl | STL |
| 1.4 MB | review_r5/hookdrop/work_wing_slices.json | json (not geodata) |
| 1.4 MB | review_r5c/cad/l19/pinview_before.png | png |

Also on the branch and off-topic for the side pads: a6bec8e (lane 14 rod-cutting gauge; it changes
`models/seating/headrest/` README, generator, PNG and STL).

Options for the owner: (a) keep as is; (b) `git rm --cached` the pkl / geodata / work STLs in a later commit and add them to
the .gitignore (history keeps the blobs); (c) squash or filter the branch before the merge into main (history rewrite: the
owner's call only).
