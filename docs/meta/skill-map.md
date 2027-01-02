# skill-map

## What it does

Shows every skill in the plugin, grouped by bucket, with when to reach for each and whether the agent can fire it on its own. It ends with the typical flows (planning, building, writing docs). It only points at skills. It never runs one.

## When to reach for it

- You forgot which skill does what.
- You want to know which skill comes next in a flow, for example after `blueprint`.

Type `/agent-skills:skill-map`. The agent never loads it on its own, so it costs no context.

## Example prompts

> /agent-skills:skill-map

> /agent-skills:skill-map I have a confirmed spec. Which skill comes next?

## Common questions

**Why can it not run the skills it lists?** It is a map, not a dispatcher. Model-invoked skills fire on their own when a request matches; type any skill's name to call it directly.

**Can it go out of date?** The repo's checks fail when a skill in `plugin.json` has no row in the map.

## It's working if

- Every shipped skill appears once, with a working link.
- It appears only when you type `/agent-skills:skill-map`.
