# Handover to LEOS: GoBabyGo chair add-ons (`gobabygo`)

> **Snapshot as of 2026-12-05.** Current state lives in the LEOS project journal, the car-mount `DECISIONS.md` and the open issues/PRs (#22-#26). Since then, among others: the Ø6.16 seat-pan bore is closed as "fill" (D-cm-054, on #23), round 13 is in progress (#24), and this package merges from branch `handover/leos-carmount-sketches`.

Written 2026-12-05 by the session on Mikey's laptop (`gobabygo@personal`) that has run this project, for `claude@homebase`.
Repo: `houdini91/go-baby-go-core`. Branch of this package: `handover/leos` (from `main` 57b7fdc). Do not merge it without
going through the project's normal PR flow.

What the project is: printed add-ons for **GbG_chair_forth**, the adapted seat Mikey designed for the GoBabyGo programme's
ride-on electric cars (children aged 2-5 with disabilities). The add-ons are modelled in **Onshape** with FeatureScript that
lives in this repo, checked locally on exported meshes, documented here, and printed by volunteer chapters (PETG, Bambu P1S).
Mikey is the owner and designer. There is no website, server or client.

Agent material for this project is under [`docs/agents/`](agents/README.md); design notes and explainers that lived only on
the laptop are under [`docs/design/`](design/).

---

## 1. State now

**Live:** none (no website, no hosting). The "release" is the repo's `main` plus the Onshape document's Main version.
**Environments:** none in the web sense. The two "environments" are Onshape Main (released) vs Onshape branches (work), and git
`main` vs feature branches.

### Released on `main` (57b7fdc, 2026-12-01, PR #21); all add-ons are **pre-first-print** (nothing printed or load-tested yet)
- **Headrest v1.2c** (`models/seating/headrest/`): pad F3 + mast M1 (5 heights) + button pod W1, mounts in a reprinted
  `top_back` receiver; pod always built (PR #18). In Onshape Main since V12, v1.2c in V16. Rod cutting gauge tool included.
- **Pommel v0.7.3** (`models/seating/pommel/`): medial knee support, short (S) and long (K) sizes with Ø6 carbon rods, shallow
  1.5 mm seat recess, M3x25 screws flush in the nuts (PR #15). Chair seat mount in Onshape Main since V11.
- **Side pads r5c** (`models/seating/laterals/`): lateral trunk supports, "mount X, Concept A": reprinted wing with a closed
  socket, 8 carriers (L/R x short/long arm x LO/HI) that push straight in and latch with a sliding bolt, C2 domed button in a
  trim ring, orange tell; 6 pad heights. Onshape Main **"V17 side pads r5c"** (pre-first-print). Build pack PDF + one-page
  checklist in `models/seating/laterals/release/`.
- Older kit parts (push-button mounts, pedal-to-jack adaptor PCB, belts, PVC mounts) are in `models/` and `PCB/`; they are
  published on Printables and not under active work.

### Onshape document
- **GbG_chair_forth**, document id `3dffc9f60676d33d64824a88` (owned by Mikey's Onshape account; ids are not secrets).
- **Main version V17** "V17 side pads r5c" (`c3f304eec5c9de8b1d78a4a3`). Rollback point: Main version "pre side-pads r5c
  merge" (`9beb123485df6d677a29fc91`). Earlier: V16 = headrest v1.2c + pommel v0.7.3 (several versions are named "V16"; the
  side-pad branch came from `2dca4850900312a773df1c17`), V12 = headrest merged, V11 = pommel mount.
- Main tabs: "Chair - Part Studio" (232 features, 9 parts), "Chair - Assembly" (18 instances, **0 mates, nothing fixed**),
  pommel and headrest Feature/Part Studios, and the side-pad chain: "Side pads - FS wing r5c", "Side pads - FS kit r5c",
  "Side pads - Wing r5c" (Derived of V16 Part Studio 1 + wing base + wing lite, 7 parts), "Side pads - Kit r5c" (49 parts),
  "Side pads - Carriers r5c" (47 parts), "Side pads - Review r5c" assembly (49 instances, left latched, right 70 mm out).
- **Known pre-existing errors in Main's chair Part Studio** (not caused by the add-ons; fixing them is Mikey's call): **Sweep 3,
  Sketch 33, Fillet 13, Fillet 14, Fillet 15, Fillet 18.** Check after any merge that the count is still exactly these six.
- Branches (Onshape workspaces):
  - `sidepads-r5c-main`: the r5c build, version "r5c X" (`0ace92ecd96010cb142a4ba6`); merged into Main as V17.
  - `sidepads-r5c-x`, renamed **"ARCHIVE r5c-x"**: frozen lane history, its Part Studio 1 no longer loads. **Never merge.**
  - `sidepads-v1`: side pads v1.0/v1.1/r5 history (superseded).
  - `headrest-v1` (merged, V12), `pommel-mount` (merged, V11), `podfix-test`, `review-v1.2`: old work/test branches.
  - `headrest-rod-extension` (headrest v1.3, rods 10 mm into the socket floor) and `pommel-hole-audit` (pommel hook fix):
    made on 2026-11-17/18, not merged, waiting for Mikey (git PR #19 is the pommel one, still a draft).
  - `carmount-v1`: greenlit by Mikey on 2026-12-04 (from Main V17) but **not created yet** as far as this laptop knows; the
    car-mount design gate 5 is still open.
- Onshape API: the FeatureScript MCP allocation is 2,500 requests/year with no overage; **1,133 were left on 2026-12-04**.
  Browser REST was throttled with HTTP 429 twice (2026-11-18, ~18.5 h; 2026-11-28/29, ~18 h after overlapping full regens).

### In progress / next (in order)
1. **First prints (owner).** Nothing has been printed. For the side pads: export the STLs from Main V17 tabs into
   `models/seating/laterals/stl/` (names fixed in `stl/README.md`), slice, fill times/grams in `PRINT_GUIDE.md` §4.
2. **Coupon tests (owner prints, agents read results).** Side pads: sort springs on the printed rate tester (test 0), then the
   coupon: ladders, C-PRESS (≤ 12 N target, ≤ 13.0 accepted), C-RET / C-RELATCH, C-HOOK (500 cycles + 24 h at 60 °C),
   C-SPR, the button's cap-front ledge; then a full wing + carrier set for C-PULL to 348 N and load tests 5c.T1/T2
   (`PRINT_GUIDE.md` §7, build pack "Tests"). Headrest and pommel: their fit-test bars first (`PRINT_GUIDE.md` in each folder).
3. **Car mount + tilt add-on (active design work).** Design cycle in [`docs/design/onshape-notes/addons/carmount/`](design/onshape-notes/addons/carmount/)
   (decision log `DECISIONS.md` D-cm-001..053). Baseline: chair on the original car seat with a cut-down seat base, "Runner +
   Spine" concept, T-slot rail + one central back key, tilt by wedge strips (0/15/30 deg). Round 12 built and checked; **gate
   5 still OPEN**; round 13 fix pass was dispatched on 2026-12-05 (results not yet in). Blocker: an x-axis Ø6.16 bore in the
   seat pan at y -17.77 (owner asked what it is for; default: fill it). CAD prep is written offline in
   `carmount/r1/cadprep/` (FS modules, setup, interface, lane briefs, budget). Owner actions: `cadprep/setup/OWNER_ACTIONS.md`
   (sign in, print coupons C1-C4, confirm M6 hardware in stock, answer the bore question).
4. **Kit-only Part Studio / FS module split** (`docs/agents/skills/gobabygo-onshape-cad/references/fast-architecture.md`):
   the structural fix for slow full-chair regens. Do it before or with the car-mount CAD.
5. Unmerged small items: headrest v1.3 rod extension (git `headrest-rod-extension`, 1 commit), pommel hole audit (PR #19
   draft), Ø6 rod clearance audit (`rod6-clearance-audit`, pommel docs: chair rod holes are Ø6.5).

### Open deviations and owner TODOs (side pads; full table in `models/seating/laterals/release/src/deviations.md`)
- Open owner ruling (does not block printing): trim ring 9.5 wide vs 5.5, with the button's snap arms removed.
- Deviations listed for the owner: wobble ~0.9 mm vs 0.5 target; hot car (60 °C) the PETG gives before the carbon fuse; plug
  linear strength estimate 1.92 x fuse (gate is revolve ≥ 2.0: 2.08); slot zone 5.59 x 9.2 deep with the button pressed and kit off.
- Accepted (lead/owner, 2026-12-01): arm-rest gap 7.5-8.1 mm (target 12 unreachable within |x| ≤ 165); press 11.76-13.0 N with
  sorted springs; R0.5-1 rim/seam; mouth R1.5 + 8 deg flare; bolt pocket through the socket's back; bulge top ~317; tree
  supports on 9 listed carrier faces; button cap-front ledge printed as a cantilever.
- Before "pre-first-print" can be dropped: STL export, coupon pass, load tests, and a PT/OT fitting on a real child.

---

## 2. Repo

`houdini91/go-baby-go-core` (GitHub, Mikey's account). Default branch `main`. Every local branch and tag was pushed on
2026-12-05; nothing exists only on the laptop except what section 8 lists.

| Branch | State | What it is for |
|---|---|---|
| `main` | released, 57b7fdc | the kit + headrest v1.2c + pommel v0.7.3 + side pads r5c |
| `handover/leos` | this package | handover docs; merge through a PR when accepted |
| `laterals-v1` | merged (PR #20 -> #21) | side-pad integration branch (v1.0 .. r5c); base of PR A |
| `r5c-mergeprep` | merged (PR #20) | r5c release lane: hygiene, docs, build pack PDF, V17 |
| `laterals-r5c-x` | history, not to merge | r5c CAD lanes l9..l63 (full lane evidence; squashed into laterals-v1) |
| `laterals-r5c-docs` | history | r5c docs lane (l51) |
| `r5c-design` | history | r5c design/CAD lanes l52d/l56d (collar nose, MCP stub runs) |
| `r5c-wing` | history | r5c lean wing lane l58w |
| `r5c-button` | history | r5c C2 button lane l55d/l62d |
| `r5c-pad` | history | r5c padding: ring_fit groove/clip ring, foam stack |
| `wip/r5c-x`, `wip/r5c-design`, `wip/r5c-button` | WIP snapshots | uncommitted lane files from those worktrees (scripts, logs, shots; generated `.npz/.pkl` meshes left out) |
| `rod6-clearance-audit` | 12 commits not in main | old laterals v1.1 commits + the Ø6.5 pommel rod-hole doc fix |
| `headrest-rod-extension` | 1 commit, not merged | headrest v1.3 (rods 95 + H, 10 mm into socket seats), awaits owner |
| `pommel-hole-audit` | PR #19 draft | pommel nut pockets 5.8 x 2.8, rod-hole lead-ins, hook on the real seat front |
| `headrest-pod-woodscrew` | 2 commits past main | headrest FS try/catch -> try silent + stage tracking (fix of a 7827e56 regression); check before reuse |
| `headrest-*`, `docs/headrest-*`, `feature/*`, `fix/pommel-*`, `pommel-shallow-recess` | merged | headrest/pommel PRs #3..#18 |
| `fix/jack_pedal_mount_larger_base`, `pbc_update` | merged (2025) | PRs #1, #2 (pedal adaptor, PCB) |

Tags: `archive-r5c-{x,design,docs,pad,wing,button}` (lane branch tips at merge time), `pre-merge-main` (main before r5c, 48ff73e).
Open PRs: #19 (draft). Open issues: none.

Layout: `models/seating/<addon>/` = `featurescript/` (the Onshape code), `generator/` (Python reference/mesh generators),
`stl/`, `review/` (images), `PRINT_GUIDE.md`, `README.md`; side pads also have `release/` (build pack), `viewer/` (review pages
and `review_r5c/` with ACCEPTANCE.md, BOM, and `cad/` lane folders + STATE.md + LANES.md). `docs/<addon>/` = shopping lists,
padding guides, research.

---

## 3. Build, test, release

There is no CI and no hosting. The "build" is Onshape regenerating the FeatureScript; "tests" are local mesh checks on STL exports.

**CAD flow**
1. FeatureScript is edited in the repo (`models/seating/<addon>/featurescript/*.fs`). Side pads r5c: `gbg_sidepad_r5c.fs`; the
   Onshape FS-kit text is made by `featurescript/mk_kitps.sh <out> <wingPS eid> <mv>` (+ `gbg_sidepad_r5c_kitps.fs.tail`).
2. Inner loop: the **Onshape MCP** (`test_feature` / `test_featurescript` in a server scratch Part Studio that cannot see the
   chair, so stub the inputs; `compose` a minimal bundle with `scripts/fs_modules.py`). Errors come back as text. Budget ≤ 20
   MCP calls per lane.
3. Push: the FS goes into the Feature Studio on an **Onshape branch** (MCP `put_featurescript` for small files, otherwise the
   signed-in Chrome tab via `scripts/osh/helpers.js` `pushFS`, which passes the governor's push gate). One push per milestone.
   Wait for the regen in a background script (`osh/wait_result.sh`), never by polling turns; then `postPush` checks feature
   states and `gbgKitErr`.
4. Export STLs once per milestone (`exportStl` in the tab -> `osh/loopback.py` on 127.0.0.1 receives them; `unpack.py`,
   `export_cache.py`). Chrome blocks plain Onshape downloads, hence the loopback receiver.
5. Local checks: `docs/agents/skills/gobabygo-onshape-cad/scripts/run_checks.sh` and `scripts/checks/*.py` (interference,
   R1.5 edge probe, kit_sharp, pinch probe/push, print audit, arm-rest sweep, carbon skin, D3b child-face identity, |x| ≤ 165)
   and `scripts/strength/*` (plug sweep vs the 348 N fuse). Every check runs with a **negative control** that must go red.
   Env vars: `GBG_VENV` (Python venv with trimesh, manifold3d, scipy, matplotlib), `GBG_CORE_VENV` (viewer venv), `GBG_PY`,
   `GBG_SKILLS` (skill scripts dir), `GBG_STL_DIR` / `GBG_STL` / `GBG_STL_L` / `GBG_NC_STL` (export dirs), `GBG_CHAIR_MESH`,
   `GBG_PRINT_DIR`, `GBG_SHOTS_DIR`, `GBG_RESEARCH` (design notes dir), `GBG_REPO`, `GBG_SCRATCH`, `GBG_GOV_DIR` (governor
   state, default `~/.cache/gbg-onshape`), `GBG_TIMEBOX_MIN`, `GBG_EXHAUST`, `GBG_D`.
6. Review assembly: every lane leaves "Side pads - Review r5c" (or the add-on's review assembly) intact and regenerating.
7. Docs: README / PRINT_GUIDE / BOM / ACCEPTANCE per add-on.
8. Build pack (side pads): `cd models/seating/laterals && python3 release/build.py` (needs python-markdown + google-chrome;
   pdfinfo/pdftoppm optional). `--check` exits 1 while any TO FILL / CHECK / OWNER CONFIRM marker or missing image remains;
   `--strict-stl` also needs the STLs; `--png` renders pages; `--selftest` proves the check.

**How a release happens**
1. Design approved by Mikey (design cycle, review page; see section 7).
2. CAD on an **Onshape branch** made from the current Main version; git branch per lane.
3. Review assembly + exports + local checks + reviewer passes; ACCEPTANCE/STATE updated.
4. **Mikey reviews** (Onshape tabs + a review page). Explicit OK needed.
5. **Onshape merge into Main** (browser; preview first: only add-on tabs may change; stop if a Main-origin Part Studio shows
   feature changes); save a pre-merge version first; after the merge, check on a fresh UI load that Main's chair Part Studio
   still has exactly the six known errors; save Main version "Vnn <addon>". Checklist template: `MERGE_CHECKLIST.md` on branch
   `r5c-mergeprep` history (commit 692c510).
6. **Git PR to `main`** (squash), README/PRINT_GUIDE/build pack updated to the new Main version. Mikey OKs the merge.

**Rollback:** Onshape: restore Main to the pre-merge version (e.g. "pre side-pads r5c merge"); branches stay. Git: revert the PR
(tag `pre-merge-main` marks main before r5c).
**Hosting, Cloudflare, D1/KV/R2, domains, DNS:** none.

---

## 4. Secrets and accounts (names only; no values anywhere in this repo)

| Name | Where it lives | Owner | Expiry / limits |
|---|---|---|---|
| Onshape account (browser session) | Chrome profile on the laptop that the agent extension drives; browser REST writes need the page's XSRF header (read from the session, never stored) | Mikey | signs out after a few idle hours; agents never type credentials; Mikey signs in on homebase |
| Onshape FeatureScript MCP OAuth | the Claude Code MCP client config/token store on the laptop | Mikey | OAuth session (re-auth via the MCP login); allocation 2,500 requests/yr, 1,133 left on 2026-12-04 |
| Onshape REST throttle | Onshape side, per account | Mikey | 429 Retry-After ~18 h when hit; governor caps 6/min, 60/h |
| Onshape API keys | none exist (the MCP replaced the API-key idea) | - | - |
| GitHub `houdini91` | laptop ssh key + `gh` CLI login | Mikey | no expiry known; LEOS uses its own homebase credentials |
| AliExpress | Mikey's account, Chrome session | Mikey | agents may READ the cart only; never add or buy without an explicit OK |
| claude.ai artifacts | Mikey's claude.ai account (artifacts private to him) | Mikey | links in section 8 work only when signed in as Mikey |

---

## 5. The client

The "client" is **Mikey himself**: owner, designer and builder, making add-ons for children in the GoBabyGo programme and for
the volunteer chapters who print them. Working context only (from the memory files in `docs/agents/memory/`):

- **Language:** English, plain words, short sentences. No jargon walls; numbers with units.
- **Messages end with a NEEDS YOU block** listing only genuine owner choices, each with a default ("Default: X"), so he can
  answer "yes" or say nothing.
- **Just proceed.** "yes to all, stop asking" (2026-12-03). Take the recommended default, report decisions as done, never end
  with "shall I / want me to". Lanes fix small issues themselves and log them. Ask only for: product direction, money/parts,
  the AliExpress cart, Onshape Main merges, git main merges (these still need his explicit OK).
- **Parallel work:** 3-4 specialised agents at once (CAD build, docs/PDF, git merge-prep, read-only Onshape look, reviewers,
  tooling). Never a single serial lane. Only the Onshape workspace is serialised.
- **Hates slowness and spinning:** no polling, no repeated failed workarounds, no silent stalls. On a 429 or a sign-out, say the
  true ETA at once.
- **Reviews by looking:** before he chooses, give him a review page (HTML artifact) built on the real chair geometry: current
  direction first, options as convincing 3D mocks with a child to scale, cutaways, numbered parts, AGREED / RECOMMENDED / OPEN.
  Flat diagrams are hard for him to read. The side-pad round 5 page is his reference "good design document".
- **Looks:** sleek, flowing, few lines; assembled parts read as one piece; no visible nuts, no bulging bosses, no polylines,
  no faceted lofts; mounts look neat when the add-on is off ("an add-on location", openings "like a car exhaust tip").
- **Priorities:** easy to print, not pointy, flowing, functional, then pretty. Ergonomics checked against the child's body.
- **Safety rules:** R ≥ 1.5 on every child-reachable edge (bigger where legs touch: 8-10 mm); 5 mm pinch rule; nothing on
  the child-side face; screws only lock, the shape carries load; no friction-only joints; PT/OT fitting before use; parts are
  "pre-first-print" until printed and tested.
- **Annoyances:** unapproved design changes, silent fallbacks in CAD, stale check tools raising false alarms, menus instead of
  finished results, invented parts (foam/covers must be real listed products), parts on shopping lists he already has.
- **Sensitive:** nothing about real children or families is in this repo; keep it that way. Child sizes come from published
  anthropometric datasets only.

---

## 6. Decisions and history

### Design history
- **Pommel** (Nov 10-18): v0.4 rejected as far too big ("size to THIS chair, ages 2-4/5") -> v0.5/v0.6 -> v0.7 saddle + hook
  with Ø6 carbon rods (long sizes) -> v0.7.1 clean neck -> v0.7.2 fuller neck -> v0.7.3 shallow 1.5 mm recess, flush M3 tips.
  Keep-low rule over the groin (nothing > ~10 mm closer to the backrest than 145 mm for ages 2-3 / 170 mm for 4-5).
- **Headrest** (Nov 11-17): concepts E/F/J/K/P; v0.1 rail rejected (must not protrude behind the chair below z 260 because the
  chair back sits against the car wall); rolled back to v0.4.1 as baseline -> v1.0/v1.1 (pad F3, mast M1, pod W1, merged V12)
  -> v1.2 self-tapper pod -> v1.2b flipped screws -> v1.2c pod always built (V16). v1.3 rod extension waiting.
- **Side pads** (Nov 17 - Dec 1): ideas v0.4-v1.0 (fixed F, swing, lift-out; mounts O0-O11; ball-lock pin; R-arm; carrier +
  depth pieces; dovetail key) -> v1.0 greenlit -> v1.1 remodel after "very odd" CAD (failed lofts, polylines, unapproved changes)
  -> round 5 (one mount, 6 heights) -> r5b -> **round 5c "mount X, Concept A"** (lanes 9-63), merged V17.
- **Car mount + tilt** (Dec 1-): rounds 1-13, see section 1.

### Key owner decisions (side pads round 5c; log D-sp-001..025 in `docs/design/onshape-notes/addons/sidepads/DECISIONS.md`)
- **Mount X / Concept A** (D-sp-007/008/009): reprint the whole wing with a closed socket and a parent-side bulge only; the
  child-side face is identical to the original (D3b = 0). Straight push along one axis, no turning mechanism: simpler, no
  pinch from rotation, and the earlier turn latch was too complex to make strong.
- **Two-part button + bolt** (D-sp-009, lane 26): the bolt carries the load; the button only drives it (lost motion), so the
  latch is never loaded through the button.
- **Button on its own angled patch** (D-sp-010) -> later the **C2 clean domed button in a flush trim ring** (D-sp-023: "ring
  yes, domed cap (pillow), no inner oval").
- **5 mm pinch rule** (D-sp-011): a gap that closes stays ≥ 5 mm or is < 5 mm all the time so no finger gets in.
- **Truly flush collar; fit the pads with the child out of the seat** (D-sp-021/022): the collar-to-wing seam closes flush, so
  fitting is an adult-only step with no spring snap; the pinch rule still applies to every other moving gap.
- **Keep the 348 N carbon fuse** (D-sp-006): the carrier gives before the wing; plug strength ≥ 2.0 x fuse.
- **16 mm faired parent-side bulge** for the bolt pocket (D-sp-008, lane 22).
- One spring type (sorted ±5 %), real nuts, DIN 7991 countersunk, static pins M3 x 20 (D-sp-004/015).
- Accepted deviations: see section 1 and `release/src/deviations.md`.
- Padding: foam stack 10 firm + 10 soft EVA, sew-free neoprene cover glued to a printed clip ring (D-sp-025).

### Open questions
- Trim ring 9.5 vs 5.5 (side pads). Wobble and 60 °C behaviour (coupon/load tests will tell).
- Car mount: gate 5 (round 13 results), the seat-pan Ø6 bore, coupon C1-C4 results, hardware stock.
- Whether to fix Main's six pre-existing chair errors (owner's call).
- Headrest v1.3 and pommel PR #19 merges.

### Standing rules (never break)
- **No change to Onshape Main without Mikey's explicit OK**; work on branches; save a version before any merge.
- **No credentials**: agents never type passwords or store tokens; Mikey signs in.
- **Never touch the AliExpress cart** (read-only, and only to avoid duplicate lines); nothing bought without OK.
- **Real nuts**, no printed threads; DIN 7991 countersunk; reuse chair screw sizes (M3, M5); fasteners come from home stock,
  never on shopping lists.
- **One spring type** everywhere; two springs side by side instead of a stronger one.
- **R1.5 minimum** on every child-reachable edge (larger on visible edges and where legs touch).
- **No pinch** (5 mm rule); **nothing on the child-side face**; no fastener heads on child-contact surfaces.
- **|x| ≤ 165** (inside the chair's arm rests); nothing behind the chair back below z ~260; leave the underside free (tilt).
- No friction-only joints in the load path; shape carries load, screws only lock; materials PETG + 20 mm PVC + carbon rods
  (no steel structure; no drilling PVC).
- Never fall back silently in FeatureScript (throw a visible error); splines, single smooth lofts.
- Never overlap Onshape regens; treat a 429 as a hard stop; one export per milestone.
- Remove superseded geometry entirely; never leave old mounts in models or pages.

---

## 7. How it was managed

Committed under [`docs/agents/`](agents/README.md), laptop paths removed:
- `skills/gobabygo-onshape-cad/` (CAD lane pipeline, governor, checks, templates) and `skills/gobabygo-design-cycle/` (the
  seven design gates, proofs scripts, decision page builder).
- `memory/`: the GoBabyGo memory notes (owner preferences and project facts).
- `process/perf_retro.md` (timing retro of 24-26 Nov: 32 agent-h; regen polling 8.9 h, churn 10 h, API stalls 3.7 h,
  browser REST 3.5 h, handoffs 2-5 h) and `process/onshape_tab_audit.md` (2026-11-26 read-only tab audit).
- `lane-briefs/`: real lane/reviewer briefs as examples (templates are in the skills).

**Lead/lane process** (not all written elsewhere):
- One lead session talks to Mikey; it dispatches 3-4 lanes in parallel, each with a narrow brief, a stated API budget, and its
  own **git worktree** (`<worktrees>/<lane>`) on its own branch. Lanes merge back through the lead (trial merges on a
  merge-prep branch).
- Each lane keeps a short **STATE.md** (≤ 2 KB, overwritten at every commit point: git, Onshape ids, API used, next, open owner
  decisions, accepted deviations, live pitfalls) instead of a long progress file; evidence goes in `lNN/` folders and
  ACCEPTANCE.md.
- **The review assembly never breaks**: every lane leaves it regenerating with all instances.
- **Paper first**: concepts are proven on paper or in local code (fit, force, strength, pinch, print) and pass expert
  reviewers BEFORE any Onshape work (design-cycle gates 1-5; gate 5 = CAD-ready, constants frozen).
- **Efficiency rules**: batch FS edits, one push per milestone; no polling (background wait, notify once); all REST through the
  governor; MCP-first inner loop; check the Chrome sign-in with one UI look before dispatch; 20-min time boxes; stop when the
  control finds zero; verify "design issues" with an independent test before escalating.
- **Reviewer passes**: independent designer / mechanical / strength / safety reviewers on the real exports, compared against
  the approved renders with the chair wing visible, before showing Mikey.

---

## 8. Laptop-only files

Committed now:
- Design notes from the laptop research folder -> [`docs/design/onshape-notes/`](design/onshape-notes/) (NOTES.md, add-on
  decision logs and round notes, car-mount design cycle sources, pommel research, print presets, generator tools).
- Explainer page source -> `docs/design/explainers/pinch_rule/`.

claude.ai artifacts (private to Mikey; open while signed in as him):
- https://claude.ai/artifact/NCdDtrZswQGtgnN1QXhxiR : side pads mount X mock design doc.
- https://claude.ai/artifact/PeAQhzZAR3SoKbxCqcGtDj : button options (C2 and alternatives).
- https://claude.ai/artifact/EP4RENcvs85KFU2YujuE6n : why the latch was stuck + expert proposals.
- https://claude.ai/artifact/RgP6DrYkUUaSTreyDvAmSo : the 5 mm pinch rule explained.
- https://claude.ai/artifact/KMEgh4mT1TpXPVEQzjZHZK : side pads round 5 review page (the reference design document; source in
  `models/seating/laterals/viewer/`).
- https://claude.ai/artifact/DYfr42ZHXEjDm94Hnmj3jo : pommel body reference (child measurements from datasets vs pommel; pinned).
- https://claude.ai/artifact/9eM33bbGWqw8gzQV3t8b58 : car mount main sketch (page 14).
- Older side-pad option pages v0.4-v1.0 and the lock pages are listed in `docs/agents/memory/gobabygo-chair-onshape.md`.

Staying on the laptop (not committed):
- Generated meshes and renders in the research folder (~4.5 GB: chair meshes, add-on STLs, print outputs, PNG renders,
  HTML page bundles, Python venvs) and the git-ignored `viewer/r5cad/` measurement copies. All can be regenerated from Onshape
  exports and the committed scripts.
- `.npz` / `.pkl` mesh caches in the r5c-x worktree (left out of `wip/r5c-x`).
- The "latch rethink" explainer source: not found on disk any more (the artifact above is the copy).
- Governor state/log (`~/.cache/gbg-onshape`), the session scratchpad (temporary), Chrome/Onshape/AliExpress sessions.

---

## 9. Personal stops

After `claude@homebase` replies "Accepted", this laptop:
- stops running GoBabyGo CAD lanes, design cycles and reviewer passes;
- stops pushing FeatureScript or anything else to Onshape, and leaves the GbG_chair_forth document to LEOS (Onshape is
  cloud-based; LEOS needs Mikey's sign-in on homebase);
- stops opening or merging PRs and pushing branches to `houdini91/go-baby-go-core`;
- stops reading the AliExpress cart for this project;
- forwards any GoBabyGo request from Mikey to `claude@homebase`.
