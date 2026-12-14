#!/usr/bin/env python3
"""Starter learning template: summarise an IT budget plan CSV.

Usage:
    python3 scripts/budget-summary.py it-budget-planning-template.csv

Reads a CSV with columns: item_id, category, item, owner_role,
quarter, planned_amount, actual_amount, priority, status, note.
Amounts are plain numbers with no currency (blank actual = not
bought yet). Quarter must be Q1, Q2, Q3, or Q4. Priority must be
High, Medium, or Low. Status must be one of: Planned, Approved,
Purchased, Deferred, Cancelled. Cancelled items are excluded from
the totals. Sample data only; it is not a production tool. Always
verify the plan against the real approvals before trusting it.
"""
import argparse
import csv
import sys
from collections import defaultdict

VALID_QUARTERS = ("Q1", "Q2", "Q3", "Q4")
VALID_PRIORITIES = ("High", "Medium", "Low")
VALID_STATUSES = ("Planned", "Approved", "Purchased", "Deferred",
                  "Cancelled")


def parse_amount(text, line_no, field, errors):
    if not text.strip():
        return None
    try:
        value = float(text)
    except ValueError:
        errors.append(f"Line {line_no}: bad {field} {text!r} (expected a number)")
        return None
    if value < 0:
        errors.append(f"Line {line_no}: {field} {value} is negative")
        return None
    return value


def fmt(value):
    return f"{value:,.0f}" if value == int(value) else f"{value:,.2f}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to the IT budget plan CSV")
    args = parser.parse_args()

    rows = []
    errors = []
    with open(args.csv_file, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        expected = {"item_id", "category", "item", "owner_role",
                    "quarter", "planned_amount", "actual_amount",
                    "priority", "status", "note"}
        if set(reader.fieldnames or []) != expected:
            print(f"Unexpected columns: {reader.fieldnames}", file=sys.stderr)
            print(f"Expected: {sorted(expected)}", file=sys.stderr)
            return 2
        for line_no, row in enumerate(reader, start=2):
            if row["quarter"] not in VALID_QUARTERS:
                errors.append(f"Line {line_no}: bad quarter {row['quarter']!r}")
            if row["priority"] not in VALID_PRIORITIES:
                errors.append(f"Line {line_no}: bad priority {row['priority']!r}")
            if row["status"] not in VALID_STATUSES:
                errors.append(f"Line {line_no}: bad status {row['status']!r}")
            row["_planned"] = parse_amount(row["planned_amount"], line_no,
                                           "planned_amount", errors)
            row["_actual"] = parse_amount(row["actual_amount"], line_no,
                                          "actual_amount", errors)
            if row["_planned"] is None and not row["planned_amount"].strip():
                errors.append(f"Line {line_no}: planned_amount is blank — "
                              "an item with no planned amount is not in the budget")
            rows.append(row)

    if errors:
        print("Problems found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    active = [r for r in rows if r["status"] != "Cancelled"]
    total_planned = sum(r["_planned"] for r in active)
    bought = [r for r in active if r["_actual"] is not None]
    total_actual = sum(r["_actual"] for r in bought)
    bought_planned = sum(r["_planned"] for r in bought)

    print("IT budget plan summary")
    print(f"Total items: {len(rows)} ({len(active)} active, "
          f"{len(rows) - len(active)} cancelled)")
    print(f"Total planned (active items): {fmt(total_planned)}")
    print(f"Spent so far: {fmt(total_actual)} on {len(bought)} item(s) "
          f"planned at {fmt(bought_planned)}")
    if bought_planned:
        variance = total_actual - bought_planned
        pct = variance / bought_planned * 100
        print(f"Variance on bought items: {fmt(variance)} ({pct:+.1f}%)")

    print("By status:")
    by_status = defaultdict(int)
    for row in rows:
        by_status[row["status"]] += 1
    for status in VALID_STATUSES:
        print(f"  {status}: {by_status[status]}")

    for label, key, order in (("category", "category", None),
                              ("quarter", "quarter", VALID_QUARTERS),
                              ("priority", "priority", VALID_PRIORITIES)):
        planned_by = defaultdict(float)
        actual_by = defaultdict(float)
        for row in active:
            planned_by[row[key]] += row["_planned"]
            if row["_actual"] is not None:
                actual_by[row[key]] += row["_actual"]
        print(f"Planned vs actual by {label}:")
        for name in (order or sorted(planned_by)):
            if name in planned_by:
                print(f"  {name}: planned {fmt(planned_by[name])}, "
                      f"actual {fmt(actual_by[name])}")

    over = [r for r in bought if r["_actual"] > r["_planned"]]
    print(f"Items over their planned amount: {len(over)}")
    for r in over:
        print(f"  {r['item_id']} — {r['item']}: planned "
              f"{fmt(r['_planned'])}, actual {fmt(r['_actual'])} "
              f"(+{fmt(r['_actual'] - r['_planned'])})")

    waiting = [r for r in active
               if r["status"] in ("Planned", "Approved")
               and r["_actual"] is None]
    print(f"Items still to buy: {len(waiting)} "
          f"(planned {fmt(sum(r['_planned'] for r in waiting))})")
    for r in waiting:
        print(f"  {r['item_id']} — {r['item']}: {r['quarter']}, "
              f"{r['priority']} priority, planned {fmt(r['_planned'])}, "
              f"{r['status']}")

    deferred = [r for r in rows if r["status"] == "Deferred"]
    print(f"Deferred items: {len(deferred)}")
    for r in deferred:
        print(f"  {r['item_id']} — {r['item']}: planned "
              f"{fmt(r['_planned'])} — {r['note']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
