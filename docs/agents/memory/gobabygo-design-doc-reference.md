---
name: gobabygo-design-doc-reference
description: "The owner considers the side-pad round 5 review page a reference \"good design document\"; reuse its structure for future GbG design rounds"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-19T19:27:32.174Z
---

On 2026-11-19 the owner asked to keep the side-pad round 5 review page in git as "a good reference of a good design document". It lives at go-baby-go-core `models/seating/laterals/viewer/` (site/ + README.md) and is published at https://claude.ai/artifact/KMEgh4mT1TpXPVEQzjZHZK.

**Why:** the owner reviews by looking. This page let them decide quickly because it showed the current direction first, built on real geometry, with the reasons behind it.

**How to apply:** for future GbG design rounds (headrest, pommel, laterals), build the review document the same way:
- The agreed direction comes first. Once a design is replaced (e.g. the old v1.1 wing mount), REMOVE it from models and the page entirely: the owner found the leftover old-mount sockets/holes confusing and ugly (2026-11-19). Git history keeps it; a faint size-reference ghost is the most that may remain.
- Real 3D geometry on the actual chair, with toggles for states such as kit on/off and variants.
- A cutaway comparing old and new mechanisms, with an interactive press slider.
- Ranges checked against user requirements (child sizes and conditions).
- A numbered parts list with a sketch of each part, plus an exploded assembly.
- A plan-of-record markdown with every item tagged AGREED / RECOMMENDED / OPEN.
- Keep it in git and make it self-contained, including its data.

Related: [[gobabygo-cad-quality-gate]], [[gobabygo-chair-onshape]].

Mock fidelity (owner, 2026-11-19): option mockups must be convincing, not rough. Build them on the real CAD meshes, with real boolean cuts, real rounded lips and smooth shading, and close-ups checked before showing. "No cutting corners, I need to see how it can look." Label any approximate part where it appears.
