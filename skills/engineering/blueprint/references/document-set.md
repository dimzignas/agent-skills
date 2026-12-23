# Document set

Read before writing or updating any planning document (Stages 7, 8, 12, 13). Templates sit in [../templates/](../templates/), or in the skill that owns the document.

| Document | When to create it | Template | Core structure |
|---|---|---|---|
| Architecture doc | Once mechanism, approach and roadmap are settled (Stage 7) | [architecture-doc.md](../templates/architecture-doc.md) | Metadata, ToC, Initial Scope Statement, TL;DR, Key Findings, Details as arc42-style named sections (Context & Scope, Constraints, Solution Strategy, Building Block View, Runtime View, Deployment View, Crosscutting Concepts with the tech stack, Architectural Decisions as an index of ADR files, Quality Requirements, Risks & Technical Debt, Glossary as a pointer), each with Origin, then Recommendations, Non-Goals, Not Yet Specified, Open Items, References, Changelog |
| Task breakdown | Once the architecture doc exists and work needs assigning or parallelizing (Stage 8) | [task-breakdown.md](../../tasks/templates/task-breakdown.md). Owned by `tasks` | Metadata, ToC, how-to-use, phase goal and exit criteria, team-size fallback, coordination rules, grouped tasks (six fields, plus Origin for orphans and Evidence where a value is stated), one file per phase, deferred work, sync points, command reference, carry-over log, cross-reference index, Changelog |
| Business-process skeleton | When architecture and real-world process are genuinely different, unanswered questions | [business-process-skeleton.md](../templates/business-process-skeleton.md) | Metadata, ToC, why-this-exists, what-is-defined-elsewhere, numbered open-question sets (no invented answers), how-to-use, Changelog |
| Future or deferred-scope reference | When something is explicitly scoped out but should not be lost | [deferred-scope-reference.md](../templates/deferred-scope-reference.md) | Metadata, ToC, what-this-is-and-isn't, origin, deferred items, if-picked-up-later, Changelog |
| ADRs (`docs/adr/NNNN-slug.md`) | When a decision passes the [ADR significance test](guideline.md#adr-significance-test). Written through `domain-modeling` | Format: [ADR-FORMAT.md](../../domain-modeling/ADR-FORMAT.md) | Short title and 1 to 3 sentences, with optional Status, Considered Options, Consequences |
| Glossary (`GLOSSARY.md`, root by default) | When the first term resolves. Kept live per [Living Glossary](guideline.md#living-glossary), through `domain-modeling` | Format: [GLOSSARY-FORMAT.md](../../domain-modeling/GLOSSARY-FORMAT.md) | Terms with `_Avoid_:` aliases, project-specific only |
| Decisions log (`decisions.md`, optional) | Only when the project already keeps one (Core Principle 6), or when small resolved decisions below ADR significance pile up with nowhere durable to go. Offer it, do not impose it | [decisions-log.md](../templates/decisions-log.md) | Title, one-line purpose, entries newest first: dated heading, decision, why, ruled out, what it resolves or supersedes |
| Agent-guidance file | Whenever phase, scope or conventions change enough that current guidance would mislead an agent (Stage 12) | [agent-guidance-file.md](../../agent-guidance/templates/agent-guidance-file.md). Owned by `agent-guidance` | Current-phase intent first, repo layout, working rules, commands, architecture pointers, explicit not-yet-defined note. Requirements: [requirements.md](../../agent-guidance/references/requirements.md) |
| README | Stage 12, alongside the agent-guidance file | [readme.md](../templates/readme.md) | Quick start (verified commands), dev workflow, local tooling, deployment, product-specific sections |
| Issue Tracker Rollout Plan | Stage 9, only when tasks become real tracker issues | Owned by the `issue-tracking` skill: [rollout-plan.md](../../../tracking/issue-tracking/references/rollout-plan.md) | See that file |
| Task Completion Record | Per task, during implementation (outside the planning arc) | [task-completion-record.md](../../tasks/templates/task-completion-record.md). Owned by `tasks` | Status, what changed, verification done, what's left, learnings (optional) |
| Learnings log (`docs/learnings.md`, optional) | Live during a phase, when a learning must reach other tasks before closeout | [learnings-log.md](../../phase-closeout/templates/learnings-log.md). Owned by `phase-closeout` | Entries newest first: date, task, learning, promoted-to |
| Phase Retrospective (`docs/retrospectives/phase-<N>.md`) | Stage 13. Supersedes that phase's per-task docs | [phase-retrospective.md](../../phase-closeout/templates/phase-retrospective.md). Owned by `phase-closeout` | Goal met, exit criteria, shipped, carry-overs, outstanding items, promoted learnings, decisions and gaps resolved, what to change, Changelog |

## Doc layout

The paths in this file are defaults. If the repo already keeps planning docs in a layout that differs from them, show both side by side and ask which to use: the repo's, the skill's, or a named mix. Do not assume. Record the answer as a dated Doc layout note under the Initial Scope Statement (an addendum, not a supersede) and in the handoff note. Always write the note, as "skill defaults" when there is no difference. An answer given before the Scope Statement exists stays in chat and the handoff note, and is attached when Stage 2 saves the statement. Stage 12 copies it into the guidance file. Later stages and skills look for it in this session's chat, then the guidance file, then the architecture doc, then the handoff note, and use it without asking again.

Ask one more question in the same turn: when a decision changes, should the old ADR be kept and marked `superseded by ADR-NNNN`, or deleted and replaced by the new one (git keeps it)? Record it in the same note as "ADR on supersede: keep" or "delete". Unanswered, or an unattended session, means keep. A convention the repo already follows wins.

The choice is per document type, so show a table and take one answer per row:

| Document | Repo path | Skill path | Choice |
|---|---|---|---|
| (one row per differing document, for example ADRs, glossary, retrospective, per-task notes) | | | repo, skill or mix |

The same applies to names, such as the word for a work period. If the answer moves a document that the repo keeps elsewhere (for example ADRs kept inline in the architecture doc, where the skill uses `docs/adr/` files), record the decision now. If no document is compiled yet, compile in the chosen layout and queue any migration of older files as a task in the next breakdown. If a document is already compiled to files in the other layout, do the relayout first, before any other edit to the documents, because every later reference to the old paths adds to the rework. Show the relayout as a draft and wait for confirmation like any other edit. Discussion can continue in chat meanwhile, and file edits wait for the relayout. A draft that exists only in chat has no files to move.

This check is owed before the first full document draft, even when Stage 1 was skipped. Ask it in the same turn as the draft location question below if it is still open.

## Draft location

Before the first full document draft in a session, ask where drafts go: chat, repo files left uncommitted, or anywhere else the person names. Do what they choose, and reuse the answer for the session. Until they answer, write no files. Short gates (scope restatement, mechanism choice, questions) stay in chat. Wherever a draft goes, it still needs explicit confirmation, and nothing is committed unless the person asks.

## Universal conventions

Apply to every document above, except the Decisions Log, Learnings Log, Task Completion Record, ADRs, the glossary, the README and the agent-guidance file. Those are append-only logs, immutable records or living reference files, not versioned docs, and carry no metadata block or Changelog.

- **Metadata block** (version, last-updated date, status) at the very top.
- **Changelog table** at the bottom. Every entry explains *why* something changed, not only *that* it changed.
- **Explicit Open Items or Open Questions sections** for anything unresolved. Never let it disappear into prose. A Not Yet Specified item (in-scope, cannot yet be stated precisely) is held to the same rule: it blocks dependent design like an Open Item.
- **Cross-reference by name and section** instead of duplicating content across documents.
- **Mark unconfirmed or placeholder values as unconfirmed.** A plausible-looking example value must never read as settled fact. When a downstream task depends on an unconfirmed value, block that task explicitly instead of letting it proceed against a guess. This is [Mechanism 6](guideline.md#mechanism-6-dont-architect-around-an-open-item) at document level: an Open Item in one document is never quietly treated as resolved in another.
- **Values carry evidence.** A stated value (limit, timeout, size, threshold, version) names its source beside it: a measurement with its command or data, a link to primary docs, or a decision with who made it and when. With no source it is unconfirmed, and the rule above applies. Never write a justification to fill the gap. The person may accept a provisional value: record that as their decision, with the date and what would confirm it. It then counts as sourced: label it provisional, take it out of Open Items, and do not block tasks on it.
- **Cite only what was verified** (a search, a fetched doc) in References.
- **Semantic versioning** (MAJOR.MINOR.PATCH) for doc versions. MINOR for a genuine decision (a new, changed or reversed choice, an Open Item resolved). PATCH for a non-decision correction a reader should still know about (a wrong command or value fixed). MAJOR when it is effectively a different document. A typo or cross-reference fix gets **no bump and no Changelog row**, only a mention in the commit message. A project rule that differs from these defaults wins (for example, fold revisions into an unmerged version with no new row). Check the project's guidance file before telling the person a Changelog row is needed.
- **The architecture doc opens with the Stage 2 Initial Scope Statement**, confirmed and dated, not a paraphrase written fresh at compile time. This preserves the reasoning trail.
