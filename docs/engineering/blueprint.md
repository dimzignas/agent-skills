# blueprint

## What it does

Runs a gated planning session that takes a project, existing or blank, from a rough idea to a confirmed architecture doc. It works in 13 stages, each with an entry condition and an exit gate, so a known rule cannot be skipped under conversational momentum. It grounds itself in the real repo, restates the scope for your confirmation, compares real options, researches what memory cannot answer, asks questions in rounds, and compiles the architecture doc. Stages 8, 12 and 13 are run by `tasks`, `agent-guidance` and `phase-closeout`; `blueprint` keeps their gates and calls them. Terms go to a root `GLOSSARY.md` and hard-to-reverse decisions to `docs/adr/`, both written through `domain-modeling`.

## When to reach for it

- You want to plan or redesign a backend or system architecture.
- You have a vague idea and are not sure what to build yet.
- You have an ad-hoc architecture discussion to compile into docs.
- A late idea or finding makes a confirmed decision wrong.

For a feature that changes no confirmed decision, use `to-spec` instead. See [Which route do I need?](../walkthroughs.md#which-route-do-i-need)

## Example prompts

> Use blueprint to plan a booking system for small clinics. I only have a rough idea.

> We need to split billing out of the monolith. Plan the architecture with me before any code.

> Compile what we discussed today into an architecture doc.

> Finding 14 means a clinic can have several owners. Does that change the architecture?

## Common questions

**Why so many gates?** Each documented failure was a known rule skipped, not a missing rule. A gate is a structural stop, so skipping it means overriding it on purpose.

**What if I picked the wrong skill?** It checks at the start whether the work contradicts a confirmed decision. If not, it recommends the lighter route, and you choose.

**Something came up after the docs were confirmed. Do I start over?** No. It enters at the correction stage: every earlier decision is marked keep, revise or discard before any file changes.

**Does it write files without asking?** No. It asks where full drafts go (chat, uncommitted repo files, or elsewhere) and waits for your explicit confirmation. The one exception: a term you confirmed in chat is written to `GLOSSARY.md` straight away, unless you chose chat for drafts or there is no repo.

**Does it follow my repo's doc layout?** It asks, before the first full draft, even if the session started from an existing handoff note. If your layout differs from the skill defaults, it shows one table, a row per document type, and uses the one you pick for each.

**Are old ADRs kept or deleted when a decision changes?** You choose. The skill asks once, with the layout question: keep the old ADR and mark it `superseded by ADR-NNNN` (the default), or delete it and replace it with the new ADR, listing the old approach under Considered Options (git keeps it). The `domain-modeling` skill describes the delete route, so this choice settles it. If you do not answer, or nobody is there to ask, the ADR is kept.

**What if I answer the layout question late?** If docs are already written to files in the other layout, the skill relays them out first, as a draft you confirm, before any other doc edit. If nothing is written yet, it drafts in your layout and queues any migration as a task.

**Can I start from a handoff note?** Yes. Before stopping mid-plan, the skill writes each gate into the note as passed, owed, waived by you, or not applicable. A session that starts from it runs the owed gates first. Without that list, it names the gates it will rely on and tells you which are unverified.

**In what order does it finish?** Repo alignment, then the consistency sweep, then the guidance file, each where it applies. A step with nothing to do is recorded as not applicable.

**Whose versioning rule wins?** Yours. If your guidance file sets its own version or Changelog rule, the skill follows it instead of its defaults.

**What if my answer depends on something nobody has decided?** The item is recorded as an Open Item or Not Yet Specified, and design that depends on it waits. The skill will not fill the gap with a plausible default.

**Where do the numbers in the doc come from?** Each stated value, such as a limit or a timeout, names its source: a measurement, primary docs, or a decision with who made it and when. A value with no source is marked unconfirmed, and work that depends on it waits. You can accept a provisional value, and the doc records that as your decision.

**Do I need the other skills installed?** Yes, install the whole plugin. `blueprint` calls `research`, `grilling`, `domain-modeling`, `codebase-design`, `tasks`, `issue-tracking`, `agent-guidance` and `phase-closeout`.

## Limitations

- A handoff note with no gate list makes the next session re-run the gates it relies on.
- A breakdown made without `tasks` has no Priority field. At closeout every task counts as `must` and must be finished, reclassified with a reason, or recorded under a missed goal.
- Stage 7 starts on judgment ("enough decisions accumulated"). Open Items and the open-item rule catch a compile that starts too early.
- The Pre-Send Verification Pass is an internal check, not shown to you.
- Stage 3 compares named options before a mechanism locks, which can feel like ceremony if you have already decided.

## It's working if

- The architecture doc opens with a Scope Statement you confirmed, and every Details section has an Origin.
- Questions arrive as one numbered round at a time, each with a recommended answer, and business-process questions say "undocumented, your call".
- Every stated value has a source beside it, or says "unconfirmed".
- Open items stay open until you resolve them, and nothing is built around them.
- After a late correction, you see an audit of every earlier decision, not a patch to the newest section.
