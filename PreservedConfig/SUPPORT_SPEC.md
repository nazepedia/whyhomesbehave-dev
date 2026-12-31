# Support settings specification

This document defines the single source of truth for the optional footer support feature.

## AdSense review gate

`PreservedConfig/support.json` must keep `visible` set to `false` while the site is being prepared for AdSense review and throughout the review period. With `visible: false`, every generated public page must omit all of the following:

- The Ko-fi external script and inline initializer.
- Ko-fi CTA or support explanation copy.
- BTC, SOL, and USDT labels and public addresses.
- The support section and any empty support wrapper.

The Ko-fi settings may remain configured for later use. Changing `visible` to `true` requires the site owner's explicit approval. A normal build must never change this setting automatically.

## Configuration structure

```json
{
  "visible": false,
  "kofi": {
    "enabled": true,
    "widget_id": "O0M12CG86D",
    "button_text": {
      "en-US": "Support this site on Ko-fi",
      "zh-TW": "透過 Ko-fi 贊助本站"
    }
  },
  "crypto": {
    "btc": { "address": "" },
    "sol": { "address": "" },
    "usdt": { "address": "", "network": "" }
  }
}
```

### Global fields

| Field | Type | Rule |
|---|---|---|
| `visible` | boolean | `false` during AdSense preparation/review; no public support output when false. |
| `kofi` | object | Required; stores the Ko-fi configuration. |
| `crypto` | object | Required; stores optional public addresses. |

Unknown fields are rejected so that a misspelled or unsupported setting cannot silently appear to work.

### Ko-fi fields

| Field | Type | Rule |
|---|---|---|
| `enabled` | boolean | Must remain `true` in this project configuration. |
| `widget_id` | string | Required; 4–64 ASCII letters, digits, underscores, or hyphens. The initial value is `O0M12CG86D`, but it is replaceable here without editing templates or Python. |
| `button_text` | object | Must contain a non-empty, locale-specific value for every enabled locale. No cross-language fallback is allowed. |

The script URL (`https://storage.ko-fi.com/cdn/widget/Widget_2.js`) and button color (`#72a4f2`) are fixed implementation constants, not user-editable configuration fields. They must not be copied into `support.json`.

When support is explicitly enabled, the builder inserts the approved widget form in the shared footer. Only the locale-specific CTA and `widget_id` are substituted. The widget script URL, initialization method, parameter order, color and `kofiwidget2.draw()` call remain fixed.

### Public cryptocurrency address fields

| Field | Type | Rule |
|---|---|---|
| `crypto.btc.address` | string | Optional. Empty or whitespace-only means BTC is omitted completely. |
| `crypto.sol.address` | string | Optional. Empty or whitespace-only means SOL is omitted completely. |
| `crypto.usdt.address` | string | Optional. Empty or whitespace-only means USDT is omitted completely. |
| `crypto.usdt.network` | string | Required whenever a USDT address is present. A network without an address is an error. |

A non-empty address must be a single-line public address token, no longer than 128 characters. Control characters, whitespace within an address, and markup delimiter characters are rejected. A non-empty USDT network must be a single-line text value no longer than 80 characters. The builder performs type and output-safety checks; it cannot prove that an address is valid for the stated asset or network. The owner must independently verify both before ever making the setting visible.

No example wallet address may be added to the real configuration. Private keys, seed phrases, keystores, API tokens, and any other credentials that can control assets are prohibited in this file and throughout the repository.

## Build behavior

- All settings are validated even while the feature is hidden, so configuration drift is caught before activation.
- Empty addresses are never rendered as labels, placeholders, or empty containers.
- A USDT address without a network, or a network without an address, stops the build.
- A malformed setting stops the build before the current `Deployment` directory is replaced.
- When `visible` is false, generated HTML and Cloudflare headers do not add Ko-fi or cryptocurrency dependencies.
- The setting is changed only by the site owner; building, testing, or packaging the project does not turn it on.

## Verification commands

From the project root:

```bash
python -m py_compile Tool/build_site.py
python Tool/build_site.py
```

設定檔與輸出驗證已整合在正式建置器中；依專案規格，不另建獨立 `test_*.py` 測試腳本。
