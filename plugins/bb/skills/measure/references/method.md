# The method: the library, then inventory, query, read

Every mode runs on these steps. The first one asks the company's data server, when there is one;
the other three run on the guard. The mode's own reference adds what that kind of question needs
on top of them.

## The library comes first

The company's `data` document decides whether there is a data server: a server that computes the
company's metric library (the numbers its dashboard shows) with the permissions of whoever
connected. It names the server, how to connect it, the tool that finds a metric by question, and
the scopes a measurement may and may not use (`<plugin-root>/references/company-definitions.md`).
When it names none, skip this section, the two doors and the server's limits: every question
goes through the guard, as before, and the answer says nothing of a server.

When the document names a server and the server is connected in this session:

1. **Call its search tool first**, with the question in the person's own words, before any query
   through the guard. A library key the request already carries (a spec's `Key:` line, or the
   `metrics` document's key for an official metric) is queried directly, with no search; when
   that key returns nothing or an error, say so and go back to the search with the question.
   When the `data` document names no search tool, or the session's server has no tool by that
   name, say so in one line and take the guard, as for a server that is not connected.
2. **When the library holds the metric, query it** for the window the question asks, and for the
   comparison window beside it (the closed week against the week before, or the same stretch
   below).
3. **Read the definition that comes back.** It is the source of that number, and the answer cites
   it.
4. **Repeat the server's warnings** in the answer: a small sample, a period in progress, no data
   before a date, the filters it applied. An empty value is "no data", never zero.
5. **When the library does not hold the metric**, go to the guard, from the inventory on. A server
   call that fails (an error, a timeout, a permission refused) is not a metric the library lacks:
   say the server failed and why. A refused permission sends the person to the `access`
   document's step. For revenue, cost of AI and client health the run stops there; any other
   question goes to the guard with the warning a server not connected gets. A key
   that counts something close but different (a rate where the question asks a total, two keys
   that both fit) is not a match. A key the `metrics` document gives for the metric asked is a
   match, and its inclusions are said beside the number. For any other: say what the key counts, and ask the person whether it answers
   the question before using it. For revenue, cost of AI and client health there is no guard to
   fall to, so a no makes the question out of scope.

Use only the scopes the `data` document allows, and never one it forbids.

## The two doors

The server is the first door and the guard is the second. Pick the door by the question:

| the question                                                             | the door                                   |
| ------------------------------------------------------------------------ | ------------------------------------------ |
| a metric the library holds (found by the server's search tool)           | the server                                 |
| revenue, cost of AI, client health, when the library holds them          | the server, never SQL                      |
| what fires and since when                                                | the server first, the guard for properties |
| the cause behind a number (a "why"), per-object funnels, matched cohorts | the guard                                  |
| a long list or a long window the server truncates                        | the guard                                  |
| anything, when the `data` document names no server                       | the guard                                  |

A follow-up can change the door. When the person asks why a number the server gave moved, say in
one line that the cause goes through the guard, then plan it from the inventory on. The mode is
explore.

Revenue, cost of AI and client health exist only through the server. A revenue question with no
server, or one the library does not hold, is out of scope: say so, and name what the library does
hold.

**When the two doors disagree.** When the server and the guard give two numbers for one question,
show both before picking one. Each number says its door and the definition it comes from (the
library's definition, or the query file and the `data` document's filters), and the time zone
and the day boundaries each counted with. Then pick, and say why: the server's number is the
one the company's dashboard shows, so it wins unless its definition does not answer the
question asked. A follow-up that moves from the
server to the guard reuses the window the server returned, its dates and its time zone.

**Every saved number names its door.** A number from the server carries `door: server, <tools>`,
the tools it called. A number from the guard carries `door: guard, NN-name.sql`. In the query folder, a
server call is saved like a query: `NN-name.call` holds the tool, its arguments and a comment on
top with the question and the window, and `NN-name.out` beside it holds what came back.

## The same stretch

A month in progress is compared with the same stretch of the previous month: from the first day
to the last closed day (yesterday, in the company's time zone), on both sides. When the previous
month is shorter, its stretch ends on its last day, and the answer says the two stretches differ
in length. On the 1st there is no closed day yet: give the last closed month against the one
before, and say why. The whole previous month goes beside it, marked as
reference only, never as the comparison. This holds on both doors, and with no server too. On
the server, each stretch is a call of its own (this month to date, the same days of the last
month, the whole last month), never one window cut afterwards.

A number and the window it is compared with come through the same door. When the door changes in
the middle of a run (the server drops, the person disconnects it), measure both windows again
through the door still open, and give the warning a server not connected gets.

## The server's limits

The server answers fast and in the company's own definitions, and it has limits the answer has
to respect:

- **It truncates long answers.** When an answer comes back cut, aggregate on the server (a coarser
  grouping, fewer items), or take the long list to the guard. A truncated list is never read as
  complete. The guard caps its rows too (it prints `showing N of M rows`), so a list the person
  wants whole is split into parts under the cap (by period, or by a range of ids), each part its
  own query file, and the answer shows the top and says where the parts are saved.
- **Revenue per month is one call per month.** Revenue across several months comes from one call
  for each month, never from one long window split afterwards, because the split does not match
  the company's monthly count. A series is given whole or not at all: when one month's call or the
  per-client listing fails after a retry, show what answered, name what is missing, and give no
  total.
- **A revenue number that goes to a decision is checked client by client first**, through the
  server's per-client listing. The answer says what the number includes: a reduction is not an
  exit, so it stays apart, and the date of each client is its registration date.

## The inventory comes first

Every analysis through the guard starts with the inventory of what fires: each event the question
needs, with its first and last day and how many people fired it. When the `data` document names
a server tool that lists what fires, ask it first and use the guard for the properties; with no
such tool, the inventory goes through the guard. The `data` document
carries the company's inventory query; when it does not, the shape is this, with the document's
filters in place of the comment:

```sql
SELECT event_name,
       MIN(DATE(event_time)) AS first_day,
       MAX(DATE(event_time)) AS last_day,
       COUNT(DISTINCT person_id) AS people
FROM `EVENTS_TABLE`
WHERE event_time >= TIMESTAMP('START')
  -- the filters of the data document
  AND event_name LIKE 'PREFIX%'
GROUP BY 1 ORDER BY 1
```

A declared event is not a fired event, and the real start of a feature often differs from the date
in its documents. Read the inventory before building any funnel, and answer three questions:

1. **Do the events the question needs fire?** An event that never fired is a caveat, never a zero.
2. **Since when?** A feature behind a flag starts the day the flag opened to customers, not the
   day the code shipped. `measure-a-feature.md` has the cut that finds that day.
3. **Which properties actually arrive?** A property born in the middle of the window only counts
   from its deploy on.

## The query discipline

- **One file per query**, numbered (`NN-name.sql`), with a comment on top saying the question, the
  window and the filters. **Always save the output beside it**
  (`... --run | tee NN-name.out`): the audit reads the outputs, not the chat. When the delivery is
  only in chat, the folder lives in the session's scratch space; when the analysis is saved later,
  the whole folder goes with it.
- **The filters of the `data` document go in every query of professional usage**, which is the
  default. They come out only when the question is about the very audience they remove. An
  audience the official metric excludes can still be a segment of its own in a feature that
  audience uses.
- **The plan split and the time zone** also come from the `data` document.
- **Save reads.** The cost of each table is in the `data` document, and a date filter does not
  make an unpartitioned view cheaper. Put several cuts in one query with `UNION ALL` over the same
  `WITH`: the columns are billed once.
- **Counting:** a person is `COUNT(DISTINCT <person id>)`, and an object is `COUNT(DISTINCT` its
  id. People do not add up across features, nor across the steps of a funnel.

## Reading as product

- **Answer each question of the request in one sentence, with its number, before any table.**
- **Make the denominator explicit:** "X of Y (Z%)", where Y is who could have done it. For a
  feature behind a flag, Y is who has the flag and used the surface the feature lives in, never
  the whole base.
- **Separate what the data shows from what is inference**, and say which is which. A system event
  says something happened, not why.
- **Check what the event really counts.** A mode the person never sees, folded into an event that
  means "the person saw it", inflates the number. Read the event's modes and values before
  counting them as one.
- **Every number carries the window it came from.** A detail from a query with another window
  says that window beside it.
- **Compare** with the baseline (`.bb/<slug>/measure.md`, or the spec's `Baseline:`) or with the
  last saved measurement, when there is one. When the number counts activation events and the
  list changed between the two, split the difference into list and behavior
  (`activation-list.md`). With no saved measurement, say there is nothing to compare with.
- **The measurement gaps go into the answer**: an entry point that never sends, an id that belongs
  to the conversation and not to the object, an event that mixes giving up with failing. Each
  distorts the next reading if nobody knows about it, so number them for whoever keeps the events.
- **Close with "What changes for the product"**, in two to four plain sentences, and the caveats.

## When the code disagrees with the question

The question often carries a premise about how the product behaves. Check it in the code, on the
default branch's remote tip, before measuring around it. When the code contradicts the premise,
say so plainly and treat the premise as one more hypothesis: measuring half a behavior and calling
it whole is the error this step exists to catch.
