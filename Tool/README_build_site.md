# 靜態網站建置器操作說明

`Tool/build_site.py` 是本專案唯一的網站建置入口。它會讀取專案根目錄的 `PreservedConfig/` 設定，以及 `Source/` 中的雙語內容 JSON、HTML 樣板與資產，檢查資料後產生 `Deployment/`。

建置器只使用 Python 標準函式庫，不需要安裝額外套件，也不接受命令列參數。建置器會自動檢查設定檔與 Bootstrap 5.3.9 本地 CSS／JS 版本是否一致。所有專案路徑都以 `Tool/build_site.py` 的實際位置為基準，不依賴終端機目前所在的資料夾。

## 執行需求

- Python 3.11 或更新版本。
- 只使用 Python 標準函式庫，不需要安裝額外套件，也不需要設定特定程式編輯器。

## 建置方式

1. 解壓縮專案 ZIP。
2. 開啟終端機，切換至專案根目錄（應可看到 `PreservedConfig/`、`Source/`、`Tool/` 與 `Deployment/`）。
3. 執行以下指令：

```powershell
python Tool/build_site.py
```

建置器不接受命令列參數。所有專案路徑都以 `Tool/build_site.py` 的實際位置為基準，因此即使從其他工作目錄啟動，也會自動找到專案資料。建置成功或失敗的結果會直接顯示在終端機，不會產生報告檔。

## 設定與內容來源

網站設定集中在專案根目錄的 `PreservedConfig/`，與 `Source/` 同層；建置器不會讀取 `Source/config/`。建置器會讀取以下檔案：

- `PreservedConfig/site.json`：品牌名稱、網站正式網域、全站設定、`ads_enabled`／`adsense_publisher_id` AdSense 設定，以及 `report_problem_url`（頁尾回報問題連結，替代聯絡表單）。
- `PreservedConfig/locales.json`：啟用語系、語系代碼及網址路徑。
- `PreservedConfig/navigation.json`：主題導覽與 About 頁導覽。
- `PreservedConfig/support.json`：選用的贊助設定。AdSense 準備及審查期間，`visible` 必須維持 `false`；建置器不會自行開啟。
- `Source/content/<語系>/chrome.json`：各語系共用的介面文字；Footer 免責聲明使用獨立的 `footer_disclaimer` 欄位，由 `footer.html` 的 `@@FOOTER_DISCLAIMER@@` token 輸出。
- `Source/content/<語系>/pages/*.json`：首頁、主題頁及 About 頁內容。
- `Source/content/<語系>/articles/*.json`：雙語文章內容。每篇文章都必須有英文及繁體中文版本；兩份資料通過必要檢查後，建置器會自動輸出前端頁面。
- `Source/templates/*.html` 與 `Source/templates/partials/`：HTML 樣板及共用片段。

建置器讀取的每份 JSON 都必須使用 UTF-8 編碼，且最外層必須是 JSON 物件。檔案不存在、JSON 格式錯誤、編碼錯誤或最外層類型不符時，建置會停止。


建置器會逐一檢查 Deployment 中每個 HTML 頁面的 Footer：必須恰好有一個 `.footer-copy` 免責聲明段落，且文字必須與該語系 `chrome.json` 的 `footer_disclaimer` 完全一致。繁體中文欄位必須以「本站資料僅供教育學習參考。」開頭；任何頁面漏改、使用舊字串或 Footer 模板 token 配置錯誤，都會使建置失敗並保留舊版 Deployment。

## 正式網址與 SEO 設定

- 本專案正式 Production origin 是 `https://why-homes-behave.pages.dev`。`PreservedConfig/site.json` 的 `base_url` 已設定為此網址，`deployment_status` 必須為 `production-index`。目前不購買或綁定自訂網域。
- `base_url` 必須是純 HTTPS origin，不可加入頁面路徑、query、fragment 或帳密。建置器允許 Cloudflare Pages 主專案網址 `<project>.pages.dev`，但會拒絕分支／預覽網址 `<branch>.<project>.pages.dev` 或 `<hash>.<project>.pages.dev`，避免預覽部署被錯誤列入正式 Sitemap。
- **前端導覽、資產與錨點 `href` 一律使用相對路徑，唯一例外是頁尾的回報問題連結。** 該連結文字來自各語系 `chrome.json` 的 `report_problem`（英文 “Report a problem”、繁中「回報問題」），網址必須等於 `site.json` 的 `report_problem_url`，且只能是沒有 query 或 fragment 的 `https://github.com/<owner>/<repo>/issues`。它會在新分頁開啟，並帶 `rel="noopener noreferrer"`。除此之外，Builder 不得把 `base_url` 用於前端導航、語言切換、麵包屑、文章連結、資產或錨點。其他絕對 URL、協定相對 URL、根目錄相對 URL 與正式網域硬編碼都會使建置失敗。
- HTML 的canonical、hreflang（en-US、zh-TW、x-default）、`og:url` 與 JSON-LD 網址使用完整絕對 HTTPS URL；僅可索引且雙語成對的頁面輸出。
- 主專案 `why-homes-behave.pages.dev` 必須可以被搜尋引擎索引，不得在其 HTML 或 HTTP headers 加入 `noindex`。Cloudflare 分支／預覽部署則維持 `X-Robots-Tag: noindex`；正式站不得把 branch／preview 網址列入 Sitemap。
- `deployment_status` 為 `prototype-noindex` 時才會對該次輸出套用全站 `noindex, nofollow`。正式 Production 使用 `production-index`，且 `base_url` 不得留空；若正式模式未設定公開 HTTPS origin，建置器會停止，不產生缺少 Sitemap 的部署包。`base_url` 不會用於前端 HTML 連結。建置器仍會拒絕 HTTP、含子路徑、帳密、查詢字串或片段的 `base_url`。
- 頁面標題及摘要優先使用 `seo_title`、`meta_description`；若不存在才使用 `title`、`description`。缺漏或重複值會使建置停止，不會自動截斷過長文字。
- 404 頁固定為 `noindex, nofollow`，不輸出 Canonical、hreflang 或 `og:url`。

## 前端相對連結硬性規則（v3.11 起永久有效）

除 SEO `<link>`（canonical、alternate）外，所有輸出 HTML 中的 `href` 必須是相對路徑，唯一例外是頁尾的回報問題連結（須等於 `site.json` 的 `report_problem_url`）。建置器另外比對 SEO 網址是否正確，違規時建置失敗並保留舊版 Deployment。

## 正式網站與上線程序（Phase 5.5–5.8）

本專案正式網址已確定為 `https://why-homes-behave.pages.dev`。無需購買網域或使用 Cloudflare Pages Custom domains。`PreservedConfig/site.json` 已保存正式 origin；更新版本時保留既有 `PreservedConfig/`，不要用新版預設設定覆蓋。

每次修改 `Source/` 或 `Tool/` 後，在專案根目錄執行：

```powershell
python Tool/build_site.py
```

建置成功後，檢查 `Deployment/`，再將該目錄部署至 Cloudflare Pages Production。若使用 Git integration，Build command 留空、Build output directory 設為 `Deployment`、Root directory 設為專案根目錄。不要把 branch preview 部署當成正式發布。

建置時仍會驗證 `site.json` 所宣告的 Bootstrap 版本與本地 CSS／JS 檔案版本一致，以及官方 MIT LICENSE 存在。Production 發布後依 [`PHASE_5_5_RELEASE_GUIDE.md`](PHASE_5_5_RELEASE_GUIDE.md) 完成 HTTP、瀏覽器、Search Console 與監測驗收。廣告及贊助在獲得另行授權前維持關閉。

## 結構化資料與 Sitemap

- 首頁會輸出 Schema.org `WebSite` JSON-LD。
- 主題、About 與文章頁會輸出 `BreadcrumbList` JSON-LD；文章頁另外輸出 `Article` JSON-LD。
- JSON-LD 由 JSON 序列化器產生，並處理可能提前結束 `script` 標籤的字元。結構化資料只使用頁面實際呈現的標題、摘要、語系及其他可見內容；Article 不輸出文章發布／更新日期，也不虛構作者或圖片。
- `sitemap.xml` 在原型／noindex 模式仍會產生有效的 XML，但不列入任何網址。
- 正式索引模式使用 `https://why-homes-behave.pages.dev` 作為網址主機，將所有已輸出且允許索引的雙語頁面放入 Sitemap。404 及明確設定為 `noindex` 的文章不會列入；文章不設 Draft／Review／Published 發布狀態，存在且通過驗證的雙語文章一律輸出到前端。hreflang 寫在各頁 HTML `<head>`，Sitemap 不重複提供。
- 每個 Sitemap 網址都有 `<lastmod>` 與 `<changefreq>`。建置器比對各頁的標題、摘要、主要內容文字與連結、JSON-LD，只有新頁面或這些內容改變的頁面才更新為建置當天日期；頁首、頁尾、樣式變動不算。紀錄存在 `PreservedConfig/sitemap_state.json`，請保留並一起備份；刪除後下次建置會全部寫成當天。`changefreq` 由 `site.json` 的 `sitemap_changefreq` 設定（預設 `weekly`），Google 會忽略它。

## Cloudflare Pages 輸出

建置器會產生以下平台檔案：

- `robots.txt`：正式索引模式使用 `Allow: /` 並宣告 `https://why-homes-behave.pages.dev/sitemap.xml`；原型／noindex 模式也允許爬蟲讀取頁面，以便爬蟲看見 noindex 指令。
- `sitemap.xml`：正式索引模式使用正式 Production host 產生可索引頁面清單；原型／noindex 模式產生有效空 XML。
- `_headers`：設定 HSTS、nosniff、Referrer-Policy、X-Frame-Options、Permissions-Policy、Content Security Policy 及其他安全標頭；`/assets/*` 使用一日快取。主專案 `https://why-homes-behave.pages.dev/*` 不套用 noindex；只有 Cloudflare branch／preview host `https://:version.:project.pages.dev/*` 套用 `X-Robots-Tag: noindex, nofollow`。
- `_redirects`：目前不需要自訂導向，因此只保留說明註解，避免新增多餘或互相衝突的規則。
- `assets/vendor/bootstrap/LICENSE.txt`：隨部署資產一併公開 Bootstrap MIT 授權聲明。
- `404.html` 與 `zh-tw/404.html`：分別提供英文與繁體中文錯誤頁。Cloudflare Pages 會依路徑尋找最近的 `404.html`；404 的動態 `<base>` 使用 `../` 等相對路徑，不得注入絕對 URL。

Ko-fi 日後只有在使用者自行將 `support.json` 的 `visible` 改為 `true` 後才會輸出。建置器會依照各語系實際產生的 Ko-fi 初始化程式計算 SHA-256，並在 Cloudflare `_headers` 為繁體中文路徑套用對應的 CSP；不以 `script-src 'unsafe-inline'` 放寬內嵌 JavaScript 限制。Ko-fi 原始 Widget Script URL、按鈕色碼與初始化程式結構維持固定。

## 建置與部署安全

建置器會先建立完整暫存版本，再檢查雙語 HTML、頁面標題與摘要、語系標籤、JSON-LD、所有 HTML `href` 是否相對、Sitemap、站內連結、頁內錨點、資產路徑及 Deployment 允許的檔案清單。另會拒絕重複 JSON 欄位、重複導覽 ID／Slug、未被導覽引用的頁面資料、重複 HTML `id`、HTML 註解、未完成模板標記及常見內部備註／佔位文字。全部檢查通過後，才會以新版本取代 `Deployment/`。

若驗證失敗，舊版 `Deployment/` 會保持不變。請勿手動修改 `Deployment/`；應修改 `Source/` 後重新建置。建置訊息只顯示在終端機，不會產生報告檔，也不會建立 `Tool/Reports/`。必要的設定、內容與輸出驗證已整合在正常建置流程中；依使用者要求，`Tool/` 不存放 `test_*.py` 或其他獨立測試腳本，後續也不得新增同類檔案。

目前專案設定為 `production-index`，正式 `base_url` 為 `https://why-homes-behave.pages.dev`。導覽與資產連結使用相對路徑；`base_url` 用於 `robots.txt`、XML Sitemap 與 SEO 中繼資料；主專案 `why-homes-behave.pages.dev` 必須可索引。Cloudflare branch／preview host 才套用 `X-Robots-Tag: noindex, nofollow`，不得把 branch／preview host 寫入 `base_url`。Ko-fi Widget、贊助文案及加密貨幣地址仍完全隱藏。

每次撰寫、翻譯、重寫或實質編修文章，都必須重新查證受影響的事實並附上來源。每個 Claim 必須對應來源；每筆來源必須出現在至少一個正文附近的 source_note，並列於文章底部 References。正文註記、Claim 支持來源及 References 標題前的 `[n]` 共用 `sources[]` 的唯一編號順序；數字連結直接跳至同頁對應來源錨點。修改時更新實際查閱日期，不可只依賴搜尋摘要或 AI 記憶。詳細規則見 `Source/templates/ARTICLE_SPEC.md`。

## Phase 5.2–5.4 安全、可及性與 AdSense 預檢

- `_headers` 目前包含 `Strict-Transport-Security: max-age=31536000`，但刻意不加 `includeSubDomains` 或 `preload`；正式網域與所有子網域的 HTTPS 狀態須於 Phase 5.5 確認後再決定是否擴大範圍。
- CSP 以本站本地 CSS／JS 為主，禁止 inline style 屬性及 inline JavaScript 事件處理器；英中 404 頁均保留動態 `<base>` 輔助程式，其 `href` 只能由 `../` 等相對路徑組成，不得使用正式網址或根目錄路徑。
- 主專案 `why-homes-behave.pages.dev` 是正式 Production host，不得標記 `noindex`；只有 branch／preview `pages.dev` host 維持 `noindex, nofollow`。`/assets/*` 使用一日快取；修改客製 CSS 時應提升 `ASSET_REV`。
- 文字次要色已提高對比，鍵盤焦點使用較深品牌色外框及白色輔助外環。正式上線前仍須以實際瀏覽器檢查鍵盤操作、行動裝置版面與視覺呈現。
- Core Web Vitals 尚無正式網站欄位數據；正式部署後應分別查看手機及桌機第 75 百分位的 LCP、INP、CLS。
- AdSense 載入碼由 `PreservedConfig/site.json` 的 `ads_enabled` 控制；啟用時，Builder 會把 Google 提供的非同步 AdSense loader 注入每個輸出 HTML 的 `<head>`，並依 `adsense_publisher_id` 產生根目錄 `Deployment/ads.txt`。不可只手動修改 `Deployment/`，否則重建會覆蓋輸出。
- 目前網站持有人已明確啟用 AdSense loader，Publisher ID 為 `ca-pub-3528724557337358`。這只代表載入碼與 ads.txt 已接入，不代表 AdSense 已核准，也不保證廣告已開始投放。Ko-fi 仍保持隱藏。
- Google Publisher Policies 對使用 Google 廣告服務的隱私揭露仍適用，應在實際投放前完成 Cookie、Web beacon、IP 位址及第三方資料使用等揭露。現有靜態 CSP 只允許指定的 AdSense loader 網域；Google 官方對完整 AdSense CSP 整合建議使用每次回應產生的 nonce，靜態 Cloudflare Pages 目前尚未實作此機制，故不能宣稱此 CSP 已完整支援所有廣告請求。

## 文章前端預覽與審閱

文章不設 `draft`、`review`、`published` 等發布狀態。只要文章 JSON 有內容且通過必要欄位、來源註記與安全驗證，就會輸出對應語系的前端頁面。修改文章後重新執行建置器，即可在 `Deployment/` 預覽最新版本。

空檔不會中斷建置。`articles/` 裡的空檔案（沒有內容的 JSON）會被略過，並在終端機印出警告。只有一種語言的文章仍會輸出，方便本機測試與除錯；這種頁面會標成 `noindex`，不進入 Sitemap，語言切換會回到該語言的首頁，而不是連到不存在的譯文。兩種語言都存在時，Slug、結構、Claim／Source 對應仍必須一致，不一致會停止建置。相關文章若指向尚未存在的 slug，只會略過該連結並警告，不會停住。

文章頁不記錄或顯示文章發布日期、更新日期，Article JSON-LD 也不輸出 `datePublished`／`dateModified`。References 中來源文件自己的發布日期及查閱日期仍會保留，作為來源書目資訊。文章的 `robots` 欄位只控制搜尋索引，不會隱藏文章或阻止前端輸出；未設定時，完整雙語文章沿用全站 `production-index`，缺另一語的空檔文章則維持 `noindex`。


## Google Search Console 上線前設定

正式網址固定為 `https://why-homes-behave.pages.dev`，不需要另購網域或 DNS 驗證。部署後在 [Google Search Console](https://search.google.com/search-console/) 新增 URL-prefix property `https://why-homes-behave.pages.dev/`，依帳戶提供的選項使用 HTML 檔案上傳或 HTML meta tag 驗證；不可自行編造驗證 token。驗證後提交 `https://why-homes-behave.pages.dev/sitemap.xml`，再用 [URL Inspection](https://support.google.com/webmasters/answer/9012289) 檢查代表性英文及繁體中文頁面。Sitemap 提交方式與限制見 [Google Sitemap 說明](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)。Sitemap 提交不保證收錄；實際收錄以 Search Console 的索引報告為準。

本專案依使用者要求不顯示文章發布／更新日期，因此 Article JSON-LD 不輸出 `datePublished` 或 `dateModified`。Google 將這兩項列為建議欄位而非本專案的必要欄位；即使未提供，Google 仍可能依頁面其他訊號自行推估日期。


## 設定資料保護

`PreservedConfig/` 是使用者設定的長期保留位置。更新網站版本時，可以替換 `Source/` 與 `Tool/`，但必須保留既有 `PreservedConfig/`；新版本如新增設定欄位，應逐項合併，不可整份覆蓋現有設定。建置器會在缺少 `PreservedConfig/` 時停止，不會退回讀取舊的 `Source/config/`。
