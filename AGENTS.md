# Agent instructions

This repository is a marketplace of Claude skills, one plugin per field. Read
[docs/architecture.md](docs/architecture.md) before changing the layout.

## Commands

```bash
python3 -I tools/plugins.py build      # regenerate manifests, plugin READMEs, marketplace
python3 -I tools/plugins.py validate   # structure, frontmatter, evals, provenance; must show 0 errors
python3 -I catalog/tools/catalog.py build
npm run check                          # markdownlint and prettier
npm run format                         # run after any generator
```

## Rules

- Never edit the body of a vendored skill. Its row in `plugins/<plugin>/THIRD_PARTY.md` says it is
  copied from upstream. Change behaviour in a wrapper skill or in the plugin guide.
- Do not hand-edit generated files: `plugin.json`, plugin `README.md`, assembled `THIRD_PARTY.md`,
  `.claude-plugin/marketplace.json`, `catalog/**` pages. Change the generator.
- Each new skill needs frontmatter `name` equal to its folder, a description that says what it does and
  when to use it, evals, and a provenance row.
- Do not invent sources, licenses or commit hashes. Look them up or leave the row marked unknown.
- Commits use Conventional Commits, one concern each. Do not push to `main`; open a pull request.
