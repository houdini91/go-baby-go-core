# Car mount r1 CAD session: API budget, request by request (estimate, 2026-12-04)

There are two separate meters.
- **MCP allocation:** 1,133 requests left this year (cycle ends 2027-08-04). It is metered by `get_api_usage` and the governor does not count it. **Floor:** stop all MCP use at **300 remaining** (skill rule), so 833 are usable.
- **Browser REST through the governor:** 6 a minute and **60 an hour** across all lanes; `/featurescript` 4 an hour; `GET /features` 8 an hour; a lane budget of 60; one regen at a time. A 429 or 5xx sets STOP, with no retries.

Per-call costs come from the skill's `references/mcp.md` and `api-budget.md`:
- `test_feature`: 10–27 requests (planned here at 20);
- `test_featurescript`: 2–4;
- `put_featurescript`: 3–5 (UNTESTED, planned at 5);
- `create_feature_studio`: about 3 (not measured, planned at 3);
- `get_featurescript`: about 2;
- `get_api_usage`: about 1.

## MCP (allocation)
| lane / step | calls | requests |
|---|---|---|
| **L1 chairmods** (inner loop on a stand-in base: a 20 mm pan slab + the x-axis bore + the back wall): usage ×2, notes ×1, test_feature ×2 (every case in ONE feature: L/R, both positions), test_featurescript ×3 | 8 | 2 + 1 + 40 + 9 = **52** |
| **L1 runner** (tilts 0/15/30 × L/R × windows in ONE test_feature per run): usage ×2, test_feature ×2, test_featurescript ×3 | 7 | 2 + 40 + 9 = **51** |
| **L1 back** (T key per tilt, layers 11/25/44, foot): usage ×2, test_feature ×2 | 4 | **42** |
| **L1 spool**: usage ×2, test_feature ×1 | 3 | **22** |
| L1 subtotal | | **≈ 170** (4 lanes; each ≤ 60) |
| **L2 integration**: usage ×2; create_feature_studio ×7 (21); import probe = 2 tiny studios, put ×2 + get ×1 + re-put ×1 (≈ 20); put_featurescript ×7 modules (35); get_featurescript ×7 to `cmp` with git (14) | 26 | **≈ 92** |
| **Fix pass** after review (assume 2 modules): test_feature ×2 (40) + put ×2 (10) + usage ×2 | 6 | **≈ 52** |
| L3 export + checks, L4 reviewers | 0 | **0** (no MCP: the reviewers are read-only) |
| **Planned total** | | **≈ 315** |
| Contingency (a second fix iteration, or a module rejected twice) | | + 100 |
| **Worst planned** | | **≈ 415** |
| Remaining after the session | | 1,133 − 315 = **≈ 820** (worst ≈ 720). **Margin above the 300 floor: ≈ 420–520** |

## Browser REST (governor; L2 / L3 / L4 only, owner signed in to Chrome)
| step | calls | note |
|---|---|---|
| `governor.py status` | 0 | local |
| `signedIn()` | 1 | |
| branch `carmount-v1` from V17 | 0 (UI) / 1 (REST) | Versions & history → Branch |
| **U1**: base partId + chair PS eid at V17 | 1 | `GET /api/parts/d/D/v/V17/e/PS` (or 0 if read in the Derived dialog) |
| create Part Studio "Car mount kit" | 1 | `POST /api/partstudios/d/D/w/W` |
| Derived (V17 base + chair parts) | 0 (UI) / 3 (`addFeat`) | the UI is cheaper and safer for the reference JSON |
| `governor.py lock` + MCP puts (modules) | 0 REST | allocation (table above) |
| add `CM chair mods` + `CM kit` (`addFeat2` ×2) | 6 | each takes the regen mutex |
| `settle(KIT, n)` (kit-only regen, expected short; `opts.expected_s` 120) | 1–5 | ONE wait, ≤ 5 `/parts` checks |
| `postPush(KIT, CM features, n)` | 4 | specs + parts + `/features` + `/featurescript` (`gbgKitErr`) |
| configuration "View" (6 values on the `view` parameter) | 0 (UI) / 2 | |
| review assembly: create 1 + 3 inserts + 1 transform + 1 fix | 6 | read once afterwards (1) |
| kit-off assembly: create + insert + fix | 3 | |
| **L2 subtotal** | **≈ 24–36** | lane budget 60 |
| **L3 export (milestone 1)**: `elMv` ×1 + `trStartF` (parts + translation POST) 2 + `trGet` (translation GET + externaldata) 2 | **5** | ONE translation, configuration EXPORT_ALL, kit + base parts only (`/^GBG-CM-/`) |
| **Fix pass (milestone 2)**: MCP put (0 REST) + settle ≤ 5 + postPush 4 + review/kit-off check 2 + export 5 | **≈ 16** | |
| **L4 reviewers** | 0–2 | they read the export and screenshots taken in the UI; at most 1 assembly read each by the lead |
| **Session total** | **≈ 45–60 REST** | spread over ≥ 2 h, so well under 60 an hour. `/featurescript` used 2× (cap 4/h); `GET /features` 2× (cap 8/h) |

**Rules that keep it there.**
- One push per milestone; never poll a regen (`bg()` + `wait_result.sh`).
- `export_cache.py need` before every export (exit 3 means skip the export AND the checks).
- One regen in flight: L1 lanes are MCP scratch only, so they don't touch the workspace and can run in parallel.
- On any STOP: commit, report, wait it out. Only the owner or lead runs `governor.py clear`.

## Time (estimate)
| lane | wall time |
|---|---|
| L1 ×4 (parallel) | about 45–90 min each, gated on the FS lane finishing the modules |
| L2 | 60–90 min (UI branch / derive / configuration ≈ 20 min; puts ≈ 10; one kit regen; assemblies) |
| L3 | export ≈ 5 min, then the checks run (measured on the round-11 concept: see `checks/README.md`) |
| L4 | 3 reviewers in parallel, about 40 min |
