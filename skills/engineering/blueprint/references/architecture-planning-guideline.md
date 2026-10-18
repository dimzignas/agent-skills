# Guideline: Architecture & Task-Planning Sessions (Any Project)

> **Version:** 2.6.0 · **Last updated:** 2026-09-29 · **Status:** Approved — supersedes v1.0.0

> Hardened through a second design pass and a full simulated run: every stage below has an explicit entry condition, an explicit exit gate, and a named link back to the kind of failure it exists to prevent — drawn from real planning-session experience, described generically here rather than tied to any one project's specifics. v1 described what a good session tends to look like; v2 is built so that skipping a step requires actively overriding a gate, not just forgetting a principle. Applies to any project needing an architecture doc, a task breakdown, and an agent-guidance file — not specific to any one stack.

## Table of Contents
- [Why Gated Stages, Not a Narrative Arc](#why-gated-stages-not-a-narrative-arc)
- [Core Principles](#core-principles)
- [The Session Arc — Gated Stages](#the-session-arc--gated-stages)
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
- [Document Set & Formats](#document-set--formats)
- [Collaboration Rules](#collaboration-rules)
- [Handling Corrections and Scope Changes](#handling-corrections-and-scope-changes)
- [Agent-Guidance File Requirements](#agent-guidance-file-requirements)
- [Checklist](#checklist)
- [Changelog](#changelog)

## Why Gated Stages, Not a Narrative Arc

v1 of this guideline accurately described a real session's shape and captured good values — draft-first, verify-don't-assert, one-topic-at-a-time. But every documented failure that motivated it was a case of a **known rule being skipped under momentum**, not a missing rule. The clearest example: v1 already said "one topic at a time is a hard rule," and the very next reply after that instruction batched several answers anyway. Stating a principle doesn't stop it from being skipped when a conversation has momentum.

So v2 treats each stage as having a real **entry condition** (what must be true to start it) and a real **exit gate** (what must be true to leave it) — a structural stop, not a restated value. This mirrors the industry-standard Discover→Define→Deliver pattern used in structured AI-assisted engineering workflows, which enforces mandatory human gates between phases specifically because that discipline measurably reduces rework and cognitive load compared to ad-hoc AI use. The gates below aren't new values — they're the same v1 values, converted into checkable stop conditions.

## Core Principles

These apply throughout every stage, not just at specific steps:

1. **Ground every recommendation in the real, current state — not assumptions.** Read the actual repo/codebase/config before proposing anything. If a claim can be verified, verify it rather than asserting from memory or training data.
2. **One topic at a time, when the person asks for it — otherwise default to answering together.** See [Standing Mechanisms → Topic Handling](#topic-handling-mechanism-4) for the full rule; the short version is that batching multiple separable answers into one reply is the default (it's cheaper — less back-and-forth, less token cost), and strict sequencing is a mode the person opts into, not a default posture.
3. **Draft before writing.** For any nontrivial plan, propose it in chat first, flag your own judgment calls as challengeable, and wait for explicit confirmation before touching files — unless the person has explicitly pre-approved moving straight to execution.
4. **Reversals are normal and should be handled gracefully, not defensively.** When they happen: acknowledge what changes and why, revise the relevant section, and preserve the reasoning trail rather than silently overwriting history.
5. **Don't answer what you don't know — say so and either research or ask.** Business-process logic, product intent, and domain-specific judgment calls belong to the person, not to an assistant inventing plausible-sounding defaults.
6. **Match the project's own existing conventions before introducing new ones.** Check for an existing commit convention, task-runner, docs structure, or agent-guidance file before proposing a new one.
7. **Don't let a confirmation loop run forever.** See [Standing Mechanisms → Checkpoint Signal](#checkpoint-signal) — after repeated unresolved redraft cycles on the same gate, surface an explicit choice to lock-and-defer rather than silently continuing. An ungrounded, endlessly-revising discussion is a real quality risk, not just a pacing one — the longer it runs without landing, the more likely a plausible-sounding but unverified answer fills the gap.
8. **Don't architect around an open item.** See [Standing Mechanisms → Mechanism 6](#mechanism-6-dont-architect-around-an-open-item) — an explicitly unresolved question anywhere in the confirmed record blocks concrete design work that depends on it, even hedged, even "just as a starting point."

## The Session Arc — Gated Stages

Sessions move through these stages, though Stage 6 is a standing, cross-cutting pattern that can trigger from *any* other stage, not a fixed linear step — confirmed by direct testing, where it correctly fired in the middle of Stage 2 once, and correctly stayed dormant through several later stages when nothing warranted it.

### Stage 1: Establish Ground Truth

**Entry:** the start of any planning session, before technical discussion begins.

**Branch (ask via structured choice, with a free-text/other option always available):**
- Existing project to build on
- New project, clear picture
- New project, needs help figuring out what it should be
- Other / it's a mix

**Path A — Existing project:**
- Get repo access (upload, path, or connected tool).
- Size self-selects naturally: ask what area of the codebase the work concerns, rather than applying a hard file/line threshold.
  - Small/medium scope → **Document-First**: scan the whole relevant area before anything else.
  - Large/monorepo scope → **PRD-First**: get a rough statement of intent first, then document only the relevant areas — scanning everything upfront becomes the bottleneck otherwise.
- Exit: real files have been read, not just described by the person.

**Path B — Greenfield, clear picture:**
- Person states the project directly; agent drafts a 5W+1H picture (who it's for, what it does, why it's needed, where/when it runs, how it broadly works) from what's given.
- **If incomplete:** don't silently proceed, and don't unilaterally interrogate either. Surface the specific gap and offer an explicit choice — ask a couple of clarifying things, or run with what's there and flag the gap as an open item. The person decides which tradeoff they want.
- Exit: a 5W+1H draft, either complete or with explicit, person-chosen open items.

**Path C — Greenfield, needs elicitation:**
- Before generating any questions, ask one meta-question first: batch a few questions together, or one at a time. Use the structured-choice tool for this.
- Then elicit 5W+1H in the chosen mode, batched sensibly — not all six W's in a single round.
- Exit: same as Path B.

**Sub-rule — inline inconsistency flagging (all paths):** if an answer during elicitation is internally inconsistent with what's already been established (not just incomplete — actually surprising or contradictory), flag it immediately, in the moment, rather than silently folding it into the draft and letting Stage 2 catch it later. This is a distinct job from Stage 2: Stage 1 catches raw inconsistency during *gathering*; Stage 2 confirms the resolved *synthesis* is correct. Resolving an odd answer early is cheaper than restating a muddled picture and finding out later.

**All three paths converge into Stage 2. No path — including Path A — skips the restatement gate.**

*Prevents: no single Phase in the retrospective maps directly here, since the original session had a repo from the start — this stage exists because the original guideline had no answer at all for a greenfield entry point.*

### Stage 2: Scope Restatement & Confirmation

**Entry:** immediately after Stage 1 produces any 5W+1H draft or repo-derived understanding — before Stage 3 starts.

**Mechanics:**
- Agent writes a short restatement — a few sentences of compression, not a verbatim transcription. The test is whether the agent's *understanding* matches, not whether its wording matches.
- For Path A specifically, the restatement must surface inferences made beyond what was literally said (e.g., "this looks single-tenant based on the absence of X") — silent, unchecked inference of this kind is a real, recurring failure mode in brownfield planning sessions.
- Ends with a direct ask: confirm, correct, or "close enough, continue."

**Three outcomes:**
1. **Flat correction** — treat as premise-invalidating even this early. Accept immediately, redraft, reconfirm. Does *not* loop back to Stage 1: Stage 1's job is gathering; a wrong restatement is a synthesis error, not a missing-information error.
2. **Partial correction** — patch the specific point, confirm just the delta, proceed. No need to redraft the whole statement for one detail.
3. **Confirmed / "close enough"** — proceed to Stage 3.

**Exit gate:** an explicit, affirmative confirmation. Silence or moving on to a different topic does not count as confirmation.

**Exit artifact:** the confirmed restatement is saved as an **Initial Scope Statement, confirmed [date]** — this becomes the opening section of the eventual architecture doc (Stage 7). If reopened later via Stage 6 or Stage 10, the old statement is superseded with a dated note, never deleted — same convention as every Changelog in this workflow.

**Loop protection:** if this gate goes through more than 3 unresolved redraft cycles without reaching confirmation, invoke the [Checkpoint Signal](#checkpoint-signal) rather than continuing silently.

*Prevents: silent, unchecked inference about an existing project (e.g. assuming a config file doesn't exist, or assuming which convention is current) going unconfirmed before being acted on.*

### Stage 3: Mechanism/Approach Decision

**Entry:** Stage 2 is confirmed.

**Exit gate:** a decision is only "locked" once (a) real, named options were compared against the project's actual constraints — not generic pros/cons — and (b) the comparison was explicitly checked against the Initial Scope Statement, including any Open Items in it. If the Scope Statement contains an unresolved Open Item that the decision would depend on, [Mechanism 6](#mechanism-6-dont-architect-around-an-open-item) applies: split the decision, delegate to Stage 4, or hand back to the person — never quietly design around the gap. The agent must say plainly whether it's presenting a tentative lean or a locked decision.

*Prevents: a mechanism decision made, then reopened entirely once the true intent/constraints surfaced later than they should have. Simulated testing of this stage also caught a live failure of its own: a verbal caution note ("this needs verification") sitting next to fully-reasoned concrete options that proceeded as if the gap were closed anyway. A disclaimer next to unverified content doesn't satisfy the caution requirement if the content around it acts as though the gap were already resolved — this is exactly what Mechanism 6 exists to block structurally.*

### Stage 4: Deep Research

**Entry:** Stage 3 surfaces open technical questions too broad for a single reply to responsibly cover from memory (library behavior, deployment mechanics, benchmark data), or a question was explicitly deferred here via Mechanism 6.

**Exit gate:** research must return as a structured artifact (findings, recommendations, caveats) *and* get checked against the Initial Scope Statement before any of it is treated as settled. Research that answers a question nobody in this project actually has is off-target, not "thorough." Research findings that bear on an unresolved Open Item narrow the option space — they do not close the Open Item themselves; that still requires the person's confirmation.

*Prevents: mostly locks in behavior that already worked well in the original session — a detailed, specific brief rather than a vague one. The gate exists so the specificity is required, not incidental.*

### Stage 5: Iterative Discussion

**Entry:** open questions remain that need person-by-person resolution.

**Exit gate:** every topic raised gets a substantive answer — see [Standing Mechanisms → Topic Handling](#topic-handling-mechanism-4) for how single vs. multi-topic messages are handled. Whichever mode is active (batched or sequenced), nothing gets silently dropped; if sequencing is active, the visible queue must reach empty.

*Prevents: a person explicitly asking for sequential handling, and the very next reply batching several answers together anyway. The queue mechanism exists specifically to make that kind of violation visible the moment it happens, not several turns later.*

### Stage 6: Scope-Driven Reconsideration

**Entry:** not linear. Triggers from *any* stage the moment new information invalidates an earlier decision's premise — confirmed by direct testing to correctly fire mid-Stage-2, and to correctly stay dormant through stretches where nothing warranted it.

**Exit gate:** the reopened decision is re-argued from scratch, not patched. If the new information actually changes the Initial Scope Statement itself (not just a downstream decision), the Scope Statement gets a superseded/dated update, not a silent edit.

*Prevents: a technical or design decision quietly staying locked in after the numbers or constraints behind it have genuinely changed — this stage formalizes handling that reversal cleanly by default, rather than depending on the agent happening to notice and handle it gracefully in the moment.*

### Stage 7: Document Compilation

**Entry:** enough decisions have accumulated that a real document is needed, not just chat answers.

**Exit gate:** the draft cannot be presented until it has:
- Passed the [Pre-Send Verification Pass](#pre-send-verification-pass-mechanism-2--3) (both lenses).
- Included the Initial Scope Statement, verbatim or lightly cleaned, in its opening section.
- Given every section in "Details" a non-empty **Origin** field (see [Mechanism 1](#mechanism-1-lightweight-requirements-traceability)).
- **After presenting:** an explicit, affirmative confirmation of the draft — same rule as Stage 2; silence or moving on does not count. This confirmation is Stage 8's entry condition.

*Prevents: a compiled document that only reflects the most recent state of a discussion, silently dropping earlier framings that were explicitly superseded along the way — pulling from the entire conversation and marking supersession explicitly is required by the gate, not left to memory.*

### Stage 8: Task/Execution Planning

**Entry:** Stage 7's architecture doc has been explicitly confirmed by the person (not merely "stable"). For phase > 1, the previous phase's [Stage 13](#stage-13-phase-closeout) closeout must also be complete, the architecture doc re-confirmed (or version-bumped with a Changelog row if it changed), and a new task-breakdown file `docs/tasks-<project>-phase-<N>.md` started — seeded by re-pitching the prior phase's Carry-over Log and its retrospective's "What to Change Next Phase" (nothing auto-inherited; see [Carry-over Gate](#carry-over-gate)). The prior phase's task breakdown stays as a historical record and is not deleted.

**Exit gate:** the task breakdown opens with a Phase Goal & Exit Criteria section, confirmed before any task starts; every task uses the six-field structure (implements / blocked by / acceptance check / interface contract / priority (`must`/`nice`) / docs); every architecture doc section maps to at least one task or is explicitly marked deferred (Task Index); real dependency analysis is required whenever parallelization is requested — not just relabeling existing groups into "Person 1/2/3." Any task with no clean mapping to an architecture doc section gets its own **Origin** field (see [Mechanism 1](#mechanism-1-lightweight-requirements-traceability) exception) so it doesn't become an untraceable orphan. If any task was renumbered or regrouped from an earlier draft (a Stage 10 correction, a track split/merge), a Task ID Provenance table (old ID → new ID → reason) is included — never renumber silently, since an already-created reference to the old ID (a doc cross-reference, or a GitHub issue from a prior Stage 9 pass) would otherwise go silently stale.

*Prevents: a parallelization request answered by relabeling existing groups into "Person 1/2/3" without checking what actually blocks what — real dependency analysis should be required by default, not something that only happens because the person specifically pushed for it.*

### Stage 9: Repo-Alignment

**Entry:** the person asks to place or commit the drafted docs into the actual repo.

**Exit gate:** two things must be **checked on disk**, never assumed, before answering: (a) whether the docs are genuinely ready to commit as-is, versus merely "reasonable"; (b) what naming/placement/agent-guidance-file conventions already exist in the repo. Answering "yes, ready" or picking a filename without actually checking either is a violation of this gate. If tasks will be represented as real issue-tracker issues, an Issue Tracker Rollout Plan (see [Document Set & Formats](#document-set--formats)) is drafted and confirmed — with the host (GitHub vs. GitLab, and GitLab tier) confirmed, not assumed — before any `gh issue create`/`glab issue create` command runs; the plan must include, as required steps rather than optional follow-ups, linking each task issue to its track via the host's real parent/child relation (GitHub sub-issue; GitLab epic or `relates_to` link) and wiring each `Blocked by` relationship as the host's real blocking link (GitHub issue dependency; GitLab `is_blocked_by` link, paid tiers), not just checklist/text lines that never update. The same plan also checks for and scaffolds issue + PR/MR templates if they are missing; this is the only place those instructions live.

*Prevents: consecutive wrong assumptions about repo state or current tooling conventions (e.g. assuming a guidance file doesn't exist when it does, or assuming outdated tooling guidance is still current) — made right after a principle already said to check first. This is the clearest case for why a gate has to be a structural stop, not a restated principle: the principle can exist and still get skipped under momentum.*

### Stage 10: Scope-Correction Pass

**Entry:** a late-surfacing fact changes the shape of the project — genuinely premise-invalidating, not a simple factual correction (those are handled inline, see [Handling Corrections and Scope Changes](#handling-corrections-and-scope-changes)).

**Exit gate:** cannot be satisfied by patching the newest section. Requires an explicit audit — every prior decision checked against the corrected scope, marked keep/revise/discard with a reason — before any file is touched. Any security-adjacent decision touched by the audit gets re-verified per [Mechanism 5](#mechanism-5-ai-caution-note-security-adjacent-decisions), not just carried forward under the new scope. Note: if [Mechanism 6](#mechanism-6-dont-architect-around-an-open-item) was already applied earlier, the audit may correctly conclude "nothing breaks" — because nothing was built on the shaky premise in the first place. That's a valid, and good, outcome of a real audit, not a sign the audit wasn't needed.

*Prevents: an architecture quietly drifting toward the wrong shape for many turns before a late-surfacing fact (an unrealized second stakeholder, a scope assumption that never held) gets caught — at which point the fix needs to audit every prior decision, not just the section being discussed when the fact came out. The gate makes the full-audit response mandatory the moment this stage triggers, rather than something the agent has to think to do on its own.*

### Stage 11: Final Consistency Sweep

**Entry:** a restructure or multi-file edit is about to be presented as complete.

**Exit gate:** a grep/search pass across every touched file for stray references to superseded names, labels, or assumptions must actually run, and its result must be reported explicitly — "checked, found nothing" or "found and fixed X" — never silently assumed clean.

*Prevents: a multi-file restructure presented as complete while stray references to superseded names or assumptions are still scattered across untouched corners of the changed files — the sweep should be default practice, not something that only happens when the stakes already feel high enough to remember.*

### Stage 12: Handoff Artifacts

**Entry:** the work is functionally done — docs compiled, tasks broken down, repo-aligned.

**Exit gate:** commit messages match the project's actual, checked conventions (not a generic default); the agent-guidance file states current-phase intent first, points to detail rather than inlining it, and — if a real gap exists — explicitly names what's *not yet defined* (e.g., business process vs. architecture) rather than staying silent on it. A README.md draft is also presented and confirmed before being written, built from the project's real, verified commands and conventions (Stage 9's checked state) — never generic boilerplate. Issue/PR template scaffolding is handled in [Stage 9](#stage-9-repo-alignment), not here.

*Prevents: a generic-default commit message that doesn't match the project's real convention, and — more importantly — silence on a genuinely undefined layer (like business process vs. architecture) instead of an honest "I don't have this information and shouldn't invent it." The gate locks in the second part especially: an explicit skeleton document (see [Document Set & Formats](#document-set--formats)) is required instead of a guess.*

### Stage 13: Phase Closeout

**Entry:** every `must` task is closed, or the person explicitly declares the phase over.

**Exit gate:** (a) each Phase Goal exit criterion checked, pass/fail recorded; (b) every unfinished task passed the [Carry-over Gate](#carry-over-gate) and is in the Carry-over Log; (c) Phase Retrospective (`docs/retrospectives/phase-<N>.md`) compiled from `docs/learnings.md` and the Completion Records — every "What's left" item and unchecked live-verification checkbox lands in its Outstanding section or is carried as an Open Item into the next phase — and it records the pre-deletion commit SHA (`git show <sha>:docs/tasks/...` recovers any per-task doc); (d) retrospective explicitly confirmed by the person — nothing is reset or deleted before this; (e) only then: `docs/learnings.md` reset and the phase's per-task docs (`docs/tasks/track-*/`) deleted; (f) a [Stage 11](#stage-11-final-consistency-sweep)-style sweep for `docs/tasks/track-` references in live docs, result reported — the historical task breakdown gets a one-line note pointing at the SHA; tracker issue bodies may keep the dead path, since the retrospective records the SHA; (g) durable rules promoted to the agent-guidance file (CLAUDE.md/AGENTS.md), and its current-phase section updated. The next phase's Stage 8 cannot start until this gate passes.

*Prevents: phase goals drifting into the next phase because scope wasn't fixed and nothing gated starting the next phase; per-task docs piling up with mixed lifespans (permanent verification, cross-task learnings, temporary decisions/gaps).*

## Standing Mechanisms

These apply across stages rather than belonging to a single one.

### Mechanism 1: Lightweight Requirements Traceability

A single **Origin** field, added to each numbered section in the architecture doc's "Details" — what triggered this decision (the Initial Scope Statement, a specific Stage 4 research finding, a Stage 10 scope-correction), referenced by stage and date rather than re-explained in full.

This is deliberately **not** a full bidirectional requirements-traceability matrix. Industry practice on this is consistent: heavyweight tracing (every requirement to every test through every commit) collapses under its own maintenance burden for teams without regulatory obligation to sustain it — teams abandon it within weeks once the overhead outweighs the value. One field, filled in once at doc-compilation time, gives enough backward traceability (why does this decision exist) without asking anyone to maintain forward links that don't serve this workflow's actual scale.

**Exit condition:** every Details section has a non-empty Origin field before the doc is presented (a line in the Checklist, not a separate document).

**Task breakdown doc — default and exception:**
- **Default:** no separate Origin field per task. The existing Task Index (architecture section → task ID) plus the architecture doc's own Origin field already gives a two-hop backward trace, which is sufficient at this scale.
- **Exception:** any task that does *not* map cleanly to an architecture doc section — e.g., something added directly during Stage 8 or Stage 10 that never got its own architecture section — gets its own explicit Origin field. Otherwise it's an orphan with no backward trace at all.

### Pre-Send Verification Pass (Mechanism 2 + 3)

Fires once, immediately before presenting any draft (architecture doc, task breakdown, agent-guidance file) — folded into the existing "draft before writing" principle, not a separate step. Runs two distinct lenses in sequence:

- **Quality lens:** unsupported claims, missing ruled-out alternatives, thin reasoning relative to the stated conclusion, a corrected premise that quietly crept back in.
- **Provenance lens:** every checkable claim in the draft is either verified-this-session or explicitly marked assumed. Assumed items get verified on the spot, or flagged as unconfirmed in the document itself — never silently presented as settled. This lens should *not* flag legitimate person-decisions (a preference the person stated) as needing verification — only factual/technical claims.

This is an internal check, not a new deliverable shown to the person. If it finds something unresolvable without more input, that becomes an explicit Open Item in the draft rather than something quietly smoothed over.

**Important:** a verbal caution note next to unverified content does *not* satisfy this pass if the content around the note proceeds as though the gap were already closed. See [Mechanism 6](#mechanism-6-dont-architect-around-an-open-item) for the structural fix — withholding the dependent content, not just labeling it.

### Topic Handling (Mechanism 4)

- **Default: batch.** When a message contains multiple separable topics, the default is to answer them together in one reply. This is cheaper for the person — less back-and-forth, less token cost — and matches the actual failure this mechanism guards against: violating an *explicit* request for sequential handling, not batching in general.
- **Sequenced mode activates only on explicit request** — "let's go one at a time," "discuss these in order," or similar. Once activated, it holds for the rest of that topic set; don't silently revert to batching mid-stream.
- **Mechanics while sequenced mode is active:** the first reply answers only the first topic and ends with an explicit queue line — "Queued: 2. [short label], 3. [short label]." Each subsequent reply pulls the next item, answers it, and re-shows what remains. The queue empties naturally; the last reply doesn't need a queue line.
- **Why the queue line matters:** it gives the person an immediate, visible way to catch a violation, rather than discovering several turns later that something got merged or skipped. It's also self-correcting — answering two things while claiming "queued: 3, 4" is visibly wrong the moment it's written.
- **Dependency edge case (applies in either mode):** if a later topic's answer genuinely depends on how an earlier one resolves, say so explicitly rather than silently reordering or forcing a premature answer — inline in batch mode, or as a queue annotation ("3 depends on how we land on 1") in sequenced mode.

### Mechanism 5: AI-Caution Note (Security-Adjacent Decisions)

Any decision touching authentication, authorization, secret handling, network exposure, or data-access boundaries gets an explicit callout: verify against current official documentation or advisories before treating as settled, even if the agent already searched, and even when it feels confident from training knowledge.

This is stricter than the general "verify before asserting" principle — for security-adjacent territory, verification is mandatory regardless of confidence level, because a confidently-wrong security default is categorically worse than a confidently-wrong dependency choice.

Applies retroactively: if a Stage 10 scope-correction touches a security-adjacent decision made earlier without this flag, that's a trigger to re-verify it now, not just carry it forward unexamined.

**Note on how this composes with Mechanism 6:** a caution note by itself is not sufficient — see the worked example under [Stage 3](#stage-3-mechanismapproach-decision), where a verbal caution note sat next to fully-reasoned options that proceeded as though the underlying question were already resolved. Mechanism 5 governs the *tone and rigor* of security-adjacent reasoning; Mechanism 6 governs *whether that reasoning should proceed at all* given an open dependency. Both can and should apply to the same decision simultaneously.

### Mechanism 6: Don't Architect Around an Open Item

Distinct trigger from Mechanism 5: this fires on **any** confirmed document containing an explicit Open Item, not only security-adjacent ones. The question isn't "what kind of decision is this," it's "does this decision depend on something already flagged as unresolved."

**Rule:** no later stage may treat an Open Item as settled enough to design concrete options around — even hedged, even offered as "just a starting point." A caveat sitting next to content that proceeds as if the gap were closed does not satisfy this; the caveat and the content contradict each other.

**Correct response when a decision depends on an Open Item — exactly one of:**
- **Split the decision.** Proceed on the parts that don't depend on the open item; explicitly defer the part that does.
- **Delegate to Stage 4** if it's a factual/technical unknown a search could actually resolve.
- **Hand back to the person** if it's something only they (or their stakeholders) can answer — never silently fill the gap with a plausible-sounding default dressed as "for discussion."

This is a sharper, more specific version of the general "mark unconfirmed values explicitly" rule: that rule governs *how* you label something unverified; this one governs *what you're allowed to build around* an unverified thing at all. The two mechanisms are kept separate — not folded into one — because collapsing them would mean this rule only gets remembered in security contexts, when the failure it guards against applies just as much to a mundane open item as a compliance-sensitive one.

### Checkpoint Signal

Any gate requiring explicit confirmation (Stage 2's restatement, Stage 3's mechanism lock, Stage 5's discussion loop, Stage 7's document draft, Stage 8's task-breakdown draft, Stage 13's retrospective) tracks how many redraft cycles it's gone through **without reaching confirmation**. After **3** unresolved cycles on the same gate, surface a soft signal rather than continuing silently:

> "We've revised this a few times — want to lock in what we have now and carry anything still unsettled forward as an explicit Open Item, or keep refining?"

This is not a hard stop — the person can say "keep going" — but it forces an explicit choice rather than letting the loop run on the assumption that one more revision will finally land it. The risk this guards against is not just wasted time: the longer an ungrounded, unresolved discussion runs, the more likely the agent starts filling gaps with plausible-sounding-but-unverified content instead of staying anchored to what's actually been confirmed.

### Carry-over Gate

A task leaves the current phase only if its Priority is `nice`, or it is reclassified from `must` with a written reason confirming the phase goal still holds. Otherwise the phase is not done. Every carry-over goes into the Task Breakdown's Carry-over Log. **Circuit breaker (Shape Up):** carried-over work is re-pitched in the next phase's Stage 8, not auto-inherited — it competes for scope like any new work.

### Learnings Promotion

During the phase, learnings go into `docs/learnings.md` (and optionally a task's Completion Record). A general learning is promoted when it's found, not held until closeout: rule-like → the agent-guidance file (CLAUDE.md/AGENTS.md); decision → `decisions.md` or an ADR. Record the destination on the entry. Stage 13 compiles the log into the retrospective and resets it.

### Structured-Choice Escape Hatch

Any structured-choice question — especially during Stage 1 or Stage 5 elicitation — should include a way to answer outside the offered options ("other, let me explain") or otherwise leave room for free text. Forcing a real, possibly-messy situation into 2–4 clean buckets risks exactly the kind of premature narrowing that caused a mechanism decision to need reopening later — the person needed room to say "it's actually more complicated than that" before the decision was even walkable. In practice, the person doesn't need a labeled escape-hatch button to use this — a structured-choice reply doesn't prevent free text either; the person can select an option and still add explanation, or ignore the buttons and just write prose. The point of naming this as a standing rule is that the agent should never *design* a question that forecloses that possibility.

## Document Set & Formats

A complete set for this kind of project typically includes:

| Document | Purpose | Format shape |
|---|---|---|
| Architecture doc | The what/why of the technical design | Metadata block → ToC → Initial Scope Statement → numbered sections (each with an Origin field) → Open Items → References → Changelog |
| Task breakdown | Assignable, parallelizable units of work | Metadata block → ToC → how-to-use → phase goal & exit criteria → team-size/fallback notes → coordination rules → grouped tasks (implements/blocked-by/acceptance-check/interface-contract/priority/docs, plus Origin where a task doesn't map to an architecture section) → deferred work → sync points → command reference → cross-reference index → Changelog |
| Business-process skeleton (when architecture and process are genuinely different questions) | Names what's *not yet decided* about real-world process, explicitly, rather than letting it go undocumented | Metadata block → ToC → why-this-exists → what's-defined-elsewhere → numbered open-question sets → how-to-use → Changelog |
| Future/deferred-scope reference | Captures out-of-scope thinking so it isn't lost, without implying it's a commitment | Metadata block → ToC → what-this-is-and-isn't → origin → deferred items → if-picked-up-later → Changelog |
| Decisions log (`decisions.md`, optional) | Durable record of sub-ADR decisions so they don't live only in chat/commits | One-line purpose → dated entries newest-first (decision → why → ruled out → resolves/supersedes) |
| Agent-guidance file (`CLAUDE.md` / `AGENTS.md`) | Keeps future agent work aligned with current scope and conventions | Current-phase intent first → repo layout → working rules → commands → architecture pointers (not inlined detail) → explicit note on anything genuinely undefined |
| README (Stage 12, alongside the agent-guidance file) | Human-facing setup/contribution doc — a different audience than the agent-guidance file, and (unless the project says otherwise) not excluded from client handoff | Quick start (verified prerequisites/commands) → dev workflow (commits, pre-commit/CI) → any local tooling setup → deployment → product-specific sections as needed |
| Issue Tracker Rollout Plan (Stage 9, only if tasks become real GitHub/GitLab issues) | Bridges a confirmed Task Breakdown into actual repo state, reviewed before running | What-this-is → how-to-use (issue creation → tracking issues → sub-issue links → dependency links → cross-reference back into the Task Breakdown) → setup (milestones/labels) → per-track commands → Changelog |
| Task Completion Record (generated per task, during implementation — not part of the planning arc itself) | Records what actually shipped for one task, at its own doc path | Status → what changed → verification done → what's left → learnings (optional, each "promoted to X" or "task-local") |
| Learnings log (`docs/learnings.md`, optional, live during a phase) | Gets learnings to other tasks mid-phase, before closeout | Entries newest-first: date → task → learning → promoted-to |
| Phase Retrospective (Stage 13, `docs/retrospectives/phase-<N>.md`) | Permanent phase record; supersedes and replaces that phase's per-task docs | Goal met? → exit criteria results → shipped tasks → carry-overs w/ reasons → outstanding/open items → promoted learnings → decisions/gaps resolved → change next phase → Changelog |

**Universal formatting rules, regardless of document:**
- A metadata block (version, last-updated date, status) at the top of every substantive doc.
- A Changelog table at the bottom, with real entries explaining *why* something changed, not just *that* it changed.
- Explicit "Open Items" or "Open Questions" sections for anything genuinely unresolved — never let an unresolved question disappear silently into prose.
- Cross-references between documents by name and section, so no single document needs to duplicate another's content.
- References/citations only where an external claim was actually verified (a search, a fetched doc) — mark placeholder/unconfirmed values explicitly as such, never present them as settled.
- The architecture doc's opening section is the Initial Scope Statement from Stage 2, confirmed and dated, not a paraphrase written fresh at compile time.

## Collaboration Rules

- **No file is created or edited without explicit confirmation of a prior draft**, unless the person has clearly pre-authorized moving straight to execution for a specific, bounded task.
- **Structured choice tools over open-ended asks** when narrowing a decision — faster for the person to answer, forces options to be concrete, and must always leave room for free-text explanation (see the Escape Hatch mechanism above).
- **Verify before asserting.** If a claim can be checked, check it — don't rely on general knowledge where specific, current facts are available and would change the answer.
- **Flag your own judgment calls.** When making a design choice the person didn't explicitly specify, say so plainly rather than presenting it as the only possible answer.
- **Commits and code changes follow the project's own existing discipline** — check for this convention before assuming a generic default.
- **Default to batching multiple answers together**, per Mechanism 4, unless the person explicitly asks for sequential handling.

## Handling Corrections and Scope Changes

Three distinct patterns, each worth a specific response, not a single generic "apologize and redo":

1. **A factual/technical correction** (a wrong number, a misremembered library behavior). Fix it directly, verify if possible, move on — no extended self-criticism needed.
2. **A premise-invalidating revelation.** Treat as a real stop-and-reassess moment — this is [Stage 6](#stage-6-scope-driven-reconsideration) or [Stage 10](#stage-10-scope-correction-pass) depending on how far along the session is: lay out the trade-offs plainly, audit prior decisions explicitly against the corrected scope, don't just patch the newest section.
3. **A person correcting your restatement of their own point.** Accept immediately, restate correctly, and check whether the wrong version already propagated into any drafted document — it usually needs fixing in more than one place.

In all three cases: update the relevant document's own Changelog with what changed and why, rather than silently overwriting the previous version's reasoning.

## Agent-Guidance File Requirements

Whatever the file is called, for it to actually keep an agent aligned across a multi-phase or multi-person project, it generally needs the items below.

**Which file:** ask whether to produce `CLAUDE.md`, `AGENTS.md`, or both. Claude Code reads `CLAUDE.md` natively, not `AGENTS.md`. If both are wanted, `CLAUDE.md` starts with `@AGENTS.md` (import) and adds Claude-specific content below it, or is a symlink to `AGENTS.md` if there is none. Re-verify against current docs if much time has passed.

**Guidance, not enforcement:** the file is context the agent tries to follow, with no guarantee. A rule that must fire at a fixed point or can be checked mechanically (e.g. commit-message format) belongs in a hook or tooling config. The file holds judgment calls a hook can't make (e.g. which files belong in one commit).

- **Current-phase intent stated first**, with critical rules near the top, since later sections are more likely to be summarized away after compaction.
- **Pointers to detailed docs, not inlined detail** — keep the guidance file itself short (about 200 lines at most). This extends to task-specific workflow rules (not just architecture docs): a rule that only applies to one kind of task (e.g. "when authoring a GitHub issue, also do X") belongs in a skill loaded on invocation, with a one-line pointer left in its place — not inlined and resident every session regardless of what that session is doing.
- **The approval-before-writing rule** (or whatever the project's actual equivalent is), stated explicitly if it's a standing preference that should persist across sessions.
- **No agent-tool-specific config directory ever committed to the project repo** (`.claude/skills/`, `.cursor/rules/`, `.windsurfrules`, `.clinerules`, etc.). Shared guidance goes in this file or project docs. Per-tool automation stays in user-level config.
- **Re-read a file before editing it** if someone else edited it earlier or this is a fresh session. This is not needed before every edit once the current content is in context.
- **Commit/change-grouping conventions**, so agent-produced commits match the human team's own discipline — concrete split/group criteria, the AI-attribution-trailer question surfaced explicitly, and a `type(scope):` header stated as a convention even if it isn't enforced.
- **A branch-naming and lifecycle convention**, if feature branches are used: the naming pattern, the base branch, and whether merged branches get deleted. State what already exists. Propose `<type>/<short-slug>` only if nothing does.
- **Doc version-bump discipline:** bump only for a genuine decision. A typo or cross-reference fix gets no bump or Changelog row, only a mention in the commit.
- **No second-person address** ("you", "your") in project content. Use third person or team voice. This does not apply to quoted external titles or text.
- **Ownership rules** for any shared resource multiple parallel workstreams might otherwise edit concurrently.
- **Standing invariants stated once, applicable everywhere** — a security rule, a scope boundary — rather than repeated per-section or left implicit.
- **An explicit acknowledgment of what's *not* yet defined** — per Stage 12's exit gate, silence on a genuine gap is not acceptable here.
- **A References section** for anything taken from an external source.
- **A pointer to any process convention that must carry into the next phase's doc** (task granularity, Provenance-table format, labeling scheme). A convention that lives only in one phase's doc does not carry over on its own.
- **Phase conventions, as pointers:** the learnings log (`docs/learnings.md`) and its promotion rule, the retrospectives path (`docs/retrospectives/`), task-doc paths (`docs/tasks-<project>-phase-<N>.md`, `docs/tasks/track-<N>-<slug>/`), the Priority field, and the Carry-over Gate. Stage 13 updates the current-phase section.

## Checklist

- [ ] Stage 1 completed via the correct path (existing / greenfield-clear / greenfield-elicit), including the inline-inconsistency check where relevant
- [ ] Stage 2's Initial Scope Statement confirmed explicitly and saved, before any mechanism decision started
- [ ] Confirmed real scope/roadmap before locking an architecture decision (Stage 3 gate)
- [ ] No decision was designed around an unresolved Open Item (Mechanism 6) — split, delegated, or handed back instead
- [ ] Delegated genuinely broad research rather than guessing at specifics (Stage 4)
- [ ] Topic handling followed Mechanism 4's default (batch unless sequencing was explicitly requested)
- [ ] Security-adjacent decisions got the explicit caution note and were actually verified, not just labeled (Mechanism 5)
- [ ] Verified claims rather than asserting from memory where it mattered
- [ ] Pre-Send Verification Pass run on every draft before presenting (both lenses)
- [ ] Every architecture doc Details section has a non-empty Origin field
- [ ] Produced a versioned architecture doc with Open Items and a Changelog, opening with the confirmed Initial Scope Statement
- [ ] Produced a task breakdown with real dependency analysis and Origin fields on any orphaned tasks, plus a Provenance table if any task was renumbered/regrouped from an earlier draft
- [ ] If tasks became real issues in the host's issue tracker, a Rollout Plan was drafted and confirmed first (host and tier confirmed, not assumed), wiring real parent/child and blocking relations as required steps where the host/tier supports them — stated explicitly where it doesn't — not just checklist/text lines, and checked for/scaffolded issue + PR/MR templates
- [ ] Drafted and confirmed a README.md alongside the agent-guidance file, built from verified commands/conventions (Stage 12)
- [ ] Separated architecture from business process explicitly, if they're genuinely different questions here
- [ ] Checked the project's existing conventions on disk before introducing new ones (Stage 9)
- [ ] Did a full-audit scope-correction pass if a premise-invalidating fact surfaced (Stage 10), not just a patch
- [ ] Did a final consistency sweep and reported its actual result (Stage 11)
- [ ] Updated or created the agent-guidance file to reflect current-phase intent, with any genuine gap named explicitly (Stage 12)
- [ ] Phase Goal & Exit Criteria written before any task started; every task has a Priority
- [ ] Every carry-over passed the Carry-over Gate and was logged
- [ ] General learnings promoted when found, destination recorded on each entry
- [ ] Phase closed out (Stage 13) — retrospective confirmed before learnings reset and per-task docs deleted — before next phase's Stage 8

## Changelog

| Version | Date | Change |
|---|---|---|
| 2.6.0 | 2026-09-29 | Fixed seams an independent review found from the batched v2.3–2.5 edits. The task structure is now counted as six fields (Priority was added without updating the "five-field" references). Stage 13's per-task deletion conflicted with "never let unresolved things disappear", so the retrospective now captures outstanding items and the pre-deletion commit SHA, and live references are swept afterwards. Stage 13 compiled and reset learnings before confirmation, which violated draft-before-write; it now confirms first, then resets and deletes. The phase-to-phase handoff was undefined; it is now one breakdown file per phase, seeded from the carry-overs and the retrospective. Rollout labels weren't phase-scoped; they are now `phase:`/`track:`/`priority:`. Also: promotion targets the agent-guidance file rather than AGENTS.md by name, the checklists are back in sync, and the Checkpoint Signal covers Stage 13. |
| 2.5.0 | 2026-09-29 | Added Stage 13 (Phase Closeout) and made it part of Stage 8's entry for phase > 1. Added the Carry-over Gate and Learnings Promotion mechanisms, and the Phase Retrospective and Learnings log document types. The Task Breakdown gains Phase Goal & Exit Criteria, a Priority field, a Carry-over Log, and track-scoped Docs paths. Why: in a real multi-phase build, Phase 2 goals drifted into Phase 3 because scope wasn't rigid and nothing gated the next phase; per-task docs also mixed three lifespans (permanent verification, cross-task learnings, temporary decisions/gaps). Discipline borrowed from Scrum, Shape Up and PMBOK lessons-learned, without their ceremonies. |
| 2.4.0 | 2026-09-29 | Added optional Decisions Log document type (sub-ADR decisions), defining the previously undefined `decisions.md` reference. Stage 7 now ends on explicit person confirmation (same rule as Stage 2), and that confirmation is Stage 8's entry condition. Checkpoint Signal scope extended to the Stage 7/8 drafts, because both were confirmation loops without loop protection. Checklist's issue-rollout line made host-agnostic, matching the GitHub→Issue Tracker Rollout Plan generalization. Recorded the incident behind the cross-phase-convention pointer requirement: on 2026-09-27 a real project's task-granularity and Provenance-table conventions lived only in one phase's task doc, with nothing in the agent-guidance file to carry them into the next phase. |
| 2.3.0 | 2026-09-29 | Synced Agent-Guidance File Requirements with SKILL.md, which calls this file authoritative but had moved ahead of it. Added: CLAUDE.md vs. AGENTS.md choice and the `@AGENTS.md` import pattern, the hook-vs-guidance distinction, no committed agent-tool config dirs, re-read-before-edit, branch naming/lifecycle, doc version-bump discipline, the no-second-person rule, the References section, and the cross-phase convention pointer. Stage 9 now owns issue/PR template scaffolding, and Stage 12 points to it. |
| 2.2.0 | 2026-09-07 | Agent-Guidance File requirements and template now say explicitly to move task-specific workflow rules (not universal ones) out of the always-loaded file into a skill with a one-line pointer left behind — derived from a real project doing exactly this retroactively after a `/doctor`-style health check found GitHub issue/PR-authoring rules bloating its always-loaded `AGENTS.md`. |
| 2.1.0 | 2026-09-07 | Added three new document types, derived from a real project's post-planning conventions this guideline previously had no template for: README (Stage 12, alongside the agent-guidance file — human-facing, not excluded from client handoff by default), GitHub Issues Rollout Plan (Stage 9, required when tasks become real GitHub issues — bakes in sub-issue linking and issue-dependency wiring as required steps, since a real rollout skipped both and left blocked-status and hierarchy as unmonitored text for days before the gap was caught), and Task Completion Record (generated per task during implementation, not part of the planning arc itself, but given a shape since it's a real reusable artifact). Also added a Task ID Provenance table to the Task Breakdown template/Stage 8 exit gate (for when tasks are renumbered/regrouped) and a `GitHub Issue` field once a real issue number exists. See `document-templates.md` for the full shapes. |
| 2.0.0 | 2026-08-16 | Full rewrite: converted narrative stages into gated stages (entry/exit conditions, each tied to a specific class of failure); added Stage 1 (Establish Ground Truth, with existing/greenfield-clear/greenfield-elicit branching) and Stage 2 (Scope Restatement & Confirmation) ahead of the original session arc; renumbered all stages starting at 1; added six standing mechanisms (lightweight requirements traceability, merged Pre-Send Verification Pass, topic-handling with batch-first default, AI-caution note for security-adjacent decisions, "don't architect around an open item," and the Checkpoint Signal for stalled confirmation loops); added the structured-choice escape-hatch rule. Design validated via a full simulated run across all 12 stages, which surfaced and fixed one live design gap (a verbal caution note alone doesn't block architecting around an open item — led directly to Mechanism 6) and reversed one initial design choice (topic handling defaults to batching for response economy, not to queuing by default). Removed the project-specific retrospective reference document from the shared package before distribution (contained identifying project history) and rewrote all failure-mode descriptions to be self-contained rather than pointing to it. |
| 1.0.0 | 2026-08-15 | Initial version, generalized from a real project's architecture-planning session. |
