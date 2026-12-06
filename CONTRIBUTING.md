# Contributing

Thanks for looking. This plugin is maintained by one person, so the process is small on purpose.

## Where each request goes

| You have | Go to |
| --- | --- |
| A bug in a skill | [Bug issue](https://github.com/dimzignas/agent-skills/issues/new?template=bug.yml) |
| A change to an existing skill, or a new skill idea | [Change issue](https://github.com/dimzignas/agent-skills/issues/new?template=change.yml) |
| A security problem | [SECURITY.md](SECURITY.md), not a public issue |
| A bug in a copied skill (see `vendor.json`) | Report it upstream to [mattpocock/skills](https://github.com/mattpocock/skills) unless this repo patched it |

## Pull requests

Open an issue first and wait for a reply. A pull request for a change nobody agreed to is likely to be closed, and that is not a judgement on the work.

If a pull request is agreed:

- Read [`AGENTS.md`](AGENTS.md). It holds the rules for this repo: layout, prose (no em-dashes), commits, and releases.
- Run `git config core.hooksPath .githooks` once, so `scripts/check.py` runs before each push.
- Use Conventional Commits with a scope, for example `fix(blueprint): ...`. One intent per commit.
- If an agent wrote or edited a commit, end the message with `Assisted-by: <agent>`. Do not add `Co-Authored-By` or `Signed-off-by` for an agent. You own what you submit. End the PR description with one line stating AI involvement when there was any, for example "AI assistance: built by Claude Code (claude-sonnet-5-5); verified by me." Name each tool and model that wrote or reviewed the change. Leave it out when no AI tool helped.
- Add a line under `## [Unreleased]` in `CHANGELOG.md` for any change a plugin user would notice. Do not bump the version, the maintainer does.
- Do not edit a copied skill, except as a small deliberate patch recorded in `vendor.json`. The weekly upstream sync overwrites other edits.
- The `check` job must pass. Merges are "Rebase and merge" only.

## Issues written with AI

Agents are welcome to help, but you post the issue, so you own it:

- **One problem per issue.**
- **Short.** If it does not fit on one screen, cut it.
- **Repro first.** The steps that show the problem come before any analysis.
- **No pasted specs.** No full proposals, plans, or rewritten `SKILL.md` files. Describe the problem, and the fix is for the maintainer to design.
- **Not your project's issues.** If your agent files tickets for your own project here, it has the wrong repo.

## Licence

By contributing you agree that your contribution is released under the [MIT licence](LICENSE) of this repo.
