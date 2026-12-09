#!/usr/bin/env python3
"""Deterministic analytics helper for the Slice of Heaven agents.

Agents call this with plain arguments instead of writing ad-hoc Python, so
every agent gets the same, checkable numbers and no command trips Claude
Code's Bash safety checks. Read-only: it never writes files.

Examples:
  python3 scripts/pizzeria_calc.py summary
  python3 scripts/pizzeria_calc.py forecast --weekday Friday --uplift 0.40
  python3 scripts/pizzeria_calc.py forecast --weekday Friday --uplift 0.40 --from-hour 14
  python3 scripts/pizzeria_calc.py ingredients --weekday Friday --uplift 0.40 --from-hour 14 --buffer 0.15
  python3 scripts/pizzeria_calc.py waste
  python3 scripts/pizzeria_calc.py staff --date 2026-12-11
"""
import argparse
import collections
import csv
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
BOX_ID = "I23"  # one large box per whole pizza sold for takeout or delivery


def load(name):
    with open(os.path.join(DATA, name), newline="") as f:
        return list(csv.DictReader(f))


def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def weekday_rows(weekday, from_hour):
    sales = load("sales_transactions.csv")
    rows = [r for r in sales if r["weekday"].lower() == weekday.lower()]
    dates = sorted({r["date"] for r in rows})
    return [r for r in rows if int(r["hour"]) >= from_hour], dates


def cmd_summary(_):
    sales = load("sales_transactions.csv")
    revenue = sum(float(r["line_total_usd"]) for r in sales)
    orders = len({r["order_id"] for r in sales})
    dates = sorted({r["date"] for r in sales})
    print(f"Data: sales_transactions.csv, {dates[0]} to {dates[-1]} ({len(dates)} days), "
          f"{len(sales)} order lines, {orders} orders")
    print(f"Revenue ${revenue:,.2f} | Orders {orders} | AOV ${revenue / orders:,.2f} | "
          f"Items sold {sum(int(r['quantity']) for r in sales)}\n")
    units, rev = collections.Counter(), collections.Counter()
    for r in sales:
        units[r["item_name"]] += int(r["quantity"])
        rev[r["item_name"]] += float(r["line_total_usd"])
    ranked = sorted(rev, key=rev.get, reverse=True)
    print("Products by revenue:")
    print(md_table(["rank", "item", "units", "revenue_usd", "share"],
                   [[i + 1, k, units[k], f"{rev[k]:,.2f}", f"{rev[k] / revenue:.1%}"]
                    for i, k in enumerate(ranked)]))
    by_day = collections.defaultdict(lambda: [0.0, set()])
    for r in sales:
        by_day[r["weekday"]][0] += float(r["line_total_usd"])
        by_day[r["weekday"]][1].add(r["order_id"])
    n_weeks = len(dates) / 7
    print("\nAverage per weekday:")
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    print(md_table(["weekday", "avg_orders", "avg_revenue_usd"],
                   [[d, f"{len(by_day[d][1]) / n_weeks:.1f}", f"{by_day[d][0] / n_weeks:,.2f}"]
                    for d in order if d in by_day]))


def cmd_forecast(a):
    rows, dates = weekday_rows(a.weekday, a.from_hour)
    n, k = len(dates), 1 + a.uplift
    menu = {m["item_id"]: m for m in load("menu.csv")}
    orders_h = collections.defaultdict(set)
    pizzas_h = collections.Counter()
    units = collections.Counter()
    revenue = 0.0
    channel = collections.Counter()
    for r in rows:
        h = int(r["hour"])
        orders_h[h].add(r["order_id"])
        q = int(r["quantity"])
        units[r["item_id"]] += q
        revenue += float(r["line_total_usd"])
        if r["category"] == "pizza":
            pizzas_h[h] += q
    for _, ch in {(r["order_id"], r["channel"]) for r in rows}:
        channel[ch] += 1
    total_orders = sum(len(s) for s in orders_h.values())
    print(f"Basis: {n} {a.weekday}s ({', '.join(dates)}), hours >= {a.from_hour:02d}:00, "
          f"uplift {a.uplift:+.0%}")
    print(md_table(["metric", "baseline_avg", "forecast"],
                   [["orders", f"{total_orders / n:.1f}", f"{total_orders / n * k:.1f}"],
                    ["revenue_usd", f"{revenue / n:,.2f}", f"{revenue / n * k:,.2f}"],
                    ["whole pizzas", f"{sum(pizzas_h.values()) / n:.1f}",
                     f"{sum(pizzas_h.values()) / n * k:.1f}"]]))
    print("\nBy hour (forecast includes uplift):")
    print(md_table(["hour", "baseline_orders", "forecast_orders", "forecast_whole_pizzas"],
                   [[f"{h:02d}:00", f"{len(orders_h[h]) / n:.1f}", f"{len(orders_h[h]) / n * k:.1f}",
                     f"{pizzas_h[h] / n * k:.1f}"] for h in sorted(orders_h)]))
    print("\nUnits by menu item (forecast includes uplift):")
    print(md_table(["item_id", "item", "baseline_units", "forecast_units"],
                   [[i, menu[i]["item_name"], f"{units[i] / n:.1f}", f"{units[i] / n * k:.1f}"]
                    for i in sorted(units, key=units.get, reverse=True)]))
    print("\nChannel mix (orders): " + ", ".join(
        f"{c} {v / sum(channel.values()):.1%}" for c, v in channel.most_common()))


def cmd_ingredients(a):
    rows, dates = weekday_rows(a.weekday, a.from_hour)
    n, k = len(dates), 1 + a.uplift
    bom = collections.defaultdict(dict)
    for r in load("recipes.csv"):
        bom[r["item_id"]][r["ingredient_id"]] = float(r["quantity_per_unit"])
    inv = {r["ingredient_id"]: r for r in load("inventory.csv")}
    need_h = collections.defaultdict(collections.Counter)
    for r in rows:
        q = int(r["quantity"])
        h = int(r["hour"])
        for ing, per in bom[r["item_id"]].items():
            need_h[ing][h] += per * q / n * k
        if r["category"] == "pizza" and r["channel"] != "dine-in":
            need_h[BOX_ID][h] += q / n * k
    print(f"Basis: {n} {a.weekday}s, hours >= {a.from_hour:02d}:00, uplift {a.uplift:+.0%}, "
          f"safety buffer {a.buffer:.0%}. Boxes = whole pizzas sold for takeout/delivery.")
    print("Run-out = first hour in which cumulative forecast use (no buffer) exceeds on-hand stock.\n")
    table = []
    for ing_id, r in inv.items():
        hourly = need_h.get(ing_id, collections.Counter())
        need = sum(hourly.values())
        buffered = need * (1 + a.buffer)
        on_hand = float(r["on_hand"])
        gap = on_hand - buffered
        runout, cum = "-", 0.0
        for h in sorted(hourly):
            cum += hourly[h]
            if cum > on_hand:
                runout = f"{h:02d}:00-{h:02d}:59"
                break
        status = "CRITICAL" if need > on_hand else "LOW" if buffered > on_hand else "OK"
        table.append([ing_id, r["ingredient_name"], r["unit"], f"{on_hand:g}", f"{need:.1f}",
                      f"{buffered:.1f}", f"{gap:+.1f}", status, runout,
                      r["days_until_expiry_of_oldest_lot"], r["supplier_id"]])
    rank = {"CRITICAL": 0, "LOW": 1, "OK": 2}
    table.sort(key=lambda t: (rank[t[7]], float(t[6])))
    print(md_table(["id", "ingredient", "unit", "on_hand", "need", "need_buffered", "gap_after_buffer",
                    "status", "runs_out", "days_to_expiry", "supplier"], table))
    print("\nStatus: CRITICAL = need exceeds stock even without buffer; LOW = only the buffer is short.")


def cmd_waste(_):
    w = load("waste_log.csv")
    dates = sorted({r["date"] for r in w})
    by = collections.defaultdict(lambda: [0.0, 0.0, 0, collections.Counter()])
    for r in w:
        b = by[(r["ingredient_id"], r["ingredient_name"])]
        b[0] += float(r["quantity_wasted"])
        b[1] += float(r["cost_usd"])
        b[2] += 1
        b[3][r["reason"]] += 1
    total = sum(v[1] for v in by.values())
    print(f"Waste log {dates[0]} to {dates[-1]}: {len(w)} entries, total ${total:,.2f}\n")
    print(md_table(["id", "ingredient", "qty_wasted", "cost_usd", "entries", "main_reason"],
                   [[i, nme, f"{v[0]:.1f}", f"{v[1]:,.2f}", v[2], v[3].most_common(1)[0][0]]
                    for (i, nme), v in sorted(by.items(), key=lambda x: -x[1][1])]))


def hours(start, end):
    def t(s):
        hh, mm = s.split(":")
        return int(hh) + int(mm) / 60
    return t(end) - t(start)


def cmd_staff(a):
    emp = {e["employee_id"]: e for e in load("employees.csv")}
    sched = load(f"schedule_{a.date}.csv")
    scheduled = {s["employee_id"] for s in sched}
    print(f"Planned schedule {a.date} vs staff status:\n")
    rows = []
    for s in sched:
        e = emp[s["employee_id"]]
        rows.append([s["employee_id"], s["name"], s["station"], f"{s['shift_start']}-{s['shift_end']}",
                     f"{hours(s['shift_start'], s['shift_end']):.1f}", e["status_2026_12_11"],
                     f"{e['hourly_rate_usd']}"])
    print(md_table(["id", "name", "station", "shift", "hours", "status", "rate_usd"], rows))
    print("\nNot scheduled today, with remaining weekly hours (max - already scheduled):\n")
    rows = []
    for e in emp.values():
        if e["employee_id"] in scheduled:
            continue
        left = float(e["max_hours_per_week"]) - float(e["hours_scheduled_this_week"])
        rows.append([e["employee_id"], e["name"], e["role"], e["skills"], e["friday_availability"],
                     e["status_2026_12_11"], f"{left:g}", e["hourly_rate_usd"]])
    print(md_table(["id", "name", "role", "skills", "availability", "status", "hours_left", "rate_usd"], rows))
    print("\nWeekly hours headroom for scheduled staff (max - already scheduled; "
          "the data does not say whether today's shift is already included):\n")
    print(md_table(["id", "name", "scheduled_this_week", "max", "headroom"],
                   [[s["employee_id"], s["name"], emp[s["employee_id"]]["hours_scheduled_this_week"],
                     emp[s["employee_id"]]["max_hours_per_week"],
                     f"{float(emp[s['employee_id']]['max_hours_per_week']) - float(emp[s['employee_id']]['hours_scheduled_this_week']):g}"]
                    for s in sched]))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("summary", help="revenue, orders, AOV, product ranking, weekday averages")
    for name in ("forecast", "ingredients"):
        s = sub.add_parser(name)
        s.add_argument("--weekday", default="Friday")
        s.add_argument("--uplift", type=float, default=0.0, help="e.g. 0.40 for +40%%")
        s.add_argument("--from-hour", type=int, default=0, help="only count hours >= this (e.g. 14)")
        if name == "ingredients":
            s.add_argument("--buffer", type=float, default=0.15)
    sub.add_parser("waste", help="waste log totals by ingredient")
    s = sub.add_parser("staff", help="schedule vs status, availability and hour headroom")
    s.add_argument("--date", default="2026-12-11")
    a = p.parse_args()
    {"summary": cmd_summary, "forecast": cmd_forecast, "ingredients": cmd_ingredients,
     "waste": cmd_waste, "staff": cmd_staff}[a.cmd](a)


if __name__ == "__main__":
    main()
