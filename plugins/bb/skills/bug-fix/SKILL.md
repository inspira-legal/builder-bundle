---
name: bug-fix
description: Takes a bug from a short report to a proven fix, with no spec. Finds the cause with evidence, or takes the one /bb:debug already proved, reproduces the failure, writes a focused test that fails because of the bug, makes the smallest fix that removes the cause and proves both halves, then runs the review loop and hands the branch to /bb:ship, sized by a risk route (lightweight, standard or intensive). Never merges. Use when someone says "corrige esse bug", "conserta isso", "isso está quebrado", "por que isso falha", "esse erro de novo", "fix this bug", "this is broken", "why does this fail", pastes an error or a stack trace and asks for a fix, or picks fix now after /bb:debug. Don't use it to investigate an error in a running environment without fixing it (use /bb:debug), for a new feature (use /bb:spec), for a fix that needs a design decision (use /bb:spec), or to keep a lesson after the fix (use /bb:learn).
license: MIT
metadata:
  author: Athena Briana - github.com/athenabriana
  version: 1.0.1
---

# Bug fix

`<plugin-root>` is `${CLAUDE_PLUGIN_ROOT}`: use that directory wherever this skill or a page it
reads writes `<plugin-root>`. Before the first step, run
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/sync_instructions.py"` once: it keeps
`~/.claude/BUILDER-BUNDLE.md` in step with this version, and when it prints `no-profile`,
offer `/bb:profile` once at the end (`<plugin-root>/references/bb-config.md`).

- **The goal:** a bug fixed with its cause found and its fix proven.
- **When it runs:** a short report (a pasted error, a stack trace, "this fails"), or a cause
  `/bb:debug` already proved.
- **What it solves:** a fix with no cause found and no proof, and a third blind attempt.
- **What it outputs:** the cause, a reproduction and a focused test that fail before the fix
  and pass after it, the smallest fix, the review verdict, and the endpoint reached, each in
  one line of the report.

This page is the router. The proof lives in `references/prove-the-fix.md`, and what to do when
a second fix fails the same gate lives in `references/attack-the-premise.md`. Both are written
to be read on their own: `/bb:ship`'s CI loop and `/bb:brisar` borrow them.

## Calibrate to the profile

Read `~/.claude/bb.config.json` by `<plugin-root>/references/bb-config.md`. With `reads_code`
false, the cause and the fix are told as what the user saw and what changes for them, and the
code diff is linked, never pasted. With `technical_vocabulary` false, say "a small test that
shows the bug" before "focused test" and "how risky the change is" before "route". With
`technical_instructions` false, a command the person runs comes as numbered steps.

In a front (`<plugin-root>/references/front-contract.md`), every question below goes to the
orchestrator.

## Steps

Copy the steps into the task list and tick each one only with the evidence it asks for.

1. **Read the ground.** Run `python3 <plugin-root>/scripts/preflight.py` (branch,
   `base_branch`, `pr`, `gh_authenticated`) and `python3 <plugin-root>/scripts/resolve_checks.py`
   (`commands`, `runnable`, `policy`) once. On the default branch or a protected one, create
   `fix/SLUG` before the first edit; on any other branch, stay on it.
2. **Settle the endpoint once**: a local commit, a pushed branch, or an open PR. A phrase in
   the request ("e abre a PR", "and ship it") is the answer; otherwise ask through the question
   tool with the open PR recommended. Say in one line which endpoint holds.
3. **Find the cause.** When `/bb:debug` handed over a proved cause, take its report as the
   cause, cite it, and go to step 4. Otherwise read the error, the code it names and
   `git log -p --follow -n 5 -- FILE`, and state one hypothesis in one line. Test competing
   hypotheses in parallel with one read only `Explore` agent each. A cause that only a running
   environment can show (production logs, a queue, a cloud resource) goes to `/bb:debug`: stop
   and say so. After three refuted hypotheses, stop, report each attempt, and fix nothing.
4. **Reproduce the failure** by `references/prove-the-fix.md`: the smallest script or test, kept
   in the session's scratch space, watched failing the way the report says. When it cannot be
   reproduced, stop and report what ran and the hypotheses still standing. A reproduction
   `/bb:debug` already wrote counts.
5. **Size the route** with `python3 <plugin-root>/scripts/route.py` from the five facts of the planned fix,
   and say the route and its reason in one line.
6. **Write the focused test** that fails because of the bug, held to "The focused test" in
   `references/prove-the-fix.md`, and commit it alone.
7. **Make the smallest fix** that removes the cause, and show both halves of the proof as
   `references/prove-the-fix.md` gives them for `runnable`. A refactor or a neighboring bug goes
   in the report as a follow-up. When a second fix fails the same gate as the first, read
   `references/attack-the-premise.md` before a third.
8. **Hand to `/bb:spec`** when the fix grows past a small change (several modules, a public
   contract, a design decision) or depends on a business rule nobody decided: edit nothing more,
   and pass on the cause, the rule and the reproduction.
9. **Run the review loop** on the branch by `<plugin-root>/skills/review/references/loop.md`,
   at the route's fronts and depth (below), with this run's goals. Its verdict line comes back
   to this run.
10. **Reach the endpoint.** A local commit ends here. A pushed branch or a PR goes through
    `/bb:ship`, handed the proof lines and the review verdict for the PR body. A commit after
    step 9 (a CI fix, a thread fix) leaves the verdict stale, and ship runs the review loop
    again on the head by `<plugin-root>/references/review-gate.md`. Nothing here merges.
11. **Report** the cause, the fix, the route, both halves of the proof, the `Goals:` line, the
    review verdict and the follow-ups, each in one line, then the gate.

## Route

| route       | what runs after the fix                                                              |
| ----------- | ------------------------------------------------------------------------------------ |
| lightweight | the review loop with the correctness front alone, standard depth                     |
| standard    | the review loop with every available front, standard depth                           |
| intensive   | a blast radius pass before the fix, then the review loop deep with the `edges` front |

The blast radius pass, before the fix, writes one line per caller of the changed code: does the
fix keep it correct. A caller the fix would break widens the fix, and step 8 decides. A fix that
reads, stores, sends or checks a secret or a permission, or handles money, runs the review loop
deep on any route, by `<plugin-root>/references/review-gate.md`.

## Goals

The goals are this skill's own, by `<plugin-root>/references/goal-loop.md`, and need no
question: **G1** the reproduction of step 4 fails before the fix and passes after it, **G2** the
focused test of step 6 fails before the fix and passes after it, and on the intensive route
**G3** every caller in the blast radius pass stays correct. Say them in one line after step 5.
An expected result the report leaves open joins them as a goal, asked once in a decision sheet
(`<plugin-root>/references/decision-sheet.md`). The review loop judges every goal each round.

## Endpoint

At a local commit the run ends with the fix committed and the red half shown locally, or the
report says it was not shown. A performance fix whose verdict is `no measurable difference` or
`inconclusive` is not proven, so it never goes on to the review loop or the ship.

## Gate

Per `<plugin-root>/references/handoff-gate.md`, one question after the report:

- **"Ship it (Recommended)"**, offered when the endpoint was a local commit: `/bb:ship` takes the
  branch with the proof lines and the verdict.
- **"Keep the lesson"**, offered when this bug repeats a mistake fixed before: `/bb:learn` keeps
  it at the strongest layer that holds it.
- **"Spec the follow-up"**, offered when the report names a follow-up bigger than a small change:
  `/bb:spec` with that follow-up as its input.
- **"Stop here"**: the fix stays committed on its branch; pick it up with `/bb:ship`.

With a PR endpoint, ship already ran and its report ends the run, so the gate offers only the
lesson, the follow-up and **Stop here**, and opens only when one of the first two applies.

## Edge cases

| WHEN                                              | THEN                                                                      |
| ------------------------------------------------- | ------------------------------------------------------------------------- |
| `/bb:debug` handed over a proved cause            | step 3 takes it, cited; the run starts at step 4                          |
| the cause needs a running environment to show     | `/bb:debug` investigates it; this run stops                               |
| three hypotheses refuted                          | stop, report each attempt, fix nothing                                    |
| the failure cannot be reproduced                  | stop, report what ran and the hypotheses still standing                   |
| a second fix fails the same gate                  | `references/attack-the-premise.md` before a third attempt                 |
| the fix grows past a small change                 | hand to `/bb:spec` with the cause, the rule and the reproduction          |
| `runnable` is false                               | the test commit lands alone first; CI shows red, then green               |
| the project has no test framework                 | the reproduction is the proof; the report says no focused test exists     |
| the review loop stops at its cap with a goal open | the report names the goal and what is missing; the fix is not called done |

## Bundled resources

### references/prove-the-fix.md

The proof a fix owes: the two halves, the order they are built in, the commits and trailers that
carry them, what makes a focused test count, how each half is shown, and a performance bug.

### references/attack-the-premise.md

What to do when a second fix fails the same gate as the first: write the premise both fixes
assumed, test it on its own, and decide the third attempt from the result.

### `<plugin-root>/scripts/route.py` (shared with `/bb:go`)

Picks lightweight, standard or intensive from five facts (blast radius, reversible, data or auth,
coverage, files). Prints one line, `<route>: <reason>`.
