# Stage 1: Establish Ground Truth

Read before starting Stage 1. Entry: the start of any planning session, before technical discussion begins.

Ask which path applies, as a structured choice that always leaves room for free text:

- Existing project to build on
- New project, clear picture
- New project, needs help figuring out what it should be
- Other, or a mix

## Path A: existing project

- Get repo access (upload, path, or connected tool).
- Let size select itself: ask what area of the codebase the work concerns instead of applying a file or line threshold.
  - Small or medium scope: **Document-First**. Scan the whole relevant area before anything else.
  - Large or monorepo scope: **PRD-First**. Get a rough statement of intent first, then document only the relevant areas. Scanning everything upfront becomes the bottleneck.
- Exit: real files have been read, not only described by the person.

## Path B: greenfield, clear picture

- The person states the project directly. Draft a 5W+1H picture from what is given: who it is for, what it does, why it is needed, where and when it runs, how it broadly works.
- When the picture is incomplete, name the specific gap and offer an explicit choice: ask a couple of clarifying questions, or run with what is there and flag the gap as an open item. The person picks the trade-off. Neither silent progress nor unilateral interrogation.
- Exit: a 5W+1H draft, complete or with explicit, person-chosen open items.

## Path C: greenfield, needs elicitation

- Batch a few questions per round by default. Go one at a time only if the person asks.
- Elicit 5W+1H batched sensibly: never all six in one round.
- Exit: same as Path B.

## Inline inconsistency flagging (all paths)

When an answer contradicts or surprises what is already established, not only when it is incomplete, say so in the moment. Do not fold it into the draft and wait for Stage 2 to catch it. Stage 1 catches raw inconsistency during gathering. Stage 2 confirms that the resolved synthesis is correct. Resolving an odd answer early is cheaper than restating a muddled picture later.

## Domain files

Check for an existing `GLOSSARY.md`, `docs/adr/` and docs layout. Ask about any layout difference, and whether a superseded ADR is kept and marked or deleted ([Doc layout](document-set.md#doc-layout)). Hold the answer in chat and the handoff note until Stage 2 saves the Scope Statement, then attach it there. Record any location that differs from the defaults (root `GLOSSARY.md`, `docs/adr/`). Stage 12 writes the override into the agent-guidance file.

## Exit

All three paths converge into [Stage 2](guideline.md#stage-2-scope-restatement--confirmation). No path, including Path A, skips the restatement gate.

*Prevents: no failure in the original session maps here, since it had a repo from the start. The stage exists because the original guideline had no answer for a greenfield entry point.*
