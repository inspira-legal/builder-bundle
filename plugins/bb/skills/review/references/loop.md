# The review loop: goals, a fresh judge, scoped rounds, the verdict

A review of the current branch runs as a loop by default. It is the goal loop of
`<plugin-root>/references/goal-loop.md` specialized for a diff: the goals are the change's,
the judge is `bb-review-judge`, and the loop ends on the first round that leaves every goal
achieved or deferred and the judge pleased, within round 1 and at most 2 scoped rounds. The
main context is the **owner**: it holds the code and decides every verified finding, fixing
it or refusing it with a ground. This file is the contract; `SKILL.md` routes here, and
`<plugin-root>/references/review-gate.md` says what the verdict has to cover before anyone
calls the PR ready.

## When the loop runs

The loop is the default for a review of the current branch (`SKILL.md`, step 1,
"Otherwise"). The manual flow, with the fronts question and item by item curation, runs
instead when:

- the person asked for it: `/bb:review manual`, "manual review", "let me pick";
- the mode is an external PR, a surface audit, or a direct front ask;
- the current branch is the repository's default branch. The loop commits its fixes, and
  those commits belong on a feature branch;
- the working tree has uncommitted changes. A fix commit would sweep in the person's own
  work, so say in one line why the manual flow runs.

## When `/bb:spec build` runs the loop

`/bb:spec build` with review in its scope runs this loop on the branch before its ship (its
step 11). The scope it settled at its step 2 is the authorization, so the run is the loop
below with these differences, all because the ship comes next:

- **The goals come from the spec** the run builds, with no approval asked.
- **Round 1 leaves out `threads` and `ci`**: the ship answers the threads and follows CI.
- **After the last round nothing goes out**: no push, no thread replies, no CI read. The
  commits stay on the branch for the ship.
- **No gate**: the report goes back to the build, which ships next. The verdict line goes
  into the PR description the ship opens, by "The verdict line" below, with the patch-id
  measured on the head the last round read.

## When `/bb:ship` runs the loop

`/bb:ship` runs this loop on the PR path when no verdict covers the head (its "The review
gate"). The ship already holds the PR, its threads and its CI, so the run is the loop below
with these differences:

- **The goals** come from the spec, the PR description or the earlier verdict line's goals,
  in that order, with no approval asked when one of them holds them.
- **Round 1 leaves out `threads` and `ci`**: the ship answers the threads.
- **After the last round** the loop pushes once and writes the verdict line, and stops
  there. The ship follows CI on the pushed head; the loop does not watch it too.
- **No gate**: the report goes back to the ship, which resumes its watch.

A red check after that is the ship's to fix. Its fix is a commit of the branch's own, so the
ship's next review gate finds the verdict stale and runs this loop again on the fix: a new
loop whose round 1 is that small delta, with its own cap.

## The goals

Before round 1, settle the goals and the cap by `goal-loop.md`, "Where the goals come from"
and "The round cap":

1. **The spec's `## Behavior`** (`.bb/<slug>/spec.md`, the probe's `branch_spec`): the happy
   path and each `WHEN … THEN …` row are goals, already approved.
2. **The PR description or the linked issue**, when there is no spec.
3. **Otherwise, propose them once**: read the request, the conversation, the intent block
   and the diff, and propose each goal as a WHEN/THEN line with its check (a test, a
   command and its output, a cited line), in one decision sheet with the cap
   (`<plugin-root>/references/decision-sheet.md`), "Approve these goals" and "2 rounds
   (default)" first.

The review gate is a standing goal: CI green on the head, by the end of the loop. Say the
goals, the cap and the depth (`review-gate.md`, "Pick the depth") in one line before round 1.

## Round 1: the complete pass

1. **Every available front runs**, unless the caller names the fronts (a route of
   `/bb:bug-fix` that runs `correctness` alone). The step 2 question is not asked: the
   probe's available fronts are the scope, `threads` and `ci` included when the probe finds
   them. `edges` joins on a deep run.
2. **The finders fan out** as `references/fronts.md` describes.
3. **The owner runs each goal's check** that the judge cannot run (a test, a command) and
   keeps the output in `rounds/r1/` of the loop folder.
4. **A fresh `bb-review-judge` judges the candidates and the goals**
   (`subagent_type: "bb:bb-review-judge"`, on Sonnet; `model: "opus"` on a deep run). It
   takes the verifier's seat in `references/verify.md` §2, with the same verdicts and the
   `Recorded gaps` block the `contract` finder returned, so a gap already left for later
   comes back `KNOWN` in round 1 and asks for no round. It also returns each goal and
   `pleased`. §4 ranks and caps what comes back.
5. **The owner decides each verified item** (below), closes each goal not achieved, and
   commits.

## Scoped rounds

Each round after round 1 is scoped, by `goal-loop.md`, "Round 1, then scoped rounds". A
fresh judge gets, in one call:

- the diff from the head the previous round started at to `HEAD` (the owner's fixes);
- every finding still open, with its number, level and location, and every refusal with
  its ground;
- every goal with its last result: the reruns of this round with their grounds, the rest
  carried with the round and head they were measured on;
- the round's number, the cap, and the cost line.

It returns each open finding `closed` or `open`, each refusal `accepted` or `contested`,
each goal, `pleased`, and new findings on the lines the delta changed and on their callers
and callees. A new finding farther out is not this round's: it goes to the report as out of
the loop's reach.

## What the owner does with each item

- **Fix** it under `references/act-apply-fixes.md`, in groups by cause (`goal-loop.md`,
  "Fix in groups, refuse with a ground"), each fix committed with `Review round N.` in its
  body.
- **Refuse** it with a ground the judge can check: the finding is wrong (quote the line that
  proves it), it contradicts an approved goal or the request, it asks for work outside
  the branch's change, or the gap is already recorded for later. A wrong finding fixed is
  a regression shipped.
- **A recorded gap** is one the spec's `## Out of scope` or `## Open`, discovery's
  `## Cuts` or `.bb/<slug>/backlog.md` names. Round 1 already gives those `KNOWN`; this
  ground catches one that reached the owner anyway, a new finding of a scoped round or one
  the round 1 judge missed. The ground quotes that line with its file, and the judge
  contests it when the line names a different gap or the finding breaks the happy path
  (`front-contract.md`, "Gaps already recorded"). An accepted one goes to the report as
  known, with its record, and is never asked for again.
- **A contested refusal**: fix it, or keep it. A kept one is **disputed** in the report and
  opens no extra round.

PLAUSIBLE items are decided like CONFIRMED ones, and Sugestões in the same round.

## When the loop stops

- **Every goal is achieved or deferred and the judge is pleased**, in the same round.
  Verdict `clean`, or `disputed` when a refusal stayed contested. A round 1 with no verified
  finding and every goal achieved ends there.
- **The cap is reached** with a goal or a Bloqueante still open. Verdict `open`. What the
  last judge returned is not fixed, so the verdict covers the head that was judged.
- **The session's usage runs low**: stop at a clean step and say where the loop stands.

## After the last round

A run `/bb:spec build` started skips this section.

1. **Push once**, when an open PR exists, to the PR branch. With no PR the commits stay
   local and the gate offers `/bb:ship`.
2. **Thread replies** from round 1's `threads` items go out after the push, with the sha
   (`references/front-threads.md`).
3. **Follow CI to the end** on the pushed head (`references/front-ci.md`), in the
   background, by `<plugin-root>/references/scheduling-decision.md`. A red check is fixed, and
   that fix is a new commit of the branch's own: it runs one more scoped round when the cap
   allows. When the cap is spent, the verdict is `open`, the CI fix is listed under it as
   not judged with its sha, and the patch-id is measured on the pushed head, so the next
   check reads the verdict as covering that head and reports it not ready instead of
   starting another loop.
4. **Write the verdict line** into the PR description (below).

## The verdict line

Measure the patch-id on the head the last round read, after its fixes were pushed:
`python3 <plugin-root>/scripts/patch_id.py`, which prints `patch_id`. Write one line, in
exactly this form, at the end of the PR description:

```
Review loop: 2 rounds, cap 2, verdict clean, patch-id <patch_id>, goals 4 of 4 achieved.
```

The goal status names each goal open or deferred after the count, as in `goals 3 of 4
achieved, G4 deferred (needs production data)`. An `open` or `disputed` verdict lists, on
the lines below, each open Bloqueante and each disputed refusal by number, `file:line` and
claim, and an `open` one says the PR is not ready to merge until they are settled. On a UI
PR the `Design:` line goes right under it (`review-gate.md`).

Replace an earlier verdict line rather than stacking a second one, through the body file:

```
gh pr view --json body --jq .body > <loop folder>/body.md
# edit body.md: drop the old "Review loop:" line, its list and the "Design:" line under it,
# then append the new verdict line, its list, and the current "Design:" line on a UI PR
gh pr edit --body-file <loop folder>/body.md
```

With no PR yet, keep the line in the loop folder; `/bb:ship` writes it into the body it
opens.

## The record

**In the session report**, a `Loop` block before the items, then the `Review:` line
`review-gate.md` defines:

```
Loop: 2 rounds, cap 2, verdict clean, goals 4 of 4 achieved
| round | kind   | checks ran / carried | fixed | refused | open (Bloqueante, Sugestão) |
| ----- | ------ | -------------------- | ----- | ------- | --------------------------- |
| 1     | whole  | 6 / 0                | 6     | 2       | 2, 3                        |
| 2     | scoped | 2 / 4                | 2     | 0       | 0, 0                        |
```

Then the fix groups, the refusals one line each with the ground (disputed ones marked), and
the trend.

**Outward**, in commit bodies and anything posted to the PR, only the round, the verdict
and the goals appear. A judge, model or harness name stays out of everything outward.

## Without an Agent tool

The loop still runs, in the main context, with a self-check in the judge's seat. The report
says this was a loop without an independent judge, and the verdict line is not written,
since the gate needs a judge that did not build the work.
