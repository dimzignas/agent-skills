# Feature Breakdown

One file per feature with a confirmed spec: `docs/tasks-<feature>.md`. For a whole build phase use [task-breakdown.md](task-breakdown.md). Omit a section with nothing in it, except Story Index.

```markdown
# [Feature] Task Breakdown

> **Status:** Draft, Confirmed [date] or Done [date] · **Spec:** [path or issue number]

## Goal & Exit Criteria
Confirmed before any task starts.
- **Goal:** [1 or 2 sentences, from the spec's Solution]
- **Exit criteria:** [checkable list, each a command or observable outcome]

## Tasks

### [feature-slug]-1: [Title]
- **Implements:** [user stories by number, and the implementation decisions this builds]
- **Blocked by:** [task IDs, an open question from the spec, or "none"]
- **Acceptance check:** [a command to run or a behaviour to observe, at a test seam the spec names]
- **Interface contract:** [only if another task consumes what this exposes: the exact shape]
- **Priority:** `must` (the goal depends on it) or `nice`
- **Evidence:** *(only if this task states a value)* [each value and its source, or "unconfirmed", then also listed under Blocked by]
- **Docs:** `docs/tasks/<feature-slug>/<task-id>/`
- **Issue:** [tracker issue number, added once one exists]

(Repeat per task.)

## Deferred
[Stories or tasks left out for now, each with the reason and where it went]

## Story Index
| User story | Task |
|---|---|
| [number and short name] | [task ID, or "deferred"] |
```
