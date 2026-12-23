---
name: build-loop-setup
description: Generate or update a project's build-loop instruction file, and optional heavy add-ons, for running one task at a time with plan gates (per item or per batch), delegation and QC/QA.
disable-model-invocation: true
---

# Build loop setup

Writes the files a project attaches to run a task: `build-loops.md`, and `heavy-addons.md` if wanted. This skill only generates and updates those files. It never runs a task. The generated files belong to the project, and the person can change any rule.

Start of a task, once generated: `@<path>/build-loops.md start <task-id>`.

## Generate

First search for the stamp and for `build-loops.md`. If either exists, use Update.

1. Read the repo: guidance file (`AGENTS.md` or `CLAUDE.md`), task breakdown, build and test commands, branch names, PR template. Fill what you can from these.
2. Ask only for what is still unknown. Show detected values to confirm:
   - task doc path, branch pattern, base branch
   - files to read at setup
   - record location (a run file per task, or the task's notes file)
   - tracker: host, read tool, write tool, token variable (see step 3)
   - QC command and QC checklist. An unknown command is written as `none yet`, never guessed. Setup stops until it is set.
   - default mode: `step` (a plan gate per item) or `batch` (one plan for all items, open questions asked up front). Explain both in one line each. The person still confirms the mode for each task.
   - commit timing: `per-item` (one local commit per passed item, recommended: easy to undo and resume), `at-end` (none until close-out) or `on-request` (only when the person asks). Write it into `{{commit-timing}}`.
   - stop-and-ask list, review triggers, close-out steps
   - setup checks and plan gate additions (for example an issue owner check, or a design board or measurement to name)
   - output folder for the generated files, with no default
3. Set the tracker. Detect the host from `git remote -v`, and never default to GitHub. Detect the tools: `gh` or `glab` (from `gh auth status` or `glab auth status`) and any connected GitHub or GitLab MCP server. Ask which tool to use for reads and which for writes. They may differ, and the CLI and an MCP may be mixed. Ask the name of the token variable if the project scopes one (for example `GH_TOKEN` or `GITLAB_TOKEN`). Record the name only, never a token value. Offer, but never require, permission rules that allow reads and ask on writes. Write the answers into `{{tracker-host}}`, `{{tracker-read}}`, `{{tracker-write}}` and `{{tracker-token}}`. With no tool available, write `none` and the loop asks before any tracker step.
4. Set the delegation models. Use the person's list of allowed models if one exists: check the guidance file and user-level agent instructions. If there is no list, ask which models agents may use and which need asking first. Never assume a model is available. Write the list, marking the cheap and default tiers and any model that needs asking first, into `{{models}}`. If the person declines to give a list, write "No list. Ask before delegating."
5. Offer heavy mode with this explanation: "Extra stages for a risky task: recon, parallel build lanes, blind tests, mutation probe, spec review. Use it for shared contract changes. It costs about 10 agent runs per task, and you approve it per task." Generate [heavy-addons.md](templates/heavy-addons.md) only on yes, and ask for its project additions and the `/code-review` effort. Fill `{{heavy-file-or-none}}` with its path or `none`.
6. Fill [build-loops.md](templates/build-loops.md). Replace every `{{...}}`. Write the plugin version from [plugin.json](../../../.claude-plugin/plugin.json) into the stamp.
7. Show the core rules and project values. Apply any change the person asks for: any rule can change, be added or be dropped. If a change weakens a safety rule (plan gate, independent checker, evidence, never weaken a check), flag the risk once, then do what the person decides.
8. Write the files only after an explicit OK. Project-specific additions to heavy mode (for example data migration checks) go in its project section.

## Update

Run when the person asks, between tasks. A task in progress would read changed rules at its next re-read.

1. Read each existing file and its version stamp.
2. Compare it with the current template, section by section.
   - Project section: keep it. Ask only about a new field the template added.
   - Everything else counts as core, including text outside the markers. Treat each difference as a question: keep the file's text or take the template's. The difference may be the person's edit, so never replace it silently. The old template may be gone, so do not assume which side changed.
3. If the heavy mode file is missing, offer it. If added, generate it and update "Heavy mode file".
4. Show a diff of the proposed result and write only after an explicit OK. Update the stamp.

A file missing any marker or the stamp (for example, written by hand) gets the same treatment: map its rules into the sections, show what has no place, and ask.

## Boundaries

- Task fields come from a [tasks](../tasks/SKILL.md) breakdown. It may give one acceptance check, so the generated setup step numbers the items for an OK. A project without one supplies equivalent items.
- PR and issue rules stay in [pr](../pr/SKILL.md) and [issue-tracking](../../tracking/issue-tracking/SKILL.md). The template points at them and does not restate them.
- Phase-level closing stays in [phase-closeout](../phase-closeout/SKILL.md).
