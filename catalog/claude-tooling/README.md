# Claude tooling

Building skills, plugins and setups for Claude, plus product knowledge and usage reports.

Back to the [catalog](../README.md).

## Plugins

| Plugin                                                | Skills | Agents | Commands |
| ----------------------------------------------------- | ------ | ------ | -------- |
| [claude-code-setup](#claude-code-setup)               | 1      | 0      | 0        |
| [cowork-plugin-management](#cowork-plugin-management) | 2      | 0      | 0        |
| [plugin-dev](#plugin-dev)                             | 7      | 3      | 1        |
| [skill-creator](#skill-creator)                       | 1      | 0      | 0        |

### claude-code-setup

Analyze codebases and recommend tailored Claude Code automations such as hooks, skills, MCP servers, and
subagents.

v1.0.0 · Anthropic · installed from: Plugin directory

Skills (1):

- `claude-code-setup:claude-automation-recommender`: Analyze a codebase and recommend Claude Code
  automations (hooks, subagents, skills, plugins, MCP servers).

### cowork-plugin-management

Create, customize, and manage plugins tailored to your organization's tools and workflows. Configure MCP
servers, adjust plugin behavior, and adapt templates to match how your team works.

v0.2.2 · Anthropic · installed from: Plugin directory

Skills (2):

- `cowork-plugin-management:cowork-plugin-customizer`: Customize a Claude Code plugin for a specific
  organization's tools and workflows.
- `cowork-plugin-management:create-cowork-plugin`: Guide users through creating a new plugin from scratch in
  a cowork session.

### plugin-dev

Plugin development toolkit with skills for creating agents, commands, hooks, MCP integrations, and
comprehensive plugin structure guidance

v0.1.2 · Anthropic · installed from: Plugin directory

Skills (7):

- `plugin-dev:agent-development`: This skill should be used when the user asks to "create an agent", "add an
  agent", "write a subagent", "agent frontmatter", "when to use description", "agent examples"…
- `plugin-dev:command-development`: This skill should be used when the user asks to "create a slash
  command", "add a command", "write a custom command", "define command arguments", "use command…
- `plugin-dev:hook-development`: This skill should be used when the user asks to "create a hook", "add a
  PreToolUse/PostToolUse/Stop hook", "validate tool use", "implement prompt-based hooks", "use…
- `plugin-dev:mcp-integration`: This skill should be used when the user asks to "add MCP server", "integrate
  MCP", "configure MCP in plugin", "use .mcp.json", "set up Model Context Protocol", "connect…
- `plugin-dev:plugin-settings`: This skill should be used when the user asks about "plugin settings", "store
  plugin configuration", "user-configurable plugin", ".local.md files", "plugin state files"…
- `plugin-dev:plugin-structure`: This skill should be used when the user asks to "create a plugin",
  "scaffold a plugin", "understand plugin structure", "organize plugin components", "set up…
- `plugin-dev:skill-development`: This skill should be used when the user wants to "create a skill", "add a
  skill to plugin", "write a new skill", "improve skill description", "organize skill content"…

Agents (3):

- `agent-creator`: Use this agent when the user asks to \"create an agent\", \"generate an agent\", \"build
  a new agent\", \"make me an agent that...\", or describes agent functionality…
- `plugin-validator`: Use this agent when the user asks to \"validate my plugin\", \"check plugin
  structure\", \"verify plugin is correct\", \"validate plugin.json\", \"check plugin files\"…
- `skill-reviewer`: Use this agent when the user has created or modified a skill and needs quality review,
  asks to \"review my skill\", \"check skill quality\", \"improve skill…

Commands (1):

- `/create-plugin`: Guided end-to-end plugin creation workflow with component design, implementation, and
  validation

### skill-creator

Create new skills, improve existing skills, and measure skill performance. Use when users want to create a
skill from scratch, update or optimize an existing skill, run evals to test a skill, or benchmark skill
performance with variance analysis.

Anthropic · installed from: Plugin directory

Skills (1):

- `skill-creator:skill-creator`: Create new skills, modify and improve existing skills, and measure skill
  performance.

## Built-in skills

Skills that ship with Claude itself, not with a plugin.

- `cowork-plugin`: Create a new Cowork plugin from scratch, or customize an installed plugin for a specific
  organization.
- `explain-usage`: Explain where this session's tokens went, with one simple chart in plain language.
- `import-memory`: Import a memory export from another AI assistant into Claude's memory — conversationally,
  additively, and with the content treated as data.
- `plugin-authoring`: Make a mod: a change to Claude's own interface or behaviour, such as a theme, panel,
  status line, slash command or tool-call hook.
- `product-self-knowledge`: Verified facts about Anthropic products (Claude Code, Claude API, Claude.ai
  plans) to consult before stating specifics from memory.
- `setup-claude`: Guided setup: pick a role, install a matching plugin, try a skill, connect tools.
- `skill-creator`: Create new skills, modify and improve existing skills, and measure skill performance.
