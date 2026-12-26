About 680,000 new homes were sold in the US in 2025, about half the 2005 peak of 1.3 million and only a fifth more than in 1963. The median new home cost about $410,000 in November 2026, down from a peak of $460,000 in October 2022. This dataset gives new single-family houses sold in the US and its four regions, with median and average sales prices, every month and year since 1963, from the Census Bureau and HUD's Survey of Construction.

Updated monthly, a few days after the Census Bureau's release late in the month (see Upkeep).

## What stands out

- **Half the boom.** Sales peaked at 1,283,000 in 2005, collapsed to 306,000 in 2011, the lowest since the series began, and recovered to 822,000 in 2020. They were 678,000 in 2025.
- **Prices have slipped since 2022.** The median price rose from $331,000 in 2020 to $435,000 in 2022 (annual medians) and was $417,000 in 2025. The monthly median fell to $389,000 in October 2026, the lowest since July 2021 (prices are in current dollars, not adjusted for inflation).
- **Most sales are in the South.** Six in ten new homes sold in 2025 were in the South (412,000), up from about a third in 1963. The Northeast sold 33,000.

## Data

### data/annual.csv

One row per year, 1963-2025 (63 rows): `sold` (thousands, US), `sold_northeast`, `sold_midwest`, `sold_south`, `sold_west`, `median_price` and `average_price` (US dollars).

### data/monthly.csv

One row per month from January 1963 (767 rows to November 2026): `sold` and the regional columns (thousands sold in the month, not seasonally adjusted), `sold_saar` and the regional `sold_saar_*` columns (seasonally adjusted annual rate, thousands, the headline figure in the Census release), `median_price` and `average_price`. Regional figures start in 1973 and the monthly average price in 1975.

## Caveats

- **What counts.** Single-family houses (including townhouses) built for sale, counted when the contract is signed or the deposit taken, even if the sale later falls through; prices are the agreed price, include the land and are not adjusted for inflation.
- **Recent months are revised.** The Census Bureau revises the previous three months with each release and the seasonally adjusted figures for about five years each spring; the refresh picks the revisions up.

## Source and licence

Source: US Census Bureau and US Department of Housing and Urban Development, New Residential Sales (Survey of Construction), https://www.census.gov/construction/nrs/data/series.html: houses sold (https://www.census.gov/construction/nrs/xls/sold_cust.xlsx) and sales price (https://www.census.gov/construction/nrs/xls/price_cust.xlsx), retrieved 27 December 2026. [`archive/`](https://github.com/datasets/us-new-home-sales/tree/main/archive) holds the workbooks as downloaded and `sources.json` (URLs, sizes, sha256, date).

Licence: US federal government work, in the public domain in the US. The Census Bureau asks users to cite the source: US Census Bureau and HUD, New Residential Sales.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the workbooks on the 2nd and 28th of each month and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if a sheet's header changes, a month is missing, or the regions stop adding up to the US total. To refresh by hand, run [`scripts/fetch.py`](https://github.com/datasets/us-new-home-sales/tree/main/scripts) and then `scripts/build.py` with Python 3 and openpyxl.
