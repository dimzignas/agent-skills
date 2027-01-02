# issue-tracking

## What it does

Applies one set of conventions whenever an agent creates or edits an issue or a PR/MR on GitHub or GitLab. It confirms the host first (and the tier on GitLab), then enforces seven rules: labels and milestone at creation, real parent and blocking links instead of plain text, an unchecked checkbox for any deferred live check, `Closes #<n>` with its default-branch caveat, one issue per change request, a live check of blockers before closing, and no closing before the merge. Host-specific commands live in `references/github.md` and `references/gitlab.md`. It also holds the rules for findings, the rollout plan for turning a task breakdown into real issues, and ready-made templates for tasks, bugs, feature requests and PRs/MRs.

## When to reach for it

- You ask for an issue or PR/MR to be created or edited.
- You discovered a bug, gap or idea while doing something else, or want to decide on the ones waiting.
- You want a parent, sub-issue or blocking relationship added.
- You want a task breakdown turned into tracker issues. The skill drafts a rollout plan and waits for your confirmation before creating anything.
- You want issue or PR/MR templates in a project. The skill fills them with the project's own commands and labels, and shows them before writing.

## Labels

Two questions, two kinds of label. **What is it?** One of `task`, `bug` or `enhancement`. **Has someone decided on it?** `needs-triage` until you do, or `later` if you postpone it. A project that already tells types apart another way keeps its own. Missing labels are created only after your OK.

## Findings

A finding is anything you discover while doing other work. It is captured now and decided later, so an open one is not a promise to build.

Each project keeps them in one place: issues labelled `needs-triage` by default, or `docs/findings.md` without a tracker. One line in the guidance file says which, so every new session knows. For each finding you choose to schedule it, leave it for later with a reason, or close it.

When one task solves several findings, they become children of that task and close with its PR. One that the PR did not solve stays open and waits for triage again. See [Findings while you build](../walkthroughs.md#findings-while-you-build).

## Templates

One Markdown set serves both hosts. The skill adds GitHub's header, or GitLab's quick actions for labels and milestones.

The task and PR/MR templates have an Evidence section. Each stated value, such as a limit or a timeout, names where it comes from: a measurement, primary docs, or a decision with who made it and when. A value with no source is marked "unconfirmed".

## Example prompts

> Create an issue for the login timeout bug we just found.

> Draft the rollout plan to turn phase 1 into GitLab issues.

> Turn the CSV export tasks into GitHub issues, with a milestone.

> Show me the findings waiting for triage, with a recommendation for each.

> Add issue and PR templates to this repo.

## Common questions

**How big is the rollout for one small feature?** Small. A feature breakdown gets a light rollout: type and priority labels, real links, and a milestone only if you want one. The plan is shown in chat.

**Does it replace my existing templates?** No. It offers only what is missing.

**Why not GitHub's YAML issue forms?** They can require fields, but GitLab has no equivalent, so there would be two sets to maintain.

**Does it work on Gitea, Forgejo, Bitbucket or Jira?** No. It says so instead of forcing them into the GitHub or GitLab branch.

**Why does it keep checklist lines when it creates real links?** The text is the human-readable summary. The real link is what makes status live and queryable. On GitLab Free there is no blocking link, so the text stays authoritative and the plan says so.

**Why does the issue stay open after my PR merges?** `Closes #<n>` only fires on merge into the default branch. For any other branch, the agent closes the issue by hand after the merge and comments which change request did it.

## It's working if

- Every new issue has labels and a milestone from the start, except a waiting finding, which gets its milestone when you schedule it.
- Sub-issue counts or linked-issue rows show up on the host, not only checklist lines.
- A change request closing an issue says `Closes #<n>`, and no issue closes before its merge.
- A stated value in an issue or PR/MR has a source, or says "unconfirmed".
- A rollout plan appears and waits for your confirmation before any issue is created.
