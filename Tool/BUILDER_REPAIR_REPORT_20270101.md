# Builder Error Repair Report — 2027-01-01

## Scope

修復來源為 `Tool/BUILDER_ERROR.txt`（掃描時間：2027-01-01 15:54:16）。該檔列出 **39 個 builder errors，涉及 30 篇 zh-TW 文章**。所有修改均依目前 `Tool/build_site.py`、`Source/templates/ARTICLE_SPEC.md` 與 `PreservedConfig/navigation.json` 執行，沒有放寬驗證規則，也沒有修改 builder 或 navigation 設定。

## 修復統計

| 錯誤類型 | 數量 | 修正 |
|---|---:|---|
| 未註冊的 `related_topic_ids` | 28 | 移除舊系統中已不再註冊的 topic IDs，改以該文章目前的有效 `topic_id` 作為相關主題 |
| `related_articles` 使用物件而非 slug 字串 | 9 | 保留原順序與原有 slug，轉為字串陣列 |
| `content_id` 超過 64 字元 | 2 | 改成符合 ID regex 的短識別碼，並同步 `translation_of` 以維持兩欄相等 |
| **合計** | **39** | **30 篇文章** |

## 必要識別碼修正

兩篇文章的英文配對檔在目前 master 中均為 0 bytes 空檔，因此沒有重建或填入英文文章。

| zh-TW article | 舊 content_id | 新 content_id |
|---|---|---|
| `what-is-the-difference-between-sensible-and-latent-heat-in-a-house.json` | `what-is-the-difference-between-sensible-and-latent-heat-in-a-house` | `whb-heat-sensible-latent-01` |
| `what-is-the-relationship-between-relative-humidity-and-condensation-risk.json` | `whb-zh-what-is-the-relationship-between-relative-humidity-and-condensation-risk` | `whb-cond-relative-humidity-risk-01` |

以上兩篇的 `translation_of` 已同步改為相同的新 `content_id`。其他文章的 `content_id`、`slug`、`translation_of` 均未變更。

## 修改檔案

以下 30 個檔案都只修改錯誤訊息指出的相關欄位（`related_topic_ids`、`related_articles`），以及上述兩篇必要的 `content_id` / `translation_of`：

- `Source/content/zh-tw/articles/how-does-double-glazing-change-condensation-risk.json`
- `Source/content/zh-tw/articles/how-does-indoor-air-temperature-affect-window-condensation.json`
- `Source/content/zh-tw/articles/how-does-insulation-in-a-wall-change-heat-flow.json`
- `Source/content/zh-tw/articles/how-does-roof-color-affect-attic-temperature.json`
- `Source/content/zh-tw/articles/how-does-solar-gain-through-windows-affect-room-temperature.json`
- `Source/content/zh-tw/articles/how-does-wind-affect-heat-loss-from-a-house.json`
- `Source/content/zh-tw/articles/what-is-the-difference-between-a-vented-and-unvented-attic.json`
- `Source/content/zh-tw/articles/what-is-the-difference-between-conduction-convection-and-radiation-in-a-house.json`
- `Source/content/zh-tw/articles/what-is-the-difference-between-sensible-and-latent-heat-in-a-house.json`
- `Source/content/zh-tw/articles/what-is-the-difference-between-surface-condensation-and-interstitial-condensation.json`
- `Source/content/zh-tw/articles/what-is-the-relationship-between-relative-humidity-and-condensation-risk.json`
- `Source/content/zh-tw/articles/what-is-the-role-of-air-sealing-in-heat-control.json`
- `Source/content/zh-tw/articles/what-is-the-stack-effect-in-a-multi-story-house.json`
- `Source/content/zh-tw/articles/what-is-thermal-mass-and-how-does-it-affect-a-house.json`
- `Source/content/zh-tw/articles/what-role-does-thermal-bridging-play-in-window-condensation.json`
- `Source/content/zh-tw/articles/why-can-a-basement-stay-cool-in-summer.json`
- `Source/content/zh-tw/articles/why-can-a-closed-attic-hatch-cause-heat-problems.json`
- `Source/content/zh-tw/articles/why-can-a-closet-door-show-condensation.json`
- `Source/content/zh-tw/articles/why-can-a-duct-in-an-unconditioned-space-lose-heat.json`
- `Source/content/zh-tw/articles/why-can-a-forced-air-system-create-uneven-temperatures.json`
- `Source/content/zh-tw/articles/why-can-a-house-feel-drafty-even-when-windows-are-closed.json`
- `Source/content/zh-tw/articles/why-can-a-house-with-good-insulation-still-feel-cold.json`
- `Source/content/zh-tw/articles/why-can-a-metal-window-frame-sweat-more-than-glass.json`
- `Source/content/zh-tw/articles/why-can-a-new-window-still-show-condensation.json`
- `Source/content/zh-tw/articles/why-can-a-return-air-vent-location-matter.json`
- `Source/content/zh-tw/articles/why-can-a-room-with-a-closed-door-overheat.json`
- `Source/content/zh-tw/articles/why-can-a-skylight-collect-more-condensation.json`
- `Source/content/zh-tw/articles/why-can-an-attic-stay-hot-even-after-sunset.json`
- `Source/content/zh-tw/articles/why-can-an-upstairs-bedroom-be-hotter-at-night.json`
- `Source/content/zh-tw/articles/why-do-mirrors-fog-even-with-a-bathroom-fan.json`

## Validation performed

- Re-read all 30 changed article JSON files from the repair branch; each parsed as JSON.
- Confirmed all 30 `content_id` values match the builder's ID regex and are at most 64 characters.
- Confirmed each `translation_of` equals its `content_id`.
- Confirmed each `related_topic_ids` entry belongs to the current zh-TW navigation set: `moisture`, `condensation`, `heat-airflow`.
- Confirmed every `related_articles` value is a lowercase hyphenated slug string, with no duplicates or self-links.
- Confirmed all related article slugs referenced by the changed files resolve to existing zh-TW article files.
- Confirmed the PR branch changes exactly the 30 zh-TW article JSON files, plus this report.
- No English empty counterpart was populated.

## Not performed

未在本次 GitHub connector 工作階段執行完整 `python Tool/build_site.py`；本次驗證是對錯誤檔列出的欄位、完整 JSON 解析及 GitHub branch 內容所做的檢查，並不等同於完整網站建置成功。合併後仍須在專案工作目錄重跑完整建置，以確認是否還有錯誤檔未列出的後續問題。

## Delivery

- Branch: `ai/fix-builder-errors-20270101`
- Base: `master`
- 不直接修改 master，未合併 PR。
