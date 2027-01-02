# Task Completion Record

**Not part of the planning session's own document set**: it is generated once per task, during implementation, after the planning session has already produced the Task Breakdown that task came from. Listed here because it's a real, reusable artifact type worth having a shape for, and because it follows the same draft-then-confirm rule as every other document in this set: present it, get confirmation, then commit. Never write it straight to disk unreviewed.

Lives at the task's own doc path (the Task Breakdown's `Docs:` field), short and factual: this is a record of what actually happened, not a second planning document.

```markdown
# [task-id]: [Title]

**Status:** [Code done / Done / Blocked on X, plus what is actually still outstanding, if anything]

## What changed
Per file/area touched: what was added or changed and why, in enough detail that someone reading only this (not the diff) understands the shape of the change.

## Verification done
The actual checks run: test suite output, manual verification steps, what was confirmed and how. Not "should work."

## What's left
Anything the task's own acceptance check flagged as deferred (e.g. a live/manual-only check that needs real credentials not yet available): explicit, not silently dropped. State plainly if there's genuinely nothing left.

## Findings (optional)
- [what was discovered outside this task]: [issue number, `docs/findings.md`, or dropped with the reason]

## Learnings (optional)
- [learning]: promoted to [agent-guidance file (CLAUDE.md/AGENTS.md) / decisions.md / ADR-n / docs/learnings.md] | task-local
```
