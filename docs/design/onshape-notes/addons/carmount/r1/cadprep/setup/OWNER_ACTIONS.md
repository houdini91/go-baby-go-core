# Car mount r1: what only you can do (in this order)

Everything else (FS modules, MCP tests, the integration lane, export, checks, reviews) runs without you.

## 1. Sign in to Onshape in the Chrome profile the agent extension drives (before L2)
- Open https://cad.onshape.com in that Chrome window and sign in. The agents never type credentials.
- Keep that window signed in during the L2 / L3 session (about 2 h). If it signs you out, those lanes stop with "BLOCKED: signed out" and wait.

## 2. Print the 7 test coupons now (P1S, PETG, the same settings as the real parts)
Their results are the only numbers that can still change the constants before CAD freezes. Send back each line marked **report**; the lead writes it into `round12/HANDOFF/constants.json`.

| # | coupon | what it settles | report |
|---|---|---|---|
| C1 | **rail slide / click**: a 50 mm rail piece with the **45° flanks**, printed on its side as the runner will be, plus a matching chair-channel piece with one 18 mm tooth and the 0.4 mm click bump | the 0.4 clearance, the click feel, the drop-and-slide | slides by hand? (yes / tight / loose); click felt and heard? any wobble in mm (up / sideways) |
| C2 | **lock pocket**: a pan slice with the **Ø18.4 × 6.6 snug counterbore** + a runner slice with the **10.2 nut-flat slot** and the 18.6 washer layer; an M6 × 30 ISO 7380 + **2 × Ø18 washers** + a nut (round 13) | that the washers drop in snug and the nut can't spin (D-cm-050 #1) | washers in by hand / need a push / too loose (gap); nut turns? bolt reaches the nut by ≥ 1 thread past it? |
| C3 | **parked-bolt snap**: the counterbore top with the park-snap lip, and an M6 lifted into it | the bolt stays parked and releases with a thumb (D-cm-050 #2) | holds when turned upside down? releases with a thumb push? still OK after about 50 cycles? |
| C4 | **tack well**: the short-screw well through the unused lock hole, with a 4 × 30 pan-head tack | one short tack works at every tilt (D-cm-050 #5) | the tack reaches through by how many mm; the driver passes the Ø13 hole on a 150 mm shaft? |
| C5 | **channel-roof bridge** (round 13, DEV-4, lead 6 Dec): a 25 × 60 piece of the car-ready base with the 24.8 wide × 6.4 tall rail channel, printed underside on the bed like the base, so the channel roof is a 24.8 mm bridge | whether the base prints without supports in the channel (printcheck flags the 24.8 span, limit 11); if it sags, the base gets tree supports inside the channel, pulled out through the open rear end | roof flat or sagging (mm)? strings hanging into the channel? the C1 rail still slides in it? |
| C6 | **seat-pan front edge, print + load** (round 13, DEV-3 accepted on the pivot model, owner 7 Dec, D-cm-056): the front 60 mm of the car-ready base pan over one runner nose, printed underside on the bed like the base, with a runner-nose slice under it | that the new load case (the hard stop pushing the pan's front edge at +25) holds in real PETG: the pivot model says 12.4×, the strict model 1.64× | load it at the front edge like the hard stop (e.g. a hanging weight or a luggage scale): load at first crack or visible bend (N or kg); where it cracked; any layer split? |
| C7 | **small-car runner-front sleeve** (D-cm-057, DEV-6 C, owner poll 9/10 Dec): the front 40 mm of the small-car (S0) runner, chin and nose, printed on its side like the runner, plus the sleeve material from the BOM (about 5 mm EVA foam or a silicone boot) | the sleeve spec: that it covers every leg-facing edge (nose, chin front, chin bottom, both sides, back to y −62) and stays on, and that it leaves the chin back face and the underside over the seat corner bare (BOM) | covers every edge? stays on when pulled by hand / rubbed with a sleeve? how much does it add to the chin depth (mm)? **chin-to-seat gap with the sleeve on** (mm; must stay > 0, the bare design gap is 3)? **runner still seated on both spools** (no lift at the spool hard stops)? still clear of the chair channel? |

The builder (round 12) makes the coupon STLs from the same constants. If they are not in `r1/round12/`, ask the lead for them before printing.

## 3. Confirm the hardware is in stock (home stock, not the cart)
| item | qty for one car | used for |
|---|---|---|
| M6 × 30 ISO 7380 (4 mm hex) | 8 (4 spools + 4 lock) | spools; lock, 2 per side |
| Ø18 M6 washers (round 13; was Ø20) | 12 (2 per lock bolt with the snug pockets + 4 spools) | lock pockets, spools |
| M6 hex nuts | 8 | runner nut slots (hidden) + spools |
| M5 × 16–80 + nut | 1 | stack screw (length per stack) |
| 4.5 × 30 countersunk self-tappers | 4 | foot to the seat back |
| 4 × 30 pan-head screws | 2–4 | tacks |
| 4 mm hex key, a driver with a 150 mm+ shaft, a 6 mm drill, a Ø41 hole saw with a pilot | — | install |

**Reply with:** "all in stock", or the missing lines. Nothing is added to the AliExpress cart without your OK.

## 4. One question (answer whenever; default shown)
- **What is the Ø6 cross-bore in the seat pan at y −17.8 for?** (It runs across the whole base, 10 mm above the underside, and crosses both runner channels.)
  - **Default:** nothing uses it in the car-ready base, so the round-12 builder may fill it inside the runner bands, or move the second lock hole behind it.
  - If something uses it (a rod?), say what.

## Later (not now)
- Review in Onshape on branch `carmount-v1` (tabs "Car mount review" and "Car mount kit-off").
- Main merge only on your explicit OK.
