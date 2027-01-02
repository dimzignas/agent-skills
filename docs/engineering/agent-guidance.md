# agent-guidance

## What it does

Creates or updates the project's `CLAUDE.md` or `AGENTS.md`. It checks which guidance file and conventions already exist, applies a requirements list (current-phase intent first, pointers instead of inlined detail, commit and branch conventions, an explicit note on what is not yet defined), and calls `writing-for-agents` for how to word the file. It drafts in chat and writes only after you confirm.

## When to reach for it

- A phase, scope or convention changed enough that the current file would mislead an agent.
- You are starting a guidance file for a project.
- You want an existing guidance file audited.

## Example prompts

> Create `AGENTS.md` for this project.

> Phase 2 starts today. Update the guidance file.

> Audit `CLAUDE.md`. It is getting long, and agents miss rules in it.

> Update `AGENTS.md`: findings go to GitHub issues labelled `needs-triage`.

## Common questions

**CLAUDE.md or AGENTS.md?** It asks. Claude Code reads `CLAUDE.md` natively, so when both are wanted `CLAUDE.md` starts with `@AGENTS.md`.

**Do plugin updates change my guidance file?** No. Run the skill again to add something new, such as the line that says where findings live.

**Why does it move rules out of the file?** A rule that applies to one kind of task belongs in a skill, with a one-line pointer left behind. Inlined, it costs context every session.

## It's working if

- The file is short, starts with the current phase, and points to detail instead of repeating it.
- Any genuine gap, such as business process, is named instead of left silent.
- Nothing was written before you confirmed the draft, except a draft you asked to have written.
