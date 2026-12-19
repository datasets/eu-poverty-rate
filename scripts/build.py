"""Build the at-risk-of-poverty rate by European country since 1995, from Eurostat table ilc_li02 (At-risk-of-poverty
rate by poverty threshold, age and sex - EU-SILC and ECHP surveys), via Eurostat's JSON-stat API.

Keeps the standard threshold (below 60% of national median equivalised income) for everyone, men, women, children
(under 18) and people aged 65 and over. Writes data/eu-poverty-rate.csv: one row per country (or EU/euro-area
aggregate) and survey year, with Eurostat's flags (b break in series, e estimated, p provisional).
Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ilc_li02"
       "?statinfo=MED_EI&rskpovth=B_60&unit=PC&age=TOTAL&age=Y_LT18&age=Y_GE65&lang=en")
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
COL = {("T", "TOTAL"): "poverty_rate", ("M", "TOTAL"): "poverty_rate_men", ("F", "TOTAL"): "poverty_rate_women",
       ("T", "Y_LT18"): "poverty_rate_children", ("T", "Y_GE65"): "poverty_rate_65_plus"}


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    d = json.loads(urllib.request.urlopen(req, timeout=300).read())
    ids, size = d["id"], d["size"]
    assert ids == ["freq", "statinfo", "unit", "rskpovth", "sex", "age", "geo", "time"], ids
    cats = {k: sorted(d["dimension"][k]["category"]["index"].items(), key=lambda kv: kv[1]) for k in ids}
    labels = d["dimension"]["geo"]["category"]["label"]
    status = d.get("status", {})
    rows = {}
    for flat, v in d["value"].items():
        i, idx = int(flat), []
        for n in reversed(size):
            idx.append(i % n)
            i //= n
        key = {k: cats[k][j][0] for k, j in zip(ids, reversed(idx))}
        col = COL.get((key["sex"], key["age"]))
        if not col:
            continue
        geo, year = key["geo"], int(key["time"])
        row = rows.setdefault((geo, year), {"geo": geo, "country": labels[geo], "aggregate": "true" if geo.startswith(("EU", "EA")) else "false",
                                            "year": year, "flags": set()})
        row[col] = f"{v:g}"
        row["flags"].update(status.get(flat, ""))
    out = sorted(rows.values(), key=lambda r: (r["aggregate"] == "true", r["country"], r["year"]))
    assert len({r["geo"] for r in out if r["aggregate"] == "false"}) >= 30
    with open(ROOT / "data" / "eu-poverty-rate.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["geo", "country", "aggregate", "year", *COL.values(), "flags"])
        for r in out:
            w.writerow([r["geo"], r["country"], r["aggregate"], r["year"], *(r.get(c, "") for c in COL.values()), "".join(sorted(r["flags"]))])
    print(f"{len(out)} rows, {len({r['geo'] for r in out})} areas, {min(r['year'] for r in out)}..{max(r['year'] for r in out)}")


if __name__ == "__main__":
    main()
