# Critique mode: judge a screen that is already there

Loaded when the builder asks brisar to judge something that exists, with no diff: a running
page or app, a mockup, a canvas, screenshots, or a folder of UI code. Critique runs the
Deliver loop (`references/deliver-loop.md`) with the same judges, and it fixes nothing
unless the builder asked for fixes. It skips the double diamond: no intake, no research, no
directions, no medium question.

A design review of a branch, a diff or a PR is `/bb:review`'s design and a11y fronts, not
this mode: say so in one line and point there.

## Resolve the target

Name the target in one line before anything runs:

- **A URL, a dev server or a running app**: render it and capture it, by
  `deliver-loop.md` "Screenshots, per medium", row `code`.
- **A folder or a file set of UI code**: run the app it belongs to and capture the screens
  those files draw. When it cannot run, judge the source with the auditor alone, under the
  banner, and say no visual check ran.
- **A canvas** (Claude design, Paper, Figma, Pencil): its row of the same table.
- **Screenshots alone**: they are the round's captures. What they cannot show goes in the
  critic's `missing` and the auditor's `unreached`.
- **A journey on disk**: when `.bb/<slug>/design.md` names the target in its surfaces list,
  read it, because its chosen direction and states are goals (`deliver-loop.md` "The goals of
  a screen"). Critique leaves that journey's `phase` as it is.

Read the project's design sources when they exist: the token file the build reads and the
component library. The bundled brand DS (`SKILL.md` Step 0.2) speaks for voice, never for
token values.

## Fix or judge only

Critique judges only, unless the request asks for fixes ("and fix it", "until it's good",
"conserta"). Say in one line which one holds and why. Fixes need a target that can be edited:
someone else's site, or a folder outside a repo, runs critique only, said in one line.

## Run it

1. **Ask once**, in one decision sheet, what is open: the proposed goals (WCAG AA always one
   of them) and, when fixes were asked, the round cap. A target with goals from a spec or a
   brief needs only the cap.
2. **Round 1**, by `deliver-loop.md` "A round": screenshots, the critic first and isolated,
   the auditor beside it, the checks after the critic's verdict, the pooled list.
3. **Judge only**: stop after round 1 and go to the report.
4. **With fixes**: fix by `deliver-loop.md` "Fix, then the next round", then scoped rounds
   until the critic says `ship` with nothing else open, or the cap.

## The report

Shown in the chat by `<plugin-root>/references/show-for-review.md`, never written into
`design.md` unless the target is a surface of that journey:

- **The banner**, first, when the loop ran degraded.
- **The verdicts**: the critic's last verdict word, `pleased` and `goals_achieved` with each
  goal's status, `WCAG AA: pass | fail | partial` with the count per priority, and the checks
  script's counts per rule. How many rounds ran and why the loop stopped.
- **A board of the screenshots**, each finding pinned to its screenshot; the before next to
  the after when fixes ran.
- **Every open finding**, ranked, Critical and High first, each with its source, its severity
  and a concrete fix.
- **The refusals**, every row of `refusals.md` with its quoted reason.
- **Carried to the build**: the build only goals and the checks not reachable on a canvas.
- **The loop folder's path**.

When the target is a surface of a journey, write the same results into `design.md` by
`phase-deliver.md` Step 3, so the record stays the contract.

## Gate

One question by `<plugin-root>/references/handoff-gate.md`, after the board, the first
options that apply:

1. findings open and a target that can be edited, judged only → **"Fix it until pleased"**
   (Recommended), which reruns from round 1's fixes
2. the cap stopped the loop with findings open → **"Run more rounds"**
3. fix commits on a branch → **"Ship it: I run /bb:ship"**
4. always last → **"Stop here"** (what stays: the commits, the report and the loop folder;
   resume with `/bb:brisar critique`)

In a front, the gate goes through `<plugin-root>/references/front-contract.md`.
