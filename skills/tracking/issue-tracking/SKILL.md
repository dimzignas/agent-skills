---
name: issue-tracking
description: Conventions for creating or updating issues and PRs/MRs on GitHub or GitLab: labels and milestone at creation, real sub-issue and blocking links, live-verification checkboxes, the Closes keyword and its default-branch caveat, one issue per PR, verifying blockers before closing. Use whenever creating or editing an issue or PR/MR, adding issue or PR/MR templates to a repo, or turning a task breakdown into tracker issues.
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
6. **Check blockers against live state** before writing `Closes #<n>`, merging a change request that closes an issue, or closing one by hand. Open each blocker named in the issue's `Blocked by` and confirm it is closed or merged: another task issue, an external deliverable that has shipped and is reachable, an interface that has landed, not only been proposed, or a value that now has a source.
7. **Close only after the merge.** While the change request is open, in review or unmerged, its issue stays open, even when the work looks finished locally.

## Templates

When the person asks for issue or change request templates, or a rollout reaches that step:

1. Look for existing ones, at the paths in the host file. Never overwrite one. Offer to add only what is missing.
2. Start from [task.md](templates/task.md), [bug-report.md](templates/bug-report.md), [feature-request.md](templates/feature-request.md) and [change-request.md](templates/change-request.md). Skip `task.md` if the project has no task breakdown.
3. Replace every `{{...}}` from the repo: the task breakdown path (as a pattern that holds for every phase, such as `docs/tasks-<project>-phase-<N>.md`), environment fields such as the runtime version, and test-plan checks as `- [ ]` lines with the project's real commands. Drop a line with nothing to fill in, and never guess a command.
4. Add the host's header or quick actions, per the host file. Use only labels and milestones that exist.
5. Show the filled files and wait for an OK before writing them.

**Values need a source.** In an issue or change request, a stated value (limit, timeout, size, threshold, version) names its evidence: a measurement, primary docs, or a decision with who made it and when. Copy the source from the task breakdown when it has one. With no source, write "unconfirmed", never a plausible-looking justification. A provisional value the person accepted counts as a decision and does not block.

## Rolling tasks out as issues

When a confirmed task breakdown becomes real issues, draft and confirm a rollout plan first. A single feature takes the [light rollout](references/rollout-plan.md#light-rollout). Creating dozens of issues is visible and hard to reverse. Follow [references/rollout-plan.md](references/rollout-plan.md).
