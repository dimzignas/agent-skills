---
name: blueprint
description: Run a structured, gated, multi-stage session to take a project — existing or brand new — from a rough idea to a documented architecture, a parallelizable task breakdown, and an aligned agent-guidance file (CLAUDE.md/AGENTS.md). Use whenever the user wants to plan a new backend/system architecture, redesign an existing app's architecture, break an architecture into tasks for a team or AI-agent-assisted parallel execution, create/update a CLAUDE.md or AGENTS.md for a new phase, or start planning a brand-new project from scratch (including if they aren't yet sure what to build). Trigger for "help me design the backend for X", "how should we architect Y", "break this into tasks my team can work on in parallel", "update our CLAUDE.md for this new phase", or "I want to build something but I'm not sure what yet" — even without the word "architecture". Also trigger when compiling an ad-hoc architecture discussion into documentation.
---

# Architecture Planning Session

> **Last updated:** 2026-09-29 — tracks `architecture-planning-guideline.md` v2.6.0

A skill for running the kind of session that takes a project — existing codebase or blank slate — from a rough idea to a documented architecture, a task breakdown multiple people or agents can execute against, and an agent-guidance file that keeps future work aligned. This is a **process and formatting** skill, not a technology-specific one.

This skill is a distilled version of `references/architecture-planning-guideline.md` — read this in full before compiling a final architecture doc, a task breakdown, or handling a scope-correction moment. This SKILL.md is the fast-reference version for staying oriented turn-to-turn.

**Why gated, not just principled:** every documented failure in the original session was a case of a *known* rule being skipped under conversational momentum, not a missing rule — including "one topic at a time" being violated on the very next turn after being stated as a hard rule. So each stage below has a real entry condition and a real exit gate, not just a description of what tends to happen. Skipping a step means actively overriding a gate, not just forgetting a principle.

## Core principles (apply throughout, not just at specific stages)

1. **Ground every recommendation in the real, current state.** Read the actual codebase/repo/config before proposing anything — don't answer from the prompt text alone. Verify checkable technical claims via search or by checking the repo rather than asserting from memory.
2. **Default to batching, not sequencing.** Answer multiple separable topics together in one reply by default — it's cheaper for the person. Only switch to strict one-at-a-time handling when the person explicitly asks for it, and once they do, hold that mode for the rest of that topic set. See "Topic handling" below.
3. **Draft before writing.** For any nontrivial plan, propose it in chat first, flag your own judgment calls as challengeable, and wait for explicit confirmation before creating or editing files — unless clearly pre-authorized.
4. **Reversals are normal.** When new information invalidates an earlier decision, reopen and re-argue it from scratch. Acknowledge the change, update the relevant Changelog, don't defend a now-wrong earlier answer.
5. **Don't invent business process or product intent.** If a business-process question doesn't have a documented answer, say so plainly and produce an open-questions document rather than guessing.
6. **Match the project's existing conventions first.** Check what already exists — commit style, task runner, docs structure, agent-guidance file — before proposing something new.
7. **Never architect around an open item.** An explicit Open Item anywhere in the confirmed record blocks concrete design work that depends on it — even hedged, even "just as a starting point." Split the decision, delegate to research, or hand back to the person. A verbal caveat next to content that proceeds as if the gap were closed does not satisfy this.
8. **Don't let a confirmation loop run forever.** After 3 unresolved redraft cycles on the same gate, surface a soft "lock in or keep refining?" choice rather than continuing silently — see Checkpoint Signal below.

## The session arc — gated stages

Stage 6 is a standing pattern, not a fixed linear step — it can trigger from any other stage the moment a premise-invalidating fact surfaces.

| # | Stage | Entry | Exit gate |
|---|---|---|---|
| 1 | **Establish Ground Truth** | Start of any session | Branch by project type (see below); real files read or a confirmed 5W+1H draft produced |
| 2 | **Scope Restatement & Confirmation** | Stage 1 produces a draft | Explicit affirmative confirmation from the person; saved as "Initial Scope Statement, confirmed [date]" |
| 3 | **Mechanism/Approach Decision** | Stage 2 confirmed | Real named options compared against actual constraints and checked against the Scope Statement; no locking around an unresolved Open Item |
| 4 | **Deep Research** | Stage 3 surfaces questions too broad for memory, or a Mechanism 6 deferral | Structured artifact returned, checked against Scope Statement before treated as settled |
| 5 | **Iterative Discussion** | Open questions remain | Every topic gets a substantive answer; if sequencing was requested, the visible queue reaches empty |
| 6 | **Scope-Driven Reconsideration** | *Any stage*, when a premise changes | Reopened decision re-argued from scratch; Scope Statement updated if it's actually affected |
| 7 | **Document Compilation** | Enough decisions accumulated | Passes Pre-Send Verification Pass; opens with the confirmed Scope Statement; every Details section has an Origin field; explicit affirmative confirmation of the draft from the person (silence/moving on doesn't count) |
| 8 | **Task/Execution Planning** | Stage 7's architecture doc explicitly confirmed; for phase > 1, previous phase's Stage 13 closeout complete, architecture doc re-confirmed (or version-bumped), and a new `docs/tasks-<project>-phase-<N>.md` seeded by re-pitching the prior Carry-over Log + retrospective's "What to Change" (prior breakdown kept as history) | Phase Goal & Exit Criteria written; six-field tasks (implements/blocked-by/acceptance-check/interface-contract/priority/docs); real dependency analysis if parallelizing; every architecture section mapped or deferred; orphan tasks get their own Origin field |
| 9 | **Repo-Alignment** | Person asks to commit docs | Actual on-disk check of readiness and existing conventions — never assumed; if tasks become real issues, Issue Tracker Rollout Plan confirmed first, including issue + PR/MR template scaffolding (host confirmed; paths per `references/document-templates.md`) |
| 10 | **Scope-Correction Pass** | A late fact invalidates a premise | Full audit table of every prior decision against corrected scope — not a patch to the newest section |
| 11 | **Final Consistency Sweep** | A restructure is about to be presented | Grep/search pass actually run and result reported explicitly |
| 12 | **Handoff Artifacts** | Work is functionally done | Commit convention checked, not assumed; agent-guidance file states current-phase intent first and names any genuine undefined gap explicitly; README.md draft presented and confirmed, built from verified commands (no boilerplate); issue/PR template scaffolding confirmed done per Stage 9 (not repeated here) |
| 13 | **Phase Closeout** | All `must` tasks closed, or person explicitly declares phase over | Exit criteria checked; carry-overs logged via Carry-over Gate; Phase Retrospective compiled (learnings, outstanding items, pre-deletion commit SHA) → person confirms → *then* `docs/learnings.md` reset, per-task docs deleted, `docs/tasks/track-` refs swept from live docs; durable rules promoted to the agent-guidance file (CLAUDE.md/AGENTS.md) and its current-phase section updated. Next phase's Stage 8 blocked until done |

Full detail, worked examples, and the specific historical failure each gate prevents: `references/architecture-planning-guideline.md`.

### Stage 1 branch detail

- **Existing project** → get repo access → size self-selects via "what area does this concern": small/medium scope scans the whole relevant area first (Document-First); large/monorepo scope gets a rough intent statement first, then documents only relevant areas (PRD-First).
- **Greenfield, clear picture** → draft 5W+1H from what's given. If incomplete, don't silently proceed or unilaterally interrogate — offer the person a choice: ask a couple things, or run with it and flag the gap as an open item.
- **Greenfield, needs elicitation** → ask a meta-question first (batch questions, or one at a time?) before generating any content questions, then elicit 5W+1H in the chosen mode.
- **All paths:** flag internally inconsistent answers immediately, in the moment — don't wait for Stage 2 to catch them. All paths converge into Stage 2; none skip it.

## Document set to produce

Read `references/document-templates.md` for full structural templates before writing any of these.

| Document | When to create it | Core structure |
|---|---|---|
| Architecture doc | Once mechanism/approach and roadmap are settled | Metadata → ToC → Initial Scope Statement → TL;DR → Key Findings → **Details, structured as arc42-style named sections** (Context & Scope, Constraints, Solution Strategy, Building Block View, Runtime View, Deployment View, Crosscutting Concepts — tech stack lives here, Architectural Decisions in ADR form, Quality Requirements, Risks & Technical Debt, Glossary — each with Origin) → Recommendations → **Non-Goals** → Open Items → References → Changelog |
| Task breakdown | Once architecture doc exists and work needs assigning/parallelizing | Metadata → ToC → how-to-use → team-size/fallback → coordination rules → grouped tasks (six-field incl. Priority + Origin for orphans); one file per phase → deferred work → sync points → command reference → cross-reference index → Changelog |
| Business-process skeleton | When architecture and real-world process are genuinely different, unanswered questions | Metadata → ToC → why-this-exists → what's-defined-elsewhere → numbered open-question sets (no invented answers) → how-to-use → Changelog |
| Future/deferred-scope reference | When something gets explicitly scoped out but shouldn't be lost | Metadata → ToC → what-this-is-and-isn't → origin → deferred items → if-picked-up-later → Changelog |
| Decisions log (`decisions.md`, optional) | Only when the project already keeps one (Core Principle 6), or when small resolved decisions (config choices, minor "X over Y", resolved gaps, Stage 6/10 fallout below ADR significance) start piling up with nowhere durable to go — offer it, don't impose it | Title → one-line purpose → entries newest-first: dated heading → what was decided → why → ruled out (if anything) → what it resolves/supersedes, if anything |
| Agent-guidance file | Any time phase/scope/conventions change enough that current guidance would mislead an agent | See "Agent-guidance file" below |
| README | Stage 12, alongside the agent-guidance file | Quick start (verified commands) → dev workflow (commits, pre-commit/CI) → local tooling → deployment → product-specific sections |
| Issue Tracker Rollout Plan | Stage 9, only if tasks become real GitHub/GitLab issues | What-this-is → how-to-use → setup (milestones/labels, issue + PR/MR templates) → per-track tracking issues → per-track commands → Changelog |
| Task Completion Record | Per task, during implementation (outside the planning arc) | Status → what changed → verification done → what's left → learnings (optional) |
| Learnings log (`docs/learnings.md`, optional) | Live during a phase, when a learning must reach other tasks before closeout | Entries newest-first: date → task → learning → promoted-to |
| Phase Retrospective (`docs/retrospectives/phase-<N>.md`) | Stage 13; supersedes that phase's per-task docs | Goal met? → exit criteria → shipped → carry-overs → outstanding/open items → promoted learnings → decisions/gaps resolved → change next phase → Changelog |

**Universal formatting rules:** metadata block at top; Changelog explaining *why*, not just *that*; explicit Open Items sections — never let unresolved things disappear into prose; cross-reference by name/section instead of duplicating; mark unconfirmed values explicitly as unconfirmed, never as settled fact; the architecture doc opens with the Stage 2 Initial Scope Statement verbatim/lightly cleaned, not a fresh paraphrase.

## Standing mechanisms (apply across stages)

- **Lightweight traceability (not a full RTM):** one Origin field per architecture-doc Details section — what triggered the decision, referenced by stage/date. Task breakdown gets Origin only on tasks that don't map to any architecture section (orphan prevention), not on every task — the existing Task Index plus the architecture doc's Origin already gives sufficient two-hop tracing.
- **Pre-Send Verification Pass:** before presenting any draft, run two lenses — quality (unsupported claims, missing ruled-out alternatives, a corrected premise creeping back in) and provenance (every checkable claim marked verified-this-session or assumed; assumed items get verified or flagged, never silently presented as settled). Don't flag legitimate person-decisions as needing verification.
- **Topic handling:** default to batching separable topics into one reply. Sequenced/queued mode only activates on explicit request, and once active, the first reply answers only the first topic and ends with a queue line ("Queued: 2. [label], 3. [label]"); each reply after that pulls the next item.
- **AI-caution note (security-adjacent):** any decision touching auth, secrets, network exposure, or data-access boundaries gets an explicit "verify against current docs before treating as settled" callout — mandatory regardless of confidence, stricter than the general verify-before-asserting rule. Applies retroactively if Stage 10 touches an earlier undecorated security-adjacent decision.
- **Don't architect around an open item:** see Core Principle 7 — unlike the caution note above, it fires on *any* Open Item, not just security ones.
- **Checkpoint Signal:** track redraft cycles per confirmation gate (Stages 2, 3, 5, 7, the Stage 8 task-breakdown draft, and the Stage 13 retrospective); after 3 unresolved cycles, surface an explicit lock-in-or-keep-refining choice.
- **Carry-over Gate:** a task leaves the phase only if `nice`, or reclassified with a written reason confirming the phase goal still holds — else the phase isn't done. Carried-over work is re-pitched in next phase's planning, never auto-inherited.
- **Learnings Promotion:** promote general learnings during the phase (rule-like → the agent-guidance file (CLAUDE.md/AGENTS.md); decision → decisions.md/ADR), not at closeout.
- **Structured-choice escape hatch:** any structured-choice question, especially in Stage 1/5 elicitation, should leave room for "other, let me explain" or free text — never design a question that forecloses that.

## Agent-guidance file (CLAUDE.md / AGENTS.md)

**Ask the user which to produce if not already clear**: Claude Code-specific `CLAUDE.md`, tool-agnostic `AGENTS.md`, or both. Confirmed against Anthropic's own docs (2026-08-28, re-verify if this session is much later — conventions shift): Claude Code reads `CLAUDE.md`, not `AGENTS.md`, natively. If both are wanted, create a `CLAUDE.md` that starts with `@AGENTS.md` (import syntax) and appends Claude-specific content below it, or symlink `CLAUDE.md` to `AGENTS.md` if no Claude-specific content is needed.

**CLAUDE.md is context, not enforced configuration** — Claude reads it and tries to follow it, but nothing guarantees compliance, especially for vague or conflicting instructions. An instruction that must fire at a specific point (before every commit, after every file edit) or is mechanically checkable belongs in a hook or actual tooling config instead — CLAUDE.md is for guidance and judgment calls a hook can't make (e.g., *which* files belong in one commit), not for anything that needs guaranteed enforcement (e.g., *whether* a commit message matches a required format — that's a `commit-msg` hook's job).

Whichever file, it needs at minimum:
- **Current-phase intent stated first**, and non-negotiable/critical rules placed near the top generally — official guidance notes that if a long session gets compacted, later sections are more likely to be summarized away.
- **Pointers to detailed docs, not inlined detail** — keep it short (officially recommended ceiling is 200 lines; longer files consume more context and reduce instruction adherence).
- **Headers and bullets over dense paragraphs**, and specific/verifiable phrasing over vague adjectives (official example: "use 2-space indentation" over "format code properly").
- **The project's actual approval-before-writing convention**, if one exists — checked, not assumed.
- **No agent-tool-specific extension/rules/skill directory ever committed to the project repo** — whatever a given tool calls it (`.claude/skills/`, `.cursor/rules/`/`.cursorrules`, `.windsurfrules`, `.clinerules`, etc.). Shared guidance that should reach every agent belongs in this file or the project's own docs; personal per-tool automation stays in that tool's own global/user-level config, never checked into the project.
- **Re-read a file before editing it if it's been edited earlier by someone else, or this is a fresh session** — not required before every single edit within a session where the current content is already in context.
- **Commit/change-grouping conventions** matching the project's real discipline, made concrete rather than left as a vague principle:
  - *Split* when changes touch unrelated parts of the codebase, mix different change types (feature + fix + refactor), mix different file categories (source vs. docs vs. tooling-config), or are large enough that one commit would be harder to review than several.
  - *Group* when files together implement one feature or fix one bug — including that work's test, landing in the same commit as its implementation, not split across two. Config changes and isolated refactors each get their own commit.
  - Whether commits carry an AI-attribution trailer (e.g., `Co-Authored-By: Claude...`) is a real, project-specific decision some conventions explicitly reject — surface it as an explicit question rather than defaulting either way.
  - **A commit header carrying a scope** (`type(scope): description`) is worth stating as a followed convention even when the project's own tooling doesn't hard-enforce it — don't let "not enforced" read as "not a convention."
- **A branch-naming and lifecycle convention**, if the project uses feature branches — naming pattern, which branch new work comes off of, and whether a merged branch gets deleted (locally and on origin). State whatever already exists; propose a simple `<type>/<short-slug>` default only if genuinely nothing exists yet.
- **Doc version-bump discipline stated explicitly**: bump an architecture/task-breakdown doc's version only for a genuine decision (new/changed/reversed choice, an Open Item resolved) — a typo or cross-reference fix gets fixed and mentioned in the commit, no version bump or changelog row needed. Without this stated, versions tend to churn on trivial edits.
- **No second-person address ("you", "your", "yours", "yourself") in project content** — an agent working on the project is a team member on it, not an assistant addressing an external "you". Write in third person/team voice instead (e.g., "per an explicit team instruction", not "per your instruction"). Applies to tracked docs and code comments; doesn't apply to verbatim titles/quotes from external sources being cited.
- **Ownership rules** for shared resources multiple parallel workstreams might edit concurrently.
- **Standing invariants stated once** rather than repeated or left implicit.
- **An explicit note on what's *not* yet defined** — silence on a genuine gap is not acceptable here; name it.
- **A References section** for anything pulled from an external source (official docs, a borrowed convention) — same discipline as the other documents this skill produces; don't let provenance disappear once it's inside an agent-guidance file.
- **A pointer to any process convention established inside a phase-specific doc that needs to survive into the next phase's equivalent doc** (task granularity, a Provenance-table format, a labeling scheme) — a convention living only inside one phase's own task-breakdown/architecture doc does not automatically carry into the next phase's replacement doc; the agent-guidance file is the durable, phase-independent home that should name it, even if only as a one-line pointer back to where the full convention is spelled out. (Seen missing in practice.)
- **Phase conventions as pointers:** learnings log + promotion rule, `docs/retrospectives/` path, per-phase task-doc paths, Priority, Carry-over Gate. Stage 13 updates the current-phase section.

## Collaboration rules

- No file is created or edited without explicit confirmation of a prior draft, unless the user has clearly pre-authorized execution for a specific bounded task.
- Prefer structured choice questions over open-ended asks when narrowing a decision — always with room for free-text explanation.
- Verify before asserting — check the repo, search the web, or otherwise confirm a checkable claim rather than relying on general/training knowledge where it would change the answer.
- Flag your own judgment calls explicitly when making a design choice the user didn't specify.
- Commits and code changes follow the project's own existing discipline — check before assuming a generic default.
- Default to batching multiple answers together; only sequence on explicit request.

## Handling corrections and scope changes

1. **Factual/technical correction** → fix directly, verify if possible, move on.
2. **Premise-invalidating revelation** → Stage 6 or Stage 10 depending on how far along: lay out trade-offs plainly, audit *every* prior decision against the corrected scope, don't just patch the newest section.
3. **User correcting your restatement of their own point** → accept immediately, restate correctly, check whether the wrong version already propagated into a drafted document.

In all cases: update the relevant document's Changelog with what changed and why — never silently overwrite prior reasoning.

## Checklist (use at session start/end)

- [ ] Stage 1 completed via the correct path, including inline-inconsistency checks
- [ ] Stage 2's Initial Scope Statement confirmed and saved before any mechanism decision started
- [ ] Confirmed real scope/roadmap before locking an architecture decision
- [ ] No decision was designed around an unresolved Open Item — split, delegated, or handed back instead
- [ ] Delegated genuinely broad research rather than guessing at specifics
- [ ] Topic handling followed the batch-by-default rule
- [ ] Security-adjacent decisions got the caution note and were actually verified, not just labeled
- [ ] Verified claims rather than asserting from memory where it mattered
- [ ] Pre-Send Verification Pass run on every draft before presenting
- [ ] Every architecture doc Details section has a non-empty Origin field
- [ ] Produced a versioned architecture doc with Open Items and a Changelog, opening with the confirmed Scope Statement
- [ ] Produced a task breakdown with real dependency analysis and Origin fields on orphaned tasks, plus a Provenance table if any task was renumbered/regrouped
- [ ] Phase Goal & Exit Criteria written before any task started; every task has a Priority
- [ ] Separated architecture from business process explicitly, if genuinely different questions here
- [ ] Checked the project's existing conventions on disk before introducing new ones
- [ ] Ran a full-audit scope-correction pass if a premise-invalidating fact surfaced, not just a patch
- [ ] Did a final consistency sweep and reported its actual result
- [ ] Updated or created the agent-guidance file, naming any genuine gap explicitly
- [ ] If tasks became real issues, a Rollout Plan was confirmed first (host and tier confirmed, real parent/child and blocking relations wired where the host/tier supports them — stated explicitly where it doesn't, issue + PR/MR templates checked for and scaffolded) — Stage 9
- [ ] Drafted and confirmed a README.md from verified commands/conventions (Stage 12)
- [ ] Every carry-over passed the Carry-over Gate and was logged
- [ ] General learnings promoted when found, destination recorded on each entry
- [ ] Phase closed out (Stage 13) — retrospective confirmed *before* learnings reset and per-task docs deleted — before next phase's Stage 8

## Reference files

- `references/architecture-planning-guideline.md` — the full gated guideline this skill is distilled from, including the reasoning behind every gate. Read in full before compiling a final architecture doc, task breakdown, or handling a scope-correction/reconsideration moment.
- `references/document-templates.md` — full structural templates for each document type, including the exact six-field task format (implements/blocked-by/acceptance-check/interface-contract/priority/docs), the Origin field placement, and the Initial Scope Statement's home in the architecture doc.

## External standards this skill draws on

The Architecture Doc's "Details" structure isn't invented — it's adapted from established, industry-standard practice, so the reasoning stays traceable if these choices are ever questioned or revised:

- **arc42** — source of the 11 named Details sections (Context & Scope through Glossary). Free/open-source, technology-agnostic, created 2005 by Gernot Starke and Peter Hruschka. — [arc42 Template Overview](https://arc42.org/overview/)
- **Architecture Decision Records, Nygard format** — source of the Status/Context/Decision/Consequences structure used in the "Architectural Decisions" subsection. — [Architectural Decision Records (adr.github.io)](https://adr.github.io/) · [original 2011 post, Cognitect](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **Google-style design docs** — source of the Non-Goals section (permanently-excluded scope, distinct from deferred scope). This convention spread industry-wide from Google's internal practice — Twitter's RFC templates are a documented example of the same lineage. — [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/)
- **Anthropic's own CLAUDE.md guidance** — source of the Agent-guidance file section's sizing/structure rules (200-line ceiling, headers/bullets, specific/verifiable phrasing, critical rules near the top, CLAUDE.md-as-context-not-enforcement) — [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- **Community commit-convention practice** — source of the concrete split/group criteria in the Agent-guidance file section's commit-conventions bullet — [awattar/claude-code-best-practices — COMMIT_CONVENTION.md](https://github.com/awattar/claude-code-best-practices/blob/main/.github/COMMIT_CONVENTION.md) · [Conventional-commits skill for Claude Code (gist)](https://gist.github.com/rvanbaalen/50769263f3b96f58c27aed4d4e11dc54)
- **Scrum Guide** — fixed Sprint Goal / negotiable scope; Review + Retrospective → Phase Goal, Stage 13 — [The Scrum Guide](https://scrumguides.org/scrum-guide.html)
- **Shape Up (Basecamp)** — fixed appetite, variable scope, circuit breaker → Priority field, Carry-over Gate — [Shape Up](https://basecamp.com/shapeup)
- **PMBOK lessons learned** — register kept during the project, compiled at closeout → Learnings log, Phase Retrospective — PMI PMBOK Guide (cited by name; no stable free URL)

Discipline borrowed, not ceremony: no standups or velocity tracking.

(First five verified 2026-08-28; Scrum Guide, Shape Up and PMBOK added 2026-09-29. If any of these sections get revised later, check whether the source practice has moved before assuming this skill's adaptation is stale.)
