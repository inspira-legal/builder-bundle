# The complaint x-ray

Read this when Step 0 answered "a bug". The goal is to say what happened, since when, to how
many people, because of what, and what the product should have done instead. The steps run in
order, and each one feeds the report in `report.md`.

Five principles hold through every step:

1. **Data before questions.** Read the journey first, then ask what the data could not answer,
   anchored in what it showed ("three failed uploads on the 25th at 14h, was it that?").
2. **A signal is not an error.** Every event that looks like an error passes step 3 first.
3. **One user is an anecdote.** Measure the same signal in the account and in the whole product.
4. **The same day is not a cause.** A deploy becomes a cause only with a mechanism and a series.
5. **A label from another tool is a hypothesis.** When the complaint arrives tagged as a bug, the
   report answers whether the tag holds, with the evidence.

## Step 1: the journey

The window runs from 14 days before the complaint to today. Read it in one pass over the event
table, aggregated by session, and work on the result locally.

- **One line per session that matters:** when it started, the feature, the number of steps, the
  last event, and how it ended: done, failed, abandoned or degraded. Return the count and the last
  event, never the whole sequence: a long text refuses the whole output. A session that ends right after an error is the
  strongest signal.
- **The errors the front end records**, each type apart, with its reason when the event carries
  one.
- **The latency** of each response, against the platform's median in the same week.
- **The ids that lead outside:** a task, a trace, a request. Read their logs through `logs`.
  When one id needs a deep read, that is `/bb:debug`'s work: offer it at the gate instead of
  rebuilding the investigation here.

## Step 2: what the data did not answer

Ask once, in one decision sheet (`<plugin-root>/references/decision-sheet.md`), only the points
the journey left open, each block with the answer the data suggests as its recommended pick:

| point                                      | why it matters                              |
| ------------------------------------------ | ------------------------------------------- |
| the exact message or a screenshot          | ties the complaint to one event or log line |
| the screen and what the person tried       | sets the path to rebuild                    |
| when, with an approximate hour             | narrows the window; the logs are in UTC     |
| once, sometimes or always                  | tells an incident from a chronic defect     |
| who reported it, and where                 | tells whether it was already recorded       |
| whether others in the account see it too   | tells the account's scope from the user's   |
| what the person expected against what came | tells a bug from an expectation             |

## Step 3: a real error or a false positive

Before calling it a bug, rule out the known false positives: the ones the `service` documents and
the postmortems list first, then these patterns.

| signal                                 | what to check                                                      |
| -------------------------------------- | ------------------------------------------------------------------ |
| a prompt that timed out unanswered     | whether the flow went on, and what the person did right after      |
| a failed upload with no reason         | a cancel a few seconds later, a validation refusal, a network drop |
| a high latency                         | the platform's median in the same week, before blaming the case    |
| a burst of hundreds of events a minute | instrumentation in a loop, not use                                 |
| a slow step the design expects         | the feature's normal time in its `service` document                |
| an account of the company itself       | out of the client numbers                                          |

A pattern above can still be a real failure in one period: a `service` document or a postmortem
that says so wins over this table.

Then classify the nature: **bug** (the product did it wrong), **product limit** (it did what it
was designed to, and the design fails the person), **infrastructure or provider** (rate limit,
memory, timeout), **use or expectation**, or **instrumentation** (the data is wrong).

## Step 4: new, old or chronic

For the confirmed signal, a daily series over 90 days, or as far as the source's retention goes,
at three levels: the user, the account, and the whole product's client accounts.

- **The first occurrence** and the **change point**, the day the rate goes up.
- **The scope:** how many users and accounts show the same signal in the window.
- **The verdict:** new (it started in the window), regression (it existed and got worse), chronic
  (stable for months) or isolated (this user only). When the source keeps 30 days, say "old"
  cannot be proved beyond them.

## Step 5: what shipped in the window

The window runs from seven days before the change point to the change point.

- **Deploys** of the services on the journey's path, read through the guard.
- **Code:** the pull requests merged in the repositories the `service` documents name, with
  `gh pr list --state merged --search "merged:FROM..TO"`. Read the diff only of the ones that touch
  the path of step 1.
- **Model, flag or prompt changes**, and a provider's error peak in the same interval.

Each candidate needs a **mechanism** (what in the diff explains the symptom) and a **series**
before and after. Without both, it stays a coincidence in time, not a cause.

## Step 6: already reported?

Search by the symptom, the feature and the account, not only by the name someone gave the bug:
the documentation base (bugs, triage, postmortems), the team chat, and the voice sources of
`sources.md`. The answer is one of three: **new**, **already reported** (where, when, by whom,
its status), or **known and accepted** (a decision not to fix, with its reason).

## The verdict

The complaint **holds**, **holds in part** or **does not hold**, with the evidence. Each finding
that holds, fully or in part, gets an FCA block: the Fato is expected against what happened, with
the frequency and the scope of step 4, and the evidence of each porquê points at a session or a
day of the journey. A complaint with no finding that holds has no FCA.

The diagnosis goes to the technical team as a proposal to validate, and the fix waits for their
OK. A task for the tracker goes into the report as a draft, created only when the person says so.
