# AGENTS.md

Source repo for the `agent-skills` Claude Code plugin. `CLAUDE.md` is a one-line `@AGENTS.md` import, not a symlink, so every agent reads this one file with no OS-specific setup.

## Layout

- `skills/<bucket>/<skill>/`: one folder per skill. Buckets: `engineering` (daily code work), `productivity` (daily non-code workflow), `tracking` (issue and PR lifecycle), `meta` (about the plugin itself).
- `.claude-plugin/plugin.json`: ships exactly the skills listed in its `skills` array.
- `.claude-plugin/marketplace.json`: this repo's own marketplace.
- `vendor.json`: skills copied from mattpocock/skills, with the upstream commit and whether each copy is patched.
- `scripts/sync_upstream.py` and `.github/workflows/sync-upstream.yml`: weekly sync of copied skills from upstream into one `sync/upstream` PR. Patched skills get a three-way merge; conflicts keep their markers for review. The PR lists new links, commands, hidden characters and non-Markdown files under "Check by hand", and a symlink in a copied skill stops the sync. Read the whole diff anyway: the list is not a malware scan. Try it locally with `--dry-run`.
- `LICENSES/`: third-party license notices. Keep `mattpocock-skills.MIT` while any copied skill or borrowed text remains.
- `skills/meta/skill-map/`: user-invoked router listing every shipped skill. `scripts/check.py` fails when a shipped skill has no row in it.
- `docs/<bucket>/<skill>.md`: human-facing page for each own skill. It includes an "Example prompts" section. Copied skills link to Matt's published pages from `README.md` instead.
- `docs/walkthroughs.md`: flows that cross several skills, with what to type at each step.

## Where new information belongs

1. Install or usage commands: `README.md`.
2. How an agent works in this repo: this file.
3. What a skill does, for a human reader: its page under `docs/`.
4. How several skills work together, for a human reader: `docs/walkthroughs.md`.
5. What changed in each release: `CHANGELOG.md`.

## Skills

- Every shipped skill has an entry in `plugin.json` and in `README.md`, with the skill name linked to its `SKILL.md`.
- Every `SKILL.md` is user-invoked (`disable-model-invocation: true`, plus `policy.allow_implicit_invocation: false` in `agents/openai.yaml` where that file exists) or model-invoked.
- When you add, rename, remove, or change the behaviour of a skill, update its `README.md` entry, its `plugin.json` entry, its docs page, and the `skill-map` router.
- The routing test (which planning route a piece of work takes) lives only in `skills/engineering/blueprint/references/routing.md`. The findings rules live only in `skills/tracking/issue-tracking/references/findings.md`. Link to them from other skills, never restate them. `build-loops.md` is the exception: it is copied into other projects, so it names the skill instead of linking.
- Cross-references inside a skill use relative markdown links, from the file they are written in.
- Edit a copied skill only as a deliberate patch: keep the change small, so the upstream sync can merge it, and set `"patched": true` in `vendor.json` in the same commit.

## Prose

No em-dashes in any prose: skills, docs, `README.md`, comments. Rewrite the sentence with a comma, colon, period, or parentheses. Never swap the character blindly.

## Commits

- Conventional Commits with a scope: `type(scope): description`. Scope is the skill name, or `plugin`, `vendor`, `docs`, `ci`, `repo`.
- Group commits by intent. Docs-only changes get their own commit. Unrelated fixes get their own commit.
- Every commit where an agent wrote or edited the content ends with the trailer `Assisted-by: <agent>` (for example `Assisted-by: Claude Code`). Do not use `Co-Authored-By` for an agent, and never add `Signed-off-by` on an agent's behalf: the human is the author and is accountable. Write PR descriptions by hand, and end each with one line stating AI involvement when there was any, for example "AI assistance: built by Claude Code (claude-sonnet-5-5); reviewed by <model>; verified and merged by the maintainer." Name each tool and model that wrote or reviewed the change. Omit the line when no AI tool contributed. No session links and no "Generated with <tool>" footers, on commits or PRs.
- Bump the `plugin.json` version only for a real change. Fold changes from one working session into one bump.
- Work lands through pull requests. Branch off `main`, push the branch, open a PR, and merge with "Rebase and merge" so the intent-grouped commits stay as written. A ruleset on `main` blocks direct pushes, force pushes and deletion, and requires the `check` job to pass. The upstream sync workflow opens its own PRs.

## Releases

- `CHANGELOG.md` follows Keep a Changelog. Add each notable change for plugin users under `## [Unreleased]` in the same commit as the change. Use only Added, Changed, Deprecated, Removed, Fixed and Security, and omit empty ones. Write for people, never paste the commit log.
- At a version bump, rename `[Unreleased]` to `[x.y.z] - YYYY-MM-DD`, add a new empty `[Unreleased]`, update the link references, and bump `plugin.json` in the same commit. `plugin.json` is the only place the version lives.
- Before 1.0.0: a minor bump for a new skill or a breaking change to a skill (rename, removal, invocation, file layout), and a patch bump for a fix or a clarification. Go to 1.0.0 when skill names and invocation have settled and others rely on them.
- After the PR with a version bump merges, tag the bump commit on `main` with an annotated tag, `git tag -a vX.Y.Z -m "..."`, and push the tag. Tag after the merge, because a rebase merge gives the commits new SHAs. Never move a published tag: ship a new version instead.

## Commands

- `python3 -m unittest discover -s tests` after changing `scripts/sync_upstream.py`. The tests need no network, and CI runs them.
- `git config core.hooksPath .githooks` once per clone. The `pre-push` hook runs `scripts/check.py`. CI runs on pull requests and by hand.
- `claude plugin validate .` after touching either manifest. One warning is expected: root `CLAUDE.md` is not loaded as plugin context. Fix anything else.
