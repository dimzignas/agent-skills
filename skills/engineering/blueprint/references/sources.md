# External standards

Provenance for the adaptations in this skill. Not needed at runtime. Read it when questioning or revising one of these choices.

The architecture doc's Details structure is adapted from established practice, so the reasoning stays traceable:

- **arc42**: source of the 11 named Details sections (Context & Scope through Glossary). Numbering is kept, but sections 8 and 11 are pointers to `docs/adr/` and `GLOSSARY.md`. Free, open-source and technology-agnostic, created in 2005 by Gernot Starke and Peter Hruschka. [arc42 Template Overview](https://arc42.org/overview/)
- **Architecture Decision Records, Nygard format**: origin of the ADR practice. Earlier guideline versions used its Status, Context, Decision, Consequences structure inline. Section 8 now indexes ADR files in the `domain-modeling` format (see the table below). [adr.github.io](https://adr.github.io/), [original 2011 post, Cognitect](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **Google-style design docs**: source of the Non-Goals section (permanently excluded scope, distinct from deferred scope). The convention spread industry-wide from Google's internal practice. Twitter's RFC templates are a documented example of the same lineage. [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/)
- **Anthropic's CLAUDE.md guidance**: source of the sizing and structure rules in the agent-guidance requirements (200-line ceiling, headers and bullets, specific and verifiable phrasing, critical rules near the top, CLAUDE.md as context and not enforcement). [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- **Community commit-convention practice**: source of the split and group criteria in the commit-conventions requirement. [awattar/claude-code-best-practices, COMMIT_CONVENTION.md](https://github.com/awattar/claude-code-best-practices/blob/main/.github/COMMIT_CONVENTION.md), [Conventional-commits skill for Claude Code (gist)](https://gist.github.com/rvanbaalen/50769263f3b96f58c27aed4d4e11dc54)
- **Scrum Guide**: fixed Sprint Goal and negotiable scope, Review and Retrospective, which became the Phase Goal and Stage 13. [The Scrum Guide](https://scrumguides.org/scrum-guide.html)
- **Shape Up (Basecamp)**: fixed appetite, variable scope and the circuit breaker, which became the Priority field and the Carry-over Gate. [Shape Up](https://basecamp.com/shapeup)
- **PMBOK lessons learned**: a register kept during the project and compiled at closeout, which became the Learnings log and the Phase Retrospective. PMI PMBOK Guide, cited by name (no stable free URL).

## mattpocock/skills

MIT licensed, pinned at commit `49dd158d1076134a641b33efb035946536778336`. License text: `LICENSES/mattpocock-skills.MIT`. Skills marked *called* ship in this plugin and are used, not duplicated. Skills marked *borrowed* are not shipped: the ideas are paraphrased, except where noted.

| Source | Used for | How |
|---|---|---|
| `skills/engineering/domain-modeling` | Living glossary, glossary and ADR formats, the three-condition ADR test | Called |
| `skills/productivity/grilling` | Frontier rounds in Stage 5 | Called |
| `skills/engineering/codebase-design` | Seam vocabulary and the deletion test; "one adapter is a hypothetical seam" | Called |
| `skills/engineering/research` | Stage 4 research | Called |
| `skills/engineering/to-tickets` | Vertical-slice rules in `tasks`: every layer, demoable alone, one fresh context window, prefactoring first, expand-contract for wide refactors | Borrowed |
| `skills/engineering/retro` | Agent Environment categories in the Phase Retrospective | Borrowed |
| `skills/engineering/to-spec` | "Test at the highest existing seam" | Borrowed |
| `skills/engineering/wayfinder` | The "Not yet specified" test (stateable versus answerable) behind the Not Yet Specified section | Borrowed |
| `skills/productivity/to-questionnaire` | Questionnaire structure for the business-process skeleton (purpose, recipient, how to answer, themed questions most-important-first, answer stubs, closing "Anything else?") | Borrowed, structure followed closely |

Discipline borrowed, not ceremony: no standups and no velocity tracking.

The first five were verified on 2026-08-28. The Scrum Guide, Shape Up and PMBOK entries were added on 2026-09-29. When one of the adapted sections is revised, check whether the source practice has moved before assuming this skill's adaptation is stale.
