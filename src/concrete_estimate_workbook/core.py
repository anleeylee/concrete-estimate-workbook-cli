"""Offline multi-estimate concrete pricing workbook."""
import argparse
import csv
import json
from collections import defaultdict

CATEGORIES = {"material", "labor", "delivery", "other"}
PROVENANCE = {"USER_SUPPLIED", "REFERENCE"}


def price_estimate(rows, markup_pct=20.0, deposit_pct=30.0):
    rows = list(rows)
    if not rows or markup_pct < 0 or not 0 <= deposit_pct <= 100:
        raise ValueError("invalid estimate or percentage")
    lines = []
    for row in rows:
        if row["category"] not in CATEGORIES or row["provenance"] not in PROVENANCE:
            raise ValueError("invalid category or provenance")
        quantity, unit_price = float(row["quantity"]), float(row["unit_price"])
        tax_rate = float(row.get("tax_rate_pct") or 0)
        if quantity < 0 or unit_price < 0 or tax_rate < 0:
            raise ValueError("negative money or tax input")
        amount = quantity * unit_price
        markup = amount * markup_pct / 100.0
        tax = (amount + markup) * tax_rate / 100.0
        line = dict(row)
        line.update({"amount": amount, "markup": markup, "tax": tax, "total": amount + markup + tax})
        lines.append(line)
    subtotal = sum(x["amount"] for x in lines)
    markup = sum(x["markup"] for x in lines)
    tax = sum(x["tax"] for x in lines)
    total = subtotal + markup + tax
    categories = defaultdict(float)
    for line in lines:
        categories[line["category"]] += line["amount"]
    summary = {
        "estimate_id": rows[0]["estimate_id"], "line_count": len(lines),
        "subtotal": subtotal, "markup_pct": markup_pct, "markup": markup,
        "tax": tax, "grand_total": total, "deposit_pct": deposit_pct,
        "deposit_due": total * deposit_pct / 100.0,
        "category_subtotals": dict(sorted(categories.items())),
    }
    return lines, summary


def price_all(rows, markup_pct=20.0, deposit_pct=30.0):
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["estimate_id"]].append(row)
    all_lines, summaries = [], []
    for estimate_id in sorted(grouped):
        lines, summary = price_estimate(grouped[estimate_id], markup_pct, deposit_pct)
        all_lines.extend(lines); summaries.append(summary)
    return all_lines, summaries


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--lines", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--markup", type=float, default=20.0)
    parser.add_argument("--deposit", type=float, default=30.0)
    args = parser.parse_args(argv)
    with open(args.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    lines, summaries = price_all(rows, args.markup, args.deposit)
    fields = list(rows[0]) + ["amount", "markup", "tax", "total"]
    with open(args.lines, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader(); writer.writerows(lines)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(summaries, f, indent=2)
    print(json.dumps(summaries, indent=2))


if __name__ == "__main__":
    main()
