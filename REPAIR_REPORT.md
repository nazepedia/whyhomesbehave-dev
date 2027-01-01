# Schema Repair Report — 2027-01-01

## Scope
- Repository: `nazepedia/whyhomesbehave-dev`
- Base branch: `master`
- Repair branch: `ai/schema-repair-20270101-124657`
- Batch size: 10 zh-TW articles.
- The corresponding en-US files were empty in the repository and were not populated or modified.

## Repairs
- Completed source publisher and source type metadata.
- Added `published_at`; exact dates were recorded only when verifiable. Unknown dates remain empty strings.
- Replaced generic institutional landing pages with more relevant source pages where identified.
- Added claim-level `supports` and `limitations`.
- Completed visible `source_note.text` fields.
- Corrected missing list styles, table caption and callout titles.
- Added required claim `text` fields to the double-glazing article while retaining existing `statement` text.
- Corrected the EPA humidity guidance in that article to 30%–60%, describing it as general mold-risk guidance rather than a no-condensation guarantee.

## Validation
All ten files were parsed and checked for:
- source and claim IDs and cross-references;
- required source and claim fields;
- HTTPS source URLs and publication/access date fields;
- visible source notes for each listed source;
- valid list styles, table captions and callout titles.

The full repository build via `Tool/build_site.py` was not executed. A local clone attempt failed because this environment could not resolve `github.com`. Article-level validation is not a claim that the full website build passed.

## Files
- `Source/content/zh-tw/articles/how-does-insulation-in-a-wall-change-heat-flow.json`
- `Source/content/zh-tw/articles/what-is-the-relationship-between-relative-humidity-and-condensation-risk.json`
- `Source/content/zh-tw/articles/why-can-a-basement-ceiling-show-condensation.json`
- `Source/content/zh-tw/articles/why-can-a-room-with-a-closed-door-overheat.json`
- `Source/content/zh-tw/articles/why-can-a-glass-door-to-an-unheated-space-sweat.json`
- `Source/content/zh-tw/articles/how-does-air-sealing-affect-condensation-on-windows.json`
- `Source/content/zh-tw/articles/how-does-double-glazing-change-condensation-risk.json`
- `Source/content/zh-tw/articles/why-can-an-attic-stay-hot-even-after-sunset.json`
- `Source/content/zh-tw/articles/how-does-cooking-with-a-lid-change-moisture-release.json`
- `Source/content/zh-tw/articles/what-is-the-combined-effect-of-air-sealing-and-insulation.json`
