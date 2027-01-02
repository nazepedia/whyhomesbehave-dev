# 文章資料與前端輸出規格

## 文章檔案與自動輸出規則

每篇文章在每個啟用語系各有一份 JSON：

- `Source/content/en-us/articles/<slug>.json`
- `Source/content/zh-tw/articles/<slug>.json`
- `Source/content/ja/articles/<slug>.json`
- `Source/content/ko/articles/<slug>.json`

**有內容且通過該語系必要資料、來源及安全檢查的文章 JSON，會自動輸出到前端。** 不設 `draft`、`review`、`published` 或其他人工發布狀態欄位。空檔（沒有內容的文章 JSON）會被略過並警告，建置繼續。只有單一語系的文章仍會輸出，供本機測試與除錯，但會標成 `noindex` 且不進入 Sitemap。各語系版本存在時，各語系配對必須以相同 content_id 與 slug 對應；必要欄位不完整、來源對應錯誤或內容結構不合法，建置器仍會停止並保留上一版 Deployment。

文章本身不記錄或顯示發布日期、更新日期，也不在 Article JSON-LD 輸出 `datePublished`／`dateModified`。文章 JSON 不得包含 `date_published` 或 `date_modified`；建置器會拒絕這些過時欄位。References 中來源文件自己的發布／更新日期及實際查閱日期仍然保留，因為它們屬於來源書目資訊，不是文章發布日期。

## 必要頂層欄位

| 欄位 | 用途 |
|---|---|
| `content_id` | 英文與繁體中文共用的穩定識別碼。 |
| `locale` | 必須符合所在目錄（`en-US`、`zh-TW`、`ja` 或 `ko`）。 |
| `slug` | 小寫網址識別字；JSON 檔名必須與其一致，所有語系共用。 |
| `translation_of` | 跨語系配對識別碼；必須等於 `content_id`。 |
| `topic_id` | `PreservedConfig/navigation.json` 中已存在的主題 ID。 |
| `seo_title`、`meta_description` | 當地語系的搜尋標題及摘要。 |
| `h1`、`dek`、`answer_first` | 前端文章標題、引言及直接回答；三者均為必填非空字串，尤其 `answer_first` 不可省略、不可為空或只填佔位文字。 |
| `claim_ids`、`source_ids` | 索引欄位，必須分別與內含證據紀錄一致。 |
| `claims`、`sources` | Claim 證據及來源紀錄。 |
| `content_blocks` | 有順序的結構化正文區塊。 |
| `related_articles` | 其他文章 slug；可為空陣列。指向尚未存在的 slug 時略過該連結並警告，不中斷建置。 |
| `related_topic_ids` | 已存在的主題 ID；若遺漏，系統會自動加入主題 ID。 |
| `robots` | 選填 `inherit`（預設）、`index` 或 `noindex`。此欄位只控制搜尋索引，不控制文章是否輸出到前端；即使設為 `noindex`，文章仍會正常顯示。 |

文章資料不得包含 `status`、`draft`、`review`、`published` 等人工發布狀態欄位。舊版殘留 `status` 欄位會被建置器視為過時欄位並要求移除，避免發布開關重新出現。

## 來源紀錄

每筆 `sources[]` 必須包含：

- `source_id`：唯一且穩定的識別碼。
- `title`、`publisher`、`source_type`。
- `url`：HTTPS 網址。
- `published_at`：來源發布日期，未知時留空字串。
- `accessed_at`：實際查閱日期，必填。
- `supports`、`limitations`：來源可支持及不能支持的內容範圍。這兩個欄位會直接顯示在文章 References 區塊，必須翻譯成該篇文章的頁面語系：en-US 使用英文、zh-TW 使用繁體中文、ja 使用日文、ko 使用韓文；不得將來源說明直接複製成其他語系。來源正式標題、出版者名稱及 URL 可保留原文。

## Claim 紀錄

每筆 `claims[]` 必須包含：

- `claim_id`：唯一識別碼。
- `text`：依語系撰寫、可被查核的主張。
- `risk_level`：`GREEN`、`YELLOW` 或 `RED`，作為證據風險資訊，不得作為前端輸出或發布開關。
- `source_ids`：一個或多個本文已列出的來源 ID。
- `supports`、`limitations`：證據支持範圍及限制。

每個 Claim 和 Source 都必須有相符紀錄。每筆 Source 至少支持一個 Claim。所有語系版本的識別碼、風險等級、來源對應、來源網址、出版者、來源類型及來源日期必須一致；來源 `supports`／`limitations` 及 Claim 的文字解釋則須依各自頁面語系在地化。

## 支援的正文區塊

渲染器會跳脫所有文字並產生語意化 HTML。不接受 `html`、`script`、原始 SVG、圖片、圖解、資訊圖表或任意嵌入內容。

| 類型 | 必要屬性 | 輸出 |
|---|---|---|
| `paragraph` | `text` | 段落。 |
| `heading` | `level`（2 或 3）、`id`、`text` | H2/H3 及穩定目錄錨點；H1 由模板產生。 |
| `list` | `style`（`unordered` 或 `ordered`）、`items` | HTML 無序或有序清單。 |
| `table` | `caption`、`headers`（至少 2 項）、`rows` | 響應式 HTML 表格；每列欄位數必須與標題一致。 |
| `callout` | `tone`（`note` 或 `caution`）、`title`、`text` | 可及性文字提示區塊。 |
| `source_note` | `text`、`source_ids` | 位於相關說明附近的文字來源註記，連至本文底部來源清單。 |

每篇文章至少需要一個 H2；標題 ID 不得重複。所有主要內容必須是可選取的 HTML 文字，不要求每篇文章都配置圖片。

## 自動產生的文章頁

`Source/templates/article.html` 使用共用文件、頁首及頁尾模板。前端會顯示麵包屑、主題名稱、H1、引言、直接回答、正文區塊、文章限制說明、Claim／證據清單、References、文章目錄、相關主題及相關文章；不顯示文章發布日期或更新日期。頁面使用 `og:type=article`。依永久前端連結規則，導覽與資產 `href` 只能使用相對路徑；References 來源標題以文字呈現，不輸出外部超連結，原始來源 URL 仍保留在各語系文章 JSON 的 `sources[].url` 供查證。canonical、hreflang（所有可用語系及 x-default）、`og:url` 與 JSON-LD 網址使用完整絕對 HTTPS URL；僅可索引且符合英文／繁體中文基礎配對規則的頁面輸出；日文及韓文若存在，會加入同一頁面的 hreflang 與 Sitemap 語系群組。

文章免責文字位於 `Source/content/<locale>/chrome.json`，說明一般教育資訊的限制，不得宣稱網站已進行現場檢查或提供專業建議。

## 每次撰寫及編修文章的強制來源規則

每次首次撰寫、翻譯、重寫、更新、增補、改寫事實含義或進行其他實質編修時，都必須重新查證受影響內容並附上來源。不能只在首次寫作時附來源。

- 對準備撰寫或修改的事實重新搜尋並打開原始資料，確認來源支持確切主張及情境。不可只依賴搜尋摘要、AI 記憶、其他文章書目或未實際開啟的網址。
- 每篇文章必須有非空的 `sources[]` 及 `claims[]`。每個可查證的事實或技術 Claim 至少對應一個 `source_id`；每個 Source 至少支持一個 Claim。
- 每筆 Source 必須出現在至少一個相關正文附近的可見 `source_note`，完整來源則列在文章底部 References。建置器會拒絕缺少來源註記或未使用的來源紀錄。
- References 中的「此來源支持的內容」及「適用範圍與限制」必須以該頁面對應語系撰寫。每個語系的頁面都必須使用該語系撰寫這兩個欄位。翻譯新增語系時，以繁體中文文章為語意基準，保留 Claim／Source IDs、來源 URL、數值、日期、風險等級、來源對應及技術限制；不得把繁體中文內容直接複製到日文或韓文版本。
- 記錄實際出版者、來源標題、直接 HTTPS 網址、可取得的來源發布／更新日期、實際查閱日期、支持範圍及限制。實質編修時重新開啟來源，必須更新 `accessed_at`。
- 優先使用政府機關、標準組織、原始研究、大學、專業機構及原始技術文件。次級來源只在有必要補充背景或原始來源無法取得時使用，並準確標示其性質。
- 數值、單位、日期、地理範圍、樣本數、測試條件及限制都必須回到來源核實。不得虛構引用、來源 metadata、研究結果或未經證實的共識。證據不足或互相矛盾時，應限定或刪除主張。
- 英文、繁體中文、日文及韓文版本必須同步更新；新增日文／韓文時，以繁體中文文章作為翻譯基準，保持相同 Claim IDs、Source IDs、來源網址、出版者、來源類型、來源日期及證據映射。語句可自然在地化，但事實範圍必須一致。
- 前端 References 不輸出外部來源超連結，亦不使用 `target="_blank"` 或 `nofollow` 屬性；外部來源 URL 只儲存在 JSON 的 `sources[].url`，不輸出至任何 HTML `href`。

## 外部來源書目紀錄規則

- References 必須列出實際用來支持文章的報告、手冊章節、政府頁面、大學推廣頁或研究紀錄之完整書目資訊。來源 URL 儲存在 `sources[].url` 供編輯查證，但因前端永久相對連結規則，不轉成可點擊的外部 HTML 超連結。若出版者的正式書目頁有完整資訊，優先記錄穩定書目頁，而非只有下載功能的原始檔連結。
- 相關說明附近必須有 `source_note`，文章底部保留完整來源清單。
- 來源編號以 `sources[]` 的排列順序作為唯一依據，從 `[1]` 開始連續編號。頂層 `source_ids` 必須與 `sources[]` 的 `source_id` 順序完全一致；建置器會拒絕順序不一致的資料。
- 正文 `source_note`、Claim 的「支持來源／Evidence」數字，以及 References 每筆來源標題前的 `[n]` 必須共用同一個編號映射。所有數字連結都必須以頁內片段連到該筆來源的 `id="source-<source_id>"`，不得連到其他來源或其他頁面。
- References 每筆來源標題都必須顯示對應的 `[n]`，方便使用者將正文或 Claim 中的數字與底部來源逐筆對照。
- 正文與 Claim 的 `[n]` 數字只連到同頁 `#source-<source_id>` 相對片段；References 標題為純文字，不建立外部網站 `href`。此規則不可因來源權威、SEO 或便利性而例外。
- 不建立獨立 Sources 頁面；References 永遠留在各自文章內。


## AI 文章 JSON Template（新文章必用）

新建文章 JSON 時，必須先複製 `Source/templates/article.json`，再依本文件及建置器規則填入內容。不得自行從零設計欄位結構，也不得只複製舊文章後憑印象增刪欄位。

### 使用方式

1. 複製 `Source/templates/article.json` 至目標語系的 `Source/content/<locale>/articles/<slug>.json`。
2. 將所有 `__PLACEHOLDER__` 替換成已查證、符合該欄位型態的實際值；不可留下任何 placeholder、`YYYY-MM-DD` 或範例識別碼。`answer_first` 必須輸出非空、完整且直接回答文章標題問題的句子或短段落，不可留空、設為 `null` 或只重複標題。
3. `locale` 必須與目標目錄及建置器使用的語系代碼完全一致；不可自行猜測大小寫或新增未啟用語系。
4. `slug` 必須與 JSON 檔名（不含副檔名）完全一致，並依專案雙語／多語配對規則維持一致。
5. `content_id` 必須是穩定且唯一的文章識別碼；依適用的配對規則設定 `translation_of`。若規格要求兩者相同，必須完全相同。
6. `topic_id` 必須取自目前的 `PreservedConfig/navigation.json`；`related_topic_ids` 只能使用存在的 topic ID。
7. `claim_ids` 必須與 `claims[].claim_id` 完全一致；`source_ids` 必須與 `sources[].source_id` 及其排列順序完全一致。所有 Claim／Source 交叉引用必須有效。
8. Template 內的正文區塊是結構範例，不代表每篇文章都必須包含所有區塊。可刪除不適用的範例區塊，或依文章需要增加區塊；但只能使用本文件列出的六種合法類型，且每篇文章至少保留一個有效 H2。
9. 表格每列欄位數必須與 `headers` 數量相同；所有 heading 的 `id` 必須唯一；`source_note.source_ids` 必須指向實際支持附近內容的來源。
10. `sources[].accessed_at` 必須填寫實際開啟並查證來源的日期；未知的來源發布日期使用空字串，不可猜測。
11. `robots` 可省略；如保留，只能使用 `inherit`、`index` 或 `noindex`。它不是發布狀態欄位。
12. 完成後先執行 JSON parser，再依 `ARTICLE_SPEC.md`、`Tool/build_site.py` 的實際驗證器及雙語／多語配對規則檢查。不得只因 JSON 語法有效就視為文章完成。

### AI 輸出前的強制檢查

- [ ] 所有必要頂層欄位均存在，型態正確；`answer_first` 是非空、直接回答問題的完整內容。
- [ ] 所有 placeholder 均已替換；沒有虛構或猜測的 metadata。
- [ ] 檔名、`slug`、`locale`、`content_id`、`translation_of` 符合目錄及配對規則。
- [ ] 每個 Claim 都有一個或多個有效 Source；每個 Source 至少支持一個 Claim。
- [ ] 每筆 Source 都在相關正文附近被 `source_note` 使用，且出現在 References 所需來源清單。
- [ ] `claim_ids`、`source_ids` 與內含紀錄完全同步，順序符合規格。
- [ ] 正文只使用合法區塊；H2、錨點、表格、清單及 callout 結構有效。
- [ ] 所有面向讀者的文字，以及 `supports`／`limitations`，均使用文章本身的語系。
- [ ] 已實際開啟原始來源核實主張、URL、出版者、日期及限制；沒有以搜尋摘要或 AI 記憶代替查證。
- [ ] JSON 可成功解析，且通過專案實際建置驗證。

此 JSON Template 是欄位完整度的起點；`ARTICLE_SPEC.md` 與建置器驗證仍是最終權威。若 Template 與程式驗證規則不一致，必須先修正 Template／規格文件，不可要求 AI 猜測或繞過驗證。
