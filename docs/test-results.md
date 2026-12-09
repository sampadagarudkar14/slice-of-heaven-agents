# Test Results: Slice of Heaven Agent Team

**Test date:** 2026-12-09
**Environment:** Claude Code CLI v2.1.340, headless (`claude -p`), Linux cloud container.
**Models used (from the logs):** orchestrator `claude-opus-5-5` (via `model: inherit`); specialists `claude-sonnet-5-5` (via `model: sonnet`).

Every result below comes from a real execution. The raw event streams are in [`tests/logs/`](../tests/logs/). Failures and partial results from earlier runs are reported, not hidden. All figures quoted as "verified" were independently recomputed from `data/` with `scripts/pizzeria_calc.py` or a standalone Python check.

---

## 1. Configuration validation

| Check | Result |
|---|---|
| `python3 scripts/validate_agents.py` (final versions) | ✅ `All 5 agent files are valid.` |
| Negative test: copies of the agents broken on purpose (bad first line, `:` in name, invalid model `gpt-4`, invalid color, unknown field `persona`) | ✅ Validator reported all 8 expected errors and exited 1 |
| Claude Code loads the agents (`init` event of `claude -p --output-format stream-json --verbose`) | ✅ `agents` list contained `customer-service`, `inventory-manager`, `operations-manager`, `pizzeria-orchestrator`, `sales-analyst` |
| Tool restrictions applied at runtime | ✅ The orchestrator session reported tools `['Task', 'Read', 'Grep', 'Glob', 'Bash', 'Write']`. The customer-service session reported only `['Read', 'Grep', 'Glob']`. Analyst sessions reported `['Read', 'Grep', 'Glob', 'Bash']`, so `Write`/`Edit` were removed by `disallowedTools` |
| `.claude/settings.json` is valid JSON | ✅ (see the note in §5 on workspace trust) |

## 2. Individual specialist smoke tests (final agent versions)

Command: `bash scripts/run_smoke_tests.sh`. Each specialist ran alone via `claude -p … --agent <name>`. Logs: `tests/logs/<agent>-smoke.jsonl`. Earlier, pre-fix runs are kept as `*-smoke-v1.jsonl`.

| Agent | Task | Status | Turns | Tool errors / denials | Cost (USD) | Accuracy check |
|---|---|---|---|---|---|---|
| sales-analyst | 4-week KPIs, top 3 items, Friday orders/hour 17–21 | ✅ success | 3 | 0 / 0 | 0.033 | ✅ Revenue $82,033.25, 2,679 orders, AOV $30.62, Pepperoni $16,650.00 all match an independent calculation |
| inventory-manager | Items at/below reorder point, items expiring ≤ 2 days, total waste | ✅ success | 4 | 0 / 0 | 0.032 | ✅ Same 8 items below reorder point; waste total $232.60 matches |
| operations-manager | Uncovered stations after call-outs; who can cover within max hours | ✅ success | 2 | 0 / 0 | 0.042 | ✅ Correctly found make-line 2 (Diego) and counter/phones (Ben); proposed Hannah (8 h headroom) |
| customer-service | Reply to T514 (pesto + nut allergy) | ✅ success | 8 | 0 / 0 | 0.044 | ✅ Said pesto is **not on the menu**, invented no ingredients, gave the cross-contact warning, escalated to Marco (E01) |

In the v1 smoke run (before the fixes in §4), the sales-analyst had **2 Bash calls blocked** by Claude Code safety checks: a `{…'…'}` pattern and a redirect to `/tmp`. It recovered and still answered correctly.

## 3. Collaboration test: busy Friday evening

**Scenario:** [`data/scenario_busy_friday.md`](../data/scenario_busy_friday.md). It is 14:00 on Friday 2026-12-11. The scenario has four parts:
- demand is expected to run +40% above a normal Friday
- inventory is low
- two staff have called out sick (Diego, pizza maker; Ben, cashier)
- six customer tickets (T510–T515) come in between 18:05 and 18:55

**Command:** `bash scripts/run_friday_test.sh`. This runs `claude -p "<prompt>" --agent pizzeria-orchestrator` with `--allowedTools "Agent" "Read" "Grep" "Glob" "Bash(python3:*)" "Edit(reports/**)"`.

The test was run **three times**. The first two runs exposed problems, which were fixed before the next run.

### Run summary

| Run | Delegation | Specialists | Permission denials | Plan saved? | Wall time | Cost (USD) | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | ✅ sales → inventory + operations → customer-service | 4/4 returned results | 5 Bash (specialists) + 1 Write (orchestrator) | ❌ **No.** Write denied | ~3.1 min | 1.45 | ⚠️ **Partial.** Plan produced but not saved |
| 2 | ✅ same order (inventory re-delegated once) | 4/4 returned results | 4 Bash (specialists) | ✅ Yes | ~5.0 min | 1.94 | ⚠️ **Partial.** Saved, but contained a calculation error (see below) |
| 3 | ✅ same order, forecast passed to all downstream agents | 4/4 returned results | **0** | ✅ Yes | ~3.7 min | 1.38 | ✅ **Pass.** Key figures verified |

Logs: `tests/logs/friday-orchestrator-run{1,2,3}.jsonl`.
- Run 1's unsaved plan was recovered from the denied Write call: `tests/logs/friday-run1-plan-from-denied-write.md`.
- Run 2's plan: `tests/logs/friday-run2-action-plan.md`.
- **Final plan (run 3): [`reports/friday-2026-12-11-action-plan.md`](../reports/friday-2026-12-11-action-plan.md).**

### Run 1: findings
- **Delegation worked as designed.** The orchestrator called `sales-analyst` first. It then passed the +40% forecast in self-contained prompts to `inventory-manager` and `operations-manager`, and finally to `customer-service`.
- ❌ **Problem 1:** the test runner granted the write permission as `Write(reports/**)`. Claude Code did not match that rule, so the orchestrator's `Write` to `reports/` was denied. It correctly reported "I couldn't save the plan because write permission … was declined" rather than claiming success.
- ❌ **Problem 2:** specialists' ad-hoc Bash commands were blocked. The blocked patterns were `cd …;` prefixes, `#` comments inside heredocs, temporary files in `/tmp`, and brace/quote patterns. Claude Code's safety checks flag these even when `Bash(python3:*)` is allowed.

### Run 2: findings
- ✅ After the permission rule was changed to `Edit(reports/**)`, the plan was saved.
- ❌ **Problem 3:** Bash calls were still partly blocked (4 denials). The operations-manager fell back to arithmetic by hand, and the first inventory-manager call returned nothing useful, so the orchestrator re-delegated.
- ❌ **Problem 4: wrong "correction" by the orchestrator.** The inventory-manager reported a buffered dough need of 300. The orchestrator "recalculated" by hand and replaced it with **176.5 (203 buffered)**. An independent check gives **244.2 dough balls needed from 14:00 to close (280.8 with the 15% buffer)**. The orchestrator's hand calculation understated dough need by ~28%, and therefore overstated how long dough would last ("19:38" instead of the 18:00–18:59 run-out). The plan in run 2 is **not reliable** on dough and boxes. It is kept only as test evidence.

### Run 3: results (final configuration)
All four specialists and the orchestrator ran their calculations through the shared `scripts/pizzeria_calc.py`. **Zero permission denials.** The orchestrator verified the specialists' numbers with the same tool and marked lines `[VERIFIED]` or `[CORRECTED]`.

Key figures in the final plan, independently verified:

| Figure in plan | Independent value | Match |
|---|---|---|
| Forecast 14:00–close: 168.0 orders, $5,051.55, 222.6 whole pizzas | 168.0 / $5,051.55 / 222.6 | ✅ |
| Peak hour 19:00: ~46 whole pizzas | 46.2 | ✅ |
| Dough need 280.8 (buffered), gap −185.8, runs out 18:00–18:59 | 280.8 / −185.8 / 18:00–18:59 | ✅ |
| Mozzarella need 129.6 lb, runs out 19:00–19:59 | 129.6 / 19:00–19:59 | ✅ |
| Dairy PO: 90 lb mozzarella + 6 tiramisu + $35 same-day fee = $355.40 | $355.40 | ✅ |
| Meat PO: 21 lb pepperoni + 3 lb chicken + $40 fee = $163.90 | $163.90 | ✅ |
| Over-proofed dough waste $44.23 | $44.23 | ✅ |

What the team did well in run 3:
- **Cross-agent consistency.** The orchestrator saw that the make line (~24–36 pizzas/h) is a tighter limit than stock. It reduced the inventory agent's emergency dough purchase from 190 to 150 balls to avoid over-proofing waste, and recorded the reasoning (95 + 150 = 245 ≥ 244.2 unbuffered need).
- **Policy and safety.**
  - Allergy ticket T514 is held for manager review.
  - The plan states that pesto is not on the menu and gives a cross-contact warning.
  - No gluten-free promise is made.
  - The party order (T513) needs manager sign-off.
  - All compensation stays within policy limits ($37.00–$53.25 total).
- **Labelled assumptions.** The plan lists what the data does not contain: local supplier prices, pack sizes, capacity rates, and whether weekly hours include today.

Issue found in run 3, then fixed and retested:
- ❌ **Problem 5:** customer-service assigned ticket ownership to "Sofia", its own persona name, who is not on the staff roster. The orchestrator caught and corrected this.
- **Fix:** every agent's instructions now say the persona name is presentation-only and owners must come from `data/employees.csv`.
- **Retest:** `tests/logs/customer-service-owner-retest.jsonl` ✅ assigned owners Marco (E01) and Jules (E12) only.

## 4. Fixes applied as a result of testing

| # | Problem | Fix | Verified by |
|---|---|---|---|
| 1 | `Write(reports/**)` rule not matched; plan not saved | Use `Edit(reports/**)` (Edit rules cover all file-writing tools) in the runner and in `.claude/settings.json` | Standalone permission test, then runs 2 and 3 saved the plan |
| 2–3 | Ad-hoc Python heredocs blocked by Bash safety checks | Added `scripts/pizzeria_calc.py`, a deterministic read-only calculator with simple arguments. Analyst instructions say to use it first, and give safe patterns for anything extra | Run 3 and v2 smoke tests: 0 denials |
| 4 | Orchestrator overrode a specialist with wrong hand arithmetic | Orchestrator gets `Bash`, restricted by instruction to the read-only calculator. It must verify with the tool and must not replace numbers with hand arithmetic | Run 3: all corrections tool-based, figures verified |
| 5 | Persona name used as a task owner | Persona-only rule added to all agents | Customer-service retest |

## 5. Known limitations and notes
- **Workspace trust.** In headless runs, Claude Code printed `Ignoring 1 permissions.allow entry from .claude/settings.json: this workspace has not been trusted`. The project's settings take effect once a user opens the project interactively and accepts the trust dialog. The test runners therefore pass the needed permissions with `--allowedTools`.
- **Variation between runs.** The team's *decisions* (purchase quantities, staffing choices) varied between runs, as expected of LLM agents. The *data-derived numbers* became stable once the shared calculator was introduced.
- **Model choice.** The orchestrator uses `model: inherit`, so its behaviour depends on the session model. These tests used Opus 5.5.
- **Total test cost:** about $5.25 across all runs (from the `total_cost_usd` fields in the logs).
