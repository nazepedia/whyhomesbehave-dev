# PreservedConfig — 長期保留設定

此資料夾與 `Source/` 位於專案根目錄同一層。網站建置器只從此資料夾讀取網站設定；`Source/config/` 已不再是有效設定來源。

## 內容

- `site.json`：品牌、正式網域、部署狀態、框架版本、AdSense 載入開關及 Publisher ID。
- `locales.json`：啟用語系與語系路徑。
- `navigation.json`：各語系主題與 About 導覽。
- `support.json`：Ko-fi 顯示開關、Widget ID／雙語文案及選填公開錢包地址。
- `SUPPORT_SPEC.md`：贊助設定欄位及安全規格。

## 更新版本時的保護規則

1. 更新網站版本時，可以替換 `Source/`、`Tool/` 及其他程式／內容資料夾。
2. **保留目前的 `PreservedConfig/`，不要用新版資料夾整個覆蓋。** 建議更新前先備份此資料夾。
3. 若新版增加設定檔或必要欄位，先比較新版預設設定，再將缺少欄位合併到現有檔案；不要整份換成預設檔。
4. 正式站 `base_url`、啟用語系、導覽設定與贊助選擇等既有值應予保留。本專案正式網址為 `https://why-homes-behave.pages.dev`；主專案的 `<project>.pages.dev` 可作為正式索引主機，只有 Cloudflare 分支／預覽主機（例如 `<branch>.<project>.pages.dev` 或 `<hash>.<project>.pages.dev`）必須排除索引。
5. 此資料夾不會被複製到 `Deployment/`，不會公開給網站訪客。

若此資料夾遺失，建置器會停止並顯示錯誤，不會自動以 `Source/` 中的舊設定代替。

## AdSense 設定

`site.json` 的 `ads_enabled` 控制是否在每個正式輸出 HTML 的 `<head>` 加入 AdSense 載入碼；`adsense_publisher_id` 是唯一的 Publisher ID 來源。啟用時，建置器會同步產生 `Deployment/ads.txt`，因此不要只手動修改 `Deployment/`，也不要在重建後再手動補檔。

## Google Analytics 設定

`analytics.json` 是唯一要填的追蹤設定。把 GA4 評估 ID 貼到 `measurement_id`（`G-` 開頭），或把 GTM 容器 ID 貼到 `container_id`（`GTM-` 開頭）。留空就不會輸出追蹤碼。兩欄都填時只使用 `measurement_id`。不要改 `Tool/build_site.py` 或其他範本。改完後重新執行建置器。

