# Routing test

Where a piece of work goes next. Run it when an idea, a request or a finding arrives, before choosing how to plan it. This file is the only home of the test: other skills link here.

Route by what the work **changes**, never by its size. A one-line idea can break the architecture, and a large feature can leave it alone.

## The test

**Does this make a confirmed decision wrong?**

Confirmed decisions sit in the architecture doc, the ADRs, a confirmed spec and the task breakdown. Read the ones the work touches. When the project has none of these, compare with how the code works today.

Take the first row that matches:

| The work | Route |
|---|---|
| Is a new system, or an idea with no shape yet | `blueprint`, from Stage 1 |
| Cannot be judged yet: a fact or a choice is missing | `grilling` with `domain-modeling` until it can, then this test again. The person can start that by typing `/agent-skills:grill-with-docs` |
| Changes only what one feature's spec decided, or answers its open question | Edit the spec after an OK and date its status line, then update its unbuilt tasks through `tasks` |
| Contradicts a confirmed business rule, architecture choice, or other decision that work beyond one feature relies on | `blueprint`. Stage 10 when a confirmed document holds that decision, Stage 6 when it was only made in the current session, Stage 1 (Path A) when the project has no planning docs |
| Makes only unbuilt tasks wrong | Update the task breakdown through `tasks` |
| Breaks nothing, and needs several tasks | A spec: the person types `/agent-skills:to-spec`, then `tasks` splits it |
| Breaks nothing, and fits one task | One issue through `issue-tracking`, or one task in the breakdown, then build it |

Adding is not contradicting. A new component that leaves every confirmed decision true, such as a first background job, takes one of the last two rows, and gets an ADR if it passes the [ADR test](guideline.md#adr-significance-test).

## Applying it

1. Name the row, the decision at stake (with the document or code that holds it) and the recommended route.
2. The person chooses. This is a recommendation, not a gate: when they pick another route, go with it, and write the affected decision down as an Open Item in whatever document comes next.
3. An unbuilt task that rests on an affected decision waits until that decision is settled. Other tasks continue.

Run it once per piece of work. Do not repeat it when this session already has the answer and nothing has changed since.
