# carmount round 5d: a clean seat-out (D-cm-022)

ESTIMATES on concept meshes. Work: `work/`; images: `img/`.

## Pick: ONE saddle per side and angle (option (a), reworked)
- **Rail** under the chair's M6:
  - top = the wedge (0/10/20/30°), keyed into the sockets;
  - drops over both beams.
- **Front block:** grips the front beam only at x 130–152.
- **Bridge:** now hidden UNDER the rear beam. One M6 per side ties them; its ends bear up on the beam, so no end bolts or pads.
- **Rear beam:** 17 mm forward, clearing the rear ledge. Seat height unchanged.

| | page 8 | 5d |
|---|---|---|
| printed parts between chair and beams | 10, in 3 layers | **2** |
| bolts | 12, 4 lengths | **6 × M6** (4 × 35, 2 × 80) |
| grams per kit at 0/10/30° | 264/388/446 | 366/462/632 |

End shoes unchanged.

## Rejected
- **Plain strip:** front beam 1.38×. A printed crossbar would need about 15,000 mm³ of section.
- **Tilt by beam height:** the front beam would rise 32/66/104 mm. Angled faces are still needed, and the shoe towers would take 48 kN·mm.
- **One bridge-saddle:** at least 304 mm wide, bigger than the 256 mm bed.

## Checks (controls red)
- **Beams, 13 cars:**
  - front 2.32, rear 2.13, bridge 2.62;
  - controls: no bridge 1.31, grip at x 45 1.38.
- **Saddle:**
  - uplift path 2.51–3.48;
  - washer 2.13 punching / 2.20 bearing; keys 2.01.
- **Front block:** 4.8–10.0× with a stiff chair (page-7 pad assumption); 0.21–1.11 FAIL if all load went through the rail.
- **Clash:**
  - Jeep at 0/10/20/30° and the small car at 0/30°: zero hits;
  - controls 2,767–11,451 mm³;
  - small car doesn't fit at 30° (as D-cm-010).
- **Print:**
  - printed on its inner face: 0 unsupported, 0 mm² overhang;
  - fits 120 × 200 × 156 mm.

## Finding
Page 8's tilt strips load the front beam at x 45: 1.38–1.48× (paper model).

## Open
- Heavier: +74 to +186 g per kit, and a pair of saddles per angle.
- Relies on a stiff chair.
- Bridge space in the seat well: UNDETERMINED for the car with its battery under the seat.
- The M6×80 bolts go in from below.
- No DECISIONS.md entry yet.
