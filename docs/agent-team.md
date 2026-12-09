# The Slice of Heaven Agent Team

Five Claude Code subagents work as one operations team for a fictional single-location pizzeria. The agent definitions are in [`.claude/agents/`](../.claude/agents/).

## 1. Team at a glance

| Agent (`name`) | Persona | Role | Model | Tools | Writes files? |
|---|---|---|---|---|---|
| `pizzeria-orchestrator` | Gianna Rossi, General Manager | Coordinates, delegates, verifies, consolidates | inherit | `Agent(4 specialists)`, Read, Grep, Glob, Bash (calculator only), Write | Yes, to `reports/` only |
| `sales-analyst` | Maya Chen, Business Analyst | Revenue, product mix, peak hours, forecast | sonnet | Read, Grep, Glob, Bash | No (`Write`, `Edit` disallowed) |
| `inventory-manager` | Leo Marchetti, Purchasing & Inventory | Shortages, purchase orders, waste | sonnet | Read, Grep, Glob, Bash | No (`Write`, `Edit` disallowed) |
| `operations-manager` | Andre Okafor, Kitchen & Ops Manager | Scheduling, capacity, workflow, prep | sonnet | Read, Grep, Glob, Bash | No (`Write`, `Edit` disallowed) |
| `customer-service` | Sofia Alvarez, Guest Experience Lead | Complaints, inquiries, allergen safety | sonnet | Read, Grep, Glob | No (read-only) |

Every agent file has the same body structure: **Persona, Expertise, Skills, Responsibilities, Instructions, Tools, Expected output**. `scripts/validate_agents.py` enforces this structure.

## 2. Agent profiles

### Orchestrator: `pizzeria-orchestrator`
- **Description (delegation trigger):** cross-functional questions spanning more than one domain, e.g. "plan tonight's Friday rush".
- **Expertise:** restaurant operations, prioritisation (safety > guest experience > revenue > cost), conflict resolution.
- **Responsibilities:** decompose the request, delegate with self-contained prompts, pass the forecast downstream, cross-check consistency, decide trade-offs, produce one plan with a timeline and KPIs.
- **Expected output:** a 9-section action plan: executive summary, demand, inventory, staffing, customer service, decisions, timeline, KPIs and delegation log.

### Sales Analytics: `sales-analyst`
- **Expertise:** descriptive analytics, seasonality, same-weekday forecasting, menu engineering.
- **Responsibilities:** revenue, orders, AOV, top and bottom products, peak hours, a forecast with uplift, sales recommendations.
- **Expected output:** data used, KPI table, top/bottom products, peak-hour table, forecast (orders, revenue, units per item, per hour), recommendations and hand-off notes.

### Inventory Management: `inventory-manager`
- **Expertise:** par and reorder logic, bill-of-materials demand, supplier cutoffs, FIFO, waste analysis.
- **Responsibilities:** compare stock with forecast usage plus a 15% buffer, flag LOW/CRITICAL items and run-out times, build purchase orders within supplier cutoffs and minimums, propose waste actions.
- **Expected output:** assumptions, stock-status table, purchase orders, menu (86) risks, waste reduction, hand-off notes.

### Operations Management: `operations-manager`
- **Expertise:** labour scheduling, overtime control, kitchen capacity, ticket times, SOPs.
- **Responsibilities:** gap analysis after call-outs, a revised schedule with labour cost and overtime flags, an hourly capacity check, a prep and workflow plan.
- **Expected output:** gap table, revised schedule, capacity check, workflow checklist, hand-off notes (e.g. quote times).

### Customer Service: `customer-service`
- **Expertise:** service recovery, customer communication, allergen escalation, root-cause analysis.
- **Responsibilities:** triage tickets, draft replies under 90 words within `data/service_policies.md` limits, answer menu and allergen questions **only** from data, recommend improvements.
- **Expected output:** triage table, draft replies, root causes, hand-off notes.

## 3. Collaboration workflow

```
                       ┌───────────────────────────┐
  User request  ─────► │   pizzeria-orchestrator    │
  (scenario)           │  (main thread: --agent)    │
                       └─────────────┬──────────────┘
                                     │ 1. forecast request
                                     ▼
                           ┌──────────────────┐
                           │  sales-analyst    │  baseline + uplift, orders/hour, units/item
                           └─────────┬────────┘
                    2. forecast passed in each prompt (subagents don't share context)
                 ┌───────────────────┴───────────────────┐
                 ▼                                       ▼
      ┌────────────────────┐                 ┌──────────────────────┐
      │ inventory-manager  │                 │ operations-manager   │
      │ shortages, POs,    │                 │ call-outs, schedule, │
      │ 86 risks, waste    │                 │ capacity, workflow   │
      └─────────┬──────────┘                 └──────────┬───────────┘
                └──────── 3. stock-outs + realistic quote times ─┐
                                                                 ▼
                                                   ┌───────────────────────┐
                                                   │   customer-service    │
                                                   │ ticket replies within │
                                                   │ policy and capacity   │
                                                   └───────────┬───────────┘
                                     4. all reports            │
                       ┌───────────────────────────────────────┘
                       ▼
            Orchestrator cross-checks, resolves conflicts, writes
            reports/<date>-action-plan.md (timeline, owners, KPIs)
```

### Why this order?
1. **Sales first.** Every other decision depends on how busy it will be.
2. **Inventory and operations next.** Both need the forecast but not each other, so they can run in parallel.
3. **Customer service last.** Its promises (remakes, quote times, party orders) must respect the stock-outs and kitchen capacity found in step 2.
4. **Orchestrator consolidates.** It checks consistency: purchase quantities and staffing should match the forecast, and promises to customers should match stock and capacity. It records each trade-off it decides.

### Information hand-offs
| From → To | What is passed |
|---|---|
| sales-analyst → inventory-manager | Units per menu item for the evening (baseline and uplifted) |
| sales-analyst → operations-manager | Orders and pizzas per hour, peak window, channel mix |
| inventory-manager → customer-service | Items at risk of being 86'd (don't offer remakes of those) |
| operations-manager → customer-service | Realistic quote times, party-order feasibility |
| customer-service → operations | Process fixes (expo check for missing sides, phone coverage) |

### Guardrails
- **One source of numbers:** specialists and the orchestrator compute figures with the shared read-only `scripts/pizzeria_calc.py` (`summary`, `forecast`, `ingredients`, `waste`, `staff`). The orchestrator verifies with it and does not override specialists with hand arithmetic (a lesson from test run 2, see `docs/test-results.md`).
- **Personas are not staff:** task owners must be real employees from `data/employees.csv`.
- **Least privilege:** only the orchestrator can write, and only to `reports/`. Specialists cannot edit files.
- **No fabrication:** every agent is told to use only `data/` and to label assumptions.
- **Safety first:** allergen answers come only from recipe data, include a cross-contact warning and are escalated.
- **Privacy:** fictional data only; customers are opaque IDs; no payment data.

## 4. Running the team
See the [README](../README.md#how-to-use-the-agents). In short:

```bash
claude --agent pizzeria-orchestrator
```

then describe the situation. You can also call one specialist directly, e.g. `@agent-sales-analyst what were our peak hours last Friday?`.
