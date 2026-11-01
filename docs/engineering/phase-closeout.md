# phase-closeout

## What it does

Closes a build phase in order. It checks each exit criterion, gates every unfinished task through the Carry-over Gate, compiles a retrospective from the learnings log and the completion records, waits for your confirmation, and only then resets the learnings log and deletes the phase's per-task docs. It records the pre-deletion commit SHA so any deleted doc can be recovered. During a phase it also promotes learnings: rule-like ones to the guidance file, decisions to an ADR, checkable ones to a hook or check. The retrospective has an optional Agent Environment section for what made the agents' work harder.

## When to reach for it

- Every `must` task is closed, or you declare the phase over.
- A learning came up mid-phase that other tasks need now.

## Common questions

**Why can unfinished work not simply roll over?** A `must` task carries over only with a written reason that the phase goal still holds. Carried work is re-pitched next phase and competes for scope like new work.

**Is anything deleted before I confirm?** No. Reset and deletion come after your explicit confirmation of the retrospective.

## It's working if

- The retrospective lists every "What's left" item and unchecked live-verification box as resolved or carried.
- It records a commit SHA, and no live doc still points at a deleted task path.
- The next phase's breakdown cannot start until closeout passes.
