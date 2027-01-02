# HTML 模板規格與目前進度

## 目的

`base.html` 是網站所有一般內容頁共用的 HTML 文件外框。後續首頁、主題頁、文章頁及必要政策頁會共用相同文件結構，再由各頁模板提供 Header、主要內容與 Footer。

`base.html` 最初於 Phase 2.2 建立；本文件記錄共用文件外框及後續已完成的模板階段。

## 範本位置

- `base.html`：共用 HTML 外框。
- `article.html`：雙語文章頁模板（Phase 2.7）。
- `partials/article-references.html`：文章參考資料區塊結構。
- `ARTICLE_SPEC.md`：文章 JSON、Claim／引用資料與內容區塊契約。
- `about.html`：雙語 About 頁模板（Phase 2.8）。
- `examples/blank-page.en-us.html`：英文空白頁範例輸出。
- `examples/blank-page.zh-tw.html`：繁體中文空白頁範例輸出。

範例只放在 `Source`，不得複製到 `Deployment`，也不得當成公開頁面部署。

## Token 格式

模板使用 `@@TOKEN_NAME@@` 作為替換標記。此格式刻意不使用 `{}`，避免與 HTML、CSS、JavaScript 或 JSON 內容中的大括號衝突。

### 文字值 Token

下列值由未來建置器提供；插入 HTML attribute 或文字節點前必須先進行 HTML escaping：

- `HTML_LANG`
- `PAGE_TITLE`
- `META_DESCRIPTION`
- `SKIP_LINK_HREF`
- `BRAND_NAME`
- `OG_TITLE`
- `OG_DESCRIPTION`
- `OG_LOCALE`
- `FAVICON_HREF`
- `BOOTSTRAP_CSS_HREF`
- `BOOTSTRAP_CSS_INTEGRITY`
- `SITE_CSS_HREF`
- `SKIP_LINK_LABEL`
- `BOOTSTRAP_JS_SRC`
- `BOOTSTRAP_JS_INTEGRITY`
- `SITE_JS_SRC`

### HTML 片段 Token

下列項目是經過建置器驗證後插入的 HTML 片段，不可當成一般文字處理：

- `ROBOTS_META`
- `CANONICAL_LINK`
- `HREFLANG_LINKS`
- `ADDITIONAL_HEAD_TAGS`
- `ADDITIONAL_STYLESHEETS`
- `SITE_HEADER`
- `MAIN_CONTENT`
- `SITE_FOOTER`
- `JSONLD_SCRIPTS`
- `ADDITIONAL_BODY_SCRIPTS`

可選 HTML 片段若不需要，應以空字串取代，不應留下 token 或輸出「待填寫」之類的訪客提示。

## 建置器實作要求

未來 Python 建置器應遵循以下規則：

1. 讀取 `base.html` 為 UTF-8 文字。
2. 對文字值進行 HTML escaping 後再替換。
3. HTML 片段只能由受控模板或經過驗證的產生器提供，不可直接插入未信任的使用者輸入。
4. 替換完成後，掃描 `@@[A-Z0-9_]+@@`；如仍有任何 token，必須停止建置。
5. 確認 `html lang` 與頁面語系一致。
6. `main#main-content` 必須恰好存在一次。
7. `title`、description 及 Open Graph 欄位必須有對應語系的有效內容。
8. 正式頁面不得輸出內部開發備註、測試佔位文字或空白模板。
9. `Deployment` 只放已完成且可公開瀏覽的頁面；本資料夾中的空白範例不得部署。

## AdSense 載入碼

- 共用 `base.html` 必須保留 `@@ADSENSE_SCRIPT@@` token，位置在 `<head>` 內。
- `Tool/build_site.py` 依 `PreservedConfig/site.json` 的 `ads_enabled` 與 `adsense_publisher_id` 產生實際程式碼；不得把 Publisher ID 分別硬編碼在各頁或只修改 `Deployment/`。
- `ads_enabled=true` 時，每一個輸出 HTML 頁面都必須恰好包含一個 AdSense loader，且 Builder 必須同步在 `Deployment/ads.txt` 產生相符的授權紀錄。
- `ads_enabled=false` 時，不輸出 AdSense loader 或 `ads.txt`。

## Bootstrap 與 CSS 規則

- 唯一 CSS／JavaScript 框架為 Bootstrap 5.3.9。
- 優先使用 Bootstrap 原生元件、Grid 與 Utility Classes。
- 若使用 Bootstrap 間距刻度即可達到近似視覺效果，不新增任意 CSS 數值。
- `site.css` 只負責品牌細節及 Bootstrap 無法合理表達的必要樣式。
- 共用 Footer 的免責聲明必須使用 `@@FOOTER_DISCLAIMER@@` token，資料來源為各語系 `chrome.json` 的 `footer_disclaimer`；不得在首頁、文章或 Footer 樣板分別硬編碼。繁中值必須以「本站資料僅供教育學習參考。」開頭。
- Bootstrap 5.3.9 使用專案內檔案，以相對路徑引用 `assets/css/bootstrap.min.css` 與 `assets/js/bootstrap.bundle.min.js`，不使用 CDN。

## 現階段狀態

- Phase 2.3：`Source/assets/css/site.css` 使用企劃色票，正文約 17px、行高 1.7，其餘間距走 Bootstrap。
- Phase 2.4：`partials/header.html` 與 `partials/footer.html`。空的加密貨幣地址不輸出。頁尾 Ko-fi 使用官方 `Widget_2.js`，按鈕文字依語系替換，不自製連結，也不載入角落浮動 Widget。
- Phase 2.4 補充：贊助功能保留在共用 Footer，但 `PreservedConfig/support.json` 的 `visible` 為 `false`。AdSense 申請準備及審查期間，建置輸出完全不包含 Ko-fi、贊助 CTA 或加密貨幣地址；未經使用者明確授權不得啟用。
- Phase 2.5：`home.html` 由 `Tool/build_site.py` 輸出英文與繁體中文首頁。Hero 為文字，不使用住宅剖面圖。
- Phase 2.6：`topic.html` 輸出三個主題的英文與繁體中文頁。路徑為 `/moisture-humidity/`、`/condensation/`、`/heat-airflow/`，以及對應的 `/zh-tw/` 版本。主題頁含介紹、範圍、代表問題、HTML 比較表與限制，不使用解說圖。導覽連到這些頁面。
- Phase 2.7：`article.html` 使用同一模板輸出英文與繁體中文文章。資料存放在 `Source/content/<locale>/articles/*.json`，格式與 Claim／引用資料規則見 `ARTICLE_SPEC.md`。只要英文及繁體中文 JSON 成對存在且通過必要驗證，就一律輸出到前端；文章不設 Draft／Review／Published 狀態開關。正文支援 paragraph、heading、list、table、callout、source_note 六種結構化區塊，文字全部經 HTML escape，不接受任意 HTML 或圖解 block。頁面含直接回答、目錄、相關主題、相關文章、Claim／Evidence、References 及文章免責限制；不顯示文章發布日期或更新日期。
- Phase 2.8：`about.html` 輸出 About 的英文與繁體中文版本。內容放在 `Source/content/<locale>/pages/about.json`。Footer 的 Site 欄提供 About，以及一條對外的「Report a problem／回報問題」連結，連到 `site.json` 的 `report_problem_url`（GitHub Issues），作為聯絡表單的替代。這是前端唯一允許的絕對 `href`。
- Phase 3.12：AdSense loader 由 Builder 依 `site.json` 設定注入所有輸出 HTML；同一 Publisher ID 同步用於根目錄 `ads.txt`，重建不會遺失。
- Phase 3.11／3.14：導覽、資產與錨點 `href` 使用相對路徑（頁尾回報問題連結除外）。canonical、hreflang（en-US、zh-TW、x-default）、`og:url` 與 JSON-LD 網址使用完整絕對 HTTPS URL；僅可索引且雙語成對的頁面輸出。
- 本專案正式主機為 `https://why-homes-behave.pages.dev`，不使用自訂網域。Cloudflare Pages 主專案的 `<project>.pages.dev` host 是正式 Production host，必須允許索引；`base_url` 供 robots、`sitemap.xml` 與 SEO 中繼資料使用，不用於導覽或資產連結。分支／預覽 host（`<branch>.<project>.pages.dev` 或 `<hash>.<project>.pages.dev`）必須 noindex，且不得作為 `base_url`。
- 404 頁保持 `noindex, nofollow`。其動態 `<base>` 只能設定相對路徑，以確保任意深度 404 下的資產及導覽仍可運作。


## Article source maintenance rule

每次撰寫、翻譯、重寫、更新或實質編修文章時，都必須重新查證受影響的事實並附上可靠來源。每項 Claim 至少對應一筆 Source；每筆 Source 必須在相關正文附近的 `source_note` 出現，並列入文章底部 References。雙語來源識別碼、來源文件發布日期、查閱日期、網址、出版者及證據映射必須一致。不得以搜尋摘要、AI 記憶或未開啟核實的連結替代原始來源。完整規則以 `ARTICLE_SPEC.md` 為準。
