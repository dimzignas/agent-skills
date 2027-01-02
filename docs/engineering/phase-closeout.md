# phase-closeout

## What it does

Closes a build phase in order. It checks each exit criterion, gates every unfinished task through the Carry-over Gate, asks you to decide on every finding still waiting, compiles a retrospective from the learnings log and the completion records, waits for your confirmation, and only then resets the learnings log and deletes the phase's per-task docs. It records the pre-deletion commit SHA so any deleted doc can be recovered. During a phase it also promotes learnings: rule-like ones to the guidance file, decisions to an ADR, checkable ones to a hook or check. The retrospective has an optional Agent Environment section for what made the agents' work harder.

## When to reach for it

- Every `must` task is closed, or you declare the phase over.
- A learning came up mid-phase that other tasks need now.

## Example prompts

> Phase 1 is done. Close it out.

> We are stopping phase 2 early. Declare it over and show me what carries over.

> We learned that the staging API rejects batches over 100. Log it where the other tasks will see it.

## Common questions

**Why can unfinished work not simply roll over?** A `must` task carries over only with a written reason that the phase goal still holds. Carried work is re-pitched next phase and competes for scope like new work.

**What is the difference between a carry-over and a finding?** A carry-over is a planned task you did not finish. A finding is something you discovered along the way. Both are decided here, side by side, and a finding can be scheduled, left for later with a reason, or closed.

**Is anything deleted before I confirm?** No. Reset and deletion come after your explicit confirmation of the retrospective.

## It's working if

- The retrospective lists every "What's left" item and unchecked live-verification box as resolved or carried.
- No finding from the phase is left undecided.
- It records a commit SHA, and no live doc still points at a deleted task path.
- The next phase's breakdown cannot start until closeout passes.
