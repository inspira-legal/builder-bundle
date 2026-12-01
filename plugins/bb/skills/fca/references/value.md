# The value lens

Read this in both modes. It is the value lens of a _value management office_ (VMO), applied to
one FCA: every report says how much value the deviation puts at stake, and whether the plan
gets that value back. An analysis that does not say the value at stake cannot rank anything.

The lens changes what goes into the fields of `report.md`, never its format. It adds no
section, no column and no action type.

## The four pillars

The pillars run in this order: the goal, the value at stake, the ranking, and the check.

### 1. Name the goal it serves

Name the business goal the deviation hurts: a team target, retention, revenue or account
expansion, a cost, the trust of the people who rely on the answer. When no goal fits, say so:
the deviation may not be worth an FCA.

### 2. Put the value at stake in business units

Translate the deviation into _reach × intensity × duration_, in the unit of the goal:

- **People or accounts** hit, and the points of the target metric that moves.
- **Revenue at risk** (licenses, the account's monthly revenue, a contract), when a price is
  known. Say whether the figure is the exposure ceiling or the expected loss: they are
  different numbers.
- **Cost:** money per run × volume, and the hours the team spends on workarounds or support.
- **Risk:** a wrong answer given with confidence, exposed data, a strategic client in the
  middle of a negotiation.

When the goal is already a proxy metric (a retention or recurrence rate), people and points
are enough. Translate into revenue or cost too when an action has a variable cost, such as
AI per use or recurring hours: without it, the proportion filter cannot close.

Without data or a price, give the order of magnitude marked `(estimada)` with the arithmetic
written out, or describe the value in words, marked as such. Never a made up number. To
translate, you can check the denominators (the base, the volume, the price) at their source,
in review mode too.

### 3. Rank by value over cost

- Order the actions by value recovered ÷ cost, a simple return on investment.
- When an action creates something that needs upkeep (an alert, a dashboard, a process, an
  integration), count the cost of keeping it, its _total cost of ownership_, not only the cost
  of building it.
- Write what to stop, postpone or not do. A low value action dropped on purpose is a decision;
  one dropped by omission is waste.
- Compare levers, not only fixes. Sometimes raising a group that already does well recovers
  more value per cost than fixing the group that does badly. A lever that does not act on a
  root cause stays out of the plan: it goes under "Premissas e lacunas" as a recommendation,
  or becomes an analysis of its own.

### 4. Check the value, and who owns it

- **A value metric, not a delivery metric.** "The job is enabled" is a delivery. "The
  routines run on time and people read the result" is value. The check measures the outcome
  for the user or the business.
- **The benefit owner** answers for the value coming back. It can be someone other than the
  person who runs the action.
- **Three checks:**
  - **Before:** the baseline.
  - **During:** an early signal that shows whether it is moving.
  - **After:** the benefit happened and held, for example four weeks later. When the target's
    window closes first (a recess, the end of the year), read the hold in the first valid
    periods after it.
- A benefit that did not happen, or did not hold, reopens the FCA.

## Where it goes in the report

| Field of `report.md`     | What the lens puts there                                                                                                                                 |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Em 3 linhas**          | the value at stake, next to the Fato's number                                                                                                            |
| **Quanto** (Fato)        | the measured unit (people, points); a revenue estimate moves to "Premissas e lacunas" when the cell grows long                                           |
| **Plano de ação**        | rows ordered by value ÷ cost; one sentence under the table with the value each action recovers                                                           |
| **Quanto** (each action) | the cost, with the upkeep cost when the action creates something to maintain                                                                             |
| **Resultado**            | the value metric; "Checagem: <data>, por <dono do benefício>", with who prepares the reading when it is someone else; an Eficácia that requires the hold |
| **Premissas e lacunas**  | the estimates and their arithmetic, the levers left out of the plan, what to stop or not do                                                              |
