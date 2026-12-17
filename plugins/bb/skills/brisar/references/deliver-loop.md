# The Deliver loop: screenshots, the critic, the auditor, fixes, rounds

Deliver judges the built surfaces in a loop, and critique mode runs the same loop on a screen
brisar did not build (`references/critique.md`). This page is the loop's interface half: the
goals a screen carries, how each medium becomes screenshots, how the critic and the auditor
are dispatched, the verdict words, the fixes, the refusals, the checks script, the region
check of a build against its mockup, and the degraded banner. The engine is
`<plugin-root>/references/goal-loop.md`: goals approved once, a fresh judge each round,
round 1 and at most 2 scoped rounds, the cost line, convergence, the loop folder, and when
the loop stops. Read it before round 1.

The judges are fixed: `bb-design-critic` first, isolated, then `bb-a11y-auditor` beside it,
then `scripts/design_checks.py` after the critic returned.

## The goals of a screen

Take the goals by `goal-loop.md` "Where the goals come from", with the journey's own sources
first:

1. **The spec**, `.bb/<slug>/spec.md`, when it exists: its `## Behavior` happy path and each
   `WHEN … THEN …` row a surface shows.
2. **The brief**, `.bb/<slug>/design.md`: the chosen direction's bet and composition as one
   goal, and each surface's `states_built` as a goal that the state is designed.
3. **WCAG AA**, always one goal, whatever the sources say.

With no spec and no brief (critique of a screen brisar never saw), propose the goals once by
`goal-loop.md`. Two cases are the interface's own:

- **A contradiction** between two sources (the brief keeps a dark theme a spec row rules out)
  goes in the opening decision sheet, each side quoted with its file and line, the
  recommended pick first. With nobody to ask, the spec wins, by brisar's rule 10, and the
  choice goes under "Decided on my own".
- **A build only goal** is the interface's deferred goal: one a canvas or a mockup cannot
  carry, such as "built from the project's components" or "the live keyboard walk passes".
  Mark it build only with its ground ("a Paper canvas cannot mount the component library").
  The critic records it as `deferred_to_build`, it holds nothing back, and the report carries
  it to the build.

Ask once, in one decision sheet (`<plugin-root>/references/decision-sheet.md`), whatever is
open: the goals when they were proposed, the contradictions, the round cap (2 scoped rounds
by default), and in Deliver whether the loop fixes ("Fix until pleased", recommended) or only
judges. With `reads_code` false (`<plugin-root>/references/bb-config.md`), each goal is
worded as what the user sees, and the cap option says "2 more passes after the first".

## The loop folder

The loop folder and resuming after a restart are `goal-loop.md` "The loop folder", with
`<slug>` the journey's slug. A screen adds:

```
<loop folder>/
├── shots/r<N>/       # each round's screenshots, style snapshots and regions/
├── canvas/           # a Claude design canvas's artboard files, the copy each round edits
├── regions.json      # the region list of a build checked against its mockup
└── refusals.md       # every refusal, one row each
```

A round's screenshots missing from `shots/` are taken again before anything is judged.

## Screenshots, per medium

The loop judges screenshots of the rendered thing, never code alone. The medium recorded in
the brief decides how a round gets them, and the reader of `phase-deliver.md` Step 0.1 still
supplies the values:

| medium          | how a round renders it                                                                                      |
| --------------- | ----------------------------------------------------------------------------------------------------------- |
| `code`          | run the prototype on its own port and capture it with a browser tool                                        |
| `claude-design` | read the artboards with `Artifact` `read` into `canvas/`, open each file locally in a browser tool, capture |
| `paper`         | the Paper MCP's screenshot of each named artboard                                                           |
| `figma`         | the Figma MCP's screenshot of each named frame                                                              |
| `pencil`        | the Pencil MCP's screenshot of each named node                                                              |

- **The browser tools**, in this order: Claude in Chrome (by the `chrome-browser` skill), the
  built in browser, the `run` skill, the Chrome DevTools MCP. Load each with `ToolSearch`
  before saying it is missing.
- **An isolated instance**: a dev server on its own port, never the one the builder is using.
- **Cover the tasks.** For each task a goal names, capture every step and the state after it,
  plus the states it passes by (empty, loading, error, disabled, hover, focus, overflow), at
  a desktop width and at 390 px, and every variant in the surfaces list. Name the files by
  surface, variant and step: `checkout-returning-2-pay.png`.
- **A canvas board that does not render** outside its tool is judged on the closest real
  visual (an export, the builder's screenshot), named in the banner, never reported as
  rendered.
- **A state a canvas does not draw** (hover, focus, an open select) is asked of the canvas as
  a new board in the fix pass, when a finding or a goal needs it.
- **With the browser in hand**, run the rendered accessibility checks before dispatching:
  press `Tab` through the page with a screenshot at each stop that matters, read the
  accessibility tree (`read_page` in Claude in Chrome), trigger each live region and read the
  tree again, and check reflow at 320 px. On a canvas these are "not reachable on a canvas".
- **Take the style snapshot** the checks script reads (below), one per screen and width.

After round 1 every round is scoped, by `goal-loop.md` "Round 1, then scoped rounds": capture
again the screens the round's fixes changed, every screen an open finding cites, every screen
a changed token or shared component reaches, and every screen a goal not yet achieved depends
on. The rest is carried with the round it was captured in, and its last screenshots go to the
critic as context.

## A round

1. **Screenshots**, by the section above, into `shots/r<N>/`.
2. **The critic first, isolated.** One `Agent` call with `subagent_type: "bb:bb-design-critic"`,
   fresh and memoryless. Its prompt carries, in this order: the screenshot paths grouped by
   task and step with their widths; the tasks in plain words; the design sources (the token
   file the build reads, the component library's path, `.bb/<slug>/design.md`); the round's
   work (round 1, everything; a scoped round, its own open findings and refusals, the screens
   that changed and the fix groups applied); the goals, numbered, each build only goal with its
   ground; the reference when there is one; the regions on a build against its mockup; the
   round number, the cap and the cost line. It never carries an automated finding (the
   auditor's, the checks script's), the builder's opinion, or the history of the build.
3. **The auditor beside it**, in the same message: one `Agent` call with
   `subagent_type: "bb:bb-a11y-auditor"`, fresh, given the screenshots, the source, the
   tokens, the rendered checks of step 1, its own open findings and refusals, the target kind,
   the round number and the cap, the bb plugin's directory (`<plugin-root>`) and the path of
   `<plugin-root>/skills/review/references/front-a11y.md`. Record each agent's id in
   `state.json` as it is dispatched.
4. **Read the verdict word** as soon as the critic returns, by the section below.
   `recapture` sends the round back to step 1 for the captures it names; nothing is pooled and
   the auditor's answer on those captures is set aside.
5. **The checks, after the critic's verdict.** Run `scripts/design_checks.py` on each style
   snapshot. Their findings join the pool; they never reach the critic.
6. **Pool the findings** in one numbered list, each with its source (critic, accessibility,
   checks), its severity in its source's words, and its screenshot or `file:line`.
7. **Decide the round.** It is **pleased** only when the critic's verdict is `ship` and no
   accessibility or checks finding is open. A check the auditor lists as not reachable on a
   canvas blocks nothing: it rides to the build. A pleased round ends the loop; there is no
   final full pass.
8. **Show the convergence** as the round's line, by `goal-loop.md` "Convergence", with the
   critic's severities: "round 2: goals 4 of 5 achieved, 7 open (High 1, Medium 4, Low 2);
   trend 15, 7". The banner opens the line when the loop is degraded.

A loop that only judges (Deliver's "Judge only", or critique with no fix asked) ends after
round 1's step 8 and goes to the record.

## The verdict words

The critic returns exactly one `verdict`, read before anything else:

- **`recapture`**: a screenshot cannot be judged: blank or half loaded, a spinner where
  content belongs, a login wall, a crop through the region in question, the wrong width or
  state, a cookie banner over the content, a board that rendered empty. Retake those captures
  and dispatch a fresh critic. Two `recapture` verdicts on the same capture make it a blocker:
  the banner names it and the record says that screen was not judged.
- **`fix`**: the screenshots are good and there is something to send back: a finding, a goal
  not achieved, a screenshot the critic asks for in `missing`.
- **`ship`**: nothing to send back, and every goal achieved or deferred to the build with its
  ground.

## Fix, then the next round

Fix by `goal-loop.md` "Fix in groups, refuse with a ground", in the medium the surface lives
in. Every severity is fixed (High, Medium and Low; Critical to Enhancement), since the judges
are pleased only when nothing is left to send back.

- **At most 8 fix groups per round.** The critic's `material_fixes` are its groups, in its
  order. Group the auditor's and the checks' open findings by cause the same way (the same
  token, the same component, the same pattern across screens), rank every group by its highest
  severity (accessibility Critical and the critic's High first), and fix the first 8. The rest
  ride to the next round as they are, and the round's line says how many rode. A fix to a
  shared token or component is one group, however many findings it closes.
- **A finding that asks for a screenshot**, and every `missing` entry, is fixed by taking it.
- **On code**, fix in the prototype's files. **On a canvas**, fix through the medium's MCP, or
  in `canvas/` and republish to the same canvas URL on Claude design.
- **Record each fix** in the surfaces list: a fix that departs from the chosen direction is a
  new entry in that surface's `deviations[]`.
- **End each round at a clean step**: commit the code that changed in the repo's conventional
  style, or republish the canvas; then write `state.json`.

A finding that comes back after its second fix loads
`<plugin-root>/skills/bug-fix/references/attack-the-premise.md` before a third attempt: write
down what both fixes assumed and test it.

## Refusals, written down

A finding is refused only on purpose and only with a ground the next round can check: it
contradicts the builder's request, a goal, the chosen direction or the design source, quoted,
or it is a false positive of the checks script, the measured value quoted. Every refusal goes
into `<loop folder>/refusals.md` at the moment it is made, one row each:

| finding | source | round | reason, quoted | by  |
| ------- | ------ | ----- | -------------- | --- |

A refusal never ends the loop by hiding a finding: the finding is not reworded or worked
around so a judge stops seeing it, and a check is never edited to pass. A refused finding
rides into the next round with its row, to the judge that raised it, which answers it
`accepted` or `contested`; a contested one is open again. A checks refusal has no judge to
contest it, so it carries the measured value and the quoted source, the script keeps
reporting it each round, and the record shows both for the builder to weigh.

A finding that holds and that you think the contract got wrong is not a refusal: it is a
`divergence`, decided by the owner of the contract (`phase-deliver.md`).

## The checks script

`scripts/design_checks.py` decides the rules that need no judgment, so they never depend on
the critic's eye:

- **contrast**: text under 4.5:1 against its background, 3:1 for large text;
- **tiny text**: any text under 12 px;
- **heading skip**: a heading level skipped going down;
- **drift**: a painted color or font size missing from the tokens, when `--tokens` is given.

It reads a style snapshot of the rendered page. Print the browser script with
`python3 <plugin-root>/skills/brisar/scripts/design_checks.py snippet`, run it through
`evaluate_script` (Chrome DevTools MCP) or `javascript_tool` (Claude in Chrome), and save the
result as `shots/r<N>/<screen>-<width>.styles.json`. Then:

```bash
python3 <plugin-root>/skills/brisar/scripts/design_checks.py check shots/r1/home-1440.styles.json --tokens src/tokens.css
```

Pass `--tokens` once per token source the build reads, and `--surface <name>` when that file
has a `## Surface: <name>` section for this screen. Never pass the bundled
`references/ds/brand/tokens/tokens.json`: it is the brand's, not the production source
(`SKILL.md` Step 0.2). It prints `findings` (each with `rule`, `severity`, `where`, `what`,
`measured`), `counts`, and `skipped`: each element a rule could not judge, with why, which the
critic and the auditor check by eye and which never counts as a pass. A Paper, Figma or Pencil
canvas has no page to snapshot: the checks do not run there, and the banner says so.

## The region check: a build against its mockup

When a surface is built in code from an approved canvas or prototype (the gate's "Build it in
code from here", or a Develop round that rebuilt a canvas), the loop runs on the build with the
mockup as the reference, compared **region by region**, never from one full page thumbnail:

1. **Name the regions** once, from the mockup: the header, the navigation, each block of the
   main content, each card or row type, the footer, each dialog. Keep them in `regions.json`,
   each with its name and the selector or box that finds it on each side.
2. **Capture each region on both sides** at the same width: an element screenshot of the
   build and the same region of the mockup, into `shots/r<N>/regions/`, named
   `<region>-build.png` and `<region>-mockup.png`.
3. **The critic scores each region**: `match`, `missing` (the mockup has it, the build does
   not) or `contradicted` (both have it and they differ in what the user sees or does). Each
   region not `match` is a finding, `High` when it changes what the user sees or does,
   `Medium` otherwise.
4. **The full pages ride beside the regions** for the layout, never as a region's evidence.

The build is faithful when every region is `match` or carries a refusal with its reason. The
record shows the region table.

## The degraded banner

Whenever part of the loop cannot run as written, the decision sheet, every round's line and
the record open with one line, `DEGRADED: <what is missing> (<what runs instead>)`, for as
long as the case holds:

| WHEN                                              | THE BANNER SAYS                                                     |
| ------------------------------------------------- | ------------------------------------------------------------------- |
| no tool can render the target                     | no renderer (accessibility on the source only, no visual check)     |
| a canvas board does not render outside its tool   | board `<name>` does not render (judged on `<what>`)                 |
| `Agent` cannot dispatch the critic or the auditor | no subagents (`general-purpose` with the agent's body)              |
| no `Agent` tool at all                            | no subagents (self judged)                                          |
| `design_checks.py` fails or has no snapshot       | design checks did not run (`<the error>`, or a canvas with no page) |
| the critic says `recapture` twice on one capture  | screen `<name>` could not be captured (not judged)                  |

When `Agent` cannot dispatch `bb:bb-design-critic` or `bb:bb-a11y-auditor`, run a
`general-purpose` subagent whose prompt opens with the body of
`<plugin-root>/agents/bb-design-critic.md` (or `bb-a11y-auditor.md`) below its frontmatter,
verbatim. With no `Agent` tool at all, judge the screenshots yourself against that file and
mark the round "self judged". A degraded loop is never reported as a full one.

## Off the path

| WHEN                                       | THEN                                                                                               |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------- |
| the target needs a login                   | ask once for the access, as a real blocker; never invent or store credentials                      |
| a fix for one finding breaks another goal  | revert it, refuse the finding in `refusals.md` with that goal quoted, keep going                   |
| the critic contradicts the design source   | the design source wins; refuse the finding with the source quoted                                  |
| the critic contradicts the spec            | the spec wins; a case for changing the spec is a `divergence`, never a fix                         |
| the usage window runs low mid round        | finish the edit in hand, commit or republish, write `state.json`, and say where the loop stands    |
| the session restarts mid loop              | read `state.json`; resume each unfinished agent with `SendMessage` to its id; retake missing shots |
| the request names a branch, a diff or a PR | it is a review: point to `/bb:review`, whose design and a11y fronts run on the diff                |
