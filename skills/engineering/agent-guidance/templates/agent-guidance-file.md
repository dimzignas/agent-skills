# Agent-Guidance File

```markdown
# CLAUDE.md (or AGENTS.md)

[If both files are wanted: AGENTS.md holds the tool-agnostic content; CLAUDE.md starts with `@AGENTS.md` and appends only Claude-specific additions below it. Verify this pattern is still current before using it.]

## Current [phase/state]
State plainly which version/generation of the plan is live right now. Point to detailed docs; do not inline architecture detail here.

## Repository layout
Short list of what each major doc/directory is for, including pointers to architecture docs. State the recorded doc layout: the per-document choice, or "skill defaults", and whether a superseded ADR is kept and marked or deleted.

## Working in this repo as an agent
The project's real, specific working rules: approval-before-writing (if applicable), commit grouping/message conventions, a branch-naming/lifecycle convention (if feature branches are used), shared-resource ownership, standing security invariants, and no second-person address ("you"/"your"/"yours"/"yourself") in project content: an agent working on the project is a team member on it, not an assistant addressing an external "you" (exception: verbatim titles/quotes from external sources being cited).

Also state, if applicable: no agent-tool-specific config/skill directory (`.claude/skills/`, `.cursor/rules/`, etc.) ever gets committed to the project; re-read a file before editing it if it was edited by someone else or this is a fresh session; and doc versions bump MINOR for a genuine decision, PATCH for a non-decision correction, and not at all for a typo or cross-reference fix.

**Keep task-specific workflow rules out of this section: link to a skill instead.** A rule that only matters when doing one specific kind of task (e.g. "when creating a GitHub issue, also wire it up as X and Y") is dead weight loaded into every session regardless of what that session is doing. Once such a bullet grows past a sentence or two, or a project accumulates several of them for the same workflow, extract them into a skill kept outside the project repo, at user level or in a shared plugin (a skill's frontmatter `name` and `description` stay resident; the body loads on invocation) and replace the bullet here with a one-line pointer, e.g. "GitHub issue/PR conventions: see the `issue-tracking` skill." Universal rules that apply to *every* task regardless of kind (commit format, approval-before-writing, security invariants) stay inline; only the workflow-specific ones move.

## Commands
The actual build/test/lint/run commands, verified against the real project, not assumed.

## Architecture
Pointers to the relevant architecture doc(s), not inlined detail. If there's a current vs. historical/superseded design, point to both and say which is live.

## Agent skills
Where the project's shared domain files live, so the skills that read them agree: the glossary (`GLOSSARY.md` at the repo root by default) and the ADRs (`docs/adr/`). Record a location here only when it differs from that default.

Also state, one line each:
- **Findings:** [tracker issues labelled `needs-triage`, or `docs/findings.md`]. A finding is recorded there, never fixed inside an unrelated task.
- **Specs:** [`docs/specs/<feature>.md`; omit until the project has one]

## What's Not Yet Defined
If a genuine gap exists (e.g., business process vs. architecture, an unresolved Open Item that blocks part of the design), name it here explicitly. Silence on a real gap is worse than naming it. An agent working from this file should not have to infer that something is undecided from its absence.
```

Keep the whole file short: aim under roughly 200 lines. This is a practical ceiling for reliable instruction-following across a full agent session, not a hard technical limit, but treat it as a real constraint: if you're pushing past it, move detail into a referenced doc instead of trimming the guidance itself.
