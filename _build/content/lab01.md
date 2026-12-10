## Objective

Use the DevTools **Network** tab to read the status line, the request and response headers, and the response payload of a request to `https://httpbin.org/get`.

## Exercise 1.1 – Request headers

Steps: opened DevTools (F12) → **Network** tab with recording on → went to `https://httpbin.org/get` → selected the request named `get` → **Headers** sub-tab.

### General section

| Field | Value |
|---|---|
| Request URL | `https://httpbin.org/get` |
| Request Method | `GET` |
| Status Code | `200 OK` |
| Referrer Policy | `strict-origin-when-cross-origin` |

### Request headers (main ones)

| Header | Value / meaning |
|---|---|
| `Host` | `httpbin.org` |
| `Accept` | `text/html,application/xhtml+xml,...`: the browser asks for a web page first |
| `Accept-Encoding` | `gzip, deflate, br, zstd`: compression formats the browser accepts |
| `Accept-Language` | the browser's language, e.g. `en-US,en;q=0.9` |
| `Upgrade-Insecure-Requests` | `1` |
| `User-Agent` | see below |

### Reading the User-Agent

Example (Chrome on Windows):

```text
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36
```

| Part | What it reports |
|---|---|
| `Windows NT 10.0; Win64; x64` | OS: Windows 10/11, 64-bit |
| `AppleWebKit/537.36 (KHTML, like Gecko)` | rendering engine family (kept for compatibility) |
| `Chrome/131.0.0.0` | browser: Google Chrome, version 131 |
| `Mozilla/5.0`, `Safari/537.36` | legacy tokens kept for compatibility, not the real browser |

The exact string depends on the browser, version and OS used for the capture.

## Exercise 1.2 – Response line and headers

| Header | Value |
|---|---|
| `Content-Type` | `application/json` |
| `Content-Length` | size of the body in bytes |
| `Server` | `gunicorn/19.9.0` |
| `Access-Control-Allow-Origin` | `*` |
| `Access-Control-Allow-Credentials` | `true` |
| `Date` | date and time of the response |

**What format is the server returning?** JSON (`Content-Type: application/json`).

### Response sub-tab (payload)

The server sends back a JSON object that echoes the request it received:

```json
{
  "args": {},
  "headers": {
    "Accept": "text/html,application/xhtml+xml,...",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "en-US,en;q=0.9",
    "Host": "httpbin.org",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ..."
  },
  "origin": "<your public IP address>",
  "url": "https://httpbin.org/get"
}
```

| Field | Meaning |
|---|---|
| `args` | query-string parameters (empty: the URL has none) |
| `headers` | the request headers the browser sent |
| `origin` | the client's public IP address |
| `url` | the URL that was requested |

## Summary of answers

| Question | Answer |
|---|---|
| Request URL | `https://httpbin.org/get` |
| Request Method | `GET` |
| Status Code | `200 OK` |
| Browser and OS in User-Agent | the capturing browser and OS, e.g. Chrome 131 on Windows 10/11 64-bit |
| Format returned by the server | JSON (`application/json`) |
| Response payload | JSON echo of the request: `args`, `headers`, `origin`, `url` |
