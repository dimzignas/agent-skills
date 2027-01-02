# build-loop-setup

## What it does

Generates the instruction file you attach to run a task: with a plan gate per acceptance item or one for the whole batch, delegated work, and QC and QA that check the delegated work. It fills project values from the repo, asks for the rest, and changes the real files only after your OK. The proposal waits in a draft file beside them. You can change any rule. The skill does not run tasks.

## When to reach for it

- A project is starting task work and has no build-loop file.
- You want a newer template in a project that has one. Run it again between tasks.

## Example prompts

Once per project, and again to update:

> /agent-skills:build-loop-setup

Then, in a fresh session for each task. The same line resumes an unfinished one:

> @docs/build-loops.md start T1-2

> @docs/build-loops.md start T1-2 step

## Step or batch

The generated file holds your default mode. To use the other one, add it to the start command: `start <task-id> step`. The loop recommends a change only when the task argues for it.

- **`step`:** plan one item, wait for your OK, build, check, commit, then the next item. Each plan sees the code the earlier items produced. More round trips.
- **`batch`:** plan every item once, post all open questions with the plan, and wait for one OK. Items that share code can form a group, which you approve with the plan. Each group is built, checked and committed together, with no gate between groups. Live tests that need you wait until the end, unless a later item depends on one.

Batch mode stops and re-opens a gate for the affected items when an item drifts from the approved plan: an unplanned file, an answer that changes the approach, or a new open question. A failed check, three failed attempts, an urgent finding, and the stop-and-ask list stop it as in `step` mode. If you answer a gate with a question, that is not an OK: the loop answers and asks again. For a heavy mode task, the loop recommends `step`. After three failed attempts, you choose: retry with a new plan, skip the item for now, or move it out of the task.

## Decisions made by agents

Every decision question you get comes with options, a recommendation and the reason. Delegated agents cannot ask you directly, so an agent that meets a choice the plan does not settle stops and returns it, and the main session asks you. This covers choices about behaviour, an interface, stored data, a dependency, or a file outside the brief.

Agents decide smaller choices themselves and report them with their assumptions. You see that list at each checkpoint in `step` mode, or in the final report in `batch` mode. The reviewer does not see it, so the review stays independent.

## Tests and live checks

For new logic, the plan lists numbered spec statements. Tests come from those, before the code or from an agent that has not seen it, and must fail first. Live tests check assumptions about an outside service. Each sample is tried through the real entry point before you approve the plan.

For visible work, the loop checks that each affected role can reach the feature, on desktop and phone where both are supported.

## Review levels

The plan proposes a level, and you confirm it. The levels are project values, so you can change them.

| Level | Default use |
|---|---|
| Fresh read-only agent | Any other diff that matches a review trigger |
| `/code-review medium` | Production code in 3 or more files, or an interface other modules use |
| `/code-review high` | Auth, tokens, concurrency, caching, stored data, or your core modules |
| `max` or `ultra` | Only when you ask |

A fix made after the review is reviewed too, or marked as not reviewed. `/code-review` runs its own agents, which may not follow your allowed models.

## Findings and leftovers

A security problem, data loss, or a broken build or release stops the work at once, even outside the task. A finding that blocks the phase goal, or makes a confirmed decision or an unbuilt task wrong, is reported at once too, and the tasks that rest on it wait. Other outside findings are listed in the record. At close-out the loop recommends keeping or dropping each one, and you decide. Kept ones go to the project's findings home: issues labelled `needs-triage`, or `docs/findings.md` without a tracker. You also decide whether each deferred live test is dropped or carried to a named task.

## Heavy mode

Optional extra stages for a risky task. Generated only if you ask, and approved per task.

- **Recon:** map every consumer, and turn the spec into a numbered checklist.
- **Parallel lanes:** contract first, then tests written from the spec before the logic exists, then logic and consumers.
- **Mutation probe:** a dedicated agent breaks the code many ways and confirms a test fails each time. Normal tasks get only a quick check of one key condition on new logic.
- **Spec review:** check the diff against the checklist item by item.

Use it for a shared contract change, three or more areas, a data migration, or an auth boundary. It costs about 10 agent runs per task. Normal tasks already delegate and check, so heavy mode adds rigor, not delegation.

## Common questions

**Which models do agents use?** The ones you allow. The skill uses your list if it finds one, and asks if not. The answer is stored in the generated file.

**Does running it again overwrite my edits?** No. Your project values stay. Each difference in the core rules becomes a question, and only a draft is written before your OK. A project value that contradicts a core rule is pointed out.

**Do plugin updates change my files?** No. Run the skill again to get template changes.

**Which tracker tool does it use?** The one you pick, for GitHub or GitLab: a CLI (`gh`, `glab`), an MCP server, or one of each for reads and writes. It detects the host from the git remote and records the tool names and the token variable name, never the token. Permission rules for write commands are offered, not required.

**When does it commit?** You choose a default per project, and can change it when a task starts. It never pushes without your go-ahead.

- **`per-item`** (recommended): one local commit per passed item or group, after your OK (the batch OK covers it in `batch` mode). Easy to undo one item or resume, and close-out can regroup the commits.
- **`at-end`:** no commit until close-out, which proposes the grouping. One bad item is harder to undo.
- **`on-request`:** a commit only when you ask, and close-out proposes a grouping for the rest.

The record can be committed with the code, separately at close-out, or not at all. If your repo keeps docs and code apart, choose `separate`.

**Why does it not use `/loop`?** Every plan gate waits for your OK, so your reply moves the work. In one test, a `/loop` waiting at a gate never woke up. The record holds state, so you can resume in a new session.

## Limitations

- A batch plan is written before the earlier items exist, so it can go stale. The drift stop catches what the agent notices, not what it misses.
- Decision reports are the agent's own account. An agent can miss a choice it made, so the diff and the rerun checks still decide.
- Rule re-reads are voluntary. The agent cannot reliably detect compaction, so the main rules are re-read at every group.
- Generated files get template fixes only when you run the skill again.
- Nothing reads the run log automatically. `phase-closeout` does not use it yet, so review it by hand.
- The heavy mode cost is an estimate from its stage tables, not from real use.
- Dropping `/loop` rests on one test. The design does not depend on it, because your reply drives the work.
- Attended only. Every gate needs a person, and unattended runs are not supported.

## It's working if

- No file is edited before an OK at the plan gate (the batch gate in `batch` mode).
- Each item's record shows real evidence, or says unresolved, and no run log cell is empty.
- No agent the loop starts itself uses a model outside your list.
- Every decision question you get carries a recommendation, and every agent report lists its decisions.
