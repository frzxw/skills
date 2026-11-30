#!/usr/bin/env bash
# Apply the repository settings that live on GitHub rather than in the tree.
# Run once with the GitHub CLI signed in as a repository admin:  bash tools/github-setup.sh
set -euo pipefail
repo="${1:-frzxw/skills}"

gh repo edit "$repo" \
  --description "Claude skills and plugins by field: video, 3D, animation, engineering, UI design, writing. 157 skills, each with evals and a recorded source and license." \
  --homepage "https://github.com/$repo#readme" \
  --enable-issues --enable-discussions --enable-wiki=false --enable-projects=false \
  --delete-branch-on-merge --enable-squash-merge --enable-rebase-merge --enable-merge-commit=false \
  --enable-auto-merge

for t in agent-skills claude-code claude-code-plugin claude-skills plugin-marketplace skill-evals \
  video-production blender threejs llm; do
  gh repo edit "$repo" --add-topic "$t"
done

# Labels: one per plugin, plus the area labels the labeler and release notes use.
label() { gh label create "$1" --color "$2" --description "$3" --force --repo "$repo"; }
for p in plugins/*/; do n=$(basename "$p"); label "plugin: $n" 1d76db "Changes to the $n plugin"; done
label skill 0e8a16 "New or changed skill"
label evals fbca04 "Evals and test prompts"
label provenance 5319e7 "Source or license tracking"
label vendored c5def5 "Upstream copy"
label ci ededed "CI and tooling"
label skip-changelog ffffff "Leave out of release notes"

# Security features.
gh api -X PUT "repos/$repo/vulnerability-alerts"
gh api -X PUT "repos/$repo/automated-security-fixes"
gh api -X PUT "repos/$repo/private-vulnerability-reporting"
gh api -X PATCH "repos/$repo" --input - <<'JSON'
{"security_and_analysis":{"secret_scanning":{"status":"enabled"},"secret_scanning_push_protection":{"status":"enabled"}}}
JSON

# Ruleset for main. Import it only after Actions runs, or the required checks block every merge.
for r in main develop; do gh api -X POST "repos/$repo/rulesets" --input ".github/rulesets/$r.json"; done

# Allow Actions to open the release pull request.
gh api -X PUT "repos/$repo/actions/permissions/workflow" -f default_workflow_permissions=read \
  -F can_approve_pull_request_reviews=true
