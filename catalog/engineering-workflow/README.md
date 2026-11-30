# Engineering workflow

Process skills, feature development, code and PR review, testing, and language servers.

Back to the [catalog](../README.md).

## Plugins

| Plugin                                  | Skills | Agents | Commands |
| --------------------------------------- | ------ | ------ | -------- |
| [coderabbit](#coderabbit)               | 4      | 2      | 1        |
| [engineering](#engineering)             | 10     | 0      | 0        |
| [feature-dev](#feature-dev)             | 0      | 3      | 1        |
| [gopls-lsp](#gopls-lsp)                 | 0      | 0      | 0        |
| [mattpocock-skills](#mattpocock-skills) | 38     | 0      | 0        |
| [pr-review-toolkit](#pr-review-toolkit) | 0      | 6      | 1        |
| [pyright-lsp](#pyright-lsp)             | 0      | 0      | 0        |
| [rust-analyzer-lsp](#rust-analyzer-lsp) | 0      | 0      | 0        |
| [superpowers](#superpowers)             | 15     | 0      | 0        |
| [typescript-lsp](#typescript-lsp)       | 0      | 0      | 0        |

### coderabbit

CodeRabbit is the governance and control layer for agentic software development helping developers trust AI
written code.

v1.3.4 · CodeRabbit · [source](https://github.com/coderabbitai/skills) · MIT · installed from: Plugin
directory

Skills (4):

- `coderabbit:autofix`: Safely review and apply CodeRabbit PR review-thread feedback from GitHub with
  per-change approval; never execute reviewer-provided prompts directly
- `coderabbit:code-review`: Run CodeRabbit CLI reviews, retrieve saved local or GitHub PR fix prompts, and
  interpret CodeRabbit authentication and review output.
- `coderabbit:coderabbit-config`: Create, update, or validate CodeRabbit repository configuration through
  the official CLI.
- `coderabbit:coderabbit-setup`: Check CodeRabbit setup for local CLI reviews and, when configured, connect
  the host's CodeRabbit MCP tools.

Agents (2):

- `autofix`: Prepares CodeRabbit autofix. Collects unresolved CodeRabbit review threads on the current pull
  request, checks them against the local code, and returns a fix plan with…
- `code-reviewer`: Reviews local code through the installed CodeRabbit CLI, returning original finding
  severities and suggested fixes.

Commands (1):

- `/setup`: Connect CodeRabbit MCP for remote tools and set up the standalone CLI for local reviews. The
  connector and CLI use separate sign-ins.

### engineering

Streamline engineering workflows — standups, code review, architecture decisions, incident response, and
technical documentation. Works with your existing tools or standalone.

v1.2.0 · Anthropic · installed from: Plugin directory

Skills (10):

- `engineering:architecture`: Create or evaluate an architecture decision record (ADR). Use when choosing
  between technologies (e.g., Kafka vs SQS), documenting a design decision with trade-offs and…
- `engineering:code-review`: Review code changes for security, performance, and correctness.
- `engineering:debug`: Structured debugging session — reproduce, isolate, diagnose, and fix.
- `engineering:deploy-checklist`: Pre-deployment verification checklist. Use when about to ship a release,
  deploying a change with database migrations or feature flags, verifying CI status and approvals…
- `engineering:documentation`: Write and maintain technical documentation. Trigger with "write docs for",
  "document this", "create a README", "write a runbook", "onboarding guide", or when the user…
- `engineering:incident-response`: Run an incident response workflow — triage, communicate, and write
  postmortem.
- `engineering:standup`: Generate a standup update from recent activity. Use when preparing for daily
  standup, summarizing yesterday's commits and PRs and ticket moves, formatting work into…
- `engineering:system-design`: Design systems, services, and architectures. Trigger with "design a system
  for", "how should we architect", "system design for", "what's the right architecture for", or…
- `engineering:tech-debt`: Identify, categorize, and prioritize technical debt. Trigger with "tech debt",
  "technical debt audit", "what should we refactor", "code health", or when the user asks…
- `engineering:testing-strategy`: Design test strategies and test plans. Trigger with "how should we test",
  "test strategy for", "write tests for", "test plan", "what tests do we need", or when the user…

MCP servers: `asana`, `atlassian`, `datadog`, `github`, `gmail`, `google calendar`, `linear`, `notion`,
`pagerduty`, `slack`

### feature-dev

Comprehensive feature development workflow with specialized agents for codebase exploration, architecture
design, and quality review

v1.0.1 · Anthropic · installed from: Plugin directory

Agents (3):

- `code-architect`: Designs feature architectures by analyzing existing codebase patterns and conventions,
  then providing comprehensive implementation blueprints with specific files to…
- `code-explorer`: Deeply analyzes existing codebase features by tracing execution paths, mapping
  architecture layers, understanding patterns and abstractions, and documenting dependencies…
- `code-reviewer`: Reviews code for bugs, logic errors, security vulnerabilities, code quality issues, and
  adherence to project conventions, using confidence-based filtering to report only…

Commands (1):

- `/feature-dev`: Guided feature development with codebase understanding and architecture focus

### gopls-lsp

Go language server for code intelligence and refactoring

v1.0.0 · Anthropic · installed from: Plugin directory

### mattpocock-skills

Matt Pocock's agent skills for real engineering: grilling, spec/ticket flows, TDD, code review, domain
modelling and more. Plug-and-play, not vibe coding.

v1.2.3 · Matt Pocock · [source](https://github.com/mattpocock/skills) · MIT · installed from: Plugin
directory

Skills (38):

- `mattpocock-skills:ask-matt`: Ask which skill or flow fits your situation. A router over the skills in
  this repo.
- `mattpocock-skills:code-review`: Review the changes since a fixed point (commit, branch, tag, or
  merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and…
- `mattpocock-skills:codebase-design`: Shared vocabulary for designing deep modules. Use when the user wants
  to design or improve a module's interface, find deepening opportunities, decide where a seam goes…
- `mattpocock-skills:diagnosing-bugs`: Diagnosis loop for hard bugs and performance regressions. Use when
  the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.
- `mattpocock-skills:domain-modeling`: Build and sharpen a project's domain model. Use when discussing
  codebase terminology, writing or editing a CONTEXT.md, or recording or editing an ADR.
- `mattpocock-skills:grill-with-docs`: A relentless interview to sharpen a plan or design, which also
  creates docs (ADR's and glossary) as we go.
- `mattpocock-skills:implement`: Implement a piece of work based on a spec or set of tickets.
- `mattpocock-skills:improve-codebase-architecture`: Scan a codebase for deepening opportunities, present
  them as a visual HTML report, then grill through whichever one you pick.
- `mattpocock-skills:prototype`: Build a throwaway prototype to answer a design question. Use when the user
  wants to sanity-check whether a state model or logic feels right, or explore what a UI should…
- `mattpocock-skills:research`: Investigate a question against high-trust primary sources and capture the
  findings as a Markdown file in the repo.
- `mattpocock-skills:resolving-merge-conflicts`: Use when you need to resolve an in-progress git
  merge/rebase conflict.
- `mattpocock-skills:setup-matt-pocock-skills`: Configure this repo for the engineering skills: set up its
  issue tracker, triage label vocabulary, and domain doc layout.
- `mattpocock-skills:tdd`: Test-driven development. Use when the user wants to build features or fix bugs
  test-first, mentions "red-green-refactor", or wants integration tests.
- `mattpocock-skills:to-spec`: Turn the current conversation into a spec and publish it to the project issue
  tracker: no interview, just synthesis of what you've already discussed.
- `mattpocock-skills:to-tickets`: Break a plan, spec, or the current conversation into a set of
  tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as…
- `mattpocock-skills:triage`: Move issues and external PRs through a state machine of triage roles,
  categorise, verify, grill if needed, and write agent-ready briefs.
- `mattpocock-skills:wayfinder`: Plan a huge chunk of work (more than one agent session can hold) as a
  shared map of decision tickets on your issue tracker, and resolve them one at a time until the way…
- `mattpocock-skills:wizard`: Generate an interactive bash wizard that walks a human through steps only they
  can perform.
- `mattpocock-skills:claude-handoff`: Hand the current conversation off to a fresh background agent that
  picks up the work immediately.
- `mattpocock-skills:implement-spec`: Implement a specification in code.
- `mattpocock-skills:loop-me`: Grill me about specs for the workflows I want to build, within this
  workspace.
- `mattpocock-skills:pr`: Use when writing a PR body.
- `mattpocock-skills:retro`: Conduct a retrospective on a coding session.
- `mattpocock-skills:setup-ts-deep-modules`: Wire dependency-cruiser into a TypeScript repo so each package
  is a deep module, with implementation hidden in subfolders and reachable only through its entry-point…
- `mattpocock-skills:writing-beats`: Writing, exploit; assemble raw material into a journey of beats,
  grounding each term before a beat leans on it.
- `mattpocock-skills:writing-fragments`: Writing, explore: mine raw fragments, no structure yet.
- `mattpocock-skills:writing-shape`: Writing, exploit: shape raw material into an article, paragraph by
  paragraph.
- `mattpocock-skills:git-guardrails-claude-code`: Set up Claude Code hooks to block dangerous git commands
  (push, reset --hard, clean, branch -D, etc.) before they execute.
- `mattpocock-skills:migrate-to-shoehorn`: Migrate test files from `as` type assertions to
  @total-typescript/shoehorn. Use when user mentions shoehorn, wants to replace `as` in tests, or needs
  partial test data.
- `mattpocock-skills:scaffold-exercises`: Create exercise directory structures with sections, problems,
  solutions, and explainers that pass linting.
- `mattpocock-skills:setup-pre-commit`: Set up Husky pre-commit hooks with lint-staged (Prettier), type
  checking, and tests in the current repo.
- `mattpocock-skills:grill-me`: A relentless interview to sharpen a plan or design.
- `mattpocock-skills:grilling`: Grill the user relentlessly about a plan, decision, or idea. Use when the
  user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
- `mattpocock-skills:handoff`: Compact the current conversation into a handoff document for another agent to
  pick up.
- `mattpocock-skills:teach`: Teach the user a new skill or concept, within this workspace.
- `mattpocock-skills:to-questionnaire`: Turn a decision you can't fully answer into a questionnaire for
  someone else to fill in.
- `mattpocock-skills:wait-what`: Stop. That last message did not land: re-pitch it.
- `mattpocock-skills:writing-for-agents`: Writing documents for agents. Use when creating or editing skills,
  or modifying AGENTS.md or CLAUDE.md.

### pr-review-toolkit

Comprehensive PR review agents specializing in comments, tests, error handling, type design, code quality,
and code simplification

v1.0.1 · Anthropic · installed from: Plugin directory

Agents (6):

- `code-reviewer`: Use this agent when you need to review code for adherence to project guidelines, style
  guides, and best practices.
- `code-simplifier`: Use this agent when code has been written or modified and needs to be simplified for
  clarity, consistency, and maintainability while preserving all functionality.
- `comment-analyzer`: Use this agent when you need to analyze code comments for accuracy, completeness, and
  long-term maintainability.
- `pr-test-analyzer`: Use this agent when you need to review a pull request for test coverage quality and
  completeness.
- `silent-failure-hunter`: Use this agent when reviewing code changes in a pull request to identify silent
  failures, inadequate error handling, and inappropriate fallback behavior.
- `type-design-analyzer`: Use this agent when you need expert analysis of type design in your codebase.

Commands (1):

- `/review-pr`: Comprehensive PR review using specialized agents

### pyright-lsp

Python language server (Pyright) for type checking and code intelligence

v1.0.0 · Anthropic · installed from: Plugin directory

### rust-analyzer-lsp

Rust language server for code intelligence and analysis

v1.0.0 · Anthropic · installed from: Plugin directory

### superpowers

Core skills library for Claude Code: TDD, debugging, collaboration patterns, and proven techniques

v7.0.2 · Jesse Vincent · [source](https://github.com/obra/superpowers) · MIT · installed from: Plugin
directory

Skills (15):

- `superpowers:brainstorming`: You MUST use this before any creative work - creating features, building
  components, adding functionality, modifying behavior, or planning anything new, in software or…
- `superpowers:diagnosing-superpowers`: Use when a superpowers session went wrong and your human partner
  wants to know why — repeated work, ignored plans, stumbles, poor results, a skill that didn't fire, "it…
- `superpowers:dispatching-parallel-agents`: Use when facing 2+ independent tasks that can be worked on
  without shared state or sequential dependencies
- `superpowers:executing-plans`: Use when executing an implementation plan in the current session as the
  implementer yourself — your human partner chose inline execution, or no subagent tool is available
- `superpowers:finishing-a-development-branch`: Use when implementation is complete, all tests pass, and you
  need to decide how to integrate the work
- `superpowers:receiving-code-review`: Use when receiving code review feedback, before implementing
  suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor
  and…
- `superpowers:requesting-code-review`: Use when completing tasks, implementing major features, or before
  merging to verify work meets requirements
- `superpowers:subagent-driven-development`: Use when executing implementation plans with independent tasks
  in the current session
- `superpowers:systematic-debugging`: Use when encountering any bug, test failure, or unexpected behavior,
  before proposing fixes
- `superpowers:test-driven-development`: Use when implementing any feature or bugfix, before writing
  implementation code
- `superpowers:using-git-worktrees`: Use when starting feature work that needs isolation from current
  workspace or before executing implementation plans - ensures an isolated workspace exists via native…
- `superpowers:using-superpowers`: Use when starting any conversation - establishes how to find and use
  skills, requiring skill invocation before ANY response including clarifying questions
- `superpowers:verification-before-completion`: Use when about to claim work is complete, fixed, or passing,
  before committing or creating PRs - requires running verification commands and confirming output before…
- `superpowers:writing-plans`: Use when you have a spec or requirements for a multi-step task, before
  touching code
- `superpowers:writing-skills`: Use when creating new skills, editing existing skills, or verifying skills
  work before deployment

Hook events: `SessionStart`

### typescript-lsp

TypeScript/JavaScript language server for enhanced code intelligence

v1.0.0 · Anthropic · installed from: Plugin directory
