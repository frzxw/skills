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

- Require a pull request before merging.
- Require the checks `lint, validate, evals`, `generated files are current`, `conventional commits`,
  `actionlint` and `claude plugin validate`.
- Require branches to be up to date. Block force pushes.
- Allow squash and rebase merges, not merge commits.

## Labels

Created already: `skill`, `plugin`, `evals`, `provenance`, `vendored`, `ci`. The defaults `bug`,
`enhancement`, `documentation` and `question` stay.

## Visibility

The repository is private. Before making it public, read [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)
and check each plugin's `THIRD_PARTY.md`: some upstream licenses (Apache-2.0, AGPL-3.0) add conditions
on redistribution, and a few sources record no license at all.
