# Walkthroughs

What to type, and what you get, when a piece of work crosses several skills. The project details are invented. Each skill's own page has more example prompts.

- [Which route do I need?](#which-route-do-i-need)
- [One feature, from idea to issues](#one-feature-from-idea-to-issues)
- [A whole project](#a-whole-project)
- [Findings while you build](#findings-while-you-build)

## Which route do I need?

Ask one question: **does this make a confirmed decision wrong?** Size does not matter. A one-line idea can break the architecture, and a large feature can leave it alone. Adding something new is fine as long as every confirmed decision stays true.

| The work | Start with |
|---|---|
| A new system, or a vague idea for one | `blueprint` |
| You cannot tell yet | `/agent-skills:grill-with-docs` |
| Changes only what one feature's spec decided | Edit the spec, then `tasks` to update its breakdown |
| Contradicts a confirmed business rule, architecture choice, or decision other work relies on | `blueprint` |
| Makes only unbuilt tasks wrong | `tasks`, to update the breakdown |
| Breaks nothing, needs several tasks | `/agent-skills:to-spec` |
| Breaks nothing, fits one task | One issue, then build it |

You do not have to work this out yourself. `blueprint` and `to-spec` check it when they start, and `grill-with-docs` ends by recommending a route. You can always choose another one.

If the project has no planning docs, the question is asked against how the code works today.

## One feature, from idea to issues

You want users to export large reports as CSV.

### 1. Talk it through

> /agent-skills:grill-with-docs Users want to export reports as CSV. Some have 500k rows.

You get rounds of numbered questions, each with a recommended answer. Suppose you settle on a background job, and files kept for 7 days.

**Written as you go:** a term in `GLOSSARY.md`, such as "Report Run". An ADR for the background job is offered, because it is hard to reverse, surprising without context, and a real trade-off. The 7-day limit fails that test, so it gets none.

It ends by recommending the next step: nothing confirmed breaks and it needs several tasks, so a spec.

### 2. Write the spec

> /agent-skills:to-spec

It proposes where to test the feature, you confirm, and it drafts the spec. Anything undecided is under Open Questions. After your OK it is saved as `docs/specs/csv-export.md`, or as a tracker issue if you prefer.

### 3. Split it into tasks

> Break the CSV export spec into tasks.

You confirm the goal and the tasks, saved in `docs/tasks-csv-export.md`:

| Task | Blocked by | Priority |
|---|---|---|
| 1: export a small report from start to finish | none | must |
| 2: handle 500k rows, with progress shown | 1 | must |
| 3: delete files after 7 days | 1 | nice |

### 4. Create the issues

> Turn these tasks into GitHub issues, with a "CSV export" milestone.

You see the plan first: titles, labels, blockers, and anything to create. After your OK you get three issues with type and priority labels, the milestone, and real "blocked by" links. If the spec is an issue, it becomes their parent.

### 5. Build

> Build issue 21 test-first.

Then ask for the PR, which closes the issue when it merges into the default branch. After the last `must` task, the breakdown is marked done, the spec's issue is closed if it has one, and you are offered a triage of any findings.

## A whole project

### 1. Plan

> Use blueprint to plan a booking system for small clinics. I only have a rough idea.

Expect several rounds over one or more sessions: a scope statement you confirm, options compared, questions in rounds, then an architecture doc you confirm.

> Stop here and write a handoff note.

A later session that starts from that note runs the checks still owed.

### 2. Break down phase 1

> Break docs/architecture.md into tasks for phase 1. Two people will work on it.

### 3. Create the issues and the guidance file

> Draft the rollout plan to turn phase 1 into GitLab issues.

> Create AGENTS.md for this project.

### 4. Build, one task at a time

Once per project:

> /agent-skills:build-loop-setup

Then, in a fresh session for each task:

> @docs/build-loops.md start T1-2

Starting a task never needs the previous chat: its record holds the state.

### 5. Close the phase

> Phase 1 is done. Close it out.

You decide on carry-overs, open items and findings, confirm the retrospective, then start phase 2 with `tasks`.

## Findings while you build

You planned an older project, and each task you build turns up new bugs, gaps and ideas.

**During the task,** they are listed in the task's record, and the task continues. Three kinds do not wait: a security, data-loss or broken-build problem, one that blocks the phase goal, and one that makes a confirmed decision or an unbuilt task wrong.

**When the task closes,** you keep or drop each one. The kept ones become issues labelled `needs-triage`, or entries in `docs/findings.md` if the project has no tracker.

**In any later session,** pick them up again:

> Show me the findings waiting for triage, with a recommendation for each.

For each, you choose: schedule it, leave it for later with a reason (labelled `later`), or close it. Phase closeout does the same for any still waiting, and so does finishing a feature.

**When several have one fix:**

> Findings 11, 12 and 13 can all be solved by moving the export to a background job. Group them under one task.

You get one task issue with the three findings as its children. They stay open until the PR merges, and the PR closes each one it solved. One it did not solve goes back to waiting for triage. If two findings are the same problem, one is kept and the other is closed as a duplicate.

**When one changes the plan:**

> Finding 14 means a clinic can have several owners. Does that change the architecture?

If a confirmed decision no longer holds, `blueprint` checks every earlier decision (keep, revise or discard) before any file changes, then the unbuilt tasks are updated. This is a correction to the existing docs, not a new start.

**For a project that already has a guidance file,** add the findings home once:

> Update AGENTS.md: findings go to GitHub issues labelled needs-triage.
