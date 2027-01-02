---
name: to-spec
description: "Turn the current conversation into a spec for one feature, saved as a file or a tracker issue: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

A spec covers one feature that leaves the confirmed architecture standing. Anything the conversation left undecided goes under Open Questions, never filled in with a plausible answer.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

Run the [routing test](../blueprint/references/routing.md). When it points somewhere other than a spec, say so and let the user choose before going on.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Draft the spec using the template below. Ask where it goes, unless already answered: a file (`docs/specs/<feature>.md`, or the project's recorded [doc layout](../blueprint/references/document-set.md#doc-layout)) or a tracker issue. Show the draft and wait for an explicit OK. Write and publish nothing before it.

4. Save the confirmed spec with its status line set. For a tracker issue, call the Skill tool for "issue-tracking" and use only labels that exist.

5. Recommend the next step: `tasks` to split the spec. A task that depends on an open question stays blocked until the question is settled.

<spec-template>

> **Status:** Draft, or Confirmed [date]

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

A stated value (limit, timeout, size, threshold, version) names its source beside it, or says "unconfirmed" and appears under Open Questions ([Values carry evidence](../blueprint/references/document-set.md#universal-conventions)).

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Open Questions

What is still undecided, who can answer it, and which user stories wait on it. Write "None" when there are none.

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
