---
name: tasks
description: Turn a confirmed architecture doc or feature spec into a task breakdown that several people or agents can execute in parallel. Use to break an architecture or a spec into tasks, split work across people or agents, start a new phase's breakdown, update unbuilt tasks after a change, or write a task completion record.
---

# Tasks

Produces one task breakdown per build phase, or a shorter one per [feature spec](#from-a-spec). A phase breakdown has a confirmed Phase Goal, vertical-slice tasks with six fields each, real dependency analysis, and a Task Index that maps every architecture section to a task. Stack-agnostic. Stage 8 of `blueprint`, usable without running it when an architecture doc or a spec exists. Install the whole plugin: this skill links into `blueprint`'s references.

## Entry

The person has explicitly confirmed the source: the architecture doc, or the spec of one feature. "Stable" does not count. For a spec, read [From a spec](#from-a-spec): it replaces the phase conditions below.

With neither, run the [routing test](../blueprint/references/routing.md) to find which one the work needs.

For phase > 1 also:

- The previous phase passed its closeout (`phase-closeout`).
- The architecture doc is re-confirmed. If it changed, it is also version-bumped with a Changelog row, unless the project's own versioning rule says otherwise.
- A new file `docs/tasks-<project>-phase-<N>.md` is started. The prior phase's file stays as a historical record.
- Seed the new file by re-pitching the prior phase's Carry-over Log and its retrospective's "What to Change Next Phase", plus the findings scheduled for this phase, each with its issue number. Look again at the ones marked `later`. Nothing is auto-inherited ([Carry-over Gate](../phase-closeout/SKILL.md#carry-over-gate)).

## Exit gate

- The breakdown opens with a Phase Goal & Exit Criteria section, confirmed before any task starts.
- Every task has the six fields: implements, blocked by, acceptance check, interface contract, priority (`must` or `nice`), docs.
- A task that states a value (limit, timeout, size, threshold, version) carries its source in an Evidence line, copied from the architecture doc where it has one. A provisional value the person accepted counts as a decision and does not block. A task that depends on an unconfirmed value stays blocked ([Values carry evidence](../blueprint/references/document-set.md#universal-conventions)).
- Every architecture doc section maps to at least one task or is marked deferred (Task Index).
- Dependency analysis is real: what actually blocks what, never existing groups relabeled "Person 1/2/3".
- A task with no clean mapping to an architecture section has its own Origin field ([Mechanism 1](../blueprint/references/guideline.md#mechanism-1-lightweight-requirements-traceability)).
- A renumbered or regrouped task has a Task ID Provenance row (old ID, new ID, reason). Never renumber silently: a reference to the old ID in a doc or an earlier tracker issue would go stale.
- The draft passed the [Pre-Send Verification Pass](../blueprint/references/guideline.md#pre-send-verification-pass-mechanism-2--3) and the person confirmed it. After 3 unresolved redraft cycles, raise the [Checkpoint Signal](../blueprint/references/guideline.md#checkpoint-signal).

Paths are defaults: use the recorded [doc layout](../blueprint/references/document-set.md#doc-layout) (this session's chat counts), and ask if none is recorded. Ask where the draft goes, unless already answered this session ([Draft location](../blueprint/references/document-set.md#draft-location)).

Template: [templates/task-breakdown.md](templates/task-breakdown.md). Document conventions (metadata block, Changelog, semantic versioning): [document-set.md](../blueprint/references/document-set.md#universal-conventions).

## From a spec

For one feature with a confirmed spec. Ask where its tasks go: into the current phase's breakdown when the feature belongs to that phase, or a file of its own, `docs/tasks-<feature>.md`, from [templates/feature-breakdown.md](templates/feature-breakdown.md).

The six fields, the vertical-slice rules and the exit gate apply, read this way:

- **Goal:** the spec's Solution, with exit criteria a command or an observation can check. Confirmed before any task starts.
- **Implements:** the user stories (by number) and implementation decisions the task builds.
- **Mapping:** every user story is in the Story Index, with a task or marked deferred. In a phase breakdown, put the feature's Story Index under the Task Index.
- **Open questions:** each blocks the tasks that depend on it. An answer goes into the spec first, after an OK, then into the tasks.
- **Acceptance check:** uses the test seams agreed in the spec.

A feature file has no tracks, phase conditions or `phase-closeout`. It is done when every `must` task is closed and each exit criterion is checked. Then set its status line, close the spec's issue if it was published as one, and offer to [triage](../../tracking/issue-tracking/references/findings.md#triage) the findings still waiting. A feature added to a phase breakdown closes with that phase.

## Changing unbuilt tasks

When something makes unbuilt tasks wrong, including a correction that `blueprint` or a spec edit has just settled, show each affected task as keep, revise or drop with the reason, and wait for an OK. Then edit the breakdown, add its Changelog row if it has one, and update the tracker issues through `issue-tracking`. Tasks already built stay as they are: a change to those is a new task.

## Vertical-slice rules

A task is a vertical slice: it crosses every layer of one surface and is finished when that surface works.

1. **One surface per task.** The project's granularity rule picks the surface (default: one page or feature surface, never a module, architecture section or schema table). The slice rule then says the task crosses every layer of that surface.
2. **Demoable alone.** The acceptance check exercises the surface end to end, by a command or an observable behavior. A check that needs a task not listed in Blocked by means the slice is cut wrong. Expand, migrate and contract steps (rule 5) are checked by "the system still works" instead of a one-surface demo.
3. **Fits one fresh context window.** If one agent could not hold the task in a fresh context, split it by behavior within the surface, never by layer.
4. **Prefactoring first.** A change that makes the slice easy but is not part of it becomes its own earlier task, listed in the slice's Blocked by.
5. **Wide refactors use expand-contract.** Split into expand (add the new path beside the old), migrate (move callers, in slices), contract (remove the old). Each step is a task and keeps the system working.
6. **Shared pieces.** Something two surfaces both need is a Foundation or prefactoring task, not a copy in each slice.

How the rules constrain the six fields:

| Field | Constraint |
|---|---|
| Implements | Names one surface and its architecture sections |
| Blocked by | Lists prefactoring and expand-contract predecessors; "none" stated explicitly |
| Acceptance check | Demoable alone, mechanically verifiable |
| Interface contract | Only when another track consumes the surface; published before dependents need it |
| Priority, Docs | No slice constraint |

**Foundation tasks are exempt** from rules 1 and 2. Phase 0 work (scaffolding, CI, shared schema ownership) is horizontal by nature. Keep Foundation small, give each task an acceptance check, and let nothing else wait on more of it than needed.

## Task completion record

Written per task during implementation, outside the planning arc: [templates/task-completion-record.md](templates/task-completion-record.md). A record's "What's left" items and unchecked live-verification boxes feed the phase retrospective.

## Tracker issues

To turn tasks into real issues, call `issue-tracking` and follow its [rollout plan](../../tracking/issue-tracking/references/rollout-plan.md). Do not run `gh issue create` or `glab issue create` from this skill.
