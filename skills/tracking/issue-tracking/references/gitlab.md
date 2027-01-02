# GitLab

Commands use `glab`; `glab api` resolves `:id` to the current project. Tier facts checked against GitLab's documentation on 2026-10-04 ("Linked issues", "Tasks"); re-check if much later. Issues are referenced by `#<iid>`, the project-scoped number shown in the UI. The global `id` is a different value, and the link endpoints below take the IID.

## Check the tier first

`glab api metadata` shows `version` and `enterprise` (`false` means Community Edition, Free features only). State the tier in any rollout plan instead of assuming Premium.

| Capability | Free | Premium and Ultimate |
|---|---|---|
| `relates_to` issue links | yes | yes |
| `blocks` and `is_blocked_by` links | no | yes |
| Epics and parent hierarchy | no | yes (group-level) |
| Tasks (child work items of an issue) | yes | yes |
| Scoped-label exclusivity (`type::a` replacing `type::b`) | no, `::` labels are ordinary | yes |

## Labels and milestones

- List: `glab label list`, `glab api "projects/:id/milestones"`.
- Create deliberately: `glab label create --name "<name>" --color "#<hex>" --description "<text>"`, `glab milestone create --title "<title>" [--due-date YYYY-MM-DD]`.

## Create an issue

`glab issue create --title "<t>" --description-file <f> --label <l> --milestone "<m>" --yes`. Edit with `glab issue update --description-file <f>`.

- Findings waiting for triage: `glab issue list --label needs-triage --per-page 100`. Postponed ones: the same with `--label later`.
- Close as a duplicate: `glab issue note <n> -m "/duplicate #<kept-iid>"`. The quick action links and closes it. Check that it closed.

## Real links

- **Blocking, Premium and Ultimate:** there is no `glab issue link` subcommand. Run `glab api -X POST "projects/:id/issues/<blocked-iid>/links" -F target_project_id=<project-id> -F target_issue_iid=<blocker-iid> -f link_type=is_blocked_by`. `glab issue create --linked-issues <iid> --link-type is_blocked_by` works only when the blocker already exists. The link persists after the blocker closes, but the blocked indicator clears.
- **Blocking, Free:** use `link_type=relates_to` on the same endpoint and keep `**Blocked by:** #<n>` as the authoritative statement. Blocking status must be checked by hand. Say so in the plan.
- **Parent, Premium and Ultimate:** make the track an epic and add each issue to it, for progress rollup. `glab issue create --epic <id>` works at creation only (verify whether it wants the epic's IID or global ID). For an existing issue use the Work Items GraphQL `workItemUpdate` mutation with `hierarchyWidget: { parentId: "gid://gitlab/WorkItem/<id>" }` (verify the shape against the current reference; the REST Epic Issues API is deprecated since 17.0). Or keep a tracking issue with `relates_to` links.
- **Parent, Free:** a tracking issue with a `- [ ] #<n>` checklist plus `relates_to` links to each child. There is no rollup. A task issue that groups findings links to each of them the same way. Use tasks only for sub-steps that will not get their own merge request, never to recreate task-breakdown issues just to get a hierarchy.
- A `- [ ] #<n>` checklist does not auto-tick on GitLab. It is a manually ticked summary (open feature request gitlab-org/gitlab#21011; re-check).

## Closing

- Keywords: `Close(s/d)`, `Fix(es/ed)`, `Resolve(s/d)` and `Implement(s/ed)` followed by `#<iid>`, in the MR description or a commit.
- Gotcha: `Implements` closes issues. An MR description that echoes a task's `Implements:` field next to an issue reference can close that issue. Keep `Implements:` pointing at architecture sections, never at an issue number.
- Default branch: `glab api "projects/:id" | jq -r .default_branch`. Auto-close fires only on merge or push to it, and a maintainer can turn auto-close off (Settings, Repository, Branch defaults).
- After an MR merges into a non-default branch, run `glab issue close <n>` and `glab issue note <n> -m "Done in !<mr>"`. Closing patterns in commit messages also fire when those commits later reach the default branch, so a later `dev` to `main` merge can touch issues already closed. That is harmless, but is not the closing mechanism.

## Templates

Check first: `find .gitlab -type f`. Issue templates go in `.gitlab/issue_templates/*.md` and MR templates in `.gitlab/merge_request_templates/*.md`. Markdown only: GitLab has no YAML form equivalent. Templates must be on the default branch to appear, and `Default.md` auto-applies. Quick actions at the bottom of a template set labels and milestone on submit, GitLab's substitute for a form's default labels: `/label ~"phase:3"`, `/milestone %"Phase 3"`. The closing reminder is `Closes #<iid>`.

Write the [shared templates](../SKILL.md#templates) as `task.md`, `bug_report.md` and `feature_request.md` in the issue template folder, and `change-request.md` as `merge_request_templates/Default.md`. Add no YAML header. Put quick actions last, each on its own line and outside comments, and only for labels every issue of that type shares. A phase label or milestone needs an update at each new phase.
