#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""WhyHomesBehave GitHub article issue scanner and AI repair prompt generator.

在 VS Code 開啟本檔並按 F5。無命令列參數、無第三方套件。

本工具只掃描本機工作副本並產生：
- schema_repair_issue_list.json：所有有問題的 zh-TW JSON 文章及問題清單
- schema_repair_issue_list.txt：方便閱讀／複製的檔案列表
- GITHUB_SCHEMA_REPAIR_PROMPT.md：要求 AI 到指定 GitHub Repo 讀取、修復並交付 ZIP 或新分支的 Prompt
- schema_repair_report.json：繁體中文掃描報告

本工具不會修改本機文章、不會連線 GitHub，也不會自行推送任何資料。
AI 必須在具備該 GitHub Repo 存取權限的 AI 平台執行產生的 Prompt。
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


# ============================================================================
# 使用者設定
# ============================================================================

GITHUB_OWNER = "nazepedia"
GITHUB_REPO = "whyhomesbehave-dev"
GITHUB_REPO_URL = f"https://github.com/{GITHUB_OWNER}/{GITHUB_REPO}"

# 每次交給 AI 修復的文章上限。issue_list 仍會列出全部問題文章。
MAX_ARTICLES_PER_BATCH = 10

# AI 可選擇建立新分支並 push，或產生可下載 ZIP。
PREFER_GITHUB_BRANCH = True

# AI 若無法取得 GitHub 寫入權限，必須改為 ZIP；兩者都做不到時明確回報。
REQUIRE_VERIFIABLE_DELIVERY = True


# ============================================================================
# 路徑設定
# ============================================================================

TOOL_DIR = Path(__file__).resolve().parent
ROOT = TOOL_DIR.parent
ZH_DIR = ROOT / "Source" / "content" / "zh-tw" / "articles"
EN_DIR = ROOT / "Source" / "content" / "en-us" / "articles"
SPEC_PATH = ROOT / "Source" / "templates" / "ARTICLE_SPEC.md"
BUILDER_PATH = ROOT / "Tool" / "build_site.py"

ISSUE_JSON_PATH = TOOL_DIR / "schema_repair_issue_list.json"
ISSUE_TEXT_PATH = TOOL_DIR / "schema_repair_issue_list.txt"
PROMPT_PATH = TOOL_DIR / "GITHUB_SCHEMA_REPAIR_PROMPT.md"
REPORT_PATH = TOOL_DIR / "schema_repair_report.json"


# ============================================================================
# 基礎工具
# ============================================================================


def now_local() -> datetime:
    return datetime.now().astimezone()


def today_local() -> str:
    return now_local().date().isoformat()


def is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def contains_chinese(value: Any) -> bool:
    return isinstance(value, str) and bool(
        re.search(r"[\u3400-\u4dbf\u4e00-\u9fff]", value)
    )


def is_valid_date(value: Any) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def is_valid_https_url(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = urlparse(value.strip())
        return parsed.scheme.lower() == "https" and bool(parsed.netloc)
    except Exception:
        return False


def relpath(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def add_issue(
    issues: list[dict[str, Any]],
    *,
    code: str,
    field_path: str,
    message: str,
    severity: str = "error",
    item_id: str | None = None,
    index: int | None = None,
    current_value: Any = None,
    required_action: str | None = None,
) -> None:
    item: dict[str, Any] = {
        "code": code,
        "field_path": field_path,
        "severity": severity,
        "message": message,
    }
    if item_id is not None:
        item["id"] = item_id
    if index is not None:
        item["index"] = index
    if current_value is not None:
        item["current_value"] = current_value
    if required_action:
        item["required_action"] = required_action
    issues.append(item)


# ============================================================================
# 文章結構檢查
# ============================================================================


def get_claim_text(claim: dict[str, Any]) -> Any:
    return claim.get("text") if claim.get("text") is not None else claim.get("statement")


def check_string_field(
    issues: list[dict[str, Any]],
    obj: dict[str, Any],
    key: str,
    base: str,
    code_prefix: str,
    label: str,
    *,
    require_chinese: bool = False,
    item_id: str | None = None,
    index: int | None = None,
) -> None:
    value = obj.get(key)
    field_path = f"{base}.{key}"
    if not is_nonempty_string(value):
        add_issue(
            issues,
            code=f"{code_prefix}_MISSING",
            field_path=field_path,
            message=f"{label}缺漏或不是非空字串。",
            item_id=item_id,
            index=index,
            current_value=value,
            required_action=f"根據原始內容及來源補齊 {key}，不可虛構資訊。",
        )
    elif require_chinese and not contains_chinese(value):
        add_issue(
            issues,
            code=f"{code_prefix}_LANGUAGE",
            field_path=field_path,
            message=f"{label}應使用繁體中文。",
            item_id=item_id,
            index=index,
            current_value=value,
            required_action=f"在不改變原意的前提下改為自然的繁體中文。",
        )


def check_article(path: Path, raw: str, article: dict[str, Any]) -> dict[str, Any]:
    issues: list[dict[str, Any]] = []
    structural_errors: list[str] = []
    file_rel = relpath(path)
    english_path = EN_DIR / path.name
    english_article: dict[str, Any] | None = None
    if english_path.is_file():
        try:
            english_raw = english_path.read_text(encoding="utf-8-sig")
            if english_raw.strip():
                loaded = json.loads(english_raw)
                if isinstance(loaded, dict):
                    english_article = loaded
        except Exception:
            # 英文對照檔錯誤另列警告，不在此處自行修復英文文章。
            add_issue(
                issues,
                code="EN_COUNTERPART_UNREADABLE",
                field_path=f"en-us/{path.name}",
                severity="warning",
                message="英文對照文章存在，但無法解析；AI 應檢查是否能作為交叉參照。",
            )

    sources = article.get("sources")
    claims = article.get("claims")
    blocks = article.get("content_blocks")

    if not isinstance(sources, list):
        structural_errors.append("sources 欄位必須是陣列")
        sources = []
    if not isinstance(claims, list):
        structural_errors.append("claims 欄位必須是陣列")
        claims = []
    if not isinstance(blocks, list):
        structural_errors.append("content_blocks 欄位必須是陣列")
        blocks = []

    source_ids: set[str] = set()
    source_usage: dict[str, set[str]] = {}
    en_sources: dict[str, dict[str, Any]] = {}
    if english_article and isinstance(english_article.get("sources"), list):
        for en_source in english_article["sources"]:
            if isinstance(en_source, dict) and is_nonempty_string(en_source.get("source_id")):
                en_sources[str(en_source["source_id"])] = en_source

    # Sources
    for index, source in enumerate(sources):
        base = f"sources[{index}]"
        if not isinstance(source, dict):
            structural_errors.append(f"{base} 必須是 JSON 物件")
            continue

        source_id = source.get("source_id")
        if not is_nonempty_string(source_id):
            add_issue(
                issues,
                code="SOURCE_ID_MISSING",
                field_path=f"{base}.source_id",
                message="來源缺少 source_id，無法安全維持既有引用關係。",
                index=index,
                required_action="檢查英文對照文章及文章內引用；不得自行創造 ID 或改動引用關係。",
            )
        else:
            source_id = str(source_id)
            if source_id in source_ids:
                add_issue(
                    issues,
                    code="SOURCE_ID_DUPLICATE",
                    field_path=f"{base}.source_id",
                    message=f"source_id 重複：{source_id}",
                    item_id=source_id,
                    index=index,
                    required_action="比對既有 claims 與 content_blocks 引用，安全修正重複 ID；不可破壞既有對應關係。",
                )
            source_ids.add(source_id)
            source_usage.setdefault(source_id, set())

        for field, label in [
            ("title", "來源標題"),
            ("publisher", "來源出版者"),
            ("source_type", "來源類型"),
            ("url", "來源網址"),
        ]:
            if field == "url":
                value = source.get(field)
                if not is_valid_https_url(value):
                    add_issue(
                        issues,
                        code="SOURCE_URL_INVALID",
                        field_path=f"{base}.url",
                        message="來源網址缺漏或不是有效 HTTPS 網址。",
                        item_id=source_id if isinstance(source_id, str) else None,
                        index=index,
                        current_value=value,
                        required_action="到原始來源查證可用的 HTTPS URL；不可猜測或只使用網域首頁替代文件頁面。",
                    )
            else:
                check_string_field(
                    issues, source, field, base, f"SOURCE_{field.upper()}", label,
                    item_id=source_id if isinstance(source_id, str) else None,
                    index=index,
                )

        for field, label in [("supports", "來源支持說明"), ("limitations", "來源限制說明")]:
            check_string_field(
                issues, source, field, base, f"SOURCE_{field.upper()}", label,
                require_chinese=True,
                item_id=source_id if isinstance(source_id, str) else None,
                index=index,
            )

        published_at = source.get("published_at")
        # 空字串是可接受的「查無可核實日期」；null 或不合法日期須交 AI 查證。
        if published_at is None or (published_at != "" and not is_valid_date(published_at)):
            add_issue(
                issues,
                code="SOURCE_PUBLISHED_AT_INVALID",
                field_path=f"{base}.published_at",
                message="來源發布日期缺漏或格式不正確；若原始來源無法確認日期，應使用空字串。",
                item_id=source_id if isinstance(source_id, str) else None,
                index=index,
                current_value=published_at,
                required_action="查證來源本身的發布日期；只有確認後才填 YYYY-MM-DD，否則填空字串。不可將 accessed_at 當成 published_at。",
            )

        accessed_at = source.get("accessed_at")
        if not is_valid_date(accessed_at):
            add_issue(
                issues,
                code="SOURCE_ACCESSED_AT_INVALID",
                field_path=f"{base}.accessed_at",
                message="來源查閱日期缺漏或不是 YYYY-MM-DD。",
                item_id=source_id if isinstance(source_id, str) else None,
                index=index,
                current_value=accessed_at,
                required_action=f"設為本次掃描日期 {today_local()}（這是查閱日期，不是發布日期）。",
            )

        # 英文雙語對照：若同一 Source ID 有有效類型，要求 AI 檢視分類一致性。
        if isinstance(source_id, str) and source_id in en_sources:
            en_type = en_sources[source_id].get("source_type")
            zh_type = source.get("source_type")
            if is_nonempty_string(en_type) and is_nonempty_string(zh_type) and en_type != zh_type:
                add_issue(
                    issues,
                    code="SOURCE_TYPE_BILINGUAL_MISMATCH",
                    field_path=f"{base}.source_type",
                    severity="warning",
                    message=f"與英文對照文章的 source_type 不一致（英文：{en_type}；繁中：{zh_type}）。",
                    item_id=source_id,
                    index=index,
                    current_value=zh_type,
                    required_action="確認兩篇是否引用同一份來源；若相同，沿用英文文章已驗證的 source_type。",
                )

    # Claims
    claim_ids: set[str] = set()
    for index, claim in enumerate(claims):
        base = f"claims[{index}]"
        if not isinstance(claim, dict):
            structural_errors.append(f"{base} 必須是 JSON 物件")
            continue

        claim_id = claim.get("claim_id")
        if not is_nonempty_string(claim_id):
            add_issue(
                issues,
                code="CLAIM_ID_MISSING",
                field_path=f"{base}.claim_id",
                message="Claim 缺少 claim_id。",
                index=index,
                required_action="檢查英文對照文章及既有引用，不得任意更改 Claim ID。",
            )
        else:
            claim_id = str(claim_id)
            if claim_id in claim_ids:
                add_issue(
                    issues,
                    code="CLAIM_ID_DUPLICATE",
                    field_path=f"{base}.claim_id",
                    message=f"claim_id 重複：{claim_id}",
                    item_id=claim_id,
                    index=index,
                    required_action="確認既有引用關係後修正重複 ID，不得破壞原本的 claim_ids。",
                )
            claim_ids.add(claim_id)

        if not is_nonempty_string(get_claim_text(claim)):
            add_issue(
                issues,
                code="CLAIM_TEXT_MISSING",
                field_path=f"{base}.text",
                message="Claim 缺少 text 或 statement。",
                item_id=claim_id if isinstance(claim_id, str) else None,
                index=index,
                required_action="根據文章原有主張與來源資訊保守補齊，不得加入新主張。",
            )

        check_string_field(
            issues, claim, "risk_level", base, "CLAIM_RISK_LEVEL", "Claim risk_level",
            item_id=claim_id if isinstance(claim_id, str) else None, index=index,
        )
        for field, label in [("supports", "Claim 證據支持說明"), ("limitations", "Claim 證據限制說明")]:
            check_string_field(
                issues, claim, field, base, f"CLAIM_{field.upper()}", label,
                require_chinese=True,
                item_id=claim_id if isinstance(claim_id, str) else None,
                index=index,
            )

        refs = claim.get("source_ids")
        if not isinstance(refs, list) or not refs:
            add_issue(
                issues,
                code="CLAIM_SOURCE_IDS_MISSING",
                field_path=f"{base}.source_ids",
                message="Claim 必須有非空 source_ids 陣列。",
                item_id=claim_id if isinstance(claim_id, str) else None,
                index=index,
                current_value=refs,
                required_action="依原文章與可查證來源恢復正確的來源引用；不得任意指派來源。",
            )
        else:
            for ref in refs:
                if not isinstance(ref, str) or ref not in source_ids:
                    add_issue(
                        issues,
                        code="CLAIM_SOURCE_REFERENCE_BROKEN",
                        field_path=f"{base}.source_ids",
                        message=f"Claim 引用不存在的 source_id：{ref!r}",
                        item_id=claim_id if isinstance(claim_id, str) else None,
                        index=index,
                        current_value=refs,
                        required_action="檢查既有 source_id，不得新增不存在的引用或刪除有效關聯。",
                    )
                elif isinstance(claim_id, str):
                    source_usage.setdefault(ref, set()).add("claims")

    # Content blocks
    for index, block in enumerate(blocks):
        base = f"content_blocks[{index}]"
        if not isinstance(block, dict):
            structural_errors.append(f"{base} 必須是 JSON 物件")
            continue
        block_type = block.get("type")
        if not is_nonempty_string(block_type):
            add_issue(
                issues,
                code="BLOCK_TYPE_MISSING",
                field_path=f"{base}.type",
                message="內容區塊缺少 type。",
                index=index,
                required_action="依據區塊現有結構判斷類型，不得猜測或刪除區塊。",
            )
            continue

        if block_type in ("paragraph", "heading", "source_note"):
            check_string_field(
                issues, block, "text", base, f"BLOCK_{block_type.upper()}_TEXT",
                f"{block_type} 文字",
                require_chinese=True,
                index=index,
            )

        if block_type == "heading":
            level = block.get("level")
            if not isinstance(level, int) or isinstance(level, bool) or level not in (2, 3, 4, 5, 6):
                add_issue(
                    issues,
                    code="BLOCK_HEADING_LEVEL_INVALID",
                    field_path=f"{base}.level",
                    message="heading.level 必須是 2 至 6 的整數。",
                    index=index,
                    current_value=level,
                    required_action="依文章標題層級修正 heading.level，避免跳級或產生 h1。",
                )

        if block_type == "list":
            style = block.get("style")
            if style not in ("unordered", "ordered"):
                add_issue(
                    issues,
                    code="BLOCK_LIST_STYLE_INVALID",
                    field_path=f"{base}.style",
                    message="list.style 只能是 unordered 或 ordered。",
                    index=index,
                    current_value=style,
                    required_action="一般並列項目使用 unordered；有明確步驟、順序或排名才用 ordered。",
                )
            if not isinstance(block.get("items"), list) or not block.get("items"):
                add_issue(
                    issues,
                    code="BLOCK_LIST_ITEMS_MISSING",
                    field_path=f"{base}.items",
                    message="list.items 必須是非空陣列。",
                    index=index,
                    current_value=block.get("items"),
                    required_action="保留原清單內容；只在確實缺漏時依原段落補回。",
                )

        if block_type == "callout":
            for field in ("title", "text"):
                check_string_field(
                    issues, block, field, base, f"BLOCK_CALLOUT_{field.upper()}",
                    f"callout {field}", require_chinese=True, index=index,
                )

        if block_type == "source_note":
            refs = block.get("source_ids")
            if not isinstance(refs, list) or not refs:
                add_issue(
                    issues,
                    code="SOURCE_NOTE_SOURCE_IDS_MISSING",
                    field_path=f"{base}.source_ids",
                    message="source_note 必須有非空 source_ids 陣列。",
                    index=index,
                    current_value=refs,
                    required_action="根據該段落實際引用的資料補回正確 source_ids，不得猜測。",
                )
            else:
                for ref in refs:
                    if not isinstance(ref, str) or ref not in source_ids:
                        add_issue(
                            issues,
                            code="SOURCE_NOTE_SOURCE_REFERENCE_BROKEN",
                            field_path=f"{base}.source_ids",
                            message=f"source_note 引用不存在的 source_id：{ref!r}",
                            index=index,
                            current_value=refs,
                            required_action="對照 sources 清單及段落內容修正引用。",
                        )
                    else:
                        source_usage.setdefault(ref, set()).add("source_note")

    # 每筆來源都應被 Claim 及 source_note 使用，否則列為警告供 AI 判斷。
    for source_id in sorted(source_ids):
        uses = source_usage.get(source_id, set())
        if "claims" not in uses or "source_note" not in uses:
            missing_use = []
            if "claims" not in uses:
                missing_use.append("claims")
            if "source_note" not in uses:
                missing_use.append("source_note")
            add_issue(
                issues,
                code="SOURCE_USAGE_INCOMPLETE",
                field_path="sources",
                severity="warning",
                message=f"來源 {source_id} 的使用情況未涵蓋：{', '.join(missing_use)}。",
                item_id=source_id,
                required_action="依文章原有主張及段落檢查來源用途；不得為了通過檢查而建立不合理引用。",
            )

    return {
        "path": file_rel,
        "filename": path.name,
        "sha256_local_copy": sha256_text(raw),
        "size_bytes": len(raw.encode("utf-8")),
        "content_id": article.get("content_id"),
        "slug": article.get("slug"),
        "issue_count": len(issues) + len(structural_errors),
        "issues": issues,
        "structural_errors": structural_errors,
        "english_counterpart_path": relpath(english_path) if english_path.is_file() else None,
    }


# ============================================================================
# 掃描及報告
# ============================================================================


def scan_repository_copy() -> dict[str, Any]:
    if not ZH_DIR.is_dir():
        raise FileNotFoundError(
            f"找不到繁體中文文章資料夾：{ZH_DIR}\n"
            "請確認本程式放在專案的 Tool/ 資料夾內。"
        )

    scanned: list[dict[str, Any]] = []
    malformed: list[dict[str, Any]] = []
    empty_files: list[str] = []
    valid_json_count = 0

    for path in sorted(ZH_DIR.glob("*.json")):
        try:
            raw = path.read_text(encoding="utf-8-sig")
        except Exception as exc:
            malformed.append({"path": relpath(path), "reason": f"無法讀取檔案：{exc}"})
            continue

        if not raw.strip():
            empty_files.append(relpath(path))
            continue

        try:
            article = json.loads(raw)
            if not isinstance(article, dict):
                raise ValueError("JSON 最上層必須是物件")
        except Exception as exc:
            error_text = str(exc)
            malformed.append({"path": relpath(path), "reason": error_text})
            scanned.append({
                "path": relpath(path),
                "filename": path.name,
                "sha256_local_copy": sha256_text(raw),
                "size_bytes": len(raw.encode("utf-8")),
                "content_id": None,
                "slug": None,
                "issue_count": 1,
                "issues": [{
                    "code": "JSON_SYNTAX_INVALID",
                    "field_path": "$",
                    "severity": "error",
                    "message": f"本機掃描副本不是有效 JSON：{error_text}",
                    "required_action": "必須先從 GitHub 重新讀取完整原始檔案；若 GitHub 版本本身格式錯誤，再根據英文對照文章及相關內容謹慎修復 JSON 語法，不得憑空重建文章。",
                }],
                "structural_errors": [f"本機 JSON 語法錯誤：{error_text}"],
                "english_counterpart_path": relpath(EN_DIR / path.name) if (EN_DIR / path.name).is_file() else None,
            })
            continue

        valid_json_count += 1
        result = check_article(path, raw, article)
        if result["issue_count"] > 0:
            scanned.append(result)

    # 問題數較多的檔案優先；同數量按路徑排序，保持每次結果穩定。
    scanned.sort(key=lambda x: (-x["issue_count"], x["path"]))

    return {
        "generated_at": now_local().isoformat(timespec="seconds"),
        "scan_date": today_local(),
        "repository": {
            "owner": GITHUB_OWNER,
            "name": GITHUB_REPO,
            "url": GITHUB_REPO_URL,
        },
        "local_project_root": str(ROOT),
        "articles_directory": "Source/content/zh-tw/articles/",
        "total_json_files": len(list(ZH_DIR.glob("*.json"))),
        "valid_json_files_scanned": valid_json_count,
        "problem_article_count": len(scanned),
        "problem_articles": scanned,
        "malformed_json_files": malformed,
        "empty_json_files_skipped": empty_files,
    }


def build_report(issue_data: dict[str, Any]) -> dict[str, Any]:
    files = issue_data["problem_articles"]
    malformed = issue_data["malformed_json_files"]
    total_issues = sum(item["issue_count"] for item in files)
    return {
        "產生時間": issue_data["generated_at"],
        "GitHub Repo": issue_data["repository"]["url"],
        "掃描資料夾": issue_data["articles_directory"],
        "JSON 檔案總數": issue_data["total_json_files"],
        "成功解析文章數": issue_data["valid_json_files_scanned"],
        "有問題文章數": issue_data["problem_article_count"],
        "問題項目總數": total_issues,
        "格式錯誤 JSON 數": len(malformed),
        "空白 JSON 略過數": len(issue_data["empty_json_files_skipped"]),
        "輸出問題清單": str(ISSUE_JSON_PATH),
        "輸出檔案列表": str(ISSUE_TEXT_PATH),
        "輸出 GitHub Prompt": str(PROMPT_PATH),
    }


def render_issue_list_text(issue_data: dict[str, Any]) -> str:
    lines = [
        "WhyHomesBehave 繁體中文文章問題檔案列表",
        f"GitHub Repo：{GITHUB_REPO_URL}",
        f"掃描日期：{issue_data['scan_date']}",
        f"有問題文章：{issue_data['problem_article_count']} 篇",
        "",
    ]
    for index, article in enumerate(issue_data["problem_articles"], start=1):
        lines.append(f"{index:03d}. {article['path']}（{article['issue_count']} 個問題）")
        for issue in article["issues"]:
            lines.append(f"     - [{issue['severity']}] {issue['field_path']}：{issue['message']}")
        for error in article["structural_errors"]:
            lines.append(f"     - [error] 結構：{error}")
    if issue_data["malformed_json_files"]:
        lines.extend(["", "## JSON 格式錯誤（需特別小心修復）"])
        for item in issue_data["malformed_json_files"]:
            lines.append(f"- {item['path']}：{item['reason']}")
    if issue_data["empty_json_files_skipped"]:
        lines.extend(["", "## 空白 JSON（本次略過，不應憑空重建）"])
        lines.extend(f"- {path}" for path in issue_data["empty_json_files_skipped"])
    return "\n".join(lines) + "\n"


# ============================================================================
# GitHub AI Prompt 產生
# ============================================================================


def build_github_prompt(issue_data: dict[str, Any]) -> str:
    all_problem_articles = issue_data["problem_articles"]
    malformed = issue_data["malformed_json_files"]
    first_batch = all_problem_articles[:MAX_ARTICLES_PER_BATCH]
    batch_paths = [item["path"] for item in first_batch]

    # Prompt 內附完整路徑列表供 AI 規劃後續批次；詳細檢查項目只放本批。
    compact_all_list = [
        {
            "path": item["path"],
            "issue_count": item["issue_count"],
            "issue_codes": sorted({x["code"] for x in item["issues"]}),
            "structural_errors": item["structural_errors"],
        }
        for item in all_problem_articles
    ]

    batch_detail = [
        {
            "path": item["path"],
            "filename": item["filename"],
            "local_sha256_reference_only": item["sha256_local_copy"],
            "content_id": item["content_id"],
            "slug": item["slug"],
            "english_counterpart_path": item["english_counterpart_path"],
            "issues": item["issues"],
            "structural_errors": item["structural_errors"],
        }
        for item in first_batch
    ]

    payload = {
        "repository": issue_data["repository"],
        "scan_date": issue_data["scan_date"],
        "batch_limit": MAX_ARTICLES_PER_BATCH,
        "current_batch_paths": batch_paths,
        "all_problem_articles": compact_all_list,
        "current_batch_details": batch_detail,
        "malformed_json_files": malformed,
        "empty_json_files_skipped": issue_data["empty_json_files_skipped"],
    }

    payload_json = json.dumps(payload, ensure_ascii=False, indent=2)

    return f'''# WhyHomesBehave — GitHub Repository Article Repair Task

你是此專案的 JSON Schema 修復工程師、技術內容編輯及來源查證研究員。這次不是要你在聊天視窗輸出 JSON 程式碼，而是要你**直接到 GitHub Repo 讀取原始檔案、修復 Repository 內的文章檔案，並交付實際檔案或新分支**。

## 0. Repo 與存取方式

- Repository：`{GITHUB_OWNER}/{GITHUB_REPO}`
- URL：{GITHUB_REPO_URL}
- 文章目錄：`Source/content/zh-tw/articles/`
- 掃描日期：`{issue_data['scan_date']}`
- 本次最多修復：**{MAX_ARTICLES_PER_BATCH} 篇文章**

**必須使用目前 AI 平台已連接的 GitHub Repo／GitHub connector／repository tools 存取上述 Repo。** 不可只根據本 Prompt 內的摘要、AI 記憶或網頁搜尋摘要修改文章。先確認目前是否真的能讀取該 Repo；如無權限，明確回報阻礙，不得假裝已修改或已 push。

## 1. 本次要處理的範圍

本次只處理 `current_batch_paths` 中的文章（最多 {MAX_ARTICLES_PER_BATCH} 篇）。其他文章只作為後續批次清單，不要在本批順便改動。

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
10. 本次掃描日期為 `{issue_data['scan_date']}`。若 `sources[].accessed_at` 缺漏或格式錯誤，修正為此日期；它代表本次查閱日期。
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

- 從 Repo 目前預設分支建立新分支，分支名稱建議：`ai/schema-repair-{issue_data['scan_date'].replace('-', '')}-{now_local().strftime('%H%M%S')}`
- 只將本批已修復的文章 JSON，以及必要的修復摘要檔放入新分支。
- 不得直接 commit／push 到預設分支，不得直接修改 main/master 或其他預設分支。
- commit message 建議：`fix: repair zh-TW article schema issues`
- Push 後確認 branch 確實存在、commit 確實包含預期檔案，並提供 branch URL、commit SHA、修改檔案清單。
- 若可建立 Pull Request，建立 PR 指向原本預設分支；不要自動 merge。

**若無 GitHub 寫入權限，選擇 B：建立真正可下載的 ZIP。**

- 從 GitHub 取得並修復後的完整文章 JSON 檔案建立 ZIP。
- ZIP 名稱：`WhyHomesBehave_Schema_Repair_{issue_data['scan_date'].replace('-', '')}.zip`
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
{json.dumps(compact_all_list, ensure_ascii=False, indent=2)}
```

### B. 本次批次的詳細問題項目（只處理這些文章）

```json
{json.dumps(batch_detail, ensure_ascii=False, indent=2)}
```

### C. JSON 語法錯誤檔案（需謹慎處理）

```json
{json.dumps(malformed, ensure_ascii=False, indent=2)}
```

### D. 空白檔案（掃描器略過，不可憑空重建）

```json
{json.dumps(issue_data['empty_json_files_skipped'], ensure_ascii=False, indent=2)}
```

---

## 本次批次控制

本次 current_batch_paths 共 {len(batch_paths)} 篇：
{chr(10).join('- `' + path + '`' for path in batch_paths) if batch_paths else '- （目前沒有可修復文章）'}

若全部問題文章超過 {MAX_ARTICLES_PER_BATCH} 篇，本次只處理上方 current_batch_paths。完成交付後，下一次請根據 A 區完整清單及 GitHub 最新版本，跳過已修復且驗證通過的文章，再選取最多 {MAX_ARTICLES_PER_BATCH} 篇未完成文章處理。不得重複修改已完成檔案。
'''


# ============================================================================
# 主流程
# ============================================================================


def main() -> int:
    try:
        print("開始掃描 WhyHomesBehave 繁體中文文章……")
        issue_data = scan_repository_copy()
        write_json(ISSUE_JSON_PATH, issue_data)
        ISSUE_TEXT_PATH.write_text(render_issue_list_text(issue_data), encoding="utf-8")
        PROMPT_PATH.write_text(build_github_prompt(issue_data), encoding="utf-8")
        report = build_report(issue_data)
        write_json(REPORT_PATH, report)

        problems = issue_data["problem_articles"]
        malformed = issue_data["malformed_json_files"]
        total_issues = sum(x["issue_count"] for x in problems)

        print("\n========== 掃描完成 ==========")
        print(f"掃描 JSON 檔案：{issue_data['total_json_files']} 個")
        print(f"成功解析文章：{issue_data['valid_json_files_scanned']} 篇")
        print(f"有問題文章：{issue_data['problem_article_count']} 篇")
        print(f"問題項目：{total_issues} 項")
        print(f"本次 AI 批次上限：{MAX_ARTICLES_PER_BATCH} 篇")
        print("\n已產生以下檔案：")
        print(f"1. 問題文章 JSON 清單：{ISSUE_JSON_PATH}")
        print(f"2. 可閱讀問題列表：{ISSUE_TEXT_PATH}")
        print(f"3. GitHub AI 修復 Prompt：{PROMPT_PATH}")
        print(f"4. 掃描報告：{REPORT_PATH}")

        if problems or malformed:
            print("\n請將 GITHUB_SCHEMA_REPAIR_PROMPT.md 的完整內容交給有權限存取該 GitHub Repo 的 AI。")
            print("AI 會被要求優先建立新分支並 push；沒有寫入權限時，改交付可下載 ZIP。")
        else:
            print("\n沒有找到需要修復的文章。")

        if malformed:
            print(f"注意：有 {len(malformed)} 個 JSON 語法錯誤檔案，AI 必須從 GitHub 原始版本謹慎檢查。")
        if issue_data["empty_json_files_skipped"]:
            print(f"注意：已略過 {len(issue_data['empty_json_files_skipped'])} 個空白 JSON，避免憑空重建內容。")

        return 0

    except Exception as exc:
        print(f"\n掃描失敗：{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
