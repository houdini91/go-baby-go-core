# Side pads r5c: release docs (build pack + checklist)

Two A4 PDFs, generated, committed next to their sources:
- `GbG_SidePads_r5c_BuildPack.pdf`: cover, what it is + safety, BOM, print settings, rod gauge, assembly, fitting,
  connect/release for parents, test plan, deviations, revision history, and (while a draft) the list of open TO FILL items.
- `GbG_SidePads_r5c_Checklist.pdf`: one page, tick boxes, parts and hardware, from the same BOM.

## Rebuild
```
cd models/seating/laterals
python3 release/build.py            # both PDFs (needs python-markdown + google-chrome; pdfinfo/pdftoppm optional)
python3 release/build.py --check    # exit 1 while anything is unfinished (see below)
python3 release/build.py --png      # also render pages 1-3 + the checklist to release/_build/*.png to look at
python3 release/build.py --selftest # proves the check: fails here, passes on a filled-in temp copy, catches 3 removals
```
`--check` fails on: any TO FILL box (in a source, an unconfirmed section, an empty cover field, a missing print orientation
or BOUGHT/STOCK flag), any missing image, any printed BOM part number without a row in `stl/README.md`, a missing
source/heading, and a checklist longer than one page. `--strict-stl` also fails on STL files not yet in `stl/`.

## Where each fact lives (no second copy)
`buildpack.toml` maps every section to its sources; the PDF prints the source under each heading.

| Section | Source |
|---|---|
| Cover | `buildpack.toml [pack]` (version, status, release date, Onshape version), `review/cover.png`, git HEAD |
| What it is / safety | `release/src/what_it_is.md` (Concept A; the design README still describes the turn mechanism); `release/src/safety.md` |
| BOM, checklist | `viewer/review_r5c/BOM_r5c.md` (printed / bought tables, notes); orientation joined from the `PRINT_GUIDE.md` part table by code |
| Print settings | `PRINT_GUIDE.md` (coupon-first line, part table, modifiers, PTFE); `release/src/print_settings.md` (filament + strength zones per part, the GA tool orientation via `[pack] print_extra`) |
| Rod gauge | `release/src/rod_gauge.md`; pin length = `SIDEPAD_PIN2_L` in `headrest/generator/rod_cutting_gauge.py`; counts from the BOM |
| Assembly | `PRINT_GUIDE.md` assembly order; `review/assembly_*.png`, `review/fitted_on_chair.png` |
| Fitting | `release/src/fitting.md`; `ROUND5_PLAN.md` §3.4 heights, §3.5 depth pieces; `review/heights.png` |
| Connect / release | `release/src/connect_release.md` (the four parent boxes, from the `PRINT_GUIDE.md` connect / release text); `review/connect.png` etc. |
| Test plan | `release/src/tests.md` (PRINT_GUIDE coupon tests + ROUND5_PLAN 5c.T1/T2/T11/T12; ROUND5_PLAN § 5c tests still lists the turn mechanism) |
| Deviations | `release/src/deviations.md` (from ACCEPTANCE lanes 28-30, STATE lane 32, PRINT_GUIDE; REVIEW.md § Deviations is the lane 15 list) |
| Revision history | `release/CHANGELOG.md` + the dated top-level headings of `REVIEW.md` |

Two more markers fail the check like TO FILL, so nothing unsettled slips into a release: `[CHECK after final CAD: ...]` for a value
the CAD lane may still change, and `[OWNER CONFIRM: ...]` for a fact only the owner can settle (also as a BOM Source cell starting
`OWNER CONFIRM`). Remove the marker once the value is checked.

Source text can use `{{const:<file>:<NAME>}}` (a Python constant) and `{{bom:<part no.>:<column>}}`.

## Finishing it after the final CAD
1. Update the sources above (BOM, PRINT_GUIDE, README, ROUND5_PLAN/REVIEW) for the final latch; fill the `> TO FILL` boxes in
   `release/src/*.md` and `CHANGELOG.md`.
2. Put the key images in `review/` (list in `review/README.md`) and the STLs in `stl/` (names in `stl/README.md`).
3. Check each section in the PDF, then set `confirmed = true` for it in `buildpack.toml`; fill `release_date` and `onshape`.
4. `python3 release/build.py --check --strict-stl` passes -> commit the PDFs.
