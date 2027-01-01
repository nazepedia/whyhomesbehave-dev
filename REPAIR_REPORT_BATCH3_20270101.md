# 第三批 zh-TW 文章 Schema 修復報告

- Repository: `nazepedia/whyhomesbehave-dev`
- 修復分支: `ai/schema-repair-20270101-batch3`
- 基準分支: `master`
- 修復基準 commit: `47886fee7490d6833e4af386dc39a7f1357a25960520320d4c27c9c8ac83873b`
- 掃描／查閱日期: `2027-01-01`
- 修復範圍: 本批指令檔列出的 30 篇 `zh-TW` 文章
- 結果: 30/30 完成文章層級結構修復；0 篇 unresolved

## 修復原則

依 `Tool/GITHUB_SCHEMA_REPAIR_PROMPT.md`、`Source/templates/ARTICLE_SPEC.md` 與 `Tool/build_site.py` 的必要資料規則修復。保留既有 `content_id`、`slug`、`translation_of`、`claim_id`、`source_id` 與有效 Claim／Source 對應；僅針對必要欄位及直接相關欄位作修補。未重建任何空白英文文章。

## 共通修復項目

- 補齊缺失的 `sources[].publisher`、`source_type`、`supports`、`limitations`；將不正確或過度寬泛的來源連結改為可辨識的原始出版者／機構文件頁。
- 將每筆來源 `accessed_at` 更新為 `2027-01-01`。無法從來源本身查證精確發布日者，`published_at` 留空字串；不以查閱日期代填發布日期。
- 補齊缺失的 `claims[].text`（僅限原欄位缺漏而原文存於舊欄位的情況）、`risk_level`、`supports` 與 `limitations`；把證據支持範圍與限制改成繁體中文，並避免把一般原理描述成個案測量結果。
- 補齊既有 `source_note` 的繁體中文文字、缺失的 `callout.title`，以及將 `list.style` 正規化為 `unordered`／`ordered`。
- 修正不符合規格的表格欄位：為缺少 caption 的表格補上 caption；將誤用的 `columns` 欄位轉成標準 `headers`。
- 對重複的 Claim source ID 依正式驗證器規則去重：`why-can-an-unvented-bathroom-stay-humid-longer.json` 的 C04 重複引用同一個 source ID，保留該來源與其對應，只移除重複的第二筆引用。正式驗證器的 `require_id_list` 不接受重複識別碼。

## 每篇文章修復摘要與修復前 GitHub blob SHA

| 文章檔案 | 修復前 master blob SHA | 主要修復欄位 |
|---|---|---|
| `why-can-a-new-window-still-show-condensation.json` | `947af9f8f91ea80665cc69e4be694ac7cab2abaed277f12f3db97f53352d4c09` | Claim 證據欄位與缺漏風險標記；來源發布日期／查閱日期；NFRC 來源回復至 NFRC 原始認證頁。 |
| `why-can-a-room-with-many-windows-feel-colder.json` | `d8e7389f3d6d7fb87ff9b8e1f740f7fa1955adfdffda85b176267f49e0b83394` | 來源類型、Claim 證據說明、source_note、callout 標題及清單樣式；正規化 ASHRAE／DOE 出版者名稱。 |
| `why-can-a-skylight-collect-more-condensation.json` | `573c0a1aa9bf0f7f7d2d5c7399d8357ea0bd5bbeb56d6abe101eab1a9418b897` | Claim 風險與證據說明、來源日期／查閱日期、正文來源註記及機構來源標示。 |
| `why-can-an-unvented-bathroom-stay-humid-longer.json` | `93baa8247dbccfcae7a585377882c8e6fa93f65e44c3f7a7813cdea9afc3402f` | Claim 證據欄位、來源類型、source_note、callout 標題及清單樣式；移除 C04 重複 source ID。 |
| `how-does-indoor-air-temperature-affect-window-condensation.json` | `9bf7724e9a8cfc26f73b00ca5bb672bdd20061947518765952230c74bd52314a` | 舊版 Claim statement 轉入必要的 text 欄位，補風險及證據說明；改用 ASHRAE Psychrometrics 與 University of Minnesota Extension 專題來源。 |
| `what-is-the-difference-between-conduction-convection-and-radiation-in-a-house.json` | `3ee8762ad0c2bc95f1fcd7ed65444098360696c54a95de39dd979b012cee272b` | Claim 主張及證據欄位；補來源出版者／類型；修正 ORNL 與台灣建築研究所的原始研究連結。 |
| `what-is-the-role-of-a-fresh-air-intake-in-a-house.json` | `7ea6efd63610c43a12bad182a79b665cc46432221bef188b982d653d7604d46a` | 來源類型、Claim 證據限制、source_note、callout 標題及清單樣式。 |
| `what-is-thermal-mass-and-how-does-it-affect-a-house.json` | `f0c25752539b807e789b8ce33aa6456b5bf5764737091aa00a47df697653df56` | Claim 主張及證據欄位、來源出版者；將 ORNL 研究及 ABRI 屋頂熱質量研究改為原始機構頁面。 |
| `how-does-a-dehumidifier-affect-window-condensation.json` | `b48a7f05ac041beac6406515adcddc72d9b0aeb5ad6ab82170285d4578f83cac` | 來源類型、Claim 證據說明、source_note 及 callout 標題。 |
| `how-does-a-heat-recovery-ventilator-affect-condensation.json` | `d4243edc2669df9675b4044ce153fcc6b70a1235773d52864836dac2c537c8b8` | 來源類型、Claim 證據說明、source_note 及 callout 標題。 |
| `how-does-a-thermal-camera-reveal-heat-loss.json` | `e5d6f3eb84e3c44a86bcc12c8364ec1cca1a67c28d644f06f0507c222df72345` | 來源類型、Claim 證據說明、source_note、callout 標題及清單樣式。 |
| `how-does-exterior-insulation-change-interior-condensation-risk.json` | `9efe8c7a19517154f758062547bb18f1980d4542528573087bbd6e057e57644e` | 來源類型與機構名稱、Claim 證據限制、source_note 及 callout 標題。 |
| `how-does-solar-gain-through-windows-affect-room-temperature.json` | `5693ef39bf4ec38d21a1150d755e2b9681d6ff71d9ed8b8737e07312cc26e066` | Claim 證據欄位、來源出版者及日期；NFRC 來源改回 NFRC 認證頁；正規化清單樣式。 |
| `what-is-interstitial-condensation-in-a-wall.json` | `8cc9cf5d98df011e5bdbb6784922b3fdb992c5873d1296ee3c42ee021381326e` | 來源類型、Claim 證據說明、source_note、callout 標題及 ASHRAE 出版者標示。 |
| `what-is-the-difference-between-a-vented-and-unvented-attic.json` | `00b0ec1e734b93e87448af65562b72c34f2becaab9e1c3b486935ec6603bc915` | Claim 證據欄位、來源出版者、清單樣式及來源註記；明確標示屋頂熱濕控制來源。 |
| `what-role-does-air-movement-play-in-reducing-condensation.json` | `2818ee597b1d4c78591152cc68f73f52a95dd471c8035d172df19692946cef0f` | 來源類型、Claim 證據欄位、source_note 及 callout 標題。 |
| `why-can-a-basement-with-carpet-feel-damper.json` | `a58646885f4325c0080b277c0e6c7024c2f0f1a44bbf5b4ec4716b1c29f50012` | 來源類型、Claim 證據欄位、source_note、callout 標題及清單樣式。 |
| `why-can-a-cold-pipe-in-a-wall-cause-hidden-moisture.json` | `c2569a1df02b83ebf60aaa5065e8a51087adf8b3c2e74ea3bcd702b75ed93edd` | 來源類型、Claim 證據欄位、source_note 及 callout 標題；更新 DOE／PNNL 來源出版者標示。 |
| `why-can-a-crawl-space-with-a-vapor-barrier-still-be-damp.json` | `99b25af14668217ae671595fb20f79413c7ce2971eaa4af4159f51f1816e5136` | 來源類型、Claim 證據欄位、source_note、callout 標題及清單樣式。 |
| `why-can-a-house-with-a-wood-stove-have-uneven-heating.json` | `223d03ee254f116690d495d28b837a3ac38b6a206c658d423532bc67255b0d3c` | 來源類型、Claim 證據欄位、source_note、callout 標題及清單樣式；確認木柴暖爐指南原始出版者為 CMHC。 |
| `why-can-a-house-with-good-insulation-still-feel-cold.json` | `83cc8ed8e35c4de5fd02c319d7621856158d0d421839f01f97a9cc51e9c037a1` | Claim 證據欄位、來源出版者、清單樣式；將 ASHRAE Standard 55 指向官方標準頁。 |
| `why-can-a-leaky-roof-and-attic-moisture-be-confused.json` | `1d8cd4857c527a7ad0f948e3a3e2f8a983284a18a209f3885d4ebd81dbcb7f2d` | 來源類型、Claim 證據欄位、source_note、callout 標題及清單樣式。 |
| `why-can-a-new-construction-house-have-more-window-condensation.json` | `3aeee224081724ca3d0b6b4a14b88b924b7eb8f8d38f2fc75d326b78c0873e45` | 來源類型、Claim 證據欄位、source_note 及 callout 標題；校正 PNNL 來源出版者。 |
| `why-can-a-window-sill-collect-water-from-condensation.json` | `5589c7f040ebdb0010d45bbf4854b3589dcb143791fb5b9337771ac69c2f80ba` | 來源類型、Claim 證據欄位、source_note 及 callout 標題。 |
| `why-can-an-upstairs-bedroom-be-hotter-at-night.json` | `6376fceee4b3dc1bc0cb6bc48741fc78171a6aa417b4685bb13abe3b2bb892d8` | Claim 風險與證據欄位、來源出版者、清單樣式；補齊來源註記與熱傳章節標題。 |
| `why-can-laundry-in-a-closed-room-raise-humidity-quickly.json` | `4b3e2c5958889b22d4a1a0b9871ea0c80d84836e131558692bbb393855655478` | 來源類型、Claim 證據欄位、source_note、callout 標題及清單樣式。 |
| `how-does-a-decentralized-ventilation-system-work.json` | `e6cea09e21b63386b12046447eba1449dd8d1fc473de0e457eb2cca4cdcf229a` | 來源類型、Claim 證據欄位、source_note、callout 標題與比較表 caption；標準化 ASHRAE 出版者標示。 |
| `how-does-a-whole-house-dehumidifier-differ-from-a-portable-one.json` | `681000868a7ddefd031afbaa0acf96b957adf39feb2d20819d48034f1da87edc` | 來源類型、Claim 證據欄位、source_note、callout 標題；將表格 `columns` 修正為 `headers` 並補上 caption。 |
| `how-does-wind-affect-heat-loss-from-a-house.json` | `5c14fe4bceca95bad43d9f0120a00c7aefe8f95dd9c325afeb06b7bf41416b34` | 來源出版者／類型、Claim 證據欄位與日期格式；補充風壓研究及氣密來源說明。 |
| `what-is-the-role-of-air-sealing-in-heat-control.json` | `eb7057e25a870194548eb77db080612cab699bcf0a21fa3ae8b699937bdd4107` | 來源出版者／類型、Claim 證據欄位、來源日期及可見 source_note。 |

## 驗證紀錄

### 已執行
- 從 GitHub 重新讀取並解析 30 篇修復後 JSON：30/30 可解析。
- 依 ARTICLE_SPEC 與 build_site.py 的必要規則，執行文章層級結構檢查：30/30 通過。
- 檢查必要頂層欄位、語系、slug／translation_of、topic_id、Claim／Source ID 唯一性及索引順序。
- 檢查來源 HTTPS URL、publisher、source_type、日期格式、查閱日期及繁體中文 supports／limitations。
- 檢查 Claim risk_level、text、supports、limitations、source_ids；確認來源 ID 都存在。
- 檢查所有 Source 至少被一個 Claim 使用，且至少出現在相關 source_note。
- 檢查 paragraph、heading、list、table、callout、source_note 結構；確認每篇至少有一個 H2，heading ID 不重複。
- 確認 30 篇英文配對檔在 master 上皆為空白檔；依指令不憑空重建，也未修改 en-US 檔案。

### 未執行
- 未執行整站 `Tool/build_site.py`；因此本報告只表示本批 30 篇通過文章層級檢查，不代表整站建置或部署成功。
- 未執行部署或 production smoke test。

## 未解決項目

- 文章層級 Schema／結構錯誤：0。
- 精確發布日期：無法由來源確認到日者保留空字串，這是依規格處理，不列為錯誤。
- 英文對照：30 篇 en-US 對照 JSON 皆為空白檔，保持原狀，未重建。
