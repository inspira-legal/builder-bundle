# Action: apply findings, the regression guard

Applying a review finding is where a review can _cause_ the next bug. This pass
is deliberately conservative: a cleanup that changes behavior is a defect, not an
improvement, and a "fix" that isn't justified against its finding is a guess.

## The guard (the #1 rule)

- **One change at a time.** Apply edits incrementally and re-run the relevant
  local check (lint / typecheck / tests for the touched area) after each, so a
  regression is isolated to a single edit and caught immediately. Never batch a
  pile of edits and check once at the end. Which command that is, and whether it
  may run here at all, is
  `python3 <plugin-root>/scripts/resolve_checks.py`'s answer, resolved
  once for the whole pass. With `runnable: false` the local half of this guard is
  off the table: keep the edits one per commit so the isolation survives, and let
  the push carry the proof.
- **Justify before you touch.**
  - A **correctness fix** must map to its finding: state the triggering
    input/scenario the finding named and how the edit closes it.
  - A **quality edit** must be behavior-preserving: same inputs → same outputs →
    same side effects. If you can't say why, don't make it.
- **Untested code is higher-risk.** If the touched code has no test covering it,
  keep edits trivial and obvious, add a quick characterization test first, or
  **leave it and flag it**: do not rework untested logic on faith.
- **Watch the classic traps** that turn an edit into a regression: changed
  evaluation / short-circuit order; truthiness or coercion shifts when collapsing
  conditionals; removing "dead" code that actually has side effects; merging
  error handling so different errors now propagate the same; altering async
  timing/ordering; off-by-one when refactoring a loop or an index range.
- **When in doubt, leave it and flag it.** A missed cleanup costs nothing; a
  regression costs trust.

## Order of operations

1. In front order: correctness fixes first, every one of them a Bloqueante,
   then Bloqueante rule deviations, then the Bloqueante a11y, design and
   instrumentation findings (a Critical or Major failure, a High deviation, a
   High payload or channel finding), then contract gaps, then the remaining
   a11y, design and instrumentation findings, then quality edits. A quality
   pass over code about to be fixed is wasted work. Levels are the plugin-root
   `references/finding-levels.md`; within one front the Bloqueantes go first and
   the Sugestões follow.
   - A **rule deviation** fix is applied the way the cited rule states it, and
     the commit body quotes the rule ID. When following the rule would change
     behavior, it stops being a mechanical fix: treat it as a correctness fix
     and justify it as one.
   - A **design deviation** fix replaces the deviating value or component with
     what the cited source names, the token, the DS component, the documented
     state, and the commit body cites that source. When the source itself is
     what is wrong, that is design-system debt to note, not a review edit.
   - An **instrumentation finding** is fixed toward the cited source: wire the
     planned event, rename to the convention, trim the payload to the rule, or
     reroute to the planned channel. Wiring an event or renaming a live one adds
     or changes a side effect, so it is justified and checked as a correctness
     fix, never applied as a mechanical one. An event the plan lacks is a gap for
     the spec's events table to flag, never an event to invent here.
   - A **contract gap** is closed by building the missing behavior or the missing
     test, not by editing the spec. When the spec itself turns out to be wrong,
     that's a `/bb:spec` conversation, not a review edit.
   - A **known** gap is not here to fix: the verify pass took it out of the
     numbered list (`verify.md` §4), because a record already left it for later.
     Building it anyway is work the record already decided to leave for later.
2. Scope stays the code this branch already changed, no refactoring untouched
   code "while at it" (the scope rule in `quality-checklist.md`, next to this
   file).
3. Match the surrounding naming, error envelopes, and patterns.
4. Commit in logical units (conventional style, no AI attribution). With an open
   PR, push to the PR branch; thread replies happen after the push so the sha is
   real. In the review loop (`loop.md`) the owner commits each fix as it lands, the
   body carries `Review round N.` and nothing that names a reviewer or a model, and
   the push happens once, after the last round.
5. At the end, re-run the project's checks in full (reuse the same check commands:
   CLAUDE.md / CI workflows / package scripts) and include the result in the
   re-report.

Anything held back as too risky goes in the re-report as flagged, not silently
dropped.
