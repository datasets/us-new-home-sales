# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
a={int(x['year']):x for x in csv.DictReader(open('data/annual.csv'))}
m=list(csv.DictReader(open('data/monthly.csv')))
print({y:(a[y]['sold'],a[y]['median_price'],a[y]['sold_south'],a[y]['sold_northeast']) for y in (1963,2005,2011,2020,2022,2025)})
print(min(a,key=lambda y:int(a[y]['sold'])), max(a,key=lambda y:int(a[y]['sold'])))
print(max((int(x['median_price']),x['date']) for x in m if x['median_price']), m[-1]['date'], m[-1]['median_price'], m[-1]['sold_saar'])
low=[x for x in m if x['date']=='2026-10'][0]['median_price']; print(low, [x['date'] for x in m if x['date']<'2026-10' and x['median_price'] and int(x['median_price'])<=int(low)][-1])
print(len(a), len(m))
PY
```

Expected: 1963 560k, $18,000, South 199k; 2005 1,283k (peak); 2011 306k (low); 2020 822k, $330,900; 2022 641k, $434,500; 2025 678k, $417,400, South 412k (61%), Northeast 33k. Monthly median peak $460,300 (2022-10); Nov 2026 $411,800, SAAR 562k; Oct 2026 $388,900, lowest since 2021-07. 63 annual rows, 767 monthly rows.
