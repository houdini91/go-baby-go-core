"""Assemble chair_facts.json from measured.json + child_cg.json + the hole inventory (B-rep values from
chair_mesh/chair_bodydetails.json via addons/laterals/tools/hole_inv2.py, confirmed on the l62 mesh by z-sections)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(f"{H}/measured.json")); k = json.load(open(f"{H}/child_cg.json"))
F = {
 "meta": {"date": "2026-12-01", "gate": "carmount r1 gate 1 (chair facts)", "frame": m["units"],
          "source_stl": m["source_dir"], "stl_units": "ASCII STL in metres, scaled x1000",
          "chair_version": "l62 review export (chair Main V16 parts + sidepads r5c branch); base/arm-rest geometry identical to Nov-17 Main tessellation (hole sections match)",
          "b_rep_source": "<laptop-notes>/chair_mesh/chair_bodydetails.json (Main, 2026-11-17)"},
 "envelope": m["envelope"] | {"note": "y max 159.9 is the headrest-receiver lens on top_back (z 330-391); plain back rear is y 110+0.0875z (=144 at z 390)"},
 "footprint": {k2: v for k2, v in m["footprint"].items()} | {
     "note": "one flat plane z=0 shared by base (x+-92.1) and both arm rests (x 60.1-165 / mirrored); base/arm-rest seam at x +-80 (0.14 gap at z 0.2). Footprint is a trapezoid: x +-164.8 at the front (y -90), +-152 at y 60, chamfered rear corners to x +-80 at y 110."},
 "seat": {"seat_top_z": 20.0, "pan_thickness_at_bolts": "16 mm plastic under the Ø20 counterbore floor (z 0-16)",
          "seat_top_recesses": ["pommel saddle recess 1.5 mm, front centre (z 18.5 at y -88..-70)", "bolt counterbores Ø20/Ø30 to z 16"],
          "back_front_plane": "y = 90 + 0.0875 z (5.0 deg recline from vertical), valid z ~60-390 at x 0; seat/back junction fillet (y 72 at z 25, 89 at z 40)",
          "seat_to_back_angle_deg": 95.0,
          "back_rear_plane": "y = 110 + 0.0875 z, z 0 to ~330 at x 0 (base, mid_back, top_back); x +-37.5 to z 390",
          "rear_protrusions": "headrest receiver lens x +-29, z 330-391 to y 157-160; nothing else behind the rear plane"},
 "holes_bottom": {
   "bike_pattern_M6": {"positions_xy": [[-45, -33.4], [45, -33.4], [-45, 54.5], [45, 54.5]],
       "spacing_x": 90.0, "spacing_y": 87.9, "pattern_centre_xy": [0, 10.55],
       "hole": "Ø6.3 through z 0-16 (x -45: 1 mm 45° chamfer z 15-16 into the cbore floor)",
       "counterbore": "Ø20 from the SEAT TOP (z 20) down to floor z 16 (4 mm deep), 1 mm 45° floor-corner fillet/chamfer z 16-17, 1 mm top chamfer",
       "underside": "plain Ø6.3 exit in the flat z 0 face; NO countersink or pocket below",
       "fastener_reading": "M6 bolt dropped in from the seat side, head (+washer up to Ø20) in the counterbore, nut/thread below in the mount; plastic grip 16 mm"},
   "centre_M6": {"xy": [0, 34.5], "hole": "Ø6.3 through z 0-15, 1 mm chamfer", "counterbore": "Ø30 from the seat top to floor z 16 (4 mm), Ø32 top chamfer"},
   "pommel_M3": {"xy": [[0, -45], [0, -60], [0, -75]], "hole": "Ø3.5 z 2.4-18", "underside": "hex nut pocket ~5.5 AF x 2.4 deep",
       "status": "USED by the pommel (M3x25 csk from above; screw tips end flush with z 0). Must stay flat/clear below: pommel README 'nothing sticks out under the seat, where the tilt mechanism is'."},
   "armrest_M5_nut_slots": {"xy": [[72, -75.8], [-72, -75.8], [72, 36.7], [-72, 36.7]], "size": "4.5 x 8.2 open on z 0, ~7.5 deep, 60° roof",
       "status": "USED: nut drop slots for the base<->arm-rest M5 bolts (horizontal, z 10). Cover = nut can't fall out, but blocks re-access."},
   "rod_channels": {"xy_at_z0": [[59.3, 100], [-59.3, 100], [108.5, 92.5], [-108.5, 92.5]], "size": "Ø6.3 teardrop, slanted with the 5° recline",
       "extent": "base ones z 0-149 (into mid_back), arm-rest ones up the pillar to z ~389", "status": "open below, unused in CAD, purpose unknown (skeleton rods?)"},
   "strap_slots": {"armrest_front": "3 x 30 along Y at x +-94.9 and +-109.1, y -67.5..-37.5, through the 20 mm arm-rest floor",
       "armrest_rear": "3 x 30 at 45° centred (+-99.4, 59.4) and (+-109.4, 69.5), 4.4 wide chamfer at z 0",
       "status": "webbing runs down one slot and up its pair: needs >= ~3 mm clearance (or a groove) UNDER the floor in x +-88..+-116"}},
 "holes_side": {
   "armrest_M5": {"axis": "X", "y": [-75.8, 36.7], "z": [10.1, 10.7], "spec": "Ø5.3 x 84-146, Ø9 counterbore on the outer wall (147-163 at y -75.8; 147-154 at y 36.7)",
       "status": "USED (arm rest to base, nut in base slot x +-72). A longer M5 could share them to clamp a bracket on the outer wall."},
   "cross_channel": {"axis": "X", "y": -17.8, "z": 10.4, "d": 6.15, "extent": "x -158..158, open on BOTH outer walls (ray passes clean through)",
       "status": "unused in CAD; a full-width Ø6 rod or M6 threaded rod fits"},
   "front_channels": "Ø8 along X at y -86, z 16, base x +-90.3 (closed by the arm rests); arm rest Ø10 along X (88-113, -85, 15), Ø10/Ø8 vertical at (+-160/161, -85/-86) z 0-87: enclosed or edge, not usable",
   "pommel_rod_holes": "Ø6.5 along Y at x +-12, z 7, from the pan front face y -90 to y -33 (USED by K pommels)"},
 "holes_rear": {
   "M5_z373": {"x": [-37.5, 37.5], "part": "top_back", "note": "x 0 lost inside the headrest socket (owner decision 1A). On the l62 top_back a ray from behind at x +-37.5, z 373 passes clean through: open front to back"},
   "M5_z296": {"x": [-30, 30], "part": "top_back", "y": "115.6 -> 136", "spec": "Ø5.3 teardrop, Ø10 x 4.4 counterbore on the FRONT (child side)"},
   "M5_z231": {"x": [-30, 30], "part": "mid_back", "y": "110 -> 130.5", "spec": "same", "note": "inside the flush-to-car-wall zone (z < 260): nothing may protrude behind"},
   "axis": "(0, 0.996, -0.087): perpendicular to the reclined back"},
 "mass": m["mass"] | {"infill_assumption": "shell 1.2 mm (3 x 0.4 perimeters / ~5 top+bottom layers) at 100 %, rest at 20 % (primary) or 40 %; solid = upper bound",
     "excludes": "screws/nuts, headrest, side-pad kit, pommel, foam/covers, belts",
     "parts": {n: {"volume_cm3": v["volume_cm3"], "mass_g_infill20": v["infill20"]["mass_g"], "mass_g_solid": v["solid"]["mass_g"], "cg_infill20": v["infill20"]["cg"]} for n, v in m["parts"].items()},
     "mesh_check": "all 7 meshes: 0 open edges, consistent winding -> signed volume valid (top_back watertight; others flagged non-watertight by trimesh only for duplicate verts)"},
 "child_cg": {"method": "segment model, ESTIMATE +-20 mm in z, +-30 mm in y; see child_cg.py", "cases": k},
 "free_faces": [
   {"face": "underside z 0", "area_mm2": m["footprint"]["flat_contact_area_mm2"], "note": "one plane; keep clear: pommel M3 tips (x 0, y -45..-75), arm-rest strap slot pairs, nut slots; M6 pattern lands here"},
   {"face": "arm-rest outer walls", "normal": "(+-0.996, 0.087, -0.008): vertical, toed in 5° toward the rear", "extent": "x 165 (y -87) -> 152 (y 73), z 0-149", "area_mm2_each": 20800,
    "note": "clean except the M5 Ø9 cbores (y -75.8/36.7, z 10) and the Ø6.15 channel exit (y -17.8, z 10.4); arm-rest top z ~150"},
   {"face": "arm-rest front faces", "extent": "y -90, x +-(60-165), z 0-~120", "note": "child's legs pass between them (x +-60); free outboard"},
   {"face": "rear plane", "note": "flush against the car wall below z 260: no protrusion; usable only by things that sit IN the wall plane"},
   {"face": "pan front face", "note": "y -90, x +-60: pommel hook + rod holes, KEEP OUT"}],
 "keep_out": [
   {"what": "headrest receiver + mast/pad", "box": "x +-29 y 113-160 z 330-391 (lens) + everything above z 391 at x +-103, y ~95-170; M5 knobs behind at x 0, z 360/379"},
   {"what": "side pads + carriers (r5c)", "box": "x +-(60-162), y -30..107, z 130-320 (carrier x 115-161, y 27-107, z 168-320; pad x 60-95, y -30..58, z 130-215 LOW)"},
   {"what": "pommel", "box": "x +-40, y -245..-28, z 14-105 above/in front of the pan; Ø6.5 rods at x +-12 z 7 enter the pan front face; M3 tips flush at z 0"},
   {"what": "child legs/feet", "box": "x +-~90, y < -90 (forward of the pan), z -100..110 (feet to pedals)"},
   {"what": "car rear wall", "box": "behind y = 110 + 0.0875 z for z 0-260"},
   {"what": "strap webbing under arm-rest floors", "box": "x +-(88-116), y -68..-37 and 50..80, z -3..0"}],
}
json.dump(F, open(f"{H}/chair_facts.json", "w"), indent=1)
print("ok", len(json.dumps(F)))
