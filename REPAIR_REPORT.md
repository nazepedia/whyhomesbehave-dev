# Article Schema Repair Report — Batch 2 — 2027-01-01

## Scope
- Repository: `nazepedia/whyhomesbehave-dev`
- Base branch: `master`
- Repair branch: `ai/schema-repair-20270101-141500`
- Current prompt batch: 20 Traditional Chinese article JSON files.
- Repaired and article-level validated: **20 / 20**.
- The corresponding en-US article files were empty and were left unchanged.

## Repairs applied
- Completed required source publisher, source type, publication date and access date metadata.
- Replaced generic institution homepages with relevant official, standards, technical or research pages where available.
- Entered publication dates only where an exact date was verified; otherwise `published_at` remains an empty string.
- Added missing claim-level `supports` and `limitations`.
- Completed missing visible `source_note.text`, list styles, callout titles and table captions.
- Added independently checked source records where the original source mapping did not independently support a claim:
  - AHRI humidifier guidance for duct high-limit and airflow-proving controls.
  - NISTIR 4821 for building-envelope junctions where air leakage, insulation discontinuities and thermal bridges can co-exist.
  - Building Science Corporation BSD-011 for thermal bridges and local cold spots at building intersections.
  - A peer-reviewed Indoor and Built Environment study for discomfort near cold vertical surfaces due to downdraft and radiant heat exchange.
  - National Weather Service dew-point guidance for surface condensation conditions.
- Preserved all pre-existing source IDs and claim IDs; added new source IDs only as additional references.
- Revised the surface/interstitial condensation claim to distinguish air leakage from conductive thermal bridging and avoid claiming that ISO 13788 models airflow.
- Revised the metal-frame article's unsupported exact conductivity values into a qualitative comparison. The article no longer presents unverified numeric conductivity figures.
- Clarified that relative humidity can influence thermal comfort but does not itself prove the room dry-bulb temperature has increased.

## Validation
All 20 article JSON files passed article-level checks for:
- JSON parsing, locale and translation identity.
- Source ID order, claim ID consistency and source-to-claim references.
- Required source and claim fields; HTTPS source URLs and valid publication/access date formats.
- Traditional Chinese source support and limitation descriptions.
- Visible source notes for every declared source.
- Supported paragraph, heading, list, table, callout and source-note block structures.
- Unique heading IDs and at least one H2 heading per article.

The full repository build using `Tool/build_site.py` was **not executed** in this environment. Article-level validation is not a substitute for a full-site build.

## Articles included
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
- `Source/content/zh-tw/articles/what-is-the-difference-between-absolute-humidity-and-relative-humidity.json`
- `Source/content/zh-tw/articles/why-can-a-basement-stay-damp-after-dehumidifying.json`
- `Source/content/zh-tw/articles/how-does-roof-color-affect-attic-temperature.json`
- `Source/content/zh-tw/articles/what-happens-when-warm-moist-air-hits-a-cold-surface.json`
- `Source/content/zh-tw/articles/what-is-the-dew-point-and-why-does-it-matter-indoors.json`
- `Source/content/zh-tw/articles/why-can-a-cold-wall-in-a-corner-show-mold.json`
- `Source/content/zh-tw/articles/why-do-mirrors-fog-even-with-a-bathroom-fan.json`
- `Source/content/zh-tw/articles/what-is-the-effect-of-a-humidifier-on-a-forced-air-system.json`
- `Source/content/zh-tw/articles/what-is-the-stack-effect-in-a-multi-story-house.json`
- `Source/content/zh-tw/articles/why-can-a-forced-air-system-create-uneven-temperatures.json`
- `Source/content/zh-tw/articles/why-can-a-house-feel-drafty-even-when-windows-are-closed.json`
- `Source/content/zh-tw/articles/why-can-a-refrigerator-exterior-collect-condensation.json`
- `Source/content/zh-tw/articles/why-can-a-return-air-vent-location-matter.json`
- `Source/content/zh-tw/articles/why-can-a-shower-door-stay-wet-longer-than-expected.json`
- `Source/content/zh-tw/articles/what-is-the-difference-between-surface-condensation-and-interstitial-condensation.json`
- `Source/content/zh-tw/articles/what-role-does-soil-moisture-play-under-a-slab.json`
- `Source/content/zh-tw/articles/what-role-does-thermal-bridging-play-in-window-condensation.json`
- `Source/content/zh-tw/articles/why-can-a-house-in-a-humid-climate-need-different-strategies.json`
- `Source/content/zh-tw/articles/why-can-a-humidifier-make-a-room-feel-warmer.json`
- `Source/content/zh-tw/articles/why-can-a-metal-window-frame-sweat-more-than-glass.json`

## Branch policy
- This batch remains in a pull request; `master` was not modified directly.
- The PR has not been merged.
