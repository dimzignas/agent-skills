# Task Breakdown

One file per build phase: `docs/tasks-<project>-phase-<N>.md`. For phase > 1 it starts only after the architecture doc is re-confirmed (and version-bumped if it changed, unless the project's own versioning rule says otherwise), seeded by re-pitching the prior phase's Carry-over Log and its retrospective's "What to Change Next Phase", plus the findings scheduled for this phase. The prior phase's file stays as a historical record (never deleted); after Stage 13 its `Docs:` paths resolve via the SHA recorded in that phase's retrospective.

```markdown
# [Project] Task Breakdown & Parallel Execution Plan

> **Version:** X.Y.Z · **Last updated:** [date] · **Status:** Ready for assignment [note if some tasks are blocked pending a decision]

## How to Use This Document
Explain the per-task field structure (see below) and how AI-agent-assisted execution should use it. State the task-granularity rule explicitly, don't leave it implicit: **one task per page/feature surface, not per module, architecture section, or schema table**, and each task a vertical slice: it crosses every layer of its surface, is demoable alone, and fits one fresh agent context window: this keeps individual tasks easy to assign/reassign as real issue-tracker issues (GitHub/GitLab) later. If a later build phase supersedes this doc with a new one, restate this rule (and the Provenance convention below) in the new doc's own "How to Use" section. Do not assume it carries over by precedent alone.

## Phase Goal & Exit Criteria
Written and confirmed **before any task starts**; fixed for the phase (scope is negotiable, the goal is not).
- **Goal:** [1–2 sentences]
- **Exit criteria:** [checkable list, each a command or observable outcome]

## Task ID Provenance: What Moved Where
**Only needed once tasks have actually been renumbered or regrouped from an earlier draft** (a Stage 10 scope-correction, a track split/merge). Omit entirely on a first pass with no prior numbering to reconcile. A table: old ID → new ID → reason, so a reader (or an issue/PR referencing the old ID) can still find the task. Never silently renumber without this: a "Blocked by: T2-3" reference elsewhere in the doc or in an already-created tracker issue becomes silently wrong otherwise.

## Team Size Note (if parallelizing)
State explicitly how the plan degrades if fewer people are available than the number of tracks. Do not assume the ideal team size is guaranteed.

## Coordination Rules
Concrete, numbered rules: schema/shared-resource ownership, branch strategy, shared config/env-var pool, pre-commit/test gating, docs-per-task convention, standing security invariants.

## Phase 0 / Foundation (if there's a sequential prerequisite)
Tasks that block everything else. Exempt from the vertical-slice rules 1 and 2, but each still has an acceptance check. Keep this phase as small as responsibly possible.

## Track N: [Name]
**Owner:** [role/person, or "one person"]

### [task-id]: [Title]
- **Implements:** [section(s) of the architecture doc this builds]
- **Blocked by:** [task IDs or explicit conditions; state "none" explicitly if unblocked]
- **Acceptance check:** [a mechanically verifiable check, such as a command to run or a specific observable behavior, not "looks right"]
- **Interface contract:** [only if this task exposes something another track consumes: the exact shape, published before dependents need it. In a code project, place it at the highest existing seam; see the `codebase-design` skill]
- **Priority:** `must` (phase goal depends on it) or `nice`
- **Evidence:** *(only if this task states a value)* [each value and its source: a measurement, primary docs, or a decision with who and when. With no source, "unconfirmed", and list it under Blocked by. A provisional value the person accepted counts as a decision and does not block.]
- **Docs:** `docs/tasks/track-<N>-<slug>/<task-id>/`: track numbers restart each phase; Phase closeout deletes the track folders, so reuse doesn't collide.
- **Issue:** [real tracker issue number (GitHub `#n` / GitLab `#iid`), added once one exists; omit entirely before that point rather than leaving a placeholder that looks like a real reference]
- **Origin:** *(only if this task has no "Implements" mapping to any architecture doc section, e.g. added directly during a later planning stage.)* What triggered this task and when. Omit this field entirely for tasks that already trace back through "Implements" plus the Task Index below: adding it everywhere would duplicate what the index already gives.

(Repeat per task, per track.)

## Deferred / Shared Work
Anything not assigned to a track, picked up later, with its own blocked-by field.

## Sync Points
For each sync point: what must be true before it starts, what integration work happens there (not a rebuild), what gets merged/consolidated.

## Command Reference
The actual commands (existing or new) needed to build/test/verify, matching the project's real tooling, not a generic assumption.

## Carry-over Log
Empty until used. Only for tasks that passed the Carry-over Gate. Table: task → reason → phase goal unaffected (confirmation) → target phase → date. Target-phase work is re-pitched there, not auto-inherited.

## Task Index: Architecture Doc Cross-Reference
A table: architecture doc section → task ID(s) that implement it. Every section should appear at least once (or be explicitly marked deferred). Any task with no architecture-doc row here should have its own Origin field above: that is the signal for which tasks need it.

## Changelog
| Version | Date | Change |
|---|---|---|
```
