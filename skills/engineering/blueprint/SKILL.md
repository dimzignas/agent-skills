---
name: blueprint
description: Gated planning session from rough idea to architecture doc, then hand-offs to task breakdown, agent guidance and phase closeout. Use to plan or redesign a backend or system architecture, start a project from a vague idea, or compile an architecture discussion into docs.
---

# Blueprint

Process and formatting for taking a project, existing or blank, from a rough idea to a documented architecture, then through task breakdown, agent guidance and phase closeout. Stack-agnostic. Stages 8, 12 and 13 are run by the `tasks`, `agent-guidance` and `phase-closeout` skills: this skill keeps their gates and calls them.

Every documented failure came from a *known* rule skipped under conversational momentum, not from a missing rule. So each stage has an entry condition and an exit gate. Skipping a step means overriding a gate. Full text, worked failures and rationale: [references/guideline.md](references/guideline.md). Read it in full before compiling an architecture doc and before any scope correction.

## Core principles

1. **Ground in the real state.** Read the repo, config and code before proposing. Verify checkable claims instead of recalling them.
2. **Batch by default.** Sequence only on explicit request ([Topic Handling](references/guideline.md#topic-handling-mechanism-4)).
3. **Draft before writing.** Propose in chat, flag your judgment calls, get explicit confirmation before creating or editing files. For full documents, [ask where the draft goes](references/document-set.md#draft-location).
4. **Reopen on reversal.** Re-argue from scratch, update the Changelog, keep the reasoning trail.
5. **Do not invent business process or product intent.** Say it is undocumented and produce an open-questions doc.
6. **Match existing conventions first.** Check commit style, task runner and guidance file before proposing new ones. Docs layout is [asked, not assumed](references/document-set.md#doc-layout), when it differs from the defaults.
7. **Never architect around an open item.** An Open Item blocks dependent design work, even hedged.
8. **Break confirmation loops.** After 3 unresolved redraft cycles on one gate, raise the [Checkpoint Signal](references/guideline.md#checkpoint-signal).

## Stages

Before Stage 1, or when a new idea or finding arrives after the docs are confirmed, run the [routing test](references/routing.md). It decides whether the work belongs here, and at which stage it enters.

Stage 6 is cross-cutting: it fires from any stage when a premise changes.

| # | Stage | Entry | Exit gate |
|---|---|---|---|
| 1 | Establish Ground Truth | Session start | Real files read, or a confirmed 5W+1H draft. Read [stage-1-elicitation.md](references/stage-1-elicitation.md) |
| 2 | Scope Restatement & Confirmation | Stage 1 exit gate passed | Explicit confirmation; saved as "Initial Scope Statement, confirmed [date]" |
| 3 | Mechanism/Approach Decision | Stage 2 confirmed | Named options compared against real constraints and the Scope Statement; nothing locked around an Open Item |
| 4 | Deep Research | Question too broad for memory, or deferred by Mechanism 6 | Structured artifact, checked against the Scope Statement before use as settled |
| 5 | Iterative Discussion | Open questions remain | Every topic answered; asking runs in frontier rounds via `grilling`, ending with an empty frontier and the person's confirmation |
| 6 | Scope-Driven Reconsideration | Any stage, premise changes | Decision re-argued from scratch; Scope Statement superseded with a dated note if affected |
| 7 | Document Compilation | Enough decisions accumulated | Doc layout confirmed; Pre-Send Verification Pass; opens with the Scope Statement; every Details section has Origin; person explicitly confirms |
| 8 | Task/Execution Planning | Stage 7 doc confirmed; phase > 1 also needs Stage 13 done and the architecture doc re-confirmed | Run the `tasks` skill: its [exit gate](../tasks/SKILL.md#exit-gate) passed (Phase Goal, vertical-slice six-field tasks, real dependencies, every section mapped or deferred) |
| 9 | Repo-Alignment | Person asks to commit docs, or Stage 12 asks and the person says yes. On a no, record it as not applicable | Readiness and existing conventions checked on disk; real issues only via a confirmed [rollout plan](../../tracking/issue-tracking/references/rollout-plan.md) |
| 10 | Scope-Correction Pass | Late fact invalidates a premise | Audit of every prior decision (keep, revise, discard) before any file is touched |
| 11 | Final Consistency Sweep | Restructure about to be presented | Grep pass run, result reported |
| 12 | Handoff Artifacts | Stage 9 and Stage 11 done where they apply, in the order 9, 11, 12; work functionally done | Run the `agent-guidance` skill: its [exit gate](../agent-guidance/SKILL.md#exit-gate) passed; README confirmed from verified commands |
| 13 | Phase Closeout | All `must` tasks closed, or the person explicitly declares the phase over | Run the `phase-closeout` skill: its [exit gate](../phase-closeout/SKILL.md#exit-gate) passed. Next Stage 8 blocked until done |

## Documents

Read [references/document-set.md](references/document-set.md) before writing any planning document. It lists each document, when to create it, and its template under [templates/](templates/), plus the universal conventions (metadata block, Changelog that explains why, Open Items, semantic versioning).

## Standing mechanisms

Details in [references/guideline.md](references/guideline.md#standing-mechanisms).

- **Origin field:** one per architecture Details section. Task breakdown gets Origin only on orphan tasks.
- **Pre-Send Verification Pass:** before presenting a draft, check quality and provenance. Mark every claim verified or assumed.
- **AI-caution note:** auth, secrets, network exposure and data-access decisions need verification against current docs, at any confidence.
- **Carry-over Gate and Learnings Promotion:** owned by `phase-closeout`. Carry-overs are re-pitched, never auto-inherited. Promote learnings when found, not at closeout.
- **Glossary and ADRs:** root `GLOSSARY.md` and `docs/adr/`, written through `domain-modeling`, never by this skill. A term confirmed in chat confirms its glossary line. ADRs need the three-condition test and are immutable unless the person chooses to delete a superseded one (default keep, see [Doc layout](references/document-set.md#doc-layout)).
- **Structured-choice escape hatch:** leave room for "other, let me explain" in every structured question.

## Closing check

Run before calling a session or phase done. Each line names the gate it audits. Mark a gate the person waived as "waived by person", never as passed.

- [ ] The work was routed here by what it changes, or the person chose this route ([routing test](references/routing.md))
- [ ] Stage 1 took the right path; inconsistent answers were flagged in the moment ([Stage 1](references/stage-1-elicitation.md))
- [ ] Initial Scope Statement confirmed and saved before any mechanism decision ([Stage 2](references/guideline.md#stage-2-scope-restatement--confirmation))
- [ ] Mechanisms compared against real constraints; the Stage 5 frontier emptied and confirmed; reversals re-argued with a dated supersede ([Stage 3](references/guideline.md#stage-3-mechanismapproach-decision), [Stage 5](references/guideline.md#stage-5-iterative-discussion), [Stage 6](references/guideline.md#stage-6-scope-driven-reconsideration))
- [ ] No decision designed around an open item: split, delegated or handed back ([Mechanism 6](references/guideline.md#mechanism-6-dont-architect-around-an-open-item))
- [ ] Broad questions went to research instead of a guess; checkable claims were verified, not recalled ([Stage 4](references/guideline.md#stage-4-deep-research))
- [ ] Batching followed unless sequencing was requested ([Topic Handling](references/guideline.md#topic-handling-mechanism-4))
- [ ] Security-adjacent decisions were verified, not only labeled ([Mechanism 5](references/guideline.md#mechanism-5-ai-caution-note-security-adjacent-decisions))
- [ ] Doc layout confirmed before the first full draft, even if Stage 1 was skipped, and any relayout done before other doc edits ([Doc layout](references/document-set.md#doc-layout))
- [ ] Every draft passed the Pre-Send Verification Pass; every Details section has Origin; every stated value has a source or is marked unconfirmed ([Stage 7](references/guideline.md#stage-7-document-compilation), [Values carry evidence](references/document-set.md#universal-conventions))
- [ ] Task breakdown: Phase Goal first, six-field tasks with Priority, real dependency analysis, Origin on orphans, Provenance table if renumbered ([`tasks` gate](../tasks/SKILL.md#exit-gate))
- [ ] Architecture and business process separated when they are different questions ([skeleton](templates/business-process-skeleton.md))
- [ ] Existing conventions checked on disk; any issue rollout confirmed first ([Stage 9](references/guideline.md#stage-9-repo-alignment))
- [ ] Stage 6 re-argument, or a full Stage 10 audit once any confirmed document or written file holds a decision built on the invalidated premise, then a consistency sweep with its result reported ([Stage 10](references/guideline.md#stage-10-scope-correction-pass), [Stage 11](references/guideline.md#stage-11-final-consistency-sweep))
- [ ] Guidance file and README drafted and confirmed, any genuine gap named ([`agent-guidance` gate](../agent-guidance/SKILL.md#exit-gate), [Stage 12](references/guideline.md#stage-12-handoff-artifacts))
- [ ] Carry-overs gated and logged; findings triaged, none left waiting; learnings promoted when found; retrospective confirmed before reset and deletion ([`phase-closeout` gate](../phase-closeout/SKILL.md#exit-gate))

## Handing off

Before ending mid-plan, write the [Closing check](#closing-check) lines and the Doc layout note into the handoff note as passed, owed, waived by person or not applicable (for example "Doc layout check: owed (Stage 1 skipped)"). A session that starts from a note reads that list first, and runs any owed gate before the stage that needs it. If the note has no list, name the gates for the stages the session will rely on next, tell the person which are unverified, and run them before going on.

## Corrections

Factual correction: fix, verify, move on. Premise-invalidating revelation: Stage 10 once any confirmed document or written file holds a decision built on the premise, otherwise Stage 6. Person correcting your restatement: accept, restate, check whether the wrong version propagated into a draft. Update the Changelog with what changed and why, per the versioning rule in [document-set.md](references/document-set.md#universal-conventions) or the project's own rule. See [Handling Corrections](references/guideline.md#handling-corrections-and-scope-changes).

## Related skills

Which skill to call at which stage, and what this skill needs installed: [references/related-skills.md](references/related-skills.md).

## Sources

Provenance for the adopted standards (arc42, ADRs, Google design docs, Scrum, Shape Up, PMBOK): [references/sources.md](references/sources.md).
