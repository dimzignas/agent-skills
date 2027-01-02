# Related skills

This skill delegates to other skills instead of duplicating them. Where one skill ships in this plugin, `blueprint` calls it and never writes the same artifact itself: both are model-invoked and installed together, so a second copy would fire twice.

## Prerequisites

Install the whole `agent-skills` plugin. `blueprint` on its own lacks the skills it calls, and its links to `domain-modeling` files will not resolve.

## Call map

| When | Skill | What it does here |
|---|---|---|
| Before Stage 1, when the work changes no confirmed decision | `to-spec` | The lighter route: a spec for one feature. User-invoked, so recommend it and let the person type it ([routing test](routing.md)) |
| Stage 4 | `research` | Background agent, primary sources, one cited file in the repo. Default for research |
| Stage 4, broad option or market comparison | `deep-research` (Anthropic) | Multi-agent narrative report. Needs the Agent tool. Not shipped here: when absent, use `research` |
| Stage 5 | `grilling` | Frontier rounds, one numbered round at a time ([Frontier Rounds](guideline.md#frontier-rounds)) |
| Any stage, when a term resolves | `domain-modeling` | Writes `GLOSSARY.md` ([Living Glossary](guideline.md#living-glossary)) |
| When a decision passes the test | `domain-modeling` | Writes ADRs once the draft containing them is confirmed, normally Stage 7 ([ADR Significance Test](guideline.md#adr-significance-test)) |
| Stages 7 and 8, code projects | `codebase-design` | Seam vocabulary for Building Block View and interface contracts |
| Stage 8 | `tasks` | Task breakdown: Phase Goal, vertical-slice tasks, dependencies, Task Index. Also writes Task Completion Records |
| Stage 9, tasks become issues | `issue-tracking` | Rollout plan, real parent and blocking links |
| Stage 12 | `agent-guidance` | CLAUDE.md or AGENTS.md. Calls `writing-for-agents` for how to write it |
| Stage 13, and learnings during a phase | `phase-closeout` | Exit criteria, Carry-over Gate, retrospective, reset and deletion, Learnings Promotion |

## Not shipped here

Other skills from `mattpocock/skills` that overlap with this arc. Install them from that repo if wanted:

- `wayfinder`: charts a loose idea as a map of decision tickets before a plan exists. Fits before Stage 1 when the idea is mostly fog.
- `to-questionnaire`: turns a decision you cannot answer alone into a questionnaire for someone else. User-invoked.
