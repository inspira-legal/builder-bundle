# Against the spec: did the feature hit its target?

Read this when the request names a feature with a spec, or asks whether a feature hit its target.
The spec's `## Metric` already says what success looks like, in the team's own words, so the
measurement starts there instead of from a blank question. The section's shape belongs to
`<plugin-root>/skills/spec/references/spec-format.md`, `## The Metric section`; this file says how
to read it as a measurement plan.

## Find the spec

The spec lives at `.bb/<slug>/spec.md` in the repository the feature was built in. Match the
feature the person named against the slugs and the titles there. When more than one fits, or none
does, ask which one, with the candidates as options. When the person names no feature and the
session is already on a spec, take that one and say so in one line.

## Read the block

| line        | what it gives the measurement                                                |
| ----------- | ---------------------------------------------------------------------------- |
| `Metric:`   | the one measure, and how it is read: the query's definition                  |
| `Baseline:` | the reading before the landing, with its provenance: the point of comparison |
| `Target:`   | where it should land and within which timeframe: the bar and the window      |
| `okr:`      | the OKR it serves: read the `metrics` document for its official definition   |
| `Events:`   | the table of events, or `none` and why: the inventory's first list           |
| `Funnel:`   | the steps in order, when the metric is a conversion: the funnel to measure   |
| `Key:`      | the library key of the metric, when the company serves one: the first call   |

- **The `Metric:` line is prose.** Turn it into a definition before writing a query: who counts,
  what they do, over which window, against which denominator. Write that definition at the top of
  the query file, so the person can check the translation.
- **A target with no timeframe has no window.** Say so, and measure the window since the landing
  until the last closed week.
- **The landing date** comes from the inventory, not from the spec: the first day the table's
  events fire for customers. A spec does not know the day it shipped.
- **`Baseline: skipped: <reason>`** means nothing measured it before. Measure the baseline first,
  over the window before the landing, and say it is the first reading.
- **An `okr:` line** names an official metric: its definition in the `metrics` document wins over a
  paraphrase in the spec, and a difference between the two is a caveat in the answer.
- **A `Key:` line** names the metric in the company's library. When the `data` document names a
  data server and it is connected, query that key first, for the window the target names, and read
  the definition that comes back. Its note says whether the key counts the same as the `Metric:`
  line: when it does not, say the difference beside the number, and take the rest of the
  measurement (events, funnel) through the guard. With no server connected, or no `Key:` line,
  measure from the `Metric:` line as above.
- **`Events: none`** leaves the inventory without a first list: build it from the behaviors the
  spec describes and the events the code emits for them.

## Read the events table

Each row is an event the feature promised to emit. The inventory runs over every name in the
table, and each row gets one of three readings:

- **fires as planned**: it fires, from the landing on, with the payload the row lists;
- **fires differently**: a field missing or a value the row did not plan, which is a measurement
  gap to number in the answer;
- **does not fire**: a caveat that limits what the measurement can say, never a zero.

When the table carries an `activation` column, read the decisions the spec planned against the
activation list as the catalog has it today (`activation-list.md`). A row planned `yes` that the
catalog does not mark, or the reverse, is a gap to number in the answer: the feature counts toward
the company's active people differently from what the spec promised.

## Measure the funnel

When the block carries a `Funnel:` line, measure those steps in that order. When the project
declares the same funnel where it declares its events (`EVENTS.md`'s `## Funnels`, or the catalog
the `usage` document names), measure the declared one and say whether the two still match. Count
the people at each step who also reached the step before it, in the window, and give each step's
share of the first one. This shape takes each person's first time at each step:

```sql
WITH steps AS (
  SELECT person_id,
         MIN(IF(event_name = 'STEP_1', event_time, NULL)) AS s1,
         MIN(IF(event_name = 'STEP_2', event_time, NULL)) AS s2,
         MIN(IF(event_name = 'STEP_3', event_time, NULL)) AS s3
  FROM `EVENTS_TABLE`
  WHERE event_time >= TIMESTAMP('START')
    -- the filters of the data document
    AND event_name IN ('STEP_1', 'STEP_2', 'STEP_3')
  GROUP BY 1
)
SELECT COUNT(s1) AS step_1,
       COUNTIF(s2 >= s1) AS step_2,
       COUNTIF(s3 >= s2 AND s2 >= s1) AS step_3
FROM steps
```

When the `data` document names the company's dashboard, give its link beside the funnel: a
funnel the catalog declares is often already drawn there.

## The answer

Open with the reading against the target, in one sentence: the number, the target, the window and
the denominator. "73 of 210 teams with the feature (35%) shared a board in the 4 weeks since the
landing, against a target of 40%." Then:

1. **The verdict**, one of three: hit, missed, or too early to read (the window has not closed, or
   the events do not fire yet). Never a verdict the data does not carry.
2. **How it moved**: from the baseline to now, and the week by week series when the window has
   five weeks or more.
3. **The events table, read**: the rows that fire as planned, differently, or not at all, and the
   funnel step by step when the block has one.
4. **What changes for the product**, and the caveats, as `method.md` closes every answer.
5. **The documents read**: the key and the title of each company document the answer used, and
   the version of the activation list when the answer counted it.
