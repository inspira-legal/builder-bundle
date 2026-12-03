# The xray report

This is the format of `.bb/<account>/xray.md`, one template per mode. Keep the sections in this
order and the fields of each table: two accounts, or two runs on the same account, compare only
when the report has the same shape. Write it in the language the person speaks; the FCA keeps the
Portuguese section names of its own format. The report carries no email, no name and no id: a
person is `user_N` or a role, and evidence cites the query file in `xray-sql/` and the timeline
row.

## The scales

Each scale below is fixed, so the same account reads the same way on two runs.

**Status of an account.** The thresholds are defaults; when the `metrics` document sets the
company's own, use those and say so in the header.

| status    | when                                                                                 |
| --------- | ------------------------------------------------------------------------------------ |
| gone      | the account cancelled, or no seat fired an activation event in the last two weeks    |
| high risk | two signs below for two closed weeks in a row, or an exit signal read in the product |
| at risk   | one sign below in the last closed week                                               |
| healthy   | none of the signs                                                                    |

The two signs: active people under half the seats, and recurrence 10 points or more under the
platform's in the same week.

**Status of a complaint:** open while the technical team has not validated the diagnosis,
validated once they have, closed once the client heard back.

**Confidence of a finding:** high when two sources agree or the failure was reproduced, medium
when one source shows it, low when it is a hypothesis no source showed yet.

## The account report

```
# Xray: <account>
<date> · <author> · mode: account · data up to <date>, times in <zone> · status: <status of an account>

**<one sentence with the outcome and its cause>**

## Context
<seats, monthly value, origin channel, stage (trial, pilot, paying, gone), the outcome date>

## Indicators
| Indicator | Value | Against |
|---|---|---|
| Active people | <last closed week> | <first full week, and the seats> |
| Recurrence | <last closed week> | <the platform, same week> |
| Decider's use | <requests in the last closed week> | <in the first full week> |
| Idle seats | <seats with no activation event since a date> | <the seats> |
| Value at stake | <monthly value> | <from when> |

## Timeline
<the chart, then one line on how to read it>

| Date | Lane | Label | What happened |
|---|---|---|---|
<in date order, one row per event, ranges grouped, the FCA marks in the label ([F1], [C1.2]); the lane is product or voice>

| Week | Seats | Active | Recurrence | Platform | Requests | Concentration | Decider | Failures seen | Idle seats |
|---|---|---|---|---|---|---|---|---|---|

## What they use
<N conversations, N requests, the window>

| Type | Share of conversations | Conversations | People | Artifacts |
|---|---|---|---|---|
| Output | | | | |
| Guided flow | | | | |
| Input | | | | |
| Question | | | | |

| Group | People | Output | Guided flow | Input | Question |
|---|---|---|---|---|---|
| Stayed | | <% of the group's conversations> | | | |
| Stopped | | | | | |

| Feature outside the main surface | People | Items | Last week used |
|---|---|---|---|

<the reading, one sentence: what the product became for the account, and which use the people who left were trying>

## Failures by type
| Type | Total | What it means | Breakdown | False positive verdict |
|---|---|---|---|---|

## Warning signs
| Sign | Date | Number | Timeline row |
|---|---|---|---|
<one row per signal of account.md, step 5, that is present; "none present" when there is none>

## Stated reason
<the client's reason, paraphrased, with its source; "none stated" when there is none>

## FCA
<the FCA, nested as "The FCA inside the report" says>

## Summary for the next conversation
<the block of "The closing summary">

## Sources
<each source read, with the date of the read; each source out of reach; the queries in xray-sql/<date>/>
```

## The complaint report

```
# Xray: <account>, <user_N>
<date> · <author> · mode: complaint · data up to <date>, times in <zone> · status: <status of a complaint>

**<one sentence with what happened and its likely cause>**

## Classification
<nature · severity (blocks, degrades, annoys) · new, regression, chronic or isolated · scope (N users, N accounts) · confidence>

## Verdict
<holds, holds in part or does not hold, and why, in two lines>

## Journey
| Session | Start | Feature | Steps | Last event | End |
|---|---|---|---|---|---|
<the failure point marked; then the account's short timeline in the window: use and failures per day, and the voice lane>

## Evidence
| Finding | Source | Query or log read | Timeline row | Confidence |
|---|---|---|---|---|

## Hypotheses ruled out
| Hypothesis | The data that ruled it out |
|---|---|

## What shipped in the window
| Candidate | Mechanism | Series before and after | Verdict |
|---|---|---|---|

## Already reported
<new; or already reported (where, when, by whom, its status); or known and accepted (the decision and its reason)>

## What the product should do
<beyond the fix: the instrumentation that was missing, the alert that would have caught it, the limit that should warn the person instead of degrading in silence>

## FCA
<one block per finding that holds, nested as "The FCA inside the report" says; "none: the complaint does not hold" when nothing holds>

## Drafts
<the message to the technical team, the tracker task and the reply to the client, each a draft sent or created only when the person says so>

## Summary for the channel
<the block of "The closing summary">

## Sources
<each source read, with the date of the read; each source out of reach; the queries in xray-sql/<date>/>
```

## The FCA inside the report

Take the format of `<plugin-root>/skills/fca/references/report.md` whole, one level down: its
`# FCA:` title becomes the report's `## FCA` heading, its `##` sections become `###`, and its
causes become `####`. Keep its status line under the heading. Every other part stays as that
format writes it: the sections, the columns, the block of each cause and the plan in 5W2H. An
owner or a date with no data is written `a confirmar`.

## The closing summary

The report ends in a summary someone reads in one minute before acting, written for a person who
looks after many accounts. It fits one screen, and every number in it is already in a section
above.

**After an account**, the summary for the next conversation:

```
**<account> · <status of an account> · next check <the check date of FCA 1's Resultado>**

| What they use most | Warning signs | Where to take the conversation |
|---|---|---|
| <the four types with their share, from "What they use"; the type that held who stayed; the feature outside the main surface that weighed> | <3–5 rows of "Warning signs", each with its number and date> | <3–4 steps, opening with the use that held who stayed, each citing the # of its action in the FCA plan> |

**Leave out:** <what the account manager does not bring to the client: an exit signal read in the product, one person's use, an investigation the client did not bring>
```

**After a complaint**, the summary for the channel:

```
**<verdict> · <nature> · <severity> · <scope>**

- **What the person saw:** <one line, with its date, from "Journey">
- **What it is:** <the cause or the hypothesis, from "Classification" and "Already reported">
- **What to tell the client:** <in the product's voice: ask for the material, offer a follow up session, never say the team read their documents or cite an investigation they did not bring>
- **Next step:** <the # of the first action in the FCA plan, its owner and its date; or "none: the complaint does not hold">
```

## Before anyone reads it

Run the draft through `check` with every id the run touched (`--id`, once per id). It names the
line of each hit and never the value; fix each line before the person sees the report.

## The shareable page

When someone else will read the report (the account manager, a meeting, the leadership), build a
page from it, one block per chain, in this order: the title with the outcome and its cause, the
three lines of the FCA, four indicators, the chart inside the Fato, the timeline rows as numbered
cards, what they use, the causes with their porquês, the plan, and the closing summary at the end.
A page a reader prints splits on block boundaries, never inside a chain.

The chart comes from `scripts/timeline.py`. Write its input as `xray-sql/<date>/timeline.json`,
built from the daily query's output, run `python3 scripts/timeline.py` on it, and place the SVG it
prints inside the Fato block. The script's docstring holds the input's fields. The numbered
markers on the chart follow the order of the timeline cards, so the reader matches one with the
other.

Run `check` over the page too before it goes out.
