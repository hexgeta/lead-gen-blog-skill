#!/usr/bin/env python3
"""Turn a Google Search Console CSV export into action buckets.

Usage: python3 gsc_buckets.py Queries.csv [Pages.csv] [--min-impr 50]

Export: Search Console -> Performance -> last 3 months -> Export -> CSV (zip contains
Queries.csv and Pages.csv). Standard library only.
"""
import csv, sys

def num(s):
    s = (s or "").strip().replace(",", "").replace("%", "")
    try:
        return float(s)
    except ValueError:
        return 0.0

def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.reader(f)
        header = next(r)
        for line in r:
            if not line:
                continue
            d = dict(zip(header, line))
            key = line[0]
            vals = {k.lower(): v for k, v in d.items()}
            rows.append({
                "key": key,
                "clicks": num(vals.get("clicks")),
                "impr": num(vals.get("impressions")),
                "ctr": num(vals.get("ctr")),
                "pos": num(vals.get("position")),
            })
    return rows

# Rough expected CTR by position (organic, non-brand). Used only to rank opportunities.
CURVE = {1: 28, 2: 15, 3: 10, 4: 7, 5: 5, 6: 4, 7: 3, 8: 2.5, 9: 2, 10: 1.8}

def expected_ctr(pos):
    return CURVE.get(max(1, min(10, round(pos))), 1.0)

def show(title, rows, extra=None, limit=20):
    print(f"\n## {title} ({len(rows)})")
    if not rows:
        print("  (none)")
        return
    for r in rows[:limit]:
        tail = f"  {extra(r)}" if extra else ""
        print(f"  {r['impr']:>7.0f} impr  {r['clicks']:>5.0f} clk  pos {r['pos']:>5.1f}  {r['key']}{tail}")

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    min_impr = 50
    if "--min-impr" in sys.argv:
        min_impr = int(sys.argv[sys.argv.index("--min-impr") + 1])
    if not args:
        sys.exit(__doc__)

    q = [r for r in load(args[0]) if r["impr"] >= min_impr]
    left = lambda r: max(0.0, r["impr"] * expected_ctr(r["pos"]) / 100 - r["clicks"])

    zero = sorted([r for r in q if r["pos"] <= 10 and r["clicks"] <= 2], key=left, reverse=True)
    low = sorted([r for r in q if r["pos"] <= 10 and r["clicks"] > 2 and r["ctr"] < expected_ctr(r["pos"]) / 2],
                 key=left, reverse=True)
    striking = sorted([r for r in q if 5 < r["pos"] <= 20 and r not in zero], key=lambda r: r["impr"], reverse=True)

    print(f"# Search Console buckets — queries with >= {min_impr} impressions")
    show("1. Zero-click in top 10 -> RETITLE the ranking page to contain this query", zero,
         lambda r: f"(~{left(r):.0f} clicks left on the table)")
    show("2. Striking distance (pos 5-20) -> EXPAND/REFRESH the page that ranks", striking)
    show("3. Low CTR in top 10 -> rewrite title/meta", low, lambda r: f"(~{left(r):.0f} left)")

    if len(args) > 1:
        p = [r for r in load(args[1]) if r["impr"] >= min_impr]
        weak = sorted([r for r in p if r["pos"] <= 15 and r["ctr"] < 1.0], key=lambda r: r["impr"], reverse=True)
        show("4. Pages with impressions but CTR < 1% -> title doesn't match intent", weak)
        print("\nFind which page owns a query: Search Console -> Performance -> filter Query -> Pages tab.")

if __name__ == "__main__":
    main()
