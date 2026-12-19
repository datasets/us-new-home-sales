"""Download the US Census Bureau's new residential sales workbooks into archive/.
    python3 scripts/fetch.py        (standard library only)

Two workbooks from the Survey of Construction (Census Bureau and HUD): new single-family houses
sold (thousands, by region, not seasonally adjusted and seasonally adjusted annual rate) and their
median and average sales price, each with 'Annual' and 'Monthly' sheets from 1963. Writes archive/
(as downloaded) and archive/sources.json (URLs, bytes, sha256, date). Requests carry an identified
User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BASE = "https://www.census.gov/construction/nrs/xls/"
FILES = ["sold_cust.xlsx", "price_cust.xlsx"]

files = []
for name in FILES:
    url = BASE + name
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                body = r.read()
            break
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)
    if not body.startswith(b"PK"):
        raise SystemExit(f"fetch: {url}: not an xlsx file")
    (ARCHIVE / name).write_bytes(body)
    files.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    print(f"{url}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
