#!/usr/bin/env python3
"""Generate FICTIONAL sample data for the Slice of Heaven pizzeria agent team.

All names, orders, tickets and numbers are synthetic. No real customer data.
Output is deterministic (fixed random seed) so test runs are reproducible.

Usage:
    python3 scripts/generate_sample_data.py            # writes into ./data
    python3 scripts/generate_sample_data.py --out DIR
"""
import argparse
import csv
import datetime as dt
import os
import random

SEED = 20261211
OPEN_HOUR, CLOSE_HOUR = 11, 23  # 11:00 - 23:00

MENU = [
    # item_id, name, category, size, price, prep_minutes, oven_minutes, popularity weight
    ("P01", "Margherita", "pizza", "large", 16.00, 4, 7, 14),
    ("P02", "Pepperoni", "pizza", "large", 18.00, 4, 7, 20),
    ("P03", "Heavenly Supreme", "pizza", "large", 22.00, 6, 8, 9),
    ("P04", "BBQ Chicken", "pizza", "large", 20.00, 5, 8, 8),
    ("P05", "Veggie Garden", "pizza", "large", 18.50, 6, 7, 6),
    ("P06", "Four Cheese", "pizza", "large", 19.00, 4, 7, 6),
    ("P07", "Hawaiian", "pizza", "large", 18.00, 4, 7, 5),
    ("P08", "Spinach & Mushroom White", "pizza", "large", 19.50, 5, 7, 4),
    ("P09", "Pepperoni Slice", "slice", "slice", 4.50, 1, 3, 10),
    ("P10", "Cheese Slice", "slice", "slice", 4.00, 1, 3, 7),
    ("S01", "Garlic Knots (6)", "side", "regular", 6.00, 2, 6, 9),
    ("S02", "Caesar Salad", "side", "regular", 9.00, 4, 0, 4),
    ("S03", "Chicken Wings (10)", "side", "regular", 13.00, 2, 12, 7),
    ("D01", "Tiramisu", "dessert", "regular", 7.00, 1, 0, 3),
    ("B01", "Soda (20oz)", "drink", "regular", 2.75, 0, 0, 12),
]

# ingredient_id, name, unit, unit_cost, supplier_id, shelf_life_days
INGREDIENTS = [
    ("I01", "Pizza dough ball (large)", "each", 0.65, "SUP1", 3),
    ("I02", "Mozzarella cheese", "lb", 3.40, "SUP2", 14),
    ("I03", "Tomato sauce", "lb", 1.10, "SUP1", 7),
    ("I04", "Pepperoni", "lb", 5.20, "SUP3", 21),
    ("I05", "Italian sausage", "lb", 4.60, "SUP3", 7),
    ("I06", "Green peppers", "lb", 1.80, "SUP4", 6),
    ("I07", "Mushrooms", "lb", 3.00, "SUP4", 5),
    ("I08", "Red onions", "lb", 1.20, "SUP4", 14),
    ("I09", "Black olives", "lb", 3.60, "SUP1", 30),
    ("I10", "Grilled chicken", "lb", 4.90, "SUP3", 4),
    ("I11", "BBQ sauce", "lb", 2.10, "SUP1", 30),
    ("I12", "Fresh basil", "oz", 0.90, "SUP4", 4),
    ("I13", "Pineapple", "lb", 2.30, "SUP4", 5),
    ("I14", "Ham", "lb", 4.40, "SUP3", 7),
    ("I15", "Spinach", "lb", 3.20, "SUP4", 4),
    ("I16", "Parmesan", "lb", 9.50, "SUP2", 30),
    ("I17", "Ricotta", "lb", 4.10, "SUP2", 10),
    ("I18", "Chicken wings (raw)", "lb", 3.90, "SUP3", 3),
    ("I19", "Romaine lettuce", "lb", 2.00, "SUP4", 6),
    ("I20", "Garlic butter", "lb", 3.30, "SUP1", 14),
    ("I21", "Mascarpone tiramisu portion", "each", 2.40, "SUP2", 5),
    ("I22", "Soda bottle 20oz", "each", 0.70, "SUP5", 180),
    ("I23", "Pizza box (large)", "each", 0.45, "SUP5", 365),
]

# item_id -> {ingredient_id: qty per unit sold}
RECIPES = {
    "P01": {"I01": 1, "I02": 0.50, "I03": 0.40, "I12": 0.30},
    "P02": {"I01": 1, "I02": 0.50, "I03": 0.40, "I04": 0.30},
    "P03": {"I01": 1, "I02": 0.55, "I03": 0.40, "I04": 0.15, "I05": 0.20,
            "I06": 0.15, "I07": 0.15, "I08": 0.10, "I09": 0.10},
    "P04": {"I01": 1, "I02": 0.45, "I11": 0.30, "I10": 0.35, "I08": 0.10},
    "P05": {"I01": 1, "I02": 0.45, "I03": 0.40, "I06": 0.20, "I07": 0.20,
            "I08": 0.15, "I09": 0.10, "I15": 0.10},
    "P06": {"I01": 1, "I02": 0.45, "I03": 0.30, "I16": 0.10, "I17": 0.15},
    "P07": {"I01": 1, "I02": 0.50, "I03": 0.40, "I14": 0.25, "I13": 0.25},
    "P08": {"I01": 1, "I02": 0.45, "I20": 0.10, "I17": 0.20, "I15": 0.20, "I07": 0.20},
    "P09": {"I01": 0.125, "I02": 0.0625, "I03": 0.05, "I04": 0.04},
    "P10": {"I01": 0.125, "I02": 0.07, "I03": 0.05},
    "S01": {"I01": 0.5, "I20": 0.10, "I16": 0.02},
    "S02": {"I19": 0.35, "I16": 0.05},
    "S03": {"I18": 1.0},
    "D01": {"I21": 1},
    "B01": {"I22": 1},
}

# Hourly demand shape (relative), by weekday group
HOURLY_WEEKDAY = {11: 4, 12: 8, 13: 6, 14: 3, 15: 2, 16: 3, 17: 6, 18: 9, 19: 9, 20: 6, 21: 4, 22: 2}
HOURLY_FRIDAY = {11: 4, 12: 8, 13: 6, 14: 3, 15: 3, 16: 5, 17: 9, 18: 14, 19: 16, 20: 12, 21: 8, 22: 4}
HOURLY_SATURDAY = {11: 5, 12: 9, 13: 8, 14: 5, 15: 4, 16: 5, 17: 8, 18: 12, 19: 13, 20: 10, 21: 7, 22: 4}

ORDERS_PER_DAY = {0: 70, 1: 68, 2: 75, 3: 82, 4: 150, 5: 135, 6: 95}  # Mon..Sun
CHANNELS = [("dine-in", 0.35), ("takeout", 0.30), ("delivery", 0.35)]


def weighted_choice(rng, pairs):
    total = sum(w for _, w in pairs)
    r = rng.uniform(0, total)
    upto = 0
    for value, w in pairs:
        upto += w
        if r <= upto:
            return value
    return pairs[-1][0]


def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def gen_sales(rng, start, days):
    rows = []
    order_no = 10000
    menu_weights = [(m[0], m[7]) for m in MENU]
    menu_by_id = {m[0]: m for m in MENU}
    for d in range(days):
        day = start + dt.timedelta(days=d)
        wd = day.weekday()
        shape = HOURLY_FRIDAY if wd == 4 else HOURLY_SATURDAY if wd == 5 else HOURLY_WEEKDAY
        n_orders = int(ORDERS_PER_DAY[wd] * rng.uniform(0.9, 1.1))
        hour_pairs = list(shape.items())
        for _ in range(n_orders):
            order_no += 1
            hour = weighted_choice(rng, hour_pairs)
            minute = rng.randint(0, 59)
            channel = weighted_choice(rng, CHANNELS)
            n_lines = weighted_choice(rng, [(1, 0.45), (2, 0.35), (3, 0.15), (4, 0.05)])
            items = set()
            while len(items) < n_lines:
                items.add(weighted_choice(rng, menu_weights))
            for item_id in sorted(items):
                m = menu_by_id[item_id]
                qty = weighted_choice(rng, [(1, 0.75), (2, 0.2), (3, 0.05)])
                rows.append([
                    f"O{order_no}", day.isoformat(), day.strftime("%A"),
                    f"{hour:02d}:{minute:02d}", hour, channel, item_id, m[1],
                    m[2], qty, f"{m[4]:.2f}", f"{m[4] * qty:.2f}",
                ])
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "data"))
    args = ap.parse_args()
    out = os.path.abspath(args.out)
    os.makedirs(out, exist_ok=True)
    rng = random.Random(SEED)

    # 1. Menu
    write_csv(os.path.join(out, "menu.csv"),
              ["item_id", "item_name", "category", "size", "price_usd", "prep_minutes", "oven_minutes"],
              [[m[0], m[1], m[2], m[3], f"{m[4]:.2f}", m[5], m[6]] for m in MENU])

    # 2. Recipes (bill of materials)
    write_csv(os.path.join(out, "recipes.csv"),
              ["item_id", "ingredient_id", "quantity_per_unit"],
              [[i, ing, q] for i, bom in RECIPES.items() for ing, q in bom.items()])

    # 3. Sales: 4 weeks, Mon 2026-11-09 .. Sun 2026-12-06
    start = dt.date(2026, 11, 9)
    write_csv(os.path.join(out, "sales_transactions.csv"),
              ["order_id", "date", "weekday", "time", "hour", "channel", "item_id",
               "item_name", "category", "quantity", "unit_price_usd", "line_total_usd"],
              gen_sales(rng, start, 28))

    # 4. Inventory snapshot taken Friday 2026-12-11 at 14:00 (before dinner rush).
    #    Values are hand-set so the scenario contains real shortages and waste risks.
    on_hand = {
        "I01": (95, 220, 140, 3), "I02": (48, 130, 80, 10), "I03": (70, 90, 45, 5),
        "I04": (14, 40, 22, 18), "I05": (16, 25, 12, 5), "I06": (12, 18, 9, 2),
        "I07": (19, 15, 8, 1), "I08": (20, 15, 8, 10), "I09": (9, 8, 4, 25),
        "I10": (9, 22, 12, 2), "I11": (14, 10, 5, 28), "I12": (10, 30, 16, 1),
        "I13": (10, 10, 5, 3), "I14": (11, 12, 6, 5), "I15": (13, 8, 4, 1),
        "I16": (6, 8, 4, 25), "I17": (12, 10, 5, 6), "I18": (38, 70, 40, 2),
        "I19": (14, 12, 6, 4), "I20": (9, 8, 4, 12), "I21": (6, 20, 10, 4),
        "I22": (240, 200, 100, 170), "I23": (110, 300, 180, 365),
    }
    inv_rows = []
    for ing in INGREDIENTS:
        oh, par, rop, exp = on_hand[ing[0]]
        inv_rows.append([ing[0], ing[1], ing[2], oh, par, rop, f"{ing[3]:.2f}",
                         ing[4], ing[5], exp])
    write_csv(os.path.join(out, "inventory.csv"),
              ["ingredient_id", "ingredient_name", "unit", "on_hand", "par_level",
               "reorder_point", "unit_cost_usd", "supplier_id", "shelf_life_days",
               "days_until_expiry_of_oldest_lot"], inv_rows)

    # 5. Suppliers (fictional)
    write_csv(os.path.join(out, "suppliers.csv"),
              ["supplier_id", "supplier_name", "categories", "lead_time_hours",
               "same_day_cutoff", "min_order_usd", "same_day_fee_usd"],
              [["SUP1", "Golden Crust Wholesale (fictional)", "dough;sauces;dry goods", 24, "none", 150, 0],
               ["SUP2", "Valley Dairy Co-op (fictional)", "cheese;dairy", 4, "15:00", 100, 35],
               ["SUP3", "Prime Cuts Provisions (fictional)", "meats;poultry", 4, "15:30", 120, 40],
               ["SUP4", "Sunrise Farms Produce (fictional)", "produce;herbs", 3, "16:00", 60, 25],
               ["SUP5", "PackRight Supply (fictional)", "packaging;beverages", 48, "none", 200, 0]])

    # 6. Waste log (last 14 days)
    waste = []
    wrng = random.Random(SEED + 1)
    for d in range(14):
        day = dt.date(2026, 11, 23) + dt.timedelta(days=d)
        for ing_id, reason, base in [("I12", "wilted/expired", 3), ("I07", "spoiled", 1.5),
                                     ("I15", "wilted/expired", 1.2), ("I01", "over-proofed", 6),
                                     ("I18", "expired", 2), ("I10", "expired", 1)]:
            if wrng.random() < 0.6:
                qty = round(base * wrng.uniform(0.4, 1.6), 1)
                cost = next(i[3] for i in INGREDIENTS if i[0] == ing_id)
                waste.append([day.isoformat(), ing_id, next(i[1] for i in INGREDIENTS if i[0] == ing_id),
                              qty, reason, f"{qty * cost:.2f}"])
    write_csv(os.path.join(out, "waste_log.csv"),
              ["date", "ingredient_id", "ingredient_name", "quantity_wasted", "reason", "cost_usd"], waste)

    # 7. Employees (fictional first names only)
    write_csv(os.path.join(out, "employees.csv"),
              ["employee_id", "name", "role", "hourly_rate_usd", "max_hours_per_week",
               "hours_scheduled_this_week", "skills", "friday_availability", "status_2026_12_11"],
              [["E01", "Marco", "shift manager", 24.00, 45, 36, "manager;oven;expo;cash", "10:00-23:30", "working"],
               ["E02", "Priya", "pizza maker", 18.50, 40, 30, "dough;make-line;oven", "15:00-23:30", "working"],
               ["E03", "Diego", "pizza maker", 18.00, 40, 34, "make-line;oven;wings", "16:00-23:30", "called out sick"],
               ["E04", "Hannah", "pizza maker", 17.50, 32, 24, "make-line;salads", "16:00-23:30", "available"],
               ["E05", "Tomas", "oven/expo", 17.00, 40, 32, "oven;expo;boxing", "16:00-23:30", "working"],
               ["E06", "Aisha", "cashier", 15.50, 30, 22, "cash;phones;customer service", "16:00-22:00", "working"],
               ["E07", "Ben", "cashier", 15.00, 25, 20, "cash;phones", "17:00-23:30", "called out sick"],
               ["E08", "Lena", "delivery driver", 14.00, 35, 28, "delivery", "16:00-23:30", "working"],
               ["E09", "Kofi", "delivery driver", 14.00, 35, 33, "delivery", "17:00-23:30", "working"],
               ["E10", "Sam", "delivery driver", 14.00, 30, 18, "delivery", "17:00-23:30", "available"],
               ["E11", "Rosa", "dishwasher/prep", 15.00, 40, 30, "dish;prep;dough", "14:00-22:00", "working"],
               ["E12", "Jules", "server", 13.00, 30, 26, "server;cash;customer service", "17:00-23:00", "working"],
               ["E13", "Nina", "pizza maker", 18.00, 40, 39, "make-line;oven;dough", "16:00-23:30", "available (near weekly max)"]])

    # 8. Planned Friday schedule (before call-outs)
    write_csv(os.path.join(out, "schedule_2026-12-11.csv"),
              ["employee_id", "name", "role", "shift_start", "shift_end", "station"],
              [["E01", "Marco", "shift manager", "14:00", "23:30", "manager/expo"],
               ["E02", "Priya", "pizza maker", "16:00", "23:30", "make-line 1"],
               ["E03", "Diego", "pizza maker", "16:30", "23:30", "make-line 2"],
               ["E05", "Tomas", "oven/expo", "16:30", "23:30", "oven"],
               ["E06", "Aisha", "cashier", "16:00", "22:00", "front counter/phones"],
               ["E07", "Ben", "cashier", "17:00", "23:30", "front counter/phones"],
               ["E08", "Lena", "delivery driver", "16:30", "23:30", "delivery"],
               ["E09", "Kofi", "delivery driver", "17:00", "23:30", "delivery"],
               ["E11", "Rosa", "dishwasher/prep", "14:00", "22:00", "prep/dish"],
               ["E12", "Jules", "server", "17:00", "23:00", "dining room"]])

    # 9. Customer feedback / live tickets (fictional, anonymised IDs)
    write_csv(os.path.join(out, "customer_feedback.csv"),
              ["ticket_id", "received_at", "channel", "customer_ref", "order_id", "order_channel",
               "category", "message", "order_total_usd", "status"],
              [["T501", "2026-12-04 19:42", "phone", "C-2031", "O13871", "delivery", "late delivery",
                "Order took 75 minutes and pizza arrived cold.", "38.00", "resolved - $10 credit"],
               ["T502", "2026-12-04 20:15", "google review", "C-1187", "", "dine-in", "wait time",
                "Waited 25 minutes for a table, food was great though. 4 stars.", "", "open"],
               ["T503", "2026-12-05 18:58", "app", "C-3302", "O13990", "takeout", "wrong order",
                "Got Hawaiian instead of BBQ Chicken.", "20.00", "resolved - remade"],
               ["T510", "2026-12-11 18:05", "phone", "C-4410", "F-0112", "delivery", "late delivery",
                "Ordered at 17:10, quoted 40 min, still not here at 18:05.", "42.50", "open"],
               ["T511", "2026-12-11 18:20", "app", "C-1187", "F-0131", "takeout", "missing item",
                "Garlic knots were missing from my bag.", "28.00", "open"],
               ["T512", "2026-12-11 18:32", "in person", "C-5521", "F-0140", "dine-in", "food quality",
                "Margherita had almost no basil and the crust was undercooked in the middle.", "16.00", "open"],
               ["T513", "2026-12-11 18:40", "phone", "C-6034", "", "delivery", "inquiry",
                "Do you have gluten-free crust and can you deliver a party order of 8 pizzas by 19:30?", "", "open"],
               ["T514", "2026-12-11 18:47", "app", "C-2290", "F-0152", "delivery", "allergy concern",
                "I noted a nut allergy on my order. Is the pesto made with pine nuts?", "36.00", "open"],
               ["T515", "2026-12-11 18:55", "social media", "C-7719", "", "", "general complaint",
                "Phone line busy for 10 minutes, gave up and ordered elsewhere. Disappointed.", "", "open"]])

    print(f"Sample data written to {out}")


if __name__ == "__main__":
    main()
