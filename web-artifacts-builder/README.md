# web-artifacts-builder

Build complex web artifacts with React, Tailwind, and shadcn/ui:
scaffolding, bundling, and the component set. The skill itself
is [SKILL.md](SKILL.md); this file carries the context around
it so the skill file stays lean.

## Attribution

Adopted as-is, without edits, from the Anthropic skills
repository: `anthropics/skills`, folder
`skills/web-artifacts-builder`, taken on 29 October 2026.
Licensed under the Apache License 2.0; the full license text
is `LICENSE.txt` in this folder. This skill is on the adoption
track: no local edits. If it ever needs changing, it leaves
this track and is forked into a refined version with its own
attribution instead.

## Folder contents

- `SKILL.md` — the skill: when and how to build an artifact.
- `scripts/` — init-artifact.sh (scaffold a project),
  bundle-artifact.sh (bundle it into one HTML file), and
  shadcn-components.tar.gz (the component set the scaffolder
  unpacks).
- `LICENSE.txt` — Apache License 2.0.
