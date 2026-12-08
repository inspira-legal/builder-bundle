# Front: contract, the diff against the spec that specified it

Available only when a spec matches this branch (resolve per the plugin-root
`references/spec-state.md`: `.bb/<slug>/spec.md`). It's the one front that
can catch a diff where every line is correct and the wrong thing got built.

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
gets recorded: the spec's `## Out of scope` and `## Open`, discovery's `## Cuts`, and
`.bb/<slug>/backlog.md` when it exists. A missing behavior, a missing test or an
unhandled case that one of them names is not a finding: it goes to one closing line,
`known: <what>, recorded at <file>: "<the line, quoted>"`, and asks for no fix.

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

Cap: 8. When the spec has no `## Behavior` (a small spec that skipped the map), say
so and fall back to question 2 alone rather than inventing acceptance rows.
