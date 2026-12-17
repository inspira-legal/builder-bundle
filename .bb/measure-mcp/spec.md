---
status: in-progress
created: 2026-12-17
slug: measure-mcp
---

# /bb:measure learns the company's data server

A company can serve its own metrics through an MCP: a server that computes the library of metrics
the company's screens show (usage, funnels, retention, revenue, cost of AI, client health), on
behalf of whoever connected, with that person's permissions. Inspira has one since December 2026.
`/bb:measure` does not know it exists: it goes to SQL for every question, refuses revenue in its
own description, and stops when the session has no terminal, even when the server could answer
from claude.ai.

This version teaches the method to use a server when the company names one, the way bb already
reads everything of the company: by role tag, at run time, with no company name inside bb. The
company's half already landed in its documents (the `data` documents gained the server, its
scopes, which door answers which question and the server's own traps; the `metrics` document
gained the library key closest to each official metric).

Success: a person asks a question the library holds and gets the number the company's screen
shows, with the server's warnings, from Claude Code or from claude.ai; a question the library
does not hold, or a "why", still goes through the guard; and a measurement that needs a client's
id is not refused for carrying it.

## The two doors

The `data` document decides whether there is a server. When it names one, the server is the first
door and the guard is the second.

| the question                                                             | the door                                   |
| ------------------------------------------------------------------------ | ------------------------------------------ |
| a metric the library holds (found by the server's search tool)           | the server                                 |
| revenue, cost of AI, client health, when the library holds them          | the server, never SQL                      |
| what fires and since when                                                | the server first, the guard for properties |
| the cause behind a number (a "why"), per-object funnels, matched cohorts | the guard                                  |
| a long list or a long window the server truncates                        | the guard                                  |
| anything, when the `data` document names no server                       | the guard, as today                        |

When the two doors give two numbers for one question, the answer says which door and which
definition each comes from before it picks one. Every saved number names its door.

## Decisions

- The server is named only by the company's `data` document: its name, how to install or connect
  it, the tool that finds a metric by question, the scopes a measurement may use and the ones it
  must not. bb carries no server name, no tool name of a given company, and no metric key.
- The library comes first. When the `data` document names a server and it is connected, the first
  call is its search tool, with the question in the person's words. The definition that comes back
  is the source of that number, and the answer repeats the server's warnings (small sample, period
  in progress, no data before a date, the filters applied). An empty value is "no data", never zero.
- Revenue, cost of AI and client health are in scope when the server's library holds them, and only
  through the server. A revenue question with no server, or one the library does not hold, is out
  of scope, as today.
- A revenue number that goes to a decision is checked client by client first, through the server's
  per-client listing, and says what it includes (a reduction is not an exit; the date is the
  registration date). Revenue per month comes from one call per month, never from one long window
  split afterwards.
- A month in progress is compared with the same stretch of the previous month, up to the last day
  with data. The whole previous month goes beside it as reference only.
- With no shell tool, the skill still measures when the `data` document's server is connected in
  the session: it answers through the server alone, in what the library covers, and says in one
  line that a question outside the library needs a terminal. Reading the `data` document itself
  needs the `wave` CLI, so with no shell the skill uses the server only after the person confirms
  it is the company's server; this is the one run that does not read the documents first.
- When the `data` document names a server that is not connected in this session, the skill says
  so in one line, with the connect step the document gives, before measuring through the guard,
  and warns that the guard's number may differ from the screen's.
- A person and a client are different. A person's data (name, e-mail, a list of people, what they
  wrote) stays out, as today. A client (the company account, an office) can be named by id when the
  question needs it, and by name through the server with a stated purpose. The skill asks before
  sending client names to something shared beyond whoever asked (an open page, a public channel, a
  document for the whole company). The guard stops refusing client id columns; it keeps refusing
  name columns, so names come only from the server, where each request is logged with its purpose.
- Writing to the company's dashboards (a board, a chart, a custom metric, an annotation) needs the
  person's yes in the conversation, on top of the confirmation the server asks.
- "The team will follow this" is a delivery: first a board on the company's dashboard, when its
  numbers suffice; when it needs a same-stretch comparison, a grouping the screen does not make or
  reading beside the number, a live page that calls the server on every opening.
- A spec's `## Metric` can name the library key of its metric, so the measurement after the landing
  is one call. `/bb:spec` proposes it from the `metrics` document when the library holds a close one,
  and says the difference when it is not the same count.
- A path test lands with the change: a set of requests, each with the door, the tools, the documents
  and the refusals expected, run by a fresh agent that reads the skill and queries nothing.

## Behavior

1. A person asks "how many active people last week?" in Claude Code; the `data` document names a
   server and the server is connected.
2. The skill reads the `data` and `usage` documents, then calls the server's search tool with the
   question in the person's words.
3. The library holds the metric: the skill queries it for the closed week, against the week
   before, and reads the definition that came back.
4. The answer gives the number, the window, the comparison, the server's warnings, the door
   (`server, <tools>`) and the dashboard link when a board shows it.
5. The person asks "why did it drop?": the skill plans the guard for the cause and says so in one
   line.

| WHEN                                                  | THEN                                                                                    |
| ----------------------------------------------------- | --------------------------------------------------------------------------------------- |
| the `data` document names no server                   | the skill measures through the guard, as today, and says nothing of a server            |
| the session has no shell and the server is connected  | it confirms the server with the person, answers through it, flags what needs a terminal |
| the session has no shell and no server is connected   | it stops as today, offering the review marked not checked                               |
| the document names a server that is not connected     | one line with the connect step, then the guard, warning the numbers may differ          |
| the library does not hold the metric                  | the guard, from the inventory on                                                        |
| a revenue question and the library does not hold it   | out of scope; the skill says so and names what the library does hold                    |
| a revenue number goes to a decision                   | client by client first, reductions apart, the registration date said                    |
| revenue across several months                         | one call per month, never one window split afterwards                                   |
| the month is in progress                              | compared with the same stretch of last month, the whole month beside it                 |
| the server truncates the answer                       | aggregate on the server, or the guard for the long list                                 |
| the two doors disagree for one question               | both numbers, each with its door and definition, before picking one                     |
| the question needs a client id                        | the guard returns it; the server returns it                                             |
| the question needs client names                       | through the server with a purpose; asked first only if going somewhere shared           |
| the question needs a person's name or what they wrote | refused, as today, with the aggregate offered                                           |
| the request asks to create a board                    | the person's yes in the conversation, then the server's own confirmation                |
| the person wants the team to follow a number          | a board first; a live page when the board cannot carry it                               |

## Metric

skipped: internal change to a skill's method; its check is the path test that lands with it.

## Attention points

- `scripts/db_read.py` builds one regex (`WHO`) for both people and organizations, and its
  existing tests assert that `client_id` and `account_id` are refused.
- Step 0 of `skills/measure/SKILL.md` stops before reading any reference when there is no shell,
  and `references/diagnosis.md` reads the company documents with the `wave` CLI, which a chat
  session does not have.
- The skill's `description` frontmatter excludes revenue, and the description is what triggers the
  skill: the change touches what routes requests to it.
- `references/company-definitions.md` is read by four skills (`measure`, `spec`, `discover`,
  `debug`); a new field of the `data` role must not change what the other three do.
- `skills/spec/references/spec-format.md` owns the `## Metric` block and `lint_spec.py` parses it;
  a new optional line has to pass the lint and `against-the-spec.md`'s reading.
- `evals/` holds runner-based suites (`animate-tour`, `orchestrate`); a path test with no runner is
  a new kind there.

## Tasks

### Foundation

- [x] **1. The `data` role names a server**: `references/company-definitions.md` says the `data`
      document can name the company's data server (name, connect step, search tool, allowed and
      forbidden scopes), and that bb reads it like any other definition. · verify: reading

### The method

- [ ] **2. The library first**: `references/method.md` opens with the server step, the two doors,
      the divergence rule, the door on every saved number, the same-stretch rule and the server's
      limits (truncation, one call per month for revenue). · verify: reading
- [ ] **3. Step 0, the scope and the locks**: `SKILL.md` gains the no-shell path with a connected
      server and the not-connected line; the description and the mode table take revenue, cost of
      AI and client health through the server; the guard section adds the server's scopes, the
      person/client split and the yes before a write. `references/diagnosis.md` follows.
      · verify: reading
- [ ] **4. The guard lets client ids through**: `scripts/db_read.py` refuses person and
      conversation columns and client name columns, and passes client id columns; its tests change
      to match. · verify: the guard's test suite
- [ ] **5. Delivery and the spec's key**: `references/deliver.md` gains "the team will follow"
      (board, then live page) and the door line; `references/against-the-spec.md` and
      `skills/spec/references/spec-format.md` take an optional `Key:` line in the metric block,
      which `/bb:spec` proposes from the `metrics` document. · verify: `lint_spec.py` on a spec
      with and without the line

### Close

- [ ] **6. The path test**: `evals/measure/` holds the requests and the expected path for each
      behavior row above, the prompt for the fresh agent (which must not open the folder's answers)
      and a log of runs; the first run is recorded, and what it finds is fixed in this branch.
      · verify: one run, logged
- [ ] **7. Version and changelog**: the measure skill and the plugin bump their versions, and the
      changelog names the change. · verify: CI

## Out of scope

- A server-side metric created by the skill to fill a gap in the library: _revisit_ when a
  measurement needs the same missing metric twice.
- Measuring revenue through SQL when the library does not hold it: _discarded_, revenue's
  definitions belong to the company's server, and a second count in SQL would drift from it.
- Running the path test in CI with a runner: _revisit_ when the suite has more than one skill's
  path tests.

## Open

Nothing.
