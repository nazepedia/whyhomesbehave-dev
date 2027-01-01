# 第四批 zh-TW 文章 Schema 修復報告

- Repository: `nazepedia/whyhomesbehave-dev`
- Branch: `ai/schema-repair-20270101-batch4`
- Base branch: `master`
- Base commit: `131142324be4c3813ef3804123eb48a8974bb2e5c549f20601fd027f5a81288e`
- 掃描日期：`2027-01-01`
- 範圍：本批 `current_batch_paths` 指定的 30 篇 zh-TW 文章
- 狀態：30 篇均已修改並通過本次文章層級結構檢查；未執行整站建置。

## 共通修復

- 將舊版 Claim `statement` 搬入正式欄位 `text`；補齊缺失的 `risk_level`、`supports`、`limitations`。
- 將來源舊欄位 `organization` 正規化為 `publisher`；補齊缺失的 `source_type`、`published_at`、`accessed_at`。無法確認來源精確發布日者保留空字串；查閱日期設為 `2027-01-01`。
- 補齊缺少的 callout 標題及 source_note 文字；將 list.style 正規化為 `unordered`。
- 修正 6 篇文章的 table schema：將 `columns` 改為 `headers`（適用時），或補上必要的 `caption`。
- 保留原有 `content_id`、`slug`、`translation_of`、Claim ID、Source ID 及 Claim／Source 對應。對原始 Source 紀錄中存在的 `claim_ids` 額外映射，已從 master 原檔回復保留。
- 本批 30 個 en-US 對應檔均確認為空白，依指令未重建、未修改。

## 修復檔案

- `Source/content/zh-tw/articles/what-is-the-role-of-ventilation-in-moisture-control.json`
- `Source/content/zh-tw/articles/why-can-a-basement-stay-cool-in-summer.json`
- `Source/content/zh-tw/articles/why-can-a-closed-attic-hatch-cause-heat-problems.json`
- `Source/content/zh-tw/articles/why-can-a-duct-in-an-unconditioned-space-lose-heat.json`
- `Source/content/zh-tw/articles/why-can-a-house-feel-damp-even-when-the-hygrometer-reads-low.json`
- `Source/content/zh-tw/articles/why-can-a-wet-basement-wall-dry-slowly.json`
- `Source/content/zh-tw/articles/why-can-a-closet-door-show-condensation.json`
- `Source/content/zh-tw/articles/why-can-a-basement-floor-feel-cold-and-damp.json`
- `Source/content/zh-tw/articles/why-can-a-car-windshield-fog-from-the-inside.json`
- `Source/content/zh-tw/articles/why-can-a-single-pane-window-show-more-condensation.json`
- `Source/content/zh-tw/articles/why-can-indoor-air-quality-and-humidity-be-linked.json`
- `Source/content/zh-tw/articles/how-does-relative-humidity-change-with-temperature.json`
- `Source/content/zh-tw/articles/what-is-vapor-diffusion-through-concrete.json`
- `Source/content/zh-tw/articles/how-does-a-sump-pump-affect-basement-moisture.json`
- `Source/content/zh-tw/articles/what-happens-when-humid-air-meets-a-cold-duct.json`
- `Source/content/zh-tw/articles/why-can-a-portable-dehumidifier-ice-up.json`
- `Source/content/zh-tw/articles/why-can-a-radiant-floor-system-feel-different-from-forced-air.json`
- `Source/content/zh-tw/articles/why-can-a-closed-crawl-space-still-have-moisture-issues.json`
- `Source/content/zh-tw/articles/how-does-a-heat-pump-interact-with-house-airflow.json`
- `Source/content/zh-tw/articles/how-does-a-vapor-retarder-on-the-wrong-side-cause-problems.json`
- `Source/content/zh-tw/articles/how-does-air-leakage-at-electrical-outlets-affect-comfort.json`
- `Source/content/zh-tw/articles/what-is-the-effect-of-a-kitchen-range-hood-on-house-pressure.json`
- `Source/content/zh-tw/articles/what-is-the-role-of-a-whole-house-fan.json`
- `Source/content/zh-tw/articles/what-is-the-role-of-soffit-vents-in-attic-ventilation.json`
- `Source/content/zh-tw/articles/why-can-a-bathroom-fan-that-vents-into-the-attic-cause-problems.json`
- `Source/content/zh-tw/articles/why-can-a-concrete-slab-on-grade-feel-cold-in-winter.json`
- `Source/content/zh-tw/articles/why-can-a-high-ceiling-room-feel-cooler-or-warmer.json`
- `Source/content/zh-tw/articles/why-can-a-leaky-duct-in-a-crawl-space-pull-in-moist-air.json`
- `Source/content/zh-tw/articles/how-does-exterior-shading-affect-indoor-heat.json`
- `Source/content/zh-tw/articles/what-is-the-difference-between-sensible-and-latent-heat-in-a-house.json`

## 驗證

已執行：
- 從 GitHub branch 回讀本批 30 篇 JSON；均可成功解析。
- 逐篇檢查必要 Claim／Source 欄位、ID 唯一性、Claim source_ids 引用、頂層 source_ids 與 sources 順序一致。
- 檢查每個 Source 至少被 Claim 引用，且至少出現在一個 source_note。
- 檢查 zh-TW supports／limitations 含中文文字、來源 HTTPS URL、published_at／accessed_at 欄位。
- 檢查 content_blocks 類型、H2、heading ID 唯一性、list style、callout、source_note、table caption／headers／rows。
- 本次自訂文章層級檢查：30/30 通過，未發現結構錯誤。

未執行：
- 未執行 `Tool/build_site.py` 整站正式建置。
- 未執行部署或 production smoke test。
- 本批以 schema 修復為主；未逐一重新開啟每個外部來源頁面作獨立書目／技術主張再查證。因此本報告不宣稱 30 篇的來源內容已完成全面事實查核。新增的 Claim supports／limitations 是依原有 Claim source_ids 與來源書目補齊的證據範圍說明，仍應在後續內容審核中對照原始來源確認。

## 未解決／限制

- Schema／文章層級結構檢查：0 項未解決。
- 外部來源逐筆再查證：本批未執行，不能視為已完成。
- en-US 配對：30 個檔案皆為空白，保持原狀。
- 整站 build 與部署驗證：未執行。
