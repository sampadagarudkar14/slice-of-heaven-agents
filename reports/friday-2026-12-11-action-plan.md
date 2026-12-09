# Slice of Heaven: Busy Friday Action Plan for 2026-12-11

**Prepared by:** Gianna Rossi (GM, pizzeria-orchestrator), 14:00
**Scenario:** `data/scenario_busy_friday.md`. Playoff game ends 18:30, holiday market downtown, orders expected +40% vs the 4-Friday average, 2 call-outs (Diego, Ben), tickets T510–T515.
**Data basis:** `data/sales_transactions.csv` 2026-11-09 to 2026-12-06. Friday basis: 2026-11-13, 11-20, 11-27 and 12-04. All data is fictional.

Verification tags:
- **[VERIFIED]** means I re-ran `scripts/pizzeria_calc.py` and the result matched.
- **[CORRECTED]** means I changed a specialist's output, with the reason given.
- **[ASSUMPTION]** means the figure is not in the data.

---

## 1. Executive summary

- **Demand.** **168.0 orders, $5,051.55 revenue and 222.6 whole pizzas** expected from 14:00 to close. The peak is **19:00 (33.6 orders, 46.2 pizzas)**. [VERIFIED: `forecast --weekday Friday --uplift 0.40 --from-hour 14`]
- **Biggest risk: the kitchen is the bottleneck.**
  - After restaffing, the make line does about **24–30 pizzas/h**. Demand from 18:00 to 21:00 is 38–46/h.
  - We will **throttle intake to about 30 pizzas/h from 18:15** and quote realistic times: takeout 45–55 min, delivery 75–90 min.
- **Seven ingredients run out tonight without action.**
  - Dough runs out in the 18:00 hour.
  - Mozzarella and pepperoni run out in the 19:00 hour.
  - Boxes, basil and tiramisu run out in the 20:00 hour.
  - Sauce runs out in the 21:00 hour.
  - Purchasing plan: **2 same-day POs ($519.30)** plus **1 local cash-and-carry run (about $153.70, prices assumed)**. Order deadlines are **14:15 and 14:30**.
- **Restaffing.**
  - Call in **Hannah** as make-line 2, **Sam** as driver 3 and **Nina** for a 1-hour peak surge. **Jules** moves to phones.
  - Labor is **$1,206.00, about 23.9% of forecast revenue**, which is +$16.75 vs the original plan. No overtime.
- **Service recovery for T510–T515.** About **$53.25 in credits and refunds**, all within policy caps. One allergy order is held for a manager check. The 8-pizza party order is declined for 19:30 and offered for **20:30**, pending Marco's sign-off.

## 2. Demand outlook (sales-analyst)

| Metric | 4-Friday baseline (14:00+) | Forecast 2026-12-11 (+40%) |
|---|---|---|
| Orders | 120.0 | **168.0** |
| Revenue | $3,608.25 | **$5,051.55** |
| Whole pizzas | 159.0 | **222.6** |
| AOV | about $30.07 | about $30.07 (the uplift is applied to volume) |

The full day is 209.3 orders and $6,267.71. [VERIFIED for the 14:00+ figures]

**Hourly forecast (orders / whole pizzas)** [VERIFIED]

| 14 | 15 | 16 | 17 | **18** | **19** | **20** | 21 | 22 |
|---|---|---|---|---|---|---|---|---|
| 6.6 / 8.4 | 4.9 / 8.0 | 11.5 / 16.8 | 17.8 / 20.6 | **30.1 / 38.8** | **33.6 / 46.2** | **30.8 / 37.8** | 23.8 / 32.9 | 8.8 / 12.9 |

- **Channel mix:** dine-in 35.0%, delivery 34.4%, takeout 30.6%. That is about 59, 58 and 51 orders. [VERIFIED]
- **Top items** (remaining day): Pepperoni 61.9, Margherita 45.8, Soda 32.9, Garlic Knots 29.4, Pepperoni Slice 28.3, Cheese Slice 26.6, BBQ Chicken 25.5, Supreme 24.8. Pepperoni and Margherita are about 48% of pizza units, so protect them first.
- **Timing:** the game ends at 18:30, so expect the surge from about 18:30 to 20:30. 19:00–20:00 may run 35–40 orders/h. [ASSUMPTION: analyst judgement]
- **Caveats:**
  - The uplift is applied flat across all hours.
  - Four Fridays is a small sample, and 2026-11-27 was the day after Thanksgiving.
  - The data has no event history.
  - Because we will throttle intake, **realised revenue will probably be below $5,051.55**. The gap is lost demand we accept to protect quality.

## 3. Inventory actions (inventory-manager)

**Shortages vs forecast, with a 15% buffer** [VERIFIED: `ingredients --weekday Friday --uplift 0.40 --from-hour 14 --buffer 0.15`]

| Ingredient | On hand | Need (buffered) | Gap | Runs out (tool) | Status |
|---|---|---|---|---|---|
| Dough ball | 95 | 280.8 | -185.8 | 18:00–18:59 | CRITICAL |
| Mozzarella | 48 lb | 129.6 | -81.6 | 19:00–19:59 | CRITICAL |
| Pepperoni | 14 lb | 27.0 | -13.0 | 19:00–19:59 | CRITICAL |
| Pizza box (large) | 110 | 165.8 | -55.8 | 20:00–20:59 | CRITICAL |
| Fresh basil | 10 oz | 15.8 | -5.8 | 20:00–20:59 | CRITICAL (expires in 1 day) |
| Tiramisu portion | 6 | 10.1 | -4.1 | 20:00–20:59 | CRITICAL |
| Tomato sauce | 70 lb | 87.3 | -17.3 | 21:00–21:59 | CRITICAL |
| Grilled chicken | 9 lb | 10.3 | -1.3 | none (buffer only) | LOW |
| All others (wings 38 lb, soda 240, and others) | | | positive | none | OK |

**Purchase orders**

All POs are placed by Marco. Supplier terms come from `data/suppliers.csv` and are [VERIFIED].

| PO | Supplier | Items | Qty | Cost | Order by | ETA |
|---|---|---|---|---|---|---|
| PO-1 | SUP2 Valley Dairy Co-op (4h lead, cutoff 15:00, $35 fee) | Mozzarella @ $3.40; Tiramisu @ $2.40 | 90 lb; 6 | $306.00 + $14.40 + $35.00 = **$355.40** | **14:15** | 18:15 |
| PO-2 | SUP3 Prime Cuts (4h lead, cutoff 15:30, $40 fee) | Pepperoni @ $5.20; Grilled chicken @ $4.90 | 21 lb; 3 lb | $109.20 + $14.70 + $40.00 = **$163.90** | **14:30** | 18:30 |
| RUN-1 | Local cash-and-carry [ASSUMPTION: source and prices not in the data; costed at data unit costs] | Dough balls; boxes; tomato sauce; basil | **150**; 60; 20 lb; 8 oz | about $97.50 + $27.00 + $22.00 + $7.20 = **about $153.70** | Leave **14:45**, back by **16:00** | 16:00 |
| **Total** | | | | **about $673.00** | | |

- **Why we order early:** if we order at the cutoff, mozzarella arrives at 19:00 and pepperoni at 19:30. Both would land during or after their run-out window, so we order 45–60 min before the cutoffs.
- **Why the run is local:** SUP1 (dough and sauce) and SUP5 (boxes) have no same-day delivery. SUP4's $60 minimum and $25 fee are not worth paying for $7 of basil.
- **[CORRECTED] Dough quantity: 150, not the 190 the specialist suggested.** The specialist's figure covers full forecast demand. The kitchen can only produce about 24–30 pizzas/h at peak, and over-proofed dough is already our #3 waste line ($44.23). 95 + 150 = 245, which covers the unbuffered need of 244.2 and more than capacity-limited output. See Decisions D2.

**86 (sell-out) risks after the purchases**

| Item | Risk | Trigger / action |
|---|---|---|
| All pizzas, slices and knots (dough) | Critical if RUN-1 fails | If no dough is in house by 16:30, apply the 86 plan: slices and knots first, then specialty pizzas. Keep Pepperoni and Margherita. |
| Margherita (basil) | Medium: 10 oz on hand covers about 33 pizzas vs 45.8 forecast | Basil goes on Margherita only. If it runs out, serve "basil-light" and tell the guest at order time. Do not 86 the pizza. |
| Mozzarella and pepperoni items | Low if the POs arrive on time | If PO-1 isn't in by 18:30, or PO-2 by 18:45, 86 Four Cheese first, then Supreme. |
| BBQ Chicken | Low to medium | 86 it at 21:00 if under 1 lb of chicken is left. Keep wings. |
| Large pizzas for takeout and delivery (boxes) | Low after RUN-1 | If under 15 boxes are left, take dine-in and slices only. |
| Tiramisu | Low after PO-1 | Allow it to sell out. |

**Waste actions**

The waste log for 2026-11-23 to 2026-12-06 totals $232.60. [VERIFIED source: `waste`]

1. **Spinach & Mushroom White feature, 17:00–20:00.** Spinach (13 lb) and mushrooms (19 lb) expire tomorrow, and the forecast uses only about 3.5 lb and 8.9 lb. Use leftovers for the staff meal.
2. **Wings + soda combo.** We have 38 lb of wings against 22 lb needed, and they expire in 2 days. Soda is overstocked. Do **not** reorder wings.
3. **Veggie Garden slice special** to use green peppers, which expire in 2 days. No produce goes on any PO.
4. **Dough:** proof RUN-1 dough in two staggered batches (16:30 and 17:30) to avoid over-proofing.

## 4. Staffing & kitchen plan (operations-manager)

**Revised schedule** [VERIFIED roster, availability and headroom: `staff --date 2026-12-11`]

| Employee | Station | Hours | Change |
|---|---|---|---|
| Marco (E01) | Manager / expo / quality gate | 14:00–23:30 | Also does the 14:45–16:00 RUN-1 |
| Priya (E02) | Make-line 1 | 16:00–23:30 | No change |
| **Hannah (E04)** | **Make-line 2** (replaces Diego) | **16:00–23:30** | CALL IN by 14:15. 7.5 h of 8 h headroom. |
| **Nina (E13)** | **Make-line 3, surge** | **19:00–20:00** | CALL IN. Only 1 h of headroom. **[CORRECTED]** from 18:30–19:30 so she covers the busiest hour, 19:00. Any extension is overtime and needs GM approval; currently **not approved**. |
| Tomas (E05) | Oven + bake QA | 16:30–23:30 | No change |
| Aisha (E06) | Phones / online | 16:00–22:00 | No change |
| **Jules (E12)** | **Counter / phones #2** (replaces Ben) from 18:00–22:00 | 17:00–23:00 | Reassigned. Dining room before 18:00 and after 22:00. |
| Lena (E08), Kofi (E09) | Delivery | 16:30 / 17:00–23:30 | No change. Kofi has 2 h of headroom, so do not extend him. |
| **Sam (E10)** | **Delivery driver 3** | **17:00–23:30** | CALL IN by 14:15 |
| Rosa (E11) | Prep, then topping staging for the line | 14:00–22:00 | Holds the store 14:45–16:00 while Marco is on RUN-1 |

- **Labor:**
  - Added Hannah, Sam and Nina for $240.25. Saved Diego and Ben for $223.50.
  - The revised plan is **$1,206.00**, about **23.9%** of $5,051.55. The original was $1,189.25, or 23.5%.
  - Figures are consistent with the tool's rates and hours. [VERIFIED inputs]
- **Overtime:** none, **assuming** weekly hours already include today's shift. [ASSUMPTION] Otherwise Nina's single hour would be overtime.

**Capacity and quotes** [ASSUMPTION: 12 pizzas/h per maker, oven 55/h, 2.5 deliveries/h per driver, 25 orders/h per cashier]

| Hour | Pizza demand | Make-line capacity | Backlog at end of hour |
|---|---|---|---|
| 18 | 38.8 | 24 | about 15 |
| 19 | 46.2 | 36 (Nina) | about 25 |
| 20 | 37.8 | 24 | about 39 without throttling |

The oven peaks at about 84%. **The make line is the bottleneck**, so intake throttling is required. Each delivery hour is 3–4 orders short with 3 drivers, so use batching.

**Quotes** (Marco signs off):

| Window | Takeout | Delivery |
|---|---|---|
| Until 17:30 | 20–25 min | 40–45 min |
| 17:30–18:30 | 30 min | 55 min |
| **18:30–21:30** | **45–55 min** | **75–90 min** |
| 21:30 onward | 40 min | 65 min |

Revert to 30 / 55 when the backlog is under 10 pizzas.

**Workflow changes**

1. **Intake throttle.** From 18:15, cap intake at about 30 pizzas/h. Pause online ordering when more than 12 pizzas are open, and resume when fewer than 8 are open.
2. **Limited menu, 18:30–21:00.** Serve the top sellers: Pepperoni, Margherita, BBQ Chicken, Supreme, Knots and Wings, plus the Spinach & Mushroom feature, which uses expiring stock.
3. **Pre-stage bases 16:00–17:30.** Sauce and cheese the Pepperoni and Margherita bases while there is spare capacity.
4. **Undercooked prevention (T512).**
   - Tomas checks the oven setpoint at 16:30 and 18:15.
   - A timer runs on every pizza (7–8 min).
   - Check the bottom char and center at the cut station. Anything pale goes back in for 60–90 s.
   - **Never pull early to beat the queue.**
5. **Missing-item check (T511).** Marco ticks every bag against its ticket, including sides, before it leaves.
6. **Phone fix (T515).** Two people on phones from 18:00. The greeting states the current quote and offers the online link or a callback.
7. **Delivery batching.** Up to 3 orders per trip in the same zone, but hold no hot order more than 5 min.
8. **Allergy gate (T514).** Any ticket with an allergy note is held until Marco has checked it against `data/recipes.csv`.
9. **Breaks.** No breaks 18:15–21:30.

**Prep list** (owner, done-by):
- **Dough:** temper the 95 on hand by 16:30; proof RUN-1 dough at 16:30 and 17:30 (Rosa, Priya).
- **Sauce:** portioned by 16:30 (Rosa).
- **Mozzarella and pepperoni:** portion the on-hand stock by 17:00. Portion delivered stock on arrival (Rosa).
- **Chicken:** held by 17:30 (Tomas).
- **Wings:** tray-ready by 17:45 (Tomas, Hannah).
- **Knots and garlic butter:** ready by 17:45 (Rosa).
- **Boxes:** folded in batches of 30 from 16:00 (Rosa, Marco).

## 5. Customer service actions (customer-service)

**[CORRECTED] owners and response times.**
- The specialist named an owner, "Sofia", who is not in `data/employees.csv`. Replies go to Jules, the counter/phones lead from 18:00, using these pre-approved drafts. Marco handles approvals.
- The specialist timed every reply from 18:55. I re-based each respond-by time to **ticket time + 10 min**.

| Ticket | Customer | Issue | Remedy (vs policy cap) | Owner | Respond by |
|---|---|---|---|---|---|
| **T514** (P1, safety) | C-2290 | Nut allergy, asks about pesto/pine nuts | Pesto is **not on our menu**, and pine nuts and other nuts **do not appear** in `recipes.csv` or `menu.csv`. Give the cross-contact warning: shared equipment handles nuts, wheat and dairy. Never say "nut-free". **Hold F-0152** until Marco has checked it against recipes. Tiramisu has no ingredient breakdown on file, so if the order includes tiramisu, tell the customer we can't confirm its ingredients. $0. | Marco | **18:57** |
| T510 | C-4410 | Delivery late: due 17:50, still out at 18:05 | **[CORRECTED]** The remedy is now conditional. Give a firm ETA from dispatch. If delivered before 18:35 (15–45 min late), give a **$5 credit** (cap $10). If still out at 18:35 or later (more than 45 min late), give a **50% refund of $21.25** (cap 50%). | Jules (reply), Marco (ETA) | **18:15** |
| T511 | C-1187 | Garlic knots missing | Refund the $6.00 knots **plus a $5.00 credit = $11.00** (cap is item + $5) | Jules | **18:30** |
| T512 | C-5521 | Dine-in Margherita: undercooked, little basil | Free remake through the doneness check, or a $16.00 refund, **plus a $5.00 credit** (cap is item + $5 = $21.00). Say plainly that basil is low tonight. | Marco (at the table) | **18:42** |
| T513 | C-6034 | Gluten-free crust? 8 pizzas by 19:30? | **No gluten-free crust** (policy), plus the cross-contact warning. **19:30 is declined**: the 45 min notice is met, but capacity is not. Offer **20:30 delivery** if Marco signs off **and** RUN-1 dough is in house. Steer away from Margherita because of the basil. $0. | Marco (sign-off), Jules (callback) | **18:50** |
| T515 | C-7719 | Phone busy 10 min, ordered elsewhere | Apology plus a **15% next-order code** (the policy maximum, justified because we lost the sale). Mention the new phone greeting and callback. | Jules | **19:05** |

**Comp exposure:** $5.00–$21.25 (T510) + $11.00 + $21.00 = **$37.00–$53.25**, plus one 15% code. Draft reply texts (each under 90 words) are in the customer-service output and were used as given.

## 6. Decisions & trade-offs

| # | Conflict | Decision | Why (one line) |
|---|---|---|---|
| D1 | Forecast demand (38–46 pizzas/h) vs make-line capacity (24–36/h) | Throttle intake to about 30/h from 18:15, limit the menu, quote 45–55 / 75–90 | Safety and guest experience come before revenue: late, undercooked food costs more in comps and reviews than the sales we turn away. |
| D2 | Inventory wants 190 dough balls; ops says the kitchen can't use them | Buy **150** | 245 total covers the unbuffered need, and over-proofing is a known waste line. |
| D3 | Realistic quotes exceed the policy "busy" quotes (30 / 55) | Use the realistic quotes, approved by Marco | Honest quotes stop T510-style complaints from repeating. |
| D4 | Customer-service plan vs kitchen for the T513 party order at 19:30 | Decline 19:30 and offer 20:30, conditional | 8 pizzas on top of a 25-pizza backlog at the 19:00 peak would push every other order later. |
| D5 | Nina's single surge hour placed at 18:30–19:30 | Move it to 19:00–20:00 | 19:00 is the busiest hour (46.2 pizzas). |
| D6 | Order POs at the cutoff (cheaper on nothing) vs early | Order by 14:15 / 14:30 | Cutoff ETAs (19:00, 19:30) land inside the run-out window. |
| D7 | T510 remedy: the specialist applied 50% because it assumed it was now 18:55 | Make it conditional on actual lateness | The policy tier depends on minutes past the quote, not on when we reply. |
| D8 | Marco leaves for RUN-1 during service | Allowed 14:45–16:00, with Rosa covering | Low traffic then (4.9–6.6 orders/h), and dough is the #1 risk. |

## 7. Timeline (Friday 2026-12-11)

| Time | Action | Owner |
|---|---|---|
| 14:10 | Call in Hannah (16:00), Sam (17:00) and Nina (19:00–20:00); confirm by phone | Marco |
| **14:15** | Place **PO-1** with SUP2: 90 lb mozzarella, 6 tiramisu ($355.40) | Marco |
| **14:30** | Place **PO-2** with SUP3: 21 lb pepperoni, 3 lb chicken ($163.90) | Marco |
| 14:30 | Call the local cash-and-carry to confirm stock of dough, boxes, sauce and basil | Marco |
| 14:45–16:00 | **RUN-1**: 150 dough, 60 boxes, 20 lb sauce, 8 oz basil. Rosa holds the store. | Marco / Rosa |
| 16:00 | Hannah and Priya on the line; start folding boxes; brief the team on quotes, the throttle and the allergy gate | Marco |
| 16:30 | Oven setpoint check; dough batch 1 proofing; sauce portioned. **No dough in house means the 86 plan** | Tomas / Rosa |
| 16:30–17:30 | Pre-stage Pepperoni and Margherita bases | Priya, Hannah |
| 17:00 | Spinach & Mushroom feature and wings combo go live; Sam on the road | Aisha / Marco |
| 17:30 | Dough batch 2; switch quotes to 30 / 55 | Rosa / Aisha |
| 17:45 | Wings, knots and chicken ready | Tomas, Rosa |
| 18:00 | Jules moves to counter/phones #2 | Jules |
| 18:15 | **PO-1 arrives** (escalate if not in by 18:30); second oven check; **intake throttle on**; break freeze starts | Marco / Tomas |
| 18:15 | T510 reply | Jules |
| 18:30 | **PO-2 arrives** (escalate if not in by 18:45); quotes go to 45–55 / 75–90; limited menu on; T511 reply | Marco / Aisha / Jules |
| 18:42 | T512 recovery at the table | Marco |
| 18:50 | T513 callback with the 20:30 offer, after Marco's sign-off | Jules |
| 18:57 | T514 allergy reply and F-0152 hold | Marco |
| 19:00–20:00 | Nina on make-line 3 | Nina |
| 19:05 | T515 direct message | Jules |
| 20:00 | Stock check on basil, boxes and chicken; decide on the 86s | Marco |
| 21:00 | Chicken check (86 BBQ Chicken if under 1 lb) | Tomas |
| 21:30 | Break freeze ends; quotes go to 40 / 65; full menu back if the backlog is under 10 | Marco |
| Close | Log waste; count stock for spinach, mushrooms, wings and dough; write the comps summary | Rosa / Marco |

## 8. KPIs to monitor tonight

| KPI | Target | Contingency trigger → action |
|---|---|---|
| Open pizza backlog | 12 or fewer | Over 12 → pause online/phone intake. Over 20 → also 86 the slices and Spinach & Mushroom feature. |
| Takeout / delivery made on time vs quote | 90% or more within the quote | 3 deliveries more than 15 min past quote in 1 h → add 15 min to all quotes. |
| Undercooked or remake complaints | 0 after T512 | 1 more → Tomas re-checks the oven setpoint, and bake time goes up by 1 min. |
| Missing-item complaints | 0 after T511 | 1 more → Marco double-checks every bag at expo. |
| Phone abandon / busy reports | 0 after T515 | 1 more → Jules goes on phones only; Marco takes the counter. |
| Dough in house | 245 by 16:00 | Under 150 at 16:30 → 86 plan (slices and knots first). |
| PO arrivals | PO-1 by 18:30, PO-2 by 18:45 | Late → 86 Four Cheese, then Supreme; push Margherita and Pepperoni to protect them. |
| Basil / boxes / chicken | Over 2 oz / over 15 / over 1 lb at 20:00 | Below threshold → basil-light Margherita / dine-in and slices only / 86 BBQ Chicken. |
| Comps total | $53.25 or less (T510–T515) | Over $75 → Marco reviews every new comp. |
| Labor % | About 23.9% | Any overtime request → GM approval only. |
| Revenue 14:00–close | $5,051.55 forecast; under the throttle, $4,300 is acceptable [ASSUMPTION] | Under $4,000 by 21:00 → review throttle settings for next Friday. |

## 9. Delegation log

| # | Specialist | Task | Inputs passed | Result | Orchestrator check |
|---|---|---|---|---|---|
| 1 | sales-analyst | Baseline, +40% forecast, hourly peaks, item and channel mix | Scenario facts, file paths, date | **Succeeded** | [VERIFIED] `forecast --weekday Friday --uplift 0.40 --from-hour 14`: all figures match |
| 2 | inventory-manager (parallel with 3) | Shortages, POs, 86 risks, waste | Verified forecast, file paths, supplier terms | **Succeeded** | [VERIFIED] `ingredients ... --buffer 0.15` and `suppliers.csv`. [CORRECTED] dough 190 → 150 (D2) |
| 3 | operations-manager (parallel with 2) | Restaffing, capacity, quotes, prep, workflow | Verified forecast, call-outs, inventory caveat | **Succeeded** | [VERIFIED] `staff --date 2026-12-11`; labor totals match the tool's rates and hours. [CORRECTED] Nina moved to 19:00–20:00 (D5) |
| 4 | customer-service | T510–T515 replies within policy | Kitchen capacity, realistic quotes, stock limits, workflow fixes | **Succeeded, with corrections** | Checked `service_policies.md` and confirmed no pesto/nuts in `recipes.csv`/`menu.csv`. [CORRECTED] made-up owner "Sofia" → Jules/Marco; respond-by times re-based; T510 remedy made conditional (D7) |

**Assumptions carried into this plan:**
- The local cash-and-carry source and its prices are not in the data.
- Pack sizes are not in the data.
- The capacity rates (12 pizzas/h per maker, oven 55/h, 2.5 deliveries/h per driver, 25 orders/h per cashier) are assumed.
- Weekly hours are assumed to already include today's shift.
- Today's actual sales before 14:00 are not reflected in the forecast.
