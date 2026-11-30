# GitHub repository settings

Settings that live on GitHub, not in the tree. Apply them once in the repository settings, or with the
`gh` commands below.

## About box

- Description: Claude skills and plugins organised by field: video, 3D, animation, engineering, UI
  design and writing. Every skill has evals and a recorded source and license.
- Topics: `agent-skills`, `claude-code`, `claude-code-plugin`, `claude-skills`, `plugin-marketplace`,
  `skill-evals`, `video-production`, `blender`, `threejs`, `llm`
- Features on: Issues, Discussions. Off: Wiki.

```bash
gh repo edit frzxw/skills \
  --description "Claude skills and plugins organised by field: video, 3D, animation, engineering, \
UI design and writing. Every skill has evals and a recorded source and license." \
  --enable-discussions --enable-wiki=false --delete-branch-on-merge
gh repo edit frzxw/skills --add-topic agent-skills --add-topic claude-code --add-topic claude-code-plugin \
  --add-topic claude-skills --add-topic plugin-marketplace --add-topic skill-evals \
  --add-topic video-production --add-topic blender --add-topic threejs --add-topic llm
```

## Security

Settings, Code security: enable Dependabot alerts, Dependabot security updates, secret scanning with
push protection, and private vulnerability reporting (the reporting path in
[SECURITY.md](../SECURITY.md) depends on it).

## Branch protection for `main`

Import [.github/rulesets/main.json](../.github/rulesets/main.json) under Settings, Rules, Rulesets,
"Import a ruleset". It requires a pull request, squash or rebase merges, linear history, resolved review
threads and the five checks from `validate.yml`, and blocks deletion and force pushes. Actions must be
able to run first: GitHub blocks every job while the account has a failed payment or spending limit, and
a required check that never runs would block every merge.

## Labels

Created already: `skill`, `plugin`, `evals`, `provenance`, `vendored`, `ci`. The defaults `bug`,
`enhancement`, `documentation` and `question` stay.

## Visibility

The repository is private. Before making it public, read [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)
and check each plugin's `THIRD_PARTY.md`: some upstream licenses (Apache-2.0, AGPL-3.0) add conditions
on redistribution, and a few sources record no license at all.
