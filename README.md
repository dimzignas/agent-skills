# agent-skills

Agent skills for gated architecture planning, task breakdown and issue tracking, plus a curated set of skills from [mattpocock/skills](https://github.com/mattpocock/skills).

> Pre-1.0: skill behaviour may change between versions.

Development is assisted by AI coding agents (currently Claude, through Claude Code), working under the rules in [`AGENTS.md`](AGENTS.md). Commits written with an agent carry an `Assisted-by:` trailer. The maintainer reviews every change before it lands, including the weekly upstream sync pull requests.

## Install (Claude Code)

```bash
claude plugin marketplace add dimzignas/agent-skills
claude plugin install agent-skills@dimzignas
```

### Update

The plugin does not update on its own. Pull the latest version, then restart Claude Code:

```bash
claude plugin marketplace update dimzignas
claude plugin update agent-skills@dimzignas
```

A skill change ships with a `plugin.json` version bump, so the update sees a new version.

## Skills

Type `/agent-skills:skill-map` in Claude Code to see what each skill is for and when to reach for it. [Walkthroughs](docs/walkthroughs.md) show what to type from idea to issues, for one feature or a whole project, and what to do with findings along the way.

| Skill | Docs | Source |
|---|---|---|
| [blueprint](skills/engineering/blueprint/SKILL.md) | [docs](docs/engineering/blueprint.md) | own |
| [tasks](skills/engineering/tasks/SKILL.md) | [docs](docs/engineering/tasks.md) | own |
| [agent-guidance](skills/engineering/agent-guidance/SKILL.md) | [docs](docs/engineering/agent-guidance.md) | own |
| [phase-closeout](skills/engineering/phase-closeout/SKILL.md) | [docs](docs/engineering/phase-closeout.md) | own |
| [build-loop-setup](skills/engineering/build-loop-setup/SKILL.md) | [docs](docs/engineering/build-loop-setup.md) | own |
| [issue-tracking](skills/tracking/issue-tracking/SKILL.md) | [docs](docs/tracking/issue-tracking.md) | own |
| [writemd](skills/productivity/writemd/SKILL.md) | [docs](docs/productivity/writemd.md) | own |
| [skill-map](skills/meta/skill-map/SKILL.md) | [docs](docs/meta/skill-map.md) | own |
| [codebase-design](skills/engineering/codebase-design/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-codebase-design) | mattpocock/skills |
| [domain-modeling](skills/engineering/domain-modeling/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-domain-modeling) | mattpocock/skills |
| [research](skills/engineering/research/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-research) | mattpocock/skills |
| [tdd](skills/engineering/tdd/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-tdd) | mattpocock/skills, patched |
| [pr](skills/engineering/pr/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-pr) | mattpocock/skills, patched |
| [grill-with-docs](skills/engineering/grill-with-docs/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-grill-with-docs) | mattpocock/skills, patched |
| [to-spec](skills/engineering/to-spec/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-to-spec) | mattpocock/skills, patched |
| [grilling](skills/productivity/grilling/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-grilling) | mattpocock/skills |
| [grill-me](skills/productivity/grill-me/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-grill-me) | mattpocock/skills |
| [writing-for-agents](skills/productivity/writing-for-agents/SKILL.md) | [aihero.dev](https://www.aihero.dev/skills-writing-for-agents) | mattpocock/skills |

Patched copies differ from upstream by a few lines, visible in the skill itself: `tdd` lists requirements before agreeing seams, `pr` fits the repo's own PR template, `grill-with-docs` ends by recommending the next step, and `to-spec` checks that a spec is the right route, lists open questions, and waits for your OK before it saves to a file or an issue. `vendor.json` records which copies are patched.

## Contributing

Open an issue first. See [CONTRIBUTING.md](CONTRIBUTING.md) for where each request goes, and [SECURITY.md](SECURITY.md) for security problems.

## License

MIT. See [LICENSE](LICENSE). Copied skills keep their own notice, see Credits.

## Author

Maintained by [dimzignas](https://github.com/dimzignas).

## Credits

Copied skills come from [mattpocock/skills](https://github.com/mattpocock/skills) by Matt Pocock, MIT licensed. See [LICENSES/mattpocock-skills.MIT](LICENSES/mattpocock-skills.MIT) and [vendor.json](vendor.json).

Thanks to Matt Pocock for the skills and ideas this plugin builds on: the frontier-round questioning, living glossary, ADR test, vertical slices and agent-environment retrospective are adapted from his work (see `blueprint`'s sources). Thanks also to Dex Horthy (HumanLayer), whose [show-me](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md) skill (MIT, Copyright (c) 2026 HumanLayer, see [LICENSES/humanlayer-show-me.MIT](LICENSES/humanlayer-show-me.MIT)) is the basis of the `pr` Summary visuals.
