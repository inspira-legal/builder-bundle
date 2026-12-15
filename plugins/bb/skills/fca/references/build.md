# Build an FCA

Read this when the mode is build: a deviation, an incident or a recurring problem to explain.
The steps run in order, the value lens in `value.md` runs through all of them, and the
report keeps the format in `report.md`.

## Step 0: decide whether it is worth an FCA

- **It is worth one** when the deviation is material (a reference: 5% or more of the target),
  when it repeats, when it is an incident, or when it changes a strategic decision. One of the
  four is enough. A result _above_ the target qualifies too: the FCA then explains what to
  repeat.
- **It is not worth one** when the variation is 1–2% or sits inside the normal noise of the
  indicator. Suggest a follow up note instead. When the person asks for the FCA anyway, write
  it, and put the materiality caveat right under the Fato.
- **Noise or deviation.** Say which of the two tests you used:
  - The _control chart_ (the process's own mean ± 3σ) needs a long series, around 15–20 points
    with the same metric definition. It compares the process with itself.
  - With few points and a proportion (a rate, a %), use the _test against the target_: the
    binomial limit around the target, `meta ± 3·√(meta·(1−meta)/n)`. It compares the process
    with the goal.
- **A target with its own rule** (it excludes holidays, a recess, a segment): apply the rule
  before you measure the deviation. When the rule is ambiguous, write the reading you used
  under "Premissas e lacunas" and make "settle the rule" an action.
- **Several problems at once:** one FCA per Fato. Rank them with _GUT_ (gravity, urgency and
  trend, 1–5 each) or a Pareto, and do the first.

## Step 1: write the Fato, with no cause

Answer what, how much, when, where and how. Leave "why" out of this step: a cause written here
steers the whole analysis.

| Field  | Question                                          | Example                                     |
| ------ | ------------------------------------------------- | ------------------------------------------- |
| O quê  | Which indicator or result moved?                  | Revenue from the partner channel            |
| Quanto | Target against actual, the absolute and the % gap | R$ 420 mil against R$ 500 mil (−16%)        |
| Quando | The period, and since when                        | October; falling since August               |
| Onde   | The slice that moved, and the slice that did not  | Only the South region; the others on target |
| Como   | The shape of the deviation                        | Gradual, about 5% a month; not one event    |
| Fonte  | Where the number comes from                       | Billing report, pulled on `2026-11-03`      |

The example is invented, to show the shape. "Sales are weak because the team lost motivation"
is a bad Fato: it holds an opinion and a cause, and no number.

**An incident** (a client, a bug, a complaint) compares _expected against what happened_
("asked for a brief with three attachments, got one that never read them"), and its "Quanto"
is frequency and reach: how many cases, how many users or clients, since when. Its materiality
comes from recurrence and impact, not from a % of a target.

Stay neutral: the track record of whoever owns the result does not soften the Fato. Check
each claim against a number that confirms it or refutes it.

**Tools that help you see the Fato**, when the data exists:

- **Stratification or Pareto:** where the deviation concentrates (by region, product, client,
  type). The "Onde" is often half the answer.
- **Check sheet:** count occurrences by category when nobody has organized the data yet.
- **Histogram:** see the distribution when the mean hides the problem.
- **Control chart:** separate noise from a real deviation (step 0).
- **Flowchart or SIPOC:** find the step of the process where the deviation shows up.

## Step 2: reach a root cause you can act on

1. **List every candidate cause.** There is usually more than one, and the Fato goes away only
   when all of them are handled. For a problem with many causes, open an _Ishikawa_ on the 6M
   (method, people, machine, material, measurement, environment). In product and software,
   read them as process, people, system or tool, input data, instrumentation, and context
   (market, client, season).
2. **Run the 5 porquês on each relevant cause.** Ask "why?" until you reach something the team
   can act on and control. Five is a reference: the root usually shows between the third and
   the fifth. Each answer is a claim someone can check, never another question or an opinion.
3. **Run the elimination test.** For each cause, ask: "without it, would the Fato still
   happen?". When the answer is yes, the cause does not explain the Fato alone. Look for the
   other one.
4. **Record concurrent causes.** Two causes that only produce the Fato together (no time and no
   skill) are both recorded, and both get an action.
5. **Attach the evidence.** Every root cause carries the data behind it and a status:
   `confirmada` (evidence or a test) or `hipótese` (plausible, still unchecked, so the plan
   checks it). When the data shows _where_ the problem is but not _why_, split the status:
   `onde: confirmada · porquê: hipótese`. A _scatter plot_ helps when the suspicion is "X moves
   Y" and both variables have data.
6. **Rank the causes** when more than one root remains: a Pareto (how much of the deviation each
   explains) or GUT.
7. **A measurement cause** (a metric badly defined, a ruler that mixes noise with deviation,
   sources that disagree) goes in as a cause when it distorts the reading of the Fato or blocks
   checking the action, even when it does not explain the deviation. Say so in its elimination
   test.

Stop the chain at the right place. The first "why" is usually a symptom. A cause that blames a
person ("so and so made a mistake") hides the process that let the mistake through. A "why"
has to follow from the one before it. A cause nobody controls (the market, the weather) is not
a root: go one level down and ask what on our side let it hit us.

## Step 3: plan one or more actions per root cause

Every action points at a cause (C1, C2). An action with no cause is noise, except a
`validação`.

- **The type:**
  - `contenção` acts on the effect: it softens the Fato now and does not stop it coming back.
  - `corretiva` acts on the cause, usually by changing a process.
  - `validação` collects the evidence that confirms or drops a `hipótese`.
  - Containment alone does not close an FCA.
- **The filter**, before an action enters the plan:
  - **Fit:** does it solve the cause?
  - **Need:** is there a cheaper measure with the same effect?
  - **Proportion:** does the gain pay for the cost? The gain is the value the action
    recovers, and the plan is ordered by value ÷ cost (`value.md`).
- **5W2H on every action.** The plan's columns carry it:
  - **O quê** is the action.
  - **Causa** is the "why" of 5W2H: which cause, never "why it matters".
  - **Quem** is one named owner, never "the team", with support in parentheses. A suggested
    name carries "a confirmar".
  - **Quando** is a calendar date, never "two weeks after the go ahead".
  - **Onde** is where it happens.
  - **Como** is how the action gets done. The measurement belongs to the Resultado.
  - **Quanto** is the cost or effort. Unknown is "a estimar", never a guess.
- **Many people involved:** name the RACI (responsible, accountable, consulted, informed) only
  for the actions that cross areas.
- **A `hipótese` cause** gets a `validação` first, dated before the correction.

## Step 4: close with the Resultado

The FCA does not close without this step. Define:

- **The metric that checks it**, usually the Fato's own indicator, with its baseline and
  target. It measures value, not delivery (`value.md`).
- **The check date**, and who checks: the benefit owner.
- **The effectiveness rule:** what counts as solved, and what reopens the FCA.
- **A before and after control chart**, when there is a series: it shows whether the process
  moved to a new level or got lucky.
- **What happens next.** When it worked, standardize it (a process, a checklist) so it does
  not depend on memory. When it did not, go back to step 2: the cause was wrong.

## When to leave a tool out

A quality tool comes in only when it changes the conclusion or the ranking. An Ishikawa for a
problem with one cause adds nothing, and a Pareto of three items is one sentence. When in
doubt, leave it out and name under "Premissas e lacunas" what would be worth measuring.
