# Front: edges, the inputs the diff does not handle

Hunts the edge cases a diff misses, category by category. The `correctness` front reads the
diff for bugs in general; this front asks one narrower question per category: which input
that reaches this code gets a wrong outcome.

## When it runs

- **Named:** "edge cases", "what could break", "corner cases", "test the edges", "casos de
  borda", "o que pode quebrar", or `/bb:review edges`. That is a direct front ask (step 1
  of `SKILL.md`): this front alone, over the current branch.
- **Deep:** every deep run picks it with the other fronts.
- **The bug-fix intensive route:** `/bb:bug-fix` names it beside deep.

It runs on the current branch only. An external PR does not offer it, since reading the
callers needs a checkout. An ask with no diff (a plan, a feature not built yet) is not this
front's: the same table below is what `/bb:spec` walks for its `## Behavior` rows.

A standard run leaves it unoffered, since `correctness` already covers edges at that depth.

## The categories

Walk each one. Keep only those the diff can reach, and name the dropped ones in the stats
line.

| category                | look for                                                             |
| ----------------------- | -------------------------------------------------------------------- |
| cardinality             | empty, zero, one, many                                               |
| boundaries              | min and max, off by one, inclusive or exclusive, negative            |
| bad input               | null, missing field, wrong type, malformed, whitespace only          |
| duplicates and ordering | the same item twice, unsorted input, stable order expected           |
| concurrency             | two writers, retries, double submit, idempotency, lost update        |
| time                    | timezones, DST, clock skew, expiry, leap days, end of month          |
| i18n                    | unicode, emoji, RTL, combining marks, locale formats, case folding   |
| auth and tenancy        | no permission, expired session, another tenant's id, role change     |
| partial failure         | timeout, network drop, half written state, dependency down, rollback |
| scale                   | large input, size limits, pagination edges, rate limits              |
| state transitions       | invalid transition, re-entry, cancel mid flow, repeat after success  |
| compatibility           | old data, missing migration, old client, renamed or removed field    |

Read what the code already does at each edge first: a constraint the database enforces is
an outcome nobody has to invent.

## Resolve the reach

Read each touched function open, then list its callers (`git grep`). The callers decide
which inputs can arrive, so every candidate names the caller its input comes through.

## The slices

Split the reachable categories into 3 or 4 slices, one finder each
(`subagent_type: "bb:bb-review-finder"`). A typical split:

1. cardinality, boundaries, bad input, duplicates and ordering;
2. concurrency, partial failure, state transitions;
3. time, i18n, scale;
4. auth and tenancy, compatibility.

Cap: **8 candidates per slice**. Each carries `file`, `line` (where the wrong outcome
happens), the category, a concrete input, the caller it arrives through, and what the code
does with it.

## Proof

Every candidate goes through the verify pass as a `correctness` candidate does
(`verify.md`). A finder may prove a case itself with one throwaway check in the session's
scratchpad, only when it runs in seconds with no build and no service, and puts the command
and its output in the scenario. An expected outcome nobody decided is not a finding: it
goes to the goals of the change as an open question (`loop.md`, "The goals").

## Finding shape

```
# | file:line | category | input (via caller) | what happens now | expected | suggested fix | verdict
```

A Bloqueante ships a broken outcome for a reachable input; everything else worth saying is
a Sugestão (`<plugin-root>/references/finding-levels.md`). A case on code the diff did not
touch is a Sugestão flagged pre-existing.
