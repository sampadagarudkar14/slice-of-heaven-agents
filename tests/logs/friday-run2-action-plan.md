# Slice of Heaven: Action Plan for Friday 2026-12-11 (written at 14:00)

**Owner:** Gianna Rossi (GM) · **Shift manager on duty:** Marco (E01) · **Scope:** 14:00 to close
**Sources:** `data/` files (fictional sample data) and four specialist reports. Labels used below:
- **[ASSUMPTION]** means a gap in the data.
- **[ORCH-RECALC]** means I recomputed a specialist number by hand from `data/` because the specialist's figure did not reconcile.

---

## 1. Executive summary

- **Demand.** About **209 orders and $6,267.71 revenue** forecast. That is +40% on the 4-Friday average of 149.5 orders and $4,476.94. 75% of orders fall in 17:00–21:59, and the peak is **19:00 at about 39 orders/h** against 24 on a normal Friday.
- **Binding constraint is dough, and no supplier can deliver it today.** 95 balls are on hand against about 176.5 needed from 14:00 to close (203.0 with a 15% buffer). Without a top-up, dough runs out at **about 19:38** (19:17 with the buffer). The fallback is in-house or emergency local dough, decided at a **16:30 dough gate**. Garlic knots come off the menu from 17:00.
- **Same-day purchase orders total $624.10, and they must be placed by 14:15–14:20.** Valley Dairy (mozzarella and tiramisu) is $374.80, Prime Cuts (pepperoni and chicken) is $164.20 and Sunrise Farms (basil, peppers, pineapple) is $85.10. Mozzarella runs out at about 18:59 without the 18:15 delivery. Saturday restocks total $387.25 (dough and sauce $187.00, boxes $200.25).
- **Staffing:**
  - Call in Hannah (16:00–23:30), Sam (17:00–23:30) and Nina (19:00–20:00), and move Kofi to 18:00–20:00 and Jules to 17:30–21:30. This covers the call-outs **without breaking any weekly hour cap**.
  - Labor is **$1,105.00, or 17.63% of forecast revenue**, against $1,189.25 in the original plan.
  - The make line is still the bottleneck at 18:00–20:59, so peak quotes are **40 min takeout and 70 min delivery**.
- **Service recovery.** Six open tickets carry **$40.25 of planned compensation**, with a policy ceiling of $56.25. The allergy ticket (T514) is held for Marco's check before dispatch. The party order (T513) is accepted only if the dough gate passes.

---

## 2. Demand outlook (from sales-analyst)

The baseline is the 4 Fridays 2026-11-13, 11-20, 11-27 and 12-04: 598 orders in total, with AOV held at $29.95.

| Metric | Baseline per Friday | Tonight's forecast |
|---|---|---|
| Orders | 149.5 | **209.3** |
| Revenue | $4,476.94 | **$6,267.71** |
| Whole pizzas | 127.5 | 178.5 |
| Slices | 49.0 | 68.6 |
| Delivery / dine-in / takeout orders | 52.75 / 51.75 / 45.0 | 73.9 / 72.5 / 63.0 |

**Hourly orders.** In the planning case (B), the +40% uplift is concentrated in 17:00–21:59.

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | **18** | **19** | **20** | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.8 | 15.0 | 9.8 | 4.8 | 3.5 | 8.2 | 20.6 | **34.7** | **38.8** | **35.5** | 27.5 | 6.2 |

- **Peak window:** 18:00–20:59, about 109 orders.
- **Orders still to come after 14:00:** about 179.8, which is 85.9% of the day.
- **Top items (units tonight):** Pepperoni 75, Margherita 60, Garlic Knots 37 (before the pull), Pepperoni Slice 36, Supreme 33, Cheese Slice 33, BBQ Chicken 31, Wings 24.
- **[ASSUMPTION] Uplift split:** the 17:00–21:59 concentration is the analyst's assumption. Hourly figures carry about ±15–20% uncertainty.
- **[ASSUMPTION] Mix:** channel and product mix are held at historical shares. Delivery and takeout will probably run heavier after the game ends at 18:30.

---

## 3. Inventory actions (from inventory-manager, corrected where marked)

### 3.1 Stock vs. remaining demand (14:00 to close, +15% buffer)

| Ingredient | On hand | Need (buffered) | Gap | Status | Run-out without action (buffered / expected) |
|---|---|---|---|---|---|
| I01 Dough ball | 95 | **203.0** [ORCH-RECALC] | -108.0 | **SHORT, no same-day supplier** | **19:17 / 19:38** [ORCH-RECALC] |
| I02 Mozzarella (lb) | 48 | 138.4 | -90.4 | SHORT | 18:43 / 18:59 |
| I04 Pepperoni (lb) | 14 | 28.4 | -14.4 | SHORT | 19:25 / 19:46 |
| I12 Basil (oz) | 10 | 17.7 | -7.7 | SHORT | 19:45 / 20:10 |
| I21 Tiramisu (portions) | 6 | 12.2 | -6.2 | SHORT | 19:26 / 19:46 |
| I03 Tomato sauce (lb) | 70 | 93.3 | -23.3 | SHORT, no same-day supplier | 20:41 / 21:19 |
| I10 Grilled chicken (lb) | 9 | 10.4 | -1.4 | SHORT | 21:20 / 22:50 |
| I23 Pizza box | 110 | **115.5** (+8 for the party) [ORCH-RECALC] | -5.5 to -13.5 | Tight tonight, **critical for Saturday** | about 21:55 (buffered) |
| Sausage, peppers, mushrooms, olives, pineapple, ham, parmesan, wings | | | covered | AT RISK for Saturday (ends below reorder point) | |
| Onions, BBQ sauce, spinach, ricotta, romaine, garlic butter, soda | | | covered | OK | |

**[ORCH-RECALC] Dough and box corrections.** The inventory-manager reported dough at 300 buffered and boxes at 179 buffered. Neither reconciles with `data/recipes.csv`.
- **Dough, expected:**
  - Whole pizzas: 178.5 × 1 × 0.859 = 153.3
  - Slices: 68.6 × 0.125 × 0.859 = 7.4
  - Knots: 36.8 × 0.5 × 0.859 = 15.8
  - Total 176.5, or 203.0 with the buffer
- **Boxes, expected:** 178.5 whole pizzas × 65.5% off-premise × 0.859 = 100.4, or 115.5 with the buffer.
- **Other lines:** all other ingredient lines reproduced exactly (mozzarella 138.4, pepperoni 28.4, chicken 10.4, basil 17.7, tiramisu 12.2, sauce 93.3).

### 3.2 Purchase orders

| # | Supplier | Items | Goods | Same-day fee | **Total** | Min met? | **Order by** | ETA |
|---|---|---|---|---|---|---|---|---|
| PO-1 | SUP2 Valley Dairy | Mozzarella 95 lb × $3.40 = $323.00; Tiramisu 7 × $2.40 = $16.80 | $339.80 | $35.00 | **$374.80** | Yes ($100) | **14:15** (cutoff 15:00, but a 4 h lead after 14:30 lands after the 18:59 run-out) | 18:15 |
| PO-2 | SUP3 Prime Cuts | Pepperoni 22 lb × $5.20 = $114.40; Chicken 2 lb × $4.90 = $9.80 | $124.20 | $40.00 | **$164.20** | Yes ($120). Pepperoni goes 7 lb over need to meet the minimum; it keeps 21 days, so there is no waste risk. | **14:15** | 18:15 |
| PO-3 | SUP4 Sunrise Farms | Basil 34 oz × $0.90 = $30.60; Green peppers 10 lb × $1.80 = $18.00; Pineapple 5 lb × $2.30 = $11.50 | $60.10 | $25.00 | **$85.10** | Yes ($60) | **14:20** (cutoff 16:00) | 17:20 |
| PO-4 | SUP1 Golden Crust (Saturday) | Dough 220 × $0.65 = $143.00; Tomato sauce 40 lb × $1.10 = $44.00 | $187.00 | $0.00 | **$187.00** | Yes ($150) | 14:45 | about 2026-12-12 14:45 (24 h) |
| PO-5 | SUP5 PackRight (Sunday) | Pizza box 445 × $0.45 | $200.25 | $0.00 | **$200.25** | Yes ($200) | 14:45 | about 2026-12-13 (48 h) |

**Totals:** tonight's same-day spend is **$624.10**. Restock for the weekend is **$387.25**.

PO-3 was added by the GM. The inventory-manager proposed skipping it and rationing basil; see Decision D3.

### 3.3 Dough fallback

Dough is the one shortage no supplier can fix tonight.

1. **14:30 in-house dough check.** Marco checks dry storage for flour and yeast.
   - [ASSUMPTION] Flour and yeast are **not tracked in `inventory.csv`**, and proof time is not in the data.
   - If both are on hand, Rosa (dough skill, on shift from 14:00) mixes about **90 balls** by 15:00, with Priya helping from 15:00.
2. **15:00 emergency local purchase.** Marco tries to buy dough locally as a backup.
   - [ASSUMPTION] No such supplier or price exists in the data, so Marco must approve the spend.
3. **Garlic knots come off the menu from 17:00 tonight, whatever happens.** This saves about 14 dough balls and forgoes about $172 of knot revenue. It also removes the side behind the T511 complaint.
4. **16:30 dough gate:**
   - **PASS:** the top-up confirmed is at least 70 balls. Run the full menu except knots, and accept the T513 party order.
   - **FAIL:** do the following.
     - Reserve 8 balls for slice pies, since each ball makes 8 slices and slices earn the most per ball.
     - Push wings, Caesar and soda, which use no dough.
     - Decline new 6+ pizza orders.
     - When fewer than 20 balls are left, **stop whole pizzas for delivery and phone orders**. Keep the rest for dine-in and takeout.
     - Without a top-up, the shortfall is about 67 whole pizzas, or **about $1,236 of revenue at risk**. This uses the inventory-manager's $18.45 average per pizza, which I have not checked against `menu.csv`.

### 3.4 Sell-out (86) risks

| Item | Risk and time | Mitigation |
|---|---|---|
| All pizzas and slices | Dough runs out at 19:17–19:38 | Dough gate (3.3) |
| Garlic knots | **86 from 17:00** (GM decision) | Remove from app, phone script and POS by 16:55 |
| All cheese items | Mozzarella runs out at 18:43–18:59 if PO-1 is late | Order by 14:15. Chase the ETA at 17:30. |
| Pepperoni pizza and slice | 19:25 if PO-2 fails | Order by 14:15 |
| Tiramisu | About 19:30 if PO-1 is late | Offer it only until stock is confirmed |
| Sauce pizzas | 20:41 (buffered) | After 20:00, push P08 White (no tomato sauce) and P04 BBQ (BBQ sauce) |
| Boxes | About 21:55 (buffered) | Plate slices and dine-in orders. Party order uses 8 boxes. **Saturday will start with about 2 boxes**, see Timeline. |

### 3.5 Waste actions

$111.54 of produce and wings is at risk within 2 days. Waste over the last 14 days was $168.94.

| Item | Expires in | Surplus | Value | Action |
|---|---|---|---|---|
| Wings | 2 days | 15.2 lb | $59.28 | Run a wings + soda combo. Wings use no dough. |
| Spinach | 1 day | 8.1 lb | $25.92 | Feature P08 Spinach & Mushroom White, which also uses no tomato sauce |
| Mushrooms | 1 day | 7.1 lb | $21.30 | Feature P08 and P05 Veggie |
| Green peppers | 2 days | 2.8 lb | $5.04 | Use on Veggie and Supreme, first in first out (FIFO) before the PO-3 delivery |
| Pineapple | 3 days | 4.5 lb | $10.35 | Use FIFO |

Do not over-proof the in-house dough batch: dough waste cost $31.22 in the log.

---

## 4. Staffing & kitchen plan (from operations-manager, adjusted by GM)

The operations-manager was blocked from Python and hand-calculated its figures. I checked every hour figure against `employees.csv` and `schedule_2026-12-11.csv`.

### 4.1 Revised schedule

| Employee | Role tonight | Shift | Change | Rate | Hours this week after tonight / max |
|---|---|---|---|---|---|
| Marco (E01) | Shift manager, cut/box/expo | 14:00–23:00 | Ends 30 min early to stay at the cap | $24.00 | 45 / 45 |
| Priya (E02) | Make line 1, dough | 16:00–23:30 | Unchanged | $18.50 | 37.5 / 40 |
| **Hannah (E04)** | Make line 2 (covers Diego) | **16:00–23:30** | **Called in** | $17.50 | 31.5 / 32 |
| **Nina (E13)** | Make line 3 | **19:00–20:00** | **Called in, 1 h only** | $18.00 | 40 / 40 |
| Tomas (E05) | Oven, wings, temperature checks | 16:30–23:30 | Unchanged | $17.00 | 39 / 40 |
| Aisha (E06) | Phones and app/social replies | 16:00–22:00 | Unchanged | $15.50 | 28 / 30 |
| **Jules (E12)** | Counter cash and floor (covers Ben) | **17:30–21:30** | **Was 17:00–23:00** | $13.00 | 30 / 30 |
| Lena (E08) | Driver | 16:30–23:30 | Unchanged | $14.00 | 35 / 35 |
| **Kofi (E09)** | Driver, peak only | **18:00–20:00** | **Was 17:00–23:30** | $14.00 | 35 / 35 |
| **Sam (E10)** | Driver | **17:00–23:30** | **Called in** | $14.00 | 24.5 / 30 |
| Rosa (E11) | Prep, dough, dish | 14:00–22:00 | Moves to dough at 14:30 if flour is on hand | $15.00 | 38 / 40 |
| Diego (E03), Ben (E07) | Off sick | | | | |

- **Labor:** **$1,105.00 = 17.63% of forecast revenue** [ORCH-RECALC], against $1,189.25 (18.97%) in the original plan.
- **No one is left to call in.** Only Priya, Hannah, Nina and Diego can work the make line, and there is no fourth driver.
- [ASSUMPTION] `hours_scheduled_this_week` does not already include tonight.
- [ASSUMPTION] Priya is keyholder for 23:00–23:30, after Marco leaves.

### 4.2 Station assignments, 17:00–21:00

| Station | Who |
|---|---|
| Make line 1 / 2 / 3 | Priya / Hannah / Nina (19:00–20:00) |
| Oven: load, pull, timers, wings | Tomas |
| Cut, box and expo. Underside check on every pizza, bag check against the ticket. | Marco |
| Phones (order-ahead script, 90 seconds per call) | Aisha |
| Counter cash, pickup hand-off, phone overflow from 18:00, dine-in floor | Jules |
| Delivery, batching 2–3 orders by zone | Lena, Sam, plus Kofi 18:00–20:00 |
| Prep, dish, restock, box folding | Rosa |

### 4.3 Capacity and quotes

- **Make line:** 2 makers handle 24 pizzas/h, and 3 handle 36. [ASSUMPTION: 12 pizzas/h per maker]
  - Expected backlog is 5.7 pizzas at 19:00 and 9.3 pizzas at 21:00.
  - Pre-portioned toppings could lift the rate toward 14/h per maker [ASSUMPTION].
- **Oven:** about 79% used at 19:00, so it is not the bottleneck.
- **Delivery:** 3 drivers make about 15 orders/h at 2 per trip, against 14–17 needed at 19:00–20:00. They must batch 3 per trip at the peak.

**Quotes (Marco-approved, see Decision D2):**

| Window | Takeout | Delivery |
|---|---|---|
| Until 17:59 | 30 | 55 |
| **18:00–20:59** | **40** | **70** |
| From 21:00 | 30 | 55 |

### 4.4 Workflow changes and prep deadlines

| By | Task | Owner |
|---|---|---|
| 15:30 | **95 balls on hand, tempered and portioned.** The ops report's "216 balls" was not achievable. Add any in-house batch from 3.3. | Rosa |
| 16:00 | Open order-ahead timed pickup slots, capped at 7 pizzas per 15 min, with a "wait about 40 min" banner | Aisha |
| 16:00 | Portion sauce, cheese and pepperoni per pizza. Cook and chill chicken, and log the temperature. | Rosa, Hannah |
| 16:30 | Make-line stations stocked. Oven preheat. | Priya, Tomas |
| 16:55 | Knots removed from POS, app and phone script | Marco |
| 17:00 | All 110 boxes folded. Wings portioned (about 24 × 10). Caesar about 17. Soda stocked. Driver bags ready. Wings combo and P08 special posted. | Rosa, Tomas |
| 17:45–18:20 | Bake 8 slice pies (4 pepperoni, 4 cheese, 8 dough balls, about 59 slices). Hold in the warmer for 30 min at most. | Priya, Tomas |

**Undercook prevention (after T512):**
- Timer on every load: 7 min, 8 min for Supreme and BBQ, 12 min for wings.
- Tomas checks for bubbling cheese and a browned base before pulling.
- Marco checks the underside at cut. Anything doubtful goes back in for 1–2 min.
- **Never pull early to clear a backlog.**
- [ASSUMPTION] No probe target temperature is in the data. Marco sets one for chicken and wings.

---

## 5. Customer service actions (from customer-service, adjusted by GM)

These tickets arrive 18:05–18:55. Replies are pre-approved now and sent on arrival.

| Ticket | Customer | Issue | Remedy (within `service_policies.md`) | Owner | Respond by |
|---|---|---|---|---|---|
| **T514** | C-2290 | Nut allergy: is the pesto made with pine nuts? | No pesto, pine nuts or other nut ingredient appears in `menu.csv` or `recipes.csv`. Shared equipment means cross-contact can't be ruled out, and the item must never be called "nut-free". **Hold order F-0152 until Marco checks** its items against the recipes and confirms the allergy flag is on the kitchen ticket. If the customer cancels, the $36.00 refund goes to Marco. | Marco (reply drafted by Aisha) | 18:52 |
| **T510** | C-4410 | Delivery late: ordered 17:10, quoted 40 min, due 17:50 | Still out after 18:35, so more than 45 min late: **50% refund, $21.25**. If it was delivered by 18:35, give a **$10.00** credit instead. Dispatch sends a proactive ETA message. | Marco and dispatch (Lena) | 18:10 |
| **T512** | C-5521 | Margherita undercooked, little basil (dine-in) | Free remake in about 20 min with full basil (PO-3 has arrived) plus a **$5.00** credit. Alternative: $16.00 refund plus $5.00. | Jules (floor), Marco (expo) | 18:37 |
| **T513** | C-6034 | Gluten-free question and an 8-pizza delivery by 19:30 | No gluten-free crust is offered. Delivery by 19:30 can't be done at the 70-min quote. **If the dough gate passed:** offer pickup at **19:50** or delivery at about **20:15**. Suggest P08, P05, P07 and P06, about $150.00. Ring-fence 8 balls and 8 boxes. **Marco signs off.** If the dough gate failed, decline politely and offer a 10% code for another night. | Marco (Aisha replies) | 18:50 |
| **T511** | C-1187 | Garlic knots missing (takeout) | Refund the knots **$6.00** plus a **$5.00** credit, for **$11.00**. Knots are off the menu, so they are not redelivered. | Aisha | 18:40 |
| **T515** | C-7719 | Phone busy 10 min, ordered elsewhere | Public apology plus a **10% next-order code by DM**, about $3.00. Point to online order-ahead. **Do not claim the problem is fixed.** | Aisha | 19:15 |

**Compensation:**
- **Planned:** $40.25, plus about $3.06 food cost for the remake.
- **Policy ceiling:** $56.25.
- **Pending with Marco:** $36.00, only if C-2290 cancels.

**Reply rules:**
- Each reply stays under 90 words and uses the drafts in the customer-service report.
- Apologise once, state the fix and the time, and thank the customer.
- Customer IDs only.

---

## 6. Decisions & trade-offs

| # | Conflict | Decision | Why (one line) |
|---|---|---|---|
| D1 | Inventory reported dough need at 300 and boxes at 179. Ops planned 216 dough balls in prep. Both conflict with the recipe bill of materials. | Use the recalculated figures: **203 dough (buffered), 115.5 boxes**. Ops prep is limited to the 95 balls on hand. | Purchase and prep decisions have to reconcile to `recipes.csv`; overstated dough need would have triggered the wrong cap and party-order refusal. |
| D2 | Ops quotes of 40/70 min exceed the policy busy quotes of 30/55. | **Approve 40/70 for 18:00–20:59** (Marco signs off as escalation). | Honest quotes beat missed ones: T510 shows what a tight quote costs, and the make line backs up 6–9 pizzas at peak. |
| D3 | Inventory proposed skipping the SUP4 order and rationing basil to 0.19 oz per Margherita. | **Place PO-3 ($85.10).** Full basil is back by 17:20. | Rationing basil would cause exactly the T512 complaint. $85 is less than the cost of comps and reviews on 60 Margheritas. |
| D4 | Ops left Kofi (38/35 h) and Jules (31/30 h) over their weekly caps, pending manager approval. | **Kofi 18:00–20:00, Jules 17:30–21:30.** Both land exactly at their caps. | It respects the caps and still puts 3 drivers and 2 front-of-house staff on the peak. Labor drops to $1,105.00. |
| D5 | Dough has no same-day supplier. Options were to keep knots or pull them. | **Pull knots from 17:00 tonight** whatever the dough gate shows. | It saves about 14 balls (about 14 pizzas) for about $172 of knot revenue, and removes the T511 failure mode. |
| D6 | T513 asks for 8 pizzas delivered by 19:30, against a 70-min quote, dough running out around 19:38 and the 45-min notice rule. | **Pickup 19:50 or delivery about 20:15, only if the dough gate passed. Otherwise decline.** | Customer promises must match kitchen capacity and stock (policy: 6+ pizzas need manager sign-off). |
| D7 | Customer-service assigned replies to "Sofia", who is not in `employees.csv`. | Reassigned to Aisha, Jules and Marco. | Owners must be real staff on shift. |
| D8 | Boxes: PackRight has a 48 h lead, so Saturday opens with about 2 boxes. | PO-5 placed today. **Emergency local box purchase Saturday by 10:00** [ASSUMPTION: no source or price in data]. | Saturday delivery and takeout can't run without boxes. |

---

## 7. Timeline (owner and deadline)

| Time | Action | Owner |
|---|---|---|
| **14:10** | Call SUP2 and place PO-1, $374.80. Confirm 18:15 ETA. | Marco |
| **14:15** | Call SUP3 and place PO-2, $164.20 | Marco |
| **14:20** | Call SUP4 and place PO-3, $85.10 | Marco |
| 14:30 | Check dry storage for flour and yeast. If found, Rosa mixes about 90 balls. | Marco, Rosa |
| 14:30 | Call in Hannah (16:00), Sam (17:00) and Nina (19:00–20:00). Move Kofi to 18:00–20:00 and Jules to 17:30–21:30. | Marco |
| 14:45 | Place PO-4 (SUP1, $187.00) and PO-5 (SUP5, $200.25) | Marco |
| 15:00 | If there is no flour, source emergency local dough [ASSUMPTION] | Marco |
| 15:30 | Dough tempered and portioned | Rosa |
| 16:00 | Order-ahead slots and banner live. Toppings portioned. Hannah on the line. | Aisha, Rosa, Hannah |
| **16:30** | **DOUGH GATE: pass or fail (3.3).** Brief all staff. Preheat oven. | Marco, Tomas |
| 16:55 | 86 garlic knots on POS, app and phone script. Wings combo and P08 special live. | Marco, Aisha |
| 17:00 | 110 boxes folded. Wings, Caesar and soda prepped. Driver bags ready. | Rosa, Tomas |
| 17:20 | PO-3 basil arrives. Check it in. | Rosa |
| 17:30 | Chase SUP2 and SUP3 ETAs | Marco |
| 17:45–18:20 | Bake 8 slice pies | Priya, Tomas |
| **18:00** | Peak quotes 40/70 live. Jules takes phone overflow. Recorded "order online" message on. Kofi starts. | Marco, Jules |
| 18:10 | T510 reply and dispatch ETA check | Marco, Lena |
| **18:15** | PO-1 and PO-2 arrive. Check them in. If not here by 18:30, call the supplier and steer orders away from cheese-heavy pizzas. | Rosa, Marco |
| 18:37–19:15 | Ticket replies T511, T512, T513, T514 and T515 per section 5. **Hold F-0152.** | Aisha, Jules, Marco |
| **19:00** | Nina on make line 3. Dough check: at least 25 balls must be left. | Marco |
| 20:00 | Nina and Kofi off | Marco |
| 21:00 | Quotes back to 30/55 | Marco |
| 21:30 | Jules off. Aisha covers counter and phones. | Aisha |
| 22:00 | Aisha and Rosa off. Marco covers cash. | Marco |
| 23:00 | Marco off. Priya closes. Count stock for the Saturday orders (boxes, wings, basil, produce). | Priya |
| Sat 10:00 | Emergency box purchase. Morning SUP3 wings order. Check in the SUP1 dough. | GM |

---

## 8. KPIs to monitor tonight

| KPI | Target | Contingency trigger and action |
|---|---|---|
| Dough balls remaining (no top-up path) | ≥79 at 17:00, ≥59 at 18:00, ≥25 at 19:00 | Fewer than 20 balls: stop whole pizzas for delivery and phone. Slices and dine-in only. |
| Pizzas waiting on the make line | ≤8 | More than 8: add 10 min to quotes. More than 14, or oven wait over 25 min: **pause phone and delivery intake for 15 min**. Resume below 8. |
| Orders out within quote | ≥90% | Any delivery 15 min past quote: proactive ETA message and the policy credit |
| Delivery tickets waiting with all drivers out | ≤4 | More than 4: batch 3 per trip and pause delivery intake for 15 min |
| Missed or abandoned calls per hour | ≤5 (Jules keeps a log) | More than 5: Jules moves to phones full time and Marco covers cash |
| Remakes for undercooking | 0 | 2 or more: Marco re-briefs the oven and adds 1 min to bake times |
| Supplier arrival | SUP4 by 17:45, SUP2 and SUP3 by 18:30 | Late: call at once. Without mozzarella, cheese runs out at about 18:59. |
| Tonight's compensation | ≤$56.25 | Anything above goes to the GM for review |
| Revenue / orders | $6,267.71 / 209 (±15–20%) | Below 85% by 20:00 with the kitchen idle: release Nina and Kofi early |
| Labor % of revenue | ≤17.63% | Above 20%: cut the closing crew by 30 min |

---

## 9. Delegation log

| # | Specialist | Task | Result |
|---|---|---|---|
| 1 | sales-analyst | 4-Friday baseline, +40% forecast, hourly curve, item units, channel mix | **Succeeded.** Python-computed and fully used. |
| 2 | inventory-manager (1st run, background) | Shortages, purchase orders, 86 risks, waste | **Failed.** The Python/Bash call was denied, most likely because background agents can't show permission prompts. It returned no numbers. |
| 3 | inventory-manager (retry, foreground, with hand-calculation fallback allowed) | Same task, plus the timing of the 4 h lead against run-outs | **Partly succeeded.** Python ran. Dough (300) and box (179) figures did not reconcile with `recipes.csv` and were recalculated by the GM (D1). All other lines checked correct. |
| 4 | operations-manager (background) | Coverage gaps, revised schedule, stations, capacity, quotes, prep | **Partly succeeded.** Bash was denied, so everything was hand-calculated. Hour math was checked correct against the data. The overtime plan and the 216-ball prep line were overridden (D1, D4). Labor was recomputed at $1,105.00. |
| 5 | customer-service (foreground) | Triage and replies for T510–T515 under GM constraints | **Succeeded.** Policy-compliant, with allergen answers sourced from the data. Changes: owner names fixed (D7) and T513 times moved to 19:50 / 20:15 (D6). |

**Open data gaps carried into this plan:**
- Flour and yeast stock, and dough proof time.
- Any local emergency supplier and its prices.
- Overtime premium rate.
- Whether `hours_scheduled_this_week` includes tonight.
- Probe target temperatures.
- Dine-in seating capacity.
- Whether third-party delivery apps are used.
