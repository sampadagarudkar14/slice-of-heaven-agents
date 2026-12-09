# Test Scenario — Busy Friday Evening (Friday 2026-12-11)

**Situation at 14:00 (all facts fictional):**

1. **Demand surge.** A local high-school football playoff game ends at 18:30 and a holiday market is running downtown. Management expects Friday orders to be **~40% above the 4-week Friday average**, concentrated 17:00–21:00.
2. **Inventory.** The 14:00 stock count is in `data/inventory.csv`. Several items look low (cheese, pepperoni, dough, basil, chicken, wings, boxes). Some produce is near expiry. Supplier cutoffs and lead times are in `data/suppliers.csv`.
3. **Staffing.** The planned schedule is `data/schedule_2026-12-11.csv`. Two staff have called out sick: **Diego (pizza maker)** and **Ben (cashier)**. Availability, rates and weekly hours are in `data/employees.csv`.
4. **Customer complaints.** Between 18:05 and 18:55 tickets T510–T515 arrived (see `data/customer_feedback.csv`): a late delivery, a missing item, an undercooked pizza, a party-order + gluten-free inquiry, an allergy question, and a social-media complaint about the busy phone line.

**Ask to the team:** Produce one consolidated action plan for tonight: what to buy and by when, how to restaff, how to run the kitchen during the peak, what to tell each complaining customer, and which KPIs to watch.
