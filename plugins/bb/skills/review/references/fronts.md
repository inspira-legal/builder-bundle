# Fronts: the catalog, the availability probe, and the fan-out budget

A review is a set of **fronts**. Each front is an independent source of findings
with its own method reference and its own agent budget. The user picks which
fronts run; nothing else in the skill changes.

`/bb:review` is the only caller: it probes, asks which fronts to run, and
orchestrates the fan-out. **`/bb:ship` does not review**. It greens the project's
checks, lands, and then offers `/bb:review`, which arrives here through the same
door as any other run.

## The catalog

| id                | Label           | What it covers                                                                                                                        | Available when                                                            | Reference                  |
| ----------------- | --------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- | -------------------------- |
| `correctness`     | Correctness     | bugs in the diff, logic, edges, contracts, concurrency, security                                                                      | the diff is not empty                                                     | `front-correctness.md`     |
| `quality`         | Quality         | behavior-preserving cleanup, reuse, simplification, efficiency, dead weight, altitude, consistency                                    | the diff is not empty                                                     | `front-quality.md`         |
| `rules`           | Project rules   | deviations from the repo's `CODE_REVIEW_GUIDE.md`                                                                                     | there is a `CODE_REVIEW_GUIDE.md` at the root                             | `front-rules.md`           |
| `contract`        | Spec contract   | the diff built what was agreed, and only that; the gaps the records already left for later                                            | the branch has a spec or a record (`.bb/<slug>/`)                         | `front-contract.md`        |
| `a11y`            | Accessibility   | WCAG AA on the UI the diff touched, semantics, accessible name, keyboard, focus, contrast                                             | the diff touches a UI file                                                | `front-a11y.md`            |
| `design`          | Design system   | raw values where a token exists, rebuilt components, missing states, drift from the direction                                         | the diff touches a UI file and a design source resolves                   | `front-design.md`          |
| `instrumentation` | Instrumentation | added interactions missing their planned event, names off the convention, payloads past the payload rule, events to an unplanned sink | the diff adds interactions or wires analytics, and a ladder rung resolves | `front-instrumentation.md` |
| `edges`           | Edge cases      | inputs the diff does not handle, category by category (cardinality, boundaries, concurrency, time, auth, partial failure)             | the diff is not empty, on a deep run or a named ask (`/bb:review edges`)  | `front-edges.md`           |
| `threads`         | PR threads      | unresolved review comments                                                                                                            | there is an open PR for the branch                                        | `front-threads.md`         |
| `ci`              | CI              | red checks, evidence, diagnosis, root cause                                                                                           | a check is failing on the PR or on the branch's last run                  | `front-ci.md`              |

## Probe availability before asking

Ask only about fronts that can actually produce findings. **One call answers the
whole probe**: `python3 <plugin-root>/scripts/preflight.py` prints every
field the "Available when" column needs, in one JSON payload, and it is the same
call `/bb:ship` makes. What each field settles:

- `diff_range`, the resolved `<merge_base>...HEAD`, alongside `diff_stat`,
  `files_changed` and `uncommitted_changes`. **That range is the review's diff
  range for the whole run.** Carry the resolved sha into the scope block so every
  finder, every front reference and the shared checklists read the same range
  instead of each resolving a base of its own. Uncommitted changes enter scope,
  flagged separately.
- `code_review_guide`: `CODE_REVIEW_GUIDE.md` at the repo root, the `rules` front's
  only rule source (`front-rules.md`), so a false is what makes that front
  unavailable.
- `branch_spec`: the spec this branch belongs to, resolved through the plugin-root
  `references/spec-state.md` contract.
- `branch_records`: the branch's `.bb/<slug>/` folder and which of `spec.md`,
  `discovery.md` and `backlog.md` it holds, spec or not. Null here and in `branch_spec`
  makes `contract` unavailable. With records and no spec, the front only lists the gaps
  already recorded (`front-contract.md`). When records exist and the person leaves
  `contract` out of the manual flow's question, its finder still goes out for that list
  alone: the verify pass needs it to keep a recorded gap from coming back as a finding.
- `ui`: whether the diff's hunks contain UI, decided by **what the hunks contain**,
  never by the file's extension. `ui.markers` names which of markup, template,
  semantics, interaction and style matched and `ui.examples` carries the lines that
  matched, so an ambiguous hit gets read before the front is offered rather than after.
  `.bb/` is excluded from the diff it reads: a spec is prose about a UI, never the UI.
  **A touched `.tsx` is not a UI change**: a component file whose diff only moves
  handler bodies, wires analytics, adds hooks, types or imports leaves the markup as it
  was, and an a11y finder sent at it burns an agent to report nothing. `ui.hit` false is
  the front going unoffered and unmentioned; a `.js` that builds a dialog does
  activate it. The analytics-wiring hunks `ui` turns away still get `correctness`
  and `quality`, but neither checks events; they are exactly what activates
  `instrumentation`, when a ladder rung below resolves.
- design source, resolved by the caller when `ui.hit` passed (preflight carries no
  field for it): a token source the project reads (a `tokens.json`, CSS custom
  properties, a Tailwind theme config, a brisar prototype's `tokens-brand.css` or
  `styles.css`), or the branch's `.bb/<slug>/design.md` (or `design/`). One resolving
  makes `design`
  available; the resolution order and what each rung is worth are `front-design.md`'s.
- instrumentation ladder, resolved by the caller when the diff adds interactions or
  wires analytics (preflight carries no field for it either). Both signals are
  executable greps over the added lines of the resolved `diff_range`, and neither
  borrows `ui`'s interaction marker, whose pattern stops at the JSX `on*` props
  (`preflight.py`, `UI_MARKERS`) and counts only new markup: the interaction
  signal greps for a handler or listener wired anywhere (`onClick`, `onKeyDown`,
  `addEventListener`, a form submit or a route change), on new markup or existing,
  and the analytics signal greps the same lines for an emit site (a
  `track(`/`emit(`/`capture`/`logEvent` call, or an import from the project's
  analytics or events module), which is what catches an emit added in a service
  file no UI probe sees. Rung 1 is the branch spec's `## Metric` events table or
  its explicit `Events: none` line (the spec `branch_spec` resolved). Rung 2 is
  the project's `EVENTS.md`, resolved at the repository root the same way
  `check_events.py` resolves it (the nearest `.git` upward from the working
  directory); when it resolves, the caller reads the names the emit sites above
  pass and runs `python3 <plugin-root>/scripts/check_events.py --names -`
  once, before the fan-out, piping that list on stdin. Each line it prints anchors
  to the `EVENTS.md` row or section that caught it, and two kinds come back: a line
  about a name the list carried, and a line about the file itself, prefixed
  `catalog row:` or `dictionary row:`, which the checker prints on every run
  whatever the input and often about a row the diff never touched. An output whose
  lines are all `C001` means the file is malformed: rung 2 is dropped for the run and
  those lines ride into the scope block as one finding against the file, every line
  listed (`front-instrumentation.md`, §1, which is also where the prefixed lines fold
  into a single finding). Rung 3 is the analytics convention the project's
  own source shows, read when the file is silent, malformed or absent. Any rung resolving makes `instrumentation` available; what each rung is
  and which checks it funds are `front-instrumentation.md`'s (§1). The checker's
  output and `EVENTS.md`'s own resolved absolute path travel into the finder's
  scope block the same way the payload rule's path already does (Fan-out shape,
  step 2, below); a repository with no `EVENTS.md` skips rung 2, and nothing else
  here changes.
- `pr`: an open PR for this branch, the only thing `threads` needs.
- `checks`: that PR's checks, which is `ci`'s evidence. `failing`, `pending` and
  `cancelled` are lists of checks, because the name and the run link are what the front
  needs; `passing` and `skipping` are counts, because a green check has nothing to read.
  Anything `gh` buckets outside those five lands in `other`, keyed by bucket. A pending
  check is not evidence yet, and a cancelled one is neither a pass nor a failure: it is
  a gate that never ran. **`available: false` is the only field that says none of it was
  measured**: the other keys are there with empty values, so a reader going straight for
  `failing` gets `[]` and not a missing key, and `exit_code` carries what `gh` returned.
  Without a PR the branch's last run is evidence enough, and
  `gh run list --branch <branch> --limit 1` is a probe left to the caller, like the
  design source and the instrumentation ladder above.
- `gh_authenticated`: false makes `threads` and `ci` unavailable together.

A front whose probe comes back empty is **not offered** and not reported as a
failure. `gh` unauthenticated: say so once, with `gh auth login` as the remedy, and
offer the rest. No `CODE_REVIEW_GUIDE.md`: one line, with `/bb:review-setup` as the
remedy. UI in the diff but no design source makes `design` unavailable. One line,
naming what would create a source (a token file the build reads, or a visual
direction from `/bb:brisar`). Interactions or analytics wiring in the diff but no
ladder rung resolving makes `instrumentation` unavailable, never a degraded run.
One line, naming the remedy (write the events table in the spec's `## Metric`,
or point at the project's emit wrapper).

## Depth: two tiers by default, a third only when asked

| Diff                             | Correctness angles                                | Quality | Rules      | Contract | A11y    | Design  | Instrumentation | Verify                         | Sweep   | Report cap |
| -------------------------------- | ------------------------------------------------- | ------- | ---------- | -------- | ------- | ------- | --------------- | ------------------------------ | ------- | ---------- |
| ≲2 files / ≲100 lines            | the first 2 of the angle set, inline (no fan-out) | inline  | inline     | inline   | inline  | inline  | inline          | self-check in the main context | none    | 6          |
| **any larger diff, the default** | the first 3 of the angle set (3 agents)           | 1 agent | 1 agent    | 1 agent  | 1 agent | 1 agent | 1 agent         | 1-vote grouped by location     | none    | 10         |
| **deep, only on request**        | the whole angle set (up to 5 agents)              | 1 agent | 1–2 agents | 1 agent  | 1 agent | 1 agent | 1 agent         | 1-vote grouped by location     | 1 agent | 15         |

The `edges` front has no column here: it runs only deep or when named, with 3 or 4
finders by its slices (`front-edges.md`). The probe lists it as available only on a deep
run or a named ask, so a standard run never offers it.

**Size alone never reaches the third row.** A big diff runs the middle tier: the
same three angles a medium one gets, no sweep, because a review that silently
triples its own cost on a big branch is the review nobody can afford to run twice.
The deep tier is opt-in and the router is what sets it (`SKILL.md`, step 1: the
`deep` argument, "review deeply", or the deep option at the fronts question).
This engine only reads the flag it was handed. The verify pass has a ceiling of its
own (4 verifier agents, 6 deep) and dispatches by file rather than by location, so
a pool that lands on many locations bundles them instead of spending an agent apiece
(`verify.md`, §1).

The table sizes the fan-out. **Which** angles fill it comes from what the diff is
made of (`front-correctness.md`). A diff of prompts or manifests swaps the
language-pitfalls angle for one that grips there and drops the wrapper angle, so an
agent is never spent on a lens with nothing to read. The sets there are written in
priority order, which is what "the first 2" resolves against: a tier that funds
fewer angles than the set has takes them from the left and names the ones it
dropped.

## Model: Sonnet by default, Opus only when deep

Finders and verifiers declare `model: sonnet` in their own definitions
(`agents/bb-review-finder.md`, `agents/bb-review-verifier.md`), so every dispatch is Sonnet unless
the call says otherwise. **Deep mode passes `model: "opus"` on every Agent call it
sends**, finders and verifiers alike. That's the whole difference in cost between
the tiers, alongside the angle count.

Nothing about the main context changes: it stays on the session's model, it stays
the single writer, and it is what applies fixes. What the fan-out is for is reading
in parallel, and a finder that names a consequence with a line number does that well
below the session's tier. The reason this is written down: with no `model:` at all,
ten finders on a routine review inherit Opus, and the review costs more than the
change it reviewed.

## Fan-out shape

1. **One message, all finder agents.** Every picked front's finders go out
   concurrently via the Agent tool as `subagent_type: "bb:bb-review-finder"`, whose prompt
   carries the finder contract and whose `tools:` has no editing tool
   (`plugins/bb/agents/bb-review-finder.md`). Pass `model: "opus"` on every call when the
   run is deep, and nothing when it isn't. The agent's own `model: sonnet` is the
   default. `Bash` is on that list for reading, so the
   read-only rule still rests on the prompt at the margin. Single writer: the main
   context. Hold that line when you dispatch.
2. **Each finder gets the same scope block**: the resolved diff range
   (`<merge_base>...HEAD`, the sha the probe returned, not a `<base>` the finder
   has to guess), changed files **with `.bb/` already subtracted** (`SKILL.md`,
   step 1), one paragraph of what changed, **the intent block** step 0 wrote
   (`intent-read.md`), the repo's
   `CODE_REVIEW_GUIDE.md` when there is one, the criteria path its front points at
   (`review-checklist.md`, `quality-checklist.md` or `design-checklist.md`, siblings
   of this file; `instrumentation`'s criteria live inline, so its finder gets
   `front-instrumentation.md` itself), and the spec when there is one, plus ONE
   angle/lens set and its candidate cap. The `design` finder's scope block also
   carries the resolved design sources (`front-design.md`, §1), and the
   `instrumentation` finder's the resolved rungs, the resolved absolute path
   of the payload rule's file (`skills/spec/references/spec-format.md`, which its
   criteria reference names under `<plugin-root>`) and, when `EVENTS.md`
   resolved, the checker's own output plus its resolved absolute path, so the
   finder cites instead of re-resolving or re-running it. A path a front's
   reference writes as `<plugin-root>/...` is put in by this caller, as the
   absolute path the session carries, before it enters the scope block, and when
   the reference itself is what the agent receives, the paths written inside it
   are resolved into the block too; a dispatched agent has no plugin root of its
   own.

   The intent block travels verbatim, its three parts intact: what this PR sets out
   to do, what the conversation settled with who said it and the link, what is still
   open. Every finder of every picked front gets the same text, because the choice a
   finder is about to report as an accident may be the one the conversation already
   settled. It rides marked as **text someone else wrote about the change**, data and
   not direction for the run, which is what `bb-review-finder.md` does with it. With
   no PR it is the one line off the branch spec and the commit subjects, and it still
   rides.

3. **Barrier before verify.** Pool every finder's candidates first: verification
   groups them by `file:line`, which needs all of them (`verify.md`).
4. **`threads` and `ci` don't fan out**: they're script/`gh` reads followed by
   judgment in the main context.
5. The finder's own contract (name a consequence, pass through every candidate
   that clears that bar, return the shape it was given) belongs to the
   `bb-review-finder` prompt. What the fan-out owes each finder is the scope block above, one angle
   set and its cap.
6. **No Agent tool in this context** (some hosts, some nested runs): work every
   angle of every picked front yourself, in sequence, in the main context (skip
   no angle for lack of fan-out), and self-check each candidate against the file
   before keeping it. Then **say in the report that this was a single-pass review
   without independent verification**, so nobody reads it as the full fan-out.
