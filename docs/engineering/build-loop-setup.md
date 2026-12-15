# build-loop-setup

## What it does

Generates the instruction file you attach to run a task: one acceptance item at a time, with a plan gate per item or one for the whole batch, delegated work, and QC and QA that check the delegated work. It fills project values from the repo, asks for the rest, and writes after your OK. You can change any rule. The skill does not run tasks.

## When to reach for it

- A project is starting task work and has no build-loop file.
- You want a newer template in a project that has one. Run it again between tasks.

Then start each task with `@<path>/build-loops.md start <task-id>`.

## Step or batch

At the start of each task the loop asks which mode to use. The generated file holds your default.

- **`step`:** plan one item, wait for your OK, build, check, commit, then the next item. Each plan sees the code the earlier items produced. More round trips.
- **`batch`:** plan every item once, post all open questions with the plan, and wait for one OK. Items then build and check one after another with no gate between them. Live tests that need you wait until the end, unless a later item depends on one.

Batch mode stops and re-opens a gate for the affected items when an item drifts from the approved plan: an unplanned file, an answer that changes the approach, or a new open question. A failed check, three failed attempts, and the stop-and-ask list stop it as in `step` mode. Heavy mode tasks default to `step`.

## Heavy mode

Optional extra stages for a risky task. Generated only if you ask, and approved per task.

- **Recon:** map every consumer, and turn the spec into a numbered checklist.
- **Parallel lanes:** contract first, then tests written from the spec before the logic exists, then logic and consumers.
- **Mutation probe:** a dedicated agent breaks the code many ways and confirms a test fails each time. Normal tasks get only a quick check of one key condition on new logic.
- **Spec review:** check the diff against the checklist item by item.

Use it for a shared contract change, three or more areas, a data migration, or an auth boundary. It costs about 10 agent runs per task. Normal tasks already delegate and check, so heavy mode adds rigor, not delegation.

## Common questions

**Which models do agents use?** The ones you allow. The skill uses your list if it finds one, and asks if not. The answer is stored in the generated file.

**Does running it again overwrite my edits?** No. Your project values stay. Each difference in the core rules becomes a question, and nothing is written before your OK.

**Do plugin updates change my files?** No. Run the skill again to get template changes.

**Which tracker tool does it use?** The one you pick, for GitHub or GitLab: a CLI (`gh`, `glab`), an MCP server, or one of each for reads and writes. It detects the host from the git remote and records the tool names and the token variable name, never the token. Permission rules for write commands are offered, not required.

**When does it commit?** One local commit per passed item, after your OK (the batch OK covers it in `batch` mode). It never pushes without your go-ahead.

**Why does it not use `/loop`?** Every plan gate waits for your OK, so your reply moves the work. In one test, a `/loop` waiting at a gate never woke up. The record holds state, so you can resume in a new session.

## Limitations

- A batch plan is written before the earlier items exist, so it can go stale. The drift stop catches what the agent notices, not what it misses.
- Rule re-reads are voluntary. The agent cannot reliably detect compaction, so the rules are re-read at every item.
- Generated files get template fixes only when you run the skill again.
- Nothing reads the run log automatically. `phase-closeout` does not use it yet, so review it by hand.
- The heavy mode cost is an estimate from its stage tables, not from real use.
- Dropping `/loop` rests on one test. The design does not depend on it, because your reply drives the work.
- Attended only. Every gate needs a person, and unattended runs are not supported.

## It's working if

- No file is edited before an OK at the plan gate (the batch gate in `batch` mode).
- Each item's record shows real evidence, or says unresolved.
- No agent uses a model outside your list.
