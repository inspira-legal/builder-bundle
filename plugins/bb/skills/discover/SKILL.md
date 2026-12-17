---
name: discover
description: Frames a product problem before anyone designs a solution. Who feels the pain, the hypothesis, how success shows, and whether it is worth building at all, written to a discovery.md for the spec. Use when someone says "qual problema a gente está resolvendo", "vale a pena construir isso", "enquadra esse problema", "o que a gente corta pra caber", "prioriza essas features", "tenho uma dor mas não sei a solução", "what problem are we solving", "is this worth building", "frame the problem". Not for designing the solution (use /bb:spec) or stressing a thesis already formed (use /bb:challenge).
license: MIT
metadata:
  author: Athena Briana - github.com/athenabriana
  version: 2.6.1
---

# Discover

`<plugin-root>` is `${CLAUDE_PLUGIN_ROOT}`: use that directory wherever this skill or a page it
reads writes `<plugin-root>`. Before the first step, run
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/sync_instructions.py"` once: it keeps
`~/.claude/BUILDER-BUNDLE.md` in step with this version, and when it prints `no-profile`,
offer `/bb:profile` once at the end (`<plugin-root>/references/bb-config.md`).

Run the whole first diamond: get the **problem** sharp, then decide **what
survives to design**. Framing the wrong problem crisply still ships the wrong
thing. This is the lowest-cost moment to catch that. The output is
`.bb/<slug>/discovery.md`, the record `/bb:spec` reads as upstream intent.

Two phases, each with its own reference, load only the one that's running:

| Phase                      | What it settles                                                                                                       | Reference             |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------- | --------------------- |
| **1. Frame** (o problema)  | problem, who & impact, hypothesis, success signal with baseline and target, the OKR, appetite; each confidence-tagged | `references/frame.md` |
| **2. Fit** (what survives) | worth building? what to cut, in what order, the hypothesis hardened from baseline to target within a timeframe        | `references/fit.md`   |

## Entry decision

Read the invocation and any existing `discovery.md` before asking anything:

- **Fresh pain or idea** → full pipeline, Phase 1 then Phase 2.
- **`discovery.md` already carries `## Problem` / `## Hypothesis`** (an earlier
  discover run, or written by hand. The lowercase `## problem` / `## hypothesis`
  counts the same) → echo the trio in one line and go straight to Phase 2.
- **A specific fit ask** ("what do we cut", "prioritize this", "is it worth building")
  → Phase 2, that mode only; if no framed problem exists, suggest Phase 1 once
  (non-blocking) and note `ran without a framed problem` in `## Fit` if declined.
- **`discovery.md` already complete** (all four sections) → confirm whether this
  is an audit/re-run before re-asking anything.

## Interview discipline (both phases)

- **Draft-first, never an interrogation.** Develop best-guess values from the
  one-liner and the codebase/context, mark them as guesses, and bring something
  to react to.
- **Anything expecting an answer goes through `AskUserQuestion`** (rationale in
  the plugin-root `references/handoff-gate.md`). **At most 2 questions per turn** (more turns it
  into a form, and forms get form-shaped answers), each with concrete options
  and your lean. Decide the obvious yourself. In a front (a session `/bb:orchestrate`
  opened), every question, the gate included, goes through
  `<plugin-root>/references/front-contract.md` instead of a local dialog.
- **Echo before advancing.** One line after each turn ("Recebido. Problema: X,
  hypothesis is Y.") so a misread surfaces in seconds, not in sprint three.
- **Confidence-tag everything** `[low | med | high]`; **skip with a reason,
  never a silent blank** (`skipped: <reason>` is information; a blank is debt).
- **Vagueness is data.** Clarify once; if still fuzzy, accept at `low`
  confidence and move on. Where you'd be guessing at a fact (market size,
  competitors, prior art), check (codebase, then docs, then web) and tag what
  you find. A number the company's own usage data can settle gets the measurement
  offer in `references/frame.md`.

## Capture (on disk)

Both phases accrete the same document, resolved per the spec-state contract
(plugin-level `references/spec-state.md`): `.bb/<slug>/discovery.md`. It is the
only file discover writes; `spec.md` next to it belongs to `/bb:spec`, and
discover neither creates nor edits it. Generate `<slug>` as a short kebab name for
the problem area; if the file exists for a _different_ idea, suffix it (`-2`) or
ask; never overwrite another record.

The file opens with its own frontmatter, so a later session knows what it holds
without reading the body:

```yaml
---
slug: <kebab-slug> # matches the dir name
created: 2026-08-20 # YYYY-MM-DD, set when the record is first written
phase: frame | fit | done
verdict: build-mvp | validate-first | pivot | persevere | shelve # omitted before Phase 2
---
```

Section formats live in each phase's reference.
Keep deferred ideas as plain bullets marked _revisit_, never checkboxes, so the
task selector never mistakes them for work.

## Handoff gate

End with one `AskUserQuestion` per the plugin-level `references/handoff-gate.md`.
Lead with the pick the fit verdict supports: `next_action: build-mvp` → spec;
`validate-first` or low confidence → challenge; design-led work → brisar.

```
question: "First diamond closed. Problem framed and fit decided at .bb/<slug>/discovery.md. Where do we go?"
options:
  - "Spec it (Recommended)". I run /bb:spec now: I design the solution on top of the problem and the fit.
  - "Design". I run /bb:brisar: visual direction and prototyping for design-led work.
  - "Challenge it". I run /bb:challenge: I stress the thesis before investing in the build.
  - "Stop here". The record stays saved; pick it back up with /bb:spec or /bb:discover.
```

When the baseline stayed `skipped` for a reason other than `not-instrumented`, and the
company has a `data` document, the gate offers **"Measure the baseline"**: I run
`/bb:measure` on the success signal, its reading lands in `.bb/<slug>/measure.md`, and
`/bb:spec` seeds the baseline from it. It takes the slot of the option the verdict supports
least, keeping four: **"Challenge it"** for design-led work, **"Design"** for the rest.

When the fit verdict is `shelve` or `pivot`, there is nothing to hand off;
record the verdict with its evidence and stop (a pivot points back to
`/bb:discover` with the reframed problem).

## Edge cases

| WHEN                                             | THEN                                                                               |
| ------------------------------------------------ | ---------------------------------------------------------------------------------- |
| slug exists for a different idea                 | suffix `-2` or ask, never overwrite                                                |
| `.bb/<slug>/spec.md` already exists              | left untouched: discover writes `discovery.md` and `/bb:spec` reads it             |
| answer still vague after one clarification       | accept at `low` confidence and move on                                             |
| a field can't be answered                        | record `skipped: <reason>`                                                         |
| fit asked with no framed problem                 | suggest Phase 1 once; if declined, proceed and note `ran without a framed problem` |
| hypothesis closes with no frame capture          | draft baseline and target in the fit itself, or skip each with a reason (`fit.md`) |
| a size or a baseline is a `low` confidence guess | offer `/bb:measure` on that question when a `data` document exists (`frame.md`)    |
| the company has a `metrics` document             | propose the hypothesis, the OKR and the success signal together (`frame.md`)       |
