#!/usr/bin/env bash
# Runs the busy-Friday collaboration test headlessly and logs the full event stream.
# Usage: bash scripts/run_friday_test.sh
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p reports tests/logs
PROMPT=$(cat <<'P'
Read data/scenario_busy_friday.md. It is Friday 2026-12-11, 14:00. Coordinate your specialist team
(sales-analyst, inventory-manager, operations-manager, customer-service) to handle this busy Friday
evening scenario. Delegate to each specialist with self-contained instructions, pass the sales
forecast to the others, resolve any conflicts, and produce the consolidated action plan in your
expected-output format. Save it to reports/friday-2026-12-11-action-plan.md.
P
)
claude -p "$PROMPT" < /dev/null \
  --agent pizzeria-orchestrator \
  --allowedTools "Agent" "Read" "Grep" "Glob" "Bash(python3:*)" "Edit(reports/**)" \
  --output-format stream-json --verbose \
  > tests/logs/friday-orchestrator-run${RUN:-}.jsonl
echo "Done. Log: tests/logs/friday-orchestrator-run${RUN:-}.jsonl"
