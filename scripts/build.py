"""Build data/*.csv from the Census Bureau new residential sales workbooks in archive/.
    python3 scripts/build.py        (needs openpyxl)

annual.csv: new houses sold per year (thousands, US and four regions) with the median and average
sales price. monthly.csv: the same per month, plus the seasonally adjusted annual rate of sales.
'(NA)' and 'S' (not published) become blanks. Stops if a sheet's header changes, a year or month
repeats or is missing, or the regions stop adding up to the US total (beyond rounding), for
both unadjusted and seasonally adjusted figures.
"""
import csv, datetime, pathlib, warnings

import openpyxl

warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")
ROOT = pathlib.Path(__file__).resolve().parent.parent
REGIONS = ["United States", "Northeast", "Midwest", "South", "West"]


def sheet(book, name, header, width, top=None):
    rows = list(openpyxl.load_workbook(ROOT / "archive" / book, data_only=True)[name].iter_rows(values_only=True))
    if tuple(rows[5][1:1 + len(header)]) != tuple(header):
        raise SystemExit(f"build: {book} {name}: header changed: {rows[5]}")
    if top and tuple(x for x in rows[4][1:1 + width] if x) != tuple(top):
        raise SystemExit(f"build: {book} {name}: adjustment header changed: {rows[4]}")
    out = {}
    for r in rows[6:]:
        k = r[0]
        if isinstance(k, datetime.datetime):
            k = f"{k.year}-{k.month:02d}"
        elif not isinstance(k, int):
            continue
        if k in out:
            raise SystemExit(f"build: {book} {name}: {k} repeats")
        out[k] = [None if v in ("(NA)", "(S)", "S", None) else v for v in r[1:1 + width]]
    return out


sold_a = sheet("sold_cust.xlsx", "Annual", REGIONS, 5, ["Not seasonally adjusted"])
sold_m = sheet("sold_cust.xlsx", "Monthly", REGIONS + REGIONS, 10,
               ["Not seasonally adjusted", "Seasonally adjusted annual rate"])
price_a = sheet("price_cust.xlsx", "Annual", ["Median sales price", "Average sales price"], 2)
price_m = sheet("price_cust.xlsx", "Monthly", ["Median sales price", "Average sales price"], 2)

years = sorted(sold_a)
if years[0] != 1963 or years != list(range(1963, years[-1] + 1)) or sorted(price_a) != years:
    raise SystemExit("build: annual years not continuous from 1963 or sheets disagree")
months = sorted(sold_m)
expect = [f"{y}-{m:02d}" for y in range(1963, 2100) for m in range(1, 13)][:len(months)]
if months != expect or [m for m in sorted(price_m) if m in sold_m] != months:
    raise SystemExit(f"build: months not continuous from 1963-01: {months[:2]}..{months[-2:]}")
for k, v in list(sold_a.items()) + [(m, v[:5]) for m, v in sold_m.items()] + [(m, v[5:]) for m, v in sold_m.items()]:
    if None not in v[1:5] and abs(sum(v[1:5]) - v[0]) > 15:
        raise SystemExit(f"build: {k}: regions {v[1:5]} do not add to {v[0]}")


def cell(x):
    return "" if x is None else x


def write(path, header, out):
    with open(ROOT / "data" / path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows([[cell(c) for c in row] for row in out])
    print(f"data/{path}: {len(out)} rows")


reg = ["northeast", "midwest", "south", "west"]
write("annual.csv", ["year", "sold", *[f"sold_{r}" for r in reg], "median_price", "average_price"],
      [[y, *sold_a[y], *price_a[y]] for y in years])
write("monthly.csv", ["date", "sold", *[f"sold_{r}" for r in reg], "sold_saar", *[f"sold_saar_{r}" for r in reg],
                      "median_price", "average_price"],
      [[m, *sold_m[m], *price_m.get(m, [None, None])] for m in months])
