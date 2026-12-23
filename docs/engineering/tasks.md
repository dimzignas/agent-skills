# tasks

## What it does

Turns a confirmed architecture doc into a task breakdown for one build phase. It starts with a Phase Goal and exit criteria you confirm, then writes tasks as vertical slices: each crosses every layer of one surface, can be demonstrated alone, and fits one fresh agent context window. Every task has six fields: implements, blocked by, acceptance check, interface contract, priority and docs. A task that states a value, such as a limit or a timeout, also carries its source in an Evidence line. It does a real dependency analysis, maps every architecture section to a task in a Task Index, and records renumbered tasks in a Provenance table. It also holds the Task Completion Record template.

## When to reach for it

- You have a confirmed architecture doc and need work assigned or parallelized.
- You are starting phase 2 or later and need a fresh breakdown seeded from carry-overs.
- You finished a task and want its completion record written.

## Common questions

**Why vertical slices and not one task per layer?** A layer-by-layer task cannot be checked alone, so it blocks the next one. A slice has an acceptance check you can run the moment it lands.

**What are Foundation tasks?** Phase 0 work such as scaffolding or CI, which is horizontal by nature. They are exempt from the slice rules but still need an acceptance check.

**Does it create tracker issues?** No. It hands off to `issue-tracking`, which drafts a rollout plan and waits for your confirmation.

## It's working if

- The breakdown opens with a Phase Goal you confirmed.
- Every task has an acceptance check you could run today, and none passes only after another task lands.
- A task with a stated value shows its source, or is blocked because the value is unconfirmed.
- Every architecture section appears in the Task Index or is marked deferred.
