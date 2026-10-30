# playwright

One Playwright skill, fused from three sources at Fariz's
direction on 30 October 2026 (they were first adopted as
three separate skills; he corrected that: one topic, one
skill). The skill itself is [SKILL.md](SKILL.md); this file
carries the context around it so the skill file stays lean.

## What the fusion did

- The three upstream skills became two modes of one skill:
  driving a browser with playwright-cli, and writing tests
  with @playwright/test.
- SKILL.md is rewritten as the fused core: mode choice, the
  CLI workflow and guardrails, the distilled command set,
  test-authoring principles, the validation loop, and the
  routing map.
- Depth survives verbatim in references/: the currents-dev
  knowledge base under references/testing/, the Microsoft
  command references plus the OpenAI workflows file under
  references/cli/, and the OpenAI wrapper script under
  scripts/.
- Dropped as duplication or harness metadata: the OpenAI
  compact CLI list (covered by the fused command set and the
  Microsoft references), its agents/openai.yaml, and its
  icon assets.

## Attribution

Fused from three sources, all permissively licensed; the
full texts are in [licenses/](licenses/) with the detailed
attribution in [licenses/ATTRIBUTION.md](licenses/ATTRIBUTION.md):

- currents-dev/playwright-best-practices-skill (MIT): the
  test-authoring knowledge base and routing structure.
- microsoft/playwright-cli (Apache-2.0): the CLI command
  catalog and its reference files.
- openai/skills, skill .curated/playwright (Apache-2.0):
  the CLI-first workflow, guardrails, wrapper script, and
  workflows reference. Its own NOTICE already credited
  Microsoft material; both are ancestors of the CLI half.

## Folder contents

- `SKILL.md` — the fused skill.
- `references/cli/` — playwright-cli reference files.
- `references/testing/` — test-authoring knowledge base.
- `scripts/` — playwright_cli.sh, the wrapper.
- `licenses/` — upstream licenses and attribution.
