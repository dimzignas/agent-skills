# Architecture Doc

```markdown
# [Project/Component] Architecture: [one-line description]

> **Version:** X.Y.Z · **Last updated:** [date] · **Status:** [Approved for implementation planning / Draft / etc., plus a note if items are still pending confirmation]

## Initial Scope Statement
The confirmed restatement from Stage 2 (Scope Restatement & Confirmation), reproduced verbatim or lightly cleaned, **not** rewritten fresh at doc-compile time. Includes the confirmation date. If this has been superseded since (via Stage 6 or Stage 10), show the superseded version struck through or noted, with the current version and the date it was reconfirmed (same convention as the Changelog). Never overwrite it silently.

## TL;DR
- 3-6 bullets, the highest-level decisions and their one-line rationale.

## Key Findings
- Numbered list of the most load-bearing facts discovered during research/discussion, each citable if from external verification.

## Details

Structured as **named sections modeled on arc42** (the standard, technology-agnostic software-architecture documentation template) rather than an undifferentiated numbered list. This gives every kind of decision a predictable home instead of everything piling into one generic bucket. Skip a section if it genuinely has nothing to say for this project (arc42's own guidance: an empty drawer is still a drawer), but don't silently fold its content into a different section instead. That just recreates the undifferentiated-bucket problem under a different name.

**Every subsection below still needs a non-empty Origin field**: what triggered this content: the Initial Scope Statement, a specific Stage 4 research finding, or a Stage 10 scope-correction, referenced by stage/date rather than re-explained. This is a gate, not a nice-to-have (see the guideline's Stage 7 exit condition), and it applies uniformly across the named sections below.

**Every stated value names its source beside it**, or says "unconfirmed" and appears in Open Items. For example: "Timeout: 30 s (slowest of 200 requests took 21 s, `<command>`, [date])".

If a section's content depends on something still listed in Open Items or Not Yet Specified below, say so explicitly in the section itself rather than presenting the decision as fully settled. Do not let the Open Items or Not Yet Specified list be the only place a real gap shows up.

### 1. Context & Scope
What the system talks to and who/what it serves: external systems, upstream/downstream integrations, actors (human or agent). This is the natural home for "who uses this and what does it connect to," separate from the Initial Scope Statement's higher-level why/what.

### 2. Constraints
Technical, organizational, or regulatory constraints that shape the design regardless of preference: a mandated language/platform, a compliance requirement, an existing system it must interoperate with, a hard deadline. Distinct from Open Items: a constraint is known and fixed, not unresolved.

### 3. Solution Strategy
The core approach in a few sentences: the two or three ideas that most define how this system works, before drilling into components. This is where you say *why this overall shape* was chosen over the realistic alternatives, at the whole-system level (component-level and technology-level alternatives belong in Building Block View / Crosscutting Concepts / Architectural Decisions instead).

### 4. Building Block View
The component/module structure: what the major pieces are, what each owns, how they depend on each other. Hierarchically refine only as deep as actually useful; don't manufacture sub-components that don't exist yet.

For a code project, place each seam deliberately, using the vocabulary in the `codebase-design` skill (module, interface, seam, adapter). Apply three tests: the **deletion test** (delete the module in your head: if the complexity vanishes it was a pass-through, if it reappears across N callers it earns its keep); **one adapter means a hypothetical seam, two means a real one** (add a seam only where something actually varies); and **test at the highest existing seam**, since fewer seams is better.

### 5. Runtime View
**The home for business processes and key operational scenarios**: step-by-step walkthroughs of how the system actually behaves for its most important flows (e.g., "a client requests X: step 1 → step 2 → step 3"). This is where confirmed, settled process/workflow decisions live; it is distinct from the Business-Process Skeleton document, which exists only for *unanswered* process questions still needing stakeholder input.

### 6. Deployment View
Hosting, infrastructure, environments, how build artifacts actually reach a running system.

### 7. Crosscutting Concepts
Overarching, often technical topics that cut across multiple components. **This is where the technology stack lives**: languages, frameworks, libraries, and the rationale for each, alongside recurring patterns (error handling, logging, versioning conventions) and development/deployment process conventions. State what was ruled out and why for each real technology choice, not just the winner.

### 8. Architectural Decisions
An **index** of the project's ADRs, one line each: number, title, status, link to `docs/adr/NNNN-slug.md`. The decisions themselves live in those files, written through the `domain-modeling` skill (format: [ADR-FORMAT.md](../../domain-modeling/ADR-FORMAT.md)), not in this document.

A decision earns an ADR only when it passes the three-condition test: hard to reverse, surprising without context, and the result of a real trade-off. A smaller decision goes in `decisions.md`. A structural choice's rationale can live inline in its own section (2 to 7) instead of being duplicated here.

**Origin:** still required for this section: what triggered the set of decisions indexed here.

### 9. Quality Requirements
Non-functional requirements / quality attributes that matter for this project: performance, scalability, reliability, security, observability, maintainability, stated as concrete scenarios or targets where possible ("must handle N requests/sec," "must degrade gracefully if X is unavailable"), not vague adjectives.

### 10. Risks & Technical Debt
Known problems, shortcuts taken deliberately, and risks worth naming now so they don't get rediscovered later as surprises. Distinct from Open Items (unresolved *decisions*). A risk can exist even after every decision is made.

### 11. Glossary
A pointer to the project's `GLOSSARY.md` (root by default, or the location recorded in the agent-guidance file), which holds the terms. Do not restate definitions here. Skip this section only if the project genuinely introduces no jargon.

## Recommendations
A staged rollout plan if applicable (what to build first, thresholds to proceed to the next stage).

## Non-Goals
Scope that is **permanently** excluded, not just deferred: state each item and why it's out of scope for good. Distinct from the Future/Deferred-Scope Reference document, which is for things that might genuinely be picked up later; don't let an item drift between the two without an explicit Changelog note explaining the reclassification.

## Not Yet Specified
In-scope questions that cannot yet be stated precisely, because they hang on decisions still open. The test is whether the question can be *stated* precisely now, not whether it can be *answered* now: stateable means an Open Item, not stateable yet means this section, and out of scope for good means Non-Goals (or the deferred-scope reference, when it might be picked up later). Items graduate to Open Items as the decisions they hang on resolve. Treated exactly like an Open Item for Mechanism 6: no concrete design is built around one.

## Open Items
Numbered list of anything genuinely unresolved. Never let this disappear into prose elsewhere in the doc. Anything listed here should be checked against every Details section: if a decision was made that implicitly depends on an open item, that dependency should be visible in both places (see Mechanism 6 in the guideline: don't architect around an open item).

## References
Numbered, matching inline [N] citations used in Details. Only for claims actually verified via search/fetch, not for the document's own internal reasoning.

## Changelog
| Version | Date | Change |
|---|---|---|
Entries explain *why* something changed (a corrected assumption, new information), not just *that* it changed. This is the reasoning trail, not a bare list of "updated X." If the Initial Scope Statement itself was superseded, that's a Changelog-worthy entry, not just an inline edit.
```
