# tasks

## What it does

Turns a confirmed architecture doc into a task breakdown for one build phase, or a confirmed spec into a short breakdown for one feature. For a phase, it starts with a Phase Goal and exit criteria you confirm, then writes tasks as vertical slices: each crosses every layer of one surface, can be demonstrated alone, and fits one fresh agent context window. Every task has six fields: implements, blocked by, acceptance check, interface contract, priority and docs. A task that states a value, such as a limit or a timeout, also carries its source in an Evidence line. It does a real dependency analysis, maps every architecture section to a task in a Task Index, and records renumbered tasks in a Provenance table. It also holds the Task Completion Record template.

## When to reach for it

- You have a confirmed architecture doc and need work assigned or parallelized.
- You have a confirmed spec for one feature.
- A change makes tasks you have not built yet wrong.
- You are starting phase 2 or later and need a fresh breakdown seeded from carry-overs.
- You finished a task and want its completion record written.

## Example prompts

> Break `docs/architecture.md` into tasks for phase 1. Two people will work on it.

> Break the CSV export spec into tasks.

> The storage limit changed to 2 GB. Update the tasks we have not built yet.

> Write the completion record for T1-3.

## Common questions

**Why vertical slices and not one task per layer?** A layer-by-layer task cannot be checked alone, so it blocks the next one. A slice has an acceptance check you can run the moment it lands.

**What are Foundation tasks?** Phase 0 work such as scaffolding or CI, which is horizontal by nature. They are exempt from the slice rules but still need an acceptance check.

**What is different for a single feature?** The file is shorter: no phases, tracks or closeout. Tasks map to the spec's user stories instead of architecture sections. The six fields and the slice rules stay the same. If the feature belongs to the current phase, its tasks can go into that breakdown instead. When the feature is done, the spec's issue is closed, and you are offered a triage of any findings still waiting.

**Does it create tracker issues?** No. It hands off to `issue-tracking`, which drafts a rollout plan and waits for your confirmation.

## It's working if

- The breakdown opens with a Phase Goal you confirmed.
- Every task has an acceptance check you could run today, and none passes only after another task lands.
- A task with a stated value shows its source, or is blocked because the value is unconfirmed.
- Every architecture section appears in the Task Index, or every user story in the Story Index, or is marked deferred.
