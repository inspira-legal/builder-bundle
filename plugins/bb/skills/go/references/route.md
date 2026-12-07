# Route rules

Step 2 of `/bb:go` reads this page once the route is known, before the first edit.

## What each route runs around the matched skill

| Route       | What runs                                                                                                                                              |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| lightweight | a preservation check, the mechanical gate, the review loop with only the correctness front, then `/bb:ship`                                            |
| standard    | the goals, approved once; the mechanical gate; `/bb:review` in its default loop until every goal is achieved, then `/bb:ship`                          |
| intensive   | the goals, approved once; a blast radius pass over the callers; `/bb:review deep` with its `edges` front until every goal is achieved, then `/bb:ship` |

A skill with a loop of its own keeps it, and the route only decides what follows it:
`/bb:iterate` and `/bb:brisar`'s Deliver loop run until their bars hold, and the route sets
the review over the commits they leave. A skill that only reads (`/bb:debug`,
`/bb:research`) or only picks a layer (`/bb:learn`) has no route.

## The review gate on the open PR endpoint

On the open PR endpoint every route ends with the `/bb:review` loop on the PR's latest head,
once CI is green, before the handoff: a PR never goes up for merge without it
(`<plugin-root>/references/review-gate.md`, which also picks the depth).

## Goals on the standard and intensive routes

Every run on these routes opens with the goals and ends with the goal loop, by
`<plugin-root>/references/goal-loop.md`:

- **First**, before the first edit: goals that already exist stand (a spec's `## Behavior`, a
  brief's approved goals, `/bb:bug-fix`'s reproduction and focused test). Otherwise propose
  them as numbered WHEN/THEN lines, each with its check, in the opening decision sheet with
  "Approve these goals" recommended. A feature with no written behavior goes to `/bb:spec`
  first, which is where its goals come from.
- **Last**, before the endpoint: the skill's judge checks every goal each round, round 1 and
  at most 2 scoped rounds, until every goal is achieved and the judge is pleased, or the cap
  stops it. The close carries the `Goals:` line.

The lightweight route has no goals.

## Overrides

A matched skill's own route section wins where it differs. "Keep it light" or "be thorough"
from the person overrides the script. Say which route you are on and why, in one line.

## Mechanical gate

The cheap, objective checks come before any review front. The repo's pre-commit hooks run on
commit. The rest is the project's checks, which `<plugin-root>/scripts/resolve_checks.py`
names: run them locally when they are cheap and the repo's or the machine's `CLAUDE.md` allows
it, or push and let CI run them. Push only when the endpoint allows it, follow the run to the
end, and fix what it surfaces. An endpoint of a local commit with no local run leaves the
checks unrun; say so in the close.
