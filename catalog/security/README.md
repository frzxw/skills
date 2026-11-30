# Security

Vulnerability scanning, threat modelling, patch review and secure-coding hooks.

Back to the [catalog](../README.md).

## Plugins

| Plugin                                  | Skills | Agents | Commands |
| --------------------------------------- | ------ | ------ | -------- |
| [claude-security](#claude-security)     | 6      | 17     | 0        |
| [security-guidance](#security-guidance) | 0      | 0      | 0        |

### claude-security

Find and fix vulnerabilities before attackers exploit them. A team of agents maps your code, hunts for
exploitable flaws and challenges every finding, so you spend your time on real bugs.

v0.13.1 · Anthropic · SEE LICENSE IN LICENSE · installed from: Plugin directory

Skills (6):

- `claude-security:attack-surface-analysis`: Attack surface analysis: a long audit in three stages (default
  attack surface reduction, early reachability audit, configuration interaction audit) that ends in reports…
- `claude-security:ci-review`: The scan that the plugin's GitHub Action runs.
- `claude-security:claude-security`: Claude Security: scan the codebase (the whole repository or a scoped
  part of it), scan changes (this branch's or a pull request's diff, or one commit), triage existing…
- `claude-security:hosted`: Hosted Claude Security: list what it has open for this repository, show one of
  its findings from a link or an ID (also to fix it), check on a project, or say how to add…
- `claude-security:install-cli`: Write the claude-security command to ~/.local/bin, to run a scan by name
  from your shell.
- `claude-security:threat-model`: Claude Security plugin: create or update a repository's threat model, or
  check the findings of a report that this plugin wrote against how the system is deployed.

Agents (17):

- `attack-surface-redactor`: Restricted agent dispatched by the attack-surface-analysis skill to replace the
  credential values in a finished attack surface analysis's result files with [REDACTED]
- `attack-surface-stage`: Runs one stage of an attack surface analysis end to end and returns that stage's
  report as its final message, for the session to save
- `attack-surface-verifier`: Tries to prove the claims of one attack surface analysis stage wrong, with no
  sight of that stage's reasoning
- `claude-security`: The orchestrator of the Claude Security plugin, for use only as the main agent of a
  session (claude --agent claude-security:claude-security), where it runs a scan end to…
- `explore`: Read-only code explorer that the plugin's other agents dispatch to map a codebase — locate
  files, trace how a flow is wired, find every caller of a symbol, answer "where…
- `finding-explainer`: Restricted agent dispatched by the GitHub Action's scan to explain one finding in
  plain words for the pull request's review; not for direct invocation.
- `patch-generator`: Implements the fix for one finding inside a scratch workspace clone, staged for review
  and delivery as a patch file; dispatched by the fix job, not for direct invocation.
- `patch-verifier`: The single verifier per fix round — reviews the workspace's staged diff against the
  finding, runs the tests, and states the three confidence claims a patch file must…
- `scan-component-researcher`: Restricted read-only vulnerability researcher dispatched by the Claude
  Security plugin's scan workflow to review one component of a repository
- `scan-context`: Restricted read-only agent dispatched by the Claude Security plugin's scan workflow to
  summarize the documents that guide a scan; not for direct invocation.
- `scan-inventory`: Restricted read-only planner dispatched by the Claude Security plugin's scan workflow to
  split the repository into components, brief each component's researcher and…
- `scan-loader`: Restricted read-only loader dispatched by the Claude Security scan workflow to return one
  JSON file from the run directory; not for direct invocation.
- `scan-path-checker`: Restricted read-only agent dispatched by the Claude Security plugin's scan workflow
  to check whether a few files of the scan root exist and to return one line of others
- `scan-redactor`: Restricted agent dispatched by the Claude Security scan jobs to replace the credential
  values in a finished scan's report files with [REDACTED]
- `scan-researcher`: Restricted read-only vulnerability researcher dispatched by the Claude Security scan
  workflow; not for direct invocation or general exploration.
- `scan-sheet-researcher`: Restricted security researcher dispatched by the Claude Security plugin's scan
  workflow for one job of a scan; not for direct invocation or general exploration.
- `scan-verifier`: Restricted read-only verifier dispatched by the Claude Security scan workflow to vote on
  one candidate finding; not for direct invocation.

Hook events: `PermissionRequest`, `PostToolUse`, `PostToolUseFailure`, `PreToolUse`, `UserPromptExpansion`

### security-guidance

Security review for Claude-generated code. Pattern-based warnings on edits, LLM-powered diff review on Stop,
and an agentic commit reviewer that catches injection, XSS, SSRF, hardcoded secrets, and 25+ other
vulnerability classes.

v2.0.21 · David Dworken ·
[source](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/security-guidance) ·
installed from: Plugin directory

Hook events: `PostToolUse`, `SessionStart`, `Stop`, `UserPromptSubmit`
