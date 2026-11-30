# skills

A collection of agent skills. One folder per
skill, each with a `SKILL.md` at its root, following the Agent Skills
format so any compatible agent can install a folder as-is.

## Skills

| Skill                                                                                | Status  | Purpose                                                                                                                                                                                       |
| ------------------------------------------------------------------------------------ | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [humanizer](humanizer/)                                                              | v1      | Removes AI-writing patterns from prose so text reads human: chat, documents, PR text.                                                                                                         |
| [git-conventions](git-conventions/)                                                  | v1      | One standard for commits, branches, PRs, merges, changelogs, and their enforcement.                                                                                                           |
| [skill-creator](skill-creator/)                                                      | adopted | Create, improve, and evaluate agent skills. Adopted as-is from anthropics/skills (Apache-2.0).                                                                                                |
| [ponytail](ponytail/)                                                                | adopted | Lazy senior dev mode: the smallest change that fully solves the task. Adopted as-is from DietrichGebert/ponytail (MIT).                                                                       |
| [caveman](caveman/)                                                                  | adopted | Terse caveman voice: answer first, fluff gone, every technical fact kept. Use for /caveman, "caveman. Adopted as-is from JuliusBrussee/caveman (Apache-2.0).                                  |
| [web-artifacts-builder](web-artifacts-builder/)                                      | adopted | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend. Adopted as-is from anthropics/skills (Apache-2.0).                                     |
| [context7](context7/)                                                                | adopted | - Retrieves up-to-date documentation, API references, and code examples for any developer technology.. Adopted as-is from upstash/context7 (MIT).                                             |
| [playwright](playwright/)                                                            | v1      | One Playwright skill: writing tests with @playwright/test and driving a browser with playwright-cli. Fused from currents-dev (MIT), microsoft/playwright-cli, and openai/skills (Apache-2.0). |
| [design-system](design-system/)                                                      | adopted | Audit, document, or extend your design system. Use when checking for naming inconsistencies or hardcoded. Adopted as-is from anthropics/knowledge-work-plugins (Apache-2.0).                  |
| [frontend-design](frontend-design/)                                                  | adopted | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one.. Adopted as-is from anthropics/skills (Apache-2.0).                                    |
| [system-design](system-design/)                                                      | adopted | Design systems, services, and architectures. Trigger with "design a system for", "how should we. Adopted as-is from anthropics/knowledge-work-plugins (Apache-2.0).                           |
| [brainstorming](skills/superpowers/brainstorming/)                                   | adopted | "You MUST use this before any creative work - creating features, building components, adding. Adopted as-is from obra/superpowers (MIT).                                                      |
| [diagnosing-superpowers](skills/superpowers/diagnosing-superpowers/)                 | adopted | Use when a superpowers session went wrong and your human partner wants to know why — repeated work,. Adopted as-is from obra/superpowers (MIT).                                               |
| [dispatching-parallel-agents](skills/superpowers/dispatching-parallel-agents/)       | adopted | Use when facing 2+ independent tasks that can be worked on without shared state or sequential. Adopted as-is from obra/superpowers (MIT).                                                     |
| [executing-plans](skills/superpowers/executing-plans/)                               | adopted | Use when executing an implementation plan in the current session as the implementer yourself — your. Adopted as-is from obra/superpowers (MIT).                                               |
| [finishing-a-development-branch](skills/superpowers/finishing-a-development-branch/) | adopted | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work Adopted as-is from obra/superpowers (MIT).                                              |
| [receiving-code-review](skills/superpowers/receiving-code-review/)                   | adopted | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems. Adopted as-is from obra/superpowers (MIT).                                            |
| [requesting-code-review](skills/superpowers/requesting-code-review/)                 | adopted | Use when completing tasks, implementing major features, or before merging to verify work meets. Adopted as-is from obra/superpowers (MIT).                                                    |
| [subagent-driven-development](skills/superpowers/subagent-driven-development/)       | adopted | Use when executing implementation plans with independent tasks in the current session Adopted as-is from obra/superpowers (MIT).                                                              |
| [systematic-debugging](skills/superpowers/systematic-debugging/)                     | adopted | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes Adopted as-is from obra/superpowers (MIT).                                                        |
| [test-driven-development](skills/superpowers/test-driven-development/)               | adopted | Use when implementing any feature or bugfix, before writing implementation code Adopted as-is from obra/superpowers (MIT).                                                                    |
| [using-git-worktrees](skills/superpowers/using-git-worktrees/)                       | adopted | Use when starting feature work that needs isolation from current workspace or before executing. Adopted as-is from obra/superpowers (MIT).                                                    |
| [using-superpowers](skills/superpowers/using-superpowers/)                           | adopted | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation. Adopted as-is from obra/superpowers (MIT).                                           |
| [verification-before-completion](skills/superpowers/verification-before-completion/) | adopted | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs -. Adopted as-is from obra/superpowers (MIT).                                                  |
| [writing-plans](skills/superpowers/writing-plans/)                                   | adopted | Use when you have a spec or requirements for a multi-step task, before touching code Adopted as-is from obra/superpowers (MIT).                                                               |
| [writing-skills](skills/superpowers/writing-skills/)                                 | adopted | Use when creating new skills, editing existing skills, or verifying skills work before deployment Adopted as-is from obra/superpowers (MIT).                                                  |

## Catalog

The [catalog](catalog/README.md) documents the plugins and skills in my Claude setup, grouped by field
(scriptwriting, cinematography, platforms and infrastructure, and so on), including the skills that
ship with Claude. It records names, authors and descriptions. It does not copy the skill files.

## Docs tooling

Every Markdown file in this repo is linted and format-checked. The same
checks run in CI on every push and pull request
(`.github/workflows/docs.yml`).

Requirements: Node.js 18 or newer.

```bash
npm install       # install markdownlint-cli2 and prettier
npm run check     # markdownlint + prettier check
npm run lint:fix  # auto-fix what markdownlint can fix
npm run format    # format with prettier
```

What each tool owns:

- markdownlint-cli2 (`.markdownlint-cli2.jsonc`): Markdown structure —
  heading spacing, list and fence style, line length 110, no bare URLs.
- prettier (`.prettierrc.json`): whitespace and formatting for Markdown,
  JSON, and YAML. `proseWrap` stays `preserve`; wrapping prose by hand
  is a writing decision, not a formatter's.
- lychee (CI only): checks that links in Markdown files resolve.
- `.editorconfig`: charset, line endings, and final newline for editors.

## Conventions

- A skill folder is installed as-is; keep everything a skill needs
  inside its folder (`SKILL.md`, plus `references/`, `scripts/`,
  `assets/`, `evals/`, or `licenses/` when used).
- Commits use Conventional Commits, one file per commit where practical.
- Derived skills keep their upstream attribution and license texts
  inside the skill folder.
