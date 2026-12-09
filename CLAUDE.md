# CLAUDE.md: Slice of Heaven Agent Team

Project instructions for Claude Code. This repository is a Business Analytics university assignment. It defines a multi-agent AI operations team for **Slice of Heaven**, a *fictional* pizzeria.

## Project layout
- `.claude/agents/`: the five subagents (`pizzeria-orchestrator`, `sales-analyst`, `inventory-manager`, `operations-manager`, `customer-service`).
- `data/`: fictional sample data (CSV and Markdown). Treat it as **read-only** input.
- `reports/`: agent-generated plans and reports. This is the only place agents may write.
- `docs/`: research, team design and test results.
- `scripts/`: data generator, agent validator, test runners.
- `tests/logs/`: raw stream-json logs from real test runs.

## How to work in this repo
- For cross-functional pizzeria questions, delegate to `pizzeria-orchestrator`, or start the session with `claude --agent pizzeria-orchestrator`.
- For single-domain questions, use the matching specialist directly:
  - sales and forecasts → `sales-analyst`
  - stock, purchasing, waste → `inventory-manager`
  - staffing, kitchen workflow → `operations-manager`
  - complaints, inquiries, allergens → `customer-service`
- Compute numbers with `python3 scripts/pizzeria_calc.py` (or standard-library Python for anything it doesn't cover). Don't estimate them. State the date range and any assumptions.
- Never modify files in `data/` by hand. To change sample data, edit `scripts/generate_sample_data.py` and re-run it.
- After editing any agent file, run `python3 scripts/validate_agents.py`. It must pass.

## Data and privacy rules
- All data is fictional. Never add real customer names, contact details, addresses or payment data. Customers are referenced only by IDs like `C-4410`.
- Never commit secrets (API keys, passwords, tokens), `.env` files or personal information.
- Allergen statements must come only from `data/recipes.csv` and `data/menu.csv`, always with a cross-contact warning. Never claim an item is allergen-free.

## Testing
- `bash scripts/run_smoke_tests.sh`: each specialist on its own.
- `bash scripts/run_friday_test.sh`: full orchestrated busy-Friday scenario (`data/scenario_busy_friday.md`).
- Record results honestly in `docs/test-results.md`, including failures and partial results.

## Conventions
- Agent names: lowercase, hyphen-separated. Frontmatter uses only documented fields (see `docs/research.md`).
- Every agent body keeps the sections: Persona, Expertise, Skills, Responsibilities, Instructions, Tools, Expected output.
- Money in USD with 2 decimals. Times in 24h `HH:MM`. Dates in ISO `YYYY-MM-DD`.
