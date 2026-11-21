# README

Human-facing setup/contribution doc, sibling to the Agent-Guidance File at the repo root, but a different audience and, critically, a different handoff rule: this file is written for whoever is setting the project up (a new contributor, sometimes a client), and unlike `CLAUDE.md`/`AGENTS.md` it is **not** assumed excluded from client handoff unless the project's own conventions say otherwise. No internal decision narrative or candid process notes belong here: that is what the ADRs in `docs/adr/` and the architecture doc's Changelog (plus the optional `decisions.md` log, if the project keeps one) are for.

```markdown
# [Project Name]

[One-line description]

## Quick Start
Prerequisites: exact versions, matching whatever the repo actually pins (`.nvmrc`, `Dockerfile`, CI config), not "latest" or a guess.
Numbered steps: clone → install → configure (e.g. `.env` from `.env.example`, with a callout on any value that must never be a client-bundled/public variable) → run.
State what happens automatically on commit (a pre-commit hook chain), if the project has one, so a new contributor isn't surprised by it.

## Development Workflow
### Commits
The project's real, verified convention (e.g. Conventional Commits + the actual tool enforcing it), checked against the repo's own config, not assumed generic.
### Pre-commit / CI checks
What actually runs, in what order, and how to intentionally skip one step if the project supports that (and what it does *not* skip).

## [Any local tooling a human dev needs to install] (only if CI runs something remotely that a human should also be able to run locally)
Per-OS install instructions.

## Deployment
The real hosting mechanism, build/serve stages, and CI/CD pipeline: what runs on what trigger, verified against the actual workflow files/Dockerfile, not assumed.

## [Product-specific section(s), only if genuinely part of onboarding]
E.g. a feature tour, tech stack table, design system: whatever a new contributor actually needs to get oriented, not padding restating the architecture doc.
```

Verify every command/version/convention in this template against the real repo (Stage 9's exit gate, or a fresh on-disk check when Stage 9 did not run) before drafting. A command not yet defined is written as "not yet defined", never guessed. A README with an unverified command is worse than no README, since a new contributor will actually run it.
