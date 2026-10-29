# skills

A collection of agent skills. One folder per
skill, each with a `SKILL.md` at its root, following the Agent Skills
format so any compatible agent can install a folder as-is.

## Skills

| Skill                               | Status  | Purpose                                                                                                                 |
| ----------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------- |
| [humanizer](humanizer/)             | v1      | Removes AI-writing patterns from prose so text reads human: chat, documents, PR text.                                   |
| [git-conventions](git-conventions/) | v1      | One standard for commits, branches, PRs, merges, changelogs, and their enforcement.                                     |
| [skill-creator](skill-creator/)     | adopted | Create, improve, and evaluate agent skills. Adopted as-is from anthropics/skills (Apache-2.0).                          |
| [ponytail](ponytail/)               | adopted | Lazy senior dev mode: the smallest change that fully solves the task. Adopted as-is from DietrichGebert/ponytail (MIT). |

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
