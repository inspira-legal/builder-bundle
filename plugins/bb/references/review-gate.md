# The review gate: the ready to merge seal

A PR is called ready to merge only after its review loop ran on the latest head. Green CI
says the checks pass. It does not say anyone read the change. This page states the gate:
what has to be true before a bb skill calls a PR ready, who runs the loop, the depth it runs
at, and what the verdict carries.

bb never merges on its own. The verdict is a seal the person checks before they merge: it
says which commit the loop read, how it closed and which goals it reached. The one merge bb
runs is `/bb:orchestrate`'s, on the person's explicit authorization in its conversation,
and it checks this gate first (`<plugin-root>/skills/orchestrate/references/landing.md`).

## What the gate asks

A PR is called ready to merge, in a report or a handoff, only when all of these hold:

1. **CI is green** on the head commit.
2. **The `/bb:review` loop ran on the latest head**
   (`<plugin-root>/skills/review/references/loop.md`), and its verdict line sits in the PR
   description.
3. **The verdict still covers that head**: `python3 <plugin-root>/scripts/patch_id.py --pr
   <n>` prints `unchanged: true`. A merge of the base since the loop leaves it covered. Any
   new commit of the branch's own (a CI fix, a thread fix, a conflict resolution) does not. A commit that only touches `.bb/` (a spec's `status` flip)
   leaves it covered, since the loop never reads that folder.
4. **The judge closed the loop** with verdict `clean` or `disputed`, every goal achieved or
   deferred with its ground (`<plugin-root>/references/goal-loop.md`). A loop the round cap
   or the usage window stopped with verdict `open` is reported as not ready, with every
   open finding by its file, its line and one line of what it is, and every goal not
   achieved named with what is missing.
5. **On a PR that changes UI**, `/bb:brisar`'s Deliver loop ran on screenshots of the built
   screen (`<plugin-root>/skills/brisar/references/deliver-loop.md`), and its `Design:` line
   sits in the PR description under the verdict line.

A missing verdict, a stale one (`recorded: null` or `unchanged: false`), or a UI PR with no
`Design:` line fails the gate. The session that holds the branch runs the loop again on the
head; a session that does not hold it says the loop has to run there.

## Who runs the loop

The session that holds the branch runs it, after CI is green and before it reports done:

- **`/bb:review`** on the current branch runs it by default.
- **`/bb:spec build`** runs it on the branch before its ship when review is in its scope, and
  the ship writes the verdict line into the PR description it opens.
- **`/bb:ship`** on the PR path runs it once CI is green, when no verdict covers the head
  (`<plugin-root>/skills/ship/references/ship-pr.md`).
- **A front** of `/bb:orchestrate` runs it on its own PR and reports the verdict line to the
  orchestrator, which checks it with `patch_id.py` before it tells the person a PR is ready.

## Pick the depth

Run the loop deep, with `/bb:review deep`, when the diff changes code that reads, stores,
sends or checks a secret or a permission (a token, a key, a password, an auth check, a
permission rule), or code that handles money. Living in a repository that has tokens, or
being a server, is not enough on its own. Run it at standard depth otherwise; the person
can ask for deep at any time. Say the depth and its reason in one line before the loop
starts: "Depth: deep, the change reads the auth token from `.env`.", "Depth: standard, the
change adds a log line to a server that has tokens." or "Depth: standard, docs only."

## What the verdict carries

Two lines carry the verdict, each in its own place.

**The PR description holds the verdict line** the loop writes:

```
Review loop: 2 rounds, cap 2, verdict clean, patch-id <patch-id>, goals 4 of 4 achieved.
```

It is the only line `patch_id.py` reads, so its form stays exactly this: the rounds, the
cap, the verdict, the patch-id, then the goal status to the end of the line. An `open` or
`disputed` verdict lists each open finding or disputed refusal on the lines below it.

**The report that calls the PR ready holds the `Review:` line**, which never goes in the PR
description:

```
Review: 2 rounds, cap 2, verdict clean, goals 4 of 4 achieved, depth standard, 6 fixed, 2 refused, head 4f2a9c1, patch-id <patch-id>.
```

- **Rounds**: how many the loop ran, and what stopped it when it stopped short.
- **Cap**: `cap 2` by default, `cap <n>` for the person's own, `cap none` for no limit.
- **Verdict**: `clean`, `disputed` or `open`, and each open or disputed finding by file and
  line.
- **Goals**: how many are achieved, and each one open or deferred by its number, as in
  `goals 3 of 4 achieved, G2 open (no test pins the empty case)`.
- **Depth**: `standard` or `deep`.
- **Fixed and refused**: the counts, and the ground for each refusal.
- **Head**: the short sha the last round read, after its fixes were pushed.
- **Patch-id**: from `patch_id.py`, the value a later check compares.

On a UI PR the report adds the `Design:` line with the Deliver loop's last verdicts, and the
PR description carries the same line under the verdict line. Its one form is the critic's
last verdict word, pleased or not, the goal count, the WCAG AA result and what is left:

```
Design: ship, pleased, goals 5 of 5 achieved, WCAG AA pass, nothing open.
```

Neither line names a reviewer, a model or a harness: that is how the repo's rule against AI
attribution holds.

## The handoff

The handoff states the verdict in plain words with the commit it covers: "CI is green on
4f2a9c1, and the review loop closed clean in 2 rounds on that commit with all 4 goals
achieved. Ready for your merge." An `open` or `disputed` verdict names each finding left,
by file and line, and an open goal by its number and what is missing. The merge stays with
the person, under the repository's own rules.
