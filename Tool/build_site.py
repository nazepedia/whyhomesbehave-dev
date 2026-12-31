#!/usr/bin/env python3
"""Render the static site into Deployment.

Phase 2.3–2.6: bilingual chrome, home and topic pages.
Phase 2.7: validated bilingual article pages using structured JSON blocks.
Phase 2.8: bilingual About page.
Phase 2.10: validated support settings with an AdSense visibility gate.
Phase 3.1: project-relative JSON loading and no-argument terminal execution.
Phase 3.2: bilingual static-output manifest and Deployment validation.
Phase 3.3: legacy SEO metadata generation (current output rules are defined by Phase 3.11).
Phase 3.4: Schema.org JSON-LD for WebSite, Article, and BreadcrumbList.
Phase 3.5: indexable bilingual XML sitemap generation.
Phase 3.6: Cloudflare Pages robots, cache headers, redirects, and localized 404 files.
Phase 3.7: strict support settings, and static footer checks.
Phase 3.8: deployment scan for internal notes, placeholders, and unresolved template text.
Phase 3.9: duplicate/missing-data checks and output validation.
Phase 3.10: explicit localized footer disclaimer field and per-page footer validation.
Phase 3.11: relative-only frontend hrefs, except the configured GitHub Issues report link.
Phase 3.12: generate the AdSense loader and ads.txt from PreservedConfig/site.json.
Phase 3.13: footer report-a-problem link to the configured GitHub Issues URL.

Stdlib only. No command-line arguments.
"""

from __future__ import annotations

from datetime import date
import hashlib
import html
import json
import posixpath
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Source"
CONFIG = ROOT / "PreservedConfig"
DEPLOY = ROOT / "Deployment"
TEMPLATES = SOURCE / "templates"
# Remembers each sitemap URL's content fingerprint and lastmod between builds.
SITEMAP_STATE = CONFIG / "sitemap_state.json"

TOKEN_RE = re.compile(r"@@[A-Z0-9_]+@@")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,63}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
BANNED = (
    "TODO",
    "FIXME",
    "TBD",
    "TBC",
    "lorem ipsum",
    "placeholder",
    "sample text",
    "sample content",
    "test fixture",
    "developer note",
    "internal note",
    "internal use only",
    "do not publish",
    "not for publication",
    "coming soon",
    "under construction",
    "replace this text",
    "insert text here",
    "your content here",
    "尚未開發",
    "此功能尚未",
    "待填寫",
    "待補",
    "待確認",
    "佔位文字",
    "占位文字",
    "內部備註",
    "開發備註",
    "測試專用",
    "僅供測試",
    "請替換",
    "尚未完成",
    "開發中",
    "開發預留",
    "初期版本不提供",
)
KOFI_SCRIPT = "https://storage.ko-fi.com/cdn/widget/Widget_2.js"
KOFI_COLOR = "#72a4f2"
ADSENSE_SCRIPT_URL = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"
ADSENSE_PUB_ID_RE = re.compile(r"^ca-pub-\d{16}$")
REPORT_PROBLEM_URL_RE = re.compile(r"^https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/issues$")
ADSENSE_AUTHORITY_ID = "f08c47fec0942fa0"
GA4_ID_RE = re.compile(r"^G-[A-Z0-9]+$")
GTM_ID_RE = re.compile(r"^GTM-[A-Z0-9]+$")
ASSET_REV = "7"
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
# _headers only controls cache duration; security headers/CSP would block AdSense.
CLOUDFLARE_HEADERS = "/assets/*\n  Cache-Control: public, max-age=86400\n"
SITEMAP_CHANGEFREQS = ("always", "hourly", "daily", "weekly", "monthly", "yearly", "never")
ICON_PATHS = {
    "moisture": '<path d="M24 5C17 16 9 23 9 31a15 15 0 0 0 30 0C39 23 31 16 24 5Z" fill="none" stroke="currentColor" stroke-width="2.4"/>',
    "condensation": '<g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M24 6v8M24 34v8M8 24h8M32 24h8M12.5 12.5l5 5M30.5 30.5l5 5M12.5 35.5l5-5M30.5 17.5l5-5"/><circle cx="24" cy="24" r="5"/></g>',
    "heat": '<path d="M24 7a5 5 0 0 0-5 5v17.2a9.5 9.5 0 1 0 10 0V12a5 5 0 0 0-5-5Z" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M24 18v16" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>',
    "uncertainty": '<path d="M24 8a12 12 0 0 1 8.5 20.5L30 32h-12l-2.5-3.5A12 12 0 0 1 24 8Z" fill="none" stroke="currentColor" stroke-width="2.3"/><path d="M20 38h8" stroke="currentColor" stroke-width="2.3" stroke-linecap="round"/>',
    "limits": '<path d="M24 6 8 12v10c0 9 6.5 15.5 16 18 9.5-2.5 16-9 16-18V12L24 6Z" fill="none" stroke="currentColor" stroke-width="2.3"/><path d="M18 24l4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>',
}
BASE_SCRIPT = """<script>
(function () {
  var pathname = window.location.pathname || "/";
  var segments = pathname.split("/").filter(Boolean);
  if (window.location.protocol === "file:") {
    var deploymentIndex = segments.lastIndexOf("Deployment");
    if (deploymentIndex !== -1) segments = segments.slice(deploymentIndex + 1);
  }
  if (!pathname.endsWith("/") && segments.length) segments.pop();
  var depth = segments.length;
  var baseHref = depth ? Array(depth + 1).join("../") : "./";
  var base = document.createElement("base");
  base.setAttribute("href", baseHref);
  document.head.appendChild(base);
})();
</script>"""
TOPIC_FIELDS = (
    "title",
    "description",
    "eyebrow",
    "h1",
    "lead",
    "scope_title",
    "covers_title",
    "excludes_title",
    "questions_title",
    "questions_intro",
    "table_title",
    "table_intro",
    "table_caption",
    "selection_title",
    "limits_title",
    "related_title",
)


def die(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def warn(message: str) -> None:
    """Report a content gap without stopping the build."""
    print(f"warning: {message}")


# Empty article files and single-language slots skipped so a partial batch can still be previewed.
CONTENT_GAPS: list[str] = []


def note_gap(message: str) -> None:
    CONTENT_GAPS.append(message)
    warn(message)


class DuplicateJSONKeyError(ValueError):
    """Raised when a JSON object repeats a property name."""

    def __init__(self, key: str) -> None:
        self.key = key
        super().__init__(key)


def unique_json_object(pairs: list[tuple[str, object]]) -> dict:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise DuplicateJSONKeyError(key)
        result[key] = value
    return result


def load_json(path: Path) -> dict:
    """Load UTF-8 JSON, rejecting duplicate keys at every object depth."""
    try:
        data = json.loads(
            path.read_text(encoding="utf-8"),
            object_pairs_hook=unique_json_object,
        )
    except FileNotFoundError:
        die(f"missing {path.relative_to(ROOT)}")
    except UnicodeDecodeError as exc:
        die(f"file is not valid UTF-8 {path.relative_to(ROOT)}: {exc}")
    except DuplicateJSONKeyError as exc:
        die(f"duplicate JSON key {exc.key!r} in {path.relative_to(ROOT)}")
    except json.JSONDecodeError as exc:
        die(f"invalid JSON {path.relative_to(ROOT)}: {exc}")
    if not isinstance(data, dict):
        die(f"JSON root must be an object: {path.relative_to(ROOT)}")
    return data


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def require_text(data: dict, key: str, label: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        die(f"{label} is missing {key}")
    return value.strip()


def require_strings(data: dict, key: str, label: str, minimum: int) -> list[str]:
    value = data.get(key)
    if not isinstance(value, list) or len(value) < minimum:
        die(f"{label} needs at least {minimum} {key}")
    cleaned = []
    for item in value:
        if not isinstance(item, str) or not item.strip():
            die(f"{label} has an empty {key} entry")
        cleaned.append(item.strip())
    return cleaned


def seo_fields(
    data: dict,
    locale_code: str,
    label: str,
    seen: dict[str, dict[str, str]],
    brand: str,
) -> tuple[str, str]:
    """Resolve and validate a page's unique, human-readable SEO title/summary."""
    seo_title = data.get("seo_title")
    title_value = seo_title or data.get("title")
    description_value = data.get("meta_description") or data.get("description")
    if not isinstance(title_value, str) or not title_value.strip():
        die(f"{label} is missing a non-empty SEO title (seo_title or title)")
    if not isinstance(description_value, str) or not description_value.strip():
        die(f"{label} is missing a non-empty meta description")

    title = " ".join(title_value.split())
    if not seo_title and brand.casefold() not in title.casefold():
        title = f"{title} | {brand}"
    description = " ".join(description_value.split())
    normalized_title = title.casefold()
    normalized_description = description.casefold()
    if normalized_title in seen[locale_code]["titles"]:
        die(
            f"duplicate SEO title in {locale_code}: {label} and "
            f"{seen[locale_code]['titles'][normalized_title]}"
        )
    if normalized_description in seen[locale_code]["descriptions"]:
        die(
            f"duplicate meta description in {locale_code}: {label} and "
            f"{seen[locale_code]['descriptions'][normalized_description]}"
        )
    seen[locale_code]["titles"][normalized_title] = label
    seen[locale_code]["descriptions"][normalized_description] = label

    if len(title) > 70:
        print(f"warning: SEO title is longer than 70 characters: {label} ({len(title)})")
    if len(description) > 170:
        print(f"warning: meta description is longer than 170 characters: {label} ({len(description)})")
    return title, description


def fill(template: str, values: dict[str, str]) -> str:
    def replace(match: re.Match[str]) -> str:
        key = match.group(0)[2:-2]
        if key not in values:
            die(f"template token {match.group(0)} has no value")
        return values[key]

    rendered = TOKEN_RE.sub(replace, template)
    leftover = TOKEN_RE.search(rendered)
    if leftover:
        die(f"unreplaced token {leftover.group(0)}")
    return rendered


def icon(name: str, kind: str) -> str:
    if name not in ICON_PATHS:
        die(f"unknown icon {name}")
    css = "method-icon" if kind == "method" else "topic-icon"
    if name == "uncertainty":
        css += " is-amber"
    return (
        f'<svg class="{css}" viewBox="0 0 48 48" aria-hidden="true" focusable="false">'
        f"{ICON_PATHS[name]}</svg>"
    )


def navigable(url: str) -> str:
    """Page links include index.html so a local file can be opened directly.

    Append index.html to route directories so path-relative links work in
    local previews and static file serving. Clean production URLs are used
    only by the crawler-facing XML sitemap, never by frontend href values.
    """
    fragment = ""
    path = url
    if "#" in path:
        path, frag = path.split("#", 1)
        fragment = "#" + frag
    if path.endswith("/"):
        path += "index.html"
    return path + fragment


def validate_framework_assets(site: dict) -> None:
    """Keep the configured Bootstrap version aligned with the vendored files."""
    framework = site.get("framework")
    if not isinstance(framework, dict):
        die("site.json framework settings are required")
    version = framework.get("version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        die("site.json framework.version must be a semantic version")

    assets = {
        "CSS": SOURCE / "assets" / "css" / "bootstrap.min.css",
        "JavaScript": SOURCE / "assets" / "js" / "bootstrap.bundle.min.js",
    }
    for label, path in assets.items():
        if not path.is_file():
            die(f"missing Bootstrap {label} asset: {path.relative_to(ROOT)}")
        content = path.read_text(encoding="utf-8", errors="replace")[:500]
        match = re.search(r"Bootstrap\s+v(\d+\.\d+\.\d+)", content, re.IGNORECASE)
        if not match:
            die(f"could not read Bootstrap version from {path.relative_to(ROOT)}")
        if match.group(1) != version:
            die(
                f"Bootstrap version mismatch: site.json declares {version}, "
                f"but {label} asset is {match.group(1)}"
            )

    license_path = SOURCE / "assets" / "vendor" / "bootstrap" / "LICENSE"
    if not license_path.is_file() or "The MIT License" not in license_path.read_text(encoding="utf-8")[:200]:
        die("Bootstrap MIT LICENSE is missing or invalid")


def validate_site_url(raw_url: object, deployment_status: str) -> str:
    """Validate the public origin used only by robots.txt and XML Sitemap output."""
    if raw_url is None:
        raw_url = ""
    if not isinstance(raw_url, str):
        die("site.json base_url must be a string")
    value = raw_url.strip()
    if not value:
        # A blank origin is allowed for local-only builds. Production builds
        # require it so crawler-facing XML Sitemap URLs can be generated.
        return ""

    parsed = urlsplit(value)
    if (
        parsed.scheme.lower() != "https"
        or not parsed.netloc
        or not parsed.hostname
        or parsed.username is not None
        or parsed.password is not None
        or parsed.path not in ("", "/")
        or parsed.query
        or parsed.fragment
    ):
        die("site.json base_url must be an HTTPS origin only, e.g. https://project.pages.dev")
    hostname = parsed.hostname.lower().rstrip(".")
    if hostname == "pages.dev":
        die("site.json base_url must identify a specific production Pages project, not the pages.dev root")
    if hostname.endswith(".pages.dev"):
        project_label = hostname[: -len(".pages.dev")]
        # The Production hostname is <project>.pages.dev.
        # Branch/preview URLs add another label and must never enter the Sitemap.
        if not project_label or "." in project_label:
            die("site.json base_url must use the main <project>.pages.dev host; branch preview hosts are not production origins")
    try:
        parsed.port
    except ValueError:
        die("site.json base_url contains an invalid port")
    return f"https://{parsed.netloc.lower()}"


def seo_url(base_url: str, route: str) -> str:
    """Return an absolute crawler-facing Sitemap URL with no .html suffix."""
    path, fragment = (route.split("#", 1) + [""])[:2] if "#" in route else (route, "")
    if not path.startswith("/"):
        path = "/" + path
    if path.endswith(".html") or "index.html" in path:
        die(f"SEO URL path must omit .html: {route}")
    if path != "/":
        path = path.rstrip("/") + "/"
    return base_url.rstrip("/") + path + (f"#{fragment}" if fragment else "")


def indexable_url(base_url: str, robots: str, route: str) -> str:
    """Absolute URL for SEO tags; empty when the page must not be indexed."""
    if not base_url or "noindex" in robots.lower():
        return ""
    return seo_url(base_url, route)


def seo_head_links(
    base_url: str, robots: str, locale_code: str, routes: dict[str, str] | None
) -> tuple[str, str, str]:
    """Return canonical, hreflang and og:url markup for an indexable bilingual page."""
    if not routes or set(routes) != {"en-US", "zh-TW"}:
        return "", "", ""
    own = indexable_url(base_url, robots, routes[locale_code])
    if not own:
        return "", "", ""
    urls = {code: seo_url(base_url, route) for code, route in routes.items()}
    alternates = "\n  ".join(
        f'<link rel="alternate" hreflang="{code}" href="{esc(url)}">'
        for code, url in (("en-US", urls["en-US"]), ("zh-TW", urls["zh-TW"]), ("x-default", urls["en-US"]))
    )
    return (
        f'<link rel="canonical" href="{esc(own)}">',
        alternates,
        f'<meta property="og:url" content="{esc(own)}">',
    )


def relative_url(from_dir: str, to_url: str) -> str:
    """Return a path-relative URL from a generated page directory to a site target."""
    fragment = ""
    path = to_url
    if "#" in path:
        path, frag = path.split("#", 1)
        fragment = "#" + frag
    is_dir = path.endswith("/")
    parts = [part for part in path.split("/") if part]
    src = [part for part in from_dir.split("/") if part]
    # Links may be generated from an explicit HTML file (not just a route dir),
    # notably the localized 404.html documents. Remove that filename first.
    if src and src[-1].lower().endswith(".html"):
        src.pop()
    if is_dir:
        dst_dir = parts
        filename = ""
    else:
        if not parts:
            die(f"cannot link to file {to_url}")
        dst_dir = parts[:-1]
        filename = parts[-1]
    common = 0
    while common < len(src) and common < len(dst_dir) and src[common] == dst_dir[common]:
        common += 1
    segments = [".."] * (len(src) - common) + dst_dir[common:]
    if filename:
        segments.append(filename)
        rel = "/".join(segments)
    elif segments:
        rel = "/".join(segments) + "/"
    else:
        rel = "./"
    return rel + fragment


def require_relative_href(reference: str, label: str = "frontend href") -> None:
    """Reject every frontend reference that is not a clean relative URL."""
    if not isinstance(reference, str):
        die(f"{label} must be a string")
    try:
        parsed = urlsplit(reference)
    except ValueError as exc:
        die(f"{label} is malformed: {reference!r} ({exc})")
    if (
        parsed.scheme
        or parsed.netloc
        or reference.startswith("/")
        or "\\" in reference
        or reference != reference.strip()
        or any(ord(char) < 32 or ord(char) == 127 for char in reference)
        or "why-homes-behave.pages.dev" in reference.casefold()
    ):
        die(f"{label} must be a path-relative reference only: {reference}")


def site_href(from_dir: str, to_url: str, use_base: bool) -> str:
    """Return a checked path-relative reference; this function cannot access base_url."""
    if not use_base:
        result = relative_url(from_dir, to_url)
    else:
        fragment = ""
        path = to_url
        if "#" in path:
            path, frag = path.split("#", 1)
            fragment = "#" + frag
        if path == "/":
            result = "index.html" + fragment
        else:
            result = path.lstrip("/") + fragment
    require_relative_href(result, "generated frontend href")
    return result


def localized(locale_path: str, content_path: str) -> str:
    if content_path == "/":
        return locale_path if locale_path.endswith("/") else locale_path + "/"
    prefix = "" if locale_path == "/" else locale_path.rstrip("/")
    return f"{prefix}{content_path}"


class Links:
    def __init__(self, here: str, use_base: bool) -> None:
        self.here = here if here.endswith("/") or here.endswith(".html") else here + "/"
        self.use_base = use_base

    def to(self, url: str) -> str:
        return site_href(self.here, navigable(url), self.use_base)

    def anchor(self, element_id: str) -> str:
        # In-page navigation should remain on the current public URL.
        # A relative "index.html#..." changes the visible URL and can make
        # clean-route deployments behave inconsistently across hosts.
        return "#" + element_id

    def asset(self, rest: str) -> str:
        return self.to("/assets/" + rest)

    def versioned(self, rest: str) -> str:
        return self.asset(rest) + "?v=" + ASSET_REV


def self_check_links() -> None:
    cases = {
        ("/", "/assets/css/site.css"): "assets/css/site.css",
        ("/zh-tw/", "/assets/css/site.css"): "../assets/css/site.css",
        ("/moisture-humidity/", "/assets/css/site.css"): "../assets/css/site.css",
        ("/zh-tw/moisture-humidity/", "/assets/css/site.css"): "../../assets/css/site.css",
        ("/", "/"): "index.html",
        ("/", "/moisture-humidity/"): "moisture-humidity/index.html",
        ("/moisture-humidity/", "/"): "../index.html",
        ("/moisture-humidity/", "/zh-tw/moisture-humidity/"): "../zh-tw/moisture-humidity/index.html",
        ("/zh-tw/moisture-humidity/", "/moisture-humidity/"): "../../moisture-humidity/index.html",
        ("/zh-tw/", "/zh-tw/condensation/"): "condensation/index.html",
        ("/zh-tw/", "/"): "../index.html",
        ("/", "/zh-tw/"): "zh-tw/index.html",
        ("/", "/moisture-humidity/#why-so-humid"): "moisture-humidity/index.html#why-so-humid",
        ("/moisture-humidity/", "/moisture-humidity/#window-condensation"): "index.html#window-condensation",
    }
    for (src, dst), expected in cases.items():
        got = Links(src, False).to(dst)
        if got != expected:
            die(f"link check {src} -> {dst} got {got!r} expected {expected!r}")
    if Links("/zh-tw/condensation/", True).to("/zh-tw/") != "zh-tw/index.html":
        die("404 base-relative home link is wrong")
    if Links("/", True).to("/") != "index.html":
        die("404 base-relative root link is wrong")
    if Links("/", False).to("/moisture-humidity/") != (
        "moisture-humidity/index.html"
    ):
        die("homepage frontend links must be relative")
    if Links("/articles/example/", False).to("/zh-tw/about/") != (
        "../../zh-tw/about/index.html"
    ):
        die("nested frontend links must be relative")
    if Links("/", False).anchor("explore") != "#explore":
        die("in-page links must use a fragment-only URL")
    if Links("/articles/example/", False).anchor("source-1") != "#source-1":
        die("article source links must stay on the current article URL")
    if navigable("/moisture-humidity/") != "/moisture-humidity/index.html":
        die("page links must keep index.html")
    seo = "/moisture-humidity/"
    if seo.endswith(".html") or "index.html" in seo:
        die("SEO paths must omit .html")


def validate_support_root(support: dict) -> None:
    if not isinstance(support, dict):
        die("support.json must contain a JSON object")
    required_fields = {"visible", "kofi", "crypto"}
    missing_fields = required_fields - set(support)
    unknown_fields = set(support) - required_fields
    if missing_fields:
        die(f"support.json is missing required fields: {', '.join(sorted(missing_fields))}")
    if unknown_fields:
        die(f"support.json contains unsupported fields: {', '.join(sorted(unknown_fields))}")


def crypto_entries(support: dict) -> list[dict[str, str]]:
    """Validate optional public wallet fields and return only configured entries.

    This deliberately performs input-shape and output-safety checks only. It
    cannot prove that an address belongs to the stated asset or network.
    """
    crypto = support.get("crypto")
    if not isinstance(crypto, dict):
        die("support.json crypto must be an object")
    allowed_assets = {"btc", "sol", "usdt"}
    missing_assets = allowed_assets - set(crypto)
    unknown_assets = set(crypto) - allowed_assets
    if missing_assets:
        die(f"support.json crypto is missing assets: {', '.join(sorted(missing_assets))}")
    if unknown_assets:
        die(f"support.json crypto contains unsupported assets: {', '.join(sorted(unknown_assets))}")

    entries: list[dict[str, str]] = []
    for key, label in (("btc", "BTC"), ("sol", "SOL"), ("usdt", "USDT")):
        item = crypto.get(key, {})
        if not isinstance(item, dict):
            die(f"support.json crypto.{key} must be an object")
        allowed_fields = {"address", "network"} if key == "usdt" else {"address"}
        missing_fields = allowed_fields - set(item)
        unknown_fields = set(item) - allowed_fields
        if missing_fields:
            die(f"support.json crypto.{key} is missing fields: {', '.join(sorted(missing_fields))}")
        if unknown_fields:
            die(f"support.json crypto.{key} contains unsupported fields: {', '.join(sorted(unknown_fields))}")

        raw_address = item.get("address", "")
        if not isinstance(raw_address, str):
            die(f"support.json crypto.{key}.address must be a string")
        address = raw_address.strip()

        network = ""
        if key == "usdt":
            raw_network = item.get("network", "")
            if not isinstance(raw_network, str):
                die("support.json crypto.usdt.network must be a string")
            network = raw_network.strip()
            if address and not network:
                die("USDT address is set without a network name")
            if network and not address:
                die("USDT network is set without an address")

        if not address:
            continue
        if len(address) > 128 or any(ch.isspace() or ord(ch) < 32 or ord(ch) == 127 for ch in address):
            die(f"{key} address must be a single-line public address token")
        if any(ch in address for ch in '<>\"\'`'):
            die(f"{key} address contains characters that are not allowed in a public address")
        if key == "usdt":
            if len(network) > 80 or any(ord(ch) < 32 or ord(ch) == 127 for ch in network):
                die("USDT network must be a short, single-line text value")
            entries.append({"label": f"USDT ({network})", "address": address})
        else:
            entries.append({"label": label, "address": address})
    return entries


def support_is_visible(support: dict) -> bool:
    visible = support.get("visible")
    if not isinstance(visible, bool):
        die("support.json visible must be true or false")
    return visible


def render_support_block(
    visible: bool,
    chrome: dict,
    support_copy: str,
    kofi_widget_html: str,
    crypto_block: str,
) -> str:
    if not visible:
        return ""
    return (
        '<div class="col-12 col-sm-6 col-lg-3">'
        '<section aria-labelledby="support-title">'
        f'<h2 class="h6 fw-bold mb-2" id="support-title">{esc(chrome["support_title"])}</h2>'
        f'<p class="footer-copy mb-3">{esc(support_copy)}</p>'
        f"{kofi_widget_html}{crypto_block}"
        "</section></div>"
    )


def kofi_settings(support: dict, enabled_locales: list[str]) -> dict[str, str]:
    kofi = support.get("kofi")
    if not isinstance(kofi, dict):
        die("support.json kofi must be an object")
    allowed_fields = {"enabled", "widget_id", "button_text"}
    unknown_fields = set(kofi) - allowed_fields
    if unknown_fields:
        die(f"support.json kofi contains unsupported fields: {', '.join(sorted(unknown_fields))}")
    if kofi.get("enabled") is not True:
        die("Ko-fi must remain enabled in the support settings")

    raw_widget_id = kofi.get("widget_id")
    if not isinstance(raw_widget_id, str):
        die("Ko-fi widget id must be a string")
    widget_id = raw_widget_id.strip()
    # Underscores and hyphens are allowed so an owner can run a clearly
    # synthetic local-only widget-ID substitution test.
    if not re.fullmatch(r"[A-Za-z0-9_-]{4,64}", widget_id):
        die("Ko-fi widget id must be 4–64 ASCII letters, digits, underscores or hyphens")

    texts = kofi.get("button_text")
    if not isinstance(texts, dict):
        die("Ko-fi button_text must be an object keyed by enabled locale")
    unexpected_locales = set(texts) - set(enabled_locales)
    if unexpected_locales:
        die(
            "support.json kofi button_text contains disabled or unsupported locales: "
            + ", ".join(sorted(unexpected_locales))
        )
    result = {"id": widget_id}
    for locale in enabled_locales:
        result[locale] = require_text(texts, locale, "Ko-fi button")
    return result


def js_string(value: str) -> str:
    return (
        value.replace("\\", "\\\\")
        .replace("'", "\\'")
        .replace("\r", "\\r")
        .replace("\n", "\\n")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
        .replace("<", "\\u003c")
    )


def kofi_initializer(label: str, widget_id: str) -> str:
    """Return the exact inline JavaScript body used by the approved Ko-fi snippet."""
    return f"kofiwidget2.init('{js_string(label)}', '{KOFI_COLOR}', '{widget_id}');kofiwidget2.draw();"


def kofi_widget(label: str, widget_id: str) -> str:
    initializer = kofi_initializer(label, widget_id)
    return (
        f"<script type='text/javascript' src='{KOFI_SCRIPT}'></script>\n"
        f"<script type='text/javascript'>{initializer}</script>"
    )

def load_topic(path: Path, nav_item: dict) -> dict:
    label = str(path.relative_to(ROOT))
    data = load_json(path)
    if data.get("id") != nav_item["id"] or data.get("slug") != nav_item["slug"]:
        die(f"{label} id or slug does not match navigation")
    for key in TOPIC_FIELDS:
        data[key] = require_text(data, key, label)
    data["intro"] = require_strings(data, "intro", label, 2)
    data["covers"] = require_strings(data, "covers", label, 3)
    data["excludes"] = require_strings(data, "excludes", label, 2)
    data["selection"] = require_strings(data, "selection", label, 2)
    data["limits"] = require_strings(data, "limits", label, 2)
    questions = data.get("questions")
    if not isinstance(questions, list) or len(questions) < 3:
        die(f"{label} needs at least 3 questions")
    anchors = []
    for question in questions:
        if not isinstance(question, dict):
            die(f"{label} question must be an object")
        anchor = require_text(question, "anchor", label)
        if not SLUG_RE.fullmatch(anchor):
            die(f"{label} anchor {anchor} is not a slug")
        if anchor in anchors:
            die(f"{label} repeats anchor {anchor}")
        anchors.append(anchor)
        require_text(question, "title", label)
        require_text(question, "answer", label)
        question["body"] = require_strings(question, "body", f"{label}#{anchor}", 2)
    headers = require_strings(data, "table_headers", label, 2)
    rows = data.get("table_rows")
    if not isinstance(rows, list) or len(rows) < 3:
        die(f"{label} needs at least 3 table rows")
    for index, row in enumerate(rows, start=1):
        if not isinstance(row, list) or len(row) != len(headers):
            die(f"{label} table row {index} does not match the header count")
        for cell in row:
            if not isinstance(cell, str) or not cell.strip():
                die(f"{label} table row {index} has an empty cell")
    related = data.get("related")
    if not isinstance(related, list) or not related:
        die(f"{label} needs related topics")
    if nav_item["id"] in related or len(related) != len(set(related)):
        die(f"{label} related topics must be other topics, without duplicates")
    data["anchors"] = anchors
    return data


def load_about_page(locale_code: str) -> dict:
    path = SOURCE / "content" / locale_code.lower() / "pages" / "about.json"
    label = str(path.relative_to(ROOT))
    data = load_json(path)
    for key in ("page_id", "locale", "slug", "status", "title", "description", "eyebrow", "h1", "dek"):
        require_text(data, key, label)
    if data["page_id"] != "about" or data["slug"] != "about":
        die(f"{label} must define the About page")
    if data["locale"] != locale_code:
        die(f"{label} locale does not match its directory")
    if data["status"] != "published":
        die(f"{label} must be published before it can be deployed")
    data["intro"] = require_strings(data, "intro", label, 1)
    sections = data.get("sections")
    if not isinstance(sections, list) or not sections:
        die(f"{label} needs at least one content section")
    section_ids = []
    for index, section in enumerate(sections, start=1):
        if not isinstance(section, dict):
            die(f"{label} section {index} must be an object")
        section_id = require_text(section, "id", label)
        if not SLUG_RE.fullmatch(section_id) or section_id in section_ids:
            die(f"{label} section {section_id!r} has an invalid or duplicate id")
        section_ids.append(section_id)
        require_text(section, "title", f"{label} section {section_id}")
        section["paragraphs"] = require_strings(section, "paragraphs", f"{label} section {section_id}", 1)
        if "items" in section:
            section["items"] = require_strings(section, "items", f"{label} section {section_id}", 1)
            require_text(section, "items_title", f"{label} section {section_id}")
        if "callout" in section:
            callout = section["callout"]
            if not isinstance(callout, dict):
                die(f"{label} section {section_id} callout must be an object")
            require_text(callout, "title", f"{label} section {section_id} callout")
            require_text(callout, "text", f"{label} section {section_id} callout")
    data["section_ids"] = section_ids
    return data


def validate_about_page_pair(en_page: dict, zh_page: dict) -> None:
    if en_page["slug"] != zh_page["slug"] or en_page["section_ids"] != zh_page["section_ids"]:
        die("About page structure must match across languages")
    for en_section, zh_section in zip(en_page["sections"], zh_page["sections"]):
        en_shape = (
            len(en_section["paragraphs"]),
            len(en_section.get("items", [])),
            "callout" in en_section,
        )
        zh_shape = (
            len(zh_section["paragraphs"]),
            len(zh_section.get("items", [])),
            "callout" in zh_section,
        )
        if en_shape != zh_shape:
            die(f"About section {en_section['id']} differs in bilingual content shape")


def render_about_sections(sections: list[dict]) -> str:
    rendered = []
    for section in sections:
        parts = [
            f'<section class="mb-5" aria-labelledby="{esc(section["id"])}">',
            f'<h2 class="h3 fw-bold mb-3" id="{esc(section["id"])}">{esc(section["title"])}</h2>',
            html_paragraphs(section["paragraphs"]),
        ]
        if "items" in section:
            parts.append(f'<h3 class="h5 fw-bold mt-4 mb-3">{esc(section["items_title"])}</h3>')
            parts.append(html_list(section["items"]))
        if "callout" in section:
            callout = section["callout"]
            parts.append(
                '<aside class="limit-note p-4 mt-4" role="note">'
                f'<h3 class="h6 fw-bold mb-2">{esc(callout["title"])}</h3>'
                f'<p class="mb-0">{esc(callout["text"])}</p></aside>'
            )
        parts.append('</section>')
        rendered.append("".join(parts))
    return "\n".join(rendered)

def render_header(chrome: dict, locale: dict, brand: str, links: Links, logo: str, nav_items: str, lang_items: str) -> str:
    template = (TEMPLATES / "partials" / "header.html").read_text(encoding="utf-8")
    return fill(
        template,
        {
            "NAV_LABEL": esc(chrome["nav_label"]),
            "HOME_HREF": links.to(locale["path"]),
            "HTML_LANG": esc(locale["html_lang"]),
            "LOGO": logo,
            "BRAND_NAME": esc(brand),
            "MENU_LABEL": esc(chrome["menu_label"]),
            "NAV_ITEMS": nav_items,
            "LANG_LABEL": esc(chrome["lang_label"]),
            "LANG_BUTTON": esc(locale["button"]),
            "LANG_ITEMS": lang_items,
        },
    )


def render_footer(
    chrome: dict,
    locale: dict,
    brand: str,
    tagline: str,
    links: Links,
    logo: str,
    explore_links: str,
    about_link: str,
    report_problem_link: str,
    support_block: str,
    year: str,
) -> str:
    template = (TEMPLATES / "partials" / "footer.html").read_text(encoding="utf-8")
    return fill(
        template,
        {
            "HOME_HREF": links.to(locale["path"]),
            "HTML_LANG": esc(locale["html_lang"]),
            "LOGO": logo,
            "BRAND_NAME": esc(brand),
            "TAGLINE": esc(tagline),
            "EXPLORE_HEADING": esc(chrome["explore_heading"]),
            "EXPLORE_LINKS": explore_links,
            "SITE_HEADING": esc(chrome["site_heading"]),
            "ABOUT_LINK": about_link,
            "REPORT_PROBLEM_LINK": report_problem_link,
            "SUPPORT_BLOCK": support_block,
            "DISCLAIMER_TITLE": esc(chrome["disclaimer_title"]),
            "FOOTER_DISCLAIMER": esc(chrome["footer_disclaimer"]),
            "YEAR": esc(year),
        },
    )


def render_jsonld(items: list[dict] | None) -> str:
    """Serialize trusted builder-created Schema.org objects as safe JSON-LD scripts."""
    if not items:
        return ""
    scripts = []
    for item in items:
        payload = json.dumps(item, ensure_ascii=False, separators=(",", ":"))
        # A literal closing script sequence must never be able to terminate this element.
        payload = (
            payload.replace("&", "\\u0026")
            .replace("<", "\\u003c")
            .replace(">", "\\u003e")
        )
        scripts.append(f'<script type="application/ld+json">{payload}</script>')
    return "\n  ".join(scripts)


def website_jsonld(brand: str, tagline: str, locale: dict, url: str) -> dict:
    """Build the WebSite entity using only the visible site identity."""
    data = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": brand,
        "description": tagline,
        "inLanguage": locale["html_lang"],
    }
    if url:
        data["url"] = url
    return data


def breadcrumb_jsonld(items: list[tuple[str, str]], base_url: str) -> dict:
    """Build a visible-content breadcrumb; an empty base_url omits item URLs."""
    elements = []
    for position, (name, route) in enumerate(items, start=1):
        element = {"@type": "ListItem", "position": position, "name": name}
        if base_url:
            element["item"] = seo_url(base_url, route)
        elements.append(element)
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": elements,
    }


def article_jsonld(
    article: dict, topic_label: str, locale: dict, brand: str, url: str
) -> dict:
    """Build Article metadata from fields that are also rendered visibly on the page."""
    data = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": article["h1"],
        "description": article["dek"],
        "articleSection": topic_label,
        "inLanguage": locale["html_lang"],
        "isPartOf": {"@type": "WebSite", "name": brand},
    }
    if url:
        data["url"] = url
        data["mainEntityOfPage"] = url
    return data


def render_document(
    *,
    locale: dict,
    brand: str,
    title: str,
    description: str,
    robots: str,
    links: Links,
    header: str,
    main: str,
    footer: str,
    kofi: dict[str, str],
    kofi_label: str,
    skip: str,
    use_base: bool,
    content_path: str,
    adsense_script: str = "",
    analytics_script: str = "",
    alternate_routes: dict[str, str] | None = None,
    og_type: str = "website",
    jsonld: list[dict] | None = None,
    base_url: str = "",
) -> str:
    # Navigation and asset hrefs stay relative so the build works locally.
    # SEO metadata (canonical, hreflang, og:url, JSON-LD) uses absolute URLs.
    canonical, hreflang, og_url = seo_head_links(base_url, robots, locale["code"], alternate_routes)
    script = f'<script src="{esc(links.versioned("js/site.js"))}" defer></script>'
    template = (TEMPLATES / "base.html").read_text(encoding="utf-8")
    return fill(
        template,
        {
            "HTML_LANG": esc(locale["html_lang"]),
            "PAGE_TITLE": esc(title),
            "META_DESCRIPTION": esc(description),
            "ROBOTS_META": f'<meta name="robots" content="{esc(robots)}">',
            "CANONICAL_LINK": canonical,
            "HREFLANG_LINKS": hreflang,
            "OG_URL": og_url,
            "GOOGLE_SITE_VERIFICATION": load_google_site_verification(),
            "BASE_SCRIPT": BASE_SCRIPT if use_base else "",
            "ADSENSE_SCRIPT": adsense_script,
            "ANALYTICS_SCRIPT": analytics_script,
            "BRAND_NAME": esc(brand),
            "OG_TYPE": esc(og_type),
            "OG_TITLE": esc(title),
            "OG_DESCRIPTION": esc(description),
            "OG_LOCALE": esc(locale["og_locale"]),
            "JSONLD_SCRIPTS": render_jsonld(jsonld),
            "FAVICON_HREF": esc(links.asset("images/favicon.svg")),
            "BOOTSTRAP_CSS_HREF": esc(links.asset("css/bootstrap.min.css")),
            "SITE_CSS_HREF": esc(links.versioned("css/site.css")),
            "SKIP_LINK_LABEL": esc(skip),
            "SKIP_LINK_HREF": esc(links.anchor("main-content")),
            "SITE_HEADER": header,
            "MAIN_CONTENT": main,
            "SITE_FOOTER": footer,
            "BOOTSTRAP_JS_SRC": esc(links.asset("js/bootstrap.bundle.min.js")),
            "SITE_JS_TAG": script,
        },
    )


def validate_frontend_copy(page: str, label: str) -> None:
    """Reject unresolved template tokens and common developer-only copy in public HTML."""
    if TOKEN_RE.search(page):
        die(f"{label} still contains an unresolved template token")
    if re.search(r"\{\{[^{}]{1,120}\}\}", page):
        die(f"{label} still contains an unresolved double-brace placeholder")
    lowered = page.casefold()
    for phrase in BANNED:
        if phrase.casefold() in lowered:
            die(f"{label} contains blocked developer or placeholder text: {phrase}")


def check_page(
    page: str,
    locale_code: str,
    brand: str,
    other_brand: str,
    expect_crypto: bool,
    show_support: bool,
    report_url: str,
) -> None:
    validate_frontend_copy(page, locale_code)
    lowered = page.lower()
    if page.count("<h1") != 1:
        die(f"{locale_code} must contain exactly one h1")
    if page.count('id="main-content"') != 1:
        die(f"{locale_code} must contain one main landmark")
    if "<img" in lowered:
        die(f"{locale_code} must not use images for the explanation")
    if brand not in page:
        die(f"{locale_code} is missing its brand name")
    if other_brand and other_brand in page:
        die(f"{locale_code} shows the other language brand name")
    has_crypto_output = (
        'class="crypto-address' in page
        or '<h3 class="h6 mb-1">BTC</h3>' in page
        or '<h3 class="h6 mb-1">SOL</h3>' in page
        or '<h3 class="h6 mb-1">USDT (' in page
    )
    if not show_support and has_crypto_output:
        die(f"{locale_code} rendered cryptocurrency support while the support gate is closed")
    if show_support and not expect_crypto and has_crypto_output:
        die(f"{locale_code} rendered an empty cryptocurrency address")
    if 'id="crypto-support"' in page:
        die(f"{locale_code} left an empty crypto container")
    if 'class="btn btn-support"' in page or 'class="btn-support"' in page:
        die(f"{locale_code} must use the Ko-fi widget instead of a custom link")
    has_widget = KOFI_SCRIPT in page and "kofiwidget2.draw()" in page
    if show_support:
        if not has_widget:
            die(f"{locale_code} is missing the Ko-fi widget")
    else:
        if has_widget or "support-title" in page or "ko-fi" in page.lower() or "kofi" in page.lower():
            die(f"{locale_code} still contains the support block")
        for phrase in ("Support this site", "支持本站", "贊助本站"):
            if phrase in page:
                die(f"{locale_code} still contains the support block")
    parser = StaticPageParser()
    parser.feed(page)
    parser.close()
    for href in parser.href_values:
        if href == report_url:
            continue
        require_relative_href(href, f"{locale_code} frontend href")


def output_path(url_path: str, filename: str) -> Path:
    relative = url_path.strip("/")
    folder = DEPLOY / relative if relative else DEPLOY
    return folder / filename


class StaticPageParser(HTMLParser):
    """Collect the small set of facts needed to validate generated HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.html_lang = ""
        self.main_count = 0
        self.main_depth = 0
        self.main_text: list[str] = []
        self.main_script_count = 0
        self.main_embedded_content_count = 0
        self.h1_count = 0
        self.ids: set[str] = set()
        self.duplicate_ids: list[str] = []
        self.comments: list[str] = []
        self.anchor_hrefs: list[str] = []
        self.main_hrefs: list[str] = []
        self.href_values: list[str] = []
        self.resource_urls: list[str] = []
        self.json_script_count = 0
        self.jsonld_scripts: list[str] = []
        self._capturing_jsonld = False
        self._jsonld_parts: list[str] = []
        self.h1_text: list[str] = []
        self.h1_depth = 0
        self.meta_robots: list[str] = []
        self.title_text: list[str] = []
        self.all_text: list[str] = []
        self.title_depth = 0
        self.meta_descriptions: list[str] = []
        self.canonical_hrefs: list[str] = []
        self.hreflang_links: list[tuple[str, str]] = []
        self.og_urls: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "html":
            self.html_lang = values.get("lang") or ""
        if tag == "title":
            self.title_depth += 1
        if tag == "meta":
            if (values.get("name") or "").lower() == "description":
                self.meta_descriptions.append(values.get("content") or "")
            if (values.get("property") or "").lower() == "og:url":
                self.og_urls.append(values.get("content") or "")
            if (values.get("name") or "").lower() == "robots":
                self.meta_robots.append(values.get("content") or "")
        if tag == "link":
            rel = (values.get("rel") or "").lower().split()
            if "canonical" in rel:
                self.canonical_hrefs.append(values.get("href") or "")
            if "alternate" in rel and values.get("hreflang"):
                self.hreflang_links.append((values.get("hreflang") or "", values.get("href") or ""))
        seo_link = tag == "link" and bool(
            {"canonical", "alternate"} & set((values.get("rel") or "").lower().split())
        )
        element_id = values.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicate_ids.append(element_id)
            self.ids.add(element_id)
        if tag == "main":
            self.main_count += 1
            self.main_depth += 1
        if tag == "h1":
            self.h1_count += 1
            self.h1_depth += 1
        if self.main_depth and tag == "script":
            self.main_script_count += 1
        if self.main_depth and tag in ("iframe", "object", "embed"):
            self.main_embedded_content_count += 1
        if values.get("href") is not None and not seo_link:
            self.href_values.append(values["href"] or "")
        if tag == "a" and values.get("href") is not None:
            self.anchor_hrefs.append(values["href"] or "")
            if self.main_depth:
                self.main_hrefs.append(values["href"] or "")
        if tag == "script" and values.get("src"):
            self.resource_urls.append(values["src"] or "")
        if tag == "link" and values.get("href") and not seo_link:
            self.resource_urls.append(values["href"] or "")
        if tag == "script" and (values.get("type") or "").lower() == "application/ld+json":
            self.json_script_count += 1
            self._capturing_jsonld = True
            self._jsonld_parts = []

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag == "main" and self.main_depth:
            self.main_depth -= 1
        if tag == "title" and self.title_depth:
            self.title_depth -= 1
        if tag == "h1" and self.h1_depth:
            self.h1_depth -= 1
        if tag == "script" and self._capturing_jsonld:
            self.jsonld_scripts.append("".join(self._jsonld_parts))
            self._jsonld_parts = []
            self._capturing_jsonld = False

    def handle_comment(self, data: str) -> None:
        self.comments.append(data)

    def handle_data(self, data: str) -> None:
        if self.title_depth:
            self.title_text.append(data)
        if self.h1_depth:
            self.h1_text.append(data)
        if self._capturing_jsonld:
            self._jsonld_parts.append(data)
        else:
            self.all_text.append(data)
        if self.main_depth:
            self.main_text.append(data)


def _local_target(root: Path, page_url: str, reference: str) -> tuple[Path | None, str]:
    """Resolve a path-relative frontend reference to a file below root."""
    require_relative_href(reference, "frontend URL")
    parsed = urlsplit(reference)
    if not parsed.path and not parsed.fragment:
        return None, ""
    resolved = urlsplit(urljoin("https://whb-validation.invalid" + page_url, reference))
    target_url_path = unquote(resolved.path)
    if not target_url_path.startswith("/"):
        die(f"could not resolve local URL in generated output: {reference}")
    normalized = posixpath.normpath(target_url_path)
    if normalized == "/":
        normalized = "/index.html"
    elif target_url_path.endswith("/"):
        normalized = normalized.rstrip("/") + "/index.html"
    relative = Path(normalized.lstrip("/"))
    target = (root / relative).resolve()
    root_resolved = root.resolve()
    if target != root_resolved and root_resolved not in target.parents:
        die(f"generated URL escapes Deployment: {reference}")
    return target, unquote(resolved.fragment)


def route_for_html_file(relative: Path) -> str | None:
    """Map a generated index.html file to its clean SEO route; exclude error pages."""
    if relative.name == "404.html":
        return None
    if relative.name != "index.html":
        return None
    if len(relative.parts) == 1:
        return "/"
    return "/" + "/".join(relative.parts[:-1]) + "/"


def validate_deployment_tree(
    root: Path,
    expected_page_paths: set[Path],
    base_url: str = "",
    deployment_status: str = "prototype-noindex",
    expected_footer_disclaimers: dict[str, str] | None = None,
    expected_report_markup: dict[str, str] | None = None,
    report_url: str = "",
    ads_enabled: bool = False,
    adsense_script: str = "",
    ads_txt_content: str = "",
    analytics_script: str = "",
    sitemap_state: dict[str, dict[str, str]] | None = None,
    sitemap_changefreq: str = "",
) -> dict[str, int]:
    """Validate bilingual static output and reject any unplanned deployment file."""
    required_assets = {
        Path("assets/css/site.css"),
        Path("assets/css/bootstrap.min.css"),
        Path("assets/js/site.js"),
        Path("assets/js/bootstrap.bundle.min.js"),
        Path("assets/images/favicon.svg"),
        Path("assets/vendor/bootstrap/LICENSE.txt"),
    }
    required_platform_files = {Path("_headers"), Path("_redirects"), Path("robots.txt"), Path("sitemap.xml")}
    if ads_enabled:
        required_platform_files.add(Path("ads.txt"))
    expected_files = expected_page_paths | required_assets | required_platform_files
    actual_files = {path.relative_to(root) for path in root.rglob("*") if path.is_file()}
    missing_files = expected_files - actual_files
    unexpected_files = actual_files - expected_files
    if missing_files:
        die("Deployment is missing expected files: " + ", ".join(sorted(p.as_posix() for p in missing_files)))
    if unexpected_files:
        die("Deployment contains unexpected or development files: " + ", ".join(sorted(p.as_posix() for p in unexpected_files)))
    if ads_enabled:
        try:
            actual_ads_txt = (root / "ads.txt").read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError) as exc:
            die(f"Deployment ads.txt cannot be read as UTF-8: {exc}")
        if actual_ads_txt != ads_txt_content:
            die("Deployment ads.txt does not match the configured AdSense publisher ID")

    html_paths = {path for path in actual_files if path.suffix.lower() == ".html"}
    if html_paths != expected_page_paths:
        die("Deployment HTML page set does not match the generated page manifest")

    english_paths = {path for path in html_paths if not path.parts or path.parts[0] != "zh-tw"}
    chinese_paths = {
        Path(*path.parts[1:])
        for path in html_paths
        if path.parts and path.parts[0] == "zh-tw"
    }
    if not english_paths:
        die("English and Traditional Chinese HTML outputs are not a complete route-matched pair")
    only_en = english_paths - chinese_paths
    only_zh = chinese_paths - english_paths

    def article_gap(path: Path) -> bool:
        return len(path.parts) >= 3 and path.parts[0] == "articles" and path.name == "index.html"

    structural_gaps = [path for path in sorted(only_en | only_zh, key=lambda item: item.as_posix()) if not article_gap(path)]
    if structural_gaps:
        die(
            "English and Traditional Chinese HTML outputs are not a complete route-matched pair: "
            + ", ".join(path.as_posix() for path in structural_gaps)
        )

    parsed_pages: dict[Path, StaticPageParser] = {}
    breadcrumb_urls: dict[Path, list] = {}
    unique_titles: dict[str, dict[str, str]] = {"en-US": {}, "zh-TW": {}}
    unique_descriptions: dict[str, dict[str, str]] = {"en-US": {}, "zh-TW": {}}
    relative_href_count = 0
    for relative in sorted(html_paths, key=lambda item: item.as_posix()):
        page_file = root / relative
        try:
            document = page_file.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError) as exc:
            die(f"generated HTML cannot be read as UTF-8: {relative.as_posix()}: {exc}")
        parser = StaticPageParser()
        parser.feed(document)
        parser.close()
        if parser.duplicate_ids:
            repeated = ", ".join(sorted(set(parser.duplicate_ids)))
            die(f"{relative.as_posix()} contains duplicate HTML id values: {repeated}")
        if parser.comments:
            die(f"{relative.as_posix()} contains HTML comments; remove internal or unused comments before deployment")
        validate_frontend_copy(document, relative.as_posix())
        if ads_enabled:
            if not adsense_script or document.count(adsense_script) != 1:
                die(f"{relative.as_posix()} must contain exactly one AdSense loader script tag")
        elif "adsbygoogle.js" in document:
            die(f"{relative.as_posix()} contains an AdSense loader while ads_enabled is false")
        locale_code = "zh-TW" if relative.parts[0] == "zh-tw" else "en-US"
        if expected_footer_disclaimers is None or locale_code not in expected_footer_disclaimers:
            die("internal build error: expected footer disclaimers are required for both locales")
        footer_paragraphs = re.findall(
            r'<p class="footer-copy mb-0">(.*?)</p>', document, flags=re.DOTALL
        )
        if len(footer_paragraphs) != 1:
            die(f"{relative.as_posix()} must contain exactly one footer disclaimer paragraph")
        actual_footer_disclaimer = html.unescape(footer_paragraphs[0]).strip()
        expected_footer_disclaimer = expected_footer_disclaimers[locale_code]
        if actual_footer_disclaimer != expected_footer_disclaimer:
            die(f"{relative.as_posix()} footer disclaimer does not match {locale_code} chrome.json")
        if expected_report_markup is None or locale_code not in expected_report_markup or not report_url:
            die("internal build error: the report-a-problem link is required for both locales")
        report_markup = expected_report_markup[locale_code]
        if document.count(report_markup) != 1 or document.count(report_url) != 1:
            die(f"{relative.as_posix()} must contain exactly one report-a-problem footer link")
        expected_lang = "zh-Hant" if relative.parts[0] == "zh-tw" else "en-US"
        if parser.html_lang != expected_lang:
            die(f"{relative.as_posix()} has html lang {parser.html_lang!r}, expected {expected_lang!r}")
        if parser.main_count != 1 or parser.main_depth != 0 or parser.h1_count != 1:
            die(f"{relative.as_posix()} must contain one closed main element and exactly one H1")
        if not "".join(parser.main_text).strip():
            die(f"{relative.as_posix()} has no static main content")
        if parser.main_script_count or parser.main_embedded_content_count:
            die(f"{relative.as_posix()} places essential content inside script or embedded content")
        if not re.search(r"<title>\s*.+?\s*</title>", document, flags=re.IGNORECASE | re.DOTALL):
            die(f"{relative.as_posix()} is missing a non-empty title")
        title = " ".join("".join(parser.title_text).split())
        if not title:
            die(f"{relative.as_posix()} has an empty title element")
        if len(parser.meta_descriptions) != 1 or not parser.meta_descriptions[0].strip():
            die(f"{relative.as_posix()} must contain exactly one non-empty meta description")
        locale_code = "zh-TW" if relative.parts[0] == "zh-tw" else "en-US"
        description = " ".join(parser.meta_descriptions[0].split())
        if title.casefold() in unique_titles[locale_code]:
            die(
                f"duplicate HTML title in {locale_code}: {relative.as_posix()} and "
                f"{unique_titles[locale_code][title.casefold()]}"
            )
        if description.casefold() in unique_descriptions[locale_code]:
            die(
                f"duplicate meta description in {locale_code}: {relative.as_posix()} and "
                f"{unique_descriptions[locale_code][description.casefold()]}"
            )
        unique_titles[locale_code][title.casefold()] = relative.as_posix()
        unique_descriptions[locale_code][description.casefold()] = relative.as_posix()

        structured: list[dict] = []
        for payload in parser.jsonld_scripts:
            try:
                value = json.loads(payload)
            except json.JSONDecodeError as exc:
                die(f"{relative.as_posix()} contains invalid JSON-LD: {exc}")
            if not isinstance(value, dict) or value.get("@context") != "https://schema.org":
                die(f"{relative.as_posix()} JSON-LD must be a Schema.org object")
            if value.get("@type") not in ("WebSite", "Article", "BreadcrumbList"):
                die(f"{relative.as_posix()} contains an unsupported JSON-LD type")
            structured.append(value)

        route = route_for_html_file(relative)
        is_home = relative.name == "index.html" and len(relative.parts) in (1, 2) and (
            len(relative.parts) == 1 or relative.parts[0] == "zh-tw"
        )
        is_article = "articles" in relative.parts and route is not None
        types = [item.get("@type") for item in structured]
        if route is None:
            if structured:
                die(f"{relative.as_posix()} error page must not contain JSON-LD")
        else:
            if is_home and types.count("WebSite") != 1:
                die(f"{relative.as_posix()} must contain exactly one WebSite JSON-LD object")
            if not is_home and types.count("BreadcrumbList") != 1:
                die(f"{relative.as_posix()} must contain exactly one BreadcrumbList JSON-LD object")
            if is_article and types.count("Article") != 1:
                die(f"{relative.as_posix()} must contain exactly one Article JSON-LD object")
            if not is_article and "Article" in types:
                die(f"{relative.as_posix()} must not contain Article JSON-LD")

            visible_h1 = " ".join("".join(parser.h1_text).split())
            for item in structured:
                if item["@type"] == "WebSite":
                    visible_document_text = " ".join("".join(parser.all_text).split())
                    if not item.get("name") or item["name"] not in visible_document_text:
                        die(f"{relative.as_posix()} WebSite name is not visible on the page")
                    if not item.get("description") or item["description"] not in visible_document_text:
                        die(f"{relative.as_posix()} WebSite description is not visible on the page")
                    if item.get("inLanguage") != expected_lang:
                        die(f"{relative.as_posix()} WebSite language does not match the HTML language")
                elif item["@type"] == "Article":
                    if item.get("headline") != visible_h1:
                        die(f"{relative.as_posix()} Article headline does not match the visible H1")
                    visible_main = " ".join("".join(parser.main_text).split())
                    if item.get("description") not in visible_main or item.get("articleSection") not in visible_main:
                        die(f"{relative.as_posix()} Article description or section is not visible on the page")
                    if "datePublished" in item or "dateModified" in item:
                        die(f"{relative.as_posix()} Article JSON-LD must not contain article publication dates")
                    if item.get("inLanguage") != expected_lang:
                        die(f"{relative.as_posix()} Article language does not match the HTML language")
                    part_of = item.get("isPartOf")
                    if not isinstance(part_of, dict) or part_of.get("@type") != "WebSite" or not part_of.get("name"):
                        die(f"{relative.as_posix()} Article is missing its website relationship")
                elif item["@type"] == "BreadcrumbList":
                    elements = item.get("itemListElement")
                    if not isinstance(elements, list) or not elements:
                        die(f"{relative.as_posix()} BreadcrumbList has no items")
                    visible_main = " ".join("".join(parser.main_text).split())
                    for position, element in enumerate(elements, start=1):
                        if element.get("position") != position or not isinstance(element.get("name"), str):
                            die(f"{relative.as_posix()} BreadcrumbList positions or names are invalid")
                        if element["name"] not in visible_main:
                            die(f"{relative.as_posix()} BreadcrumbList item is not visible on the page")
                    breadcrumb_urls[relative] = [element.get("item") for element in elements]

        parsed_pages[relative] = parser

    # Every indexable page that exists in both languages needs SEO URLs.
    expected_groups: dict[str, dict[str, str]] = {}
    if deployment_status == "production-index" and base_url:
        for relative, parser in parsed_pages.items():
            route = route_for_html_file(relative)
            if route is None or any("noindex" in value.lower() for value in parser.meta_robots):
                continue
            locale_code = "zh-TW" if relative.parts[0] == "zh-tw" else "en-US"
            group_route = route[len("/zh-tw"):] if locale_code == "zh-TW" else route
            expected_groups.setdefault(group_route, {})[locale_code] = seo_url(base_url, route)

    # Frontend hrefs stay path-relative. The single exception is the footer
    # report-a-problem link. Canonical and hreflang links are checked separately.
    for relative, parser in parsed_pages.items():
        name = relative.as_posix()
        route = route_for_html_file(relative)
        own = seo_url(base_url, route) if route is not None and base_url else ""
        urls = next((group for group in expected_groups.values() if own in group.values()), None)
        canonical = [own] if urls else []
        alternates = [
            ("en-US", urls["en-US"]), ("zh-TW", urls["zh-TW"]), ("x-default", urls["en-US"])
        ] if urls else []
        if parser.canonical_hrefs != canonical or parser.og_urls != canonical:
            die(f"{name} canonical or og:url is wrong")
        if parser.hreflang_links != alternates:
            die(f"{name} hreflang links are wrong")
        for payload in parser.jsonld_scripts:
            item = json.loads(payload)
            if item["@type"] in ("WebSite", "Article") and item.get("url") != (own if urls else None):
                die(f"{name} {item['@type']} JSON-LD url is wrong")
        if relative in breadcrumb_urls:
            items = breadcrumb_urls[relative]
            if urls:
                if items[-1] != own or not all(str(value).startswith(base_url + "/") for value in items):
                    die(f"{name} BreadcrumbList item URLs are wrong")
            elif any(items):
                die(f"{name} BreadcrumbList must not carry URLs on a non-indexable page")
        for href in parser.href_values:
            if href == report_url:
                continue
            require_relative_href(href, f"{relative.as_posix()} frontend href")
            relative_href_count += 1

    for relative, parser in parsed_pages.items():
        page_file = root / relative
        document = page_file.read_text(encoding="utf-8")
        # The 404 template injects a dynamically computed path-relative <base>
        # so its resources and navigation work for arbitrary missing routes.
        page_url = "/" if 'document.createElement("base")' in document else "/" + relative.as_posix()
        references = [(value, "link") for value in parser.anchor_hrefs]
        references.extend((value, "resource") for value in parser.resource_urls)
        allowed_external_resources: set[str] = set()
        if ads_enabled and adsense_script:
            script_match = re.search(r'<script async src="([^"]+)" crossorigin="anonymous"></script>', adsense_script)
            if not script_match:
                die("internal build error: configured AdSense script tag is malformed")
            allowed_external_resources.add(script_match.group(1))
        if analytics_script:
            script_match = re.search(r'<script async src="([^"]+)"></script>', analytics_script)
            if not script_match:
                die("internal build error: configured analytics script tag is malformed")
            allowed_external_resources.add(script_match.group(1))
        for reference, kind in references:
            parsed_reference = urlsplit(reference)
            if parsed_reference.scheme or parsed_reference.netloc:
                if kind == "link" and reference == report_url:
                    continue
                if kind == "resource" and reference in allowed_external_resources:
                    continue
                die(f"{relative.as_posix()} contains an unapproved external frontend {kind}: {reference}")
            target, fragment = _local_target(root, page_url, reference)
            if target is None:
                continue
            if not target.is_file():
                die(f"{relative.as_posix()} has a broken local {kind} URL: {reference}")
            if fragment:
                try:
                    destination_parser = parsed_pages.get(target.relative_to(root))
                    if destination_parser is None:
                        continue
                except ValueError:
                    continue
                if fragment not in destination_parser.ids:
                    die(f"{relative.as_posix()} links to missing anchor #{fragment}: {reference}")

    if deployment_status == "production-index":
        expected_robots = "User-agent: *\nAllow: /\n"
        if base_url:
            expected_robots += "\nSitemap: " + base_url.rstrip("/") + "/sitemap.xml\n"
    else:
        # Allow crawlers to fetch preview pages so they can read the noindex
        # meta/header directive. Disallow would hide that directive from Google.
        expected_robots = "User-agent: *\nAllow: /\n"
    if (root / "robots.txt").read_text(encoding="utf-8") != expected_robots:
        die("robots.txt does not match the current deployment mode")
    if (root / "_headers").read_text(encoding="utf-8") != CLOUDFLARE_HEADERS:
        die("_headers does not match the expected cache rules")
    redirects_text = (root / "_redirects").read_text(encoding="utf-8")
    if any(line.strip() and not line.lstrip().startswith("#") for line in redirects_text.splitlines()):
        die("_redirects contains an unreviewed redirect rule")
    if "nearest 404.html" not in redirects_text:
        die("_redirects must document the Cloudflare Pages nearest-404 behavior")

    sitemap_path = root / "sitemap.xml"
    try:
        sitemap_root = ET.parse(sitemap_path).getroot()
    except (ET.ParseError, OSError) as exc:
        die(f"sitemap.xml is not valid XML: {exc}")
    if sitemap_root.tag != f"{{{SITEMAP_NS}}}urlset":
        die("sitemap.xml has an invalid urlset root")

    expected_locations = set()
    for group_route, localized_urls in expected_groups.items():
        if set(localized_urls) != {"en-US", "zh-TW"}:
            die(f"sitemap bilingual pair is incomplete for {group_route}")
        expected_locations.update(localized_urls.values())
    url_elements = sitemap_root.findall(f"{{{SITEMAP_NS}}}url")
    actual_locations: list[str] = []
    for url_element in url_elements:
        loc_element = url_element.find(f"{{{SITEMAP_NS}}}loc")
        if loc_element is None or not (loc_element.text or "").strip():
            die("sitemap.xml contains a url without loc")
        location = (loc_element.text or "").strip()
        actual_locations.append(location)
        lastmod = (sitemap_state or {}).get(location, {}).get("lastmod", "")
        for tag, expected in (("lastmod", lastmod), ("changefreq", sitemap_changefreq)):
            values = [(item.text or "") for item in url_element.findall(f"{{{SITEMAP_NS}}}{tag}")]
            if values != [expected]:
                die(f"sitemap {tag} must be {expected!r} exactly once for {location}")
        parsed_location = urlsplit(location)
        if parsed_location.scheme != "https" or not parsed_location.netloc or ".html" in parsed_location.path:
            die(f"sitemap location must be an absolute clean HTTPS URL: {location}")
        allowed = {f"{{{SITEMAP_NS}}}{tag}" for tag in ("loc", "lastmod", "changefreq")}
        if any(child.tag not in allowed for child in url_element):
            die(f"sitemap entry has an unsupported element: {location}")
    if len(actual_locations) != len(set(actual_locations)) or set(actual_locations) != expected_locations:
        die("sitemap.xml does not match the set of indexable bilingual pages")

    return {
        "html_pages": len(html_paths),
        "english_pages": len(english_paths),
        "traditional_chinese_pages": len(chinese_paths),
        "deployment_files": len(actual_files),
        "relative_frontend_hrefs": relative_href_count,
        "sitemap_urls": len(actual_locations),
    }


def replace_deployment(staging: Path) -> None:
    """Promote a fully validated staging tree without losing the previous build."""
    backup = ROOT / ".whb-deployment-backup"
    if backup.exists():
        if not DEPLOY.exists():
            backup.rename(DEPLOY)
        else:
            shutil.rmtree(backup)
    had_previous = DEPLOY.exists()
    if had_previous:
        DEPLOY.rename(backup)
    try:
        staging.rename(DEPLOY)
    except OSError:
        if had_previous and backup.exists() and not DEPLOY.exists():
            backup.rename(DEPLOY)
        raise
    else:
        if backup.exists():
            shutil.rmtree(backup)


def copy_assets(destination: Path) -> None:
    mapping = {
        SOURCE / "assets" / "css" / "site.css": destination / "assets" / "css" / "site.css",
        SOURCE / "assets" / "css" / "bootstrap.min.css": destination / "assets" / "css" / "bootstrap.min.css",
        SOURCE / "assets" / "js" / "site.js": destination / "assets" / "js" / "site.js",
        SOURCE / "assets" / "js" / "bootstrap.bundle.min.js": destination / "assets" / "js" / "bootstrap.bundle.min.js",
        SOURCE / "assets" / "images" / "favicon.svg": destination / "assets" / "images" / "favicon.svg",
        SOURCE / "assets" / "vendor" / "bootstrap" / "LICENSE": destination / "assets" / "vendor" / "bootstrap" / "LICENSE.txt",
    }
    for src, dest in mapping.items():
        if not src.is_file():
            die(f"missing asset {src.relative_to(ROOT)}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
    preview_root = Path("/workspace/public/assets")
    workspace_pkg = Path("/workspace/package.json")
    if workspace_pkg.is_file():
        if preview_root.exists():
            shutil.rmtree(preview_root)
        shutil.copytree(destination / "assets", preview_root)


def page_fingerprint(document: str) -> str:
    """Hash what matters for lastmod: title, summary, main text and links, JSON-LD.

    Header, footer, asset versions, CSS classes and whitespace are ignored, so
    site-wide cosmetic changes do not mark every page as updated.
    """
    parser = StaticPageParser()
    parser.feed(document)
    parser.close()
    parts = [
        " ".join("".join(parser.title_text).split()),
        parser.meta_descriptions,
        " ".join(" ".join(parser.main_text).split()),
        parser.main_hrefs,
        parser.jsonld_scripts,
    ]
    payload = json.dumps(parts, ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def load_sitemap_state() -> dict[str, dict[str, str]]:
    if not SITEMAP_STATE.exists():
        return {}
    data = load_json(SITEMAP_STATE)
    for url, entry in data.items():
        if not isinstance(entry, dict) or not isinstance(entry.get("hash"), str):
            die(f"sitemap_state.json has an invalid entry for {url}")
        validate_date(entry.get("lastmod"), f"sitemap_state.json {url} lastmod", True)
    return data


def resolve_lastmods(
    pages: list[tuple[Path, str]], base_url: str, previous: dict[str, dict[str, str]], today: str
) -> dict[str, dict[str, str]]:
    """Keep the stored date for unchanged pages; date new or changed pages today."""
    state: dict[str, dict[str, str]] = {}
    for output_file, document in pages:
        route = route_for_html_file(output_file.relative_to(DEPLOY))
        if route is None:
            continue
        url = seo_url(base_url, route)
        fingerprint = page_fingerprint(document)
        old = previous.get(url)
        unchanged = old is not None and old["hash"] == fingerprint
        state[url] = {"hash": fingerprint, "lastmod": old["lastmod"] if unchanged else today}
    return state


def save_sitemap_state(state: dict[str, dict[str, str]]) -> None:
    temporary = SITEMAP_STATE.with_suffix(".tmp")
    text = json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    temporary.write_bytes(text.encode("utf-8"))
    temporary.replace(SITEMAP_STATE)


def write_sitemap(
    destination: Path,
    pages: list[tuple[Path, str]],
    base_url: str,
    deployment_status: str,
    lastmods: dict[str, dict[str, str]],
    changefreq: str,
) -> int:
    """Write all generated indexable pages; without a configured public origin the sitemap stays empty."""
    ET.register_namespace("", SITEMAP_NS)
    root = ET.Element(f"{{{SITEMAP_NS}}}urlset")
    count = 0
    if base_url and deployment_status == "production-index":
        groups: dict[str, dict[str, str]] = {}
        for output_file, document in pages:
            relative = output_file.relative_to(DEPLOY)
            route = route_for_html_file(relative)
            if route is None:
                continue
            parser = StaticPageParser()
            parser.feed(document)
            parser.close()
            if any("noindex" in value.lower() for value in parser.meta_robots):
                continue
            locale_code = "zh-TW" if relative.parts[0] == "zh-tw" else "en-US"
            group_route = route[len("/zh-tw"):] if locale_code == "zh-TW" else route
            groups.setdefault(group_route, {})[locale_code] = seo_url(base_url, route)

        for group_route, localized_urls in sorted(groups.items()):
            if set(localized_urls) != {"en-US", "zh-TW"}:
                die(f"cannot create sitemap: bilingual pair is incomplete for {group_route}")
            for locale_code in ("en-US", "zh-TW"):
                element = ET.SubElement(root, f"{{{SITEMAP_NS}}}url")
                ET.SubElement(element, f"{{{SITEMAP_NS}}}loc").text = localized_urls[locale_code]
                # The sitemap schema expects loc, lastmod, changefreq, then
                # elements from other namespaces (xhtml:link).
                ET.SubElement(element, f"{{{SITEMAP_NS}}}lastmod").text = lastmods[localized_urls[locale_code]]["lastmod"]
                ET.SubElement(element, f"{{{SITEMAP_NS}}}changefreq").text = changefreq
                count += 1
    ET.indent(root, space="  ")
    # write_bytes keeps UTF-8 and LF line endings identical on every platform.
    (destination / "sitemap.xml").write_bytes(
        b'<?xml version="1.0" encoding="UTF-8"?>\n'
        + ET.tostring(root, encoding="utf-8")
        + b"\n"
    )
    return count


def write_cloudflare(destination: Path, base_url: str, deployment_status: str) -> None:
    # Even in noindex preview mode, let crawlers fetch pages and observe the
    # HTML noindex directive. A robots.txt Disallow would hide them.
    robots_text = "User-agent: *\nAllow: /\n"
    if deployment_status == "production-index" and base_url:
        robots_text += f"\nSitemap: {base_url.rstrip('/')}/sitemap.xml\n"
    (destination / "robots.txt").write_text(robots_text, encoding="utf-8")

    # Cloudflare Pages already normalizes matching index.html routes and serves
    # the nearest 404.html. No custom redirect is needed for this site.
    (destination / "_redirects").write_text(
        "# No custom redirects are required.\n"
        "# Cloudflare Pages handles index.html routes and the nearest 404.html automatically.\n",
        encoding="utf-8",
    )
    (destination / "_headers").write_text(CLOUDFLARE_HEADERS, encoding="utf-8")


def html_list(items: list[str]) -> str:
    lis = "".join(f'<li class="mb-2">{esc(item)}</li>' for item in items)
    return f'<ul class="mb-0 ps-3">{lis}</ul>'


def html_paragraphs(items: list[str]) -> str:
    return "".join(f"<p>{esc(item)}</p>" for item in items)


def html_table(topic: dict) -> str:
    heads = "".join(f'<th scope="col" class="p-3">{esc(cell)}</th>' for cell in topic["table_headers"])
    rows = []
    for row in topic["table_rows"]:
        cells = "".join(f'<td class="p-3">{esc(cell)}</td>' for cell in row)
        rows.append(f"<tr>{cells}</tr>")
    return f"<thead><tr>{heads}</tr></thead><tbody>{''.join(rows)}</tbody>"


def require_text_value(value: object, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        die(f"{label} must be a non-empty string")
    return value.strip()


def require_id_list(value: object, label: str, minimum: int = 0) -> list[str]:
    if not isinstance(value, list) or len(value) < minimum:
        die(f"{label} must contain at least {minimum} identifiers")
    result: list[str] = []
    for item in value:
        if not isinstance(item, str) or not ID_RE.fullmatch(item):
            die(f"{label} contains an invalid identifier")
        if item in result:
            die(f"{label} contains duplicate identifier {item}")
        result.append(item)
    return result


def validate_date(value: object, label: str, required: bool = False) -> str:
    if value in (None, "") and not required:
        return ""
    if not isinstance(value, str) or not DATE_RE.fullmatch(value):
        die(f"{label} must use YYYY-MM-DD")
    # Reject impossible calendar dates, not just malformed strings.
    from datetime import date

    try:
        date.fromisoformat(value)
    except ValueError:
        die(f"{label} is not a valid calendar date")
    return value


def validate_article_block(block: object, label: str, source_ids: set[str]) -> dict:
    if not isinstance(block, dict):
        die(f"{label} must be an object")
    block_type = require_text_value(block.get("type"), f"{label}.type")
    if block_type == "paragraph":
        return {"type": block_type, "text": require_text_value(block.get("text"), f"{label}.text")}
    if block_type == "heading":
        level = block.get("level")
        if level not in (2, 3):
            die(f"{label}.level must be 2 or 3; article H1 is generated by the template")
        heading_id = require_text_value(block.get("id"), f"{label}.id")
        if not SLUG_RE.fullmatch(heading_id):
            die(f"{label}.id must be a lowercase slug")
        return {
            "type": block_type,
            "level": level,
            "id": heading_id,
            "text": require_text_value(block.get("text"), f"{label}.text"),
        }
    if block_type == "list":
        style = block.get("style")
        if style not in ("unordered", "ordered"):
            die(f"{label}.style must be unordered or ordered")
        items = require_strings(block, "items", label, 1)
        return {"type": block_type, "style": style, "items": items}
    if block_type == "table":
        caption = require_text_value(block.get("caption"), f"{label}.caption")
        headers = require_strings(block, "headers", label, 2)
        rows = block.get("rows")
        if not isinstance(rows, list) or not rows:
            die(f"{label}.rows must be a non-empty list")
        normalized_rows = []
        for row_index, row in enumerate(rows):
            if not isinstance(row, list) or len(row) != len(headers):
                die(f"{label}.rows[{row_index}] must have exactly {len(headers)} cells")
            normalized_rows.append(
                [require_text_value(cell, f"{label}.rows[{row_index}][{cell_index}]")
                 for cell_index, cell in enumerate(row)]
            )
        return {"type": block_type, "caption": caption, "headers": headers, "rows": normalized_rows}
    if block_type == "callout":
        tone = block.get("tone", "note")
        if tone not in ("note", "caution"):
            die(f"{label}.tone must be note or caution")
        return {
            "type": block_type,
            "tone": tone,
            "title": require_text_value(block.get("title"), f"{label}.title"),
            "text": require_text_value(block.get("text"), f"{label}.text"),
        }
    if block_type == "source_note":
        ids = require_id_list(block.get("source_ids"), f"{label}.source_ids", 1)
        unknown = set(ids) - source_ids
        if unknown:
            die(f"{label} refers to unknown sources: {', '.join(sorted(unknown))}")
        return {
            "type": block_type,
            "text": require_text_value(block.get("text"), f"{label}.text"),
            "source_ids": ids,
        }
    die(f"{label}.type is unsupported: {block_type}")


def validate_article(path: Path, locale_code: str, known_topics: set[str]) -> dict:
    article = load_json(path)
    label = f"{locale_code} article {path.name}"
    if require_text_value(article.get("locale"), f"{label}.locale") != locale_code:
        die(f"{label} locale does not match its folder")
    content_id = require_text_value(article.get("content_id"), f"{label}.content_id")
    if not ID_RE.fullmatch(content_id):
        die(f"{label}.content_id is invalid")
    translation_of = require_text_value(article.get("translation_of"), f"{label}.translation_of")
    if translation_of != content_id:
        die(f"{label}.translation_of must equal the shared content_id")
    slug = require_text_value(article.get("slug"), f"{label}.slug")
    if not SLUG_RE.fullmatch(slug):
        die(f"{label}.slug is invalid")
    if "status" in article:
        die(f"{label} still contains the obsolete article status field; remove it")
    robots_policy = article.get("robots", "inherit")
    if robots_policy not in ("inherit", "index", "noindex"):
        die(f"{label}.robots must be inherit, index, or noindex")
    topic_id = require_text_value(article.get("topic_id"), f"{label}.topic_id")
    if topic_id not in known_topics:
        die(f"{label} refers to unknown topic {topic_id}")

    required_fields = (
        "seo_title", "meta_description", "h1", "dek", "answer_first",
    )
    for key in required_fields:
        require_text_value(article.get(key), f"{label}.{key}")
    if "date_published" in article or "date_modified" in article:
        die(f"{label} contains obsolete article publication date fields; remove them")

    source_records = article.get("sources")
    claims = article.get("claims")
    if not isinstance(source_records, list) or not source_records:
        die(f"{label}.sources must be a non-empty list")
    if not isinstance(claims, list) or not claims:
        die(f"{label}.claims must be a non-empty list")
    sources: list[dict] = []
    source_id_values: list[str] = []
    for index, source in enumerate(source_records):
        source_label = f"{label}.sources[{index}]"
        if not isinstance(source, dict):
            die(f"{source_label} must be an object")
        source_id = require_text_value(source.get("source_id"), f"{source_label}.source_id")
        if not ID_RE.fullmatch(source_id) or source_id in source_id_values:
            die(f"{source_label}.source_id is invalid or duplicated")
        url = require_text_value(source.get("url"), f"{source_label}.url")
        if not re.fullmatch(r"https://[^\s]+", url, flags=re.IGNORECASE):
            die(f"{source_label}.url must be an HTTPS URL")
        published_at = validate_date(source.get("published_at"), f"{source_label}.published_at")
        accessed_at = validate_date(source.get("accessed_at"), f"{source_label}.accessed_at", True)
        supports = require_text_value(source.get("supports"), f"{source_label}.supports")
        limitations = require_text_value(source.get("limitations"), f"{source_label}.limitations")
        if locale_code.lower() == "zh-tw":
            for field_name, field_value in (("supports", supports), ("limitations", limitations)):
                if not re.search(r"[\u3400-\u4dbf\u4e00-\u9fff]", field_value):
                    die(
                        f"{source_label}.{field_name} must be written in Traditional Chinese "
                        "for zh-TW article pages"
                    )
        sources.append({
            "source_id": source_id,
            "title": require_text_value(source.get("title"), f"{source_label}.title"),
            "publisher": require_text_value(source.get("publisher"), f"{source_label}.publisher"),
            "source_type": require_text_value(source.get("source_type"), f"{source_label}.source_type"),
            "url": url,
            "published_at": published_at,
            "accessed_at": accessed_at,
            "supports": supports,
            "limitations": limitations,
        })
        source_id_values.append(source_id)

    source_ids = require_id_list(article.get("source_ids"), f"{label}.source_ids", 1)
    if source_ids != source_id_values:
        die(
            f"{label}.source_ids must match the source records in the same order; "
            "this order defines the visible reference numbers"
        )
    source_id_set = set(source_ids)

    normalized_claims: list[dict] = []
    claim_id_values: list[str] = []
    for index, claim in enumerate(claims):
        claim_label = f"{label}.claims[{index}]"
        if not isinstance(claim, dict):
            die(f"{claim_label} must be an object")
        claim_id = require_text_value(claim.get("claim_id"), f"{claim_label}.claim_id")
        if not ID_RE.fullmatch(claim_id) or claim_id in claim_id_values:
            die(f"{claim_label}.claim_id is invalid or duplicated")
        risk_level = claim.get("risk_level")
        if risk_level not in ("GREEN", "YELLOW", "RED"):
            die(f"{claim_label}.risk_level must be GREEN, YELLOW, or RED")
        claim_source_ids = require_id_list(claim.get("source_ids"), f"{claim_label}.source_ids", 1)
        if set(claim_source_ids) - source_id_set:
            die(f"{claim_label} refers to a source not declared in the article")
        normalized_claims.append({
            "claim_id": claim_id,
            "text": require_text_value(claim.get("text"), f"{claim_label}.text"),
            "risk_level": risk_level,
            "source_ids": claim_source_ids,
            "supports": require_text_value(claim.get("supports"), f"{claim_label}.supports"),
            "limitations": require_text_value(claim.get("limitations"), f"{claim_label}.limitations"),
        })
        claim_id_values.append(claim_id)

    claim_ids = require_id_list(article.get("claim_ids"), f"{label}.claim_ids", 1)
    if set(claim_ids) != set(claim_id_values):
        die(f"{label}.claim_ids must match the claim records")
    used_source_ids = {source_id for claim in normalized_claims for source_id in claim["source_ids"]}
    if used_source_ids != source_id_set:
        die(f"{label} has source records not linked to any Claim")

    raw_blocks = article.get("content_blocks")
    if not isinstance(raw_blocks, list) or not raw_blocks:
        die(f"{label}.content_blocks must be a non-empty list")
    blocks = [
        validate_article_block(block, f"{label}.content_blocks[{index}]", source_id_set)
        for index, block in enumerate(raw_blocks)
    ]
    source_note_ids = {
        source_id
        for block in blocks if block["type"] == "source_note"
        for source_id in block["source_ids"]
    }
    if not source_note_ids:
        die(f"{label} must include at least one visible source_note near the relevant article content")
    uncited_sources = source_id_set - source_note_ids
    if uncited_sources:
        die(
            f"{label} sources must be cited in a visible source_note block: "
            + ", ".join(sorted(uncited_sources))
        )
    heading_ids = [block["id"] for block in blocks if block["type"] == "heading"]
    if len(heading_ids) != len(set(heading_ids)):
        die(f"{label} contains duplicate heading ids")
    if not any(block["type"] == "heading" and block["level"] == 2 for block in blocks):
        die(f"{label} needs at least one H2 heading for article structure")

    related_articles = article.get("related_articles", [])
    related_topics = article.get("related_topic_ids", [])
    if not isinstance(related_articles, list) or any(not isinstance(x, str) or not SLUG_RE.fullmatch(x) for x in related_articles):
        die(f"{label}.related_articles must be a list of article slugs")
    if len(related_articles) != len(set(related_articles)):
        die(f"{label}.related_articles contains duplicates")
    related_topic_ids = require_id_list(related_topics, f"{label}.related_topic_ids", 0)
    if topic_id not in related_topic_ids:
        related_topic_ids.insert(0, topic_id)
    if set(related_topic_ids) - known_topics:
        die(f"{label}.related_topic_ids contains an unknown topic")

    return {
        **article,
        "content_id": content_id,
        "translation_of": translation_of,
        "slug": slug,
        "topic_id": topic_id,
        "source_ids": source_ids,
        "claim_ids": claim_ids,
        "sources": sources,
        "claims": normalized_claims,
        "content_blocks": blocks,
        "related_articles": related_articles,
        "related_topic_ids": related_topic_ids,
    }


def article_block_signature(blocks: list[dict]) -> list[tuple]:
    signature = []
    for block in blocks:
        kind = block["type"]
        if kind == "heading":
            signature.append((kind, block["level"], block["id"]))
        elif kind == "list":
            signature.append((kind, block["style"], len(block["items"])))
        elif kind == "table":
            signature.append((kind, len(block["headers"]), len(block["rows"])))
        elif kind == "source_note":
            signature.append((kind, tuple(block["source_ids"])))
        else:
            signature.append((kind,))
    return signature


def load_articles(locale_code: str, known_topics: set[str]) -> list[dict]:
    folder = SOURCE / "content" / locale_code.lower() / "articles"
    if not folder.exists():
        return []
    paths = sorted(path for path in folder.glob("*.json") if path.is_file())
    articles = []
    for path in paths:
        try:
            raw = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            die(f"file is not valid UTF-8 {path.relative_to(ROOT)}: {exc}")
        if not raw.strip():
            note_gap(f"skipping empty article slot {path.relative_to(ROOT).as_posix()}")
            continue
        articles.append(validate_article(path, locale_code, known_topics))
    slugs = [article["slug"] for article in articles]
    content_ids = [article["content_id"] for article in articles]
    if len(slugs) != len(set(slugs)) or len(content_ids) != len(set(content_ids)):
        die(f"{locale_code} article slugs and content_ids must be unique")
    for article in articles:
        if article["slug"] in article["related_articles"]:
            die(f"article {article['content_id']} links to itself")
    loaded_paths = [
        path for path in paths
        if path.read_text(encoding="utf-8").strip()
    ]
    for path, article in zip(loaded_paths, articles):
        if path.stem != article["slug"]:
            die(f"{locale_code} article filename must match its slug: {path.name}")
    return articles


def validate_bilingual_articles(en_articles: list[dict], zh_articles: list[dict]) -> set[str]:
    """Check complete pairs. A missing language is a gap: render the side that exists."""
    en_by_id = {article["content_id"]: article for article in en_articles}
    zh_by_id = {article["content_id"]: article for article in zh_articles}
    paired = set(en_by_id) & set(zh_by_id)
    for content_id in sorted(set(en_by_id) - paired):
        article = en_by_id[content_id]
        note_gap(
            f"article {content_id} ({article['slug']}) has no zh-TW counterpart; "
            "rendering en-US only and keeping it out of the sitemap"
        )
    for content_id in sorted(set(zh_by_id) - paired):
        article = zh_by_id[content_id]
        note_gap(
            f"article {content_id} ({article['slug']}) has no en-US counterpart; "
            "rendering zh-TW only and keeping it out of the sitemap"
        )

    for content_id in sorted(paired):
        en = en_by_id[content_id]
        zh = zh_by_id[content_id]
        if en["slug"] != zh["slug"] or en["topic_id"] != zh["topic_id"]:
            die(f"article {content_id} slug or topic differs between languages")
        if en.get("robots", "inherit") != zh.get("robots", "inherit"):
            die(f"article {content_id} robots policy differs between languages")
        if en["claim_ids"] != zh["claim_ids"] or en["source_ids"] != zh["source_ids"]:
            die(f"article {content_id} Claim or Source identifiers differ between languages")
        if article_block_signature(en["content_blocks"]) != article_block_signature(zh["content_blocks"]):
            die(f"article {content_id} content block structure differs between languages")
        if en["related_articles"] != zh["related_articles"] or en["related_topic_ids"] != zh["related_topic_ids"]:
            die(f"article {content_id} related links differ between languages")

        en_sources = {source["source_id"]: source for source in en["sources"]}
        zh_sources = {source["source_id"]: source for source in zh["sources"]}
        for source_id in en_sources:
            a, b = en_sources[source_id], zh_sources[source_id]
            for key in ("url", "publisher", "source_type", "published_at", "accessed_at"):
                if a[key] != b[key]:
                    die(f"article {content_id} source {source_id} field {key} differs between languages")
        en_claims = {claim["claim_id"]: claim for claim in en["claims"]}
        zh_claims = {claim["claim_id"]: claim for claim in zh["claims"]}
        for claim_id in en_claims:
            if en_claims[claim_id]["source_ids"] != zh_claims[claim_id]["source_ids"] or en_claims[claim_id]["risk_level"] != zh_claims[claim_id]["risk_level"]:
                die(f"article {content_id} claim {claim_id} evidence mapping differs between languages")

    return set(en_by_id) | set(zh_by_id)


def source_number_map(sources: list[dict]) -> dict[str, int]:
    """Return the single canonical numbering used by every article citation."""
    return {source["source_id"]: index + 1 for index, source in enumerate(sources)}


def render_article_blocks(
    blocks: list[dict], sources: list[dict], source_label: str, page_links: Links
) -> tuple[str, list[dict]]:
    rendered: list[str] = []
    headings: list[dict] = []
    source_numbers = source_number_map(sources)
    for block in blocks:
        kind = block["type"]
        if kind == "paragraph":
            rendered.append(f'<p>{esc(block["text"])}</p>')
        elif kind == "heading":
            level = block["level"]
            headings.append({"id": block["id"], "text": block["text"], "level": level})
            rendered.append(f'<h{level} class="fw-bold mt-4 mb-3" id="{esc(block["id"])}">{esc(block["text"])}</h{level}>')
        elif kind == "list":
            tag = "ol" if block["style"] == "ordered" else "ul"
            items = "".join(f'<li class="mb-2">{esc(item)}</li>' for item in block["items"])
            rendered.append(f'<{tag} class="mb-4 ps-4">{items}</{tag}>')
        elif kind == "table":
            heads = "".join(f'<th scope="col" class="p-3">{esc(item)}</th>' for item in block["headers"])
            rows = []
            for row in block["rows"]:
                cells = "".join(f'<td class="p-3">{esc(item)}</td>' for item in row)
                rows.append(f"<tr>{cells}</tr>")
            rendered.append(
                '<div class="table-responsive bg-white border rounded-1 mb-4">'
                '<table class="table table-bordered align-middle mb-0 site-table">'
                f'<caption class="caption-top px-3 pt-3 text-start">{esc(block["caption"])}</caption>'
                f'<thead><tr>{heads}</tr></thead><tbody>{"".join(rows)}</tbody>'
                '</table></div>'
            )
        elif kind == "callout":
            style = "limit-note" if block["tone"] == "caution" else "answer-panel"
            rendered.append(
                f'<aside class="{style} p-4 my-4" role="note">'
                f'<h3 class="h5 fw-bold mb-2">{esc(block["title"])}</h3>'
                f'<p class="mb-0">{esc(block["text"])}</p></aside>'
            )
        elif kind == "source_note":
            reference_links = " ".join(
                f'<a class="source-reference" href="{esc(page_links.anchor("source-" + source_id))}"'
                f' aria-label="{esc(source_label)} {source_numbers[source_id]}">'
                f'{esc(source_label)} [{source_numbers[source_id]}]</a>'
                for source_id in block["source_ids"]
            )
            rendered.append(
                '<p class="small text-secondary border-start ps-3 my-3">'
                f'{esc(block["text"])} {reference_links}</p>'
            )
    return "\n".join(rendered), headings


def render_article_references(article: dict, chrome: dict, page_links: Links) -> tuple[str, str]:
    source_numbers = source_number_map(article["sources"])
    claim_items = []
    for claim in article["claims"]:
        refs = " ".join(
            f'<a class="source-reference" href="{esc(page_links.anchor("source-" + source_id))}"'
            f' aria-label="{esc(chrome["article_source_reference"])} {source_numbers[source_id]}">[{source_numbers[source_id]}]</a>'
            for source_id in claim["source_ids"]
        )
        claim_items.append(
            f'<li class="border-bottom py-3" id="claim-{esc(claim["claim_id"])}">'
            f'<p class="mb-2">{esc(claim["text"])}</p>'
            f'<p class="small text-secondary mb-0">{esc(chrome["article_evidence_label"])}: {refs}</p>'
            '</li>'
        )
    claims_html = (
        f'<section class="mt-5" aria-labelledby="article-claims-title">'
        f'<h2 class="h3 fw-bold mb-3" id="article-claims-title">{esc(chrome["article_claims_title"])}</h2>'
        f'<ul class="list-unstyled mb-0">{"".join(claim_items)}</ul></section>'
    )

    source_items = []
    for source in article["sources"]:
        published = (
            f'<span>{esc(chrome["article_source_published"])}: '
            f'<time datetime="{esc(source["published_at"])}">{esc(source["published_at"])}</time></span>'
            if source["published_at"] else ""
        )
        source_number = source_numbers[source["source_id"]]
        source_items.append(
            f'<li class="border-bottom py-3" id="source-{esc(source["source_id"])}">'
            f'<h3 class="h5 fw-bold mb-1"><span class="source-number" aria-label="{esc(chrome["article_source_reference"])} {source_number}">[{source_number}]</span> '
            f'<span>{esc(source["title"])}</span></h3>'
            f'<p class="small text-secondary mb-2">{esc(source["publisher"])} · {esc(source["source_type"])}</p>'
            f'<p class="small mb-1">{esc(chrome["article_source_supports"])}: {esc(source["supports"])}</p>'
            f'<p class="small mb-1">{esc(chrome["article_source_limitations"])}: {esc(source["limitations"])}</p>'
            f'<p class="small text-secondary mb-0">{published} '
            f'{esc(chrome["article_source_accessed"])}: '
            f'<time datetime="{esc(source["accessed_at"])}">{esc(source["accessed_at"])}</time></p>'
            '</li>'
        )
    references_template = (TEMPLATES / "partials" / "article-references.html").read_text(encoding="utf-8")
    references_html = fill(
        references_template,
        {
            "REFERENCES_TITLE": esc(chrome["article_references_title"]),
            "REFERENCE_ITEMS": "".join(source_items),
        },
    )
    return claims_html, references_html


def shell(
    *,
    chrome: dict,
    locale: dict,
    enabled: list[dict],
    brand: str,
    tagline: str,
    nav: list[dict],
    about_nav: dict,
    logo: str,
    support_block: str,
    report_url: str,
    year: str,
    content_path: str,
    use_base: bool,
    locale_paths: dict[str, str] | None = None,
) -> tuple[str, str, Links]:
    here = localized(locale["path"], content_path)
    links = Links(here, use_base)
    nav_items = []
    explore_links = []
    for item in nav:
        target = localized(locale["path"], f"/{item['slug']}/")
        href = links.to(target)
        label = esc(item["label"])
        current = target == here
        active = ' active" aria-current="page"' if current else '"'
        nav_items.append(f'<li class="nav-item"><a class="nav-link py-2{active} href="{href}">{label}</a></li>')
        explore_links.append(f'<li><a class="d-inline-block py-1" href="{href}">{label}</a></li>')
    about_target = localized(locale["path"], f"/{about_nav['slug']}/")
    about_href = links.to(about_target)
    about_link = f'<li><a class="d-inline-block py-1" href="{about_href}">{esc(about_nav["label"])}</a></li>'
    report_problem_link = report_problem_markup(chrome, report_url)
    lang_items = []
    for candidate in enabled:
        if locale_paths is None:
            candidate_path = content_path
        elif candidate["code"] in locale_paths:
            candidate_path = locale_paths[candidate["code"]]
        else:
            # Empty translation slot: keep the switcher usable instead of linking to a missing page.
            candidate_path = "/"
        target = localized(candidate["path"], candidate_path)
        href = links.to(target)
        name = esc(candidate["native_name"])
        lang = esc(candidate["html_lang"])
        if candidate["code"] == locale["code"]:
            lang_items.append(f'<li><span class="dropdown-item active" aria-current="true" lang="{lang}">{name}</span></li>')
        else:
            lang_items.append(
                f'<li><a class="dropdown-item" href="{href}" hreflang="{lang}" lang="{lang}">{name}</a></li>'
            )
    header = render_header(chrome, locale, brand, links, logo, "\n".join(nav_items), "\n".join(lang_items))
    footer = render_footer(
        chrome,
        locale,
        brand,
        tagline,
        links,
        logo,
        "\n".join(explore_links),
        about_link,
        report_problem_link,
        support_block,
        year,
    )
    return header, footer, links


def validate_content_inventory(locale_code: str, nav_items: list[dict]) -> None:
    """Reject unreferenced page data and unexpected files that the builder would ignore."""
    content_root = SOURCE / "content" / locale_code.lower()
    pages_dir = content_root / "pages"
    expected_pages = {"home.json", "about.json"} | {f"{item['slug']}.json" for item in nav_items}
    if not pages_dir.is_dir():
        die(f"missing content pages directory: {pages_dir.relative_to(ROOT)}")
    actual_page_entries = {item.name for item in pages_dir.iterdir()}
    if actual_page_entries != expected_pages:
        missing = expected_pages - actual_page_entries
        unexpected = actual_page_entries - expected_pages
        details = []
        if missing:
            details.append("missing " + ", ".join(sorted(missing)))
        if unexpected:
            details.append("unexpected " + ", ".join(sorted(unexpected)))
        die(f"{locale_code} page data inventory mismatch: {'; '.join(details)}")

    articles_dir = content_root / "articles"
    if not articles_dir.is_dir():
        die(f"missing articles directory: {articles_dir.relative_to(ROOT)}")
    unexpected_article_files = [
        item.name for item in articles_dir.iterdir()
        if not (item.is_file() and item.suffix.lower() == ".json")
    ]
    if unexpected_article_files:
        die(
            f"{locale_code} articles directory contains unsupported entries: "
            + ", ".join(sorted(unexpected_article_files))
        )


def validate_report_problem_url(raw: object) -> str:
    """Allow one GitHub Issues URL as the site's contact-form substitute."""
    if not isinstance(raw, str) or not REPORT_PROBLEM_URL_RE.fullmatch(raw):
        die(
            "site.json report_problem_url must be https://github.com/<owner>/<repo>/issues "
            "with no query, fragment, or trailing slash"
        )
    return raw


def report_problem_markup(chrome: dict, report_url: str) -> str:
    """Footer link that stands in for a contact form. Opens the issue tracker in a new tab."""
    return (
        f'<li><a class="d-inline-block py-1" href="{esc(report_url)}" '
        f'rel="noopener noreferrer" target="_blank">{esc(chrome["report_problem"])}'
        f'<span class="visually-hidden"> {esc(chrome["new_tab"])}</span></a></li>'
    )


def adsense_integration(publisher_id: str, enabled: bool) -> tuple[str, str]:
    """Return the exact AdSense loader tag and ads.txt row from site config."""
    if not isinstance(enabled, bool):
        die("site.json ads_enabled must be a boolean")
    if not isinstance(publisher_id, str):
        die("site.json adsense_publisher_id must be a string")
    publisher_id = publisher_id.strip()
    if not enabled:
        if publisher_id and not ADSENSE_PUB_ID_RE.fullmatch(publisher_id):
            die("site.json adsense_publisher_id must use ca-pub- followed by 16 digits")
        return "", ""
    if not ADSENSE_PUB_ID_RE.fullmatch(publisher_id):
        die("site.json ads_enabled is true but adsense_publisher_id is missing or invalid")

    script = (
        f'<script async src="{ADSENSE_SCRIPT_URL}?client={esc(publisher_id)}" '
        'crossorigin="anonymous"></script>'
    )
    ads_txt = (
        f"google.com, {publisher_id.removeprefix('ca-')}, DIRECT, "
        f"{ADSENSE_AUTHORITY_ID}\n"
    )
    return script, ads_txt


def load_google_site_verification() -> str:
    """Read site.json google_site_verification. Empty value emits no meta tag."""
    site = load_json(CONFIG / "site.json")
    token = site.get("google_site_verification", "")
    if not isinstance(token, str):
        die("site.json google_site_verification must be a string")
    token = token.strip()
    if not token:
        return ""
    if not re.fullmatch(r"[A-Za-z0-9_-]{8,128}", token):
        die(
            "site.json google_site_verification must be the Search Console content value, "
            "or an empty string to omit the meta tag"
        )
    return f'<meta name="google-site-verification" content="{esc(token)}">'


def load_analytics() -> tuple[str, str]:
    """Read PreservedConfig/analytics.json and emit the site's analytics snippet."""
    path = CONFIG / "analytics.json"
    if not path.exists():
        return "", ""
    data = load_json(path)
    measurement = data.get("measurement_id", "")
    container = data.get("container_id", "")
    if not isinstance(measurement, str) or not isinstance(container, str):
        die("analytics.json measurement_id and container_id must be strings")
    measurement = measurement.strip()
    container = container.strip()
    if measurement and (
        not GA4_ID_RE.fullmatch(measurement) or re.fullmatch(r"G-X+", measurement, flags=re.IGNORECASE)
    ):
        die(
            "analytics.json measurement_id must be a GA4 ID such as G-AB12CD34EF, "
            "or an empty string"
        )
    if container and not GTM_ID_RE.fullmatch(container):
        die(
            "analytics.json container_id must be a GTM container ID such as GTM-T3PF2974, "
            "or an empty string"
        )
    if not container:
        return "", ""
    inline = (
        "\n"
        "  window.dataLayer = window.dataLayer || [];\n"
        "  function gtag(){dataLayer.push(arguments);}\n"
        "  gtag('js', new Date());\n"
    )
    html = (
        f'<script async src="https://www.googletagmanager.com/gtm.js?id={esc(container)}"></script>\n'
        f"<script>{inline}</script>"
    )
    return html, inline


def main() -> None:
    self_check_links()
    if not CONFIG.is_dir():
        die("missing PreservedConfig directory; restore the site's preserved configuration before building")
    legacy_config = SOURCE / "config"
    if legacy_config.exists():
        print("WARNING: Source/config is obsolete and ignored; PreservedConfig is the only active settings location.")
    site = load_json(CONFIG / "site.json")
    validate_framework_assets(site)
    ads_enabled = site.get("ads_enabled", False)
    adsense_script, ads_txt_content = adsense_integration(
        site.get("adsense_publisher_id", ""), ads_enabled
    )
    analytics_script, analytics_inline = load_analytics()
    report_url = validate_report_problem_url(site.get("report_problem_url"))
    locales_doc = load_json(CONFIG / "locales.json")
    navigation = load_json(CONFIG / "navigation.json")
    support = load_json(CONFIG / "support.json")
    deployment_status = site.get("deployment_status")
    if deployment_status not in ("prototype-noindex", "production-index"):
        die("site.json deployment_status must be prototype-noindex or production-index")

    configured_base_url = site.get("base_url", "")
    base_url = validate_site_url(configured_base_url, deployment_status)
    if deployment_status == "production-index" and not base_url:
        die(
            "site.json base_url must be set to the official Production HTTPS origin "
            "(https://why-homes-behave.pages.dev); use prototype-noindex only for local previews"
        )
    names = site.get("brand", {}).get("name", {})
    taglines = site.get("tagline", {})
    if not isinstance(names, dict) or not isinstance(taglines, dict):
        die("site.json brand names and taglines are required")
    for code in ("en-US", "zh-TW"):
        if not str(names.get(code, "")).strip() or not str(taglines.get(code, "")).strip():
            die(f"site.json is missing the {code} brand name or tagline")
    enabled = []
    for locale in locales_doc.get("locales", []):
        if locale.get("code") == "ja" and locale.get("enabled"):
            die("Japanese is not part of this build")
        if locale.get("enabled"):
            if locale.get("code") not in ("en-US", "zh-TW"):
                die(f"unsupported locale {locale.get('code')}")
            enabled.append(locale)
    if [item["code"] for item in enabled] != ["en-US", "zh-TW"]:
        die("enabled locales must be en-US then zh-TW")

    identity = None
    about_identity = None
    bundles = []
    for locale in enabled:
        code = locale["code"]
        nav = navigation.get(code)
        if not isinstance(nav, list) or not nav:
            die(f"navigation.json is missing {code}")
        for item in nav:
            if not isinstance(item, dict):
                die(f"{code} navigation item must be an object")
            require_text(item, "label", f"{code} navigation")
            item_id = require_text(item, "id", f"{code} navigation")
            slug = require_text(item, "slug", f"{code} navigation")
            if not SLUG_RE.fullmatch(item_id) or not SLUG_RE.fullmatch(slug):
                die(f"{code} navigation id or slug is invalid")
        pair = [(item["id"], item["slug"]) for item in nav]
        nav_ids = [item["id"] for item in nav]
        nav_slugs = [item["slug"] for item in nav]
        if len(nav_ids) != len(set(nav_ids)):
            die(f"{code} navigation contains duplicate ids")
        if len(nav_slugs) != len(set(nav_slugs)):
            die(f"{code} navigation contains duplicate slugs")
        validate_content_inventory(code, nav)
        if identity is None:
            identity = pair
        elif pair != identity:
            die("navigation ids and slugs must match across locales")
        about_nav = navigation.get("footer", {}).get(code)
        if not isinstance(about_nav, dict):
            die(f"navigation.json is missing the About link for {code}")
        require_text(about_nav, "label", f"{code} About navigation")
        about_id = require_text(about_nav, "id", f"{code} About navigation")
        about_slug = require_text(about_nav, "slug", f"{code} About navigation")
        if (about_id, about_slug) != ("about", "about"):
            die(f"{code} footer navigation must point to the About page")
        if about_identity is None:
            about_identity = (about_id, about_slug)
        elif (about_id, about_slug) != about_identity:
            die("About navigation must match across locales")
        chrome = load_json(SOURCE / "content" / code.lower() / "chrome.json")
        for key in (
            "skip",
            "nav_label",
            "menu_label",
            "lang_label",
            "explore_heading",
            "site_heading",
            "report_problem",
            "support_title",
            "support_kofi",
            "support_crypto",
            "crypto_heading",
            "disclaimer_title",
            "footer_disclaimer",
            "new_tab",
            "not_found_title",
            "not_found_body",
            "not_found_cta",
            "not_found_description",
            "home_label",
            "breadcrumb_label",
            "short_answer",
            "article_on_this_page",
            "article_related_topics",
            "article_related_articles",
            "article_claims_title",
            "article_references_title",
            "article_evidence_label",
            "article_source_published",
            "article_source_accessed",
            "article_source_supports",
            "article_source_limitations",
            "article_disclaimer_title",
            "article_disclaimer",
            "article_source_reference",
            "topic_articles_title",
        ):
            require_text(chrome, key, f"{code} chrome")
        if code == "zh-TW" and not chrome["footer_disclaimer"].startswith("本站資料僅供教育學習參考。"):
            die("zh-TW footer_disclaimer must start with '本站資料僅供教育學習參考。'")
        home = load_json(SOURCE / "content" / code.lower() / "pages" / "home.json")
        require_text(home, "topic_link", f"{code} home")
        topics = []
        for item in nav:
            path = SOURCE / "content" / code.lower() / "pages" / f"{item['slug']}.json"
            topics.append(load_topic(path, item))
        known = {item["id"] for item in nav}
        for topic in topics:
            for related in topic["related"]:
                if related not in known:
                    die(f"{code} {topic['slug']} related topic {related} is unknown")
        articles = load_articles(code, known)
        about_page = load_about_page(code)
        bundles.append({"locale": locale, "nav": nav, "about_nav": about_nav, "chrome": chrome, "home": home, "topics": topics, "articles": articles, "about_page": about_page})

    validate_about_page_pair(bundles[0]["about_page"], bundles[1]["about_page"])

    en_topics = {topic["id"]: topic for topic in bundles[0]["topics"]}
    zh_topics = {topic["id"]: topic for topic in bundles[1]["topics"]}
    for topic_id, topic in en_topics.items():
        other = zh_topics[topic_id]
        if topic["anchors"] != other["anchors"]:
            die(f"{topic['slug']} question anchors differ between languages")
        if len(topic["table_rows"]) != len(other["table_rows"]) or len(topic["table_headers"]) != len(other["table_headers"]):
            die(f"{topic['slug']} tables differ in shape between languages")
        if topic["related"] != other["related"]:
            die(f"{topic['slug']} related topics differ between languages")

    publish_ids = validate_bilingual_articles(
        bundles[0]["articles"], bundles[1]["articles"]
    )
    for bundle in bundles:
        bundle["available_articles"] = [
            article for article in bundle["articles"]
            if article["content_id"] in publish_ids
        ]
        bundle["articles_by_slug"] = {
            article["slug"]: article for article in bundle["available_articles"]
        }

    validate_support_root(support)
    entries = crypto_entries(support)
    show_support = support_is_visible(support)
    enabled_locale_codes = [item["code"] for item in enabled]
    kofi = kofi_settings(support, enabled_locale_codes)
    logo = (TEMPLATES / "partials" / "logo.svg").read_text(encoding="utf-8").strip()
    build_date = date.today()
    year = str(build_date.year)
    sitemap_changefreq = site.get("sitemap_changefreq", "weekly")
    if sitemap_changefreq not in SITEMAP_CHANGEFREQS:
        die("site.json sitemap_changefreq must be one of: " + ", ".join(SITEMAP_CHANGEFREQS))
    robots = "noindex, nofollow" if deployment_status == "prototype-noindex" else "index, follow"
    home_template = (TEMPLATES / "home.html").read_text(encoding="utf-8")
    topic_template = (TEMPLATES / "topic.html").read_text(encoding="utf-8")
    article_template = (TEMPLATES / "article.html").read_text(encoding="utf-8")
    about_template = (TEMPLATES / "about.html").read_text(encoding="utf-8")
    breadcrumb_template = (TEMPLATES / "partials" / "breadcrumb.html").read_text(encoding="utf-8")
    missing_template = (TEMPLATES / "not-found.html").read_text(encoding="utf-8")
    pages: list[tuple[Path, str]] = []
    seo_seen = {
        code: {"titles": {}, "descriptions": {}}
        for code in ("en-US", "zh-TW")
    }
    locale_by_code = {bundle["locale"]["code"]: bundle["locale"] for bundle in bundles}
    articles_by_locale = {
        bundle["locale"]["code"]: {
            article["content_id"]: article for article in bundle["available_articles"]
        }
        for bundle in bundles
    }

    for bundle in bundles:
        locale = bundle["locale"]
        code = locale["code"]
        nav = bundle["nav"]
        about_nav = bundle["about_nav"]
        about_page = bundle["about_page"]
        chrome = bundle["chrome"]
        home = bundle["home"]
        topics = bundle["topics"]
        locale_articles = bundle["available_articles"]
        articles_by_slug = bundle["articles_by_slug"]
        other = names["zh-TW" if code == "en-US" else "en-US"]
        brand = str(names[code]).strip()
        tagline = str(taglines[code]).strip()
        topics_by_id = {topic["id"]: topic for topic in topics}
        pillars = home.get("pillars")
        if not isinstance(pillars, list) or [item.get("id") for item in nav] != [item.get("id") for item in pillars]:
            die(f"{code} navigation ids must match pillar ids")
        kofi_label = kofi[code]
        support_copy = chrome["support_crypto"] if entries else chrome["support_kofi"]
        crypto_block = ""
        if entries:
            items = []
            for entry in entries:
                items.append(
                    '<div class="pt-3 mt-3 border-top border-light-subtle">'
                    f'<h3 class="h6 mb-1">{esc(entry["label"])}</h3>'
                    f'<code class="crypto-address d-block">{esc(entry["address"])}</code>'
                    "</div>"
                )
            crypto_block = (
                f'<div class="mt-3"><h3 class="h6 mb-0">{esc(chrome["crypto_heading"])}</h3>'
                + "".join(items)
                + "</div>"
            )
        shared = {
            "chrome": chrome,
            "locale": locale,
            "enabled": enabled,
            "brand": brand,
            "tagline": tagline,
            "nav": nav,
            "about_nav": about_nav,
            "logo": logo,
            "support_block": render_support_block(
                show_support,
                chrome,
                support_copy,
                kofi_widget(kofi_label, kofi["id"]) if show_support else "",
                crypto_block if show_support else "",
            ),
            "year": year,
            "report_url": report_url,
        }

        header, footer, links = shell(**shared, content_path="/", use_base=False)
        home_alternates = {
            locale_code: localized(locale_by_code[locale_code]["path"], "/")
            for locale_code in ("en-US", "zh-TW")
        }
        facts = ['<ul class="list-unstyled border-top mb-0">']
        for fact in home["facts"]:
            facts.append(
                '<li class="border-bottom py-3">'
                f'<p class="fact-label text-uppercase mb-1">{esc(fact["label"])}</p>'
                f'<p class="mb-0">{esc(fact["text"])}</p></li>'
            )
        facts.append("</ul>")
        pillar_html = []
        for pillar in pillars:
            slug = topics_by_id[pillar["id"]]["slug"]
            href = links.to(localized(locale["path"], f"/{slug}/"))
            pillar_html.append(
                f'<div class="col-md-4" id="{esc(pillar["id"])}">'
                '<div class="bg-white border rounded-1 p-4 h-100 d-flex flex-column">'
                f'{icon(pillar["icon"], "topic")}'
                f'<h3 class="h5 fw-bold mt-3 mb-2"><a class="topic-title-link" href="{href}">{esc(pillar["title"])}</a></h3>'
                f'<p class="mb-3">{esc(pillar["text"])}</p>'
                f'<a class="hero-cta text-decoration-underline link-offset-2 mt-auto" href="{href}">'
                f'{esc(home["topic_link"])} <span aria-hidden="true">→</span></a></div></div>'
            )
        question_html = []
        for question in home["questions"]:
            topic = topics_by_id.get(question["topic"])
            anchor = question.get("anchor")
            if topic is None or not isinstance(anchor, str) or anchor not in topic["anchors"]:
                die(f"{code} home question does not match a topic section")
            href = links.to(f'{localized(locale["path"], "/" + topic["slug"] + "/")}#{anchor}')
            question_html.append(
                '<div class="col-md-6 col-lg-4"><article class="question-card h-100 p-4 d-flex flex-column">'
                f'<p class="category-label mb-3">{esc(question["category"])}</p>'
                f'<h3 class="h5 fw-bold mb-3">{esc(question["title"])}</h3>'
                f'<p class="mb-4">{esc(question["text"])}</p>'
                f'<a class="hero-cta text-decoration-underline link-offset-2 mt-auto" href="{href}">'
                f'{esc(question["link"])} <span aria-hidden="true">→</span></a></article></div>'
            )
        main = fill(
            home_template,
            {
                "EYEBROW": esc(home["eyebrow"]),
                "H1": esc(home["h1"]),
                "TAGLINE": esc(tagline),
                "LEAD": esc(home["lead"]),
                "CTA": esc(home["cta"]),
                "CTA_HREF": esc(links.anchor("explore")),
                "ASIDE_TITLE": esc(home["aside_title"]),
                "ASIDE_BODY": esc(home["aside_body"]),
                "FACTS": "\n".join(facts),
                "PILLARS_TITLE": esc(home["pillars_title"]),
                "PILLARS": "\n".join(pillar_html),
                "QUESTIONS_TITLE": esc(home["questions_title"]),
                "QUESTIONS_INTRO": esc(home["questions_intro"]),
                "QUESTIONS": "\n".join(question_html),
            },
        )
        home_title, home_description = seo_fields(
            home, code, f"{code} homepage", seo_seen, brand
        )
        document = render_document(
            locale=locale,
            brand=brand,
            title=home_title,
            description=home_description,
            robots=robots,
            links=links,
            header=header,
            main=main,
            footer=footer,
            kofi=kofi,
            kofi_label=kofi_label,
            skip=chrome["skip"],
            use_base=False,
            content_path="/",
            adsense_script=adsense_script,
            analytics_script=analytics_script,
            alternate_routes=home_alternates,
            base_url=base_url,
            jsonld=[website_jsonld(
                brand, tagline, locale, indexable_url(base_url, robots, home_alternates[code])
            )],
        )
        check_page(document, code, brand, other, bool(entries), show_support, report_url)
        pages.append((output_path(locale["path"], "index.html"), document))

        for topic in topics:
            content_path = f"/{topic['slug']}/"
            topic_header, topic_footer, topic_links = shell(**shared, content_path=content_path, use_base=False)
            topic_alternates = {
                locale_code: localized(
                    locale_by_code[locale_code]["path"], f"/{topic['slug']}/"
                )
                for locale_code in ("en-US", "zh-TW")
            }
            questions = []
            for question in topic["questions"]:
                body = html_paragraphs(question["body"])
                questions.append(
                    f'<article class="col-lg-8 mb-5" id="{esc(question["anchor"])}">'
                    f'<h3 class="h4 fw-bold mb-3">{esc(question["title"])}</h3>'
                    '<div class="answer-panel p-3 p-md-4 mb-3">'
                    f'<p class="fact-label text-uppercase mb-2">{esc(chrome["short_answer"])}</p>'
                    f'<p class="mb-0">{esc(question["answer"])}</p></div>'
                    f"{body}</article>"
                )
            related = []
            for related_id in topic["related"]:
                related_topic = topics_by_id[related_id]
                label = next(item["label"] for item in nav if item["id"] == related_id)
                href = topic_links.to(localized(locale["path"], f"/{related_topic['slug']}/"))
                related.append(
                    f'<li class="col-md-6"><a class="hero-cta text-decoration-underline link-offset-2" href="{href}">{esc(label)} <span aria-hidden="true">→</span></a></li>'
                )
            topic_articles = [
                article for article in locale_articles
                if article["topic_id"] == topic["id"]
            ]
            topic_articles_html = ""
            if topic_articles:
                article_cards = []
                for article in topic_articles:
                    article_href = topic_links.to(
                        localized(locale["path"], f"/articles/{article['slug']}/")
                    )
                    article_cards.append(
                        '<li class="col-lg-6"><article class="border rounded-1 p-4 h-100">'
                        f'<h3 class="h5 fw-bold mb-2"><a class="text-decoration-underline link-offset-2" href="{article_href}">{esc(article["h1"])}</a></h3>'
                        f'<p class="mb-0">{esc(article["dek"])}</p>'
                        '</article></li>'
                    )
                topic_articles_html = (
                    '<section class="border-top py-5" aria-labelledby="topic-articles-title">'
                    '<div class="container-xl">'
                    f'<h2 class="fw-bold mb-4" id="topic-articles-title">{esc(chrome["topic_articles_title"])}</h2>'
                    f'<ul class="list-unstyled row g-3 mb-0">{"".join(article_cards)}</ul>'
                    '</div></section>'
                )
            breadcrumb = fill(
                breadcrumb_template,
                {
                    "BREADCRUMB_LABEL": esc(chrome["breadcrumb_label"]),
                    "HOME_HREF": topic_links.to(locale["path"]),
                    "HOME_LABEL": esc(chrome["home_label"]),
                    "CURRENT": esc(next(item["label"] for item in nav if item["id"] == topic["id"])),
                },
            )
            topic_main = fill(
                topic_template,
                {
                    "BREADCRUMB": breadcrumb,
                    "EYEBROW": esc(topic["eyebrow"]),
                    "H1": esc(topic["h1"]),
                    "LEAD": esc(topic["lead"]),
                    "INTRO": html_paragraphs(topic["intro"]),
                    "SCOPE_TITLE": esc(topic["scope_title"]),
                    "COVERS_TITLE": esc(topic["covers_title"]),
                    "COVERS": html_list(topic["covers"]),
                    "EXCLUDES_TITLE": esc(topic["excludes_title"]),
                    "EXCLUDES": html_list(topic["excludes"]),
                    "QUESTIONS_TITLE": esc(topic["questions_title"]),
                    "QUESTIONS_INTRO": esc(topic["questions_intro"]),
                    "QUESTIONS": "\n".join(questions),
                    "TOPIC_ARTICLES_SECTION": topic_articles_html,
                    "TABLE_TITLE": esc(topic["table_title"]),
                    "TABLE_INTRO": esc(topic["table_intro"]),
                    "TABLE_CAPTION": esc(topic["table_caption"]),
                    "TABLE": html_table(topic),
                    "SELECTION_TITLE": esc(topic["selection_title"]),
                    "SELECTION": html_paragraphs(topic["selection"]),
                    "LIMITS_TITLE": esc(topic["limits_title"]),
                    "LIMITS": html_paragraphs(topic["limits"]),
                    "RELATED_TITLE": esc(topic["related_title"]),
                    "RELATED": "".join(related),
                },
            )
            topic_title, topic_description = seo_fields(
                topic, code, f"{code} topic {topic['slug']}", seo_seen, brand
            )
            topic_doc = render_document(
                locale=locale,
                brand=brand,
                title=topic_title,
                description=topic_description,
                robots=robots,
                links=topic_links,
                header=topic_header,
                main=topic_main,
                footer=topic_footer,
                kofi=kofi,
                kofi_label=kofi_label,
                skip=chrome["skip"],
                use_base=False,
                content_path=content_path,
                adsense_script=adsense_script,
            analytics_script=analytics_script,
                alternate_routes=topic_alternates,
                base_url=base_url,
                jsonld=[breadcrumb_jsonld(
                    [(chrome["home_label"], locale["path"]),
                     (next(item["label"] for item in nav if item["id"] == topic["id"]), localized(locale["path"], content_path))],
                    base_url if indexable_url(base_url, robots, topic_alternates[code]) else "",
                )],
            )
            for anchor in topic["anchors"]:
                if f'id="{anchor}"' not in topic_doc:
                    die(f"{code} {topic['slug']} did not render #{anchor}")
            check_page(topic_doc, f"{code} {topic['slug']}", brand, other, bool(entries), show_support, report_url)
            pages.append((output_path(localized(locale["path"], content_path), "index.html"), topic_doc))

        content_path = f"/{about_page['slug']}/"
        about_header, about_footer, about_links = shell(
            **shared, content_path=content_path, use_base=False
        )
        about_alternates = {
            locale_code: localized(
                locale_by_code[locale_code]["path"], f"/{about_page['slug']}/"
            )
            for locale_code in ("en-US", "zh-TW")
        }
        breadcrumb = fill(
            breadcrumb_template,
            {
                "BREADCRUMB_LABEL": esc(chrome["breadcrumb_label"]),
                "HOME_HREF": about_links.to(locale["path"]),
                "HOME_LABEL": esc(chrome["home_label"]),
                "CURRENT": esc(about_nav["label"]),
            },
        )
        about_main = fill(
            about_template,
            {
                "BREADCRUMB": breadcrumb,
                "EYEBROW": esc(about_page["eyebrow"]),
                "H1": esc(about_page["h1"]),
                "DEK": esc(about_page["dek"]),
                "INTRO": html_paragraphs(about_page["intro"]),
                "SECTIONS": render_about_sections(about_page["sections"]),
            },
        )
        about_title, about_description = seo_fields(
            about_page, code, f"{code} About page", seo_seen, brand
        )
        about_doc = render_document(
            locale=locale,
            brand=brand,
            title=about_title,
            description=about_description,
            robots=robots,
            links=about_links,
            header=about_header,
            main=about_main,
            footer=about_footer,
            kofi=kofi,
            kofi_label=kofi_label,
            skip=chrome["skip"],
            use_base=False,
            content_path=content_path,
            adsense_script=adsense_script,
            analytics_script=analytics_script,
            alternate_routes=about_alternates,
            base_url=base_url,
            jsonld=[breadcrumb_jsonld(
                [(chrome["home_label"], locale["path"]), (about_nav["label"], localized(locale["path"], content_path))],
                base_url if indexable_url(base_url, robots, about_alternates[code]) else "",
            )],
        )
        for section_id in about_page["section_ids"]:
            if f'id="{section_id}"' not in about_doc:
                die(f"{code} About page is missing section {section_id}")
        check_page(about_doc, f"{code} About page", brand, other, bool(entries), show_support, report_url)
        pages.append((output_path(localized(locale["path"], content_path), "index.html"), about_doc))

        nav_by_id = {item["id"]: item for item in nav}
        for article in locale_articles:
            content_path = f"/articles/{article['slug']}/"
            translated: dict[str, str] = {}
            for locale_code, locale_articles_by_id in articles_by_locale.items():
                counterpart = locale_articles_by_id.get(article["content_id"])
                if counterpart is not None:
                    translated[locale_code] = f"/articles/{counterpart['slug']}/"
            has_translation = len(translated) == len(articles_by_locale)
            article_header, article_footer, article_links = shell(
                **shared, content_path=content_path, use_base=False, locale_paths=translated
            )
            topic = topics_by_id[article["topic_id"]]
            topic_label = nav_by_id[article["topic_id"]]["label"]
            topic_path = localized(locale["path"], f"/{topic['slug']}/")
            article_breadcrumb = (
                '<nav aria-label="' + esc(chrome["breadcrumb_label"]) + '">'
                '<ol class="breadcrumb mb-3">'
                f'<li class="breadcrumb-item"><a href="{article_links.to(locale["path"])}">{esc(chrome["home_label"])}</a></li>'
                f'<li class="breadcrumb-item"><a href="{article_links.to(topic_path)}">{esc(topic_label)}</a></li>'
                f'<li class="breadcrumb-item active" aria-current="page">{esc(article["h1"])}</li>'
                '</ol></nav>'
            )
            body_html, headings = render_article_blocks(
                article["content_blocks"], article["sources"], chrome["article_source_reference"], article_links
            )
            toc_items = []
            for heading in headings:
                if heading["level"] == 2:
                    toc_items.append(
                        f'<li class="mb-2"><a href="{esc(article_links.anchor(heading["id"]))}">{esc(heading["text"])}</a></li>'
                    )
            toc_html = (
                '<details class="article-toc border rounded-1 p-3 mb-4">'
                f'<summary class="fw-bold">{esc(chrome["article_on_this_page"])}</summary>'
                f'<ol class="mt-3 mb-0 ps-3">{"".join(toc_items)}</ol></details>'
            )

            related_topic_items = []
            for related_topic_id in article["related_topic_ids"]:
                related_topic = topics_by_id[related_topic_id]
                related_label = nav_by_id[related_topic_id]["label"]
                related_path = localized(locale["path"], f"/{related_topic['slug']}/")
                related_topic_items.append(
                    f'<li class="mb-2"><a href="{article_links.to(related_path)}">{esc(related_label)}</a></li>'
                )
            related_topics_html = (
                '<section class="mb-4" aria-labelledby="related-topics-title">'
                f'<h2 class="h5 fw-bold mb-3" id="related-topics-title">{esc(chrome["article_related_topics"])}</h2>'
                f'<ul class="mb-0 ps-3">{"".join(related_topic_items)}</ul></section>'
            )

            related_article_items = []
            for related_slug in article["related_articles"]:
                related_article = articles_by_slug.get(related_slug)
                if related_article is None:
                    note_gap(
                        f"{code} article {article['slug']} links to missing article {related_slug}; omitting that link"
                    )
                    continue
                related_path = f"/articles/{related_slug}/"
                related_article_items.append(
                    '<li class="mb-3">'
                    f'<a class="fw-semibold" href="{article_links.to(localized(locale["path"], related_path))}">{esc(related_article["h1"])}</a>'
                    f'<p class="small text-secondary mb-0">{esc(related_article["dek"])}</p>'
                    '</li>'
                )
            related_articles_html = ""
            if related_article_items:
                related_articles_html = (
                    '<section class="mb-4" aria-labelledby="related-articles-title">'
                    f'<h2 class="h5 fw-bold mb-3" id="related-articles-title">{esc(chrome["article_related_articles"])}</h2>'
                    f'<ul class="list-unstyled mb-0">{"".join(related_article_items)}</ul></section>'
                )

            claims_html, references_html = render_article_references(article, chrome, article_links)
            disclaimer_html = (
                '<aside class="limit-note p-4 mt-5" aria-labelledby="article-disclaimer-title">'
                f'<h2 class="h5 fw-bold mb-2" id="article-disclaimer-title">{esc(chrome["article_disclaimer_title"])}</h2>'
                f'<p class="mb-0">{esc(chrome["article_disclaimer"])}</p></aside>'
            )
            article_main = fill(
                article_template,
                {
                    "BREADCRUMB": article_breadcrumb,
                    "EYEBROW": esc(topic_label),
                    "H1": esc(article["h1"]),
                    "DEK": esc(article["dek"]),
                    "SHORT_ANSWER": esc(chrome["short_answer"]),
                    "ANSWER_FIRST": esc(article["answer_first"]),
                    "CONTENT_BLOCKS": body_html,
                    "ARTICLE_DISCLAIMER": disclaimer_html,
                    "CLAIMS": claims_html,
                    "REFERENCES": references_html,
                    "TOC": toc_html,
                    "RELATED_TOPICS": related_topics_html,
                    "RELATED_ARTICLES": related_articles_html,
                },
            )
            article_alternates = {
                locale_code: localized(locale_by_code[locale_code]["path"], path)
                for locale_code, path in translated.items()
            }
            article_title, article_description = seo_fields(
                article, code, f"{code} article {article['slug']}", seo_seen, brand
            )
            article_topic_route = localized(locale["path"], f"/{topic['slug']}/")
            article_robots = "noindex, nofollow" if article.get("robots") == "noindex" or not has_translation else robots
            article_url = indexable_url(
                base_url, article_robots, localized(locale["path"], content_path)
            ) if has_translation else ""
            article_doc = render_document(
                locale=locale,
                brand=brand,
                title=article_title,
                description=article_description,
                robots=article_robots,
                links=article_links,
                header=article_header,
                main=article_main,
                footer=article_footer,
                kofi=kofi,
                kofi_label=kofi_label,
                skip=chrome["skip"],
                use_base=False,
                content_path=content_path,
                adsense_script=adsense_script,
            analytics_script=analytics_script,
                alternate_routes=article_alternates,
                og_type="article",
                base_url=base_url,
                jsonld=[
                    article_jsonld(article, topic_label, locale, brand, article_url),
                    breadcrumb_jsonld(
                        [
                            (chrome["home_label"], locale["path"]),
                            (topic_label, article_topic_route),
                            (article["h1"], localized(locale["path"], content_path)),
                        ],
                        base_url if article_url else "",
                    ),
                ],
            )
            if f'id="article-disclaimer-title"' not in article_doc:
                die(f"{code} article {article['slug']} is missing its disclaimer")
            for heading in headings:
                if f'id="{heading["id"]}"' not in article_doc:
                    die(f"{code} article {article['slug']} is missing TOC heading {heading['id']}")
            for source_number, source in enumerate(article["sources"], start=1):
                source_id = source["source_id"]
                if f'id="source-{source_id}"' not in article_doc:
                    die(f"{code} article {article['slug']} is missing source {source_id}")
                if f'href="#source-{source_id}"' not in article_doc:
                    die(f"{code} article {article['slug']} has no direct in-page link to source {source_id}")
                expected_number = (
                    f'<span class="source-number" aria-label="{esc(chrome["article_source_reference"])} '
                    f'{source_number}">[{source_number}]</span>'
                )
                if expected_number not in article_doc:
                    die(
                        f"{code} article {article['slug']} source {source_id} "
                        f"is missing its matching reference number [{source_number}]"
                    )
            check_page(article_doc, f"{code} article {article['slug']}", brand, other, bool(entries), show_support, report_url)
            pages.append((output_path(localized(locale["path"], content_path), "index.html"), article_doc))

        missing_header, missing_footer, missing_links = shell(
            **shared, content_path="/", use_base=True
        )
        missing_page_links = Links(localized(locale["path"], "/404.html"), True)
        missing_main = fill(
            missing_template,
            {
                "NOT_FOUND_TITLE": esc(chrome["not_found_title"]),
                "NOT_FOUND_BODY": esc(chrome["not_found_body"]),
                "HOME_HREF": missing_links.to(locale["path"]),
                "NOT_FOUND_CTA": esc(chrome["not_found_cta"]),
            },
        )
        missing_title, missing_description = seo_fields(
            {
                "title": chrome["not_found_title"],
                "description": chrome["not_found_description"],
            },
            code,
            f"{code} 404 page",
            seo_seen,
            brand,
        )
        missing_doc = render_document(
            locale=locale,
            brand=brand,
            title=missing_title,
            description=missing_description,
            robots="noindex, nofollow",
            links=missing_page_links,
            header=missing_header,
            main=missing_main,
            footer=missing_footer,
            kofi=kofi,
            kofi_label=kofi_label,
            skip=chrome["skip"],
            use_base=True,
            content_path="/404.html",
            adsense_script=adsense_script,
            analytics_script=analytics_script,
        )
        check_page(missing_doc, f"{code} 404", brand, other, bool(entries), show_support, report_url)
        pages.append((output_path(locale["path"], "404.html"), missing_doc))

    # Build into a staging tree first. The previous Deployment remains intact
    # unless the complete bilingual output passes every static-output check.
    staging = ROOT / ".whb-deployment-staging"
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True, exist_ok=True)
    expected_page_paths = {path.relative_to(DEPLOY) for path, _ in pages}
    previous_state = load_sitemap_state()
    # Preview builds have an empty sitemap and must not touch the stored dates.
    publishes_sitemap = bool(base_url) and deployment_status == "production-index"
    sitemap_state = (
        resolve_lastmods(pages, base_url, previous_state, build_date.isoformat())
        if publishes_sitemap
        else {}
    )
    try:
        for path, contents in pages:
            staged_path = staging / path.relative_to(DEPLOY)
            staged_path.parent.mkdir(parents=True, exist_ok=True)
            staged_path.write_text(contents, encoding="utf-8")
            print(f"wrote Deployment/{path.relative_to(DEPLOY).as_posix()}")
        copy_assets(staging)
        write_sitemap(
            staging, pages, base_url, deployment_status, sitemap_state, sitemap_changefreq
        )
        write_cloudflare(staging, base_url, deployment_status)
        if ads_enabled:
            (staging / "ads.txt").write_text(ads_txt_content, encoding="utf-8")
        output_stats = validate_deployment_tree(
            staging,
            expected_page_paths,
            base_url,
            deployment_status,
            {bundle["locale"]["code"]: bundle["chrome"]["footer_disclaimer"] for bundle in bundles},
            {
                bundle["locale"]["code"]: report_problem_markup(bundle["chrome"], report_url)
                for bundle in bundles
            },
            report_url,
            ads_enabled,
            adsense_script,
            ads_txt_content,
            analytics_script,
            sitemap_state,
            sitemap_changefreq,
        )
        replace_deployment(staging)
        # Saved only after a successful build, so a failed build changes no dates.
        if publishes_sitemap:
            save_sitemap_state(sitemap_state)
    except BaseException:
        if staging.exists():
            shutil.rmtree(staging)
        raise

    print(f"content gaps: {len(CONTENT_GAPS)}")
    print(f"crypto addresses rendered: {len(entries)}")
    print(f"support block: {'on' if show_support else 'off'}")
    print(f"AdSense loader: {'on' if ads_enabled else 'off'}")
    print(f"Analytics: {'on' if analytics_script else 'off'}")
    print(f"Report a problem: {report_url}")
    print(f"ads.txt: {'generated' if ads_enabled else 'omitted'}")
    print(f"Relative frontend hrefs: {output_stats['relative_frontend_hrefs']}")
    print(f"Sitemap URLs: {output_stats['sitemap_urls']}")
    changed = sum(
        1 for url, entry in sitemap_state.items()
        if previous_state.get(url, {}).get("hash") != entry["hash"]
    )
    print(f"Sitemap lastmod updated: {changed} of {len(sitemap_state)}; changefreq: {sitemap_changefreq}")
    print(
        "static output validation: passed "
        f"({output_stats['english_pages']} en-US + "
        f"{output_stats['traditional_chinese_pages']} zh-TW pages; "
        f"{output_stats['deployment_files']} deployment files; "
        f"{output_stats['sitemap_urls']} sitemap URLs)"
    )


if __name__ == "__main__":
    main()