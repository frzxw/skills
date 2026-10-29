# humanizer

Remove signs of AI-generated writing so prose reads human. The skill
itself is [SKILL.md](SKILL.md); this file carries the context around
it so the skill file stays lean.

## Attribution

This skill merges and extends two MIT-licensed works: the 26 patterns
in blader/humanizer by Siqi Chen, which distills Wikipedia's "Signs of
AI writing" (WikiProject AI Cleanup), and the additions in
petergyang/no-ai-slop by Peter Yang. Full license texts live in
`licenses/`. Patterns 28, 35, 37, 38, 39, and 40, the Indonesian
material, and the application section are original to this
repository.

## Folder contents

- `SKILL.md` — the skill: 40 patterns, detect and edit modes, the
  editing process, and application guidance.
- `licenses/` — the MIT license texts of the two upstream works.
- `evals/` — evaluation prompts for testing the skill.
