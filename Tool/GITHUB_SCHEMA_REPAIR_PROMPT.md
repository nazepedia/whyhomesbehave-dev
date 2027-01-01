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

- 從 Repo 目前預設分支建立新分支，分支名稱建議：`ai/schema-repair-20270101-143449`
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
    "path": "Source/content/zh-tw/articles/what-is-the-effect-of-furniture-placement-on-airflow.json",
    "filename": "what-is-the-effect-of-furniture-placement-on-airflow.json",
    "local_sha256_reference_only": "f262cd5acd308baa4cbbb6f48f15bb5f699edbbc67064f5adb4275b54f93e4c7",
    "content_id": "what-is-the-effect-of-furniture-placement-on-airflow",
    "slug": "what-is-the-effect-of-furniture-placement-on-airflow",
    "english_counterpart_path": "Source/content/en-us/articles/what-is-the-effect-of-furniture-placement-on-airflow.json",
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
        "field_path": "content_blocks[7].style",
        "severity": "error",
        "message": "list.style 只能是 unordered 或 ordered。",
        "index": 7,
        "required_action": "一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-room-above-a-garage-be-hard-to-heat.json",
    "filename": "why-can-a-room-above-a-garage-be-hard-to-heat.json",
    "local_sha256_reference_only": "af482c4a4895de986bf382c88ec579d83936ec01a6db92adda521ab115a7796c",
    "content_id": "why-can-a-room-above-a-garage-be-hard-to-heat",
    "slug": "why-can-a-room-above-a-garage-be-hard-to-heat",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-room-above-a-garage-be-hard-to-heat.json",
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
    "path": "Source/content/zh-tw/articles/why-can-a-tightly-sealed-house-need-mechanical-ventilation.json",
    "filename": "why-can-a-tightly-sealed-house-need-mechanical-ventilation.json",
    "local_sha256_reference_only": "0a1aa959ffbd858975443a3aa93a1c15d75366a1ca7737c21d1606125641220e",
    "content_id": "why-can-a-tightly-sealed-house-need-mechanical-ventilation",
    "slug": "why-can-a-tightly-sealed-house-need-mechanical-ventilation",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-tightly-sealed-house-need-mechanical-ventilation.json",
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
  },
  {
    "path": "Source/content/zh-tw/articles/why-can-a-window-air-conditioner-create-local-cold-spots.json",
    "filename": "why-can-a-window-air-conditioner-create-local-cold-spots.json",
    "local_sha256_reference_only": "b8d2aab86aecf9fb6e0de194de86de9aef2b2b3b381230a3fc8a96e50fd24f45",
    "content_id": "WHB-ZHTW-009-005",
    "slug": "why-can-a-window-air-conditioner-create-local-cold-spots",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-a-window-air-conditioner-create-local-cold-spots.json",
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
    "path": "Source/content/zh-tw/articles/why-can-an-open-stairwell-affect-temperature-distribution.json",
    "filename": "why-can-an-open-stairwell-affect-temperature-distribution.json",
    "local_sha256_reference_only": "fc25ddc8df7cb196a8583abaff1e6fca03283b86f5fff26a190055492c7a75f4",
    "content_id": "why-can-an-open-stairwell-affect-temperature-distribution",
    "slug": "why-can-an-open-stairwell-affect-temperature-distribution",
    "english_counterpart_path": "Source/content/en-us/articles/why-can-an-open-stairwell-affect-temperature-distribution.json",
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
    "path": "Source/content/zh-tw/articles/how-can-air-leaks-carry-moisture-into-an-attic.json",
    "filename": "how-can-air-leaks-carry-moisture-into-an-attic.json",
    "local_sha256_reference_only": "38f17d180cde0723bd59f12c512009293b47a903c9c3206ed9292c5554a73e67",
    "content_id": null,
    "slug": null,
    "english_counterpart_path": "Source/content/en-us/articles/how-can-air-leaks-carry-moisture-into-an-attic.json",
    "issues": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-do-houseplants-affect-indoor-humidity.json",
    "filename": "how-do-houseplants-affect-indoor-humidity.json",
    "local_sha256_reference_only": "2c4de2d64bf390795b9226559c94587f9118d9b1d221d349b0f37af1ae99a28d",
    "content_id": null,
    "slug": null,
    "english_counterpart_path": "Source/content/en-us/articles/how-do-houseplants-affect-indoor-humidity.json",
    "issues": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-do-thermal-curtains-change-window-surface-temperature.json",
    "filename": "how-do-thermal-curtains-change-window-surface-temperature.json",
    "local_sha256_reference_only": "47f8580a7c9276092d9dabc32435af8309150279fbcf3b57c0b5764e2c1595b9",
    "content_id": null,
    "slug": null,
    "english_counterpart_path": "Source/content/en-us/articles/how-do-thermal-curtains-change-window-surface-temperature.json",
    "issues": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-do-window-treatments-affect-condensation.json",
    "filename": "how-do-window-treatments-affect-condensation.json",
    "local_sha256_reference_only": "fb6a38357b9110a5ec961fd80ada6dee578b7e8ec07114e433fc9367548ae59c",
    "content_id": null,
    "slug": null,
    "english_counterpart_path": "Source/content/en-us/articles/how-do-window-treatments-affect-condensation.json",
    "issues": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-ceiling-fan-change-perceived-temperature.json",
    "filename": "how-does-a-ceiling-fan-change-perceived-temperature.json",
    "local_sha256_reference_only": "459298189377021291c943e6a28a6925e77fbb60abd88aad79c7a3b9d1112eea",
    "content_id": null,
    "slug": null,
    "english_counterpart_path": "Source/content/en-us/articles/how-does-a-ceiling-fan-change-perceived-temperature.json",
    "issues": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/how-does-a-clothes-dryer-vent-affect-indoor-air.json",
    "filename": "how-does-a-clothes-dryer-vent-affect-indoor-air.json",
    "local_sha256_reference_only": "2939e7f7c6a379db0a2556888bebc967810c38d39869a6ea2964a0d639abaa95",
    "content_id": null,
    "slug": null,
    "english_counterpart_path": "Source/content/en-us/articles/how-does-a-clothes-dryer-vent-affect-indoor-air.json",
    "issues": [],
    "structural_errors": [
      "sources 欄位必須是陣列",
      "claims 欄位必須是陣列",
      "content_blocks 欄位必須是陣列"
    ]
  },
  {
    "path": "Source/content/zh-tw/articles/why-do-cold-water-pipes-sweat.json",
    "filename": "why-do-cold-water-pipes-sweat.json",
    "local_sha256_reference_only": "cf3e3f201bc280d137048f323eaf7d88e45c2a06dd7ead3ffb2d9fbf89fe37dd",
    "content_id": "COND-COLD-WATER-PIPE-SWEAT",
    "slug": "why-do-cold-water-pipes-sweat",
    "english_counterpart_path": "Source/content/en-us/articles/why-do-cold-water-pipes-sweat.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "PIPE-ASHRAE-MECH-INSULATION",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "PIPE-EPA-MOISTURE",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "PIPE-ASHRAE-ENVELOPE",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-does-an-air-conditioner-remove-humidity.json",
    "filename": "why-does-an-air-conditioner-remove-humidity.json",
    "local_sha256_reference_only": "a6893b9123421e970b6b16c0b2539f317c6e436168eee699157a82a4ae8c3d35",
    "content_id": "HVAC-AC-REMOVE-HUMIDITY",
    "slug": "why-does-an-air-conditioner-remove-humidity",
    "english_counterpart_path": "Source/content/en-us/articles/why-does-an-air-conditioner-remove-humidity.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "AC-ASHRAE-COILS",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "AC-ASHRAE-RESIDENTIAL",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "AC-ASHRAE-CONTROLS",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/why-does-indoor-humidity-rise-during-winter.json",
    "filename": "why-does-indoor-humidity-rise-during-winter.json",
    "local_sha256_reference_only": "a945df22433362891d1d10b17851c66b69e8d2f8646fd9e3036c16fecf676722",
    "content_id": "MOISTURE-WINTER-RH",
    "slug": "why-does-indoor-humidity-rise-during-winter",
    "english_counterpart_path": "Source/content/en-us/articles/why-does-indoor-humidity-rise-during-winter.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[1].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "WINTER-CCI-RH",
        "index": 1,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[2].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "WINTER-EPA-MOISTURE",
        "index": 2,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      },
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[3].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "WINTER-ASHRAE-RESIDENTIAL",
        "index": 3,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
      }
    ],
    "structural_errors": []
  },
  {
    "path": "Source/content/zh-tw/articles/can-adding-insulation-make-moisture-problems-worse.json",
    "filename": "can-adding-insulation-make-moisture-problems-worse.json",
    "local_sha256_reference_only": "67f443ef5a46d08de576dbc4f486ea8ccd82e3e459bab355f3f903a70008633e",
    "content_id": "ENVELOPE-INSULATION-MOISTURE",
    "slug": "can-adding-insulation-make-moisture-problems-worse",
    "english_counterpart_path": "Source/content/en-us/articles/can-adding-insulation-make-moisture-problems-worse.json",
    "issues": [
      {
        "code": "SOURCE_PUBLISHED_AT_INVALID",
        "field_path": "sources[0].published_at",
        "severity": "error",
        "message": "來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
        "id": "INSUL-ASHRAE-ENVELOPE",
        "index": 0,
        "required_action": "查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。"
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

本次 current_batch_paths 共 15 篇：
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

若全部問題文章超過 30 篇，本次只處理上方 current_batch_paths。完成交付後，下一次請根據 A 區完整清單及 GitHub 最新版本，跳過已修復且驗證通過的文章，再選取最多 30 篇未完成文章處理。不得重複修改已完成檔案。
