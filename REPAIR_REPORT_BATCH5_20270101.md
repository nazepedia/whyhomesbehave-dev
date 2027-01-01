# 第五批 zh-TW 文章 Schema 修復報告

- Repository: `nazepedia/whyhomesbehave-dev`
- 修復分支：`ai/schema-repair-20270101-batch5`
- 基準分支：`master`
- 基準 commit：`f79e35692ad7c640e4ce1987bd4136fff5a9d214272c4ea7a09846a46135600a`
- 掃描／查閱日期：`2027-01-01`
- 本批 current_batch_paths：15 篇 zh-TW 文章
- 結果：15/15 已修復並通過本次文章層級結構檢查；0 項未解決的文章 Schema 結構錯誤。

## 修復檔案

- `Source/content/zh-tw/articles/what-is-the-effect-of-furniture-placement-on-airflow.json`
- `Source/content/zh-tw/articles/why-can-a-room-above-a-garage-be-hard-to-heat.json`
- `Source/content/zh-tw/articles/why-can-a-tightly-sealed-house-need-mechanical-ventilation.json`
- `Source/content/zh-tw/articles/why-can-a-window-air-conditioner-create-local-cold-spots.json`
- `Source/content/zh-tw/articles/why-can-an-open-stairwell-affect-temperature-distribution.json`
- `Source/content/zh-tw/articles/how-can-air-leaks-carry-moisture-into-an-attic.json`
- `Source/content/zh-tw/articles/how-do-houseplants-affect-indoor-humidity.json`
- `Source/content/zh-tw/articles/how-do-thermal-curtains-change-window-surface-temperature.json`
- `Source/content/zh-tw/articles/how-do-window-treatments-affect-condensation.json`
- `Source/content/zh-tw/articles/how-does-a-ceiling-fan-change-perceived-temperature.json`
- `Source/content/zh-tw/articles/how-does-a-clothes-dryer-vent-affect-indoor-air.json`
- `Source/content/zh-tw/articles/why-do-cold-water-pipes-sweat.json`
- `Source/content/zh-tw/articles/why-does-an-air-conditioner-remove-humidity.json`
- `Source/content/zh-tw/articles/why-does-indoor-humidity-rise-during-winter.json`
- `Source/content/zh-tw/articles/can-adding-insulation-make-moisture-problems-worse.json`

## 特殊處理：從 Git 歷史還原六篇文章

本批 master 上有六個 zh-TW 路徑存放的是掃描器輸出的清單 JSON（欄位為 `path`、`changes`、`unresolved`），不是文章內容。為避免把掃描資料當成文章，也避免憑空重寫，已從 Repository 初始 commit `8189ad96798e931aaf6d0ce504309cc85ae12fce11d6dc2dc2d544722c20bb32` 還原原始文章，再依現行 schema 修復。

| 文章 | 初始 commit 中原始文章 blob SHA | master 上被覆蓋的清單 blob SHA |
|---|---|---|
| `how-can-air-leaks-carry-moisture-into-an-attic.json` | `780f9221aefc649323a321f08b9388c73c105a78fade3528aa7e81e87170013d` | `f78c6b59b2c5766b6caf206c3bd3c308b2f793ff3d89655da935ba679dbbfbe8` |
| `how-do-houseplants-affect-indoor-humidity.json` | `f70b21cfc79e91d61a71cbd9d8e16abba274d1133998623ae0a1de90325aff40` | `dc548ae465fc1e8ad267f5388ae4192b89b47e45a88f14958b1cb4e064b34036` |
| `how-do-thermal-curtains-change-window-surface-temperature.json` | `f3b52b6bb93fb3ed71c485c968052dd5510ee88fd85c878cfdc84b691c27ceca` | `b6a8eb18d83f2e16d20174f78534db651e5c956752a42049df784277817c13cb` |
| `how-do-window-treatments-affect-condensation.json` | `fb830331dedab0b184d1653ae162ae68c98cafe526e074abd0c5934365f9a2ca` | `a01fddb68e69339d9f550a3e87a1558d10319c6060497d53172743384edc5346` |
| `how-does-a-ceiling-fan-change-perceived-temperature.json` | `c3fbebc2c13edaae435bcf94e7672cc6561bd4b1f890ba3ea6417aabd68b8f29` | `721400786cea18a8d6610613b6d56fea8bcbaafcc8a769f02c6d4951262b0da9` |
| `how-does-a-clothes-dryer-vent-affect-indoor-air.json` | `5be50220c01a202883b580e05a18f388d921ea82e853699e2030d21f8558b89a` | `7af3ec60ee4f4e5adead4f37376d7c8c707ed93de3b152aeb99a3105cbea4b4a` |

其餘九篇直接以 master 的原文章內容修復。

## 共通修復

- 補齊必要的 `claims[].supports`、`claims[].limitations`；對舊版 Claim 欄位將原有 `statement` 正規化為 `text`，並補齊合法的 `risk_level`。
- 補齊來源 `source_type`、`published_at`、`accessed_at`；將可確認的來源出版者名稱正規化，保留未知發布日為空字串。
- 所有本批受影響來源的查閱日期統一更新為 `2027-01-01`。
- 補齊缺失的繁體中文 `source_note.text`、`callout.title`，以及 `list.style`。
- 對缺少必要表格標題的表格補上 `caption`；保留原有表格欄位與資料。
- 保留 `content_id`、`slug`、`translation_of`、Claim ID、Source ID、既有 source_note 與 Claim／Source 對應；保留歷史文章中原有 `sources[].claim_ids` 額外映射。
- Ceiling fan 文章將來源 S01、S04 更正為可直接核對的 ENERGY STAR 吊扇使用指引及 FSEC 吊扇研究頁；window treatments 文章將 CMHC 來源改為實際的住宅防霉文件 PDF，並將 LBNL 來源改為 WINDOW／THERM 技術文件頁。
- 乾衣機文章的 CPSC 安全提醒確認發布日期為 `2023-03-08`；房內植物文章的 University of Illinois Extension 與 North Carolina State Extension 來源日期分別填入 `2022-09-09`、`2022-02-01`。其他無法核實至完整年月日的來源日期保留空字串。

## 雙語配對

- 以下五篇有非空 en-US 對應檔：`how-can-air-leaks-carry-moisture-into-an-attic.json`、`why-do-cold-water-pipes-sweat.json`、`why-does-an-air-conditioner-remove-humidity.json`、`why-does-indoor-humidity-rise-during-winter.json`、`can-adding-insulation-make-moisture-problems-worse.json`。
- 已同步這五篇 zh-TW／en-US 的來源 `published_at` 與 `accessed_at`；回讀確認 source ID、publisher、source_type、URL、來源日期及查閱日期一致，且 content_id、slug 相符。
- 其餘十篇 en-US 對應檔為空白，依指令保持原狀，沒有建立或重寫空白英文文章。

## 驗證

已執行：
- 從 GitHub branch 回讀 15 篇修復後 JSON，均可解析。
- 文章層級結構檢查：15/15 通過。
- 檢查 locale、content_id、translation_of、slug、Claim／Source ID 唯一性與頂層索引順序。
- 檢查 Claim 的 text、risk_level、source_ids、supports、limitations，並確認 source_ids 均指向已宣告來源。
- 檢查 Source 的 title、publisher、source_type、HTTPS URL、published_at、accessed_at、繁體中文 supports／limitations。
- 確認每筆 Source 至少被一個 Claim 使用，且至少出現在一個 source_note。
- 檢查正文區塊類型、H2、heading ID 唯一性、list style、table caption／headers／rows、callout 與 source_note。
- 回讀五組非空雙語配對，確認共用識別碼及來源 metadata 對齊。

未執行：
- 未執行整站 `Tool/build_site.py`。
- 未執行部署或 production smoke test。
- 本批有針對多項主要來源重新查閱官方頁面或研究資料；但並未對所有來源及每一個技術句逐項完成完整的獨立事實查核。本報告的 15/15 僅代表文章層級結構檢查通過，不代表整站建置或全部技術內容全面驗證成功。

## 未解決項目

- 本批文章 Schema／結構檢查錯誤：0。
- 無法確認精確發布日的來源依規格以空字串保存。
- 十篇空白 en-US 配對檔維持空白。
- 整站正式建置及部署測試尚未執行。
