# Business-Process Skeleton

Only needed when architecture and real-world process are genuinely different, unanswered questions. Do not create this if the process is already fully specified elsewhere.

```markdown
# [Project] Business Process (Skeleton: Needs [Team/Stakeholder] Input)

> **Version:** 0.1.0 · **Last updated:** [date] · **Status:** Skeleton only: every section is an open question, not a decision

## Why This Document Exists
Name the gap explicitly: which existing docs cover architecture/implementation, and why none of them actually answer process questions.

## What's Already Defined Elsewhere (Not Repeated Here)
Point to the other docs for anything settled, so this doc doesn't duplicate or drift from them.

## Open Question Set N: [Topic]
Written as a questionnaire the named stakeholder can answer, async or in a meeting:
- **To / How the answers will be used:** who answers, and where the answers land.
- **Context:** one paragraph for a reader who was not in the planning session.
- **How to answer:** partial answers and "I don't know" are useful. Flag what is unsure instead of skipping it.
- Questions grouped by theme, the most important first. Each is one idea, never compound, with an empty answer stub (`>`) beneath it and a one-line *why this matters* only where the question could be misread.
- A closing **Anything else?** item.

**Do not answer them here.** If you find yourself writing a plausible default, stop: that is the failure mode this document exists to prevent. Do not add recommended answers either: they invite a "yes" that settles process nobody decided. This is the same discipline as Mechanism 6 (don't architect around an open item) applied to an entire document instead of a single decision.

## How to Use This Document
How answers should be captured as they land (update in place, or promote into the architecture doc), and which downstream tasks should not proceed past a stub until which question sets are resolved.

## Changelog
| Version | Date | Change |
|---|---|---|
```
