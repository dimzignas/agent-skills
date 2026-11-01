# agent-skills

Agent skills for gated architecture planning, task breakdown and issue tracking, plus a curated set of skills from [mattpocock/skills](https://github.com/mattpocock/skills).

> Work in progress.

Development is assisted by AI coding agents (currently Claude, through Claude Code), working under the rules in [`AGENTS.md`](AGENTS.md). The maintainer reviews and confirms every change before it lands.

## Install (Claude Code)

```bash
claude plugin marketplace add dimzignas/agent-skills
claude plugin install agent-skills@dimzignas
```

Private repository: the machine needs git access to it (SSH key or a stored HTTPS credential).

## Skills

Type `/skill-map` in Claude Code to see what each skill is for and when to reach for it.


| Skill | Source |
|---|---|
| [blueprint](skills/engineering/blueprint/SKILL.md) | own |
| [tasks](skills/engineering/tasks/SKILL.md) | own |
| [agent-guidance](skills/engineering/agent-guidance/SKILL.md) | own |
| [phase-closeout](skills/engineering/phase-closeout/SKILL.md) | own |
| [issue-tracking](skills/tracking/issue-tracking/SKILL.md) | own |
| [writemd](skills/productivity/writemd/SKILL.md) | own |
| [skill-map](skills/meta/skill-map/SKILL.md) | own |
| [codebase-design](skills/engineering/codebase-design/SKILL.md) | mattpocock/skills |
| [domain-modeling](skills/engineering/domain-modeling/SKILL.md) | mattpocock/skills |
| [research](skills/engineering/research/SKILL.md) | mattpocock/skills |
| [tdd](skills/engineering/tdd/SKILL.md) | mattpocock/skills |
| [pr](skills/engineering/pr/SKILL.md) | mattpocock/skills |
| [grilling](skills/productivity/grilling/SKILL.md) | mattpocock/skills |
| [writing-for-agents](skills/productivity/writing-for-agents/SKILL.md) | mattpocock/skills |

## Author

Maintained by [dimzignas](https://github.com/dimzignas).

## Credits

Copied skills come from [mattpocock/skills](https://github.com/mattpocock/skills) by Matt Pocock, MIT licensed. See [LICENSES/mattpocock-skills.MIT](LICENSES/mattpocock-skills.MIT) and [vendor.json](vendor.json).

Thanks to Matt Pocock for the skills and ideas this plugin builds on: the frontier-round questioning, living glossary, ADR test, vertical slices and agent-environment retrospective are adapted from his work (see `blueprint`'s sources). Thanks also to Dex Horthy (HumanLayer), whose show-me skill is the basis of `pr`.
