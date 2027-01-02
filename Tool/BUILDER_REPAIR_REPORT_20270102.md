# Builder Error Repair Report — 2027-01-02

## Source error report

修復依據為 `Tool/BUILDER_ERROR.txt`，該檔記錄於 2027-01-02 11:06:18，共 114 個建置錯誤。修復以 `Tool/build_site.py` 現行驗證規則和 `Source/content/zh-tw/articles/` 作為基準；沒有移除或放寬任何建置檢查。

## 錯誤分類與修復

| 原始錯誤 | 數量 | 修復方式 |
|---|---:|---|
| 日文／韓文文章的 `answer_first` 為空 | 4 | 為兩篇文章的日文及韓文版本補上依繁中基準翻譯的直接回答。 |
| 閣樓風扇文章的正文區塊結構不一致 | 2 | 修正 JA／KO 清單：原本誤放入三個表格欄名，改成與繁中相同的四項實際檢查建議。 |
| 跨語系來源書目欄位不一致 | 108 | 對照相同 `source_id`，將 JA／KO 的 `publisher`、`source_type`、`url`、`published_at`、`accessed_at` 等資料同步為繁中來源紀錄的值。 |

另外，兩篇因空白 `answer_first` 而未完成後續跨語系比較的文章，也一併檢查並修正其來源書目差異，避免修好第一層錯誤後才出現下一批相同問題。

## 修改範圍

同步修正 23 組 JA／KO 文章，共 46 個 JSON：

- `what-does-an-air-barrier-do-in-a-house`
- `why-an-attic-fan-can-raise-energy-use`
- `why-is-bathroom-or-dryer-air-a-problem-in-an-attic`
- `why-can-carpet-make-a-basement-slab-colder-and-wetter`
- `can-condensation-lead-to-mold-growth`
- `how-can-crawl-space-air-reach-the-rooms-above`
- `what-does-a-crawl-space-vapor-retarder-do`
- `can-adding-insulation-make-moisture-problems-worse`
- `why-can-the-outside-of-a-window-get-condensation`
- `why-can-furniture-against-a-wall-hide-condensation`
- `why-can-a-liquid-water-leak-outrank-humid-air`
- `why-can-many-small-gaps-matter-as-much-as-a-visible-opening`
- `how-can-air-leaks-carry-moisture-into-an-attic`
- `why-does-a-musty-smell-start-with-moisture`
- `why-can-porous-materials-wick-liquid-water`
- `why-can-the-same-humidity-number-feel-different`
- `why-does-water-vapor-tend-to-move-toward-the-colder-side`
- `why-is-window-condensation-a-clue-about-surface-temperature`
- `does-wiping-condensation-solve-a-wet-window`
- `why-can-a-car-windshield-fog-from-the-inside`
- `why-can-a-single-pane-window-show-more-condensation`
- `why-can-a-basement-floor-feel-cold-and-damp`
- `why-can-a-window-sill-collect-water-from-condensation`

## 文章樣板檢查與補強

檢查 `Source/templates/article.json`、`Source/templates/article.html`、`Source/templates/ARTICLE_SPEC.md` 及建置器必要欄位後，確認樣板原本已包含：

- 非空 `answer_first` 的欄位位置；
- `claims[]` 與 `sources[]` 所需的來源、證據支持及限制欄位；
- 六種合法 `content_blocks[]` 範例；
- 文章識別碼、語系、slug、主題及相關文章欄位；
- HTML 模板中的 `@@ANSWER_FIRST@@` 輸出位置。

因此沒有另造一套文章 schema，也沒有加入建置器不接受的欄位。本次將 JSON 樣板的答案 placeholder 改成明確的 `__REQUIRED_NON_EMPTY_DIRECT_ANSWER__`，並更新 ARTICLE_SPEC，明確要求 `answer_first` 必須是非空且直接回答標題問題的內容，不得省略、設為 null 或只重複標題。

## 驗證與執行狀態

- 23 組文章均以相同 `content_id` 對應；製作修正版時檢查了繁中與 JA／KO 的 `source_ids` 對應。
- 來源 metadata 是按 `source_id` 對照繁中原文同步，沒有將 `supports`／`limitations` 等應在地化的內容覆蓋成繁體中文。
- 閣樓風扇文章的 JA／KO 清單已修成四項，與繁中清單的區塊結構一致。
- 樣板 JSON 已重新解析；ARTICLE_SPEC 的必要欄位及輸出檢查清單已補強。
- **尚未在本次工作環境執行完整的 `python Tool/build_site.py`。** 此執行環境無法解析 GitHub 網址（DNS 解析失敗），因此無法取得完整 repo 工作副本來實際跑建置器。不能把靜態核對宣稱為完整建置成功。

`Tool/BUILDER_ERROR.txt` 是每次建置的執行結果檔：`build_site.py` 開始時會先刪除舊報告，若仍有錯誤才重新寫入。因此目前 master 上的 114 錯誤檔是舊一輪結果；合併修復後應重新執行建置，讓它產生最新結果，並繼續處理任何後續才會顯現的錯誤。

## Delivery

本修復應以獨立 Draft PR 合併前審查；在本機完整建置結果為零錯誤前，不標記為可合併。


### 補充檢查（修復分支完整回讀）

- 逐篇重新讀取 23 組繁中／日文／韓文文章，共 69 個 JSON，檢查 `answer_first` 非空、`content_id`／`translation_of`／`slug`／`topic_id`、`claim_ids`、`source_ids)、相關文章與主題、Claim source mapping 與 risk level，以及正文區塊簽章。23 組 JA／KO 對繁中基準均無差異。
- 按每筆 `source_id` 核對 23 組的 `publisher`、`source_type`、`url`、`published_at`、`accessed_at`；均與 zh-TW 對應來源一致。
- 對 23 篇韓文版本的 SEO、標題、摘要、直接回答、Claim 說明、來源支持／限制、正文文字、表格、清單及 callout 做殘留漢字掃描。發現兩篇韓文文章仍有繁體中文的 Claim／Source 說明，已補翻成韓文並再次掃描；未再發現殘留 CJK。
- 最新補充修正提交：`5ee1692e69ac51db6de959b1bc3d31bcfa1230d69d850e6ed452439d91958467`（閣樓浴室／烘衣排風、地毯地下室文章的韓文證據欄位）及 `15e4ffe895e3114b9a7ad23667972dc4a5b3c2aaddb0ec1d89da2c7c003a1cfe`（水蒸氣移動與窗戶結露文章的韓文證據欄位）。
