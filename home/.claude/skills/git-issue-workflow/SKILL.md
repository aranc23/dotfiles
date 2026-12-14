---
name: git-issue-workflow
description: Use when asked to resolve, fix, or implement an issue from GitHub, GitLab, or Gitea: inspect the issue, branch, implement, push, open a PR/MR, and comment back.
---

# Git Issue Workflow

Use this procedure when asked to resolve an issue on a forge (GitHub, GitLab, Gitea). Terms: GitHub/Gitea say "pull request (PR)", GitLab says "merge request (MR)". Use whichever the forge uses.

## 0. Identify the forge and tools
- Determine the forge from `git remote get-url origin` (github.com, gitlab host, or a Gitea/Forgejo host) or from the issue URL the user gave.
- Prefer the forge's MCP server tools for issue, PR/MR and comment operations. If no MCP server is available for that forge, fall back to its CLI (`gh`, `glab`, `tea`). If neither exists, say so and ask the user how to proceed.
- Detect the default branch instead of assuming a name:
  `git symbolic-ref --short refs/remotes/origin/HEAD | sed 's|^origin/||'`
  (fall back to `git remote show origin` if that fails).

## 1. Inspect the issue (forge tools)
- Fetch the issue details (title, body, labels, comments) before starting work, to confirm requirements and acceptance criteria.
- If the requirements are unclear or contradictory, ask the user before building.

## 2. Branch and implement (local shell)
Use the local git CLI:
```bash
git checkout <default-branch> && git pull --rebase
git checkout -b <type>/issue-<id>-<slug>
```
- `<type>` is `fix` for bug fixes and `feat` for features/enhancements.
- `<slug>` is a short kebab-case summary of the issue title.
- if the repo appears to be a puppet control repo, use _ (underscore) as a separator instead of / or - so it can be interpreted as an environment.
- Make edits locally. Then run the repo's linter and tests: on modified files and on the whole repo for the linter, and the full required test suite.
  - Find the commands in the repo's AGENTS.md/CLAUDE.md, README, CI config, or Makefile/Gemfile/package.json.
  - Example for Ruby repos: `bundle exec standardrb` and `bundle exec rspec`.
- Commit with standard git commits. Write clear messages that reference the issue.

## 3. Push to remote (local shell)
- Do NOT push commits through MCP. Push with the local git tool:
```bash
git push -u origin <branch-name>
```

## 4. Open the PR/MR (forge tools)
- Create the PR/MR with the forge's tools, targeting the default branch.
- Include a closing keyword in the description so the issue closes on merge:
  - GitHub / Gitea: `Resolves #<id>` (or `Closes #<id>`)
  - GitLab: `Closes #<id>` (or `Resolves #<id>`)
- Capture the resulting PR/MR number and URL.

## 5. Update the issue thread (forge tools)
Post a comment on the original issue (e.g. `create_issue_comment` or the forge's equivalent) with:
- The branch name pushed.
- A summary of key architectural or code changes.
- A link to the created PR/MR.

## Finish
Report to the user: the branch, the PR/MR link, and whether lint and tests passed. Mention any step skipped or any deviation from this procedure.
