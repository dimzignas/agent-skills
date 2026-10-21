# Document set

Read before writing or updating any planning document (Stages 7, 8, 12, 13). Each document has a template in [../templates/](../templates/).

| Document | When to create it | Template | Core structure |
|---|---|---|---|
| Architecture doc | Once mechanism, approach and roadmap are settled (Stage 7) | [architecture-doc.md](../templates/architecture-doc.md) | Metadata, ToC, Initial Scope Statement, TL;DR, Key Findings, Details as arc42-style named sections (Context & Scope, Constraints, Solution Strategy, Building Block View, Runtime View, Deployment View, Crosscutting Concepts with the tech stack, Architectural Decisions in ADR form, Quality Requirements, Risks & Technical Debt, Glossary), each with Origin, then Recommendations, Non-Goals, Open Items, References, Changelog |
| Task breakdown | Once the architecture doc exists and work needs assigning or parallelizing (Stage 8) | [task-breakdown.md](../templates/task-breakdown.md) | Metadata, ToC, how-to-use, phase goal and exit criteria, team-size fallback, coordination rules, grouped tasks (six fields, plus Origin for orphans), one file per phase, deferred work, sync points, command reference, carry-over log, cross-reference index, Changelog |
| Business-process skeleton | When architecture and real-world process are genuinely different, unanswered questions | [business-process-skeleton.md](../templates/business-process-skeleton.md) | Metadata, ToC, why-this-exists, what-is-defined-elsewhere, numbered open-question sets (no invented answers), how-to-use, Changelog |
| Future or deferred-scope reference | When something is explicitly scoped out but should not be lost | [deferred-scope-reference.md](../templates/deferred-scope-reference.md) | Metadata, ToC, what-this-is-and-isn't, origin, deferred items, if-picked-up-later, Changelog |
| Decisions log (`decisions.md`, optional) | Only when the project already keeps one (Core Principle 6), or when small resolved decisions below ADR significance pile up with nowhere durable to go. Offer it, do not impose it | [decisions-log.md](../templates/decisions-log.md) | Title, one-line purpose, entries newest first: dated heading, decision, why, ruled out, what it resolves or supersedes |
| Agent-guidance file | Whenever phase, scope or conventions change enough that current guidance would mislead an agent (Stage 12) | [agent-guidance-file.md](../templates/agent-guidance-file.md) | Current-phase intent first, repo layout, working rules, commands, architecture pointers, explicit not-yet-defined note. Requirements: [agent-guidance-requirements.md](agent-guidance-requirements.md) |
| README | Stage 12, alongside the agent-guidance file | [readme.md](../templates/readme.md) | Quick start (verified commands), dev workflow, local tooling, deployment, product-specific sections |
| Issue Tracker Rollout Plan | Stage 9, only when tasks become real tracker issues | Owned by the `issue-tracking` skill: [rollout-plan.md](../../../tracking/issue-tracking/references/rollout-plan.md) | See that file |
| Task Completion Record | Per task, during implementation (outside the planning arc) | [task-completion-record.md](../templates/task-completion-record.md) | Status, what changed, verification done, what's left, learnings (optional) |
| Learnings log (`docs/learnings.md`, optional) | Live during a phase, when a learning must reach other tasks before closeout | [learnings-log.md](../templates/learnings-log.md) | Entries newest first: date, task, learning, promoted-to |
| Phase Retrospective (`docs/retrospectives/phase-<N>.md`) | Stage 13. Supersedes that phase's per-task docs | [phase-retrospective.md](../templates/phase-retrospective.md) | Goal met, exit criteria, shipped, carry-overs, outstanding items, promoted learnings, decisions and gaps resolved, what to change, Changelog |

## Universal conventions

Apply to every document above, except the Decisions Log, Learnings Log and Task Completion Record. Those are append-only logs or records, not versioned docs, and carry no metadata block or Changelog.

- **Metadata block** (version, last-updated date, status) at the very top.
- **Changelog table** at the bottom. Every entry explains *why* something changed, not only *that* it changed.
- **Explicit Open Items or Open Questions sections** for anything unresolved. Never let it disappear into prose.
- **Cross-reference by name and section** instead of duplicating content across documents.
- **Mark unconfirmed or placeholder values as unconfirmed.** A plausible-looking example value must never read as settled fact. When a downstream task depends on an unconfirmed value, block that task explicitly instead of letting it proceed against a guess. This is [Mechanism 6](guideline.md#mechanism-6-dont-architect-around-an-open-item) at document level: an Open Item in one document is never quietly treated as resolved in another.
- **Cite only what was verified** (a search, a fetched doc) in References.
- **Semantic versioning** (MAJOR.MINOR.PATCH) for doc versions. MINOR for a genuine decision (a new, changed or reversed choice, an Open Item resolved). PATCH for a non-decision correction a reader should still know about (a wrong command or value fixed). MAJOR when it is effectively a different document. A typo or cross-reference fix gets **no bump and no Changelog row**, only a mention in the commit message, matching the agent-guidance file's version-bump rule.
- **The architecture doc opens with the Stage 2 Initial Scope Statement**, confirmed and dated, not a paraphrase written fresh at compile time. This preserves the reasoning trail.
