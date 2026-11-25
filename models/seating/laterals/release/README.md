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
| What it is / safety | `README.md` § What it is; `release/src/safety.md` |
| BOM, checklist | `viewer/review_r5c/BOM_r5c.md` (printed / bought tables, notes); orientation joined from the `PRINT_GUIDE.md` part table by code |
| Print settings | `PRINT_GUIDE.md` (coupon-first line, part table, modifiers, PTFE); `release/src/print_settings.md` |
| Rod gauge | `release/src/rod_gauge.md`; pin length = `SIDEPAD_PIN2_L` in `headrest/generator/rod_cutting_gauge.py`; counts from the BOM |
| Assembly | `PRINT_GUIDE.md` assembly order; `review/assembly_*.png`, `review/fitted_on_chair.png` |
| Fitting | `release/src/fitting.md`; `ROUND5_PLAN.md` §3.4 heights, §3.5 depth pieces; `review/heights.png` |
| Connect / release | `release/src/connect_release.md`; `PRINT_GUIDE.md` release paragraph; `review/connect.png` etc. |
| Test plan | `ROUND5_PLAN.md` § 5c tests |
| Deviations | `REVIEW.md` § Deviations already listed for the owner |
| Revision history | `release/CHANGELOG.md` + the dated top-level headings of `REVIEW.md` |

Source text can use `{{const:<file>:<NAME>}}` (a Python constant) and `{{bom:<part no.>:<column>}}`.

## Finishing it after the final CAD
1. Update the sources above (BOM, PRINT_GUIDE, README, ROUND5_PLAN/REVIEW) for the final latch; fill the `> TO FILL` boxes in
   `release/src/*.md` and `CHANGELOG.md`.
2. Put the key images in `review/` (list in `review/README.md`) and the STLs in `stl/` (names in `stl/README.md`).
3. Check each section in the PDF, then set `confirmed = true` for it in `buildpack.toml`; fill `release_date` and `onshape`.
4. `python3 release/build.py --check --strict-stl` passes -> commit the PDFs.
