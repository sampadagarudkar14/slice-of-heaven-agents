<!-- Extracted from the Write call that was DENIED in run 1 (tests/logs/friday-orchestrator-run1.jsonl). Not saved by the agent itself. -->

# Slice of Heaven: Friday 2026-12-11 action plan
**Prepared:** 14:00 by Gianna Rossi (GM). **Sources:** the four specialist reports plus GM cross-checks against `data/`. All data is fictional.

> **Timing note.** Tickets T510–T515 are stamped 18:05–18:55 tonight, which is later than this 14:00 plan. They are treated as expected incidents. The replies below are pre-approved and are sent as each ticket arrives.

---

## 1. Executive summary
- **Demand:** about **209 orders, $6,268 revenue, and 281 whole pizzas plus 69 slices** (+40% on the 4-Friday average of 149.5 orders and $4,477). The peak is **19:00, at about 42 orders and 58 pizzas/hr**. The window 18:00–21:00 holds about 118 orders.
- **Dough is the main constraint tonight. Without it, the evening fails.**
  - 95 dough balls are on hand against about **253 needed from 14:00 to close**. The supplier needs 24 h.
  - With no action, **pizza runs out at about 17:45**.
  - An emergency local dough purchase and an in-house dough check start at 14:15.
- **Purchasing:**
  - **$915.80 in purchase orders**, of which $526.30 is for tonight (cheese, pepperoni, chicken and tiramisu). They must be placed **by 14:15** so delivery arrives at about 18:15.
  - A **cash-and-carry run** for dough, boxes, basil and sauce is estimated at more than $165. That is the price at our cost; actual retail prices will be higher.
- **Staffing:**
  - Diego's shift is covered by Hannah plus Nina at the peak, and Ben's by Jules. Sam is added as a third driver.
  - **Labor is about $1,254, or about 20.0% of forecast revenue**, including about $43.50 in overtime premium, which the GM approved.
- **Delivery capacity is the second bottleneck.** Delivery is capped at about 9 per hour from 18:00 to 21:00, and busy-night quotes go up to **75 min delivery and 45 min takeout**, with GM sign-off. Expect to move about 15 delivery orders to pickup or turn them away.

## 2. Demand outlook (sales-analyst)
| Metric | 4-Fri baseline | Tonight (+40%) |
|---|---|---|
| Orders | 149.5 | **209** |
| Revenue | $4,476.94 | **$6,267.71** |
| AOV | $29.95 | $29.95 |
| Whole pizzas (P01–P08) | ~200 | **281** (by item sum; the analyst's headline was 276.5) |

**Hourly forecast.** This is scenario B, with all of the uplift falling in 17:00–21:00. Operations uses it for staffing.

| Hour | 16 | 17 | 18 | **19** | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|
| Orders | 8 | 22 | 38 | **42** | 38 | 17 | 6 |
| Pizzas | 12 | 26 | 48 | **58** | 47 | 24 | 9 |

- **Top items:** Pepperoni 75, Margherita 60, Pepperoni Slice 36, Cheese Slice 33, Supreme 33, BBQ Chicken 31, Garlic Knots 37, Wings 24, Soda 44.
- **Channel mix:** delivery 74 (35%), dine-in 72 (35%), takeout 63 (30%). Phone and app orders are not recorded separately.
- **Assumptions and gaps:**
  - Only 4 Fridays of history are available, and one is the day after Thanksgiving, so figures are about ±10%.
  - The +40% is management's judgment, not something the data shows.
  - Expect 19:00 to run above forecast because the game ends at 18:30.

## 3. Inventory actions (inventory-manager)

### 3a. Requirement vs on hand
Remaining demand runs 14:00 to close, with a 15% buffer.

| Item | On hand | Need | Gap | Run-out with no action |
|---|---|---|---|---|
| **Dough ball** | 95 | 291 | **196** | **~17:45** |
| **Mozzarella** | 48 lb | 134 lb | **86 lb** | ~18:00 |
| **Large box** | 110 | 174 | **64** | ~19:30 |
| **Tiramisu** | 6 | 12 | 7 | ~18:45 |
| **Pepperoni** | 14 lb | 27 lb | **13 lb** | ~18:55 |
| **Basil** | 10 oz | 17 oz | 7 oz | ~19:20 |
| Tomato sauce | 70 lb | 90 lb | 20 lb | ~20:30 |
| Grilled chicken | 9 lb | 10.2 lb | 1.2 lb | near close |

Wings (38 lb), romaine, soda, mushrooms, spinach and sausage are all in surplus.

### 3b. Purchase orders. Marco places them by 14:15.
| Supplier | Items | Cost | Order by | ETA |
|---|---|---|---|---|
| SUP2 Valley Dairy | Mozzarella 90 lb ($306.00), Tiramisu 7 ($16.80), same-day fee $35 | **$357.80** | **14:15** (cutoff 15:00) | ~18:15 |
| SUP3 Prime Cuts | Pepperoni 20 lb ($104.00), Chicken 5 lb ($24.50), same-day fee $40 | **$168.50** | **14:15** (cutoff 15:30) | ~18:15 |
| SUP1 Golden Crust | Dough 220 ($143.00), Sauce 40 lb ($44.00) | $187.00 | today (24 h lead) | Sat ~14:00. **Not for tonight.** |
| SUP5 PackRight | Boxes 450 ($202.50) | $202.50 | today (48 h lead) | Sun ~14:00. **Not for tonight.** |
| **Total** | | **$915.80** | | |

**Emergency local run.** Rosa or a runner leaves by **14:30** and is back by **16:00**. The list is assumed; local sources and retail prices are not in our data.

| Item | Target qty | Proxy cost (inventory price) |
|---|---|---|
| Dough balls (wholesaler or bakery) | **≥160**, target 196 | $104–$127 |
| Large boxes | ≥70 | ~$32 |
| Basil | 8 oz | ~$7 |
| Tomato sauce | 20 lb | ~$22 |

In parallel, Marco checks flour and yeast stock at 14:15. Flour is not tracked in `inventory.csv`. If flour is available, Nina or Priya makes in-house dough at 15:00 for an 18:00 proof.

### 3c. 86 risks and substitutions
- **Dough.**
  - If the local run brings back fewer than 100 balls, **86 Garlic Knots from 17:00**. Each order of knots uses 0.5 dough ball.
  - Sell slices rather than pies wherever possible. A slice uses 0.125 dough ball.
  - Use wings and Caesar salad as the fallback items, since neither uses dough.
- **Mozzarella:** portion to 0.45 lb on every pizza until the 18:15 delivery.
- **Pepperoni:** if it runs out before 18:15, offer a sausage version of P02. Sausage has about 9 lb spare. The customer must agree first, and the swap needs manager approval.
- **Tiramisu:** sell 6 and the 7 arriving at 18:15, 13 in total, then 86.
- **Margherita basil:** a fixed 0.3 oz cup per pizza, added after the bake. If the local basil does not arrive, cut to 0.2 oz and tell guests when they order.
- **Boxes:** if fewer than 30 remain, stop delivery and offer dine-in or bring-your-own pickup.

### 3d. Waste actions
- **Mushrooms and spinach** expire in 1 day, with about 7 lb and 8 lb spare. Run a "White Garden" slice special and push P05 and P08 as substitutes.
- **Wings** expire in 2 days, with about 15 lb spare. Promote them as the no-dough item tonight and Saturday.
- **Romaine:** push Caesar Salad as an add-on.
- **Proofing:** proof dough in batches that follow the order curve. Over-proofing loses 4–9 balls a day in the waste log.
- **Chicken:** the order is held to 5 lb because chicken is wasted almost every day.
- **Waste log** is missing 12-07 to 12-10. It needs updating before Saturday's order.

## 4. Staffing & kitchen plan (operations-manager)

### 4a. Call-out coverage
| Gap | Cover | Shift | Cost | Overtime |
|---|---|---|---|---|
| Diego (maker) | **Hannah** | 16:00–23:30 | $131.25 | none (31.5 of 32 h) |
| Peak 4th maker | **Nina** | 18:00–21:30 | $63.00 + premium | **2.5 h OT, approved by GM** |
| Peak 5th line | **Marco** on line 4 | 18:00–21:00 | in shift | none (held at 45 of 45 h by leaving at 23:00) |
| Ben (cashier) | **Jules**, moved from server to phones and cash | 17:00–21:00 | $52.00 | none (30 of 30 h) |
| Driver capacity | **Sam**, added | 17:00–23:30 | $91.00 | none |
| Delivery | **Kofi** | 17:00–22:00 (shortened) | $70.00 + premium | **3 h OT, approved by GM** |

### 4b. Revised schedule
| Person | 14–16 | 16–17 | 17–18 | 18–21 | 21–close |
|---|---|---|---|---|---|
| Marco | Purchase orders, dough check, briefing | Manager | Manager and quotes | **Make-line 4** | Expo, counter, close at 23:00 |
| Rosa | Local run, then prep | Prep: portion cheese and pepperoni | Prep: stage skins | **Expo and bag-check** | Dish, leaves 22:00 |
| Priya | Dough and skins from 15:00 | Line 1 | Line 1 | Line 1 | Line 1, close 23:30 |
| Hannah | n/a | Line 2 | Line 2 | Line 2 | Line 2, until 23:30 |
| Nina | n/a | n/a | n/a | Line 3 | until 21:30 |
| Tomas | n/a | Oven from 16:30 | Oven | **Oven and quality control** | Oven, until 23:30 |
| Aisha | n/a | Counter and phones | Counter and pickup | Counter and pickup | until 22:00 |
| Jules | n/a | n/a | **Phones and cash** | Phones and cash | leaves 21:00 |
| Lena, Sam | n/a | Lena from 16:30 | Delivery | Delivery | until 23:30 |
| Kofi | n/a | n/a | Delivery | Delivery | leaves 22:00 |

Dine-in switches to **order at the counter** from 17:00. Aisha and Rosa run food during lulls.

### 4c. Capacity and workflow
- **Make-line:** 4 makers produce about 48 pizzas/hr from 18:00 to 21:00. The line is short about 10 pizzas at 19:00.
- **Oven:** about 55 pizzas/hr, or about 39–42 once wings and knots take their share. The backlog builds to about **25 pizzas at 19:00 and 30 at 20:00**. It clears around 21:50.
- **Drivers:** 3 drivers can handle about 7.5 deliveries/hr against demand of 13–15. Delivery is capped at **about 9/hr** within a 2-mile radius. If the first 30 minutes of trips don't support that rate, fall back to 7–8/hr.
- **Prep pars:**

| Deadline | Prep task | Quantity |
|---|---|---|
| 16:30 | Rack all dough | all balls on hand |
| 17:00 | Cheese bags (8 oz) | 120 |
| 17:00 | Pepperoni cups (5 oz) | 80 |
| 17:30 | Basil cups (0.3 oz) | 60 |
| 17:30 | Pre-bake 2 pepperoni pies and 1 cheese pie | 24 slices |
| 17:45 | Stretch skins | 24, refilled when under 12 |
| 17:45 | Wings | 1 tray every 20 min |

- **Controls:**
  - **Expo and bag-check (Rosa)** counts every item against the ticket, then seals and initials the bag. This addresses ticket T511.
  - **Oven quality control (Tomas)** sets a 7-minute minimum bake, rotates each pie at about 4 minutes, and checks the center and base of 1 in 5 Margheritas. This addresses T512.
  - **Phones (Jules):** a recorded greeting with the current quote that pushes callers to the app, a 90-second call cap, and a callback within 10 minutes. This addresses T515.
  - **Delivery batching:** dispatch at 2 orders per zone or after 6 minutes, with at most 3 orders per run.

## 5. Customer service actions (customer-service)
| Ticket | Priority | Remedy | $ | Owner | Respond by |
|---|---|---|---|---|---|
| **T514** nut allergy, "pesto?" (F-0152) | **P1 safety** | Hold the order. Pesto is **not on our menu**, which the GM checked in `menu.csv` and `recipes.csv`. No nut ingredients are on file, but nuts are handled on shared equipment, so cross-contact can't be ruled out. Never call it "safe". Marco calls and offers a cancellation or refund. | $0, or a $36 refund if cancelled (**Marco approves**) | **Marco** | 5 min |
| **T510** late delivery (quoted 40 min, due 17:50) | P2 | $5 credit now. If not delivered by 18:35, more than 45 min late, give a 50% refund ($21.25) or a free remake. | $5, up to $21.25, within policy | Marco (driver status), Jules (call) | 5 min, decide at 18:35 |
| **T512** undercooked, light on basil (dine-in) | P2 | Marco goes to the table. Offer a free remake of a *different* pizza, checked by oven quality control, or a full refund. | $16 refund, or the cost of a remake | **Marco**, Tomas | immediately |
| **T513** gluten-free and 8 pizzas by 19:30 | P2 | No gluten-free crust. **Decline 19:30.** Offer **takeout pickup at 20:30 or later**, or a smaller order sooner. Marco must sign off and dough must allow it. | $0 | Jules (callback), **Marco** signs off | 10 min |
| **T511** garlic knots missing | P3 | Refund the knots plus a $5 credit. No remake: knots use dough and oven time. | $11 (at the policy maximum) | Aisha, Rosa | 15 min |
| **T515** phone busy on social media | P3 | Public apology, then a direct message with a 10% off code for the next order. | 10% | Jules | 30 min |

- The full reply texts, each under 90 words, are in the customer-service report. Send them as written.
- **Staff script for sold-out items:** "Sorry, [item] is sold out. I can suggest [Four Cheese / Hawaiian / Veggie / Spinach & Mushroom White] or wings and Caesar salad, which come out quickly. Your updated time is [quote for this hour]."
- Do not offer to remake any item that is sold out.

## 6. Decisions & trade-offs
1. **Delivery quotes of 65–75 min, above the 55 min busy-night policy: approved by the GM.** A quote we can keep is better than a broken quote that costs a credit. T510 shows the cost of a tight quote.
2. **Delivery capped at about 9/hr, overflow sent to pickup.** Three drivers can't carry 13–15 orders an hour. About 15 orders move to pickup or are lost, roughly $450 at risk. That is better than late deliveries and refunds.
3. **Dough: both fixes started, plus a rationing rule.** Inventory proposed a local purchase and operations proposed making dough in-house. Neither is certain, so both start at 14:15.
   - If the dough on hand at 16:30 is under **200**, knots are 86'd from 17:00 and slices get priority.
   - If it is under **150**, delivery is limited to 6/hr from 17:00.
4. **Basil: no same-day order from the produce supplier.** The order would be $85 including minimum and fee, for a 7 oz gap. Basil is bought on the local run instead. Inventory's view wins over operations' because basil is wasted almost every day.
5. **Overtime approved for Nina (2.5 h) and Kofi (3 h), about $43.50 in premium.** Without them, the make-line is short at 19:00 and the drivers are short at the peak. Safety and the guest experience come before labor cost.
6. **T513 party order: 19:30 declined, 20:30 pickup offered.** The 45-minute notice rule is only just met, the oven backlog is about 25 pizzas at 19:00, and dough is scarce. Splitting the order to get around the 6-pizza rule is not allowed.
7. **T512 and T511: offer a refund or a different item, not a like-for-like remake.** Margherita and knots are short on stock and the oven is the bottleneck.
8. **Data mismatches resolved.**
   - Stock planning uses 281 pizzas (the item sum), not 276.5.
   - The hourly table runs 16:00–22:00; it covers about 171 of the roughly 179 orders expected after 14:00.
   - Sauce need: inventory's 90 lb is used, not operations' 110 lb.
   - The box estimate of 184 to-go pizzas is a proportional assumption and still needs checking.

## 7. Timeline
| Time | Action | Owner |
|---|---|---|
| **14:15** | Place the dairy order ($357.80) and the meat order ($168.50). Check flour and yeast stock. Confirm Hannah, Nina and Sam by phone. | **Marco** |
| 14:15 | Place the Saturday and Sunday restock orders: dough and sauce ($187.00) and boxes ($202.50) | Marco |
| 14:30 | Leave for the local run: dough 160–196, boxes 70 or more, basil 8 oz, sauce 20 lb. Back by 16:00. | Rosa or a runner |
| 15:00 | Priya starts. Start in-house dough if flour is available. Stretch skins. | Priya (Nina from 18:00) |
| 15:45 | Brief Jules on the phone script, the quote table and the sold-out list. Record the phone greeting by 16:30. | Marco |
| 16:00 | Hannah and Aisha start. Count dough. | Marco |
| **16:30** | **Dough decision.** Under 200: 86 knots. Under 150: delivery limited to 6/hr. Switch to busy-night quotes. | **Marco** |
| 16:30 | Rack dough. Tomas starts and posts the oven setpoint. Lena starts. | Priya, Tomas |
| 17:00 | Cheese bags (120) and pepperoni cups (80) done. Jules on phones. Kofi and Sam start. Dine-in switches to order at the counter. | Rosa, Jules |
| 17:30 | Pre-bake 24 slices. Basil cups (60) done. Launch the White Garden special. | Priya, Rosa |
| 17:45 | Staging done: 24 skins on the line, wings cycle running. | Hannah, Tomas |
| **18:00** | Peak setup: Nina on line 3, Marco on line 4, Rosa on expo and bag-check. Delivery cap of 9/hr goes live. | Marco |
| 18:15 | Receive cheese, pepperoni, chicken and tiramisu. Restock the line. | Rosa |
| 18:05–18:55 | Handle T510–T515 using section 5. **T514 first.** | Marco, Jules, Aisha |
| 18:30 | Game ends. Watch the order rate. If it is above 42/hr, pause online ordering. | Marco |
| 18:35 | Check T510 for escalation to the 50% refund. | Marco |
| Every 15 min, 18:00–21:00 | Check the queue, ticket times, dough and box counts, and the sold-out board | Marco |
| 21:00 | Jules leaves. Marco covers the counter. Quotes step down to 30 min takeout and 55 min delivery. | Marco |
| 21:30 | Nina leaves | n/a |
| 22:00 | Aisha, Rosa and Kofi leave. Count waste and log it. Count the dough left. | Rosa, Marco |
| 23:00–23:30 | Marco leaves at 23:00. Priya or Tomas closes. Send the night's KPI recap to the GM. | Priya, Tomas |

## 8. KPIs to monitor tonight
| KPI | Target | Trigger | Contingency action |
|---|---|---|---|
| Dough balls on hand at 16:30 | at least 200 | under 200 / under 150 / under 20 | 86 knots / limit delivery to 6/hr / slices, wings and salad only |
| Takeout ticket time | 35 min or less at 18:00, 45 min or less at 19:00 | over 25 min on 3 tickets, or more than 12 pizzas queued | Add 10 min to all quotes |
| Oven queue | 20 pizzas or fewer | more than 20 pizzas, or a ticket over 35 min | Pause online delivery and add 15 min to takeout |
| Delivery on time vs quote | at least 90% | 2 deliveries in a row more than 15 min late | Shrink the delivery radius and lower the cap to 7/hr |
| Order rate after the game | about 42/hr at 19:00 | over 42/hr | Pause online ordering until fewer than 12 pizzas are queued |
| Phone abandonment | under 10% | a caller waits more than 5 min, or more than 3 abandoned calls in an hour | Aisha helps on phones and the greeting pushes the app |
| Bag-check errors and missing items | 0 | 1 or more | Re-brief at expo and run a second check on sides |
| Remakes for undercooked pizza | 0 | 1 or more | Bake minimum goes to 8 min. Tomas checks every Margherita. |
| Boxes on hand | 30 or more | under 30 | Stop delivery. Pickup in bags only. |
| Revenue at 21:00 | at least $5,000 (about 80% of forecast) | under $4,500 | Review the throttles. Push the combo and wings. |
| Labor % of revenue | 20% or less | over 22% at 21:00 | Send Nina home early and cut Lena or Sam at 22:00 |
| Comp cost (credits and refunds) | $100 or less | over $150 | GM reviews the quotes and bag-check process |

## 9. Delegation log
| # | Specialist | Task | Inputs passed | Result |
|---|---|---|---|---|
| 1 | sales-analyst | 4-Friday baseline, +40% forecast, hourly, item and channel figures | Scenario facts, file paths, date | **Succeeded.** Its gaps are carried into this plan: only 4 Fridays, no size or phone-vs-app split. |
| 2 | inventory-manager | Requirement vs stock, purchase orders, sold-out risks, waste | Item forecast, totals, buffer note, remaining-day basis | **Succeeded.** Bash was denied, so it worked by hand. Local purchase prices are assumptions. |
| 3 | operations-manager | Covering the call-outs, schedule, capacity, workflow, quotes, labor | Hourly forecast (scenario B), channel mix, expected complaint types | **Succeeded.** Bash was denied partway, so cost was worked by hand. The GM checked hours and overtime against `employees.csv`. |
| 4 | customer-service | Replies and remedies for T510–T515, sold-out script | Approved quotes, stock and sold-out limits, oven backlog, owners, party-order rule | **Succeeded.** The GM checked the pesto claim against `menu.csv` and `recipes.csv`. |

**GM cross-checks:** dough, mozzarella and basil quantities checked against `inventory.csv` and `recipes.csv`; overtime figures checked against `employees.csv`; remedies checked against `service_policies.md`.
