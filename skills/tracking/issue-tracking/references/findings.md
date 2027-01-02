# Findings

A **finding** is anything discovered while doing other work: a bug, a gap, an idea, a cleanup. It is not a carry-over, which is a planned task that left its phase unfinished.

Capture it now, decide on it later. An open finding is not a promise to build.

## Home

Each project keeps findings in one place, never two:

- **Tracker issues** labelled `needs-triage`: the default.
- **`docs/findings.md`:** when the project has no tracker, or the person chooses it. Format: [templates/findings.md](../templates/findings.md). Its Status line stands in for the labels below. The change that solves a finding also removes its entry.

Look for the project's choice in its guidance file (`AGENTS.md` or `CLAUDE.md`). When it is not there, ask once, then offer to add the line, so that later sessions do not ask again.

## Capture

1. **During a task:** write one line in the task's record (what, where, how it was found) and go on with the task. The fix stays out of the current change.
2. **At task close:** show the list with a recommendation for each, keep or drop. File what the person keeps.
3. **Outside a task:** offer to file it straight away.

Before filing, search open and closed issues (or the file). Add to an existing one instead of filing it twice. An issue takes the matching body template with "Found during" filled in, its [type label](../SKILL.md#labels), and `needs-triage`. Milestone, phase and priority come at triage.

**These do not wait for task close:**

| The finding | Do |
|---|---|
| Security problem, data loss, broken build or release | Stop and tell the person now. Keep a security problem out of public issues and tracked files: the person chooses a private channel |
| Blocks the current phase goal | Triage it now, into this phase |
| Makes a confirmed decision or an unbuilt task wrong | Hold the tasks that rest on it, and run the [routing test](../../../engineering/blueprint/references/routing.md) |

## Triage

The person decides, one of three for each finding. Recommend one, with the reason:

- **Schedule:** remove `needs-triage` or `later`, and add a priority and the target phase or milestone. The [routing test](../../../engineering/blueprint/references/routing.md) says how to plan it.
- **Later:** replace `needs-triage` with `later`, and comment why it waits and what would bring it back. Look at these again when planning the next phase or feature.
- **Close:** with the reason.

Triage runs at phase closeout, when a feature with its own breakdown is done, and whenever the person asks. It is done when no `needs-triage` item is left.

## Several findings, one task

| Case | Do |
|---|---|
| The same problem, reported more than once | Keep the clearest issue as the task. Copy useful details into it, then close the others as duplicates of it |
| Different problems, solved by one piece of work | Create one task issue, and make each finding its child with a real link |
| One finding | Its issue becomes the task |

For different problems under one task:

- Findings stay open until the change request merges. Creating the task fixes nothing.
- Each finding keeps its own check. Closing the parent does not close its children, so the change request names every issue: `Closes #20, closes #11, closes #12`.
- A finding the work did not solve is left out of that line, stays open, and gets `needs-triage` back.

When a task breakdown is in use, the task gets its entry there too, with the number of its existing issue in the `Issue` field, so that a rollout does not create a second one. The breakdown stays the source of truth for tasks.
