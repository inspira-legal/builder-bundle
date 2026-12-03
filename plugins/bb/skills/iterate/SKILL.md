---
name: iterate
description: Improves something that already exists until a measurable bar is met. Use when there is a target and a bar (parity with an old API, a benchmark, a flaky test's pass rate, how a bot behaves, a prompt's output, a document against a rubric) and "keep improving" has no measure of done. It settles the bars in one decision sheet, picks the judge (parity, benchmark, test reruns, conversation or rubric), measures a baseline, then loops with a fresh judge each round until every bar is met, round 1 plus at most 2 scoped rounds, and reviews the diff with /bb:review. Reports the measured trend, the goals line and the verdict. Use when someone says "itera nisso", "melhora até passar", "até ter paridade", "até ficar mais rápido", "até o teste parar de falhar", "iterate on this", "until parity", "until it passes", "until it's faster", "keep improving until". Not for a new feature (use /bb:spec), a bug (use /bb:bug-fix), a screen (use /bb:brisar), or a diff to judge once (use /bb:review).
license: MIT
metadata:
  author: Athena Briana - github.com/athenabriana
  version: 1.0.1
---

# Iterate

`<plugin-root>` is `${CLAUDE_PLUGIN_ROOT}`: use that directory wherever this skill or a page it
reads writes `<plugin-root>`. Before the first step, run
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/sync_instructions.py"` once: it keeps
`~/.claude/BUILDER-BUNDLE.md` in step with this version, and when it prints `no-profile`,
offer `/bb:profile` once at the end (`<plugin-root>/references/bb-config.md`).

- **The goal:** an existing target that meets a measurable bar, proven by a check that can
  be trusted.
- **When it runs:** something exists and the work is improve, measure, repeat: "make the
  new API match the old one", "until the benchmark is under 200 ms", "until the test
  passes 100 times in a row", "until the bot stops doing X".
- **What it solves:** an open "keep improving" with no measure of done, and a bar met by
  bending the check instead of the target.
- **What it outputs:** the baseline and the measured trend per round, the `Goals:` line,
  the judge's last verdict, and the `/bb:review` verdict line when the work left a diff.

This skill is a door to the goal loop of `<plugin-root>/references/goal-loop.md`, the one
loop engine of bb. That page holds the rule: goals approved once, a fresh judge each round,
fixes in groups, round 1 then at most 2 scoped rounds, the loop folder, and when it stops.
This skill adds the target, the judge and the measurement. Other doors run the same engine
with their judge fixed: `/bb:brisar`'s Deliver phase with the design critic and the
accessibility auditor, and `/bb:review` with the code judge.

The check is fixed once the goals are approved: changing it is a goal change, and only the
person approves one. Pushing and opening a PR belong to `/bb:ship`. Claude Code's own
`/loop` command is a separate thing and has no part in this skill.

## Calibrate to the profile

The profile is in the session (`~/.claude/BUILDER-BUNDLE.md`); with no profile block, read
`~/.claude/bb.config.json` by `<plugin-root>/references/bb-config.md`, and with no file
either, run `/bb:profile` once. Each step reads the flag it needs:

- **`technical_vocabulary`** decides the words: false, and the judge kinds are named by
  what they check ("the same calls on the old and the new API", "how fast it answers"),
  never "harness", "p95" or "fixture" without a gloss.
- **`reads_code`** decides how a round's line reads: false, and each measured value comes
  with what it means for the user, beside the bar.
- **`technical_instructions`** decides how the check's command is shown in the sheet and
  the report: one line when true, numbered steps with where to run each and what success
  prints when false.

## Steps

1. **Confirm the target.** Name what is being improved and where it lives: a service, an
   endpoint set, a test, a prompt, a bot, a document. When the request points at two
   candidates, ask which one through `AskUserQuestion`. A screen goes to `/bb:brisar`, a
   target that does not exist yet goes to `/bb:spec`, and a bug with a symptom goes to
   `/bb:bug-fix`: say so in one line and offer it. Read the loop folder first (`goal-loop.md`,
   "The loop folder, and resuming after a restart"): a `state.json` there means a restart,
   so resume it and never start round 1 over.
2. **Settle the goals and the bar.** Take the goals by `goal-loop.md`, "Where the goals come
   from". With no source, propose them: each goal a WHEN/THEN line whose check is the
   measurement ("WHEN the 142 recorded calls replay on both APIs THEN every response
   matches after normalization, or its difference is approved"). Ask once, in one decision
   sheet (`<plugin-root>/references/decision-sheet.md`), with the goals beside the judge
   kind (step 3, the recommended one first), the round cap (`goal-loop.md`, "The round
   cap"), the check's command with the baseline's numbers, and the endpoint (local commits,
   or handed to `/bb:ship` at the end). After the sheet the run goes to the end and asks
   again only on a real blocker.
3. **Choose the judge.** Read `references/judges.md`: the judge kinds, what every
   trustworthy check shares, and how to build the check first. Then read the page of the
   kind that fits: `references/judge-parity.md`, `judge-benchmark.md`, `judge-tests.md`,
   `judge-conversation.md` or `judge-rubric.md`. Build the check before the first change
   and run it once as the **baseline**, into `rounds/r0/`. A check that cannot run on the
   baseline is fixed before anything else.
4. **Run the loop.** Read `references/round.md` before round 1: how a measured round runs
   on the goal loop. Each round improves the target, measures it, sends a fresh
   `bb:bb-iterate-judge`, decides every finding and shows the measured trend. The loop stops
   only by `goal-loop.md`, "When the loop stops".
5. **Review the diff, then report.** When the run left a diff, run `/bb:review` on it in its
   default loop, deep when the change touches code that reads, stores, sends or checks a
   secret or a permission, or handles money: a bar met is not a review. Then report by
   `goal-loop.md`, "The report", with what `references/round.md`, "The report", adds. The
   report comes with a visual of the trend, by `<plugin-root>/references/show-for-review.md`.
6. **Gate.** In a front (a session `/bb:orchestrate` opened), the gate goes through
   `<plugin-root>/references/front-contract.md`. Otherwise one question by
   `<plugin-root>/references/handoff-gate.md`, with the first options that apply:
   1. the cap or the usage window stopped the loop with goals open → **"Run more rounds"**
      (resumes from `state.json`)
   2. commits on a branch → **"Ship it: I run /bb:ship"**
   3. always last → **"Stop here"** (what stays: the commits, the check and the report; how
      to resume: `/bb:iterate`)

## Edge cases

| WHEN                                                | THEN                                                                                   |
| --------------------------------------------------- | -------------------------------------------------------------------------------------- |
| the target has no measurable bar at all             | offer a rubric (`references/judge-rubric.md`), or send it to `/bb:review`              |
| a check needs something this session cannot reach   | that goal is deferred with its ground at approval, by `goal-loop.md`                   |
| the change seems to need a different check mid loop | a real blocker: ask the person, with the evidence and "Keep the check" as the pick     |
| a fix makes a measured bar worse                    | revert it before the next round, unless it closes a goal the person ranked higher      |
| the inputs hold secrets or personal data            | scrub them before they reach the loop folder; credentials come from the environment    |
| no `Agent` tool can dispatch `bb:bb-iterate-judge`  | run the fallback `references/round.md` names, and say so in one line and in the report |

## Bundled resources

- `references/judges.md`: the judge kinds, the trustworthy check, building it first.
- `references/round.md`: a measured round on the goal loop, and what the report adds.
- `references/judge-parity.md`, `judge-benchmark.md`, `judge-tests.md`,
  `judge-conversation.md`, `judge-rubric.md`: one judge kind each.
- `<plugin-root>/agents/bb-iterate-judge.md`: the judge of a measured round.
- `<plugin-root>/references/goal-loop.md`: the loop engine every door runs.
