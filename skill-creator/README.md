# skill-creator

Create new skills, modify and improve existing skills, and measure
skill performance. The skill itself is [SKILL.md](SKILL.md); this
file carries the context around it so the skill file stays lean.

## Attribution

Adopted as-is, without edits, from the Anthropic skills repository:
`anthropics/skills`, folder `skills/skill-creator`, taken on
29 October 2026. Licensed under the Apache License 2.0; the full
license text is `LICENSE.txt` in this folder. This skill is on the
adoption track: no local edits. If it ever needs changing, it leaves
this track and is forked into a refined version with its own
attribution instead.

## Folder contents

- `SKILL.md` — the skill: the authoring and evaluation process.
- `agents/` — subagent prompts for the evaluation loop (analyzer,
  comparator, grader).
- `scripts/` — the evaluation and packaging tooling (run_eval,
  run_loop, aggregate_benchmark, generate_report, package_skill,
  quick_validate, improve_description).
- `eval-viewer/` — the review viewer for evaluation results.
- `assets/` — the eval review template.
- `references/` — the output schemas the tooling writes.
- `LICENSE.txt` — Apache License 2.0.
