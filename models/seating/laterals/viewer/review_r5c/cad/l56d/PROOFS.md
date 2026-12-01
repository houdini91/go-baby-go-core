# l56d proofs: collar nose redesign + (a) (b) (c) + top 320

Base: laterals-r5c-x 55f2871 (lane 54), merged into r5c-design. Export used for the "before" side: `stl_l54/carriers` (= Kit PS mv 87b63560).

## MCP stub: BLOCKED (could not look)
The Onshape MCP needed a fresh sign-in at the first call (`get_api_usage`: "needs you to sign in again"). The lane may not type credentials, so it made **0 MCP calls**. The stub is ready to run unchanged:
- `proofs/stub_l56d.fs` is the stub. `proofs/t_l56d.fs` is the composed bundle (52.7 KB, built from the PATCHED FS).
- It builds the real collar chain of `buildCarrierX` up to collar round 2: plug, collar loft and nose cut, arm, union, arm root round, seam prism and x trim, plug union, skin cut, collar / seam / neck / round-2 rounds.
- It runs 5 cases in one call: CTL old L-LO (the l53 collar; must list the cap edge at t' -37), then new L-LO, S-LO, L-HI and S-HI.
- For each case it prints every convex edge of 10 deg or more left in the collar box, the low-R list, the top profile (rays) and the world x max.
- **PASS** needs all of the following:
  - the CTL case lists at least one edge at t' about -37, z 236-290;
  - every new case reports LEFT 0;
  - every new case has no `lowR` entry below R1.5 in the nose, top or skin edges;
  - the top rays are flat at about 320 (±0.1);
  - xmax is at most 165.
- Cost: one `test_feature`, about 10 requests.

## Local proof (run): `proofs/nose_proof.py`, log in `proofs/nose_proof.log`
What it measures: the dihedral, sampled along every convex edge that the collar front, top and skin make BEFORE the rounds.
- A round needs an edge whose dihedral never fades toward 0.
- The l54 failure was a cap whose loft side ran into it almost tangentially.
- Frame: S, unsheared. The shear changes these angles by less than 1 deg.

| case | result |
|---|---|
| **CONTROL**: l53/l54 LO start cap (loft emulated with the l52d emulator, chord spline, ESTIMATE) | exposed part (z > 241, in front of the skin plane): dihedral **min 3.0 deg** at d' 6.1, t' -37, z 284.6 (= the l54 E fin / D mark spot); 24 of 138 samples under 10 deg; all 138 under 30 deg. **RED** |
| CONTROL: HI start cap at t' -35 | min 5.5 deg; 44 of 94 samples under 10 deg. RED |
| **NEW LO and HI** (front face at t' -37, R12 shoulders, skin plane) | front face x side 90.0; shoulder x side min 48.2 (at the flat bottom / roof peak); skin x side/roof 58.2 to 90; skin x front/shoulder 52.6 to 62.9. **All edges at least 48 deg**: no fade, so R3 can run all round in one pass. **PASS (concept)** |
| (a) top profile, emulated | old: z max 333.49 at t' -32 vs 333.05 at the hold (+0.44; the real export measured +1.6, so the emulator under-reads). New: 319.78-319.79 from the nose to the seam, spread 0.01 |

## Mesh evidence on the l54 export: `proofs/kitsharp_l54_L-L-LO_before.log` (skill `kit_sharp.py --detail`)
| spot | location (S) | flagged |
|---|---|---|
| E fin / D mark | d' -1.5, t' -36.6, z 284.6 | break 66.6 deg, R_est 0.09 |
| E fin / D mark | d' 6.6, t' -36.4, z 290.4 | R_est 0.01 |
| (c) upper outer collar, where the blends meet | d' 7.1, t' -34.4, z 321.7 | R 1.34 |
| (c) | d' 12.3, t' -28.7, z 328.1 | R 0.28 |
| (c) | d' 6.2, t' -19.5, z 332.7 | R 0.28 |
| (b) | d' 12, t' -28.7..-30.2, z 244-246 | 4 clusters, break about 20 deg, R_est 0.1-0.8 |

About (b): it sits on the oval aperture's FRONT tip, t' -28.5 (BTN_T[0] - BTN_CLR).
- The aperture is cut along d' into the skin face, and that face is 37 deg off d'.
- So the front tip leaves a 52-deg knife wedge whose rim round twists.
- This is in the latch, not the collar. The l55e C2 trim ring (offset 9.5) covers it.
- The CAD lane must re-run the edge probe on the ring aperture (l55e acceptance).

## |x| (approximate after-mesh, world)
- L-L-LO and L-L-HI after: **162.35** (limit 165).
- The mock-up keeps the collar's last 1.2 mm behind t' -14.6 untrimmed. In CAD the rear seam trim removes it, as it does today (161.40).
- The nose cut and the lower top only remove material.

## Renders: `img/` (before = l54 export; after = APPROXIMATE mesh, `proofs/after_mesh.py`, not CAD)
In the after column, the R3 rounds are emulated (SDF), the arm-root fillet is not rebuilt, and the red stripes on the top are voxel steps of the mock-up, not edges.
- `1_LO_front_cap.png`, `1b_HI_front_cap.png`, `1c_LO_front_parent.png`: E fin / D mark becomes the nose face.
- `2_top_wavy.png`: (a) and the 320 top.
- `3_parent_sliver.png`: (b), the parent face.
- `4_top_vnotch.png`: (c).
