# Export mode: the shareable product/UX spec

Load this only when exporting. The converged spec in `.bb/<slug>/spec.md`
stays the source of truth; the export is a **rendering** of it for an audience
without the spec's context: a designer picking it up in Figma, a dev team, a
stakeholder deck. Everything below comes from the alignment already reached in
the loop; the export never introduces new decisions.

## The trio rule (hypothesis · OKR · metric)

The export carries the minimum shaping of the product team's modus operandi. The
hypothesis, OKR, and metric fields are **inseparable**. They come together or
not at all, and the rule opens exactly two exceptions: the operational measure
internal work names outlives them, kept by the No branch below, and `Connected
OKR` is omitted alone when the spec carries no `okr:` line, because that absence
is a settled answer and not a gap (its bullet under the sources below).

**Test:** "Will the user change any behavior because of this?"

- **Yes** → the four fields render together: `Hypothesis`, `Connected OKR`,
  `Expected Impact` and `Metric`, from `discovery.md` and the spec, per the
  sources below, `Connected OKR` dropping out alone when no `okr:` line
  connects one.
- **No** (internal feature, design pattern, compliance) → the product fields
  (`Hypothesis`, `Connected OKR`, `Expected Impact`) omitted entirely, no
  placeholder, no "N/A". The measure itself does not vanish with them: internal
  work's `## Metric` names an operational measure (error rate, runtime,
  adoption; `spec-format.md`), and the export renders it as the lone `Metric`
  line, so the measure the landing is judged by survives the rendering.

When the spec's `## Metric` is `skipped: <reason>`, all four are omitted whole
under the same all-or-nothing rule, the hypothesis included: the discovery's
hypothesis stays in its record, the skip's reason stays in the spec, and the
export carries neither.

### Where each field reads from

The four fields render from records already written, without asking:

- **Hypothesis**: the `## Hypothesis` section of `.bb/<slug>/discovery.md`,
  which arrives in testable form from the discover phase.
- **Metric**: the `Metric:` bullet of the spec's `## Metric` section.
- **Expected Impact**: the `Baseline:` and `Target:` bullets of `## Metric`, as
  `baseline → target`, keeping the target's timeframe.
- **Connected OKR**: the `okr:` line of `## Metric`. The spec omits that line
  when no OKR connects (`spec-format.md`), and its absence is that settled
  state, not a gap: render the other three fields, omit `Connected OKR`, and
  ask nothing.

Three rendering rules, because the audience is outside the cycle. The values
render bare: the parenthesized provenance note stays in the spec, never in the
export. A per-value skip never renders literally: where a bullet reads
`skipped: <reason>`, the export writes "not yet measured", in the impact and in
the hypothesis alike. And where the hypothesis's baseline or target disagrees
with `## Metric`'s, the spec's values win (the reversal rule in the plugin-level
`references/spec-state.md`): render the hypothesis with the spec's values.

A field genuinely absent from both records is asked for, alone, the `okr:` line
excepted (its absence is an answer, per its bullet above); the closing
"Don't invent" rule below is the single home of how asking works, and a spec
that predates `## Metric` resolves through it the same way.

## Auto-sizing the export

| Scope      | Signals                                                            | Documents                             |
| ---------- | ------------------------------------------------------------------ | ------------------------------------- |
| **Small**  | Single flow, no UI content, scope clear in 1 sentence              | `spec.md`                             |
| **Medium** | Feature with screens, UI content, 1–2 flows                        | `spec.md` + `content.md`              |
| **Large**  | Multiple flows, technical dependencies, non-trivial implementation | `spec.md` + `content.md` + `tasks.md` |

When in doubt, export the smallest set and expand on request. Name the files
`spec-<feature>.md`, `content-<feature>.md`, `tasks-<feature>.md` and write them
where the user wants them (default: alongside the spec in
`.bb/<slug>/`).

## spec.md: the definition document

Map from the spec: the opening and the free top half → context and framing;
`## Decisions` → Decision rationale; `## Out of scope` → Out of scope; `## Behavior` → Behaviors;
`## Metric` → the trio's `Metric`, `Expected Impact`, and `Connected OKR` (per the trio rule above);
the behavior map's `WHEN … THEN …` rows → Definition of done criteria. A spec written before
the rename spells those `## decisions`, `## out of scope` and `## behavior`, same sections,
mapped the same way. The framing this export opens with comes from
`.bb/<slug>/discovery.md`, not from the spec.

```markdown
# Spec: [Feature Name]

> Status: draft | under review | approved
> Last updated: [date]

## Shaping

**Problem:** [what pain, for whom, how often]

<!-- Trio below: only if the feature changes user behavior (see trio rule); internal work keeps only the Metric line. -->

**Hypothesis:** If [change], the [metric] moves from [baseline] to [target] within [timeframe], because [mechanism]
**Connected OKR:** [metric name]: [how this initiative moves that indicator]
**Expected Impact:** [baseline → target]
**Metric:** [how to measure]

## Product

- **User:** [who experiences this problem, be specific]
- **Business objective:** [what the product gains beyond the metric]

## Scope

### Included

- [behavior / flow / screen]

### Out of scope (explicit)

- [what is consciously not here and why]

## Behaviors

### Main flow

[step by step of the normal journey, from the spec's happy path]

### States and variations

[loading, empty, error, relevant edge cases, from the edge→outcome table]

### Constraints

[technical, product, deadline]

## Definition of done

- [ ] [verifiable criterion; each maps to a WHEN/THEN row]

## Decision rationale

[non-obvious decisions made during shaping and why]

## Next steps

[who needs what, in what order]
```

## content.md: canonical UI texts

Generate when UI content is involved. Drafts to guide visual exploration; final
copy is validated in the visual stage. Follow the product's voice guide when one
exists; the voice rules below are the fallback. UI copy is written in the
product's language.

```markdown
# Content: [Feature Name]

> Draft to guide visual exploration. Final copy is validated in the visual stage.

## [Section / Screen Name]

- **Title:**
- **Subtitle:**
- **Primary CTA:**
- **Secondary CTA:**
- **Body:**
- **Empty state:**
- **Error message:**
```

## tasks.md: implementation breakdown

Generate for Large scope or non-trivial technical dependencies. Render from the
spec's `## Tasks` items. Same work, table form with explicit dependencies and
verification criteria.

```markdown
# Tasks: [Feature Name]

> Implementation owner: [name]
> Critical dependency: [what needs to be ready first]

## Tasks

| #   | Task          | Dependency | Verification criterion  | Status  |
| --- | ------------- | ---------- | ----------------------- | ------- |
| 1   | [atomic task] | —          | [how to know it's done] | pending |
| 2   | [atomic task] | 1          | [how to know it's done] | pending |

## Technical decisions to confirm

- [question / validation point]
```

## Voice: copy rules (for `content.md`)

Apply the product's established voice and tone; these are the defaults when no
brand guide exists:

- **Buttons and CTAs:** verbs in the imperative present, maximum 3 words, always
  specific to the action.
- **Labels and navigation:** direct nouns, no articles, only first letter
  capitalized.
- **Empty states:** guide with a CTA. Tell the user what to do next, not just
  that nothing is there.
- **Errors:** explain what happened + what to do, empathetic tone.
- **Loading:** contextual to the operation ("Searching…", "Generating the report…").
- **Language:** active voice, present tense, numbers written out in body text.

## Handoff, shown to the user

After exporting, emit:

```
Spec exported. What to carry to each destination:

→ Visual exploration: use spec.md plus content.md as the input (Figma / /bb:brisar)
→ Implementation: share spec.md [plus tasks.md when there is one] with the team, or run /bb:spec build straight from the spec
→ Next step: [the single most important concrete action right now]
```

## Don't invent

Every field renders from the spec, from the discovery record, or from an answer
the user gave. A field neither record settles gets asked (one round, batched) or
left blank; blank beats invented.
