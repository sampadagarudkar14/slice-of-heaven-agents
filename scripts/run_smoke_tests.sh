#!/usr/bin/env bash
# Runs each specialist agent on its own with a small, checkable task.
# Usage: bash scripts/run_smoke_tests.sh
set -uo pipefail
cd "$(dirname "$0")/.."
mkdir -p tests/logs
run() {  # agent, prompt
  claude -p "$2" --agent "$1" --allowedTools "Read" "Grep" "Glob" "Bash(python3:*)" \
    --output-format stream-json --verbose < /dev/null > "tests/logs/$1-smoke.jsonl" 2>&1
  echo "$1 exit=$?"
}
run sales-analyst "Using data/sales_transactions.csv, report total revenue, number of orders and AOV for the 4 weeks, the top 3 items by revenue, and the average Friday orders per hour for 17:00-21:00." &
run inventory-manager "Using data/inventory.csv only, list every ingredient whose on_hand is at or below its reorder_point, and every ingredient whose oldest lot expires within 2 days. Also give the total waste cost in data/waste_log.csv." &
run operations-manager "Using data/schedule_2026-12-11.csv and data/employees.csv, list the stations left uncovered by call-outs on 2026-12-11 and which available employees could cover them without exceeding max_hours_per_week." &
run customer-service "Ticket T514 in data/customer_feedback.csv asks about pesto and a nut allergy. Draft the reply according to data/service_policies.md." &
wait
