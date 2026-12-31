# Phase 5.5–5.8 正式上線操作手冊

本專案使用 Cloudflare Pages 提供的主專案網址作為正式網站，不購買自訂網域。

<https://why-homes-behave.pages.dev>

**重要區分：** `why-homes-behave.pages.dev` 是正式 Production host，允許搜尋引擎索引；Cloudflare 自動產生的 branch／preview host（例如 `development.why-homes-behave.pages.dev` 或 `<hash>.why-homes-behave.pages.dev`）不是正式網站，必須保持 `noindex`。

## 目前狀態

- Phase 5.1–5.4：雙語內容、SEO 產生器、資安標頭及靜態內容檢查已完成。
- Phase 5.5：正式 Production host 已由網站持有人確認為 `https://why-homes-behave.pages.dev`；不需要自訂網域、DNS 或購買網域。v3.11 起，HTML 的所有 `href` 永遠只使用相對路徑；此規則同時適用於本機預覽及 Production。
- Phase 5.6：本次原始碼／HTML／連結／Sitemap／Cloudflare headers 靜態驗證可由建置器完成；真實 Production HTTP、瀏覽器、鍵盤、Lighthouse 與 Core Web Vitals 仍需在公開網站上實測，不以靜態檢查冒充。
- Phase 5.7：網站持有人已明確啟用 AdSense loader；`ads_enabled=true`，Publisher ID 由 `site.json` 管理，Builder 會產生每頁載入碼與根目錄 `ads.txt`。這不代表 AdSense 已核准或廣告已開始投放；Ko-fi 仍隱藏。
- Phase 5.8：Search Console 與真實 Core Web Vitals 資料須從正式網站及帳戶取得；未取得資料前不得填入推估值。

## 1. 正式網址與網站設定

`PreservedConfig/site.json` 應保持以下設定：

```json
"base_url": "https://why-homes-behave.pages.dev",
"deployment_status": "production-index"
```

`base_url` 必須只包含 HTTPS origin，不可加入頁面路徑、query、fragment 或帳密。建置器允許主專案 `<project>.pages.dev` 作為正式站網址，但拒絕 branch／preview host，例如 `<branch>.<project>.pages.dev` 或 `<hash>.<project>.pages.dev`，以免預覽網址被錯誤寫入 crawler-only Sitemap。

不要把 `deployment_status` 改成 `prototype-noindex` 來部署正式網站；該模式會對整個輸出套用 `noindex, nofollow`。

## 2. Cloudflare Pages Production 部署

本專案不需要 **Custom domains** 設定。Cloudflare Pages 的主專案網址 `why-homes-behave.pages.dev` 即為正式網址；Production branch 的部署更新此網址。Cloudflare 的 branch／preview deployment 使用不同子網域，不應當作正式發布。

若使用 Git integration，設定如下：

| 設定 | 值 |
|---|---|
| Framework preset | None／Other（依 Dashboard 目前選項） |
| Build command | 留空 |
| Build output directory | `Deployment` |
| Root directory | 專案根目錄 |
| Production branch | Cloudflare Pages 專案目前指定的正式分支 |

每次修改 `Source/` 或 `Tool/` 後，在專案根目錄執行：

```powershell
python Tool/build_site.py
```

建置成功後，檢查 `Deployment/`，再 commit 並 push 到 Cloudflare Pages 設定的 Production branch。不要把 feature branch、development branch 或 Preview deployment 當作正式發布。若使用 Direct Upload，則把 `Deployment/` 內容上傳至 Pages Production deployment。

## 3. 前端連結與 SEO 輸出規則（v3.11 永久規範）

**不得把 `base_url` 用於前端連結。** 此規則是企劃書最高優先級要求，不可因 Production、SEO、社群分享或其他需求而例外。

Production 的前端連結格式與本機預覽完全相同，**不得因為 Production 已上線而改用絕對網址**：

- 所有 HTML `href`（包含 `<a>`、`<link>`、語系切換、麵包屑、來源編號錨點、CSS、JS、favicon 等）一律使用相對路徑。
- 禁止 `https://`、`http://`、`//host/path`、`/path`、反斜線路徑及任何正式 host 字串出現在 HTML `href`。
- HTML 的canonical、hreflang（en-US、zh-TW、x-default）、`og:url` 與 JSON-LD 網址使用完整絕對 HTTPS URL；僅可索引且雙語成對的頁面輸出。
- References 的外部來源標題只顯示書目文字，不建立外部超連結；原始 URL 保存在文章 JSON 以供編輯及查證。
- Sitemap 僅包含可索引的正式 HTTPS 網址，不含 404、noindex 文章或 branch preview host；雙語 alternate 寫在 HTML head。
- `robots.txt` 使用 `Allow: /` 並宣告 `https://why-homes-behave.pages.dev/sitemap.xml`。此 Sitemap URL 是爬蟲協定資料，不是前端 HTML 連結。
- 404 頁仍為 `noindex, nofollow`，其動態 `<base>` 也只能使用 `../` 等相對路徑。

Cloudflare `_headers` 不可對 `https://why-homes-behave.pages.dev/*` 加入 `X-Robots-Tag: noindex`。只對 `https://:version.:project.pages.dev/*` 的 branch／preview host 加上 `X-Robots-Tag: noindex, nofollow`。Cloudflare 官方文件也說明 Pages Preview Deployments 預設會帶有 `X-Robots-Tag: noindex`；仍應在實際 Preview 回應確認。

## 4. Production HTTP 驗收（Phase 5.6）

在 PowerShell 執行：

```powershell
curl.exe -I https://why-homes-behave.pages.dev/
curl.exe -I https://why-homes-behave.pages.dev/zh-tw/
curl.exe -I https://why-homes-behave.pages.dev/articles/why-is-my-house-so-humid/
curl.exe -I https://why-homes-behave.pages.dev/missing-page-check/
curl.exe https://why-homes-behave.pages.dev/robots.txt
curl.exe https://why-homes-behave.pages.dev/sitemap.xml
```

至少確認：

- Production 首頁、繁中首頁及文章頁回應 200；不存在路徑回應 404 並顯示正確語系錯誤頁。
- 正常 Production 頁面不含 HTML `noindex`，HTTP 回應也不含 `X-Robots-Tag: noindex`。
- `robots.txt` 可抓取網站並宣告正式 Sitemap；Sitemap XML 可解析，且所有 `<loc>` 均使用 `https://why-homes-behave.pages.dev/`。
- `_headers` 安全標頭包含 HSTS、`X-Content-Type-Options: nosniff`、Referrer-Policy、X-Frame-Options、Permissions-Policy 與預期 CSP。
- CSP 不阻擋本站本地 CSS／JS；Ko-fi 與廣告仍隱藏，不應出現不必要的第三方 Script。
- 以 Cloudflare Dashboard 找到任一 Preview deployment URL，執行 `curl.exe -I https://<PREVIEW_HOST>/`，確認其有 `X-Robots-Tag: noindex`。不要只根據 `_headers` 推定 Cloudflare 託管層的最終回應。

**注意：** HSTS 目前只有 `max-age=31536000`，未包含 `includeSubDomains` 或 `preload`；不要自行擴大 HSTS 範圍。

## 5. 瀏覽器／響應式／鍵盤驗收

在正式網站桌機與手機 viewport 檢查：

- `/` 英文首頁
- `/zh-tw/` 繁體中文首頁
- `/moisture-humidity/`、`/zh-tw/moisture-humidity/`
- `/articles/why-is-my-house-so-humid/`、`/zh-tw/articles/why-is-my-house-so-humid/`
- `/about/`、`/zh-tw/about/`
- 不存在的網址及雙語 404

檢查 Navbar 折疊／展開、語系切換、文章內部連結、頁內目錄錨點；確認同一組相對連結在本機 `file://`／本機伺服器及 Production host 均可正常運作；檢查鍵盤 Tab 順序、focus-visible 樣式、跳至主要內容、文字縮放，以及 320px／375px／390px／768px／1440px viewport。任何橫向捲動、文字重疊、被遮擋的焦點或無法操作的控制都應修正後重建。

Lighthouse 的 Performance、Accessibility、Best Practices 與 SEO 分數必須由真實瀏覽器實測，不在文件中填寫推估分數。Core Web Vitals 按手機／桌機分組觀察第 75 百分位現場資料：LCP ≤ 2.5 秒、INP ≤ 200 毫秒、CLS ≤ 0.1。

## 6. Google Search Console

由於正式網站使用 `pages.dev` 子網域，而網站持有人不管理 `pages.dev` 根網域的 DNS，因此不要把 Google Search Console 的 Domain property DNS 驗證當成必要步驟。應新增 URL-prefix property：

`https://why-homes-behave.pages.dev/`

依 Search Console 當下提供的驗證選項，使用 HTML 檔案上傳或 HTML meta tag 等 URL-prefix 可用方式完成驗證。驗證 token 必須由網站持有人自己的 Search Console 帳戶產生；不要自行編造 token 或把其他網站的驗證檔複製過來。完成驗證並部署後，提交：

`https://why-homes-behave.pages.dev/sitemap.xml`

再使用 URL Inspection 檢查英文及繁體中文首頁、主題頁及代表性文章。Sitemap 只是協助 Google 發現網址，不保證收錄或排名。

官方說明：
- Cloudflare Pages Preview Deployments：<https://developers.cloudflare.com/pages/configuration/preview-deployments/>
- Cloudflare Pages Headers：<https://developers.cloudflare.com/pages/configuration/headers/>
- Google Sitemap 說明：<https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview>
- Google 提交 Sitemap：<https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap>
- Google Search Console：<https://search.google.com/search-console/>

## 7. AdSense 門檻（Phase 5.7）

目前設定：

- `PreservedConfig/site.json` 的 `ads_enabled=true`，`adsense_publisher_id=ca-pub-3528724557337358`。
- 每一個產生的 HTML 頁面都在 `<head>` 載入 AdSense 非同步程式碼；Builder 依同一 Publisher ID 產生根目錄 `ads.txt`。
- `PreservedConfig/support.json` 的 `visible=false`，Ko-fi 及加密貨幣贊助仍完全隱藏。
- 目前只完成 AdSense loader／ads.txt 接入，不表示帳戶已核准、廣告已投放或政策條件已全部完成。

Google Publisher Policies 對使用 Google 廣告服務的隱私揭露仍適用，發布者須說明 Cookie、Web beacon、IP 位址及第三方資料使用。實際投放前仍須完成適當的隱私揭露及適用的同意管理。現有 Cloudflare 靜態 CSP 只允許指定的 AdSense loader 網域；Google 官方完整 CSP 指引採用每次回應的 nonce，而本專案目前沒有動態 nonce 機制，因此不得把目前 CSP 描述為完整支援所有 AdSense 廣告請求。

官方說明：<https://support.google.com/publisherpolicies/answer/10502938>

## 8. 上線後監測（Phase 5.8）

- 每月：查看 Search Console 的索引、Sitemap 錯誤、主要查詢與頁面表現。
- 每月：檢查 Cloudflare Pages Production 最近部署是否成功，抽查首頁、文章與 404。
- 每季：抽查數篇重點文章的來源連結是否仍可開啟、內容是否有標準或機構文件更新。
- 按 Search Console 提供的現場數據觀察手機／桌機 Core Web Vitals；沒有足夠資料時，明確標示資料不足，不臆造分數。
- 在實際投放前，完成使用者核准的隱私揭露及適用 CMP；Ko-fi 仍須另行明確授權。

## 永久排除項目

不得建立、恢復或推薦下列頁面／區塊：Editorial Standards、Methodology、Sources。文章內各自的 References／來源註記仍是內容的一部分，不等同於獨立 Sources 專頁。也不得自行建立獨立 Disclaimer 或 Privacy 頁；除非網站持有人日後明確改變決定。
