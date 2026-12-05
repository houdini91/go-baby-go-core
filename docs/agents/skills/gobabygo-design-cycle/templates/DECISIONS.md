# Decisions: GoBabyGo <add-on>

<!-- Gate 7. One file per add-on: docs/design/onshape-notes/addons/<addon>/DECISIONS.md. Newest at the top.
     Read it at gate 1. Grep it before asking anything. Never re-ask a CLOSED item. Re-open only with new evidence (REOPENED BY EVIDENCE).
     A decision without the owner's words is RECOMMENDED (not owner-confirmed), not CLOSED.
     Status: CLOSED | OPEN | RECOMMENDED | REJECTED (paper | proof) | REOPENED BY EVIDENCE | ACCEPTED DEVIATION -->

## D-<addon>-<NNN> <short title>
- **Date:** YYYY-MM-DD. **Round:** <round>. **Status:** CLOSED
- **Asked:** "<the question exactly as asked>" (page: <artifact URL>)
- **Answer:** <option>. Owner: "<their words>"
- **Evidence:** <round dir>/concepts/<key>/PROOFS.md (verdict PASS, export mv <8>); expert proposals <paths>
- **Rules out:** <what this closes, e.g. "any concept with a turn in the connect motion">
- **Constants frozen:** <round dir>/HANDOFF/constants.json (if it led to CAD)

## D-<addon>-<NNN> <rejected concept>
- **Date:** YYYY-MM-DD. **Status:** REJECTED (proof)
- **Why:** <check> <rule id> <measured> vs <limit> (<log path>). Not fixable inside the rules because <reason>.

## D-<addon>-<NNN> <accepted deviation>
- **Date:** YYYY-MM-DD. **Status:** ACCEPTED DEVIATION
- **What:** <rule id> <target> → <accepted value> (owner: "<words>"). Example r5c: L-LO arm rest 9.1 mm vs 12; wobble ~0.9 mm at 60 mm; 60 °C below the fuse.

## D-<addon>-<NNN> <re-opened item>
- **Date:** YYYY-MM-DD. **Status:** REOPENED BY EVIDENCE (was D-<addon>-<MMM>)
- **Evidence:** CAD lane <N> measured <number> (<check, export mv>); outside the proved range <range>.
- **Next:** gate 3 re-proof → <result> → <new question / same decision stands>
