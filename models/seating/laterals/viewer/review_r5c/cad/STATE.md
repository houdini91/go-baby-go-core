# r5c X state (lane 63, 2026-12-01; arm parity audit, NO Onshape change; release lane may proceed)
git: laterals-r5c-x = l63 commit on l62 (45f4d0d). FS-kit 357b5d0c = l62/fs/fs62k.fs (sha 689e1c40), mv f0b0ad2f.
Branch sidepads-r5c-main w 172aae62: Kit PS f02d3ff7 mv 54056cd0 49 parts | Carriers PS 1521b1bc mv 580965e2 47 parts | REVIEW c2b7eb5b 49 inst all fixed (unchanged since l62).
l63: short arms = same design as long (collar identical <= 0.23 mm; arm differs by length/drop only). S-LO sharp excess = l54 mesh (fixed since) + kit_sharp scene bug (fixed in skill). Shots cad/l63/shots.
API: MCP 1133 -> 1133. REST l63 0/45, STOP none. Tab closed.

## Next (in order)
1. Release lane: version + merge to Main (owner OK).
2. Kit-only PS / module split (skill §11).
3. Print coupons: button cap-front ledge, ring + groove 60 mm, spring fixture.

## Open owner / lead decisions
- Button cap-front ledge 34.5 mm2 span 2.3: deviation (a) proposed.
- Carrier support: 9 unsupported (carry-over); S-LO to-bed support 1692 vs L-LO 1460 mm2.
- Arm rest seated 7.46-8.13, closes through 12 (all 8 carriers).
- Ring 9.5 vs 5.5; snap arms removed.

## Accepted deviations
- l57 list; press <= 13.3 (AliExpress spring); wing lite; l60 pocket.

## Live pitfalls
- kit_sharp on carriers/: use the l63 skill version (own scene); --legacy-scene reads false S-LO/HI excess.
- featurescript REST 4/h GLOBAL: postPush fsVar counts.
- Coincident 7.6 ring/lip faces read 25 mm3 overlap on the mesh (B-rep 0).
- Translation STLs are coarse: use Onshape shots.
