#!/usr/bin/env python3
"""Validate Claude Code subagent files in .claude/agents/.

Checks against the documented subagent format
(https://code.claude.com/docs/en/sub-agents):
  * file starts with '---' on line 1 and has a closing '---'
  * YAML frontmatter parses
  * required fields `name` and `description` are present and non-empty
  * `name` <= 256 chars, contains no ':', does not start with '-',
    and uses the lowercase-hyphen convention
  * names are unique
  * only documented frontmatter fields are used (unknown fields are silently
    ignored by Claude Code, so they are reported as errors here)
  * `model`, `color`, `permissionMode`, `effort`, `memory` values are allowed
  * every tool in `tools` / `disallowedTools` is a known Claude Code tool
  * `Agent(...)` only references agents defined in this project
  * the Markdown body (system prompt) is non-empty and contains the
    sections this project requires for every agent

Exit code 0 = all valid, 1 = errors found.
"""
import pathlib
import re
import sys

try:
    import yaml  # PyYAML
except ImportError:  # minimal fallback for simple `key: value` frontmatter
    yaml = None

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENTS_DIR = ROOT / ".claude" / "agents"

DOCUMENTED_FIELDS = {
    "name", "description", "tools", "disallowedTools", "model", "permissionMode",
    "maxTurns", "autoCompactWindow", "skills", "mcpServers", "hooks", "memory",
    "background", "omitClaudeMd", "effort", "isolation", "color", "initialPrompt",
    "experimental",
}
MODEL_ALIASES = {"sonnet", "opus", "haiku", "fable", "inherit"}
COLORS = {"red", "blue", "green", "yellow", "purple", "orange", "pink", "cyan"}
PERMISSION_MODES = {"default", "acceptEdits", "auto", "dontAsk", "bypassPermissions", "plan", "manual"}
EFFORTS = {"low", "medium", "high", "xhigh", "max"}
MEMORY = {"user", "project", "local"}
KNOWN_TOOLS = {
    "Agent", "Task", "Bash", "Read", "Write", "Edit", "MultiEdit", "Glob", "Grep",
    "WebFetch", "WebSearch", "NotebookEdit", "TodoWrite", "Skill", "BashOutput",
    "KillShell", "Monitor", "LSP",
}
REQUIRED_SECTIONS = ["# Persona", "# Expertise", "# Skills", "# Responsibilities",
                     "# Instructions", "# Tools", "# Expected output"]


def parse_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("first line must be '---'")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise ValueError("no closing '---' for frontmatter")
    raw = "\n".join(lines[1:end])
    body = "\n".join(lines[end + 1:])
    if yaml:
        data = yaml.safe_load(raw)
        if not isinstance(data, dict):
            raise ValueError("frontmatter is not a YAML mapping")
    else:
        data = {}
        for ln in raw.splitlines():
            if ln.strip() and not ln.startswith(" "):
                k, _, v = ln.partition(":")
                data[k.strip()] = v.strip()
    return data, body


def split_tools(value):
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v).strip() for v in value]
    # comma-separated string, but commas inside Agent(...) belong to the tool
    out, depth, cur = [], 0, ""
    for ch in str(value):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def main():
    global AGENTS_DIR, ROOT
    if len(sys.argv) > 1:  # optional: validate another agents directory
        AGENTS_DIR = pathlib.Path(sys.argv[1]).resolve()
        ROOT = AGENTS_DIR
    files = sorted(AGENTS_DIR.rglob("*.md"))
    if not files:
        print(f"ERROR: no agent files found in {AGENTS_DIR}")
        return 1
    errors, parsed = [], {}
    for f in files:
        rel = f.relative_to(ROOT)
        try:
            fm, body = parse_frontmatter(f.read_text())
        except Exception as e:  # noqa: BLE001
            errors.append(f"{rel}: frontmatter error: {e}")
            continue
        parsed[rel] = (fm, body)

    names = {}
    for rel, (fm, body) in parsed.items():
        def err(msg):
            errors.append(f"{rel}: {msg}")

        name, desc = fm.get("name"), fm.get("description")
        if not name:
            err("missing required field 'name'")
        else:
            name = str(name)
            if len(name) > 256:
                err("name longer than 256 characters")
            if ":" in name:
                err("name must not contain ':'")
            if name.startswith("-"):
                err("name must not start with '-'")
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
                err("name should be lowercase letters/digits separated by hyphens")
            if name in names:
                err(f"duplicate name '{name}' (also in {names[name]})")
            names[name] = rel
        if not desc or not str(desc).strip():
            err("missing required field 'description'")
        elif len(str(desc)) < 40:
            err("description is too short to guide delegation")

        for key in fm:
            if key not in DOCUMENTED_FIELDS:
                err(f"unknown frontmatter field '{key}' (would be silently ignored)")

        model = fm.get("model")
        if model is not None and str(model) not in MODEL_ALIASES and not str(model).startswith("claude-"):
            err(f"invalid model '{model}'")
        if "color" in fm and fm["color"] not in COLORS:
            err(f"invalid color '{fm['color']}'")
        if "permissionMode" in fm and fm["permissionMode"] not in PERMISSION_MODES:
            err(f"invalid permissionMode '{fm['permissionMode']}'")
        if "effort" in fm and fm["effort"] not in EFFORTS:
            err(f"invalid effort '{fm['effort']}'")
        if "memory" in fm and fm["memory"] not in MEMORY:
            err(f"invalid memory '{fm['memory']}'")
        if "maxTurns" in fm and (not isinstance(fm["maxTurns"], int) or fm["maxTurns"] < 1):
            err("maxTurns must be a positive integer")

        for field in ("tools", "disallowedTools"):
            for tool in split_tools(fm.get(field)):
                base = tool.split("(", 1)[0].strip()
                if base.startswith("mcp__"):
                    continue
                if base not in KNOWN_TOOLS:
                    err(f"{field}: unknown tool '{tool}'")
        if not body.strip():
            err("empty system prompt (Markdown body)")
        for section in REQUIRED_SECTIONS:
            if not re.search(rf"^{re.escape(section)}\s*$", body, re.M):
                err(f"body missing section '{section}'")

    # Agent(...) references must exist
    for rel, (fm, _) in parsed.items():
        for tool in split_tools(fm.get("tools")):
            m = re.fullmatch(r"(Agent|Task)\((.*)\)", tool)
            if m:
                for ref in (r.strip() for r in m.group(2).split(",")):
                    if ref and ref not in names:
                        errors.append(f"{rel}: Agent() references unknown agent '{ref}'")

    for rel, (fm, _) in parsed.items():
        print(f"Found {rel}  name={fm.get('name')}  model={fm.get('model', '(default)')}  tools={fm.get('tools', '(inherit all)')}")
    if errors:
        print("\nERRORS:")
        for e in errors:
            print("  -", e)
        return 1
    print(f"\nAll {len(parsed)} agent files are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
