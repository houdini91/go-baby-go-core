# API budget: what each step costs, and what a lane may spend

**Why this exists.** On 28–29 Nov 2026 the CAD lanes hit an account-wide REST 429 (Retry-After about 18 h, extended by retries). Three causes:
- regen polling of `/features` and `/parts`;
- two overlapping full Part Studio regens (PS1 and the scratch PS), which gave about 2 h of 500/503 that scripts retried;
- repeated assembly reads.

Under that 429 the Onshape web UI can't regenerate a Part Studio either, so the owner's own work stops too. The owner plans weeks more design work. **Never hit the limit again** is the rule this page serves.

Every browser REST call goes through the governor (`scripts/osh/governor.py`, via `gfetch` in `helpers.js`; how it works: `onshape-rest.md` §Governor). These numbers are its defaults (`governor.py config` shows them; lead-only changes).

## Global limits (all lanes, agents and tabs together)
| Limit | Default |
|---|---|
| REST calls in any 60 s | 6 |
| REST calls in any hour | 60 |
| `/featurescript` calls an hour | 4 |
| `GET /features` calls an hour | 8 |
| Part Studio regens in flight | 1 (regen mutex) |
| STOP after a 429 | Retry-After + 15 min (2 h without a Retry-After) |
| STOP after a 500/502/503/504 | 30 min |

The MCP (`mcp__onshape__*`) is a separate allocation, metered by `get_api_usage`: about 60 requests a lane, and 10–27 per `test_feature` (measured 27 on 30 Nov–1 Dec for large stubs). The governor does not count MCP calls. But an MCP `put_featurescript` into a studio that feeds a Part Studio in our document IS a regen: take the mutex first (`governor.py lock <lane> <PS eid> mcp-put`, then `unlock <lane>` after the check).

## Per-lane budgets (REST, browser)
| Lane kind | Budget | Notes |
|---|---|---|
| Build lane (one milestone: scratch + FS1 push, checks, one export) | **about 60** | the default `lane_budget` |
| Export-only lane | about 15 | 2 mvs + translation + downloads |
| Review / assembly check only | about 10 | |
| MCP-only lane (inner loop, no browser) | 0 REST | MCP about 60 |

The lead raises one lane's budget with `governor.py budget <lane> <n>`, and only for a reason written in the brief.

## What each step costs (REST calls through gfetch)
| Step | Calls | Detail |
|---|---|---|
| `signedIn()` | 1 | documents GET |
| `copyEl(PS1, 'SCRATCH lNN')` | 3 | copy + metadata GET + POST. **It is a full regen: it takes the mutex.** |
| `pushFS(fs, name)` | 3 | FS GET + POST + featurespecs. Takes the mutex. The gate itself costs 0. |
| `settle(ps, want)` | 1–5 | ONE wait of the expected regen time (PS1 600 s, scratch / default 300 s), then 1 `/parts` per check, at most 5 checks at gaps of 60, 120, 240 and 480 s |
| `postPush(ps, fs, want)` | 4 | specs + parts + `/features` + `/featurescript` |
| `repointAll(ps, from, to)` | 2 + 2 per feature | features GET + elements, then DELETE + POST per feature. Takes the mutex. |
| `addFeat` / `updFeat` / `repoint` | 2–3 | elements (+ features GET) + POST. Each takes the mutex. |
| `elMv` | 1 | |
| Export: `trStart` + `trGet` | 2 + 2 | parts + translation POST; translation GET + externaldata. Call `trGet` once, after `wait_result.sh`, never in a loop. |
| `psStatus` | 2 | `/features` + parts |
| Assembly read | 1 each | read once per milestone; never loop it |

## A build lane in about 60 calls
| Phase | Calls |
|---|---|
| `signedIn` | 1 |
| scratch: `copyEl` PS1 + FS, then settle | 6 + ≤ 5 |
| scratch: `repointAll` (2 features) + settle | 6 + ≤ 5 |
| scratch: `pushFS` + settle + `postPush` | 3 + ≤ 5 + 4 |
| FS1: `pushFS` + settle + `postPush` | 3 + ≤ 5 + 4 |
| review assembly + kit-off check | 2 |
| export: 2 × `elMv`, `trStart`, `trGet` | 6 |
| **Total** | **about 55** (counting 5 per settle; usually 1–2) |

A second FS1 push in the same lane is a budget breach: fix it in the MCP loop (SKILL.md §4), not with another push.

## Reporting (every lane)
- STATE.md API line: `governor.py status --lane lNN` prints it: calls used / budget, statuses, refusals, the global hour count, STOP.
- Lane report: the REST calls used vs the budget, MCP remaining at start → end, any STOP or refusal and what triggered it.

## Biggest lever (not built yet)
A full PS1 regen per push (170–210 s measured, over 60 min worst seen; 236 chair features) is the main cost and the main 429 risk. The kit-only Part Studio (`fast-architecture.md`, **top priority** after the merge) cuts each push to the kit alone.
