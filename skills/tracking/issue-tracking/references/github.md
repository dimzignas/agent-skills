# GitHub

Commands use `gh`. Verified 2026-09; re-check `--help` before running, the CLI moves fast. `:owner/:repo` resolves from the current repo in `gh api`. Issues are referenced by `#<number>`.

## Labels and milestones

- List: `gh label list`, `gh api repos/:owner/:repo/milestones`.
- Create a label: `gh label create "<name>" --color <hex> --description "<text>"`.
- Create a milestone: `gh api repos/:owner/:repo/milestones -f title="<title>"` (there is no `gh milestone` command).

## Create or edit an issue

- Create: `gh issue create --title "<t>" --body-file <f> --label <l> --milestone "<m>"`.
- Edit: `gh issue edit <n> ...`.
- Findings waiting for triage: `gh issue list --label needs-triage --state open --limit 200`. Postponed ones: the same with `--label later`.
- Close as a duplicate: `gh issue close <n> --duplicate-of <kept-n>`. On an older `gh` without that flag, comment `Duplicate of #<kept-n>` and close it.

## Real links

Both calls take the issue's **database id**, not its number: `gh api repos/:owner/:repo/issues/<n> --jq '.id'`.

- **Sub-issue** (parent and child): `gh api --method POST repos/:owner/:repo/issues/<parent>/sub_issues -F sub_issue_id=<child-database-id>` (`-F`, not `-f`: the field is an integer), or the `sub_issue_write` MCP tool. Without it, `has_parent`, `has_children` and the sub-issue count stay empty.
- **Blocking** (issue dependency, separate from sub-issues): `gh api --method POST repos/:owner/:repo/issues/<blocked>/dependencies/blocked_by -F issue_id=<blocker-database-id>`. Use `-F`, not `-f`: the field is typed. Verify against the current REST docs before running. The issue shows as blocked until the blocker closes.

## Closing

- Keywords: `Closes`, `Fixes` or `Resolves #<n>` in the PR body or a commit.
- Default branch: `gh repo view --json defaultBranchRef`. A PR merged into a non-default branch (for example `dev`, ahead of a `main` used only for production promotion) does not auto-close its issue, even with a correct keyword.
- A literal `- [ ] #<n>` line in a tracking issue auto-ticks when that issue closes. Descriptive text does not.

## Templates

Check first: `find .github -type f`, and look for `pull_request_template.*` in the repo root and `docs/`, in any letter case. Issue templates live in `.github/ISSUE_TEMPLATE/` as `*.md` or `*.yml` (structured forms). The PR template is `.github/pull_request_template.md`. Its closing reminder is `Closes #<n>`.

Write the [shared templates](../SKILL.md#templates) as `task.md`, `bug_report.md` and `feature_request.md` in the issue template folder, and `change-request.md` as the PR template. Each issue template starts with this header, and the PR template has none:

```yaml
---
name: Bug report
about: Something does not work as expected
title: ""
labels: bug
assignees: ""
---
```

Default only the labels every issue of that type shares. A `phase:<N>` default needs an update at each new phase. `gh issue create --body` skips the template, so an agent fills in the same sections itself.
