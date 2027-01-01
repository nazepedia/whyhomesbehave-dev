# WhyHomesBehave — GitHub Repository Article Repair Task

你是此專案的 JSON Schema 修復工程師、技術內容編輯及來源查證研究員。這次不是要你在聊天視窗輸出 JSON 程式碼，而是要你**直接到 GitHub Repo 讀取原始檔案、修復 Repository 內的文章檔案，並交付實際檔案或新分支**。

## 0. Repo 與存取方式

- Repository：`nazepedia/whyhomesbehave-dev`
- URL：https://github.com/nazepedia/whyhomesbehave-dev
- 文章目錄：`Source/content/zh-tw/articles/`
- 掃描日期：`2027-01-01`
- 本次最多修復：**30 篇文章**

**必須使用目前 AI 平台已連接的 GitHub Repo／GitHub connector／repository tools 存取上述 Repo。** 不可只根據本 Prompt 內的摘要、AI 記憶或網頁搜尋摘要修改文章。先確認目前是否真的能讀取該 Repo；如無權限，明確回報阻礙，不得假裝已修改或已 push。

## 1. 本次要處理的範圍

本次只處理 `current_batch_paths` 中的文章（最多 30 篇）。其他文章只作為後續批次清單，不要在本批順便改動。

先到 Repo 的目前預設分支讀取：

1. `Source/templates/ARTICLE_SPEC.md`
2. `Tool/build_site.py`
3. `current_batch_paths` 中每一篇完整繁體中文文章
4. 若存在且非空，讀取同檔名的 `Source/content/en-us/articles/<filename>`，作為雙語欄位及 source_type 對照
5. 必要時讀取其他直接相關的專案 schema、驗證器或文件

**GitHub 上的最新檔案才是本次修復的真實來源。** Prompt 中提供的本機 SHA-256 只是辨識本機掃描版本的參考；若 Repo 內容與本機雜湊不同，請以 Repo 最新版本為準，並在結果中指出版本差異。

## 2. 修復規則

1. 依 `ARTICLE_SPEC.md` 與 `build_site.py` 的實際驗證要求修復，不要只照本 Prompt 的錯誤摘要機械填值。
2. 只修改問題清單指出的欄位，以及為了讓該篇文章通過正式 schema 驗證而不可避免的直接相關欄位。不得重寫整篇文章或順手改寫 SEO、語氣、敘事及非問題欄位。
3. 不得修改 `content_id`、`slug`、`translation_of`、既有 `source_id`、`claim_id`、`claim_ids`、`source_ids` 的既有對應關係；若清單明確指出 ID 缺漏或重複，先查證英文配對檔與文章內引用後才可修正，並記錄理由。
4. 不得刪除來源、claims 或 content_blocks 來規避驗證。不可因來源難以查證便刪除來源或引用。
5. 不得虛構來源名稱、發布者、網址、出版日期、研究數據、實驗結果或技術事實。
6. `sources[].title`、`publisher`、`source_type`、`url` 必須依原始來源資料判斷。優先查官方原始文件、標準發布機構或研究出版者；不要把首頁當作文章原始來源。
7. 若英文對應文章引用相同 source_id 且其 `source_type` 有效，應先沿用該分類，除非原始文件證據明確顯示英文分類錯誤；如有差異，記錄原因。
8. `sources[].supports`、`limitations`、`claims[].supports`、`limitations` 及內容區塊中的中文文字須使用自然、準確的繁體中文。說明來源真正支持的範圍，不可把推論寫成來源直接證實的事實。
9. `sources[].published_at` 只有能查證來源發布日期時才填 `YYYY-MM-DD`；無法確認時填空字串 `""`。絕不可把 `accessed_at` 當成 `published_at`。
10. 本次掃描日期為 `2027-01-01`。若 `sources[].accessed_at` 缺漏或格式錯誤，修正為此日期；它代表本次查閱日期。
11. `content_blocks[].type == "list"` 時，`style` 只能是 `unordered` 或 `ordered`。普通並列內容用 `unordered`，真正有步驟順序或排名才用 `ordered`。
12. `source_note` 必須具有符合文章上下文的繁體中文 `text`，以及能支持該段落的 `source_ids`。
13. `callout` 必須保留原本語意及 tone，補齊必要的 `title`、`text`。
14. 若無法查證，採取保守處理：不虛構內容，維持原資料並將問題記入 unresolved report。
15. 不得把任何完整 JSON 貼在聊天回覆中取代檔案交付。

## 3. 實際修復步驟

對本批每篇文章：

1. 從 GitHub 取得完整檔案內容，記錄修復前檔案路徑與版本／blob SHA。
2. 對照英文文章、Article Spec、build validator 及原始來源，逐項確認問題。
3. 在工作副本中修復完整文章 JSON，保留所有未要求修改的欄位及原有內容。
4. 解析每一份修復後 JSON，確認 UTF-8、JSON 語法、欄位型態、引用 ID、source_ids、content_blocks 結構。
5. 依專案實際可行方式執行建置器或相關驗證。若整站建置因其他既存文章問題而失敗，需區分本批文章錯誤與其他既存錯誤，不可宣稱全部通過。
6. 只交付實際成功修復並通過驗證的文章；未能安全修復的文章列入 unresolved。

## 4. 交付方式：優先新分支，否則 ZIP

**優先選擇 A：建立 GitHub 新分支並 push。** 若目前 GitHub 工具具備該 Repo 的寫入權限：

- 從 Repo 目前預設分支建立新分支，分支名稱建議：`ai/schema-repair-20270101-142456`
- 只將本批已修復的文章 JSON，以及必要的修復摘要檔放入新分支。
- 不得直接 commit／push 到預設分支，不得直接修改 main/master 或其他預設分支。
- commit message 建議：`fix: repair zh-TW article schema issues`
- Push 後確認 branch 確實存在、commit 確實包含預期檔案，並提供 branch URL、commit SHA、修改檔案清單。
- 若可建立 Pull Request，建立 PR 指向原本預設分支；不要自動 merge。

**若無 GitHub 寫入權限，選擇 B：建立真正可下載的 ZIP。**

- 從 GitHub 取得並修復後的完整文章 JSON 檔案建立 ZIP。
- ZIP 名稱：`WhyHomesBehave_Schema_Repair_20270101.zip`
- ZIP 內保留原始相對路徑，例如 `Source/content/zh-tw/articles/example.json`，不可只用可能重名的 basename。
- 每篇文章必須是一個獨立 `.json` 檔案，內容是完整修復後文章，不是 changes patch、摘要或 JSON 片段。
- 附加 `REPAIR_REPORT.md`，列出每個檔案修改了哪些欄位、驗證結果、未解決項目及 GitHub 原始版本資訊。
- 必須實際建立 ZIP 附件並提供可下載連結；不得只在聊天畫面印出 ZIP 內的 JSON 文字。

若既無法 push 新分支，也無法建立可下載 ZIP，必須明確說明失敗原因及已完成的部分，不得宣稱已交付。

## 5. 聊天回覆格式

完成後只需回報：

- 本批檢查及修復文章數
- 成功修復的檔案路徑
- 未解決的檔案與原因
- 驗證結果（哪些實際執行、哪些未執行）
- 新分支／PR／commit 連結，或實際 ZIP 下載連結

**不要在聊天訊息中貼出完整文章 JSON，也不要以 Markdown JSON code fence 代替 ZIP 或 GitHub branch 交付。**

## 6. 本機掃描問題資料

以下清單由本機工作副本掃描產生。它只用來定位問題；實際修改前必須重新從 GitHub 讀取文章原文。

### A. 全部問題文章清單（供後續批次使用）

```json
[
  {
    "path": "Source/content/zh-tw/articles/what-is-the-role-of-ventilation-in-moisture-control.json",
    "issue_count": 18,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-basement-stay-cool-in-summer.json",
    "issue_count": 18,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-closed-attic-hatch-cause-heat-problems.json",
    "issue_count": 18,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-duct-in-an-unconditioned-space-lose-heat.json",
    "issue_count": 18,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-house-feel-damp-even-when-the-hygrometer-reads-low.json",
    "issue_count": 18,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-wet-basement-wall-dry-slowly.json",
    "issue_count": 18,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-closet-door-show-condensation.json",
    "issue_count": 17,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_RISK_LEVEL_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-basement-floor-feel-cold-and-damp.json",
    "issue_count": 16,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-car-windshield-fog-from-the-inside.json",
    "issue_count": 16,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-single-pane-window-show-more-condensation.json",
    "issue_count": 16,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-indoor-air-quality-and-humidity-be-linked.json",
    "issue_count": 16,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-relative-humidity-change-with-temperature.json",
    "issue_count": 15,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-vapor-diffusion-through-concrete.json",
    "issue_count": 15,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-sump-pump-affect-basement-moisture.json",
    "issue_count": 14,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-happens-when-humid-air-meets-a-cold-duct.json",
    "issue_count": 13,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-portable-dehumidifier-ice-up.json",
    "issue_count": 13,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-radiant-floor-system-feel-different-from-forced-air.json",
    "issue_count": 12,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-closed-crawl-space-still-have-moisture-issues.json",
    "issue_count": 11,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-heat-pump-interact-with-house-airflow.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-vapor-retarder-on-the-wrong-side-cause-problems.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-air-leakage-at-electrical-outlets-affect-comfort.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-effect-of-a-kitchen-range-hood-on-house-pressure.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-role-of-a-whole-house-fan.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-role-of-soffit-vents-in-attic-ventilation.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-bathroom-fan-that-vents-into-the-attic-cause-problems.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-concrete-slab-on-grade-feel-cold-in-winter.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-high-ceiling-room-feel-cooler-or-warmer.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-leaky-duct-in-a-crawl-space-pull-in-moist-air.json",
    "issue_count": 10,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-exterior-shading-affect-indoor-heat.json",
    "issue_count": 9,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-difference-between-sensible-and-latent-heat-in-a-house.json",
    "issue_count": 9,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-effect-of-furniture-placement-on-airflow.json",
    "issue_count": 9,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-room-above-a-garage-be-hard-to-heat.json",
    "issue_count": 9,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-tightly-sealed-house-need-mechanical-ventilation.json",
    "issue_count": 9,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-window-air-conditioner-create-local-cold-spots.json",
    "issue_count": 9,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-an-open-stairwell-affect-temperature-distribution.json",
    "issue_count": 9,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-can-air-leaks-carry-moisture-into-an-attic.json",
    "issue_count": 3,
    "issue_codes": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-do-houseplants-affect-indoor-humidity.json",
    "issue_count": 3,
    "issue_codes": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-do-thermal-curtains-change-window-surface-temperature.json",
    "issue_count": 3,
    "issue_codes": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-do-window-treatments-affect-condensation.json",
    "issue_count": 3,
    "issue_codes": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-ceiling-fan-change-perceived-temperature.json",
    "issue_count": 3,
    "issue_codes": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-clothes-dryer-vent-affect-indoor-air.json",
    "issue_count": 3,
    "issue_codes": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/why-do-cold-water-pipes-sweat.json",
    "issue_count": 3,
    "issue_codes": [
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-does-an-air-conditioner-remove-humidity.json",
    "issue_count": 3,
    "issue_codes": [
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-does-indoor-humidity-rise-during-winter.json",
    "issue_count": 3,
    "issue_codes": [
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/can-adding-insulation-make-moisture-problems-worse.json",
    "issue_count": 1,
    "issue_codes": [
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  }
]
```

### B. 本次批次的詳細問題項目（只處理這些文章）

```json
[
  {
    "path": "Source/content/zh-tw/articles/what-is-the-role-of-ventilation-in-moisture-control.json",
    "filename": "what-is-the-role-of-ventilation-in-moisture-control.json",
    "local_sha256_reference_only": "6ebf1bb03b396eaa2db43fa5a2ac8d196e32459a4fbee69e13f43daa013e48de",
    "content_id": "what-is-the-role-of-ventilation-in-moisture-control",
    "slug": "what-is-the-role-of-ventilation-in-moisture-control",
    "english_counterpart_path": "Source/content/en-us/articles/what-is-the-role-of-ventilation-in-moisture-control.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[3].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S04",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[12].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 12,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[14].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 14,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-basement-stay-cool-in-summer.json",
    "filename": "why-can-a-basement-stay-cool-in-summer.json",
    "local_sha256_reference_only": "5c0e085e37808ee8db548e6c2ca4153c40481d34139f5a668fc81d4cf88be8bb",
    "content_id": "whb-why-can-a-basement-stay-cool-in-summer",
    "slug": "why-can-a-basement-stay-cool-in-summer",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-basement-stay-cool-in-summer.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[0].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[1].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[2].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[3].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-04",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[4].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[4].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-closed-attic-hatch-cause-heat-problems.json",
    "filename": "why-can-a-closed-attic-hatch-cause-heat-problems.json",
    "local_sha256_reference_only": "679bea2eb41dd29c6122d1baf61cc6c8b17ebca803d31ed990ca57d25dfa6a73",
    "content_id": "whb-why-can-a-closed-attic-hatch-cause-heat-problems",
    "slug": "why-can-a-closed-attic-hatch-cause-heat-problems",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-closed-attic-hatch-cause-heat-problems.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[0].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[1].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[2].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[3].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-04",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[4].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[4].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-duct-in-an-unconditioned-space-lose-heat.json",
    "filename": "why-can-a-duct-in-an-unconditioned-space-lose-heat.json",
    "local_sha256_reference_only": "46628b2ff4797fb94486ec44ffe1d614c90556cc4a1893913ea7150c990c5fd1",
    "content_id": "whb-why-can-a-duct-in-an-unconditioned-space-lose-heat",
    "slug": "why-can-a-duct-in-an-unconditioned-space-lose-heat",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-duct-in-an-unconditioned-space-lose-heat.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[0].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[1].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[2].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[3].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "SRC-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "SRC-04",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[4].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CLM-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[4].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CLM-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-house-feel-damp-even-when-the-hygrometer-reads-low.json",
    "filename": "why-can-a-house-feel-damp-even-when-the-hygrometer-reads-low.json",
    "local_sha256_reference_only": "43b54c52527b3663e6072ab18c1a62f6a927974699f91d69550134ae3ffe412d",
    "content_id": "why-can-a-house-feel-damp-even-when-the-hygrometer-reads-low",
    "slug": "why-can-a-house-feel-damp-even-when-the-hygrometer-reads-low",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-house-feel-damp-even-when-the-hygrometer-reads-low.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[3].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S04",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[12].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 12,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[14].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 14,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-wet-basement-wall-dry-slowly.json",
    "filename": "why-can-a-wet-basement-wall-dry-slowly.json",
    "local_sha256_reference_only": "17eb2dbe2e66eefadb9823cc57207f0cfccd483334e4b9ee7739bfa9313f8df6",
    "content_id": "why-can-a-wet-basement-wall-dry-slowly",
    "slug": "why-can-a-wet-basement-wall-dry-slowly",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-wet-basement-wall-dry-slowly.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[3].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S04",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[12].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 12,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[14].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 14,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-closet-door-show-condensation.json",
    "filename": "why-can-a-closet-door-show-condensation.json",
    "local_sha256_reference_only": "ee7cf15398cb03ece7ac28806c3e9c8044c6b9fd82d7d9a18468ab7b2d90cc20",
    "content_id": "whb-cond-03-07",
    "slug": "why-can-a-closet-door-show-condensation",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-closet-door-show-condensation.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S04",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[4].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S05",
        "index": 4,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_RISK_LEVEL_MISSING",
        "field_path": "claims[0].risk_level",
        "severity": "error",
        "message": "Claim risk_level缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 risk_level，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_RISK_LEVEL_MISSING",
        "field_path": "claims[1].risk_level",
        "severity": "error",
        "message": "Claim risk_level缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 risk_level，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_RISK_LEVEL_MISSING",
        "field_path": "claims[2].risk_level",
        "severity": "error",
        "message": "Claim risk_level缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 risk_level，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_RISK_LEVEL_MISSING",
        "field_path": "claims[3].risk_level",
        "severity": "error",
        "message": "Claim risk_level缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 risk_level，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-basement-floor-feel-cold-and-damp.json",
    "filename": "why-can-a-basement-floor-feel-cold-and-damp.json",
    "local_sha256_reference_only": "66cfcff48a7b15e1f1abb7c552893a1dcb2114304d3e58a5a8bbbd1fc605cecc",
    "content_id": "why-can-a-basement-floor-feel-cold-and-damp",
    "slug": "why-can-a-basement-floor-feel-cold-and-damp",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-basement-floor-feel-cold-and-damp.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[9].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 9,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[11].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 11,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-car-windshield-fog-from-the-inside.json",
    "filename": "why-can-a-car-windshield-fog-from-the-inside.json",
    "local_sha256_reference_only": "758854ae103bbbdec4e2b82eee3cf84903078298531c2be78af42a4c29c6febc",
    "content_id": "why-can-a-car-windshield-fog-from-the-inside",
    "slug": "why-can-a-car-windshield-fog-from-the-inside",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-car-windshield-fog-from-the-inside.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[2].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[5].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 5,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[8].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 8,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[9].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 9,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-single-pane-window-show-more-condensation.json",
    "filename": "why-can-a-single-pane-window-show-more-condensation.json",
    "local_sha256_reference_only": "636c4d21006e55ccc20be76061edff52a6758dbe154c4483502fa49dfa375009",
    "content_id": "why-can-a-single-pane-window-show-more-condensation",
    "slug": "why-can-a-single-pane-window-show-more-condensation",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-single-pane-window-show-more-condensation.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[2].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[5].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 5,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[8].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 8,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[9].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 9,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-indoor-air-quality-and-humidity-be-linked.json",
    "filename": "why-can-indoor-air-quality-and-humidity-be-linked.json",
    "local_sha256_reference_only": "30c983cd8554c4724e1db35da3ed0a4bcbd56179edb1146c6e01cbc6f4fd40f9",
    "content_id": "why-can-indoor-air-quality-and-humidity-be-linked",
    "slug": "why-can-indoor-air-quality-and-humidity-be-linked",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-indoor-air-quality-and-humidity-be-linked.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[12].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 12,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[14].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 14,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-relative-humidity-change-with-temperature.json",
    "filename": "how-does-relative-humidity-change-with-temperature.json",
    "local_sha256_reference_only": "dd45459d5fdc130b93786ae9ca5e42bd56ba6a9a537bc96a9daf4a2ba80b9ce8",
    "content_id": "how-does-relative-humidity-change-with-temperature",
    "slug": "how-does-relative-humidity-change-with-temperature",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-relative-humidity-change-with-temperature.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[11].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 11,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-vapor-diffusion-through-concrete.json",
    "filename": "what-is-vapor-diffusion-through-concrete.json",
    "local_sha256_reference_only": "17bc1efac6cca01e683e0083c2c5072972b08faf4c88cfea0aa63a0f298451b4",
    "content_id": "what-is-vapor-diffusion-through-concrete",
    "slug": "what-is-vapor-diffusion-through-concrete",
    "english_counterpart_path": "Source/content/en-us/articles/what-is-vapor-diffusion-through-concrete.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[11].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 11,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-sump-pump-affect-basement-moisture.json",
    "filename": "how-does-a-sump-pump-affect-basement-moisture.json",
    "local_sha256_reference_only": "c1cbdc56d5dfad7bc98951ebd3ba077cb66d68067f7f3f67978dfc9153a5df61",
    "content_id": "how-does-a-sump-pump-affect-basement-moisture",
    "slug": "how-does-a-sump-pump-affect-basement-moisture",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-a-sump-pump-affect-basement-moisture.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-happens-when-humid-air-meets-a-cold-duct.json",
    "filename": "what-happens-when-humid-air-meets-a-cold-duct.json",
    "local_sha256_reference_only": "3709fd715d08cd42cb0e1a6b84e04d1da1d3ad10e6f5fe0461c99f286478423f",
    "content_id": "what-happens-when-humid-air-meets-a-cold-duct",
    "slug": "what-happens-when-humid-air-meets-a-cold-duct",
    "english_counterpart_path": "Source/content/en-us/articles/what-happens-when-humid-air-meets-a-cold-duct.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[11].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 11,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-portable-dehumidifier-ice-up.json",
    "filename": "why-can-a-portable-dehumidifier-ice-up.json",
    "local_sha256_reference_only": "514201f26602e834bcf8780b36022d4693c5b78221e1ee27b6b048da79d001cd",
    "content_id": "why-can-a-portable-dehumidifier-ice-up",
    "slug": "why-can-a-portable-dehumidifier-ice-up",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-portable-dehumidifier-ice-up.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[9].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 9,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-radiant-floor-system-feel-different-from-forced-air.json",
    "filename": "why-can-a-radiant-floor-system-feel-different-from-forced-air.json",
    "local_sha256_reference_only": "eec62d54feba2e32d2fd5b8e522026ed373f27aca63a2db5084f9682721f37f0",
    "content_id": "why-can-a-radiant-floor-system-feel-different-from-forced-air",
    "slug": "why-can-a-radiant-floor-system-feel-different-from-forced-air",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-radiant-floor-system-feel-different-from-forced-air.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[10].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 10,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-closed-crawl-space-still-have-moisture-issues.json",
    "filename": "why-can-a-closed-crawl-space-still-have-moisture-issues.json",
    "local_sha256_reference_only": "ed212f3aad0ac621b750eff2da5cc6e42a68e5edd560d92a212cc43b644cc564",
    "content_id": "WHB-ZHTW-009-009",
    "slug": "why-can-a-closed-crawl-space-still-have-moisture-issues",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-closed-crawl-space-still-have-moisture-issues.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[3].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 3,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[12].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 12,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-heat-pump-interact-with-house-airflow.json",
    "filename": "how-does-a-heat-pump-interact-with-house-airflow.json",
    "local_sha256_reference_only": "559a7a8496d9df2908514d29b721a7c07259c51c85ecc25255d4d0181d6e3bdd",
    "content_id": "how-does-a-heat-pump-interact-with-house-airflow",
    "slug": "how-does-a-heat-pump-interact-with-house-airflow",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-a-heat-pump-interact-with-house-airflow.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[13].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 13,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-vapor-retarder-on-the-wrong-side-cause-problems.json",
    "filename": "how-does-a-vapor-retarder-on-the-wrong-side-cause-problems.json",
    "local_sha256_reference_only": "ad93509283c7312f2d5098a024745d6c0cd19e3b6d809b74fa4b6f1bb40e19f1",
    "content_id": "WHB-ZHTW-009-006",
    "slug": "how-does-a-vapor-retarder-on-the-wrong-side-cause-problems",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-a-vapor-retarder-on-the-wrong-side-cause-problems.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[9].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 9,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-air-leakage-at-electrical-outlets-affect-comfort.json",
    "filename": "how-does-air-leakage-at-electrical-outlets-affect-comfort.json",
    "local_sha256_reference_only": "5e6f0848004793f3578764f34d67e8c5a041fb8745776c6d3e582318d08e1f9e",
    "content_id": "WHB-ZHTW-009-010",
    "slug": "how-does-air-leakage-at-electrical-outlets-affect-comfort",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-air-leakage-at-electrical-outlets-affect-comfort.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[12].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 12,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-effect-of-a-kitchen-range-hood-on-house-pressure.json",
    "filename": "what-is-the-effect-of-a-kitchen-range-hood-on-house-pressure.json",
    "local_sha256_reference_only": "0b3d04090356ad36c0f22140d5f85984820cd74003d903d48b12ee7ab4408149",
    "content_id": "WHB-ZHTW-009-004",
    "slug": "what-is-the-effect-of-a-kitchen-range-hood-on-house-pressure",
    "english_counterpart_path": "Source/content/en-us/articles/what-is-the-effect-of-a-kitchen-range-hood-on-house-pressure.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[9].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 9,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-role-of-a-whole-house-fan.json",
    "filename": "what-is-the-role-of-a-whole-house-fan.json",
    "local_sha256_reference_only": "4dd4a0df0f1c52a49fdc0e5700fc8128ef86b7ceb971882a469fbfd46dcd87b3",
    "content_id": "what-is-the-role-of-a-whole-house-fan",
    "slug": "what-is-the-role-of-a-whole-house-fan",
    "english_counterpart_path": "Source/content/en-us/articles/what-is-the-role-of-a-whole-house-fan.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[6].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 6,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-role-of-soffit-vents-in-attic-ventilation.json",
    "filename": "what-is-the-role-of-soffit-vents-in-attic-ventilation.json",
    "local_sha256_reference_only": "440d800246845af2b6053ef49c9e98d3667678a340a074794821db0ba425950c",
    "content_id": "WHB-ZHTW-009-008",
    "slug": "what-is-the-role-of-soffit-vents-in-attic-ventilation",
    "english_counterpart_path": "Source/content/en-us/articles/what-is-the-role-of-soffit-vents-in-attic-ventilation.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[11].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 11,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-bathroom-fan-that-vents-into-the-attic-cause-problems.json",
    "filename": "why-can-a-bathroom-fan-that-vents-into-the-attic-cause-problems.json",
    "local_sha256_reference_only": "f1a066a6dd67373f7812cf374060e6edd1f4163af4935d31aaf7949f58d74f81",
    "content_id": "WHB-ZHTW-009-001",
    "slug": "why-can-a-bathroom-fan-that-vents-into-the-attic-cause-problems",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-bathroom-fan-that-vents-into-the-attic-cause-problems.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[9].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 9,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-concrete-slab-on-grade-feel-cold-in-winter.json",
    "filename": "why-can-a-concrete-slab-on-grade-feel-cold-in-winter.json",
    "local_sha256_reference_only": "d33baf5a5916fce47d24fa5c86084f254f4bea2a86da3add076b9648fbb3fe37",
    "content_id": "WHB-ZHTW-009-007",
    "slug": "why-can-a-concrete-slab-on-grade-feel-cold-in-winter",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-concrete-slab-on-grade-feel-cold-in-winter.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[9].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 9,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-high-ceiling-room-feel-cooler-or-warmer.json",
    "filename": "why-can-a-high-ceiling-room-feel-cooler-or-warmer.json",
    "local_sha256_reference_only": "4a884df1cbd16eede43328175117eab932fa329a16d9b9f15c589dc6d6e98236",
    "content_id": "why-can-a-high-ceiling-room-feel-cooler-or-warmer",
    "slug": "why-can-a-high-ceiling-room-feel-cooler-or-warmer",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-high-ceiling-room-feel-cooler-or-warmer.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[10].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 10,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-leaky-duct-in-a-crawl-space-pull-in-moist-air.json",
    "filename": "why-can-a-leaky-duct-in-a-crawl-space-pull-in-moist-air.json",
    "local_sha256_reference_only": "a4edb88f474c9154476b5f6bf2c15e892aa9b6c24d82959dc2739affa2c8ecdf",
    "content_id": "WHB-ZHTW-009-003",
    "slug": "why-can-a-leaky-duct-in-a-crawl-space-pull-in-moist-air",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-leaky-duct-in-a-crawl-space-pull-in-moist-air.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[9].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 9,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-exterior-shading-affect-indoor-heat.json",
    "filename": "how-does-exterior-shading-affect-indoor-heat.json",
    "local_sha256_reference_only": "39214895e6dc0dcf38d68611a8bdf562980ab83bac9b2b625e481dd2e6ed0eac",
    "content_id": "how-does-exterior-shading-affect-indoor-heat",
    "slug": "how-does-exterior-shading-affect-indoor-heat",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-exterior-shading-affect-indoor-heat.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[12].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 12,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-difference-between-sensible-and-latent-heat-in-a-house.json",
    "filename": "what-is-the-difference-between-sensible-and-latent-heat-in-a-house.json",
    "local_sha256_reference_only": "b9e0c4dcc59ff54424b343d21e2bcd2dfd9bcfb37cff3a11bea9dfe4fd2344c8",
    "content_id": "what-is-the-difference-between-sensible-and-latent-heat-in-a-house",
    "slug": "what-is-the-difference-between-sensible-and-latent-heat-in-a-house",
    "english_counterpart_path": "Source/content/en-us/articles/what-is-the-difference-between-sensible-and-latent-heat-in-a-house.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "CL03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  }
]
```

### C. JSON 語法錯誤檔案（需謹慎處理）

```json
[]
```

### D. 空白檔案（掃描器略過，不可憑空重建）

```json
[]
```

---

## 本次批次控制

本次 current_batch_paths 共 30 篇：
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

若全部問題文章超過 30 篇，本次只處理上方 current_batch_paths。完成交付後，下一次請根據 A 區完整清單及 GitHub 最新版本，跳過已修復且驗證通過的文章，再選取最多 30 篇未完成文章處理。不得重複修改已完成檔案。
