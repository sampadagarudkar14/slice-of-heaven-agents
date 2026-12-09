# Slice of Heaven: AI Operations Agent Team

A multi-agent AI operations team for **Slice of Heaven**, a *fictional* pizzeria, built with **Claude Code subagents**. Made for a Business Analytics university assignment.

Five agents work together. An **orchestrator** breaks a business problem into tasks and delegates them to four **specialists** (sales, inventory, operations and customer service). It then consolidates their analyses into one prioritised action plan with owners, deadlines and KPIs.

> All data in this repository is fictional sample data. No real customers, employees, suppliers, credentials or API keys are included.

## The agents

| Agent | File | What it does |
|---|---|---|
| 🧭 **Orchestrator** | [`.claude/agents/pizzeria-orchestrator.md`](.claude/agents/pizzeria-orchestrator.md) | Coordinates the specialists, passes the forecast between them, verifies their numbers, resolves conflicts, and writes the consolidated plan to `reports/` |
| 📦 **Inventory Management** | [`.claude/agents/inventory-manager.md`](.claude/agents/inventory-manager.md) | Monitors ingredient stock, finds shortages, recommends purchase orders within supplier cutoffs, and reduces food waste |
| 📈 **Sales Analytics** | [`.claude/agents/sales-analyst.md`](.claude/agents/sales-analyst.md) | Revenue, AOV, popular products, peak hours, and demand forecasts |
| 💬 **Customer Service** | [`.claude/agents/customer-service.md`](.claude/agents/customer-service.md) | Triages inquiries and complaints, drafts policy-compliant replies, and handles allergen questions safely |
| 🛠️ **Operations Management** | [`.claude/agents/operations-manager.md`](.claude/agents/operations-manager.md) | Covers call-outs, builds schedules, checks kitchen capacity, and plans workflow and prep |

Each agent file defines the agent's **name, description, tools and model** in YAML frontmatter. Its Markdown body holds the system prompt: **persona, expertise, skills, responsibilities, instructions, tools and expected output**. See [`docs/agent-team.md`](docs/agent-team.md) for roles and the collaboration workflow, and [`docs/research.md`](docs/research.md) for the documentation research behind the design.

## Repository structure

```
.claude/agents/            Five Claude Code subagent definitions
data/                      Fictional sample data (sales, inventory, recipes, staff, tickets, policies, scenario)
docs/research.md           Research and official documentation references
docs/agent-team.md         Agent roles and collaboration workflow
docs/test-results.md       Results of real test runs
reports/                   Plans written by the orchestrator during tests
scripts/generate_sample_data.py   Reproducible fictional data generator
scripts/validate_agents.py        Validates agent files against the documented format
scripts/pizzeria_calc.py          Shared read-only calculator the agents use (forecast, ingredients, waste, staff)
scripts/run_smoke_tests.sh        Runs each specialist on its own
scripts/run_friday_test.sh        Runs the full busy-Friday collaboration test
tests/logs/                Raw stream-json logs from the test runs
.claude/settings.json      Project permissions (allow writes to reports/, deny edits to data/)
CLAUDE.md                  Project instructions for Claude Code
```

## Sample data (`data/`)

| File | Contents |
|---|---|
| `sales_transactions.csv` | 4 weeks of order lines (2026-11-09 to 2026-12-06): 2,679 orders, 4,798 lines |
| `menu.csv`, `recipes.csv` | 15 menu items, plus a bill of materials (ingredient quantity per item) |
| `inventory.csv` | 14:00 stock snapshot on Friday 2026-12-11: on hand, par, reorder point, cost, expiry |
| `suppliers.csv` | 5 fictional suppliers with lead times, same-day cutoffs and minimums |
| `waste_log.csv` | 14 days of waste entries |
| `employees.csv`, `schedule_2026-12-11.csv` | 13 staff (first names only), availability, and the planned Friday schedule |
| `customer_feedback.csv` | Tickets with anonymous customer IDs (e.g. `C-4410`) |
| `service_policies.md` | Compensation limits, allergen rules, quote times |
| `scenario_busy_friday.md` | The test scenario |

To regenerate the data (deterministic): `python3 scripts/generate_sample_data.py`.

## Requirements
- [Claude Code](https://code.claude.com/docs) installed and logged in (tested with v2.1.340)
- Python 3.9+ (agents use it for calculations; PyYAML is optional, for the validator)

## How to use the agents

Clone the repo and open Claude Code in it. Project agents in `.claude/agents/` load automatically.

```bash
git clone https://github.com/sampadagarudkar14/slice-of-heaven-agents.git
```

```bash
cd slice-of-heaven-agents
```

**1. Run the whole team (recommended).** Start a session with the orchestrator as the main agent. This also enforces its allow-list of four specialists:

```bash
claude --agent pizzeria-orchestrator
```

Then ask, for example:
> Read data/scenario_busy_friday.md and build tonight's action plan. Save it to reports/.

**2. Ask a specialist directly** from a normal `claude` session:
> @agent-sales-analyst What were our top 5 products and peak hours on Fridays?

> Use the inventory-manager subagent to list items below their reorder point.

Or just describe the task. Claude picks the agent whose `description` matches.

**3. Run headless (non-interactive)**, as the tests do:

```bash
claude -p "Which ingredients expire within 2 days?" --agent inventory-manager --allowedTools "Read" "Grep" "Glob" "Bash(python3:*)"
```

**4. See the loaded agents:** type `/agents` inside Claude Code.

> Claude Code asks permission before an agent runs Python (Bash) or writes a file, unless you pre-approve it with `--allowedTools` as shown above. The project `.claude/settings.json` pre-approves writes to `reports/` and blocks edits to `data/`. It takes effect after you accept the workspace trust dialog once in an interactive session.

**5. Use the calculator yourself.** The agents share a deterministic calculator, which you can also run directly:

```bash
python3 scripts/pizzeria_calc.py forecast --weekday Friday --uplift 0.40 --from-hour 14
```

## Validation and testing

```bash
python3 scripts/validate_agents.py
```

```bash
bash scripts/run_smoke_tests.sh
```

```bash
bash scripts/run_friday_test.sh
```

- `validate_agents.py` checks each file's frontmatter (required fields, name rules, documented fields only, valid model, color and tools, existing `Agent()` references) and the required body sections.
- The test scripts call the real Claude Code CLI and save complete logs in `tests/logs/`.
- **Test outcome:** all five agents loaded and ran. The final busy-Friday run (run 3) delegated to all four specialists with no permission denials, and its key figures were independently verified. Runs 1 and 2 exposed permission and calculation problems, which were fixed; see [`docs/test-results.md`](docs/test-results.md) for details. The busy-Friday plan the orchestrator produced is in [`reports/`](reports/).

## Limitations
- The agents analyse static CSV snapshots. They are not connected to a live POS or scheduling system (a possible next step via MCP servers).
- Kitchen capacity constants are stated assumptions in the operations agent's prompt.
- LLM outputs vary from run to run. Numbers stay reproducible because agents compute them with Python from fixed data.
