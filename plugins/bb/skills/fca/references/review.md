# Review an FCA

Read this when the mode is review: an FCA that already exists, written by anyone. The review
checks it against the method in `build.md`, the value lens in `value.md` and the format in
`report.md`.

## How to answer

Give each item ✅, ⚠️ or ❌, with a short reason and the fix. A report with several FCA blocks
gets one checklist, which names the block that breaks the rule. Close with the verdict
(ready, adjust, redo), the strengths that should stay, and the three fixes that change the
quality most.

## The checklist

The items follow the order of the report.

**Structure**

- Does each block hold one Fato, or does it mix distinct Fatos or mechanisms?
- Does the report agree with itself? Look for updates that contradict the porquês, a task with
  different statuses in different places, and sums that do not add up.
- Does it keep the format of `report.md`: the sections, the columns, the cause block?

**Fato**

- Does each number carry a comparison (target against actual, before against after, or
  expected against what happened), a period and a source beside it?
- Is it free of opinion, adjectives and an embedded cause?
- Does it say where the deviation happens, and where it does not?
- Is the deviation material, or noise inside the normal variation?

**Causa**

- Did the chain reach something the team controls, or stop at a symptom?
- Does each porquê follow from the one before it?
- Were several candidates raised, and did each pass the elimination test?
- Were concurrent causes handled?
- Does each root cause carry evidence, or the `hipótese` mark?
- Does it blame a person instead of a process?

**Ação**

- Does every action point at a root cause, or carry the `validação` type?
- Does every action have a type, with at least one `corretiva` beyond containment?
- Does every action have one named owner and a calendar date? A group or a role is ❌; a name
  marked "a confirmar" is ⚠️.
- Does the Causa column name the cause, and does "Como" say how it gets done rather than how
  it gets measured?
- Does it pass the fit, need and proportion filter?
- Does a `hipótese` cause get its `validação` before the correction?

**Value**

- Does the report say the value at stake, in the unit of the goal it serves?
- Is the plan ordered by value ÷ cost, with the upkeep cost counted and what not to do
  written down?

**Resultado**

- Is there a metric that checks it, a check date and an effectiveness rule?
- Does that metric measure value rather than delivery, and does the check name the benefit
  owner and read whether the benefit held?
- Does it plan to standardize on success, and to go back to the cause on failure?
