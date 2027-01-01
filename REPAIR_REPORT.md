# Article Schema Repair Report — Batch 2 — 2027-01-01

## Scope
- Repository: `nazepedia/whyhomesbehave-dev`
- Base branch: `master`
- Repair branch: `ai/schema-repair-20270101-141500`
- Current prompt batch: **20** Traditional Chinese article JSON files.
- Repaired and article-level validated: **20 / 20**.
- The corresponding en-US article files were empty and were left unchanged.

## Repairs applied
- Completed required source publisher, source type, publication date and access date metadata.
- Replaced generic institution homepages with relevant official, standards, technical or research pages where available.
- Entered publication dates only where an exact date was verified; otherwise `published_at` remains an empty string.
- Added missing claim-level `supports` and `limitations`.
- Completed missing visible `source_note.text`, list styles, callout titles and table captions.
- Added independently checked supporting references where the original mapping was insufficient, including AHRI humidifier controls, NISTIR 4821 envelope-junction defects, Building Science Corporation BSD-011 thermal-bridge guidance, a peer-reviewed Indoor and Built Environment study on cold vertical surfaces, and National Weather Service dew-point guidance.
- Preserved all pre-existing source IDs and claim IDs; new source IDs were added only as additional references.
- Revised the surface/interstitial condensation claim to distinguish air leakage from conductive thermal bridging and avoid claiming that ISO 13788 models airflow.
- Replaced unverified exact material-conductivity values in the metal-frame article with a qualitative comparison.
- Clarified that relative humidity can influence thermal comfort but does not itself prove that room dry-bulb temperature has increased.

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

## Files in this batch
- `Source/content/zh-tw/articles/what-is-the-difference-between-absolute-humidity-and-relative-humidity.json`
- `Source/content/zh-tw/articles/why-can-a-basement-stay-damp-after-dehumidifying.json`
- `Source/content/zh-tw/articles/why-can-a-cold-wall-in-a-corner-show-mold.json`
- `Source/content/zh-tw/articles/why-do-mirrors-fog-even-with-a-bathroom-fan.json`
- `Source/content/zh-tw/articles/how-does-roof-color-affect-attic-temperature.json`
- `Source/content/zh-tw/articles/what-happens-when-warm-moist-air-hits-a-cold-surface.json`
- `Source/content/zh-tw/articles/what-is-the-dew-point-and-why-does-it-matter-indoors.json`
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
- This batch remains in Pull Request #2; `master` was not modified directly.
- Pull Request #2 has not been merged.
