# Guideline: Architecture & Task-Planning Sessions

> **Version:** 3.6.0 · **Last updated:** 2027-01-02 · **Status:** Approved, supersedes v3.5.0

Every stage below has an entry condition, an exit gate, and a named link back to the kind of failure it exists to prevent, drawn from real planning sessions and described generically. Skipping a step means overriding a gate, not forgetting a principle. Applies to any project that needs an architecture doc, a task breakdown and an agent-guidance file, on any stack.

## Table of Contents
- [Why Gated Stages, Not a Narrative Arc](#why-gated-stages-not-a-narrative-arc)
- [Core Principles](#core-principles)
- [The Session Arc: Gated Stages](#the-session-arc-gated-stages)
  - [Stage 1: Establish Ground Truth](#stage-1-establish-ground-truth)
  - [Stage 2: Scope Restatement & Confirmation](#stage-2-scope-restatement--confirmation)
  - [Stage 3: Mechanism/Approach Decision](#stage-3-mechanismapproach-decision)
  - [Stage 4: Deep Research](#stage-4-deep-research)
  - [Stage 5: Iterative Discussion](#stage-5-iterative-discussion)
  - [Stage 6: Scope-Driven Reconsideration](#stage-6-scope-driven-reconsideration)
  - [Stage 7: Document Compilation](#stage-7-document-compilation)
  - [Stage 8: Task/Execution Planning](#stage-8-taskexecution-planning)
  - [Stage 9: Repo-Alignment](#stage-9-repo-alignment)
  - [Stage 10: Scope-Correction Pass](#stage-10-scope-correction-pass)
  - [Stage 11: Final Consistency Sweep](#stage-11-final-consistency-sweep)
  - [Stage 12: Handoff Artifacts](#stage-12-handoff-artifacts)
  - [Stage 13: Phase Closeout](#stage-13-phase-closeout)
- [Standing Mechanisms](#standing-mechanisms)
- [Handling Corrections and Scope Changes](#handling-corrections-and-scope-changes)
- [Changelog](#changelog)

## Why Gated Stages, Not a Narrative Arc

Version 1 of this guideline described a real session's shape and captured good values: draft first, verify, one topic at a time. Every documented failure was a case of a **known rule skipped under momentum**, not a missing rule. The clearest example: v1 already said "one topic at a time is a hard rule", and the very next reply batched several answers anyway. Stating a principle does not stop it from being skipped when a conversation has momentum.

So each stage has a real **entry condition** (what must be true to start) and a real **exit gate** (what must be true to leave): a structural stop, not a restated value. This mirrors the Discover, Define, Deliver pattern in structured AI-assisted engineering, which enforces human gates between phases because that discipline reduces rework.

## Core Principles

These apply throughout every stage.

1. **Ground every recommendation in the real, current state.** Read the actual repo, codebase and config before proposing anything. Verify a checkable claim instead of asserting it from memory or training data.
2. **Batch separable topics by default.** Strict sequencing is a mode the person opts into. See [Topic Handling](#topic-handling-mechanism-4).
3. **Draft before writing.** For any nontrivial plan, propose it in chat first, flag your own judgment calls as challengeable, and wait for explicit confirmation before touching files, unless the person has explicitly pre-approved moving straight to execution. For full documents, ask where the draft goes first ([Draft location](document-set.md#draft-location)). One exception: [Living Glossary](#living-glossary).
4. **Handle reversals without defending.** Acknowledge what changes and why, revise the section, and keep the reasoning trail instead of overwriting history.
5. **Say what you do not know.** Business process, product intent and domain judgment belong to the person. Research or ask instead of inventing plausible defaults.
6. **Match the project's existing conventions first.** Check for an existing commit convention, task runner or agent-guidance file before proposing a new one. When an existing docs structure differs from the defaults, ask which to use ([Doc layout](document-set.md#doc-layout)).
7. **Never architect around an open item.** See [Mechanism 6](#mechanism-6-dont-architect-around-an-open-item). An unresolved question (an Open Item or a Not Yet Specified item) anywhere in the confirmed record blocks concrete design work that depends on it, even hedged, even "just as a starting point."
8. **Do not let a confirmation loop run forever.** See [Checkpoint Signal](#checkpoint-signal). An endlessly revising, ungrounded discussion is a quality risk: the longer it runs without landing, the likelier a plausible but unverified answer fills the gap.

## The Session Arc: Gated Stages

Stage 6 is a standing, cross-cutting pattern that can trigger from any other stage, not a fixed linear step. Direct testing showed it firing correctly mid-Stage 2 and staying dormant through later stages when nothing warranted it.

### Stage 1: Establish Ground Truth

**Entry:** the start of any planning session, before technical discussion begins, once the [routing test](routing.md) points here or the person chose this route.

**Exit gate:** real files read (existing project), or a confirmed 5W+1H draft (greenfield). Paths, sizing and the inline inconsistency rule: [stage-1-elicitation.md](stage-1-elicitation.md). Also check for an existing `GLOSSARY.md`, `docs/adr/` and docs layout, record any location override ([Living Glossary](#living-glossary)), and ask about any layout difference ([Doc layout](document-set.md#doc-layout)). All paths converge into Stage 2.

### Stage 2: Scope Restatement & Confirmation

**Entry:** immediately after Stage 1 produces a 5W+1H draft or repo-derived understanding, before Stage 3 starts.

**Mechanics:**
- Write a short restatement: a few sentences of compression, not a transcription. The test is whether the agent's *understanding* matches, not its wording.
- For an existing project, surface every inference made beyond what was said (for example "this looks single-tenant based on the absence of X"). Silent, unchecked inference is a recurring failure in brownfield planning.
- End with a direct ask: confirm, correct, or "close enough, continue."

**Three outcomes:**
1. **Flat correction.** Treat as premise-invalidating even this early. Accept, redraft, reconfirm. Do not loop back to Stage 1: a wrong restatement is a synthesis error, not a missing-information error.
2. **Partial correction.** Patch the specific point, confirm just the delta, proceed.
3. **Confirmed or "close enough".** Proceed to Stage 3.

**Exit gate:** an explicit, affirmative confirmation. Silence or a change of topic does not count.

**Exit artifact:** the confirmed restatement, saved as an **Initial Scope Statement, confirmed [date]**. It becomes the opening section of the architecture doc (Stage 7). If a doc layout answer was held from Stage 1, attach it under the statement as the dated Doc layout note ([Doc layout](document-set.md#doc-layout)). If reopened later via Stage 6 or Stage 10, supersede the old statement with a dated note and never delete it.

**Loop protection:** after 3 unresolved redraft cycles, invoke the [Checkpoint Signal](#checkpoint-signal).

*Prevents: silent, unchecked inference about an existing project (assuming a config file is absent, or which convention is current) going unconfirmed before being acted on.*

### Stage 3: Mechanism/Approach Decision

**Entry:** Stage 2 is confirmed.

**Exit gate:** a decision is "locked" only once (a) real, named options were compared against the project's actual constraints, not generic pros and cons, and (b) the comparison was checked against the Initial Scope Statement, including any Open Items in it. When the decision depends on an unresolved Open Item, [Mechanism 6](#mechanism-6-dont-architect-around-an-open-item) applies: split the decision, delegate to Stage 4, or hand it back to the person. Say plainly whether you present a tentative lean or a locked decision.

*Prevents: a mechanism decision made, then reopened once the true intent or constraints surfaced later than they should have. Testing also caught a live failure: a verbal caution ("this needs verification") sitting next to fully reasoned concrete options that proceeded as if the gap were closed. A disclaimer beside unverified content does not satisfy the caution requirement when the surrounding content acts as though the gap were resolved. Mechanism 6 exists to block exactly this.*

### Stage 4: Deep Research

**Entry:** Stage 3 surfaces open technical questions too broad for one reply to cover responsibly from memory (library behavior, deployment mechanics, benchmark data), or Mechanism 6 deferred a question here.

**Exit gate:** research returns as a structured artifact (findings, recommendations, caveats) and is checked against the Initial Scope Statement before any of it is treated as settled. Research that answers a question nobody in this project has is off-target, not thorough. Findings that bear on an unresolved Open Item narrow the option space but do not close it: that still needs the person's confirmation.

**How:** call the `research` skill by default (a background agent that reads primary sources and writes one cited file in the repo). For a broad comparison of options or a market, use Anthropic's `deep-research` instead when the Agent tool is available. Without it, use `research`.

*Prevents: loose research briefs. This stage locks in behavior that already worked well: a detailed, specific brief. The gate makes the specificity required, not incidental.*

### Stage 5: Iterative Discussion

**Entry:** open questions remain that need resolution with the person.

**Exit gate:** every topic the person raises gets a substantive answer ([Topic Handling](#topic-handling-mechanism-4)), and the frontier of questions you must ask is empty with the person's confirmation of shared understanding ([Frontier Rounds](#frontier-rounds)). In either answering mode nothing is silently dropped, and when sequencing is active the visible queue reaches empty.

*Prevents: the person explicitly asking for sequential handling and the very next reply batching several answers anyway. The queue makes that violation visible the moment it happens, not several turns later.*

### Stage 6: Scope-Driven Reconsideration

**Entry:** not linear. Triggers from any stage the moment new information invalidates an earlier decision's premise.

**Exit gate:** the reopened decision is re-argued from scratch, not patched. When the new information changes the Initial Scope Statement itself, supersede it with a dated update instead of editing it silently.

*Prevents: a decision staying locked in after the numbers or constraints behind it changed. The stage makes the clean reversal the default, rather than depending on the agent noticing in the moment.*

### Stage 7: Document Compilation

**Entry:** enough decisions have accumulated that a real document is needed, not only chat answers.

**Exit gate:** the draft cannot be presented until it:
- has its [doc layout](document-set.md#doc-layout) confirmed, with the answer ("skill defaults" when there is no difference) recorded as a dated Doc layout note under the Initial Scope Statement (an addendum, not a supersede). A session that skipped Stage 1 still owes this check;
- passed the [Pre-Send Verification Pass](#pre-send-verification-pass-mechanism-2--3), both lenses, covering any `docs/adr/` and `GLOSSARY.md` content drafted alongside;
- opens with the Initial Scope Statement, verbatim or lightly cleaned;
- gives every Details section a non-empty **Origin** field (see [Mechanism 1](#mechanism-1-lightweight-requirements-traceability)).

**After presenting:** an explicit, affirmative confirmation of the draft, by the Stage 2 rule. That confirmation is Stage 8's entry condition, and it also confirms any ADR files drafted with the document (see [ADR Significance Test](#adr-significance-test)).

Template: [../templates/architecture-doc.md](../templates/architecture-doc.md).

*Prevents: a compiled document that reflects only the latest state of a discussion and silently drops earlier framings that were explicitly superseded. The gate requires pulling from the whole conversation and marking supersession explicitly.*

### Stage 8: Task/Execution Planning

**Entry:** the person has explicitly confirmed Stage 7's architecture doc (not merely "stable"). For phase > 1 also: the previous phase's [Stage 13](#stage-13-phase-closeout) closeout is complete, and the architecture doc is re-confirmed. If it changed, it is also version-bumped with a Changelog row, unless the project's own versioning rule says otherwise.

**Exit gate and rules:** owned by the `tasks` skill, which this stage calls: [SKILL.md](../../tasks/SKILL.md). In short: a confirmed Phase Goal & Exit Criteria, vertical-slice tasks with six fields, real dependency analysis, every architecture section mapped or deferred, orphan tasks with Origin, a Provenance table when IDs change.

*Prevents: a parallelization request answered by relabeling existing groups into "Person 1/2/3" without checking what actually blocks what. Real dependency analysis should be required by default, not only when the person pushes for it.*

### Stage 9: Repo-Alignment

**Entry:** the person asks to place or commit the drafted docs into the repo, or Stage 12 asks and the person says yes. On a no, record Stage 9 as not applicable.

**Exit gate:** two things are **checked on disk**, never assumed, before answering: (a) whether the docs are ready to commit as they are, versus merely "reasonable"; (b) which naming, placement and agent-guidance-file conventions already exist in the repo. Answering "yes, ready" or picking a filename without checking either violates the gate.

When tasks will become real tracker issues, follow the `issue-tracking` skill's [rollout plan](../../../tracking/issue-tracking/references/rollout-plan.md): draft it, confirm it (host and GitLab tier confirmed, not assumed), and only then run any `gh issue create` or `glab issue create`. That plan also covers real parent and blocking links and issue and PR/MR template scaffolding. It is the only place those instructions live.

*Prevents: consecutive wrong assumptions about repo state or current tooling conventions (assuming a guidance file does not exist when it does), made right after a principle already said to check first. This is the clearest case for a gate being a structural stop: the principle can exist and still be skipped under momentum.*

### Stage 10: Scope-Correction Pass

**Entry:** a late-surfacing fact changes the shape of the project: genuinely premise-invalidating, not a simple factual correction (those are handled inline, see [Handling Corrections and Scope Changes](#handling-corrections-and-scope-changes)). Use Stage 10 once any confirmed document or written file holds a decision built on the premise, otherwise Stage 6.

**Exit gate:** patching the newest section does not satisfy it. Run an explicit audit: every prior decision checked against the corrected scope and marked keep, revise or discard with a reason, before any file is touched. Supersede a decision recorded as an ADR with a new ADR, and handle the old one as the person chose ([ADR Significance Test](#adr-significance-test)): by default set or add its Status frontmatter to `superseded by ADR-NNNN` and change nothing else; never rewrite it. Re-verify every security-adjacent decision the audit touches per [Mechanism 5](#mechanism-5-ai-caution-note-security-adjacent-decisions). If [Mechanism 6](#mechanism-6-dont-architect-around-an-open-item) was applied earlier, the audit may correctly conclude "nothing breaks", because nothing was built on the shaky premise. That is a good outcome of a real audit, not a sign the audit was unneeded.

*Prevents: an architecture drifting toward the wrong shape for many turns before a late fact (an unrealized second stakeholder, an assumption that never held) is caught. The fix must audit every prior decision, not only the section under discussion when the fact came out.*

### Stage 11: Final Consistency Sweep

**Entry:** a restructure or multi-file edit is about to be presented as complete.

**Exit gate:** a grep or search pass across every touched file, including `docs/adr/` and `GLOSSARY.md`, for stray references to superseded names, labels or assumptions actually runs, and its result is reported explicitly: "checked, found nothing" or "found and fixed X". Never assume clean.

*Prevents: a multi-file restructure presented as complete while stray references to superseded names remain in untouched corners of the changed files. The sweep should be default practice, not something remembered only when the stakes feel high.*

### Stage 12: Handoff Artifacts

**Entry:** the work is functionally done: docs compiled, tasks broken down, repo aligned ([Stage 9](#stage-9-repo-alignment)) and the consistency sweep reported ([Stage 11](#stage-11-final-consistency-sweep)), each where it applies. Within a blueprint session the order is 9, 11, 12, because the guidance file records paths and conventions that Stage 9 may still change. If Stage 9 has not run, ask whether the docs go into the repo, and run it on a yes. On a no, record Stage 9 as not applicable. If Stage 11 has no restructure to sweep, record "not applicable" and go on. A standalone `agent-guidance` run checks the repo's conventions on disk itself. Copy the Doc layout note into the guidance file.

**Exit gate:**
- The agent-guidance file is drafted and confirmed through the `agent-guidance` skill, which this stage calls: [SKILL.md](../../agent-guidance/SKILL.md). It checks commit conventions and the file's requirements.
- A README.md draft is presented ([Draft location](document-set.md#draft-location)) and confirmed before it is final, built from the project's verified commands and conventions (Stage 9's checked state, or a fresh on-disk check when Stage 9 did not run; a command not yet defined is written as "not yet defined"), never generic boilerplate. Template: [../templates/readme.md](../templates/readme.md).
- A genuine gap (business process versus architecture) is named instead of left silent. The `agent-guidance` gate covers the skeleton.
- Issue and PR/MR template scaffolding belongs to Stage 9, not here.

*Prevents: a generic-default commit message that does not match the project's convention and, more importantly, silence on a genuinely undefined layer (business process versus architecture) in place of an honest "I don't have this and shouldn't invent it." The gate locks in the second part: an explicit skeleton document is required instead of a guess.*

### Stage 13: Phase Closeout

**Entry:** every `must` task is closed, or the person explicitly declares the phase over.

**Exit gate and rules:** owned by the `phase-closeout` skill, which this stage calls: [SKILL.md](../../phase-closeout/SKILL.md). In short: exit criteria checked, carry-overs gated, findings triaged, retrospective confirmed, then (and only then) learnings reset and per-task docs deleted, and durable rules promoted. The next phase's Stage 8 cannot start until this gate passes.

*Prevents: phase goals drifting into the next phase because scope was not fixed and nothing gated starting the next phase; per-task docs piling up with mixed lifespans (permanent verification, cross-task learnings, temporary decisions and gaps).*

## Standing Mechanisms

These apply across stages instead of belonging to one.

### Mechanism 1: Lightweight Requirements Traceability

Add a single **Origin** field to each numbered section in the architecture doc's Details: what triggered the decision (the Initial Scope Statement, a specific Stage 4 research finding, a Stage 10 scope correction), referenced by stage and date, not re-explained.

This is deliberately **not** a full bidirectional requirements-traceability matrix. Heavyweight tracing (every requirement through every test and commit) collapses under its own maintenance burden for teams without a regulatory duty to sustain it. One field, filled once at compilation, gives enough backward traceability (why does this decision exist) without forward links that do not serve this workflow's scale.

**Exit condition:** every Details section has a non-empty Origin field before the doc is presented.

**Task breakdown:**
- **Default:** no per-task Origin field. The Task Index (architecture section to task ID) plus the architecture doc's Origin already gives a two-hop backward trace.
- **Exception:** a task that does not map cleanly to an architecture section (added directly during Stage 8 or Stage 10, with no section of its own) gets its own Origin field. Otherwise it is an orphan with no backward trace.

### Pre-Send Verification Pass (Mechanism 2 + 3)

Fires once, immediately before presenting any draft (architecture doc, task breakdown, agent-guidance file, README, retrospective). It is folded into "draft before writing", not a separate step. Two lenses, in sequence:

- **Quality lens:** unsupported claims, missing ruled-out alternatives, thin reasoning relative to the conclusion, a corrected premise that crept back in.
- **Provenance lens:** every checkable claim is verified this session or explicitly marked assumed. Verify assumed items on the spot, or flag them as unconfirmed in the document. Never present them as settled. A stated value names its source beside it ([Values carry evidence](document-set.md#universal-conventions)). Do not flag legitimate person-decisions (a stated preference) as needing verification, only factual and technical claims.

This is an internal check, not a deliverable shown to the person. When it finds something unresolvable without more input, that becomes an explicit Open Item in the draft.

A verbal caution beside unverified content does not satisfy this pass when the surrounding content proceeds as though the gap were closed. See [Mechanism 6](#mechanism-6-dont-architect-around-an-open-item): withhold the dependent content, not only label it.

### Topic Handling (Mechanism 4)

- **Default: batch.** When a message holds several separable topics, answer them together in one reply. It is cheaper for the person (less back-and-forth, fewer tokens) and matches the failure this mechanism guards against: violating an *explicit* request for sequential handling, not batching in general.
- **Sequenced mode activates only on explicit request** ("let's go one at a time", "discuss these in order"). Once active, it holds for the rest of that topic set. Do not revert to batching mid-stream.
- **While sequenced:** the first reply answers only the first topic and ends with a queue line: "Queued: 2. [short label], 3. [short label]." Each later reply pulls the next item, answers it, and re-shows what remains. The last reply needs no queue line.
- **Why the queue line:** it gives the person an immediate way to catch a violation, and it corrects itself: answering two things while claiming "queued: 3, 4" is visibly wrong the moment it is written.
- **Dependency edge case (either mode):** when a later topic's answer depends on how an earlier one resolves, say so: inline in batch mode, or as a queue annotation ("3 depends on how we land on 1") in sequenced mode. Do not reorder silently or force a premature answer.

### Mechanism 5: AI-Caution Note (Security-Adjacent Decisions)

Any decision touching authentication, authorization, secret handling, network exposure or data-access boundaries gets an explicit callout: verify against current official documentation or advisories before treating it as settled, even if the agent already searched and even when training knowledge feels confident.

This is stricter than general "verify before asserting". For security-adjacent territory, verification is mandatory at any confidence level, because a confidently wrong security default is categorically worse than a confidently wrong dependency choice.

It applies retroactively: when a Stage 10 correction touches a security-adjacent decision made earlier without this flag, re-verify it now instead of carrying it forward.

It composes with Mechanism 6. A caution note alone is not enough (see the worked example under [Stage 3](#stage-3-mechanismapproach-decision)). Mechanism 5 governs the *rigor* of security-adjacent reasoning. Mechanism 6 governs *whether the reasoning should proceed at all* given an open dependency. Both apply to the same decision at once.

### Mechanism 6: Don't Architect Around an Open Item

A different trigger from Mechanism 5: it fires on **any** confirmed document containing an explicit Open Item, not only security-adjacent ones. The question is not "what kind of decision is this" but "does this decision depend on something already flagged as unresolved."

**Rule:** no later stage may treat an Open Item as settled enough to design concrete options around, even hedged, even as "just a starting point." A caveat beside content that proceeds as if the gap were closed does not satisfy this, because the caveat and the content contradict each other.

**When a decision depends on an Open Item, do exactly one of:**
- **Split the decision.** Proceed on the parts that do not depend on the open item and explicitly defer the part that does.
- **Delegate to Stage 4** when a factual or technical unknown a search could resolve.
- **Hand it back to the person** when only they or their stakeholders can answer. Never fill the gap with a plausible default dressed as "for discussion."

**Not Yet Specified items** (the architecture doc's section for in-scope questions that cannot yet be stated precisely) block dependent design exactly as an Open Item does.

This is a sharper version of "mark unconfirmed values explicitly". That rule governs how you *label* something unverified. This one governs what you may *build around* it. The two stay separate: merged, this rule would be remembered only in security contexts, while the failure it guards against applies equally to a mundane open item.

### Checkpoint Signal

Any gate that requires explicit confirmation (Stage 2's restatement, Stage 3's mechanism lock, Stage 5's discussion loop, Stage 7's document draft, Stage 8's task-breakdown draft, Stage 12's guidance-file draft, Stage 13's retrospective) counts redraft cycles **without reaching confirmation**. After **3** unresolved cycles on the same gate, surface a soft signal. Each [frontier round](#frontier-rounds) that ends without the person's confirmation counts as one cycle.

> "We've revised this a few times. Want to lock in what we have now and carry anything still unsettled forward as an explicit Open Item, or keep refining?"

It is not a hard stop: the person can say "keep going". It forces an explicit choice instead of letting the loop run on the assumption that one more revision will land it. The risk is not only wasted time: the longer an ungrounded discussion runs, the likelier the agent fills gaps with plausible but unverified content instead of staying anchored to what has been confirmed.

### Carry-over Gate and Learnings Promotion

Owned by the `phase-closeout` skill: [Carry-over Gate](../../phase-closeout/SKILL.md#carry-over-gate) and [Learnings Promotion](../../phase-closeout/SKILL.md#learnings-promotion). Promote general learnings when found, not at closeout. Carried-over work is re-pitched in the next phase's Stage 8, never auto-inherited.

### Structured-Choice Escape Hatch

Any structured-choice question, especially during Stage 1 or Stage 5 elicitation, leaves a way to answer outside the offered options ("other, let me explain") or otherwise leaves room for free text. Forcing a messy real situation into 2 to 4 clean buckets risks the premature narrowing that once made a mechanism decision need reopening: the person needed room to say "it's actually more complicated than that." The person does not need a labeled button to use this, since a structured-choice reply never prevents free text. The rule is about the agent: never *design* a question that forecloses it.

### Frontier Rounds

[Topic Handling](#topic-handling-mechanism-4) governs *answering* the person's topics. This governs *asking* questions in Stage 5. Delegate it to the `grilling` skill. Blueprint does not run a second round of its own.

- The **frontier** is every question whose prerequisites are already settled. Ask the whole frontier in one numbered round, each question with a recommended answer worded so "yes" accepts it, then wait for the answers before the next round. Look facts up (the `grilling` skill dispatches sub-agents for that) instead of asking.
- **Guard:** when the answer is business process, product intent or anything listed as an Open Item, the recommendation reads "undocumented, your call", never a proposed default ([Principle 5](#core-principles), [Mechanism 6](#mechanism-6-dont-architect-around-an-open-item)). One "yes" must not settle intent nobody decided. State this guard to `grilling` as a constraint when invoking it, and check each round before it is sent.
- Stage 2's restatement stays a single confirmation, outside frontier rounds.
- Done when the frontier is empty and the person confirms shared understanding.

### Living Glossary

- **File:** `GLOSSARY.md` at the repo root by default. Stage 1 records any override, and Stage 12 writes it into the agent-guidance file's "Agent skills" section.
- **Written through the `domain-modeling` skill** (format: [GLOSSARY-FORMAT.md](../../domain-modeling/GLOSSARY-FORMAT.md)): created when the first term resolves, updated the moment any stage resolves a term, project-specific terms only. Blueprint does not write the glossary itself.
- **Confirmation:** a term the person confirmed in chat counts as confirmation for its glossary line. This is the one exception to draft-before-writing ([Principle 3](#core-principles)). Nothing else in the file is written unconfirmed. The line still follows the draft location: with chat chosen or no repo, keep the term in the chat draft.
- Architecture doc section 11 points to the file.

### ADR Significance Test

- Offer an ADR only when all three hold: hard to reverse, surprising without context, and the result of a real trade-off. A smaller decision goes to `decisions.md`.
- ADRs are separate files, `docs/adr/NNNN-slug.md`, written through `domain-modeling` (format: [ADR-FORMAT.md](../../domain-modeling/ADR-FORMAT.md)). Draft the text in chat when the decision locks. The file is written when the person confirms the draft that contains it, normally at Stage 7.
- **When a decision changes, the person chooses how the old ADR is handled:** **keep** or **delete**. Keep (the default): the ADR is immutable, and the only permitted edit is setting or adding the Status frontmatter as `superseded by ADR-NNNN`, never the body. Delete: write the new ADR, list the old approach under its Considered Options, and delete the old file (git keeps it), as `domain-modeling` describes. Ask once, with the doc layout question ([Doc layout](document-set.md#doc-layout)), and record the answer in the Doc layout note. If it is still unanswered at the first supersede, ask then. Unanswered, or an unattended session, means keep, because a deleted ADR is only recoverable from git. A convention the repo already follows wins. Stage 10 supersedes with a new ADR. Architecture doc section 8 indexes the ADRs, and a deleted ADR's row points to its successor.

## Handling Corrections and Scope Changes

A new idea or a finding from build work is not a correction yet. Run the [routing test](routing.md) first: it says whether the item reopens a decision here or goes to a lighter route.

Three patterns, each with its own response, not one generic "apologize and redo":

1. **A factual or technical correction** (a wrong number, a misremembered library behavior). Fix it directly, verify if possible, move on.
2. **A premise-invalidating revelation.** A stop-and-reassess moment: [Stage 6](#stage-6-scope-driven-reconsideration) or [Stage 10](#stage-10-scope-correction-pass), Stage 10 once any confirmed document or written file contains a decision built on the premise, otherwise Stage 6. Lay out the trade-offs plainly and audit prior decisions against the corrected scope. Do not patch only the newest section.
3. **A person correcting your restatement of their own point.** Accept immediately, restate correctly, and check whether the wrong version already propagated into a drafted document. It usually needs fixing in more than one place.

In all three: update the relevant document's Changelog with what changed and why, per the versioning rule in [document-set.md](document-set.md#universal-conventions) (or the project's own rule), instead of silently overwriting the earlier reasoning.

## Changelog

| Version | Date | Change |
|---|---|---|
| 3.6.0 | 2027-01-02 | Added a routing test before Stage 1 and for anything that arrives after the docs are confirmed ([routing.md](routing.md)). Why: on a real project, building the tasks kept turning up issues and ideas, and nothing said whether each one should reopen the architecture. The test routes by what the work changes, not by its size, and sends work that breaks no confirmed decision to a spec or a single issue. Stage 13 now also triages the phase's findings, kept apart from carry-overs, so that none is left undecided. |
| 3.5.0 | 2026-12-23 | A stated value names its source beside it: a measurement, primary docs, or a dated decision. Why: the conventions marked unconfirmed values, but did not record what a confirmed value rests on, so a later reader cannot tell a measured number from a guess. The rule lives in the document conventions, and the Pre-Send Verification Pass checks it. A person may accept a provisional value, recorded as their decision. |
| 3.4.0 | 2026-12-06 | The person now chooses what happens to an old ADR when a decision changes: keep it and mark it `superseded by ADR-NNNN` (the default), or delete it and replace it with the new ADR. Why: the upstream `domain-modeling` skill changed to "delete the old ADR, git keeps it" and dropped the Status frontmatter, which contradicted this guideline's immutable ADRs, and neither rule fits every project. The choice is asked once with the doc layout question, recorded in the Doc layout note, and read the same way. Unanswered or unattended means keep, the reversible choice. A convention the repo already follows wins. |
| 3.3.0 | 2026-11-21 | Four fixes from a real planning run that began from a handoff note. (1) A layout answer that arrives after docs are compiled means relayout first, before any other doc edit. Deferral applies only when nothing is compiled yet. The 3.2.1 rule deferred in both cases, which cost a migration task and a later edit of every reference. (2) Stage 12's entry now names Stages 9 and 11 and the order 9, 11, 12. Stage 12 had run before Stage 9. (3) A handoff note lists gates passed and owed. (4) The project's own versioning and Changelog rule wins over the defaults in `document-set.md`. A blind review then fixed: the layout answer is a dated addendum under the Scope Statement, not an edit of it; Stage 6 versus Stage 10 is decided by whether a document already holds a decision built on the premise; a failed phase goal can close out; closeout asks before deleting uncommitted task docs; the guidance template and `requirements.md` carry the MINOR and PATCH rule; README joins the unversioned documents; Path C batches by default. Also: Stage 1 asks the layout question and holds the answer until Stage 2 saves the Scope Statement; the note is always written, and lookup starts with the session's chat; Stage 8 for phase > 1 needs the architecture doc re-confirmed, and version-bumped if it changed; Stage 2's entry is "Stage 1 exit gate passed"; Stage 9 can be started by Stage 12 asking, and a no is recorded as not applicable; the glossary line follows the draft location; the Pre-Send Pass covers any draft; the README may use a fresh on-disk check and "not yet defined"; the Closing check gains a line for Stages 3, 5 and 6; a project's checked convention wins over `requirements.md`; a waived gate is marked "waived by person". |
| 3.2.1 | 2026-11-21 | Stage 7's exit gate now requires the doc layout to be confirmed. Why: in a real session that began from a handoff note, Stage 1 was skipped, so its layout check never ran, and the architecture doc was compiled in the repo's layout without asking. Added a per-document layout table and a migration rule to `document-set.md`. |
| 3.2.0 | 2026-11-01 | Split three stages into their own skills, with no gate removed: Stage 8 into `tasks`, Stage 12's guidance file into `agent-guidance`, Stage 13 plus the Carry-over Gate and Learnings Promotion into `phase-closeout`. Why: each is used on its own (a new task breakdown, a CLAUDE.md update, a closeout), and loading all thirteen stages for one of them wasted context. This skill keeps the stage table and calls each skill at its stage. Added vertical-slice task rules to `tasks` (constraints on the six fields, Foundation tasks exempt) and an optional Agent Environment section to the retrospective, both borrowed from mattpocock/skills (see `sources.md`). |
| 3.1.0 | 2026-10-21 | Added mechanisms borrowed from mattpocock/skills (see `sources.md`), with no gate removed. Frontier Rounds are the asking rule for Stage 5, so Stage 5's exit gate now also requires an empty frontier with the person's confirmation. Why: batching answers said nothing about how to ask, and a recommended answer on business process could settle intent nobody decided, so the rounds carry a guard that routes those to "your call". Living Glossary and ADR Significance Test delegate to `domain-modeling`: a root `GLOSSARY.md`, and ADRs as immutable separate files that replace the inline Nygard entries in section 8. The glossary has one exception to draft-before-writing, since a term confirmed in chat confirms its line. New architecture doc section, Not Yet Specified, blocks dependent design like an Open Item (Mechanism 6 and Principle 7 now say so). Added seam tests to Building Block View and the interface contract, a questionnaire structure for the business-process skeleton, and calls to `research` and `deep-research` in Stage 4. |
| 3.0.0 | 2026-10-21 | Restructured by progressive disclosure, with no change to any gate. SKILL.md was a second copy of this guideline and carried the same rules in four places. It is now the always-loaded gate table, and everything else loads on the stage that needs it: Stage 1 detail moved to `stage-1-elicitation.md`, the document table and conventions to `document-set.md`, the agent-guidance requirements to `agent-guidance-requirements.md`, the external standards to `sources.md`, and each document template to its own file under `templates/`. Collaboration Rules was removed because every line duplicated a core principle. The checklist moved to SKILL.md as a compact closing check, one line per gate. Core Principle numbering now matches SKILL.md (open item is 7, confirmation loop is 8). Stage 9's rollout plan and its Issue Tracker Rollout Plan template moved to the `issue-tracking` skill. All prose rewritten without em-dashes. |
| 2.6.0 | 2026-09-29 | Fixed seams an independent review found in the batched v2.3 to v2.5 edits. The task structure is counted as six fields (Priority had been added without updating the "five-field" references). Stage 13's per-task deletion conflicted with "never let unresolved things disappear", so the retrospective now captures outstanding items and the pre-deletion commit SHA, and live references are swept afterwards. Stage 13 compiled and reset learnings before confirmation, which violated draft-before-write: it now confirms first, then resets and deletes. The phase-to-phase handoff was undefined: it is now one breakdown file per phase, seeded from the carry-overs and the retrospective. Rollout labels were not phase-scoped: they are now `phase:`, `track:`, `priority:`. Also: promotion targets the agent-guidance file instead of AGENTS.md by name, the checklists are back in sync, and the Checkpoint Signal covers Stage 13. |
| 2.5.0 | 2026-09-29 | Added Stage 13 (Phase Closeout) and made it part of Stage 8's entry for phase > 1. Added the Carry-over Gate and Learnings Promotion mechanisms, and the Phase Retrospective and Learnings log document types. The task breakdown gains Phase Goal & Exit Criteria, a Priority field, a Carry-over Log and track-scoped Docs paths. Why: in a real multi-phase build, Phase 2 goals drifted into Phase 3 because scope was not rigid and nothing gated the next phase, and per-task docs mixed three lifespans (permanent verification, cross-task learnings, temporary decisions and gaps). Discipline borrowed from Scrum, Shape Up and PMBOK lessons-learned, without their ceremonies. |
| 2.4.0 | 2026-09-29 | Added the optional Decisions Log document type (sub-ADR decisions), defining the previously undefined `decisions.md` reference. Stage 7 now ends on explicit person confirmation (same rule as Stage 2), and that confirmation is Stage 8's entry condition. Checkpoint Signal scope extended to the Stage 7 and 8 drafts, because both were confirmation loops without loop protection. The checklist's issue-rollout line became host-agnostic, matching the generalization of the GitHub rollout plan. Recorded the incident behind the cross-phase-convention pointer requirement: on 2026-09-27 a real project's task-granularity and Provenance-table conventions lived only in one phase's task doc, with nothing in the agent-guidance file to carry them into the next phase. |
| 2.3.0 | 2026-09-29 | Synced the Agent-Guidance File Requirements with SKILL.md, which called this file authoritative but had moved ahead of it. Added: the CLAUDE.md vs AGENTS.md choice and the `@AGENTS.md` import pattern, the hook-vs-guidance distinction, no committed agent-tool config dirs, re-read-before-edit, branch naming and lifecycle, doc version-bump discipline, the no-second-person rule, the References section, and the cross-phase convention pointer. Stage 9 now owns issue and PR template scaffolding, and Stage 12 points to it. |
| 2.2.0 | 2026-09-07 | The Agent-Guidance File requirements and template now say to move task-specific workflow rules (not universal ones) out of the always-loaded file into a skill, leaving a one-line pointer. Derived from a real project doing exactly this retroactively after a `/doctor`-style health check found GitHub issue and PR authoring rules bloating its always-loaded `AGENTS.md`. |
| 2.1.0 | 2026-09-07 | Added three document types derived from a real project's post-planning conventions, for which the guideline had no template: README (Stage 12, alongside the agent-guidance file; human-facing, not excluded from client handoff by default), GitHub Issues Rollout Plan (Stage 9, required when tasks become real GitHub issues; it bakes in sub-issue linking and issue-dependency wiring as required steps, since a real rollout skipped both and left blocked-status and hierarchy as unmonitored text for days before the gap was caught), and Task Completion Record (generated per task during implementation, outside the planning arc, but given a shape since it is a real reusable artifact). Also added a Task ID Provenance table to the task breakdown template and Stage 8 exit gate (for renumbered or regrouped tasks) and an `Issue` field once a real issue number exists. |
| 2.0.0 | 2026-08-16 | Full rewrite: converted narrative stages into gated stages (entry and exit conditions, each tied to a class of failure). Added Stage 1 (Establish Ground Truth, with existing, greenfield-clear and greenfield-elicit branching) and Stage 2 (Scope Restatement & Confirmation) ahead of the original arc, and renumbered all stages from 1. Added six standing mechanisms (lightweight requirements traceability, merged Pre-Send Verification Pass, topic handling with a batch-first default, AI-caution note for security-adjacent decisions, "don't architect around an open item", and the Checkpoint Signal for stalled confirmation loops), plus the structured-choice escape hatch. Validated via a full simulated run across all 12 stages, which surfaced one live design gap (a verbal caution note alone does not block architecting around an open item, which led to Mechanism 6) and reversed one initial choice (topic handling defaults to batching for response economy, not to queuing). Removed the project-specific retrospective reference from the shared package (it held identifying project history) and rewrote every failure-mode description to be self-contained. |
| 1.0.0 | 2026-08-15 | Initial version, generalized from a real project's architecture-planning session. |
