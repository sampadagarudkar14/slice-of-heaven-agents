# Research: Building a Multi-Agent Team with Claude Code Subagents

*Prepared for the Slice of Heaven Business Analytics assignment. Research date: 2026-12-09. Claude Code version used for testing: 2.1.340.*

## 1. Sources consulted

| # | Source | What it was used for |
|---|---|---|
| 1 | **Create custom subagents**: official Claude Code docs, <https://code.claude.com/docs/en/sub-agents> | File format, frontmatter fields, file locations, tool restrictions, nesting, invocation, best practices |
| 2 | Claude Code CLI help (`claude --help`, v2.1.340), run locally | Confirmed the `--agent`, `--agents`, `--allowedTools`, `--output-format stream-json` and `-p` flags used in testing |
| 3 | Claude Code on the web docs, <https://code.claude.com/docs/en/claude-code-on-the-web> | Environment the tests ran in (cloud container, headless CLI) |
| 4 | Runtime check: the `init` event of `claude -p --output-format stream-json --verbose` | Confirmed that Claude Code actually loaded all five project agents (see `docs/test-results.md`) |

## 2. Key findings from the official documentation

### 2.1 What a subagent is
A subagent is a specialised AI assistant that Claude Code can delegate a task to. Each subagent runs in its **own context window** with its **own system prompt**, its **own tool permissions** and optionally its **own model**. It returns only a final result to the caller. Isolated context is what makes a "team" useful: each specialist sees only what it needs, and the orchestrator's context stays clean.

### 2.2 File format and locations
A subagent is a Markdown file with YAML frontmatter. The Markdown body becomes the subagent's system prompt.

```markdown
---
name: code-reviewer
description: Expert code reviewer. Use proactively after code changes.
tools: Read, Grep, Glob, Bash
model: sonnet
---
You are a senior code reviewer...
```

Locations, from highest to lowest priority:

| Location | Scope | Priority |
|---|---|---|
| Managed settings | Organisation-wide | 1 (highest) |
| `--agents` CLI flag (JSON) | Current session | 2 |
| `.claude/agents/` | Current project | 3 ← **used in this project** |
| `~/.claude/agents/` | All of a user's projects | 4 |
| Plugin `agents/` directory | Where the plugin is enabled | 5 |

Project agents live in `.claude/agents/` and are checked into version control so a whole team shares them. The directory is scanned recursively. An agent's identity comes from its `name` field, not from its filename.

### 2.3 Frontmatter fields
Only `name` and `description` are **required**. The documented optional fields include `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `effort`, `isolation`, `color`, `initialPrompt`, `omitClaudeMd`, `autoCompactWindow` and `experimental`. **Unrecognised fields are silently ignored**, so custom keys such as `persona:` or `skills_list:` would have no effect. For that reason this project keeps persona, expertise, skills, responsibilities and expected output in the Markdown body (the system prompt), where the model actually reads them.

Rules the docs give for each field:
- **`name`**: up to 256 characters. It must not contain `:` (reserved for plugin namespaces) and must not start with `-`. The convention is lowercase words joined by hyphens.
- **`description`**: tells Claude *when to delegate*. The docs advise making each description single out one agent and adding "use proactively" to encourage automatic delegation.
- **`tools`**: a comma-separated string or a YAML list. If omitted, the agent inherits all tools. `disallowedTools` is applied first, then `tools` is resolved against what remains.
- **`model`**: `sonnet`, `opus`, `haiku`, `fable`, a full model ID, or `inherit`.
- **`color`**: one of `red, blue, green, yellow, purple, orange, pink, cyan`.
- **`maxTurns`**: a cap on agentic turns.
- **`skills`** (frontmatter): preloads *Claude Code Skills*, which are packaged skill folders. The project defines no Claude Code Skills, so the business "skills" of each agent are described in the prompt body instead.

Claude Code skips a file whose first line is not `---`, whose YAML does not parse, or whose `name` or `description` is missing.

### 2.4 Delegation, orchestration and nesting
- The **`Agent` tool** (formerly called `Task`, which still works as an alias) is how an agent delegates to a subagent.
- `tools: Agent(a, b), Read` limits which subagent types may be spawned. Per the docs, **the allow-list in parentheses is enforced only when the agent runs as the main thread** (`claude --agent <name>`). Inside a subagent definition the parenthesised list is ignored.
- Subagents may spawn their own subagents, by default up to three levels below the main conversation. `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` changes the limit, and `1` disables nesting.
- **Design consequence:** the orchestrator works best as the **main-thread agent** (`claude --agent pizzeria-orchestrator`). That way its specialist allow-list is enforced and it delegates directly to the four specialists. It can also be invoked as a subagent from a normal session; it will still delegate, but the allow-list is not enforced there.
- Subagents do **not** see the parent conversation. Every delegation prompt must therefore be self-contained, with file paths, dates and upstream numbers such as the sales forecast. The orchestrator's instructions say this explicitly.

### 2.5 Ways to invoke a subagent
1. **Automatically**: Claude matches the request to an agent's `description`.
2. **By name in natural language**: e.g. "Use the sales-analyst subagent to…".
3. **@-mention**: `@agent-sales-analyst …`.
4. **As the whole session**: `claude --agent pizzeria-orchestrator` (or headless: `claude -p "…" --agent pizzeria-orchestrator`).
5. **Ad hoc**: the `--agents '<json>'` CLI flag (not used here, because the project agents are files).

### 2.6 Best practices from the docs, and how this project applies them
| Best practice | Application in Slice of Heaven |
|---|---|
| Design focused subagents, one job each | Four specialists with non-overlapping domains, plus one coordinator |
| Write descriptions that single out one agent | Each `description` lists the trigger topics specific to that agent |
| Limit tool access | Customer service gets read-only tools. Analysts get Read/Grep/Glob/Bash (for Python calculations) with `Write, Edit` disallowed. Only the orchestrator can write, and only to `reports/` (enforced by permission rules in the test runner and by its instructions) |
| Check agents into version control | `.claude/agents/` is committed to the GitHub repository |

## 3. Roles, responsibilities and skills required for this project

The pizzeria's operating problems map onto five roles:

| Role (agent) | Business question it answers | Responsibilities | Skills required | Tools |
|---|---|---|---|---|
| **Orchestrator** (`pizzeria-orchestrator`) | "What do we do tonight, in what order, and who owns it?" | Decompose the request, delegate, pass the forecast downstream, resolve conflicts, consolidate, set KPIs | Task decomposition, synthesis, prioritisation, KPI design | `Agent(...)`, Read, Grep, Glob, Bash (verification via calculator), Write |
| **Inventory Management** (`inventory-manager`) | "Will we run out, what must we buy, and what will we waste?" | Shortage detection, purchase orders within supplier cutoffs, 86 risk, waste reduction | Bill-of-materials maths, par/reorder logic, supplier constraints, waste analysis | Read, Grep, Glob, Bash (Python) |
| **Sales Analytics** (`sales-analyst`) | "How much will we sell, of what, and when?" | Revenue, AOV, product mix, peak hours, demand forecast | Descriptive analytics, time-series patterns, forecasting | Read, Grep, Glob, Bash (Python) |
| **Customer Service** (`customer-service`) | "How do we make each unhappy guest whole, safely?" | Triage, policy-compliant replies, allergen safety, root causes | Service recovery, empathetic writing, policy application | Read, Grep, Glob (read-only) |
| **Operations Management** (`operations-manager`) | "Do we have the people and capacity, and how should the kitchen run?" | Call-out coverage, labour cost and overtime, capacity check, workflow and prep plan | Scheduling, capacity maths, SOP design | Read, Grep, Glob, Bash (Python) |

**Why Bash for the analysts?** (See also the shared calculator `scripts/pizzeria_calc.py`, added after testing showed that ad-hoc heredoc scripts were often blocked by Claude Code's Bash safety checks.) Claude Code has no built-in spreadsheet tool. Running small Python scripts that use the standard-library `csv` module gives exact, reproducible numbers. This matters for a Business Analytics deliverable, because an LLM summing ~4,800 rows "by eye" would be unreliable. Each analyst is told to use Bash read-only, and `Write`/`Edit` are disallowed.

**Why `sonnet` for the specialists and `inherit` for the orchestrator?** The specialists do well-scoped analysis where a fast, capable model is enough. The orchestrator does the hardest reasoning (synthesis and trade-offs), so it inherits whatever model the session runs.

## 4. Data design (fictional)
The sample data in `data/` was produced by `scripts/generate_sample_data.py` with a fixed seed, so it is reproducible. It contains four weeks of sales, a 14:00 inventory snapshot, supplier constraints, a waste log, staff and schedule records, service policies and tickets. Every name and ID is invented. Customer records are opaque references (e.g. `C-4410`) with no personal data. The scenario deliberately builds in:
- shortages (mozzarella, pepperoni, dough, basil, chicken, wings, boxes)
- waste risks (mushrooms, spinach and basil expiring within a day)
- two call-outs (a pizza maker and a cashier)
- an allergen question about an item that is **not on the menu** (pesto), which tests whether the agent avoids hallucinating
- a gluten-free request (not offered, per policy)

## 5. Limitations noted
- The agents work on static CSV snapshots. They are not connected to a live POS, inventory or scheduling system. An MCP server could provide that in a later phase.
- Capacity constants (pizzas/hour per maker, oven slots, deliveries/hour) are stated assumptions in the operations agent's prompt, not measured values.
- LLM output varies between runs. Reproducibility comes from the fixed data and from the agents computing numbers with Python rather than estimating them.
