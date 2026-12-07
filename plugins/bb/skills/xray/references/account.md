# The account timeline

Read this when Step 0 answered "a use". The question is the story of an account: why it left,
whether it is at risk, how a renewal or a trial went, what the account does with the product. The
pattern is **two lanes on one time axis**: what the product did with the account (use and
failures, from the warehouse) and what the account said and the team did (from the voice
sources). An exit almost always shows in the gap between the two.

## Step 1: the window and the people

The window is the account's whole life: from the sale or the first login to today, or to the
outcome. Read it in one `db_read.py` pass over the event table, filtered by the account id inside
the query, aggregated by **day** and
**event type**, and keep the internal people out. Separate the decider from the rest, as
`sources.md` states.

## Step 2: the fields per week

These fields are the same on every run, so two accounts and two runs compare. Compute each one in
the query, grouped by week (Monday to Sunday, local time), so no row per person leaves the
warehouse.

| field               | what it counts                                                       |
| ------------------- | -------------------------------------------------------------------- |
| seats               | the seats the account pays for that week                             |
| active people       | people with one activation event or more, against the seats          |
| recurrence          | of the people active the week before, the share active this week     |
| platform recurrence | the same rate for the whole product's client accounts, the same week |
| requests            | messages or requests sent                                            |
| concentration       | the share of the week's requests sent by the busiest person          |
| decider active      | whether the decider fired an activation event that week              |
| failures seen       | the failures the person saw, by type, after the false positive step  |
| idle seats          | seats with no activation event since a date                          |

## Step 3: what they use

This is the field set that shows how the product fit into the account's routine. Keep it whole on
every run.

- **The unit** is the conversation, or the session of the product's main surface.
- **One type per conversation**, read from metadata only and never from what was written. Assign
  the first type that matches, in this order:
  1. **Output**: the conversation produced an artifact (a draft, a document, a template opened).
  2. **Guided flow**: it ran a guided step (a research with sources, a wizard).
  3. **Input**: it carried an attachment.
  4. **Question**: none of the above.

  The events that mark each type come from the activation list and the `service` documents. A
  type with no event that marks it is left out of the mix and named as a gap.

- **Per type:** the share of conversations, the conversations, the people, and the artifacts
  produced.
- **Who stayed and who stopped.** Stayed is active in the last two closed weeks; stopped is active
  before them and not in them. Give each group its own mix of types, computed in the same query
  grouped by group and type. The type that holds the people who stayed is what the product became
  in the account's routine.
- **Use outside the main surface:** each feature with its own screen (case tracking, a
  dashboard), with its people and items, and the week of its last use.
- **The reading,** one sentence: what the product became for the account, and which use the
  people who left were trying.

## Step 4: the voice lane and the markers

Read the voice lane as `sources.md` states, one row per event. Add as markers the fixes and the
deploys that touched the path of a failure: they split the chart into before and after.

## Step 5: the signals to look for

Look for each one on every run, and write the ones present in the report's "Warning signs", with
their date and number:

- a failure in the first week, before any pattern of leaving;
- the decider's use falling week by week while the others hold;
- the week the team read the account as healthy while the data already showed the fall;
- a bug fixed and never told to the client;
- a warning the person worked around, and a help they never opened;
- a comparison with a competitor or a general purpose tool in the feedback;
- an exit signal read in the product (a cancellation page, an export of everything).

## Step 6: the FCA of the account

The account always closes in FCA, in the borrowed format (`SKILL.md`, "The FCA").

- **FCA 1 is the outcome:** the exit or the risk. Expected against what happened in the decider's
  use and in the recurrence, with the size from the fields of step 2.
- **FCA 2, 3 and on** are the failures that weighed, after the false positive step, in order of
  weight (GUT or Pareto).
- **The root cause of FCA 1** is one of four: **product quality**, **adoption** (they did not
  learn it or did not use it), **fit** (their case is not the product's) or **commercial**
  (price, contract, a new decider). One is the main cause, with the evidence for it and against
  it in the elimination test.
- **One cause is always non-detection:** why the team did not see it sooner. It names the day an
  alert would have fired, with which signal and which threshold, and it becomes the action for
  the next accounts.
- **The FCA and the timeline are one.** Each Fato cites the days of the timeline that show it.
  The evidence of each porquê points at a row (its date and label). The rows that hold an FCA
  carry its mark in the label (`[F1]`, `[C1.2]`). The Resultado of FCA 1 is the signal to follow,
  with its threshold and its check date.
