# Front: contract, the diff against the spec that specified it

Available when the branch has a spec or a record: the probe's `branch_spec` or
`branch_records` (`fronts.md`), resolved per the plugin-root `references/spec-state.md`.
With a spec, it's the one front that can catch a diff where every line is correct and
the wrong thing got built. With records and no spec, it skips the two questions and only
lists the gaps already recorded, below.

`.bb/` is subtracted from the diff every front reads (`SKILL.md`, step 1), and
this front is where that distinction earns its keep: the spec is the **ruler**
this front measures the diff against, never a target it reports findings about.
Read it; don't review it.

## The two questions

1. **Did it build the specified thing?** Walk the spec's `## Behavior` map. Each
   `WHEN … THEN …` row is an acceptance row: find the code that implements it and
   the test that pins it. A mapped row with no corresponding code **or** no test
   is a finding: cite the row verbatim and say which half is missing.
2. **Did it build only that?** Anything in the diff that no spec section asked
   for is scope drift: name it, and say whether it looks like a necessary
   dependency of the specified work (fine, mention once) or an unrelated ride-along
   (a finding: it belongs in its own branch).

## Also read the framing when it's there

`.bb/<slug>/discovery.md` carries `## Problem`, `## Hypothesis`, `## Fit` and
`## Cuts` (written by `/bb:discover`), and they bound the work too. A diff that
implements something `## Cuts` explicitly deferred is a finding with a strong
citation. The decision to leave it out was already made.

`.bb/<slug>/design.md` is the other record worth opening when it exists: its
surfaces and their states say which screens the journey has and which states were
built. Where a record and the spec disagree, the spec wins.

## Gaps already recorded

A gap someone already weighed and wrote down is known, not found. Read the places a gap
gets recorded, each one that exists: the spec's `## Out of scope` and `## Open`,
discovery's `## Cuts`, and `.bb/<slug>/backlog.md`, every section of it. A missing
behavior, a missing test or an unhandled case that one of them names is not a finding of
this front.

The list goes back with the candidates, because the other fronts find these gaps too and
never see the records. After the candidates, return one block, `Recorded gaps`, one line
per gap, `<what> | <file> | "<the line, quoted>"`, or `none` when the records name no
gap. The verify pass hands that block to every verifier and to the loop's round 1 judge,
which give `KNOWN` to a candidate from any front that one of its lines names
(`verify.md`, §2).

The record has to name the same gap. A line about a nearby case, or a vague "edge cases
later", covers nothing, and the gap stays a finding. A recorded gap that now breaks the
happy path is a finding anyway: the record left the work for later, it did not accept a
broken outcome.

## Finding shape

```
# | spec line cited | file:line (or "missing") | what is missing or extra | level
```

Level, per the plugin-root `references/finding-levels.md`: a missing happy path is
**Bloqueante**; a missing mapped edge, a missing test for a built behavior and scope
drift are **Sugestão**. A stylistic divergence from the spec's wording is not a
finding at all.

Cap: 8, the `Recorded gaps` block apart. When the spec has no `## Behavior` (a small
spec that skipped the map), say so and fall back to question 2 alone rather than
inventing acceptance rows.
