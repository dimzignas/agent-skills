# Changelog

All notable changes to this plugin are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project follows [Semantic Versioning](https://semver.org/). Before 1.0.0, a minor bump means a new skill or a breaking change to an existing one, and a patch bump means a fix or a clarification.

## [Unreleased]

## [0.5.0] - 2027-01-02

This release adds a lighter route than `blueprint` for a single feature, and a home for what you discover while building. See the [walkthroughs](docs/walkthroughs.md).

### Added

- `grill-me`: type it to be interviewed about any plan or idea, one round of questions at a time. Copied from mattpocock/skills.
- `grill-with-docs`: the same interview, which also writes your glossary and ADRs as decisions settle. Use it when a full `blueprint` is too much. Copied from mattpocock/skills.
- `to-spec`: type it to turn a discussed feature into a spec, saved as a file or a tracker issue once you approve the draft. Copied from mattpocock/skills, with changes.
- A routing test picks the planning route by what the work changes, not by its size: `blueprint`, `to-spec`, or a single issue. `blueprint` and `to-spec` run it at the start, and `grill-with-docs` ends with its recommendation. You can always pick another route.
- `issue-tracking`: rules for findings, the bugs, gaps and ideas you discover while doing other work. They become issues labelled `needs-triage`, or entries in `docs/findings.md` when a project has no tracker. Ones you postpone are labelled `later`. Includes how to group several findings under one task.

### Changed

- `tasks`: accepts a confirmed feature spec as well as an architecture doc, with a shorter format for a single feature. It also updates unbuilt tasks when a change makes them wrong.
- `issue-tracking`: a light rollout for a single feature, with type and priority labels only. The spec issue becomes the parent when there is one.
- `issue-tracking`: every new issue gets one type label (`task`, `bug` or `enhancement`), unless the project already tells types apart another way. Missing labels are created only after your OK. Issue templates have a place for where a finding was discovered.
- `build-loop-setup`: the loop file records where findings go, and close-out recommends keeping or dropping each one. A finding that blocks the phase goal, or makes a confirmed decision or an unbuilt task wrong, is reported at once. The file can name several task docs, one per phase or feature. Run the skill again to add this to an existing loop file.
- `phase-closeout`: every waiting finding is decided before the retrospective (schedule, later or close), beside carry-overs and open items. `tasks` picks up the scheduled ones for the next phase.
- `agent-guidance`: the guidance file names where findings and specs live, so a new session does not ask again. Run it once on an existing project to add the lines.

### Fixed

- `issue-tracking`: the GitHub sub-issue command sends the issue id as a number, as the API expects.
- `build-loop-setup`: when the heavy mode file is missing, the loop asks you to run the skill. It tried to run it itself, which an agent cannot do.

## [0.4.4] - 2026-12-24

These changes come from real use in three projects. Run `build-loop-setup` again to add them to an existing loop file.

### Added

- `build-loop-setup`: review levels. The plan proposes a fresh agent, `/code-review medium` or `/code-review high` by risk, and you confirm.
- `build-loop-setup`: `batch` mode can group items that share code, with one check, review and commit per group.
- `build-loop-setup`: a `Record commits` project value keeps the task record out of code commits when your repo separates docs and code.
- `build-loop-setup`: tests for new logic come from numbered spec statements, before the code or from an agent that has not seen it. Live test samples are tried through the real entry point before the plan gate, and visible work is checked for each role.
- `build-loop-setup`: an urgent finding stops the work, even outside the task. Other outside findings are listed, and you place them at close-out.

### Changed

- `build-loop-setup`: a task uses the default mode without asking again, and you can change commit timing for one task.
- `build-loop-setup`: a question from you at a gate is never taken as approval. A fix made after a review is reviewed or marked as not reviewed. You decide on each deferred live test at close-out.
- `build-loop-setup`: the run log has one row per group, fixed values, and columns for review findings and mutation results.
- `build-loop-setup`: an update points out project values that contradict a core rule.

### Fixed

- `build-loop-setup`: drafts are saved beside the target file, so a cleared temporary folder no longer loses them.
- `build-loop-setup`: the heavy mode file names the project's real main file, and paths numbered by phase use a pattern instead of the current phase.

## [0.4.3] - 2026-12-23

### Added

- `issue-tracking`: ready-made templates for tasks, bugs, feature requests and PRs/MRs, for GitHub and GitLab. The skill fills them from the project, shows them before writing, and never overwrites existing ones.

### Changed

- `issue-tracking`: a value stated in an issue or PR/MR, such as a limit or a timeout, names its source or is marked "unconfirmed". The task and PR/MR templates have an Evidence section for this.
- `blueprint` and `tasks`: the same rule applies where values are first decided. The architecture doc names a source beside each stated value, tasks carry it in an Evidence line, and a task that depends on an unconfirmed value stays blocked. You can accept a provisional value, recorded as your decision.

## [0.4.2] - 2026-12-23

### Added

- `build-loop-setup`: a `Commits` project value sets when the loop commits: `per-item` (recommended, as before), `at-end` or `on-request`. The skill asks for it at generation, or when you update an existing file.

### Changed

- `build-loop-setup`: in the generated loop file, delegated agents report their decisions, rejected options, assumptions and open questions. An agent that meets a choice the plan does not settle stops and returns it, and the main session asks you. Every decision question carries options, a recommendation and the reason. Run `build-loop-setup` again to add this to an existing loop file.

## [0.4.1] - 2026-12-15

### Added

- `build-loop-setup`: the generated loop file has a `batch` mode beside the existing `step` mode. In `batch`, the loop plans all acceptance items once, posts every open question with the plan, and waits for one OK. Items then build and check without a gate between them, and live tests that need the person wait until the end. A drifted item re-opens a gate for itself only. The loop asks the mode at the start of each task, and the file holds a default mode, which `build-loop-setup` asks at generation. Heavy mode tasks default to `step`.

### Changed

- The copied skills are synced to upstream `665a2d0`. `tdd` adds a mock-drift anti-pattern, and `grilling` also requires every fact to be looked up before the session ends.

## [0.4.0] - 2026-12-06

### Added

- `blueprint` asks whether a superseded ADR is kept and marked `superseded by ADR-NNNN` (the default) or deleted and replaced by the new ADR. It asks once with the doc layout question, records the answer in the Doc layout note, and `agent-guidance` carries it into the guidance file. Unanswered or unattended means keep, and a convention the repo already follows wins.
- `CHANGELOG.md`, with a check that the current `plugin.json` version has an entry.
- `CONTRIBUTING.md`, `SECURITY.md` and issue forms for bugs and changes. Open an issue first, and report security problems privately.
- The `Assisted-by:` commit trailer rule, and an AI-assistance line at the end of PR descriptions, in `AGENTS.md` and `CONTRIBUTING.md`.

### Changed

- The copied skills are synced to upstream `f72828b`. `domain-modeling` bolds other glossary terms inside a definition, links the DDD bounded context, and its ADR format now suggests deleting a superseded ADR instead of marking it (see the `blueprint` change above). `grilling` no longer says to keep asking while a sub-agent explores.
- Work lands through pull requests with rebase merges, behind a ruleset on `main`.
- The weekly upstream sync no longer runs in forks.
- CI uses `actions/checkout` v7.

## [0.3.4] - 2026-12-06

### Added

- A root MIT `LICENSE` for this repo's own code.
- The HumanLayer MIT notice for the `show-me` text that `pr` adapts, and a `notices` entry for it in `vendor.json`.

### Changed

- `pr/CREDITS.md` links the real `show-me` source, `humanlayer/skills`.
- README: a license section, a pre-1.0 note, the namespaced `/agent-skills:skill-map` command, and wording that covers the upstream sync PRs. The private-repository note is gone.
- The marketplace description no longer says "private".

## [0.3.3] - 2026-11-21

### Changed

- `blueprint`: the doc layout answer is saved as a dated Doc layout note under the Scope Statement, and it is always written ("skill defaults" when nothing differs). Later skills look for it in this order: session chat, guidance file, architecture doc, handoff note.
- `blueprint`: a layout answer that arrives after docs are written to files means relayout first, as a confirmed draft, before any other doc edit.
- `blueprint`: Stage 12 follows Stage 9 and Stage 11, each where it applies. A no to Stage 9, and a Stage 11 with nothing to sweep, are recorded as not applicable.
- `blueprint`: a handoff note lists each gate as passed, owed, waived by person or not applicable.
- `blueprint`: after an invalidated premise, use Stage 10 once a confirmed document or written file holds a decision built on it, otherwise Stage 6.
- `blueprint`: a project's own versioning rule wins over the defaults. The MINOR and PATCH wording matches in the `agent-guidance` template and requirements.
- `blueprint`: Path C batches questions by default. A glossary term confirmed in chat follows the draft location. The Pre-Send Verification Pass covers any draft.
- `phase-closeout`: a missed phase goal can close out, a task with no Priority counts as `must`, and uncommitted task docs get an offer to commit before the retrospective draft and need consent to delete.
- `agent-guidance`: the file states the recorded doc layout. A project's checked convention wins over the requirements.
- `docs/engineering/blueprint.md`: new questions, and a Limitations section.

## [0.3.2] - 2026-11-21

### Added

- A `pre-push` hook that runs `scripts/check.py` (enable it with `git config core.hooksPath .githooks`).

### Changed

- `blueprint`: Stage 7 requires the doc layout to be confirmed before the first full draft, even when Stage 1 was skipped. A per-document layout table shows the choices.
- CI runs only on pull requests and by hand, and Dependabot checks monthly, because GitHub Actions minutes ran out.

## [0.3.1] - 2026-11-20

### Added

- `build-loop-setup` adapts to the tracker tools a project uses: the host, a read tool, a write tool and the token variable name. It works with `gh`, `glab` or an MCP server, and never records a token.

### Changed

- `build-loop-setup` docs record its limitations.

## [0.3.0] - 2026-11-06

### Added

- `build-loop-setup`: a user-invoked skill that generates `build-loops.md` and an optional `heavy-addons.md`, and updates them on a re-run without overwriting edits.

### Changed

- `blueprint` asks where full document drafts go (chat, repo files, or elsewhere) before writing any file.

## [0.2.1] - 2026-11-06

### Added

- `skill-map`: a user-invoked router that lists every shipped skill, in a new `meta` bucket. A check fails when a shipped skill has no row in it.
- A weekly upstream sync that opens one pull request for the copied skills, and Dependabot for GitHub Actions versions.

### Changed

- The marketplace is named `dimzignas`, so the install is `agent-skills@dimzignas`.
- `tdd`: tests are derived from requirements before the seams are agreed (a patch on the upstream copy).
- `pr`: the repo's own PR or MR template is the backbone (a patch on the upstream copy).
- The copied skills are synced to upstream `4ae2317`.
- README: author and thanks, a docs link for every skill, and update steps.

### Fixed

- `blueprint` asks which doc layout to use, and no longer assumes the skill defaults.

## [0.2.0] - 2026-11-01

### Added

- `tasks`, `agent-guidance` and `phase-closeout`, split out of `blueprint` as skills of their own, each with a docs page. `blueprint` keeps the gates and calls them at their stages.
- Static checks (`scripts/check.py`), a CI workflow, a README and an `AGENTS.md`.
- `blueprint`: frontier rounds, a living glossary, the ADR significance test, and a "not yet specified" status for open items.

### Changed

- `writeup` is renamed `writemd`, and its scope narrows to local Markdown files, with separate rules for long documents.
- `issue-tracking` merges the GitHub and GitLab conventions into one rule set, with a shared rollout plan.
- `blueprint` is restructured by progressive disclosure, so a session loads only the stage it needs.
- The licence rule covers borrowed text as well as copied skills.

## [0.1.0] - 2026-10-18

### Added

- First release. The own skills `blueprint` (gated architecture planning), `writeup` and `issue-tracking`.
- Seven skills copied from `mattpocock/skills`: `codebase-design`, `domain-modeling`, `research`, `tdd`, `pr`, `grilling` and `writing-for-agents`.
- The plugin and marketplace manifests, a README and agent guidance.

[Unreleased]: https://github.com/dimzignas/agent-skills/compare/v0.5.0...HEAD
[0.5.0]: https://github.com/dimzignas/agent-skills/compare/v0.4.4...v0.5.0
[0.4.4]: https://github.com/dimzignas/agent-skills/compare/v0.4.3...v0.4.4
[0.4.3]: https://github.com/dimzignas/agent-skills/compare/v0.4.2...v0.4.3
[0.4.2]: https://github.com/dimzignas/agent-skills/compare/v0.4.1...v0.4.2
[0.4.1]: https://github.com/dimzignas/agent-skills/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/dimzignas/agent-skills/compare/v0.3.4...v0.4.0
[0.3.4]: https://github.com/dimzignas/agent-skills/compare/v0.3.3...v0.3.4
[0.3.3]: https://github.com/dimzignas/agent-skills/compare/v0.3.2...v0.3.3
[0.3.2]: https://github.com/dimzignas/agent-skills/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/dimzignas/agent-skills/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/dimzignas/agent-skills/compare/v0.2.1...v0.3.0
[0.2.1]: https://github.com/dimzignas/agent-skills/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/dimzignas/agent-skills/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/dimzignas/agent-skills/releases/tag/v0.1.0
