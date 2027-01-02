---
name: phase-closeout
description: Close a build phase, or log a learning during one. Use when all must tasks are closed or the phase is declared over, to compile a phase retrospective, to gate carry-overs, to triage the findings a phase left behind, or to promote a learning to the guidance file or an ADR.
---

# Phase closeout

Checks a phase against its goal, gates what carries over, compiles the retrospective, and only then resets and deletes the phase's working docs. Stage 13 of `blueprint`, usable without running it. Install the whole plugin: this skill links into `blueprint`'s references. The next phase's `tasks` breakdown cannot start until this gate passes.

## Entry

Every `must` task is closed, or the person explicitly declares the phase over.

## Exit gate

1. Each Phase Goal exit criterion is checked, pass or fail recorded.
2. Every unfinished task passed the [Carry-over Gate](#carry-over-gate) and sits in the Carry-over Log.
3. Every finding waiting for triage is decided. List them from the project's findings home, show them beside the carry-overs and open items, and let the person choose schedule, later or close for each ([Triage](../../tracking/issue-tracking/references/findings.md#triage)). None is left waiting.
4. The Phase Retrospective (`docs/retrospectives/phase-<N>.md`) is compiled from `docs/learnings.md` and the Completion Records. Every "What's left" item and unchecked live-verification box lands in its Outstanding section or is carried as an Open Item into the next phase. It records the pre-deletion commit SHA (`git show <sha>:docs/tasks/...` recovers any per-task doc). Before drafting, offer to commit any uncommitted per-task docs so that SHA exists. If the person declines, the draft records "no recovery SHA", and with no git it records "no git".
5. The person explicitly confirms the retrospective. Nothing is reset or deleted before this. After 3 unresolved redraft cycles, raise the [Checkpoint Signal](../blueprint/references/guideline.md#checkpoint-signal).
6. Only then: reset `docs/learnings.md` and delete the phase's per-task docs (`docs/tasks/track-*/`). Delete docs that are still uncommitted only with the person's explicit consent, given when they confirmed the retrospective. With no git, skip the deletion and record why. Never delete ADRs or `GLOSSARY.md`: they outlive the phase.
7. Sweep live docs for `docs/tasks/track-` references, as in [Stage 11](../blueprint/references/guideline.md#stage-11-final-consistency-sweep), and report the result. The historical task breakdown gets a one-line note pointing at the SHA. Tracker issue bodies may keep the dead path, since the retrospective records the SHA.
8. Promote durable rules to the agent-guidance file (call `agent-guidance`) and update its current-phase section.

Paths are defaults: use the recorded [doc layout](../blueprint/references/document-set.md#doc-layout) (this session's chat counts), and ask if none is recorded. Ask where the retrospective draft goes, unless already answered this session ([Draft location](../blueprint/references/document-set.md#draft-location)).

Templates: [phase-retrospective.md](templates/phase-retrospective.md), [learnings-log.md](templates/learnings-log.md). The Completion Record template belongs to [tasks](../tasks/templates/task-completion-record.md).

## Carry-over Gate

For planned tasks the phase did not finish. Something newly discovered is a finding, not a carry-over: it goes through gate 3.

A task with no Priority counts as `must`. A task leaves the phase only if its Priority is `nice`, or it is reclassified from `must` with a written reason confirming the phase goal still holds, or the person declares the goal missed, recorded as a failed exit criterion with the reason. Otherwise the phase is not done. Every carry-over goes into the task breakdown's Carry-over Log. Carried-over work is re-pitched in the next phase's `tasks` run, never auto-inherited: it competes for scope like any new work (Shape Up's circuit breaker).

## Learnings Promotion

During the phase, learnings go into `docs/learnings.md` and optionally a task's Completion Record. Promote a general learning when it is found, not at closeout:

- Rule-like: to the agent-guidance file (`CLAUDE.md` or `AGENTS.md`).
- A decision: to `decisions.md` or an ADR, through `domain-modeling` (the [ADR test](../blueprint/references/guideline.md#adr-significance-test) applies).
- Mechanically checkable: to a hook or check, not a guidance line.

Record the destination on the entry. Closeout compiles the log into the retrospective and resets it.

## Agent Environment (retrospective section)

The retrospective's optional "Agent Environment" section asks what in the project made the agents' work harder. Categories: navigation (finding things), automated checks (missing or slow), coding standards (unwritten or contradictory), guidance-file bloat, tool economy (wasted calls or output), no-ops (work that changed nothing), information access (facts an agent could not reach). A mechanical violation gets a deterministic check, not another guidance line.
