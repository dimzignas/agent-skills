---
name: issue-tracking
description: Conventions for creating or updating issues and PRs/MRs on GitHub or GitLab: labels and milestone at creation, real sub-issue and blocking links, live-verification checkboxes, the Closes keyword and its default-branch caveat, one issue per PR, verifying blockers before closing. Use whenever creating or editing an issue or PR/MR, or turning a task breakdown into tracker issues.
---

# Issue Tracking

PR on GitHub, MR on GitLab: **change request** below means either.

## Host first

Confirm the host before any command; never default to GitHub. Run `git remote -v`: `github.com` is GitHub, `gitlab.com` is GitLab. For a self-hosted domain, check `gh auth status` or `glab auth status` against that hostname, or ask. Gitea, Forgejo, Bitbucket and Jira are out of scope: say so.

Then read the host file for commands and tier facts:

- GitHub: [references/github.md](references/github.md)
- GitLab: [references/gitlab.md](references/gitlab.md) (its first rule is the tier check: Free and Premium offer different links)

## Rules

1. **Labels and milestone at creation.** Pick from what exists. Flag a missing one instead of leaving the issue or change request unlabeled, or inventing a label ad hoc.
2. **Parent and `Blocked by` become real links**, with the text kept as the human-readable summary. A `- [ ] #<n>` checklist line and a `**Blocked by:** #<n>` line are plain markdown: they create no queryable relation and never update. Where the host or tier offers no real link, say so and treat the text as authoritative.
3. **A deferred live check gets a checkbox.** When a task's acceptance check includes a manual or live step that cannot run yet (real credentials, a live service, hardware), put a literal unchecked `- [ ] <the step>` on its issue. A note in a linked doc is easy to miss. Tick it by hand when the step runs; nothing automates it.
4. **A change request implementing a tracked issue says `Closes #<n>`.** It auto-closes the issue only on merge into the repo's default branch. Look the branch up, never assume `main`. After a merge into any other branch, close the issue by hand and comment which change request did it.
5. **One change request closes one issue.** To bundle, say so in the description and list every issue it closes. Each extra issue needs its own dependency chain satisfied.
6. **Check blockers against live state** before writing `Closes #<n>`, merging a change request that closes an issue, or closing one by hand. Open each blocker named in the issue's `Blocked by` and confirm it is closed or merged: another task issue, an external deliverable that has shipped and is reachable, or an interface that has landed, not only been proposed.
7. **Close only after the merge.** While the change request is open, in review or unmerged, its issue stays open, even when the work looks finished locally.

## Rolling tasks out as issues

When a confirmed task breakdown becomes real issues, draft and confirm a rollout plan first. Creating dozens of issues is visible and hard to reverse. Follow [references/rollout-plan.md](references/rollout-plan.md).
