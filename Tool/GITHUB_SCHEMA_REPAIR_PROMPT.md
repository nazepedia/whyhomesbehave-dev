# WhyHomesBehave — GitHub Repository Article Repair Task

你是此專案的 JSON Schema 修復工程師、技術內容編輯及來源查證研究員。這次不是要你在聊天視窗輸出 JSON 程式碼，而是要你**直接到 GitHub Repo 讀取原始檔案、修復 Repository 內的文章檔案，並交付實際檔案或新分支**。

## 0. Repo 與存取方式

- Repository：`nazepedia/whyhomesbehave-dev`
- URL：https://github.com/nazepedia/whyhomesbehave-dev
- 文章目錄：`Source/content/zh-tw/articles/`
- 掃描日期：`2027-01-01`
- 本次最多修復：**10 篇文章**

**必須使用目前 AI 平台已連接的 GitHub Repo／GitHub connector／repository tools 存取上述 Repo。** 不可只根據本 Prompt 內的摘要、AI 記憶或網頁搜尋摘要修改文章。先確認目前是否真的能讀取該 Repo；如無權限，明確回報阻礙，不得假裝已修改或已 push。

## 1. 本次要處理的範圍

本次只處理 `current_batch_paths` 中的文章（最多 10 篇）。其他文章只作為後續批次清單，不要在本批順便改動。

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

- 從 Repo 目前預設分支建立新分支，分支名稱建議：`ai/schema-repair-20270101-124657`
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
    "path": "Source/content/zh-tw/articles/how-does-insulation-in-a-wall-change-heat-flow.json",
    "issue_count": 28,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-relationship-between-relative-humidity-and-condensation-risk.json",
    "issue_count": 27,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-basement-ceiling-show-condensation.json",
    "issue_count": 26,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-room-with-a-closed-door-overheat.json",
    "issue_count": 26,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-glass-door-to-an-unheated-space-sweat.json",
    "issue_count": 25,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-air-sealing-affect-condensation-on-windows.json",
    "issue_count": 24,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-double-glazing-change-condensation-risk.json",
    "issue_count": 24,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_RISK_LEVEL_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-an-attic-stay-hot-even-after-sunset.json",
    "issue_count": 24,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-cooking-with-a-lid-change-moisture-release.json",
    "issue_count": 23,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-combined-effect-of-air-sealing-and-insulation.json",
    "issue_count": 23,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-difference-between-absolute-humidity-and-relative-humidity.json",
    "issue_count": 23,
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
    "path": "Source/content/zh-tw/articles/why-can-a-basement-stay-damp-after-dehumidifying.json",
    "issue_count": 23,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-cold-wall-in-a-corner-show-mold.json",
    "issue_count": 23,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-do-mirrors-fog-even-with-a-bathroom-fan.json",
    "issue_count": 23,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_RISK_LEVEL_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-roof-color-affect-attic-temperature.json",
    "issue_count": 22,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-happens-when-warm-moist-air-hits-a-cold-surface.json",
    "issue_count": 22,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-dew-point-and-why-does-it-matter-indoors.json",
    "issue_count": 22,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-effect-of-a-humidifier-on-a-forced-air-system.json",
    "issue_count": 22,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-stack-effect-in-a-multi-story-house.json",
    "issue_count": 22,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-forced-air-system-create-uneven-temperatures.json",
    "issue_count": 22,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-house-feel-drafty-even-when-windows-are-closed.json",
    "issue_count": 22,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-refrigerator-exterior-collect-condensation.json",
    "issue_count": 22,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-return-air-vent-location-matter.json",
    "issue_count": 22,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-shower-door-stay-wet-longer-than-expected.json",
    "issue_count": 22,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-difference-between-surface-condensation-and-interstitial-condensation.json",
    "issue_count": 21,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_RISK_LEVEL_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-role-does-soil-moisture-play-under-a-slab.json",
    "issue_count": 21,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-role-does-thermal-bridging-play-in-window-condensation.json",
    "issue_count": 21,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_RISK_LEVEL_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-house-in-a-humid-climate-need-different-strategies.json",
    "issue_count": 21,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-humidifier-make-a-room-feel-warmer.json",
    "issue_count": 21,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-metal-window-frame-sweat-more-than-glass.json",
    "issue_count": 21,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_RISK_LEVEL_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-new-window-still-show-condensation.json",
    "issue_count": 21,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_RISK_LEVEL_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-room-with-many-windows-feel-colder.json",
    "issue_count": 21,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-skylight-collect-more-condensation.json",
    "issue_count": 21,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_RISK_LEVEL_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-an-unvented-bathroom-stay-humid-longer.json",
    "issue_count": 21,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-indoor-air-temperature-affect-window-condensation.json",
    "issue_count": 20,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_RISK_LEVEL_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-difference-between-conduction-convection-and-radiation-in-a-house.json",
    "issue_count": 20,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-role-of-a-fresh-air-intake-in-a-house.json",
    "issue_count": 20,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-thermal-mass-and-how-does-it-affect-a-house.json",
    "issue_count": 20,
    "issue_codes": [
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-dehumidifier-affect-window-condensation.json",
    "issue_count": 19,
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
    "path": "Source/content/zh-tw/articles/how-does-a-heat-recovery-ventilator-affect-condensation.json",
    "issue_count": 19,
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
    "path": "Source/content/zh-tw/articles/how-does-a-thermal-camera-reveal-heat-loss.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-exterior-insulation-change-interior-condensation-risk.json",
    "issue_count": 19,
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
    "path": "Source/content/zh-tw/articles/how-does-solar-gain-through-windows-affect-room-temperature.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-interstitial-condensation-in-a-wall.json",
    "issue_count": 19,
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
    "path": "Source/content/zh-tw/articles/what-is-the-difference-between-a-vented-and-unvented-attic.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-role-does-air-movement-play-in-reducing-condensation.json",
    "issue_count": 19,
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
    "path": "Source/content/zh-tw/articles/why-can-a-basement-with-carpet-feel-damper.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-cold-pipe-in-a-wall-cause-hidden-moisture.json",
    "issue_count": 19,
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
    "path": "Source/content/zh-tw/articles/why-can-a-crawl-space-with-a-vapor-barrier-still-be-damp.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-house-with-a-wood-stove-have-uneven-heating.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-house-with-good-insulation-still-feel-cold.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-leaky-roof-and-attic-moisture-be-confused.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-new-construction-house-have-more-window-condensation.json",
    "issue_count": 19,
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
    "path": "Source/content/zh-tw/articles/why-can-a-window-sill-collect-water-from-condensation.json",
    "issue_count": 19,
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
    "path": "Source/content/zh-tw/articles/why-can-an-upstairs-bedroom-be-hotter-at-night.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_LIST_STYLE_INVALID",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_PUBLISHER_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-laundry-in-a-closed-room-raise-humidity-quickly.json",
    "issue_count": 19,
    "issue_codes": [
      "BLOCK_CALLOUT_TITLE_MISSING",
      "BLOCK_LIST_STYLE_INVALID",
      "BLOCK_SOURCE_NOTE_TEXT_MISSING",
      "CLAIM_LIMITATIONS_MISSING",
      "CLAIM_SUPPORTS_MISSING",
      "SOURCE_PUBLISHED_AT_INVALID",
      "SOURCE_SOURCE_TYPE_MISSING"
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-decentralized-ventilation-system-work.json",
    "issue_count": 18,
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
    "path": "Source/content/zh-tw/articles/how-does-a-whole-house-dehumidifier-differ-from-a-portable-one.json",
    "issue_count": 18,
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
    "path": "Source/content/zh-tw/articles/how-does-wind-affect-heat-loss-from-a-house.json",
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
    "path": "Source/content/zh-tw/articles/what-is-the-role-of-air-sealing-in-heat-control.json",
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
    "path": "Source/content/zh-tw/articles/how-does-insulation-in-a-wall-change-heat-flow.json",
    "filename": "how-does-insulation-in-a-wall-change-heat-flow.json",
    "local_sha256_reference_only": "cd49e64fcd8081025171e6c18d5de55abdc9baee108bcd1c8831898ce769754b",
    "content_id": "whb-b06-08",
    "slug": "how-does-insulation-in-a-wall-change-heat-flow",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-insulation-in-a-wall-change-heat-flow.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[0].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-doe-energysaver-insulation",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-doe-energysaver-insulation",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[1].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-ashrae-fundamentals",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-ashrae-fundamentals",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[2].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-ornl-envelope",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-ornl-envelope",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[3].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-pnnl-basc",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-pnnl-basc",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[4].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-nrcan-keeping-heat-in",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[4].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-nrcan-keeping-heat-in",
        "index": 4,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[5].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-doe-energysaver-air-sealing",
        "index": 5,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[5].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-doe-energysaver-air-sealing",
        "index": 5,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[6].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-bsc-pressures-airflow",
        "index": 6,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[6].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-bsc-pressures-airflow",
        "index": 6,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[7].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-abri-building-physics",
        "index": 7,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[7].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-abri-building-physics",
        "index": 7,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[8].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-epa-iaq",
        "index": 8,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[8].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-epa-iaq",
        "index": 8,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-08-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-08-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-08-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-08-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-08-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-08-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-08-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-08-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[4].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-08-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[4].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-08-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-relationship-between-relative-humidity-and-condensation-risk.json",
    "filename": "what-is-the-relationship-between-relative-humidity-and-condensation-risk.json",
    "local_sha256_reference_only": "5ccb63db9dbcaabb95ea7ab0c88fa83af17221440b4f1735eab284c5227b4bf6",
    "content_id": "whb-zh-what-is-the-relationship-between-relative-humidity-and-condensation-risk",
    "slug": "what-is-the-relationship-between-relative-humidity-and-condensation-risk",
    "english_counterpart_path": "Source/content/en-us/articles/what-is-the-relationship-between-relative-humidity-and-condensation-risk.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "NWS_DEW",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "NWS_DEW",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "EPA_MOISTURE",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "EPA_MOISTURE",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "ASHRAE16",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "ASHRAE16",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[3].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "ENERGYSTAR",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "ENERGYSTAR",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[4].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "EPA_MOLD",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[4].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "EPA_MOLD",
        "index": 4,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C10-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C10-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C10-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C10-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C10-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C10-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C10-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C10-04",
        "index": 3,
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
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[10].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 10,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[13].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 13,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[15].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 15,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[17].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 17,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[18].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 18,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[21].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 21,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-basement-ceiling-show-condensation.json",
    "filename": "why-can-a-basement-ceiling-show-condensation.json",
    "local_sha256_reference_only": "ff4194398de382de9eb49e6218ce3ba2bb829c19a59f60232be0218b7bcebcd4",
    "content_id": "whb-zh-why-can-a-basement-ceiling-show-condensation",
    "slug": "why-can-a-basement-ceiling-show-condensation",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-basement-ceiling-show-condensation.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "UMN_BASEMENT",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "UMN_BASEMENT",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "ASHRAE16",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "ASHRAE16",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "DOE_INSUL",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "DOE_INSUL",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[3].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "EPA_MOISTURE",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "EPA_MOISTURE",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[4].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "EPA_BATH",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[4].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "EPA_BATH",
        "index": 4,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C07-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C07-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C07-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C07-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C07-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C07-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C07-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C07-04",
        "index": 3,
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
        "field_path": "content_blocks[7].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 7,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[10].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 10,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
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
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[13].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 13,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[15].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 15,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[18].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 18,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-room-with-a-closed-door-overheat.json",
    "filename": "why-can-a-room-with-a-closed-door-overheat.json",
    "local_sha256_reference_only": "0a30016812a4d53c29de61f64f2422a164e3a4dc9ce7545d22847dda17d965bb",
    "content_id": "whb-b06-01",
    "slug": "why-can-a-room-with-a-closed-door-overheat",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-room-with-a-closed-door-overheat.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[0].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-nist-airflow",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-nist-airflow",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[1].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-ashrae-fundamentals",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-ashrae-fundamentals",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[2].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-bsc-pressures-airflow",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-bsc-pressures-airflow",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[3].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-pnnl-basc",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-pnnl-basc",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[4].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-doe-energysaver-ducts",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[4].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-doe-energysaver-ducts",
        "index": 4,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[5].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-abri-building-physics",
        "index": 5,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[5].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-abri-building-physics",
        "index": 5,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[6].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-epa-iaq",
        "index": 6,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[6].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-epa-iaq",
        "index": 6,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[7].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-ashrae-622",
        "index": 7,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[7].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-ashrae-622",
        "index": 7,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-01-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-01-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-01-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-01-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-01-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-01-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-01-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-01-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[4].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-01-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[4].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-01-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-glass-door-to-an-unheated-space-sweat.json",
    "filename": "why-can-a-glass-door-to-an-unheated-space-sweat.json",
    "local_sha256_reference_only": "cfada2a04e9a5ca8b22531280d381d40bfb4c5a7e9b47c7d5bb79f1459d0d3ad",
    "content_id": "whb-zh-why-can-a-glass-door-to-an-unheated-space-sweat",
    "slug": "why-can-a-glass-door-to-an-unheated-space-sweat",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-glass-door-to-an-unheated-space-sweat.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "ASHRAE16",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "ASHRAE16",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "NWS_DEW",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "NWS_DEW",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "ENERGYSTAR",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "ENERGYSTAR",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[3].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "DOE_VENT",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "DOE_VENT",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[4].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "EPA_MOISTURE",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[4].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "EPA_MOISTURE",
        "index": 4,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C09-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C09-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C09-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C09-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C09-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C09-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C09-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C09-04",
        "index": 3,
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
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[10].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 10,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[11].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 11,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[13].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 13,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[16].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 16,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-air-sealing-affect-condensation-on-windows.json",
    "filename": "how-does-air-sealing-affect-condensation-on-windows.json",
    "local_sha256_reference_only": "162917c37ab5aaf3bcffe871acdf3e2a8c0114e1ed08c25adf1ef276e018c5e2",
    "content_id": "whb-zh-how-does-air-sealing-affect-condensation-on-windows",
    "slug": "how-does-air-sealing-affect-condensation-on-windows",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-air-sealing-affect-condensation-on-windows.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "DOE_VENT",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "DOE_VENT",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "EPA_MOISTURE",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "EPA_MOISTURE",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "ENERGYSTAR",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "ENERGYSTAR",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[3].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "ASHRAE16",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "ASHRAE16",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C04-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C04-04",
        "index": 3,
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
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[10].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 10,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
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
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[13].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 13,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[15].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 15,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[18].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 18,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-double-glazing-change-condensation-risk.json",
    "filename": "how-does-double-glazing-change-condensation-risk.json",
    "local_sha256_reference_only": "b131c34cbe02dea31c7efa90df084a48b34fb87411347fb99472934ce6126e6b",
    "content_id": "whb-cond-03-06",
    "slug": "how-does-double-glazing-change-condensation-risk",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-double-glazing-change-condensation-risk.json",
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
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[5].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S06",
        "index": 5,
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
      },
      {
        "code": "CLAIM_RISK_LEVEL_MISSING",
        "field_path": "claims[4].risk_level",
        "severity": "error",
        "message": "Claim risk_level缺漏或不是非空字串。",
        "id": "C05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 risk_level，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[4].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[4].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_RISK_LEVEL_MISSING",
        "field_path": "claims[5].risk_level",
        "severity": "error",
        "message": "Claim risk_level缺漏或不是非空字串。",
        "id": "C06",
        "index": 5,
        "required_action": "根據原始內容及來源補齊 risk_level，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[5].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C06",
        "index": 5,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[5].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C06",
        "index": 5,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-an-attic-stay-hot-even-after-sunset.json",
    "filename": "why-can-an-attic-stay-hot-even-after-sunset.json",
    "local_sha256_reference_only": "633e9356db118273201589fbcea43e7610445b64e7a67e4db4f5f454c162072d",
    "content_id": "whb-b06-03",
    "slug": "why-can-an-attic-stay-hot-even-after-sunset",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-an-attic-stay-hot-even-after-sunset.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[0].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-ornl-envelope",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-ornl-envelope",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[1].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-fsec-attics",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-fsec-attics",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[2].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-ashrae-fundamentals",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-ashrae-fundamentals",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[3].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-pnnl-basc",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-pnnl-basc",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[4].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-bsc-pressures-airflow",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[4].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-bsc-pressures-airflow",
        "index": 4,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[5].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-abri-building-physics",
        "index": 5,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[5].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-abri-building-physics",
        "index": 5,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHER_MISSING",
        "field_path": "sources[6].publisher",
        "severity": "error",
        "message": "來源出版者缺漏或不是非空字串。",
        "id": "src-epa-iaq",
        "index": 6,
        "required_action": "根據原始內容及來源補齊 publisher，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[6].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "src-epa-iaq",
        "index": 6,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-03-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-03-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-03-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-03-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-03-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-03-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-03-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-03-04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[4].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "clm-b06-03-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[4].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "clm-b06-03-05",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-cooking-with-a-lid-change-moisture-release.json",
    "filename": "how-does-cooking-with-a-lid-change-moisture-release.json",
    "local_sha256_reference_only": "ff74a051d6e3e852e177b230f95fe321f40579cf5caa8fcacfb94374164ff9c3",
    "content_id": "whb-moisture-zh-tw-010",
    "slug": "how-does-cooking-with-a-lid-change-moisture-release",
    "english_counterpart_path": "Source/content/en-us/articles/how-does-cooking-with-a-lid-change-moisture-release.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "WHB-MOI-010-S01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "WHB-MOI-010-S01",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "WHB-MOI-010-S02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "WHB-MOI-010-S02",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "WHB-MOI-010-S03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "WHB-MOI-010-S03",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[3].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "WHB-MOI-010-S04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "WHB-MOI-010-S04",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "WHB-MOI-010-C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "WHB-MOI-010-C01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "WHB-MOI-010-C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "WHB-MOI-010-C02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "WHB-MOI-010-C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "WHB-MOI-010-C03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[3].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "WHB-MOI-010-C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[3].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "WHB-MOI-010-C04",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[1].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[4].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_LIST_STYLE_INVALID",
        "field_path": "content_blocks[6].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 6,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[7].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 7,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[10].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 10,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[11].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 11,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[12].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 12,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/what-is-the-combined-effect-of-air-sealing-and-insulation.json",
    "filename": "what-is-the-combined-effect-of-air-sealing-and-insulation.json",
    "local_sha256_reference_only": "66c561a7cb9d936ae1caec947155b592999d8add4f72976f3be530b932a2782e",
    "content_id": "what-is-the-combined-effect-of-air-sealing-and-insulation",
    "slug": "what-is-the-combined-effect-of-air-sealing-and-insulation",
    "english_counterpart_path": "Source/content/en-us/articles/what-is-the-combined-effect-of-air-sealing-and-insulation.json",
    "issues": [
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[0].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S-SEAL-DOE-BARRIER",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S-SEAL-DOE-BARRIER",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[1].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S-SEAL-DOE-HEAT",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S-SEAL-DOE-HEAT",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[2].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S-SEAL-DOE-TIGHT",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S-SEAL-DOE-TIGHT",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_SOURCE_TYPE_MISSING",
        "field_path": "sources[3].source_type",
        "severity": "error",
        "message": "來源類型缺漏或不是非空字串。",
        "id": "S-SEAL-EPA",
        "index": 3,
        "required_action": "根據原始內容及來源補齊 source_type，不可虛構資訊。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "S-SEAL-EPA",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[0].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C10-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[0].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C10-01",
        "index": 0,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[1].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C10-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[1].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C10-02",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "CLAIM_SUPPORTS_MISSING",
        "field_path": "claims[2].supports",
        "severity": "error",
        "message": "Claim 證據支持說明缺漏或不是非空字串。",
        "id": "C10-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 supports，不可虛構資訊。"
      },
      {
        "code": "CLAIM_LIMITATIONS_MISSING",
        "field_path": "claims[2].limitations",
        "severity": "error",
        "message": "Claim 證據限制說明缺漏或不是非空字串。",
        "id": "C10-03",
        "index": 2,
        "required_action": "根據原始內容及來源補齊 limitations，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[1].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 1,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[4].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 4,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[7].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 7,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[10].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 10,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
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
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[13].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 13,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_CALLOUT_TITLE_MISSING",
        "field_path": "content_blocks[14].title",
        "severity": "error",
        "message": "callout title缺漏或不是非空字串。",
        "index": 14,
        "required_action": "根據原始內容及來源補齊 title，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[15].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 15,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
      },
      {
        "code": "BLOCK_SOURCE_NOTE_TEXT_MISSING",
        "field_path": "content_blocks[18].text",
        "severity": "error",
        "message": "source_note 文字缺漏或不是非空字串。",
        "index": 18,
        "required_action": "根據原始內容及來源補齊 text，不可虛構資訊。"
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

本次 current_batch_paths 共 10 篇：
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

若全部問題文章超過 10 篇，本次只處理上方 current_batch_paths。完成交付後，下一次請根據 A 區完整清單及 GitHub 最新版本，跳過已修復且驗證通過的文章，再選取最多 10 篇未完成文章處理。不得重複修改已完成檔案。
