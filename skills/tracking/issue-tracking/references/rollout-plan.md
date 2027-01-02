# Rollout plan

Turns a confirmed task breakdown into real tracker issues. Draft the plan, get it confirmed, then run it: each block is a real, visible, hard-to-reverse action on the repo.

Applies only when tasks will be represented as real issues. Not every project wants task-level issues. Skip the plan otherwise.

For a feature breakdown made from a spec, use the [light rollout](#light-rollout) instead of the full steps.

The task breakdown stays the source of truth. Re-derive from it when it changes, so the plan and the tracker do not drift apart.

## Before drafting

- Confirm the host and, on GitLab, the tier, as in [SKILL.md](../SKILL.md#host-first). Record how it was confirmed.
- Read the host file for every command: [github.md](github.md), [gitlab.md](gitlab.md).
- Check whether issue and change-request templates already exist (step 9).

## Steps

1. **Labels and milestones first**, so issues carry them from creation. Labels: `phase:<N>` (one per phase, persists), `track:<M>-<slug>` (short, restarts per phase, description "Build Phase N Track M"), `priority:must` and `priority:nice`. Every task issue gets all three, plus its [type label](../SKILL.md#labels). Milestones, for example one per phase, are optional.
2. **Create every task issue**, in any order. A task whose `Issue` field is already filled, such as a scheduled finding, has its issue: update that one (labels, body, links) and create none. The body follows [task.md](../templates/task.md): the task's six fields (implements, blocked by, acceptance check, interface contract, priority, docs), plus its optional sections where they apply. Fill every placeholder and drop the guidance comments. Record each real number: `#<number>` on GitHub, the `#<iid>` on GitLab (plus the global `id` when epics are in play).
3. **Create one tracking issue per track.** The body is a checklist of literal `- [ ] #<real-number>` lines, real references and not descriptive text.
4. **Link each task issue to its track as a real relation**, not only the checklist line. Use the host's parent link: [GitHub sub-issue](github.md#real-links), or on GitLab an epic (Premium and Ultimate) or `relates_to` links ([GitLab links](gitlab.md#real-links)). State plainly in the plan where no rollup exists.
5. **Wire each `Blocked by` as a real blocking link**, per the host file. Where the tier has none (GitLab Free), use `relates_to` plus the text, and say that blocking status must be checked by hand. A blocker with no issue, such as an unconfirmed value, stays as text.
6. **Rewrite each issue's `Blocked by` text** to real issue numbers once they exist (`gh issue edit` or `glab issue update --description-file`).
7. **Write each real issue number back** into the task breakdown's `Issue` field.
8. **Keep the checklist and text too.** They are the human-readable summary. The real relations make status live and queryable.
9. **Scaffold missing templates.** Check first, never assume. They make an issue or change request filed by hand through the host UI match the shape an agent would create. Follow [Templates](../SKILL.md#templates), which holds the ready-made files. Template paths and the default-label mechanism are in the host files. Skip this step for a project that does not use its host's tracker for tasks.

## Light rollout

For one feature, with no phase or tracks. Show the plan in chat, with no plan document: every issue title, its labels, its blockers, and any label or milestone to create. Wait for an OK, then run it.

1. **Labels:** the [type label](../SKILL.md#labels) and `priority:must` or `priority:nice`. No `phase:` or `track:` label. Create a missing one only if the plan listed it.
2. **Milestone:** only if the person wants one.
3. **Parent:** the spec's own issue, when the spec was published as one, linked for real (step 4 above). Otherwise none. No tracking issue either way.
4. **Issues, links and text:** steps 2 and 5 to 8 above, unchanged.

## Plan document template

```markdown
# [Project] Issue Tracker Rollout Plan ([GitHub | GitLab], tier: [Free | Premium | Ultimate])

> **Version:** X.Y.Z · **Last updated:** [date] · **Status:** [Not yet run | Executed for tracks N-M, see status block]

## What This Is
Ready-to-run [`gh` | `glab`] commands that turn the task breakdown's tasks into real issues, one per task, plus one tracking issue per track (on GitLab Premium or Ultimate, optionally an epic). The task breakdown stays the source of truth.

## How to Use This Document
0. **Host confirmed as:** [GitHub | GitLab (tier)], via [git remote | user confirmation]. Every command below is for that host only.
1-9. The steps above, host-specific.

## Setup: Milestones & Labels
[commands]

## Setup: Issue & PR/MR Templates
[the filled template files, once confirmed]

## Per-Track Tracking Issues
[commands, plus a "Done, [date]" status block recording real numbers once run]

## Track N: [Name]
[one create command per task, body = task.md, filled, labels = type, phase, track and priority, then that task's blocking-link command]

## Changelog
| Version | Date | Change |
|---|---|---|
```
