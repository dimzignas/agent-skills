# Agent-guidance file requirements

Read before drafting CLAUDE.md or AGENTS.md (any request to create or update one). Shape: [../templates/agent-guidance-file.md](../templates/agent-guidance-file.md).

For the file to keep an agent aligned across a multi-phase or multi-person project, it generally needs the items below. Where the project's checked convention differs from an item, the project wins. Name the conflict in the draft.

**Which file.** Ask whether to produce `CLAUDE.md`, `AGENTS.md`, or both. Claude Code reads `CLAUDE.md` natively, not `AGENTS.md` (confirmed against Anthropic's docs on 2026-08-28; re-verify if much time has passed). When both are wanted, `CLAUDE.md` starts with `@AGENTS.md` (import) and adds Claude-specific content below it, or is a symlink to `AGENTS.md` when there is none.

**Guidance, not enforcement.** The file is context the agent tries to follow, with no guarantee. A rule that must fire at a fixed point or can be checked mechanically (for example commit-message format) belongs in a hook or tooling config. The file holds judgment calls a hook cannot make (for example which files belong in one commit).

## Requirements

- **Current-phase intent stated first**, with critical rules near the top, since later sections are more likely to be summarized away after compaction.
- **Headers and bullets over dense paragraphs, and specific, verifiable phrasing over vague adjectives.** Anthropic's own example: "use 2-space indentation" beats "format code properly".
- **Pointers to detailed docs, not inlined detail.** Keep the file itself short (about 200 lines at most). This extends to task-specific workflow rules: a rule that only applies to one kind of task (for example "when authoring an issue, also do X") belongs in a skill loaded on invocation, with a one-line pointer left in its place. Inlined, it is resident every session regardless of what the session is doing.
- **The approval-before-writing rule** (or the project's equivalent), stated explicitly when it is a standing preference that should persist across sessions.
- **No agent-tool-specific config directory committed to the project repo** (`.claude/skills/`, `.cursor/rules/`, `.windsurfrules`, `.clinerules`, and similar). Shared guidance goes in this file or project docs. Per-tool automation stays in user-level config.
- **Re-read a file before editing it** when someone else edited it earlier or this is a fresh session. Not needed before every edit once the current content is in context.
- **Commit and change-grouping conventions**, so agent commits match the human team's discipline:
  - *Split* when changes touch unrelated parts of the codebase, mix change types (feature, fix, refactor), mix file categories (source, docs, tooling config), or are large enough that one commit is harder to review than several.
  - *Group* when files together implement one feature or fix one bug, including that work's test, which lands in the same commit as its implementation. Config changes and isolated refactors each get their own commit.
  - Surface the AI-attribution trailer (for example `Co-Authored-By: Claude...`) as an explicit question. Some conventions reject it, so default neither way.
  - State a `type(scope):` header as a followed convention even when tooling does not enforce it. "Not enforced" must not read as "not a convention."
- **A branch-naming and lifecycle convention**, when feature branches are used: the naming pattern, the base branch, and whether merged branches are deleted (locally and on origin). State what exists. Propose `<type>/<short-slug>` only when nothing does.
- **Doc version-bump discipline:** bump a versioned planning doc MINOR for a genuine decision (a new, changed or reversed choice, or a resolved Open Item) and PATCH for a non-decision correction a reader should still know about (a wrong command or value fixed). A typo or cross-reference fix gets no bump and no Changelog row, only a mention in the commit. Without this rule, versions churn on trivial edits.
- **Doc layout:** state the recorded per-document layout (or "skill defaults") and the ADR on supersede choice (keep or delete) so later sessions and skills do not ask again. Copy it from the Doc layout note kept under the Initial Scope Statement or in the handoff note.
- **No second-person address** ("you", "your", "yours", "yourself") in project content. An agent working on the project is a team member, not an assistant addressing an external "you". Write in third person or team voice ("per an explicit team instruction", not "per your instruction"). This applies to tracked docs and code comments, not to verbatim titles or quotes from cited external sources.
- **Ownership rules** for any shared resource that parallel workstreams might edit concurrently.
- **Standing invariants stated once**, applicable everywhere (a security rule, a scope boundary), not repeated per section or left implicit.
- **An explicit note on what is not yet defined.** Per the exit gate in [SKILL.md](../SKILL.md), silence on a genuine gap is not acceptable.
- **A References section** for anything taken from an external source (official docs, a borrowed convention). Provenance must not disappear once it sits inside an agent-guidance file.
- **A pointer to any process convention that must carry into the next phase's doc** (task granularity, Provenance-table format, labeling scheme). A convention living only in one phase's doc does not carry over on its own. Seen missing in practice.
- **An "Agent skills" pointer** to the shared domain files: `GLOSSARY.md` (root by default) and `docs/adr/`. Record a location only when it differs from the default, so every skill that reads these files agrees.
- **The findings home**, in one line: tracker issues labelled `needs-triage` (the default) or `docs/findings.md` ([Home](../../../tracking/issue-tracking/references/findings.md#home)). Always state it, because every session that discovers something needs it. Ask when it is not decided.
- **The spec path**, once the project has feature specs (`docs/specs/<feature>.md` by default).
- **Phase conventions, as pointers:** the learnings log (`docs/learnings.md`) and its promotion rule, the retrospectives path (`docs/retrospectives/`), task-doc paths (`docs/tasks-<project>-phase-<N>.md`, `docs/tasks/track-<N>-<slug>/`), the Priority field, and the Carry-over Gate. `phase-closeout` updates the current-phase section.
