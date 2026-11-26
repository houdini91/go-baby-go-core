# r5c X state (tab lane, after lane 36)
git: HEAD = tab-lane commit. Not pushed. FS git = fs36d. Notes: cad/tabs_l37t/.
Onshape: FS1 = fs36d, PS1 47 parts. Tabs renamed + 4 folders (Chair, Headrest, Pommel, Side pads); r5/scratch tabs deleted.
ONE assembly = "Chair – Assembly" (88a86efd, was Assembly 1): 16 chair/headrest/pommel + 40 side-pad inst, all fixed.
 Side-pad instances + ids + transforms: cad/tabs_l37t/chair_assembly_sidepad_instances.txt. LEFT 20 at identity (seated),
 RIGHT 20 at absolute T = [1,0,0,-0.036498318, 0,1,0,-0.0476221878, 0,0,1,0] m (60 mm out along -t').
 Re-sync after an FS1 push that changes part ids: delete the 40 GBG-SP-* instances, insert the new PS1 GBG-SP parts
 (REST POST .../instances per partId), occurrencetransforms the right-side ones with T (unfix first), Fix all (UI).
Assemblies (final, lead OK): Chair – Assembly 88a86efd (56) + Chair – Assembly (kit off) b6514e54 (16: chair 7, headrest 6,
 pommel 3 from doc 344bce46 v5d0c56ea; all fixed, identity). "Side pads – Assembly r5c" 4aa2e4aa DELETED (0 refs).
 All instance ids: cad/tabs_l37t/assembly_instances_final.txt. Kit-off tab still sits in the Side pads folder (move to Chair).
## Next
1. Lane 37 oval: push, then re-sync Chair – Assembly side-pad instances.
3. Export + run_checks (lane 36 Next 1-3 still open).
## OPEN (owner)
- Lane 36 OPEN list unchanged (collar/button redesign, pin head wall, pin stowage, engrave_face).
- Side pads All parts / Print layout: needs an r5c FS view option. Headrest print_ prefix: FS has no name parameter.
- Pommel colour (external doc) and newer pommel version link. Main PS errors Sweep 3, Fillet 13/14 (not fixed).
## Pitfalls
- Metadata POSTs (rename, appearance) take 20-60 s each server-side while a lane regenerates; run in bg.
- Tab-manager right-click menu stopped opening; drag rows onto an item INSIDE a folder to move into it.
- "SCRATCH lane37 oval" tabs belong to the oval lane.
API: 0 MCP calls (browser only, ~70 REST), no 429.
