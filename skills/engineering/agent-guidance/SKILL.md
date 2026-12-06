---
name: agent-guidance
description: Create or update CLAUDE.md or AGENTS.md so an agent stays aligned across phases and people. Use when a phase, scope or convention changes, when starting a project's guidance file, or to audit an existing one.
---

# Agent guidance

Produces the project's agent-guidance file (`CLAUDE.md`, `AGENTS.md` or both). Stage 12 of `blueprint`, usable without running it. Install the whole plugin: this skill links into `blueprint`'s references.

## Steps

1. **Check the repo first.** Which guidance file exists, which conventions it already states, the commit convention, the task runner. Match what exists before proposing anything new.
2. **Decide the content.** Read [references/requirements.md](references/requirements.md) for what the file needs. Shape: [templates/agent-guidance-file.md](templates/agent-guidance-file.md).
3. **Decide the writing.** Call `writing-for-agents` before drafting: it governs how the file is written (context pointers, what stays in the file and what goes behind a pointer, sprawl).
4. **Draft where the person chooses.** Ask first ([Draft location](../blueprint/references/document-set.md#draft-location)). Flag judgment calls as challengeable. Run the [Pre-Send Verification Pass](../blueprint/references/guideline.md#pre-send-verification-pass-mechanism-2--3) on the draft.
5. **Finish after confirmation.** No file is created or edited before the person confirms, except a draft they asked to have written. Nothing is committed unless they ask. After 3 unresolved redraft cycles, raise the [Checkpoint Signal](../blueprint/references/guideline.md#checkpoint-signal).

## Exit gate

- The file meets [requirements.md](references/requirements.md): current-phase intent first, pointers instead of inlined detail, and an explicit name for any genuine gap (for example business process versus architecture) instead of silence.
- It states the recorded doc layout, or "skill defaults", and the ADR on supersede choice (keep or delete).
- The commit-message convention in it matches the project's checked convention, not a generic default.
- Task-specific workflow rules sit in a skill with a one-line pointer left behind, not inlined.
- The person confirmed the draft.

When the gap is business process, produce the skeleton from `blueprint`, [business-process-skeleton.md](../blueprint/templates/business-process-skeleton.md), instead of inventing it.
