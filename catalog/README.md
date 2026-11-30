# Catalog

The plugins and skills in my Claude setup, grouped by field. Each field page lists its plugins
with their skills, agents and commands, plus the built-in skills that belong to that field.

60 plugins, 494 plugin skills, 26 built-in skills, 18 fields.

They record what exists and who made it. They do not copy the skill files; skills vendored
into this repo have their own folders.

## Fields

| Field                                                         | Plugins | Skills | Built-in | Scope                                                                                                      |
| ------------------------------------------------------------- | ------- | ------ | -------- | ---------------------------------------------------------------------------------------------------------- |
| [Scriptwriting](scriptwriting/README.md)                      | 1       | 22     | 0        | Research, ideas, hooks, story structure, storyboards and previs for short video.                           |
| [Editorial](editorial/README.md)                              | 1       | 21     | 0        | Cuts, continuity, pacing, beat sync, transitions, B-roll and shot recipes.                                 |
| [Cinematography](cinematography/README.md)                    | 1       | 25     | 0        | Camera movement, shot size, lenses, composition, lighting, lookdev and exposure.                           |
| [Sound design](sound-design/README.md)                        | 1       | 11     | 0        | Cue maps, SFX, music, mix, loudness and licensing.                                                         |
| [Visual effects](visual-effects/README.md)                    | 1       | 6      | 0        | Fire, smoke, particles, shaders, bloom, physics and simulation.                                            |
| [3D scenes](3d-scenes/README.md)                              | 1       | 15     | 0        | Blender and Three.js scene work: blockout, set dressing, environments, cities, vegetation, creatures, sky. |
| [Animation](animation/README.md)                              | 9       | 39     | 0        | Animation principles, timing, easing, characters, kinetic type, SVG, GSAP and reel-style animation kits.   |
| [Infographics and data viz](infographics/README.md)           | 1       | 7      | 1        | Charts, infographics, maps and data motion, with honest scales and clear headlines.                        |
| [Video tooling](video-tooling/README.md)                      | 3       | 28     | 1        | HTML-to-video and React-to-video renderers: HyperFrames and Remotion.                                      |
| [UI and UX design](ui-design/README.md)                       | 11      | 59     | 2        | Design systems, anti-slop frontend design, UX writing, accessibility, Figma and motion for interfaces.     |
| [Engineering workflow](engineering-workflow/README.md)        | 10      | 67     | 0        | Process skills, feature development, code and PR review, testing, and language servers.                    |
| [Security](security/README.md)                                | 2       | 6      | 0        | Vulnerability scanning, threat modelling, patch review and secure-coding hooks.                            |
| [Platforms and infrastructure](platforms-and-infra/README.md) | 10      | 163    | 0        | Deploy, database, payments, edge and observability platforms with their MCP servers.                       |
| [Data and analytics](data-analytics/README.md)                | 1       | 10     | 0        | SQL, exploration, statistics, validation, visualisation and dashboards.                                    |
| [Documents and office files](documents-office/README.md)      | 1       | 1      | 9        | Docs, Word, Excel, PowerPoint, PDF and Google Workspace files.                                             |
| [Browser and computer use](browser-automation/README.md)      | 0       | 0      | 3        | Driving Chrome, the built-in browser and the desktop.                                                      |
| [Research and writing](research-and-writing/README.md)        | 2       | 3      | 3        | Deep research, learning, daily brief, de-slopping prose and social publishing.                             |
| [Claude tooling](claude-tooling/README.md)                    | 4       | 11     | 7        | Building skills, plugins and setups for Claude, plus product knowledge and usage reports.                  |

## Plugin index

| Plugin                   | Field                                                                           | Version | Author                                          |
| ------------------------ | ------------------------------------------------------------------------------- | ------- | ----------------------------------------------- |
| 3d-scenes                | [3D scenes](3d-scenes/README.md#3d-scenes)                                      | 1.0.0   | Kurasi pribadi                                  |
| anidoodle                | [Animation](animation/README.md#anidoodle)                                      | 0.10.1  | Alex Greenshpun                                 |
| animation                | [Animation](animation/README.md#animation)                                      | 1.0.0   | Kurasi pribadi                                  |
| cinematography           | [Cinematography](cinematography/README.md#cinematography)                       | 1.0.0   | Kurasi pribadi                                  |
| claude-animated-shorts   | [Animation](animation/README.md#claude-animated-shorts)                         | 0.1.0   | mromidev                                        |
| claude-animation-skills  | [Animation](animation/README.md#claude-animation-skills)                        | 1.1.1   | Artem Novitckii                                 |
| claude-code-setup        | [Claude tooling](claude-tooling/README.md#claude-code-setup)                    | 1.0.0   | Anthropic                                       |
| claude-security          | [Security](security/README.md#claude-security)                                  | 0.13.1  | Anthropic                                       |
| cloudflare               | [Platforms and infrastructure](platforms-and-infra/README.md#cloudflare)        | 1.0.4   | Cloudflare                                      |
| coderabbit               | [Engineering workflow](engineering-workflow/README.md#coderabbit)               | 1.3.4   | CodeRabbit                                      |
| cowork-plugin-management | [Claude tooling](claude-tooling/README.md#cowork-plugin-management)             | 0.2.2   | Anthropic                                       |
| data                     | [Data and analytics](data-analytics/README.md#data)                             | 1.1.0   | Anthropic                                       |
| design                   | [UI and UX design](ui-design/README.md#design)                                  | 1.2.0   | Anthropic                                       |
| design-engineering       | [UI and UX design](ui-design/README.md#design-engineering)                      | 0.1.0   | Emil Kowalski                                   |
| design-taste-frontend    | [UI and UX design](ui-design/README.md#design-taste-frontend)                   | 0.1.0   | Personal clone                                  |
| editorial                | [Editorial](editorial/README.md#editorial)                                      | 1.0.0   | Kurasi pribadi                                  |
| engineering              | [Engineering workflow](engineering-workflow/README.md#engineering)              | 1.2.0   | Anthropic                                       |
| expo                     | [Platforms and infrastructure](platforms-and-infra/README.md#expo)              | 1.12.5  | Expo Team                                       |
| feature-dev              | [Engineering workflow](engineering-workflow/README.md#feature-dev)              | 1.0.1   | Anthropic                                       |
| figma                    | [UI and UX design](ui-design/README.md#figma)                                   | 2.2.211 | Figma                                           |
| flat-vector-explainer    | [Animation](animation/README.md#flat-vector-explainer)                          | 0.2.0   | Personal                                        |
| frontend-design          | [UI and UX design](ui-design/README.md#frontend-design)                         | 1.1.1   | Anthropic                                       |
| gopls-lsp                | [Engineering workflow](engineering-workflow/README.md#gopls-lsp)                | 1.0.0   | Anthropic                                       |
| grafana-cloud-mcp        | [Platforms and infrastructure](platforms-and-infra/README.md#grafana-cloud-mcp) | 0.3.2   | Grafana Labs                                    |
| gsap-skills              | [Animation](animation/README.md#gsap-skills)                                    | 1.0.0   |                                                 |
| humanizer                | [Research and writing](research-and-writing/README.md#humanizer)                | 3.1.0   | blader                                          |
| hyperframes              | [Video tooling](video-tooling/README.md#hyperframes)                            | 0.1.0   | HeyGen                                          |
| impeccable               | [UI and UX design](ui-design/README.md#impeccable)                              | 4.12.0  | Paul Bakaus                                     |
| infographics             | [Infographics and data viz](infographics/README.md#infographics)                | 1.0.0   | Kurasi pribadi                                  |
| mattpocock-skills        | [Engineering workflow](engineering-workflow/README.md#mattpocock-skills)        | 1.2.3   | Matt Pocock                                     |
| neon                     | [Platforms and infrastructure](platforms-and-infra/README.md#neon)              | 2.1.2   | Neon                                            |
| papercraft               | [Animation](animation/README.md#papercraft)                                     | 0.1.0   | xikhar                                          |
| pdf-viewer               | [Documents and office files](documents-office/README.md#pdf-viewer)             | 0.2.0   | Anthropic                                       |
| plugin-dev               | [Claude tooling](claude-tooling/README.md#plugin-dev)                           | 0.1.2   | Anthropic                                       |
| postiz                   | [Research and writing](research-and-writing/README.md#postiz)                   | 2.0.25  | Nevo David                                      |
| pr-review-toolkit        | [Engineering workflow](engineering-workflow/README.md#pr-review-toolkit)        | 1.0.1   | Anthropic                                       |
| pyright-lsp              | [Engineering workflow](engineering-workflow/README.md#pyright-lsp)              | 1.0.0   | Anthropic                                       |
| remotion                 | [Video tooling](video-tooling/README.md#remotion)                               | 4.0.528 | Remotion                                        |
| remotion-agent-skills    | [Video tooling](video-tooling/README.md#remotion-agent-skills)                  | 0.2.0   | phamthanhnghia                                  |
| render                   | [Platforms and infrastructure](platforms-and-infra/README.md#render)            | 0.2.2   | Render                                          |
| rossark-motion-skill     | [Animation](animation/README.md#rossark-motion-skill)                           | 0.1.0   | rossark0                                        |
| rust-analyzer-lsp        | [Engineering workflow](engineering-workflow/README.md#rust-analyzer-lsp)        | 1.0.0   | Anthropic                                       |
| scriptwriting            | [Scriptwriting](scriptwriting/README.md#scriptwriting)                          | 1.0.0   | Kurasi pribadi                                  |
| security-guidance        | [Security](security/README.md#security-guidance)                                | 2.0.21  | David Dworken                                   |
| sentry                   | [Platforms and infrastructure](platforms-and-infra/README.md#sentry)            | 1.4.3   | Sentry                                          |
| skill-creator            | [Claude tooling](claude-tooling/README.md#skill-creator)                        |         | Anthropic                                       |
| sound-design             | [Sound design](sound-design/README.md#sound-design)                             | 1.0.0   | Kurasi pribadi                                  |
| stripe                   | [Platforms and infrastructure](platforms-and-infra/README.md#stripe)            | 0.15.3  | Stripe                                          |
| supabase                 | [Platforms and infrastructure](platforms-and-infra/README.md#supabase)          | 0.1.17  | Supabase                                        |
| superpowers              | [Engineering workflow](engineering-workflow/README.md#superpowers)              | 7.0.2   | Jesse Vincent                                   |
| svg-animation            | [Animation](animation/README.md#svg-animation)                                  | 0.2.0   | iart-ai, openmontageinc, supermemoryai (merged) |
| typescript-lsp           | [Engineering workflow](engineering-workflow/README.md#typescript-lsp)           | 1.0.0   | Anthropic                                       |
| ui-taste                 | [UI and UX design](ui-design/README.md#ui-taste)                                | 0.1.0   | Personal clone                                  |
| ui-ux-pro-max            | [UI and UX design](ui-design/README.md#ui-ux-pro-max)                           | 0.1.0   | Personal clone                                  |
| unslop                   | [UI and UX design](ui-design/README.md#unslop)                                  |         | Damir Sokolovsky                                |
| upstash                  | [Platforms and infrastructure](platforms-and-infra/README.md#upstash)           | 1.2.6   | Upstash                                         |
| ux-system-principles     | [UI and UX design](ui-design/README.md#ux-system-principles)                    | 0.2.0   |                                                 |
| vercel                   | [Platforms and infrastructure](platforms-and-infra/README.md#vercel)            | 0.57.0  | Vercel                                          |
| visual-effects           | [Visual effects](visual-effects/README.md#visual-effects)                       | 1.0.0   | Kurasi pribadi                                  |
| web-design-guidelines    | [UI and UX design](ui-design/README.md#web-design-guidelines)                   | 0.1.0   | Personal clone                                  |

## Refreshing

```bash
python3 catalog/tools/catalog.py export <path-to-claude-plugins-dir>
python3 catalog/tools/catalog.py build
npm run format
```

`export` rewrites `inventory.json`. `builtin.json` is edited by hand, because built-in skills
are not on disk. To add a plugin or built-in skill, give it a field in `catalog/tools/catalog.py`;
`build` stops with a list of anything unmapped.
