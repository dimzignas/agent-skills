---
name: skill-map
description: Map of this plugin's skills and when to reach for each.
disable-model-invocation: true
---

# Skill map

Every skill in the `agent-skills` plugin, and when to reach for it. This map only points: it never runs a skill. Model-invoked skills also fire on their own when a request matches; type a skill's name to call it directly.

## Engineering

| Skill | Reach for it when | Invocation |
|---|---|---|
| [blueprint](../../engineering/blueprint/SKILL.md) | Planning or redesigning a system architecture, starting from a vague idea, or compiling an architecture discussion into docs | model |
| [tasks](../../engineering/tasks/SKILL.md) | Turning a confirmed architecture doc or feature spec into a task breakdown, updating unbuilt tasks after a change, starting a new phase's breakdown, or writing a task completion record | model |
| [agent-guidance](../../engineering/agent-guidance/SKILL.md) | Creating, updating or auditing CLAUDE.md or AGENTS.md | model |
| [phase-closeout](../../engineering/phase-closeout/SKILL.md) | Closing a build phase, including triage of the findings it left, or promoting a learning during one | model |
| [build-loop-setup](../../engineering/build-loop-setup/SKILL.md) | Generating or updating the file a project attaches to run a task with plan gates, delegation and QC/QA | user |
| [codebase-design](../../engineering/codebase-design/SKILL.md) | Designing a module's interface, seams or depth | model |
| [domain-modeling](../../engineering/domain-modeling/SKILL.md) | Pinning down terminology (`GLOSSARY.md`) or recording a hard-to-reverse decision (ADR) | model |
| [research](../../engineering/research/SKILL.md) | Answering a question from primary sources into one cited file | model |
| [tdd](../../engineering/tdd/SKILL.md) | Building a feature or fixing a bug test-first | model |
| [pr](../../engineering/pr/SKILL.md) | Writing a PR body | model |
| [grill-with-docs](../../engineering/grill-with-docs/SKILL.md) | Stress-testing a plan in a codebase, writing the glossary and ADRs as decisions settle, without a full `blueprint`. Ends with the recommended next step | user |
| [to-spec](../../engineering/to-spec/SKILL.md) | Turning a discussed feature into a spec, when it changes no confirmed decision but needs several tasks | user |

## Productivity

| Skill | Reach for it when | Invocation |
|---|---|---|
| [grilling](../../productivity/grilling/SKILL.md) | Stress-testing a plan, decision or idea through rounds of questions | model |
| [grill-me](../../productivity/grill-me/SKILL.md) | Starting a `grilling` session yourself, with no docs written | user |
| [writemd](../../productivity/writemd/SKILL.md) | Writing a standalone Markdown document into a local or repo file | model |
| [writing-for-agents](../../productivity/writing-for-agents/SKILL.md) | Writing anything an agent reads: a skill, CLAUDE.md, AGENTS.md | model |

## Tracking

| Skill | Reach for it when | Invocation |
|---|---|---|
| [issue-tracking](../../tracking/issue-tracking/SKILL.md) | Creating or editing an issue or PR/MR on GitHub or GitLab, recording or triaging a finding, adding issue or PR/MR templates, or turning tasks into issues | model |

## Which planning route

The [routing test](../../engineering/blueprint/references/routing.md) decides by what the work changes, not its size: does it make a confirmed decision wrong? If yes, or for a new system, `blueprint`. If no, `to-spec` for several tasks, or one issue for one task. If unclear, `grill-with-docs` first.

## Typical flows

- **Planning a project:** `blueprint`, which calls `research`, `grilling` and `domain-modeling` as it goes, then `tasks`, `issue-tracking`, `agent-guidance`. At the end of each phase, `phase-closeout`, then `tasks` again for the next phase.
- **Planning a feature:** `grill-with-docs`, then `to-spec`, `tasks`, `issue-tracking`.
- **Building a task:** `tdd`, then `pr`, with `issue-tracking` for the issue and PR metadata. For a gated, delegated run, generate the file once with `build-loop-setup`, then attach it per task.
- **Writing docs:** `writemd` for a Markdown file a person reads, `writing-for-agents` for one an agent reads.

Related skills not shipped in this plugin: [blueprint's related-skills list](../../engineering/blueprint/references/related-skills.md#not-shipped-here).
