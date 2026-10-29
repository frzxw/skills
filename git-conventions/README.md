# git-conventions

One standard for how a repository records change: commits, branches,
pull requests, merges, changelogs, and their enforcement. The skill
itself is [SKILL.md](SKILL.md); this file carries the context around
it so the skill file stays lean.

## Attribution

The standard's two-layer basis, its sources, and its credits are
recorded in `licenses/ATTRIBUTION.md`. No ISO or IEEE document
defines commit grammar, SemVer algebra, or changelog format; the
standards named there anchor the process layer, and the operational
layer is community specification.

## References

- `references/spec-summary.md` — Conventional Commits 1.0.0
  essentials.
- `references/standards-mapping.md` — the ISO/IEEE basis per rule.
- `references/commitlint-rules.md` — the config-conventional rule
  table and the house overrides.
- `references/changelog-paths.md` — git-cliff vs release-please vs
  hand-kept, and the bump table.
- `references/hook-managers.md` — lefthook vs husky vs pre-commit.

## Folder contents

- `SKILL.md` — the standard itself.
- `assets/` — ready-to-copy enforcement and template files:
  commitlint config, lefthook config, CI workflows, PR template,
  commit template, changelog tooling, and checklists.
- `evals/` — evaluation prompts for testing the skill.
- `licenses/` — attribution for the works this standard builds on.
