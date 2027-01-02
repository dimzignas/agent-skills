# Phase Retrospective

Produced by the `phase-closeout` skill at `docs/retrospectives/phase-<N>.md`. Supersedes the phase's per-task docs. Draft, confirm, *then* reset `docs/learnings.md` and delete the per-task docs. The recorded commit SHA is the backup.

```markdown
# Phase [N] Retrospective

> **Version:** X.Y.Z · **Last updated:** [date] · **Status:** [Draft / Confirmed]

## Goal Met?
[Yes / Partially / No: one paragraph, against the Phase Goal verbatim]

## Exit Criteria Results
| Criterion | Result | Evidence |

## Shipped Tasks
| Task | Summary | Verification (from its Completion Record) |

## Carry-overs
| Task | Reason | Goal-unaffected confirmation | Target phase |

## Outstanding from Shipped Tasks / Open Items
Every Completion Record "What's left" item and unchecked live-verification checkbox, resolved here or carried as an Open Item into Phase [N+1].
| Item | Source task | Resolution / carried to |

## Findings Triaged
Every finding that was waiting for triage at closeout. None is left undecided.
| Finding | Type | Decision (schedule, later, close) | Reason, and target phase if scheduled |
|---|---|---|---|

## Per-Task Docs Archive
Pre-deletion commit: `<sha>`: `git show <sha>:docs/tasks/track-<N>-<slug>/<task-id>/...` recovers any deleted doc.

## Promoted Learnings
| Learning | Promoted to |

## Decisions / Gaps Resolved
[Each with where it now lives]

## What to Change Next Phase

## Agent Environment (optional)
What made agents' work harder this phase, by category: navigation, automated checks, coding standards, guidance-file bloat, tool economy, no-ops, information access. Each item names a fix. A mechanical violation gets a check, not another guidance line.

| Category | Finding | Fix |
|---|---|---|

## Changelog
| Version | Date | Change |
|---|---|---|
```
