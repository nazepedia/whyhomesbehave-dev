# Schema Repair Report — Batch 2 — 2027-01-01

## Scope
- Repository: `nazepedia/whyhomesbehave-dev`
- Base branch: `master`
- Repair branch: `ai/schema-repair-20270101-141500`
- Current batch: 20 zh-TW article JSON files from `Tool/GITHUB_SCHEMA_REPAIR_PROMPT.md`
- Repaired and article-level validated: **12**
- Deferred as unresolved: **8**
- The en-US counterpart files for the repaired articles were empty and were left unchanged.

## Repairs applied
- Completed missing `publisher`, `source_type`, and `published_at` metadata.
- Replaced generic institution homepages with directly relevant primary/technical source pages where identified.
- Entered publication dates only when an exact date was verified; otherwise `published_at` is an empty string.
- Set `accessed_at` to `2027-01-01`.
- Added missing claim-level `supports` and `limitations` based on independently mapped sources.
- Completed missing visible `source_note.text` fields, list styles, callout titles and table captions.
- Normalized one legacy table from `columns` to the required `headers` field without changing its rows.

## Validation
All 12 repaired article files passed article-level checks for:
- JSON parsing, article identity and required top-level fields.
- Source IDs/order, claim IDs and source-to-claim mapping.
- Required source and claim fields, HTTPS URLs and date formats.
- Traditional Chinese source support/limitation text.
- Visible source notes for every declared source.
- Paragraph, heading, list, table, callout and source-note schemas.
- Unique heading IDs and at least one H2.

The full-site `Tool/build_site.py` build was **not executed**. Article-level validation is not a substitute for a full repository build.

## Repaired files
- `Source/content/zh-tw/articles/what-is-the-difference-between-absolute-humidity-and-relative-humidity.json`
- `Source/content/zh-tw/articles/why-can-a-basement-stay-damp-after-dehumidifying.json`
- `Source/content/zh-tw/articles/how-does-roof-color-affect-attic-temperature.json`
- `Source/content/zh-tw/articles/what-happens-when-warm-moist-air-hits-a-cold-surface.json`
- `Source/content/zh-tw/articles/what-is-the-dew-point-and-why-does-it-matter-indoors.json`
- `Source/content/zh-tw/articles/what-is-the-stack-effect-in-a-multi-story-house.json`
- `Source/content/zh-tw/articles/why-can-a-forced-air-system-create-uneven-temperatures.json`
- `Source/content/zh-tw/articles/why-can-a-refrigerator-exterior-collect-condensation.json`
- `Source/content/zh-tw/articles/why-can-a-return-air-vent-location-matter.json`
- `Source/content/zh-tw/articles/why-can-a-shower-door-stay-wet-longer-than-expected.json`
- `Source/content/zh-tw/articles/what-role-does-soil-moisture-play-under-a-slab.json`
- `Source/content/zh-tw/articles/why-can-a-house-in-a-humid-climate-need-different-strategies.json`

## Deferred — not modified
1. `why-can-a-cold-wall-in-a-corner-show-mold.json` — Claim C03-01 currently maps only to ASHRAE16; no independently checked source in the current mapping supports the thermal-bridge/local-cold-spot claim.
2. `why-do-mirrors-fog-even-with-a-bathroom-fan.json` — Claim C01 maps only to ASHRAE Handbook—Fundamentals; no independent source was available in the current mapping.
3. `what-is-the-effect-of-a-humidifier-on-a-forced-air-system.json` — Claim C2-02 maps only to ASHRAE Handbook; the duct high-limit humidity control and airflow interlock detail lacks an independently checked mapped source.
4. `why-can-a-house-feel-drafty-even-when-windows-are-closed.json` — Claim clm-b06-09-03 maps only to ASHRAE Handbook/Standard 55; the mapped sources do not independently establish the radiant-asymmetry/cold-downdraft claim.
5. `what-is-the-difference-between-surface-condensation-and-interstitial-condensation.json` — Claim C04 asserts that air leakage and thermal bridges commonly co-occur and compound; that assertion is not supported by the mapped ISO 13788 simplified vapor-diffusion method.
6. `why-can-a-humidifier-make-a-room-feel-warmer.json` — Claim WHB-MOI-005-C01 maps only to ASHRAE Handbook; no independently checked source was available in its current mapping.
7. `what-role-does-thermal-bridging-play-in-window-condensation.json` — Claim C04 asserts combined occurrence of thermal bridging and air leakage; the mapped ISO 13788 method does not assess airflow, and the other mapped support was not independently checked.
8. `why-can-a-metal-window-frame-sweat-more-than-glass.json` — Claim C01 gives a set of specific thermal-conductivity values for aluminum, glass, PVC and cork; the existing non-ASHRAE mapped citation does not independently verify that full set of values.

These eight files are deliberately deferred rather than filling missing evidence with unsupported statements or guessed material values.
