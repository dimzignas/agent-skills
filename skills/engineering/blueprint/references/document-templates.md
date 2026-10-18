# Document Templates

Exact structural skeletons for each document type this skill produces. Copy the shape, not the example content — fill in with the real project's decisions.

## Table of Contents
- [Architecture Doc](#architecture-doc)
- [Task Breakdown](#task-breakdown)
- [Business-Process Skeleton](#business-process-skeleton)
- [Future/Deferred-Scope Reference](#futuredeferred-scope-reference)
- [Decisions Log (optional)](#decisions-log-optional)
- [Agent-Guidance File](#agent-guidance-file)
- [README](#readme)
- [Issue Tracker Rollout Plan](#issue-tracker-rollout-plan)
- [Task Completion Record](#task-completion-record)
- [Learnings Log (optional)](#learnings-log-optional)
- [Phase Retrospective](#phase-retrospective)
- [Universal Conventions](#universal-conventions)

## Architecture Doc

```markdown
# [Project/Component] Architecture: [one-line description]

> **Version:** X.Y.Z · **Last updated:** [date] · **Status:** [Approved for implementation planning / Draft / etc., plus a note if items are still pending confirmation]

## Initial Scope Statement
The confirmed restatement from Stage 2 (Scope Restatement & Confirmation), reproduced verbatim or lightly cleaned — **not** rewritten fresh at doc-compile time. Includes the confirmation date. If this has been superseded since (via Stage 6 or Stage 10), show the superseded version struck through or noted, with the current version and the date it was reconfirmed — same convention as the Changelog, don't silently overwrite.

## TL;DR
- 3-6 bullets, the highest-level decisions and their one-line rationale.

## Key Findings
- Numbered list of the most load-bearing facts discovered during research/discussion, each citable if from external verification.

## Details

Structured as **named sections modeled on arc42** (the standard, technology-agnostic software-architecture documentation template) rather than an undifferentiated numbered list — this gives every kind of decision a predictable home instead of everything piling into one generic bucket. Skip a section if it genuinely has nothing to say for this project (arc42's own guidance: an empty drawer is still a drawer), but don't silently fold its content into a different section instead — that just recreates the undifferentiated-bucket problem under a different name.

**Every subsection below still needs a non-empty Origin field** — what triggered this content: the Initial Scope Statement, a specific Stage 4 research finding, or a Stage 10 scope-correction, referenced by stage/date rather than re-explained. This is a gate, not a nice-to-have (see the guideline's Stage 7 exit condition), and it applies uniformly across the named sections below, not just to the "Architectural Decisions" one.

If a section's content depends on something still listed in Open Items below, say so explicitly in the section itself rather than presenting the decision as fully settled — don't let the Open Items list be the only place a real gap shows up.

### 1. Context & Scope
What the system talks to and who/what it serves — external systems, upstream/downstream integrations, actors (human or agent). This is the natural home for "who uses this and what does it connect to," separate from the Initial Scope Statement's higher-level why/what.

### 2. Constraints
Technical, organizational, or regulatory constraints that shape the design regardless of preference — a mandated language/platform, a compliance requirement, an existing system it must interoperate with, a hard deadline. Distinct from Open Items: a constraint is known and fixed, not unresolved.

### 3. Solution Strategy
The core approach in a few sentences — the two or three ideas that most define how this system works, before drilling into components. This is where you say *why this overall shape* was chosen over the realistic alternatives, at the whole-system level (component-level and technology-level alternatives belong in Building Block View / Crosscutting Concepts / Architectural Decisions instead).

### 4. Building Block View
The component/module structure — what the major pieces are, what each owns, how they depend on each other. Hierarchically refine only as deep as actually useful; don't manufacture sub-components that don't exist yet.

### 5. Runtime View
**The home for business processes and key operational scenarios** — step-by-step walkthroughs of how the system actually behaves for its most important flows (e.g., "a client requests X: step 1 → step 2 → step 3"). This is where confirmed, settled process/workflow decisions live; it is distinct from the Business-Process Skeleton document, which exists only for *unanswered* process questions still needing stakeholder input.

### 6. Deployment View
Hosting, infrastructure, environments, how build artifacts actually reach a running system.

### 7. Crosscutting Concepts
Overarching, often technical topics that cut across multiple components. **This is where the technology stack lives** — languages, frameworks, libraries, and the rationale for each, alongside recurring patterns (error handling, logging, versioning conventions) and development/deployment process conventions. State what was ruled out and why for each real technology choice, not just the winner.

### 8. Architectural Decisions
Significant decisions not already fully covered above, recorded in lightweight **ADR form** (Nygard format) rather than prose-only:

- **Status:** proposed / accepted / deprecated / superseded (with a reference to the superseding decision, if any).
- **Context:** the issue or forces that necessitated a decision.
- **Decision:** the chosen solution.
- **Consequences:** what results from applying it — positive, negative, *and* neutral. Don't list only the upside.
- **Origin:** as above.

Use this section for decisions that don't map cleanly to one of the structural sections above (2–7) — a structural choice's rationale can live inline in its own section instead of being duplicated here.

### 9. Quality Requirements
Non-functional requirements / quality attributes that matter for this project — performance, scalability, reliability, security, observability, maintainability — stated as concrete scenarios or targets where possible ("must handle N requests/sec," "must degrade gracefully if X is unavailable"), not vague adjectives.

### 10. Risks & Technical Debt
Known problems, shortcuts taken deliberately, and risks worth naming now so they don't get rediscovered later as surprises. Distinct from Open Items (unresolved *decisions*) — a risk can exist even after every decision is made.

### 11. Glossary
Project- or domain-specific terms a future reader (human or agent) won't already know. Skip this section only if the project genuinely introduces no jargon.

## Recommendations
A staged rollout plan if applicable (what to build first, thresholds to proceed to the next stage).

## Non-Goals
Scope that is **permanently** excluded, not just deferred — state each item and why it's out of scope for good. Distinct from the Future/Deferred-Scope Reference document, which is for things that might genuinely be picked up later; don't let an item drift between the two without an explicit Changelog note explaining the reclassification.

## Open Items
Numbered list of anything genuinely unresolved. Never let this disappear into prose elsewhere in the doc. Anything listed here should be checked against every Details section — if a decision was made that implicitly depends on an open item, that dependency should be visible in both places (see Mechanism 6 in the guideline: don't architect around an open item).

## References
Numbered, matching inline [N] citations used in Details. Only for claims actually verified via search/fetch — not for the document's own internal reasoning.

## Changelog
| Version | Date | Change |
|---|---|---|
Entries explain *why* something changed (a corrected assumption, new information), not just *that* it changed. This is the reasoning trail — don't let it become a bare list of "updated X." If the Initial Scope Statement itself was superseded, that's a Changelog-worthy entry, not just an inline edit.
```

## Task Breakdown

One file per build phase: `docs/tasks-<project>-phase-<N>.md`. For phase > 1 it starts only after the architecture doc is re-confirmed (or version-bumped), seeded by re-pitching the prior phase's Carry-over Log and its retrospective's "What to Change Next Phase". The prior phase's file stays as a historical record (never deleted); after Stage 13 its `Docs:` paths resolve via the SHA recorded in that phase's retrospective.

```markdown
# [Project] Task Breakdown & Parallel Execution Plan

> **Version:** X.Y.Z · **Last updated:** [date] · **Status:** Ready for assignment [— note if some tasks are blocked pending a decision]

## How to Use This Document
Explain the per-task field structure (see below) and how AI-agent-assisted execution should use it. State the task-granularity rule explicitly, don't leave it implicit: **one task per page/feature surface, not per module, architecture section, or schema table** — this is what keeps individual tasks easy to assign/reassign as real issue-tracker issues (GitHub/GitLab) later. If a later build phase supersedes this doc with a new one, restate this rule (and the Provenance convention below) in the new doc's own "How to Use" section — don't assume it carries over by precedent alone.

## Phase Goal & Exit Criteria
Written and confirmed **before any task starts**; fixed for the phase (scope is negotiable, the goal is not).
- **Goal:** [1–2 sentences]
- **Exit criteria:** [checkable list — each a command/observable outcome]

## Task ID Provenance — What Moved Where
**Only needed once tasks have actually been renumbered or regrouped from an earlier draft** (a Stage 10 scope-correction, a track split/merge) — omit entirely on a first pass with no prior numbering to reconcile. A table: old ID → new ID → reason, so a reader (or an issue/PR referencing the old ID) can still find the task. Never silently renumber without this — a "Blocked by: T2-3" reference elsewhere in the doc or in an already-created tracker issue becomes silently wrong otherwise.

## Team Size Note (if parallelizing)
State explicitly how the plan degrades if fewer people are available than the number of tracks — don't assume the ideal team size is guaranteed.

## Coordination Rules
Concrete, numbered rules: schema/shared-resource ownership, branch strategy, shared config/env-var pool, pre-commit/test gating, docs-per-task convention, standing security invariants.

## Phase 0 / Foundation (if there's a sequential prerequisite)
Tasks that block everything else. Keep this phase as small as responsibly possible.

## Track N: [Name]
**Owner:** [role/person, or "one person"]

### [task-id]: [Title]
- **Implements:** [section(s) of the architecture doc this builds]
- **Blocked by:** [task IDs or explicit conditions — state "none" explicitly if unblocked, don't leave it implicit]
- **Acceptance check:** [a mechanically verifiable check — a command to run, a specific observable behavior — not "looks right"]
- **Interface contract:** [only if this task exposes something another track consumes — the exact shape, published before dependents need it]
- **Priority:** `must` (phase goal depends on it) or `nice`
- **Docs:** `docs/tasks/track-<N>-<slug>/<task-id>/` — track numbers restart each phase; Stage 13 deletes the track folders, so reuse doesn't collide.
- **Issue:** [real tracker issue number (GitHub `#n` / GitLab `#iid`), added once one exists — omit entirely before that point rather than leaving a placeholder that looks like a real reference]
- **Origin:** *(only if this task has no "Implements" mapping to any architecture doc section — e.g. added directly during a later planning stage.)* What triggered this task and when. Omit this field entirely for tasks that already trace back through "Implements" plus the Task Index below — adding it everywhere would duplicate what the index already gives you.

(Repeat per task, per track.)

## Deferred / Shared Work
Anything not assigned to a track, picked up later — with its own blocked-by field.

## Sync Points
For each sync point: what must be true before it starts, what integration work happens there (not a rebuild), what gets merged/consolidated.

## Command Reference
The actual commands (existing or new) needed to build/test/verify — matching the project's real tooling, not a generic assumption.

## Carry-over Log
Empty until used. Only for tasks that passed the Carry-over Gate. Table: task → reason → phase goal unaffected (confirmation) → target phase → date. Target-phase work is re-pitched there, not auto-inherited.

## Task Index — Architecture Doc Cross-Reference
A table: architecture doc section → task ID(s) that implement it. Every section should appear at least once (or be explicitly marked deferred). Any task with no architecture-doc row here should have its own Origin field above — that's the signal for which tasks need it.

## Changelog
| Version | Date | Change |
|---|---|---|
```

## Business-Process Skeleton

Only needed when architecture and real-world process are genuinely different, unanswered questions — don't create this if the process is already fully specified elsewhere.

```markdown
# [Project] Business Process (Skeleton — Needs [Team/Stakeholder] Input)

> **Version:** 0.1.0 · **Last updated:** [date] · **Status:** Skeleton only — every section is an open question, not a decision

## Why This Document Exists
Name the gap explicitly: which existing docs cover architecture/implementation, and why none of them actually answer process questions.

## What's Already Defined Elsewhere (Not Repeated Here)
Point to the other docs for anything settled, so this doc doesn't duplicate or drift from them.

## Open Question Set N: [Topic]
Bullet list of genuine, unanswered questions. **Do not answer them here.** If you find yourself writing a plausible default, stop — that's the failure mode this document exists to prevent. This is the same discipline as Mechanism 6 (don't architect around an open item) applied to an entire document instead of a single decision.

## How to Use This Document
How answers should be captured as they land (update in place, or promote into the architecture doc), and which downstream tasks should not proceed past a stub until which question sets are resolved.

## Changelog
| Version | Date | Change |
|---|---|---|
```

## Future/Deferred-Scope Reference

```markdown
# Future [Scope Name] — Reference Notes

> **Version:** X.Y.Z · **Last updated:** [date] · **Status:** Reference material only — not a committed roadmap

## What This Document Is (and Isn't)
State plainly: this is not a next phase, not something current work depends on or is building toward.

## Origin
Where this thinking came from (a PRD, an earlier draft that overreached, a stakeholder's stated future vision).

## Deferred Items
### [Item Name]
What it is, why it was scoped out, and a sketch of what it would require if picked up later — enough to not have to re-derive it from scratch, not a full spec.

(Repeat per deferred item.)

## If This Work Is Ever Picked Up
Explicit caution: re-scope against real requirements when they exist, don't implement this document as-is.

## Changelog
| Version | Date | Change |
|---|---|---|
```

## Decisions Log (optional)

A running log of decisions too small or informal for an ADR entry in the architecture doc's Architectural Decisions section, but worth recording so they don't live only in chat or commit history: a config choice, a minor "why X over Y", a resolved gap moved out of a gaps/open-items tracker. Anything with real architectural consequences still goes in the ADR section; this log is for everything below that line. Create it only if the project already has one or the person accepts the offer. Append-only, newest first; a later reversal gets a new entry pointing back to the old one, and the old entry is never edited.

```markdown
# Decisions

Running log of decisions and the reasoning behind them, so settled questions aren't re-argued. Newest first.

---

## [YYYY-MM-DD] — [short decision title]

**Resolves/supersedes:** [gap, Open Item, or earlier entry — omit if none]
**Decision:** [what was decided]
**Why:** [reasoning, with any verified source linked]
**Ruled out:** [alternatives rejected and why — omit if none]
```

## Agent-Guidance File

```markdown
# CLAUDE.md (or AGENTS.md)

[If both files are wanted: AGENTS.md holds the tool-agnostic content; CLAUDE.md starts with `@AGENTS.md` and appends only Claude-specific additions below it — verify this pattern is still current before using it.]

## Current [phase/state]
State plainly which version/generation of the plan is live right now. Point to detailed docs — don't inline architecture detail here.

## Repository layout
Short list of what each major doc/directory is for, including pointers to architecture docs.

## Working in this repo as an agent
The project's real, specific working rules: approval-before-writing (if applicable), commit grouping/message conventions, a branch-naming/lifecycle convention (if feature branches are used), shared-resource ownership, standing security invariants, and no second-person address ("you"/"your"/"yours"/"yourself") in project content — an agent working on the project is a team member on it, not an assistant addressing an external "you" (exception: verbatim titles/quotes from external sources being cited).

Also state, if applicable: no agent-tool-specific config/skill directory (`.claude/skills/`, `.cursorrules`, etc.) ever gets committed to the project; re-read a file before editing it if it was edited by someone else or this is a fresh session; and doc version-bumps happen only for a genuine decision, not a typo/cross-reference fix.

**Keep task-specific workflow rules out of this section — link to a skill instead.** A rule that only matters when doing one specific kind of task (e.g. "when creating a GitHub issue, also wire it up as X and Y") is dead weight loaded into every session regardless of what that session is doing. Once such a bullet grows past a sentence or two, or a project accumulates several of them for the same workflow, extract them into `.claude/skills/<workflow-name>/SKILL.md` (frontmatter `name`/`description` only stay resident; the body loads on invocation) and replace the bullet here with a one-line pointer — e.g. "GitHub issue/PR conventions: see the `github-issue-conventions` skill." Universal rules that apply to *every* task regardless of kind (commit format, approval-before-writing, security invariants) stay inline; only the workflow-specific ones move.

## Commands
The actual build/test/lint/run commands — verified against the real project, not assumed.

## Architecture
Pointers to the relevant architecture doc(s), not inlined detail. If there's a current vs. historical/superseded design, point to both and say which is live.

## What's Not Yet Defined
If a genuine gap exists (e.g., business process vs. architecture, an unresolved Open Item that blocks part of the design), name it here explicitly. Silence on a real gap is worse than naming it — an agent working from this file should not have to infer that something is undecided from its absence.
```

Keep the whole file short — aim under roughly 200 lines. This is a practical ceiling for reliable instruction-following across a full agent session, not a hard technical limit, but treat it as a real constraint: if you're pushing past it, move detail into a referenced doc instead of trimming the guidance itself.

## README

Human-facing setup/contribution doc, sibling to the Agent-Guidance File at the repo root — but a different audience and, critically, a different handoff rule: this file is written for whoever is setting the project up (a new contributor, sometimes a client), and unlike `CLAUDE.md`/`AGENTS.md` it is **not** assumed excluded from client handoff unless the project's own conventions say otherwise. No internal decision narrative or candid process notes belong here — that's what the architecture doc's ADR section and Changelog (plus the optional `decisions.md` log, if the project keeps one) are for.

```markdown
# [Project Name]

[One-line description]

## Quick Start
Prerequisites — exact versions, matching whatever the repo actually pins (`.nvmrc`, `Dockerfile`, CI config), not "latest" or a guess.
Numbered steps: clone → install → configure (e.g. `.env` from `.env.example`, with a callout on any value that must never be a client-bundled/public variable) → run.
State what happens automatically on commit (a pre-commit hook chain), if the project has one, so a new contributor isn't surprised by it.

## Development Workflow
### Commits
The project's real, verified convention (e.g. Conventional Commits + the actual tool enforcing it) — checked against the repo's own config, not assumed generic.
### Pre-commit / CI checks
What actually runs, in what order, and how to intentionally skip one step if the project supports that (and what it does *not* skip).

## [Any local tooling a human dev needs to install] (only if CI runs something remotely that a human should also be able to run locally)
Per-OS install instructions.

## Deployment
The real hosting mechanism, build/serve stages, and CI/CD pipeline — what runs on what trigger, verified against the actual workflow files/Dockerfile, not assumed.

## [Product-specific section(s), only if genuinely part of onboarding]
E.g. a feature tour, tech stack table, design system — whatever a new contributor actually needs to get oriented, not padding restating the architecture doc.
```

Verify every command/version/convention in this template against the real repo (Stage 9's exit gate) before drafting — a README with an unverified command is worse than no README, since a new contributor will actually run it.

## Issue Tracker Rollout Plan

Only needed when the task breakdown's tasks will be represented as real issue-tracker issues (not every project uses its host's issue tracker, or wants task-level issue granularity). Bridges the confirmed Task Breakdown doc into actual repo state — draft this, get it confirmed, **then** run it; each block is a real, visible, hard-to-reverse action on the repo (dozens of created issues), not something to fire unreviewed.

**Confirm the host before drafting anything — never assume GitHub as a silent default.** Check `git remote -v`: `github.com` → GitHub; `gitlab.com` → GitLab. A self-hosted domain (e.g. `git.company.tld`) is ambiguous — check `glab auth status` / `gh auth status` against that hostname, or ask the user. Also confirm the **GitLab tier** (Free vs. Premium/Ultimate) when the host is GitLab: blocking links and epics are paid-tier features there, which changes steps 4-5 below. Anything else (Gitea/Forgejo, Bitbucket, Jira) is out of this template's scope — say so rather than forcing it into one of the two branches.

### Host mechanics reference (verified 2026-09; re-check CLI `--help` before running — both CLIs move fast)

| Concept | GitHub | GitLab |
|---|---|---|
| CLI | `gh` | `glab` |
| Change request | Pull Request (PR) | Merge Request (MR) |
| Issue number used in refs/CLI/API | `#<number>` | `#<iid>` (project-scoped IID; the global `id` is a different value) |
| Label | `gh label create "<name>" --color <hex> --description "<text>"` | `glab label create --name "<name>" --color "#<hex>" --description "<text>"` |
| Milestone | no `gh milestone` command — `gh api repos/{owner}/{repo}/milestones -f title="<title>"` | `glab milestone create --title "<title>" [--due-date YYYY-MM-DD]` |
| Create issue | `gh issue create --title "<t>" --body-file <f> --label <l> --milestone "<m>"` | `glab issue create --title "<t>" --description-file <f> --label <l> --milestone "<m>" --yes` |
| Parent/child | Native **sub-issues**: `gh api repos/{owner}/{repo}/issues/<parent-number>/sub_issues -F sub_issue_id=<child DATABASE id>` — the child's database id (`gh api repos/{owner}/{repo}/issues/<n> --jq .id`), **not** its number | No issue→issue parent/child. Hierarchy is **epic → issue → task**. Epics are group-level and **Premium/Ultimate only**. Adding an existing issue to an epic: `glab issue create --epic <id>` at creation only (verify whether it wants the epic's IID or global ID), or the Work Items GraphQL `workItemUpdate` mutation with `hierarchyWidget: { parentId: "gid://gitlab/WorkItem/<id>" }` (verify exact shape against the current GraphQL reference; the old REST Epic Issues API is deprecated since 17.0). Tasks (Free tier) are a separate work-item type, not issues |
| Blocking relation | Native **Issue Dependencies** (`blocked_by`/`blocking`), separate from sub-issues. REST `POST /repos/{owner}/{repo}/issues/<n>/dependencies/blocked_by` with the blocker's database `issue_id` (verify against current REST docs before running) | **Linked issues**, `link_type` = `relates_to` / `blocks` / `is_blocked_by`. `blocks`/`is_blocked_by` are **Premium/Ultimate**; Free gets `relates_to` only. No `glab issue link` subcommand exists — use `glab api -X POST "projects/:id/issues/<iid>/links" -F target_project_id=<project-id> -F target_issue_iid=<blocker-iid> -f link_type=is_blocked_by` (IIDs, not global IDs). `glab issue create --linked-issues <iid> --link-type is_blocked_by` works only if the blocker already exists |
| Blocking-link behavior on close | Shows as blocked until the blocker closes | The link **persists**; the "blocked" indicator disappears once the blocker closes ("or their relationship is changed") — functionally close to GitHub's auto-resolve, but the relation row stays listed |
| Checklist `- [ ] #<n>` in a tracking issue | Auto-ticks when the referenced issue closes | **Does not auto-tick** — the box stays unchecked until someone ticks it by hand (long-open feature request gitlab-org/gitlab#21011; re-check if still true) |
| Closing keyword | `Closes`/`Fixes`/`Resolves #<n>` in PR body/commit — only auto-closes when merged into the **default branch** (see `github-issue-conventions` skill) | `Close(s/d)`/`Fix(es/ed)`/`Resolve(s/d)`/**`Implement(s/ed)`** `#<iid>` in MR description/commit — same caveat: auto-closes only on merge/push to the **default branch**, and a maintainer can turn auto-close off entirely (Settings → Repository → Branch defaults). Gotcha: `Implements` is a closing keyword on GitLab — an MR description that echoes a task's `Implements:` field next to an issue ref can close that issue |
| Templates | `.github/ISSUE_TEMPLATE/*.md` or `*.yml` (structured issue forms) + `.github/pull_request_template.md` | `.gitlab/issue_templates/*.md` + `.gitlab/merge_request_templates/*.md` — **Markdown only**, no YAML form equivalent. Must be on the default branch to appear. `Default.md` is auto-applied. Quick actions (`/label ~"phase:3" ~"track:1-auth" ~"priority:must"`, `/milestone %"Phase 3"`) inside a template set labels/milestone on submit — GitLab's substitute for a form's default labels |

```markdown
# [Project] — Issue Tracker Rollout Plan ([GitHub | GitLab — tier: Free/Premium/Ultimate])

> **Version:** X.Y.Z · **Last updated:** [date] · **Status:** [Not yet run / Executed for tracks N-M, see status block]

## What This Is
Ready-to-run [`gh` | `glab`] CLI commands to turn the Task Breakdown's tasks into real [GitHub | GitLab] issues, one per task, plus one tracking issue (or, on GitLab Premium/Ultimate, optionally one epic) per track. Source of truth stays the Task Breakdown doc — re-derive from it if it changes, don't let this doc and the tracker drift independently.

## How to Use This Document
0. **Host confirmed as:** [GitHub | GitLab (tier)] — via [git remote / user confirmation]. Every command below is for that host only.
1. Create labels (and optional milestones, e.g. one per phase) first — issues reference them at creation, not after. Labels: `phase:<N>` (one per phase, persists), `track:<M>-<slug>` (short, restarts per phase; description "Build Phase N Track M"), `priority:must` / `priority:nice`. Every task issue gets all three.
   - *GitHub:* `gh label create`; milestones via `gh api .../milestones` (no `gh milestone` command).
   - *GitLab:* `glab label create --name ...` and `glab milestone create --title ...` — both have native CLI commands.
2. Create every task issue, in any order, using the task's six-field structure (implements/blocked-by/acceptance-check/interface-contract/priority/docs) as the issue body, plus its `phase:`/`track:`/`priority:` labels. Note the real number each one gets (GitHub `#number`; GitLab `#iid` — record the IID, and the global `id` too if epics are in play).
3. Create one tracking issue per track: a checklist of literal `- [ ] #<real-issue-number>` lines (real references, not descriptive placeholder text).
   - *GitHub:* only a literal reference auto-ticks on close.
   - *GitLab:* nothing auto-ticks — the checklist is a manually ticked summary; step 4's real relation is what carries live status.
4. **Also link each task issue to its track as a real relation** — not just the checklist line. A checklist line is plain markdown text; it creates no queryable parent/child relationship.
   - *GitHub:* link it as a native sub-issue of the tracking issue (otherwise `has_parent`/`has_children` stay false, no rollup, no sub-issue count). Use the sub-issues API/CLI with the tracking issue as parent and the task issue's **database id** (not its number — fetch via a metadata call) as the child.
   - *GitLab Premium/Ultimate:* issues can't be children of an issue. Either make the track an **epic** (group-level) and add each task issue to it — gives a real parent/child with progress rollup — or keep a tracking issue and add a `relates_to` link from it to each task issue.
   - *GitLab Free:* no epics; a tracking issue plus `relates_to` links to each task issue is the strongest real relation available. State plainly in this doc that there's no rollup. (GitLab *tasks* are Free-tier children of an issue, but they're a separate work-item type — don't recreate task-breakdown issues as tasks just to get a hierarchy.)
5. **Also wire each task's `Blocked by` relationship as a real relation** — not just text in the issue body. A plain-text `Blocked by: #14` line never updates and gives a team member no live way to check status.
   - *GitHub:* native Issue Dependencies (`blocked_by`/`blocking`), separate from sub-issues, auto-resolves when the blocking issue closes, visible directly on the issue page.
   - *GitLab Premium/Ultimate:* linked issue with `link_type=is_blocked_by` (via `glab api .../issues/<iid>/links`, no `glab` subcommand for it). Blocked indicator clears when the blocker closes; the link itself stays.
   - *GitLab Free:* `blocks`/`is_blocked_by` are unavailable — use `relates_to` plus the `Blocked by` text, and note in the doc that blocking status must be checked by hand.
6. Go back and edit each task issue's `Blocked by` text to reference real issue numbers, once they exist (`gh issue edit` / `glab issue update --description-file`).
7. Cross-reference each task's real issue number back into the Task Breakdown doc's `Issue` field.
8. Do both the checklist/text version and the real relation for steps 3-5 — the checklist/text is the human-readable summary, the real relation is what makes status live and queryable instead of something a team member has to re-read a doc to check. Where the host/tier offers no real relation (GitLab Free blocking links), say so explicitly rather than implying the text is live.
9. **Also scaffold issue and change-request templates** if the repo doesn't already have them — check first, don't assume. These exist so a human filing an issue or opening a PR/MR by hand through the host's own UI produces the same shape an agent creating one programmatically would, rather than the two drifting apart. Content: an issue template mirroring the Task Breakdown's six-field structure (Implements/Blocked by/Acceptance check/Interface contract/Priority/Docs) as body sections — Priority included so must/nice reaches the tracker — defaulting to whatever labels this doc's "Setup: Milestones & Labels" step already established; a PR/MR template with a Summary section, a Test-plan checklist, and a reminder line for the closing keyword. Skip this step entirely for a project not using its host's issue tracker for task tracking — same gate as this whole document.
   - *GitHub:* check `find .github -type f`; files are `.github/ISSUE_TEMPLATE/` + `.github/pull_request_template.md`; reminder line is `Closes #<n>` (see the `github-issue-conventions` skill for the default-branch caveat).
   - *GitLab:* check `find .gitlab -type f`; files are `.gitlab/issue_templates/Task.md` + `.gitlab/merge_request_templates/Default.md` (Markdown only; must reach the default branch before the UI offers them). Default labels via quick actions (`/label ~"phase:N" ~"track:M-slug"`; `~"priority:…"` set per issue) at the bottom of the issue template. Reminder line is `Closes #<iid>` — only auto-closes on merge into the default branch, and only if the project hasn't disabled auto-close. Gotcha: on GitLab `Implements #<iid>` is itself a closing keyword — keep the task's `Implements:` field pointing at architecture sections, never at an issue number, if it gets copied into an MR description or commit message.

## Setup: Milestones & Labels
[commands — `gh label create` + `gh api .../milestones` | `glab label create` + `glab milestone create`]

## Setup: Issue & PR/MR Templates
[the two file contents, once confirmed —
 GitHub: `.github/ISSUE_TEMPLATE/task.md` (or a `.yml` form, if the project prefers GitHub's structured-forms UI) and `.github/pull_request_template.md`;
 GitLab: `.gitlab/issue_templates/Task.md` (Markdown + `/label` quick actions — no form equivalent) and `.gitlab/merge_request_templates/Default.md`]

## Per-Track Tracking Issues
[commands — GitHub: tracking issue + sub-issue links | GitLab: tracking issue + `relates_to` links, or an epic per track on Premium/Ultimate — plus a "Done, [date]" status block recording real numbers (and IIDs/IDs on GitLab) once run]

## Track N: [Name]
[one `gh issue create` | `glab issue create` block per task, body = the task's six-field structure, labels = `phase:<N>` + `track:<M>-<slug>` + `priority:<must|nice>`, followed by that task's dependency-link command]

## Changelog
| Version | Date | Change |
|---|---|---|
```

## Task Completion Record

**Not part of the planning session's own document set** — this is generated once per task, during implementation, after the planning session has already produced the Task Breakdown that task came from. Listed here because it's a real, reusable artifact type worth having a shape for, and because it follows the same draft-then-confirm rule as every other document in this set: present it, get confirmation, then commit — never write it straight to disk unreviewed.

Lives at the task's own doc path (the Task Breakdown's `Docs:` field), short and factual — this is a record of what actually happened, not a second planning document.

```markdown
# [task-id]: [Title]

**Status:** [Code done / Done / Blocked on X — plus what's actually still outstanding, if anything]

## What changed
Per file/area touched: what was added or changed and why, in enough detail that someone reading only this (not the diff) understands the shape of the change.

## Verification done
The actual checks run — test suite output, manual verification steps, what was confirmed and how. Not "should work."

## What's left
Anything the task's own acceptance check flagged as deferred (e.g. a live/manual-only check that needs real credentials not yet available) — explicit, not silently dropped. State plainly if there's genuinely nothing left.

## Learnings (optional)
- [learning] — promoted to [agent-guidance file (CLAUDE.md/AGENTS.md) / decisions.md / ADR-n / docs/learnings.md] | task-local
```

## Learnings Log (optional)

Live during a phase at `docs/learnings.md`, so a learning reaches other tasks before closeout. Stage 13 compiles it into the Phase Retrospective, then resets it.

```markdown
# Learnings — Phase [N]

## [YYYY-MM-DD] — [task-id]
- **Learning:** [what was learned]
- **Promoted to:** [agent-guidance file (CLAUDE.md/AGENTS.md) / decisions.md / ADR-n — or "not promoted"]
```

## Phase Retrospective

Produced at Stage 13 at `docs/retrospectives/phase-<N>.md`. Supersedes the phase's per-task docs. Draft, confirm, *then* reset `docs/learnings.md` and delete the per-task docs — the recorded commit SHA is the backup.

```markdown
# Phase [N] Retrospective

> **Version:** X.Y.Z · **Last updated:** [date] · **Status:** [Draft / Confirmed]

## Goal Met?
[Yes / Partially / No — one paragraph, against the Phase Goal verbatim]

## Exit Criteria Results
| Criterion | Result | Evidence |

## Shipped Tasks
| Task | Summary | Verification (from its Completion Record) |

## Carry-overs
| Task | Reason | Goal-unaffected confirmation | Target phase |

## Outstanding from Shipped Tasks / Open Items
Every Completion Record "What's left" item and unchecked live-verification checkbox, resolved here or carried as an Open Item into Phase [N+1].
| Item | Source task | Resolution / carried to |

## Per-Task Docs Archive
Pre-deletion commit: `<sha>` — `git show <sha>:docs/tasks/track-<N>-<slug>/<task-id>/...` recovers any deleted doc.

## Promoted Learnings
| Learning | Promoted to |

## Decisions / Gaps Resolved
[Each with where it now lives]

## What to Change Next Phase

## Changelog
| Version | Date | Change |
|---|---|---|
```

## Universal Conventions

Apply to every document above, regardless of type — except the Decisions Log, Learnings Log and Task Completion Record, which are append-only logs/records, not versioned docs, and carry no metadata block or Changelog:

- **Metadata block** (version, last-updated date, status) at the very top.
- **Changelog table** at the bottom, every entry explaining *why*, not just *that*, something changed.
- **Explicit Open Items/Open Questions sections** for anything unresolved — never let it disappear into prose.
- **Cross-reference by name and section** instead of duplicating content across documents.
- **Mark unconfirmed/placeholder values explicitly as unconfirmed** — a plausible-looking example value must never be presented as settled fact. If a downstream task depends on a value that isn't confirmed, block that task explicitly rather than let it proceed against a guess. This is Mechanism 6 (don't architect around an open item) applied at the document level: an Open Item in one document should never be quietly treated as resolved in another.
- **Semantic versioning** (MAJOR.MINOR.PATCH) for doc versions: MINOR for a genuine decision (a new/changed/reversed choice, an Open Item resolved); PATCH for a non-decision content correction a reader should still know about (e.g. a wrong command or value fixed); MAJOR if it's effectively a different document. A pure typo or cross-reference fix gets **no bump and no Changelog row**, only a mention in the commit message (matches the agent-guidance file's version-bump rule in SKILL.md).
- **The architecture doc's Initial Scope Statement is sourced from Stage 2's confirmed restatement**, not rewritten fresh when the doc is compiled — this preserves the actual reasoning trail rather than a compile-time paraphrase of it.
