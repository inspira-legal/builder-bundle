# Deliver phase: design review, accessibility, and the contract

Loaded when the builder chooses to review/deliver (Develop gate, the `deliver-direct` shortcut, or re-entry). Patron of this phase: Clarisse Sieckenius de Souza, Semiotic Engineering, PUC-Rio. Her insight anchors everything here: **every interface is a communication from the designer to the user, mediated by the product**. This phase ensures that communication arrived intact before going to production.

This phase does **three things**, and then hands the journey to the contract:

1. **The Deliver loop**: screenshots of every built surface and variant, judged each round by
   a fresh design critic and a fresh accessibility auditor, fixed and judged again, round 1
   and at most 2 scoped rounds, WCAG AA always a goal (`references/deliver-loop.md`). On a
   surface built in code from an approved canvas, the loop checks the build against it region
   by region.
2. **The contract read**: what no screenshot judge can see, done by this context after the
   loop. It confronts the built surfaces with **the problem and the research**, and it is
   allowed to **disagree with a decision in the brief or the spec** when it sees a better
   option (`references/deliver-modes.md`).
3. **The record**: `## Design review` and `## Accessibility` in `design.md`, written from the
   loop's last round and the contract read.

Then the gate **invokes** `/bb:spec`. What a developer needs in order to build is a contract, and
writing contracts is `/bb:spec`'s job: it reads this `design.md` and `discovery.md` as the
records and writes `spec.md` itself. Deliver records the journey and points at it.

Doesn't scaffold (Phases 1–3) and doesn't decide scope (`/bb:discover`). It fixes only what
the loop's judges send back, in the medium the surface lives in, and it doesn't write the spec.

## Editorial stance

The loop's judges are very hard to please, and the loop fixes every level they send back,
polish included: that is how a screen reaches `ship`. The stance below governs what this
context adds on top, the contract read, and what the record leads with:

> Only comment on **significant** issues or **major** improvements. Don't fill the review with nitpicking.

Concretely:

- "Visual hierarchy contradicts the hypothesis (primary CTA is below the fold)" → **flag** (impacts success).
- "A variant cannot emit the success signal by construction" → **flag** (a hole in the contract).
- A taste call the brief already settled, with no observable cost → leave out.

A verbose record becomes noise. The builder ignores it. A focused record becomes action.

**One thing that is never nitpicking:** a wrong word. Copy is the part of the interface the user
actually reads. A label that names a process that does not exist, a claim the product cannot
honor, a grammatical error in the primary sentence. Those are cheap to fix and expensive to ship,
and they are invisible to a review that only looks at structure.

## Triangulation: the frame for the whole review

The review holds **three** things against each other, not two:

1. **The problem**: `.bb/<slug>/spec.md`: what are we solving, for whom, what did we cut, what
   does success look like.
2. **The research**: `.bb/<slug>/design.md`: what the market, the design system and the
   product actually said, and which direction was chosen and why.
3. **The built thing**: the surfaces list in `.bb/<slug>/design.md`'s frontmatter, and `## Built`.

Three questions, in this order:

- **Does the built thing honor the research?** The chosen direction's five parts (bet,
  composition, copy, rationale, risk) are the contract. Drift here is the ordinary case.
- **Does the research honor the problem?** A screen can be a faithful execution of research that
  quietly wandered off the problem. **A flawless screen disconnected from the problem is a failed
  screen**, and this is the only lens that catches it.
- **Where the three disagree, who is wrong?** Not always the design. The answer can be **the
  framing**: a cut that the research disproved, a success metric that one of the variants cannot
  emit by construction, two constraints that contradict each other. When the framing is what is
  wrong, the output is a `divergence` against the spec, with the argument, not a design fix.

The brief already ran its own reconciliation when it closed. **Run it again here**, against the
built thing, which did not exist then. Neither pass replaces the other.

## Cross-awareness with the journey

Before any question, read the task folder `.bb/<slug>/` in full:

- **If the surfaces list carries an `artifact`**: surfaces are built. It is the locator (file, or
  file + page + artboards on a canvas), plus `variants[]`, `states_covered[]` and `deviations[]`.
- **The medium**, recorded in the brief: decides how you open the artifact (Step 0) and how the
  loop renders it (`deliver-loop.md` "Screenshots, per medium").
- **If there is a spec** (`.bb/<slug>/spec.md`): read it. The hypothesis, cuts, and appetite there are the criteria against which to review. Appetite informs review rigor (small appetite = lean review; large = dense review).
- **The brief** (`.bb/<slug>/design.md`): read it. The research, the chosen direction, the base block common to all directions, the token limits read from source, and the open tension. **The two briefs coexist and neither substitutes for the other**, reviewing against the research alone loses the problem; reviewing against the hypothesis alone loses everything the research learned.
- **If there is no spec**: **flag as a non-blocking warning**: "I cannot review against the hypothesis because it was never formulated. I can review against standard UI/UX criteria, but the depth stays limited. Want to run /bb:discover first? (non-blocking, I can go on)"
- **If there is no design brief**: same stance, one line: the review runs, but it cannot check
  fidelity to research that was never written. Say which lens is unavailable instead of implying
  full coverage.

## Step 0: pre-flight (silent)

```bash
ls .bb/<slug>/
test -d .github/workflows && grep -l "inspira-legal/code-review" .github/workflows/*.yml 2>/dev/null
```

Record:

- `brief`: path or null
- `develop_notes`: path or null (the Develop phase ran)
- `spec`: path or null
- `medium`: code | claude-design | paper | figma | pencil
- `reader`: how the artifact gets opened (below)
- `ci_code_review_present`: bool (Inspira's code-review workflow exists)

### 0.1: resolve the reader for this medium

**A review that cannot open the artifact is not a review.** Resolve this before Step 1:

| Medium          | Reader                                                                                           |
| --------------- | ------------------------------------------------------------------------------------------------ |
| `code`          | Read the files at each surface's `file`                                                          |
| `claude-design` | Read the preview file at each surface's `file`                                                   |
| `paper`         | Paper MCP, structure, computed styles and text content from `canvas.file` / `page` / `artboards` |
| `figma`         | Figma MCP, design context and variables for the named frames                                     |
| `pencil`        | Pencil MCP; `.pen` files are only reachable this way; never Read/Grep them                       |

The reader supplies values; the loop's screenshots supply what the user sees. Two rules on
canvas mediums:

- **Read values, don't measure pictures.** Spacing, tokens and copy come from the MCP's
  structure and computed styles. A screenshot judges composition, states and legibility, and
  never supplies a number for the handoff: numbers taken off an image are wrong in a way that
  survives all the way to implementation.
- **If the locator is imprecise** (medium is a canvas but no page/artboard names recorded), ask
  once for the file and page rather than guessing. Reviewing the wrong artboard is worse than
  asking.

If the reader is unavailable (MCP missing now but present at build time), say so, open the
degraded banner of `deliver-loop.md`, and degrade to what you can check: the brief, the contract
and the recorded deviations. Never present a partial review as complete.

## Step 1: one decision sheet

Print the introduction, in the builder's language:

> **Deliver phase**: I am going to judge every built surface on screenshots, with a design
> critic and an accessibility auditor (WCAG AA), fix what they send back, and record it all in
> `design.md`.

Then ask once, in one decision sheet (`<plugin-root>/references/decision-sheet.md`), by
`deliver-loop.md` "The goals of a screen": the goals when they were proposed rather than read
from the spec, any contradiction between the sources, the round cap ("2 rounds (default)"
first), and whether the loop fixes. The last block reads:

- **"Fix until pleased"** (Recommended): the loop fixes what the judges send back, round
  after round, within the cap.
- **"Judge only"**: one round, nothing changed, the findings recorded.

When the sheet has nothing open (goals from the spec, the cap and the fix choice already in
the request), skip it and say in one line what holds.

## Step 2: run the loop, then the contract read

1. **The loop**, by `references/deliver-loop.md`, from round 1 until the critic says `ship`
   with nothing else open, or the cap, or "Judge only" ends it after round 1.
2. **The contract read**, by `references/deliver-modes.md` "The contract read": fidelity to
   the chosen direction, hypothesis fit, claims against the research and the triangulation,
   which produce the `divergence` findings.
3. **The record**, by `references/deliver-modes.md` "The record".

### Severity: the loop's words, and brisar's four levels

The judges keep their own words in the pool (the critic's High, Medium and Low; the auditor's
Critical, Major, Minor and Enhancement; the checks' High and Medium). The record maps each to
brisar's level:

| brisar level  | from the loop                                             | meaning                                   |
| ------------- | --------------------------------------------------------- | ----------------------------------------- |
| `blocker`     | critic High, accessibility Critical or Major, checks High | blocks merge                              |
| `significant` | critic Medium, checks Medium                              | worth resolving before the PR             |
| `minor`       | critic Low, accessibility Minor or Enhancement            | goes in "neighborhood"                    |
| `divergence`  | the contract read only                                    | a contract decision the owner has to make |

- **`divergence`**: the built thing is faithful, and **you think a decision in the brief or the
  spec is wrong**. Never blocks, and the loop never fixes one: it opens a decision that belongs
  to the owner. Requires: what the contract decided, what you would do instead, and the
  argument. Without an argument it is a preference, and preferences do not go in a review.

`divergence` is what makes this a senior review instead of a compliance pass. Use it when you have
a real case, and do not manufacture one to look thorough. Zero divergences on a well shaped
contract is a correct outcome.

## Step 3: persistence + gate

Always writes:

- **`## Design review` and `## Accessibility`** in `.bb/<slug>/design.md`, by
  `deliver-modes.md` "The record", from the loop's last round and the contract read.
- **The brief updated**. The living-contract rule from `references/brief.md` applies here too:
  the review's findings and the decisions taken on them belong in the record. Its frontmatter
  goes to `phase: deliver` (or `phase: done`, `status: completed`, if the journey closes here),
  and the prose says how the loop ended and what the next action is.

The document summarizes itself in its own frontmatter. The review's own fields:

```yaml
---
medium: code | claude-design | paper | figma | pencil
reader: files | preview | paper-mcp | figma-mcp | pencil-mcp
design_review:
  rounds: <n> # rounds the loop ran, round 1 included
  cap: 2 | <n> | none # scoped rounds allowed after round 1
  verdict: recapture | fix | ship # the critic's last verdict word
  pleased: true | false # the critic's last pleased, with no other finding open
  goals: <achieved> of <total> # deferred ones named in the prose
  blockers: 0 # how many issues block merge
  significants: 0 # how many significant issues (non-blocking)
  divergences: 0 # >0 means a contract decision needs the owner
  refusals: 0 # rows in the loop folder's refusals.md
  regions: { match: 0, missing: 0, contradicted: 0 } # a build against its mockup only
  degraded: [] # each banner line that held, empty when none
  surfaces_swept: <n> # surface × variant combinations actually judged
  variants_unreviewed: [] # anything not reachable, never silently omitted
  triangulation:
    built_honors_research: aligned | partial | misaligned | unknown
    research_honors_problem: aligned | partial | misaligned | unknown
    who_is_wrong: none | design | framing | both
  lenses_skipped: [<lens>: <reason>] # e.g. contrast, when values were unreadable
next_action: ready-to-merge | fix-blockers | run-more-rounds | re-prototype | decide-divergences
---
```

The audit carries `wcag_aa_status` (pass, fail, partial, not-assessed), from the auditor's last
`wcag_aa`, and its `blockers`, in the same frontmatter. `partial` means checks went unreached,
the ones not reachable on a canvas included, and the prose names them as carried to the build.

**`variants_unreviewed`, `lenses_skipped` and `degraded` are not bookkeeping.** They are the
difference between "reviewed" and "reviewed the first artboard with the tools that happened to
work". A review that covered less than everything says so.

When the surface is built in code and goes to a pull request, the record ends with the
`Design:` line the PR description carries, by `<plugin-root>/references/review-gate.md`:
`Design: ship, pleased, goals 5 of 5 achieved, WCAG AA pass, nothing open.`

### Gate (always the last)

Show the board of the final screenshots first, by `<plugin-root>/references/show-for-review.md`:
the before next to the after where fixes ran, the critic's last verdict on top. Echo the final
status in one line, in the builder's language, e.g.: _"Deliver: 2 rounds, the critic says ship,
5 of 5 goals, WCAG AA pass, 1 divergence. All in `.bb/<slug>/design.md`."_, then the handoff
gate:

```json
{
  "questions": [
    {
      "question": "Deliver closed. Next step?",
      "header": "Next",
      "options": [
        {
          "label": "Spec the real implementation",
          "description": "Runs /bb:spec now: it reads this design.md and the discovery, and writes the contract"
        },
        {
          "label": "Stop here",
          "description": "Full journey; everything is in .bb/<slug>/. To judge again, run /bb:brisar and choose Deliver."
        }
      ],
      "multiSelect": false
    }
  ]
}
```

**"Spec the real implementation" invokes `/bb:spec`.** It is the one exception to rule 11, and it
is there because the journey has to reach the contract and this skill is not the contract's
writer. The alternative is a document brisar writes for somebody to hand-copy into the spec
later, which is two writers with extra steps. Every other option that names a skill **suggests
the command and stops**. On "Stop here", set `design.md`'s `status: completed` and `phase: done`
when the loop ended on `ship`, and end.

Prepend, in this order, the options the situation calls for, the first one as the recommended
pick. The question tool holds four options and "Stop here" always keeps its seat, so with three
prepends "Spec the real implementation" moves to the one line of prose above the question that
the handoff gate keeps for what did not fit, still reachable via "Other".

- **Findings still open** (`verdict` is not `ship`): "Run more rounds" when the cap stopped the
  loop, which resumes it from `state.json` by `<plugin-root>/references/goal-loop.md`; "Fix
  until pleased" when the builder chose "Judge only". When the open findings need the surface
  rebuilt rather than fixed (a direction that does not hold, regions `missing` across the
  build), the option is "Go back to Develop" instead (loads `phase-develop.md` in iteration
  mode).
- **`divergences > 0`** → "Decide the divergences": _"<N> point(s) where I disagree with a
  decision in the contract. They do not block, but they are yours to decide, and if any of them
  holds, the spec changes before the screens."_ A divergence buried in a markdown file is a
  divergence nobody answers.
- **medium is a canvas and the work is going to production** → "Build it in code from here",
  carrying the chosen direction and the design decisions forward. The canvas stays the design
  source of truth; the surfaces list names it and says which values the implementer reads from
  the MCP. The built screens then run the loop again with the canvas as the reference, checked
  region by region (`deliver-loop.md` "The region check"). Switching medium does **not** re-run
  the first diamond.

## Expected behaviors

1. **The judges judge, this context owns.** The critic and the auditor never see each other's findings or the builder's opinion; this context pools, fixes, refuses with a ground, and writes the record.
2. **Communication is the product.** Every UI decision is a message. When the message is confused (wrong hierarchy, ambiguous CTA, sloppy copy), flag it. When it's clear, record it, because clarity is fragile and people forget what worked.
3. **Explicit severity.** Each issue receives `severity: blocker | significant | divergence | minor`. Minor goes in the review's "neighborhood" section (notes for a future round), never as a blocker. `divergence` never blocks. It opens a decision.
4. **Issue with solution, not without.** "Button has no `aria-label`" + "suggestion: `aria-label='Save the filing'`". An issue without a solution is just noise. For a `divergence`, the "solution" is what you would do instead **plus the argument**. Otherwise it is a preference.
5. **Don't invent components.** If the design proposes something not in the DS, flag it: "This pattern isn't in the DS: want to add as a DS issue, make it custom local, or rework to use what exists?"
6. **At least 1 specific piece of praise.** Not cheerleading, information. "The visual hierarchy of the home guides the eye from the hero to the primary CTA in <2s. Works, keep this pattern."
7. **Non-blocking when context is missing.** If there is no spec, flag a warning and continue with a standard UI/UX review. Blocking breaks the flow of the mature builder who knows what they're skipping.
8. **Read the copy, don't scan it.** Word by word, in every variant. A duplicated preposition, a label naming a process that does not exist, a claim the source does not support. These are what users actually hit, and structure-only reviews never see them.
9. **Compute, don't estimate.** Contrast is a number against a threshold. "Looks low contrast" is not a finding; "2,89:1 against the 4,5:1 minimum for text this size" is, and it comes with the fix.
10. **Every variant, or say which ones you didn't.** N variants means N sweeps. Reviewing the default and generalizing is how a variant reaches production with a coupon that makes no sense for it.
11. **You may disagree with the contract.** With the argument, as a `divergence`, never as a blocker and never as a rewrite. Disagreeing is the job; deciding is not.
12. **Legibility applies here too.** Expand internal pointers on first use, gloss design concepts in a few words. A review nobody can read changes nothing (`references/brief.md`, legibility rules).

One sharp caution: **do not turn the review into a redesign.** The strongest failure mode of a reviewer with license to disagree is quietly rebuilding the thing in its own image. State the divergence, hand it back, stop.

## Cooperation contract

| Artifact                                   | Produced by                           | Consumed by                                                                        |
| ------------------------------------------ | ------------------------------------- | ---------------------------------------------------------------------------------- |
| `.bb/<slug>/design.md`                     | Brief (updated here, living contract) | Human, the implementing dev, later rounds                                          |
| `.bb/<slug>/spec.md`                       | `/bb:spec`, invoked from the gate     | `/bb:spec build`                                                                   |
| `.bb/<slug>/design.md`, `## Design review` | Deliver                               | Human (responds to issues), `/bb:review`, Develop phase (re-prototype if blockers) |
| `.bb/<slug>/design.md`, `## Accessibility` | Deliver                               | Human (resolves before merge), CI (reference)                                      |
| `<loop folder>/` (shots, state, refusals)  | the Deliver loop                      | the next round, a resumed session, the builder                                     |

### Related skills (suggest, never invoke)

- `/bb:review-setup`: when the target repo doesn't have the code-review workflow
- `/bb:review`: after a PR is opened, reviews the diff with its design and a11y fronts; the checks the auditor could not reach on a canvas are carried there
- `/bb:challenge`: when the design review reveals the hypothesis may be wrong (pre-mortem before merging)
