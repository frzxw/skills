#!/usr/bin/env python3
"""Export and render the skills and plugins catalog.

  python3 catalog/tools/catalog.py export <plugins-dir>   refresh catalog/inventory.json
  python3 catalog/tools/catalog.py build                  regenerate the Markdown pages

`export` reads a Claude plugins directory (one folder per plugin, each with
.claude-plugin/plugin.json) and keeps only public facts: names, versions,
authors, descriptions, and the skills, agents, commands, MCP servers and hook
events each plugin ships. `build` turns inventory.json and builtin.json into
catalog/README.md and one page per domain. Run `npm run format` afterwards so
the output matches the repo's Prettier style.
"""
import argparse
import glob
import html
import json
import os
import re
import sys
import textwrap
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent

# slug, title, one-line scope
DOMAINS = [
    ("scriptwriting", "Scriptwriting", "Research, ideas, hooks, story structure, storyboards and previs for short video."),
    ("editorial", "Editorial", "Cuts, continuity, pacing, beat sync, transitions, B-roll and shot recipes."),
    ("cinematography", "Cinematography", "Camera movement, shot size, lenses, composition, lighting, lookdev and exposure."),
    ("sound-design", "Sound design", "Cue maps, SFX, music, mix, loudness and licensing."),
    ("visual-effects", "Visual effects", "Fire, smoke, particles, shaders, bloom, physics and simulation."),
    ("3d-scenes", "3D scenes", "Blender and Three.js scene work: blockout, set dressing, environments, cities, vegetation, creatures, sky."),
    ("animation", "Animation", "Animation principles, timing, easing, characters, kinetic type, SVG, GSAP and reel-style animation kits."),
    ("infographics", "Infographics and data viz", "Charts, infographics, maps and data motion, with honest scales and clear headlines."),
    ("video-tooling", "Video tooling", "HTML-to-video and React-to-video renderers: HyperFrames and Remotion."),
    ("ui-design", "UI and UX design", "Design systems, anti-slop frontend design, UX writing, accessibility, Figma and motion for interfaces."),
    ("engineering-workflow", "Engineering workflow", "Process skills, feature development, code and PR review, testing, and language servers."),
    ("security", "Security", "Vulnerability scanning, threat modelling, patch review and secure-coding hooks."),
    ("platforms-and-infra", "Platforms and infrastructure", "Deploy, database, payments, edge and observability platforms with their MCP servers."),
    ("data-analytics", "Data and analytics", "SQL, exploration, statistics, validation, visualisation and dashboards."),
    ("documents-office", "Documents and office files", "Docs, Word, Excel, PowerPoint, PDF and Google Workspace files."),
    ("browser-automation", "Browser and computer use", "Driving Chrome, the built-in browser and the desktop."),
    ("research-and-writing", "Research and writing", "Deep research, learning, daily brief, de-slopping prose and social publishing."),
    ("claude-tooling", "Claude tooling", "Building skills, plugins and setups for Claude, plus product knowledge and usage reports."),
]

PLUGIN_DOMAIN = {
    "scriptwriting": "scriptwriting",
    "editorial": "editorial",
    "cinematography": "cinematography",
    "sound-design": "sound-design",
    "visual-effects": "visual-effects",
    "3d-scenes": "3d-scenes",
    "animation": "animation",
    "svg-animation": "animation",
    "gsap-skills": "animation",
    "anidoodle": "animation",
    "papercraft": "animation",
    "rossark-motion-skill": "animation",
    "claude-animation-skills": "animation",
    "claude-animated-shorts": "animation",
    "flat-vector-explainer": "animation",
    "infographics": "infographics",
    "hyperframes": "video-tooling",
    "remotion": "video-tooling",
    "remotion-agent-skills": "video-tooling",
    "ux-system-principles": "ui-design",
    "design-taste-frontend": "ui-design",
    "ui-ux-pro-max": "ui-design",
    "ui-taste": "ui-design",
    "web-design-guidelines": "ui-design",
    "impeccable": "ui-design",
    "unslop": "ui-design",
    "frontend-design": "ui-design",
    "design-engineering": "ui-design",
    "design": "ui-design",
    "figma": "ui-design",
    "superpowers": "engineering-workflow",
    "mattpocock-skills": "engineering-workflow",
    "engineering": "engineering-workflow",
    "feature-dev": "engineering-workflow",
    "pr-review-toolkit": "engineering-workflow",
    "coderabbit": "engineering-workflow",
    "gopls-lsp": "engineering-workflow",
    "pyright-lsp": "engineering-workflow",
    "typescript-lsp": "engineering-workflow",
    "rust-analyzer-lsp": "engineering-workflow",
    "claude-security": "security",
    "security-guidance": "security",
    "vercel": "platforms-and-infra",
    "cloudflare": "platforms-and-infra",
    "render": "platforms-and-infra",
    "expo": "platforms-and-infra",
    "neon": "platforms-and-infra",
    "supabase": "platforms-and-infra",
    "upstash": "platforms-and-infra",
    "stripe": "platforms-and-infra",
    "sentry": "platforms-and-infra",
    "grafana-cloud-mcp": "platforms-and-infra",
    "data": "data-analytics",
    "pdf-viewer": "documents-office",
    "humanizer": "research-and-writing",
    "postiz": "research-and-writing",
    "plugin-dev": "claude-tooling",
    "skill-creator": "claude-tooling",
    "cowork-plugin-management": "claude-tooling",
    "claude-code-setup": "claude-tooling",
}

BUILTIN_DOMAIN = {
    "video-making": "video-tooling",
    "docs": "documents-office",
    "doc-coauthoring": "documents-office",
    "xlsx": "documents-office",
    "pptx": "documents-office",
    "pdf": "documents-office",
    "docx": "documents-office",
    "pdf-reading": "documents-office",
    "file-reading": "documents-office",
    "google-workspace": "documents-office",
    "computer-use": "browser-automation",
    "chrome-browser": "browser-automation",
    "built-in-browser": "browser-automation",
    "deep-research": "research-and-writing",
    "learn": "research-and-writing",
    "morning": "research-and-writing",
    "web-artifacts-builder": "ui-design",
    "frontend-design": "ui-design",
    "dataviz": "infographics",
    "import-memory": "claude-tooling",
    "skill-creator": "claude-tooling",
    "product-self-knowledge": "claude-tooling",
    "explain-usage": "claude-tooling",
    "setup-claude": "claude-tooling",
    "cowork-plugin": "claude-tooling",
    "plugin-authoring": "claude-tooling",
}

INSTALLED_FROM = {
    "My Uploads": "My uploads",
    "anthropic-plugin-directory": "Plugin directory",
    "knowledge-work-plugins": "Anthropic knowledge-work-plugins",
}


def frontmatter(path):
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return {}
    m = re.match(r"---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    out, cur = {}, None
    for line in m.group(1).split("\n"):
        kv = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if kv:
            cur = kv.group(1)
            val = kv.group(2).strip()
            out[cur] = "" if val in (">", "|", ">-", "|-") else val.strip("\"'")
        elif cur and line.startswith((" ", "\t")):
            out[cur] = (out[cur] + " " + line.strip()).strip()
    return out


def read_json(path):
    try:
        return json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def export_plugin(folder, meta):
    manifest = read_json(os.path.join(folder, ".claude-plugin", "plugin.json"))
    if not manifest.get("name"):
        return None
    skill_files = glob.glob(os.path.join(folder, "skills", "*", "SKILL.md"))
    skill_files += glob.glob(os.path.join(folder, "skills", "*", "*", "SKILL.md"))
    skill_files += glob.glob(os.path.join(folder, "SKILL.md"))
    skills = []
    for sf in sorted(skill_files):
        fm = frontmatter(sf)
        name = fm.get("name") or os.path.basename(os.path.dirname(sf))
        skills.append({"name": name, "description": fm.get("description", "")})
    agents = []
    for af in sorted(glob.glob(os.path.join(folder, "agents", "*.md"))):
        fm = frontmatter(af)
        agents.append({"name": fm.get("name") or Path(af).stem, "description": fm.get("description", "")})
    commands = []
    for cf in sorted(glob.glob(os.path.join(folder, "commands", "*.md"))):
        commands.append({"name": Path(cf).stem, "description": frontmatter(cf).get("description", "")})
    mcp_json = read_json(os.path.join(folder, ".mcp.json"))
    mcp = sorted(mcp_json.get("mcpServers", mcp_json).keys()) if isinstance(mcp_json, dict) else []
    hooks_json = read_json(os.path.join(folder, "hooks", "hooks.json"))
    hooks = sorted(hooks_json.get("hooks", hooks_json).keys()) if isinstance(hooks_json, dict) else []
    author = manifest.get("author")
    if isinstance(author, dict):
        author = author.get("name")
    return {
        "name": manifest["name"],
        "version": manifest.get("version") or "",
        "author": author or "",
        "description": manifest.get("description") or "",
        "repository": manifest.get("repository") if isinstance(manifest.get("repository"), str) else "",
        "homepage": manifest.get("homepage") or "",
        "license": manifest.get("license") or "",
        "installed_from": INSTALLED_FROM.get(meta.get("marketplace_name"), ""),
        "skills": skills,
        "agents": agents,
        "commands": commands,
        "mcp_servers": mcp,
        "hook_events": hooks,
    }


def cmd_export(args):
    root = Path(args.plugins_dir)
    plugins = {}
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        entry = export_plugin(str(folder), read_json(str(root / (folder.name + ".meta.json"))))
        if not entry:
            continue
        prev = plugins.get(entry["name"])
        if prev:  # same plugin installed twice: keep one, union the skills
            known = {s["name"] for s in prev["skills"]}
            prev["skills"] += [s for s in entry["skills"] if s["name"] not in known]
            continue
        plugins[entry["name"]] = entry
    data = sorted(plugins.values(), key=lambda p: p["name"])
    (CATALOG / "inventory.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(data)} plugins, {sum(len(p['skills']) for p in data)} skills")


def short(text, limit=170):
    text = html.unescape(text or "")
    text = re.sub(r"</?[A-Za-z][^>]*>", "", text)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"\s+", " ", text).strip().strip("\"'")
    if len(text) <= limit:
        return text
    cut = text[:limit]
    stop = max(cut.rfind(". "), cut.rfind("; "))
    if stop > 60:
        return cut[: stop + 1].rstrip(";,")
    return cut[: cut.rfind(" ")].rstrip(",;:") + "…"


def wrap(text, first="", rest=""):
    return textwrap.fill(
        text, width=108, initial_indent=first, subsequent_indent=rest,
        break_long_words=False, break_on_hyphens=False,
    )


def link(label, url):
    return f"[{label}]({url})" if url else label


def skill_lines(items, prefix=""):
    lines = []
    for i in items:
        desc = short(i["description"])
        text = f"`{prefix}{i['name']}`: {desc}" if desc else f"`{prefix}{i['name']}`"
        lines.append(wrap(text, "- ", "  "))
    return lines


def plugin_section(p):
    out = [f"### {p['name']}", ""]
    meta = [f"v{p['version']}" if p["version"] else "", p["author"]]
    meta += [link("source", p["repository"] or p["homepage"])] if (p["repository"] or p["homepage"]) else []
    meta += [p["license"]] if p["license"] else []
    meta += [f"installed from: {p['installed_from']}"] if p["installed_from"] else []
    out += [wrap(short(p["description"], 260)), "", wrap(" · ".join(m for m in meta if m)), ""]
    if p["skills"]:
        out += [f"Skills ({len(p['skills'])}):", ""] + skill_lines(p["skills"], f"{p['name']}:") + [""]
    if p["agents"]:
        out += [f"Agents ({len(p['agents'])}):", ""] + skill_lines(p["agents"]) + [""]
    if p["commands"]:
        out += [f"Commands ({len(p['commands'])}):", ""] + skill_lines(p["commands"], "/") + [""]
    if p["mcp_servers"]:
        out += [wrap("MCP servers: " + ", ".join(f"`{m}`" for m in p["mcp_servers"])), ""]
    if p["hook_events"]:
        out += [wrap("Hook events: " + ", ".join(f"`{h}`" for h in p["hook_events"])), ""]
    return out


def cmd_build(_args):
    plugins = json.loads((CATALOG / "inventory.json").read_text(encoding="utf-8"))
    builtin = json.loads((CATALOG / "builtin.json").read_text(encoding="utf-8"))
    slugs = {d[0] for d in DOMAINS}
    missing = [p["name"] for p in plugins if p["name"] not in PLUGIN_DOMAIN]
    missing += [b["name"] for b in builtin if b["name"] not in BUILTIN_DOMAIN]
    if missing:
        sys.exit(f"no domain mapped for: {', '.join(missing)}")
    stale = [v for v in list(PLUGIN_DOMAIN.values()) + list(BUILTIN_DOMAIN.values()) if v not in slugs]
    if stale:
        sys.exit(f"unknown domain: {stale[0]}")

    rows = []
    for slug, title, scope in DOMAINS:
        ps = [p for p in plugins if PLUGIN_DOMAIN[p["name"]] == slug]
        bs = [b for b in builtin if BUILTIN_DOMAIN[b["name"]] == slug]
        rows.append((slug, title, scope, ps, bs))
        page = [f"# {title}", "", wrap(scope), ""]
        page += ["Back to the [catalog](../README.md).", ""]
        if ps:
            page += ["## Plugins", ""]
            page += ["| Plugin | Skills | Agents | Commands |", "| --- | --- | --- | --- |"]
            page += [f"| [{p['name']}](#{p['name'].lower()}) | {len(p['skills'])} | {len(p['agents'])} | {len(p['commands'])} |" for p in ps]
            page += [""]
            for p in ps:
                page += plugin_section(p)
        if bs:
            page += ["## Built-in skills", "", "Skills that ship with Claude itself, not with a plugin.", ""]
            page += skill_lines(bs) + [""]
        (CATALOG / slug).mkdir(exist_ok=True)
        (CATALOG / slug / "README.md").write_text("\n".join(page).rstrip() + "\n", encoding="utf-8")

    total_s = sum(len(p["skills"]) for p in plugins)
    idx = [
        "# Catalog",
        "",
        "The plugins and skills in my Claude setup, grouped by field. Each field page lists its plugins",
        "with their skills, agents and commands, plus the built-in skills that belong to that field.",
        "",
        f"{len(plugins)} plugins, {total_s} plugin skills, {len(builtin)} built-in skills, {len(DOMAINS)} fields.",
        "",
        "They record what exists and who made it. They do not copy the skill files; skills vendored",
        "into this repo have their own folders.",
        "",
        "## Fields",
        "",
        "| Field | Plugins | Skills | Built-in | Scope |",
        "| --- | --- | --- | --- | --- |",
    ]
    for slug, title, scope, ps, bs in rows:
        idx.append(f"| [{title}]({slug}/README.md) | {len(ps)} | {sum(len(p['skills']) for p in ps)} | {len(bs)} | {scope} |")
    idx += ["", "## Plugin index", "", "| Plugin | Field | Version | Author |", "| --- | --- | --- | --- |"]
    by_slug = {d[0]: d[1] for d in DOMAINS}
    for p in plugins:
        d = PLUGIN_DOMAIN[p["name"]]
        idx.append(f"| {p['name']} | [{by_slug[d]}]({d}/README.md#{p['name'].lower()}) | {p['version']} | {p['author']} |")
    idx += [
        "",
        "## Refreshing",
        "",
        "```bash",
        "python3 catalog/tools/catalog.py export <path-to-claude-plugins-dir>",
        "python3 catalog/tools/catalog.py build",
        "npm run format",
        "```",
        "",
        "`export` rewrites `inventory.json`. `builtin.json` is edited by hand, because built-in skills",
        "are not on disk. To add a plugin or built-in skill, give it a field in `catalog/tools/catalog.py`;",
        "`build` stops with a list of anything unmapped.",
        "",
    ]
    (CATALOG / "README.md").write_text("\n".join(idx), encoding="utf-8")
    print(f"built {len(rows)} field pages")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export")
    e.add_argument("plugins_dir")
    e.set_defaults(fn=cmd_export)
    b = sub.add_parser("build")
    b.set_defaults(fn=cmd_build)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
