# The goal loop: goals, a fresh judge, fixes, and a round cap

Work that has to reach a result runs against goals the person approved before the judging
starts. A fresh judge checks every goal and the quality of the work, round after round, and
the owner fixes what it finds, until every goal is achieved and the judge is pleased, within
round 1 and at most 2 scoped rounds after it. This page is the one engine every bb loop
runs: what a goal is, how goals are approved, how a round runs, what a scoped round carries,
how the loop survives a restart, and when it stops.

Each loop fixes its own judge on top of this page:

| loop                       | the judge                                                                   | where it is specialized                                  |
| -------------------------- | --------------------------------------------------------------------------- | -------------------------------------------------------- |
| `/bb:review` on the branch | `bb-review-judge`                                                           | `<plugin-root>/skills/review/references/loop.md`         |
| `/bb:brisar` Deliver       | `bb-design-critic`, with `bb-a11y-auditor` beside it                        | `<plugin-root>/skills/brisar/references/deliver-loop.md` |
| `/bb:iterate`              | the judge kind picked for the target, `bb-iterate-judge` for a measured bar | `<plugin-root>/skills/iterate/references/round.md`       |
| `/bb:bug-fix`              | `bb-review-judge`, through the review loop on the fix                       | `<plugin-root>/skills/bug-fix/SKILL.md`                  |

A tiny mechanical change and a read only question skip the loop.

## What a goal is

A **goal** is one observable result the work must reach, written so a judge with no memory
of the run can check it. Each goal carries:

- **A number**, `G1`, `G2`, and so on, kept for the whole loop.
- **One WHEN/THEN line**, in the words of the product: `WHEN a visitor submits the form with
  an empty email THEN the field shows "Enter your email" and nothing is sent`.
- **Its check**: how a judge confirms it. A test (its name, or the one to write), a command
  and the output it must print, a screenshot of a named state, or a cited source (a
  `file:line`, a URL and its passage). A goal nobody can check is rewritten until somebody
  can, or dropped.

Goals are few and load bearing: one per point the work must answer, not one per line of
code. The standing goals of a kind of work are among them: WCAG AA on an interface, the
review gate on a pull request.

**A deferred goal** is one this run cannot check, with a ground the next judge can read: a
goal that only a build can show, checked on a mockup; a check that needs production data or
a service this session cannot reach. It is marked `deferred` with its ground when the goals
are approved, it holds nothing back, and the report carries it forward. A goal is never
deferred mid loop to make the loop end. When the loop finds a goal it cannot reach and that
was not deferred, that is a real blocker: ask that one question, with the evidence and
"Defer it" as the recommended pick, and keep working on every other goal until the answer
comes.

## Where the goals come from

Take the first source that has them, copy them as written, and number them:

1. **The spec**: `.bb/<slug>/spec.md`, when the work has one. Its `## Behavior` section is
   the acceptance contract (`<plugin-root>/skills/spec/references/spec-format.md`): the
   happy path is one goal, and each row of the `WHEN … THEN …` table is a goal of its own.
   The spec was approved at its own gate, so these goals need no second approval.
2. **The brief** of a front (`<plugin-root>/references/front-contract.md`): its goals or
   acceptance criteria, approved by the orchestrator's person.
3. **The PR description**: a `Goals` or `Acceptance criteria` section, or `WHEN … THEN …`
   lines.
4. **The issue or the Wave task** the PR body or the brief links: its acceptance criteria.

A goal from these sources with no check gets the test or command that would confirm it,
added by the owner and marked as added.

**When no source has goals, propose them once.** Read the request, the conversation and
the change, then propose what the work set out to do: each goal a WHEN/THEN line with its
check, the deferred ones with their grounds, and one line of what is out of scope. Ask once,
in a decision sheet (`<plugin-root>/references/decision-sheet.md`) with "Approve these goals"
as the recommended pick, beside every other open question of the run. The person can edit,
drop or add a goal in the same answer. After that the goals are fixed, and the loop asks
again only on a real blocker, such as a finding that a goal itself is wrong.

When nobody can answer (a run `/bb:spec build` started inside an authorized scope), the owner
takes its own proposal, writes it in the report, and lists it under "Decided on my own".

## The round cap

The cap counts scoped rounds, never round 1. It is one of:

- **2 scoped rounds**, the default: round 1 and at most 2 scoped rounds.
- **A number the person set**, higher or lower. A cap written in total rounds ("at most 3
  review rounds") counts round 1 among them, so it is that number less one in scoped rounds.
- **No limit**, when the person asked for it ("no limit", "sem limite", "until it's done"):
  scoped rounds run until every goal is achieved and the judge is pleased.

The same sheet that approves the goals asks the cap, unless the request already set one:
"2 rounds (default)" first, then "No limit", then a number the person types. Say the cap
that holds in one line before round 1, and hand it to the judge every round with the round's
number. The verdict line records it as `cap 2`, `cap <n>` or `cap none`.

## A round

Each round sends one **judge**: fresh, memoryless, and not the session that built the work,
as hard to please in the last round as in the first. Its prompt carries the work to judge,
the goals as approved with their checks, the deferred ones with their grounds, the open
findings and refusals from the last round, the round's kind and number, the cap, and the
round's cost line, and the plugin's directory, the path `<plugin-root>` stands for, so
the judge can open the pages its own prompt names. It never carries the builder's opinion, a self score or the history of
the build.

The owner runs each goal's check where the judge cannot (a test, a command) and hands over
the output; the judge reads the output, never the owner's word for it.

The judge returns, every round:

- **Each goal**: `achieved` with the evidence (the test that passed, the output, the
  screenshot, the quoted line), `not_achieved` with what is still missing, or `deferred`
  with the ground it was approved with.
- **Findings on quality**, each with its level, its location and its evidence.
- **`pleased`**: true only when it would send nothing back.

## Fix in groups, refuse with a ground

- **Close every goal** marked `not_achieved`, from what the judge says is missing.
- **Fix every finding**, from the most severe down. A finding that asks for evidence the
  judge did not get is closed by giving it.
- **Fix by cause.** Group the round's findings that share a cause (the same function, the
  same token, the same pattern across files) and fix each group in one change, at its cause.
  The round's line names the groups and the findings each one closes.
- **Refuse a finding only with a ground** the next judge can check: it contradicts an
  approved goal or the person's request, quoted, or it asks for work outside the scope. A
  refused finding goes to the next round with its ground.
- **End the round at a clean step**: the change committed and the loop folder written.

## Round 1, then scoped rounds

Round 1 judges everything: the whole change or target, every check run whole, every goal.
Each round after it is **scoped**: it measures again only what the round's change can have
moved, and carries the rest.

- **What a scoped round reruns**: the check of every goal not yet achieved, plus the check
  of every achieved goal the round's change could plausibly affect, each with its ground:
  "G3 rerun: the fix edits `format.py`, which G3's calls go through". A change can affect a
  goal when it touches the files, the prompt or the behavior the goal's check exercises, or
  a path the check shares with them (a helper, a config, a prompt every case loads).
- **What it carries**: every other achieved goal keeps its last result, with the round and
  the head sha it was measured on: "G1 achieved, carried from round 2 at `a1b2c3d`".
- **What the judge reads**: what changed since the last round, every open finding, every
  goal the change could touch, and the callers and callees of what changed, so a break one
  call away from a fix is a finding of that round. The rest is context only.

There is no final full pass. The loop ends on the first round, round 1 or a scoped one,
that leaves every goal achieved or deferred and the judge pleased. The cost of that choice
is a regression outside what the scoped rounds reran; reading "could plausibly affect" wide,
and reading the callers and callees of every change, is what guards against it.

**The cost line.** Each round's line says how many checks it ran and how many it carried,
with the ground for each achieved goal it reran: "round 3, scoped: ran 9 of 81 scenarios
(G4's 6, plus 3 that load `reply.py`), carried 72 from round 2 at `a1b2c3d`". The judge gets
that line and flags a scoped round that reran an achieved goal with no ground, or a round
past the cap. The flag is about cost already spent: it never joins the next round's open
findings, so it never holds back `pleased`.

## Convergence

After each round, count what is open: the findings by level and the goals not achieved, and
add the total to the trend. Each round's line shows both: "round 2: goals 5 of 6 achieved,
3 findings open (Bloqueante 1, Sugestão 2); trend 9, 3". A round that grows is normal when a
fix surfaces what nobody asked about yet.

## The loop folder, and resuming after a restart

A loop runs long, and a session can restart mid run. What the loop needs lives in one
durable folder: the notes folder the brief names, else `~/.bb/runs/<slug>/`, with `<slug>`
from the branch or the work's name. Never the session's scratch space.

```
<loop folder>/
├── state.json      # goals, cap, round, its scope, open findings, refusals, trend, agent ids
├── rounds/r<N>/    # what each round judged: check outputs, screenshots, the judge's return
└── tools/          # any script the loop writes
```

Write `state.json` after each step of a round: each check run, each agent dispatched (its id
from the `Agent` result), each agent's return. On a restart, read it first and never start
round 1 over. An agent dispatched with no return is resumed with `SendMessage` to its id;
only when that fails is it dispatched fresh with the same prompt.

## When the loop stops

- **Every goal is achieved and the judge is pleased**, in the same round. Done.
- **The cap is reached**: the last scoped round the cap allows has run and a goal or a
  finding is still open. What that round's judge returned is not fixed, because a fix
  nobody judged would leave a head the verdict does not cover. Stop at a clean step and
  report each open goal and each open finding with what is missing, so the person decides.
- **The session's usage runs low**: stop at a clean step (committed, pushed, the loop folder
  written) and say where the loop stands.

When the person asks for more rounds after the cap stopped the loop, resume from
`state.json`: the rounds they name are added to the cap (2 when they name none), or the cap
becomes none. A loop that stops short never calls the work done.

## The report

- **The goals line**: `Goals: 5 of 6 achieved, G4 deferred (needs production data), none
  open.` Each goal not achieved is named with what is missing.
- **The judge's last verdict**, how many rounds ran, and what stopped the loop.
- **The fix groups** of each round, with the findings each one closed.
- **The trend**: what was open per round, first to last.
- **Carried forward**: each deferred goal with its ground.
- **What is still open**, one line per finding with its level, and the refusals with their
  grounds.
- **Decided on my own**: every choice the run made with nobody to ask, the goals included.

Every review the report asks for comes with a visual, by
`<plugin-root>/references/show-for-review.md`.
