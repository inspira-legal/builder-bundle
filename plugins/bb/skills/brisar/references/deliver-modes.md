# Deliver: the contract read and the record

Read by `phase-deliver.md` Step 2, after the Deliver loop (`references/deliver-loop.md`)
stopped. Two sections, each loaded when its step runs: the contract read, which this context
does because no screenshot judge can see the problem or the research; and the record, the
two sections of `design.md` the phase writes.

---

## The contract read

**Why it exists:** the loop's judges hold the screens to account: craft, copy, states, the
design system, contrast, every WCAG AA criterion. What they cannot see is whether the screens
answer **the problem and the research**. Without that confrontation design becomes opinion,
and with only half of it, design becomes a faithful execution of the wrong question.

### Inputs

- `.bb/<slug>/spec.md`: hypothesis, cuts, appetite
- `.bb/<slug>/design.md`: research, chosen direction with its five parts, base block, token limits read from source, open tension, and the medium
- `.bb/<slug>/design.md`, `## Built` plus the surfaces list in its frontmatter: the locator, `variants[]`, `states_built[]`, `states_not_built[]` and `deviations[]`
- **The loop's last screenshots** of every surface × variant, and the critic's and auditor's last returns
- **The artifact, opened through the reader for its medium** (`phase-deliver.md` Step 0.1), for values. A screenshot judges composition and **never** supplies numbers.

### What the loop already covers

A design review needs seven lenses. The loop owns four of them: visual hierarchy and the CTA,
the design system and states, copy read word by word, and computed contrast (the critic, the
auditor and `scripts/design_checks.py`). Their findings come from the loop's pool, mapped to
brisar's levels by `phase-deliver.md`. The contract read owns the other three, fidelity,
hypothesis fit and triangulation, plus the half of the copy lens that checks claims against
the research, because those need the spec and the research.

### The unit of review is surface × variant

Not surface. A surface with four variants is **four sweeps**. The deltas between them are where the
contract gets violated, because each variant hides or swaps blocks, and the swap is where a string
stops making sense.

Concretely: a coupon labelled for people coming back, shown in the variant for someone who never had
access. A headline asserting the customer's size, in the variant reached by a fallback that does not
know the size. A variant that dropped its only action, and with it the only thing that could be
measured. **None of those are visible in the default variant, and all of them ship.**

Anything you could not reach goes in `variants_unreviewed`, never silently omitted.

### Four lenses per surface × variant

Comment only when the issue is significant.

**1. Fidelity to the chosen direction**

- The direction's five parts (bet, composition, copy, rationale, risk) are the contract.
- Flag when the composition drifted, when a block the direction excluded reappeared, or when the base
  block common to all directions was broken **without a declared exception**.
- Check the `deviations[]` in the surfaces list: a recorded deviation gets judged, not rediscovered. An **unrecorded**
  one is itself the finding.

**2. Hypothesis fit**

- Read the hypothesis from the spec.
- "If a user enters this screen, does their path lead to the behavior this hypothesis predicts?"
- Flag if: primary CTA below the fold, primary action not visually dominant, unnecessary friction in
  the critical path.
- **And check the measurement**, which nobody checks: can this surface actually emit the success
  signal? A variant that cannot, by construction, is not a bug in the screen; it is a hole in the
  contract. That is a `divergence`, not a design fix.

**3. Claims against the research**

The critic reads the copy for clarity; this lens reads it against what the research found.

- **Claims against their source.** When the brief cites a number or a fact, check the string against
  it. "Join 14 thousand lawyers" where the source says "14,000 active users" is a _different
  claim_, and on a commercial surface an unsupported claim is a liability, not a rounding error.
- **Per-variant semantics**: the same string can be correct in one variant and nonsense in
  another, when the variant changes who is reading it.

**4. Triangulation, and where the contract itself is wrong**

The three questions from `phase-deliver.md`, answered explicitly:

- Does the built thing honor the research?
- Does the research honor the problem?
- Where they disagree, **who is wrong**. The design, or the framing?

When the answer is the framing, produce a `divergence`. Look specifically for: a cut the research
disproved; a success metric a variant cannot emit; two constraints in the contract that contradict
each other; a dependency the design needs and the system never promised.

The brief ran this reconciliation when it closed. **Run it again**, against the built thing, which
did not exist then.

### What the contract read produces

- **`divergence`** findings, each with what the contract decided, what you would do instead,
  and the argument. The loop never fixes one.
- **`blocker` or `significant`** findings on the artifact, when the hypothesis or a claim
  fails and the fix is in the screen. When the cap leaves rounds, they join the next round's
  fix groups as findings of this context; otherwise the record lists them open.
- **The triangulation verdicts** for the frontmatter.

Order the record **by gravity**, and mark which items change **contract or data** versus which
are corrections to the artifact. Those are different conversations with different people, and
mixing them buries the expensive ones.

### At least 1 specific piece of praise

Not cheerleading. Information. Identify 1 decision that worked and say _why_, so the builder
maintains that pattern.

---

## The record

### `.bb/<slug>/design.md`, section `## Design review`

Write it for someone who is **not** a designer too: expand an internal pointer on first use,
gloss a design concept in 5–10 words. A review nobody can read changes nothing.

```markdown
# Design review: <project>

> Generated by /bb:brisar's Deliver phase on <ISO date>
> Confronted against: **problem** (.bb/<slug>/spec.md) × **research**
> (.bb/<slug>/design.md) × **built** (<medium>)
> Appetite: <small|medium|large>. Review rigor proportional
> Read through: <files | preview | Paper/Figma/Pencil MCP>
> Loop: <N> rounds, cap <2 | n | none>, critic's last verdict <recapture | fix | ship>
> <the degraded banner, when any part of the loop ran degraded>

## Summary

- Surface × variant reviewed: <N>, <list>
- Not reached: <list, or "none">
- Blockers: <N> · Significants: <N> · **Divergences: <N>** · Minors: <N>
- Lenses skipped: <list with reason, or "none">
- Goals: <N> of <M> achieved, <each deferred or build only goal, with its ground>
- Refused: <N>, each in "Refusals" below
- Ready to merge: yes | no | only after the blockers

## Triangulation

| Question                                 | Verdict                     | In one line |
| ---------------------------------------- | --------------------------- | ----------- |
| Does the built thing honor the research? | aligned/partial/misaligned  | <reason>    |
| Does the research honor the problem?     | aligned/partial/misaligned  | <reason>    |
| Where they disagree, who is wrong?       | nothing/design/framing/both | <reason>    |

## What changes contract or data (read this first)

Items that do **not** get resolved by editing the screen: they need a product decision, new data,
or a change in the spec. In order of gravity.

| #   | Where | What is wrong | Severity |
| --- | ----- | ------------- | -------- |

## Divergences: where I disagree with the contract

They don't block. Each one is a decision of yours.

### [divergence] <short title>

- **The contract decided:** <what the brief or the spec settled, in your own words>
- **I would:** <the alternative, concrete>
- **Why:** <the argument: research evidence, observable consequence, or an internal conflict in
  the contract. Without this, it is a preference and it stays out.>
- **If it holds:** <what changes, the spec first, then the screen>

## The loop

| Round | Kind | Ran / carried | Goals achieved | Open (High / Medium / Low, a11y) | Fix groups (rode) |
| ----- | ---- | ------------- | -------------- | -------------------------------- | ----------------- |
| 1     | full | <n> / 0       | <n> of <m>     | <counts>                         | <n> (<n>)         |

Trend: <open per round, first to last>.

## Build against the mockup (a build checked region by region only)

| Region | Status                         | Build crop | Mockup crop |
| ------ | ------------------------------ | ---------- | ----------- |
| header | match / missing / contradicted | <path>     | <path>      |

## Refusals

Every row of `<loop folder>/refusals.md`, with its quoted reason.

## Carried to the build

Each build only goal and each check not reachable on a canvas, with its ground.

## By surface × variant

### <surface_name> · <variant>

#### Fidelity to the chosen direction

<sentence: honors/drifted + what, in 1 line>

#### Issues

##### [blocker] <short title>

- **Where:** <component/section · file:line, or board/frame>
- **Problem:** <1-2 sentences>
- **Why it matters:** <observable impact>
- **Suggestion:** <concrete action>

##### [significant] <short title>

- **Where:** ...
- **Problem:** ...
- **Suggestion:** ...

##### [minor] <short title>

- <brief, in 1 line>

#### What went well

- <specific decision>, why: <the reason to keep this pattern>

## Copy: text findings

| Variant | String | Problem | Suggestion |
| ------- | ------ | ------- | ---------- |

## Contrast: computed

From the auditor and `scripts/design_checks.py`, never estimated.

| Element | Color / background | Contrast | Minimum | Fix |
| ------- | ------------------ | -------- | ------- | --- |

A failure that repeats across every variant goes in **once**, marked **systemic**, it is a token
choice, not a board mistake.

## Neighborhood (minor issues grouped: non-blocking)

- <item>
- <item>

## Final decision

<ready-to-merge | fix-blockers-first | run-more-rounds | re-prototype | run-/bb:challenge-if-the-hypothesis-is-fragile>

<the `Design:` line, when the surface is built in code and goes to a pull request>
```

---

### `.bb/<slug>/design.md`, section `## Accessibility`

Written from the auditor's last return (`bb-a11y-auditor`), every round's findings pooled by
the loop. The criteria and the four priorities are
`<plugin-root>/skills/review/references/front-a11y.md`. When the contrast table of the design
review already carries a pair, reference it instead of restating the row: the design review
reports it as a token choice, this section as the compliance record.

````markdown
# Accessibility: <project>

> Generated by /bb:brisar's Deliver loop on <ISO date>
> WCAG target: AA · rounds: <N> · target kind: running page | code | canvas

## Status

- WCAG AA: pass | fail | partial | not-assessed
- Open: Critical <N> · Major <N> · Minor <N> · Enhancement <N>
- Unreached: <each check with why, "not reachable on a canvas" included, or "none">

## Open findings

| #   | Where | WCAG criterion | What fails | Who it blocks | Priority | Fix |
| --- | ----- | -------------- | ---------- | ------------- | -------- | --- |

## Closed by the loop

| #   | WCAG criterion | Closed in round | Evidence |
| --- | -------------- | --------------- | -------- |

## Its frontmatter

```yaml
---
wcag_aa_status: <pass|fail|partial|not-assessed>
blockers: [<id1>, <id2>] # open Critical and Major findings
---
```
````

`partial` is the honest status of a canvas: the live keyboard walk, the accessibility tree and
behavior over time are not reachable there, and they ride to the build. `not-assessed` holds
only when the auditor never ran, under the degraded banner.

---

**Mental recap before closing the phase:**

- The loop ran, and its last round, refusals and trend are in `## Design review`.
- The contract read added its divergences and triangulation.
- `design.md`'s frontmatter carries `design_review`, `wcag_aa_status` and `blockers`.
- End at the Step 3 gate of `phase-deliver.md`, which **invokes** `/bb:spec`.
