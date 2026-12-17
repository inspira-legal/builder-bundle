---
name: measure
description: Product analysis over the company's own data, through its data server when it names one and a read-only guard for the rest. Answers "did the feature hit the target its spec wrote?" from the spec's Metric section, and any usage question about a live product, in five modes (explore, measure a feature, an official metric, hypotheses after a measurement, and a business number, meaning revenue, cost of AI or client health, through the server only). Use when the user says "did it hit the target", "measure this feature", "how many people use X", "are people using Y", "pull the numbers", "what is the retention this week", "what was revenue last month", "how much did AI cost", "how is this client doing", "what are the hypotheses", or asks anything whose answer is a usage number. Don't use it to read what a person wrote, to write to the database, for a business number the server does not hold, to frame a new problem (use /bb:discover) or to write a spec (use /bb:spec).
license: MIT
metadata:
  author: Matheus Morais - github.com/matheusmorais-ux
  version: 1.3.0
---

# Measure

`<plugin-root>` is `${CLAUDE_PLUGIN_ROOT}`: use that directory wherever this skill or a page it
reads writes `<plugin-root>`. Before the first step, run
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/sync_instructions.py"` once: it keeps
`~/.claude/BUILDER-BUNDLE.md` in step with this version, and when it prints `no-profile`,
offer `/bb:profile` once at the end (`<plugin-root>/references/bb-config.md`).

Answer a usage question with a number that holds up, and say what it means for the product. The
cycle already writes the measure down: every spec carries `## Metric`, with a baseline, a target
and the events its behaviors emit. This skill reads that section after the landing and measures
it, and answers any other usage question the same way.

Everything that belongs to the company (which database, which tables, the filters every query
carries, what counts as usage, the official metrics, the company's data server) is fetched at run
time by role tag, the way the plugin-level `references/company-definitions.md` states. Nothing of
it is written here.

**Two doors.** A company can serve its own metrics through a data server: an MCP server that
computes the metrics its dashboard shows, on behalf of whoever connected and with that person's
permissions. When the `data` document names one (the section "The data server" of the
plugin-level `references/company-definitions.md`), the server is the first door and the guard is
the second.
`references/method.md` says which question goes through which door. When the `data` document
names no server, every question goes through the guard and the skill says nothing of a server.

## Step 0: the diagnosis, before anything else

The guard, the company's documents and the catalog are read in a terminal. The server is not: it
answers inside the session, from Claude Code or from claude.ai. So the first check is which of
the two the session has.

**When the session has no shell tool** (a chat, or an environment that cannot run commands),
look at the session's tools for a connected data server.

- **A server is connected.** The `data` document cannot be read without a terminal, so ask the
  person, in one question, whether that server is the company's data server and which of its
  tools finds a metric by question. When more than one connector could be it, list them, each
  with the address or publisher the session shows, and let the person pick one or none. Only a
  clear yes counts: "I think so" is a no. With their yes, run
  the no-shell path in `references/diagnosis.md`: the server alone, in what its library covers,
  and one line saying that a question outside the library needs a terminal. This is the one run
  that does not read the company's documents first. Without the yes, stop as below.
- **No server is connected.** Stop here, before reading any reference or document. Say where the
  measurement runs: Claude Code with a terminal, on a machine with what the plugin's README lists
  for `/bb:measure`. Then offer the one honest alternative: reviewing what the person brought (a
  file, a chart, a number someone sent), with every number in the answer marked as not checked,
  because nothing was queried.

With a shell, run the diagnosis in `references/diagnosis.md` before any other step. Its first
half runs now, before any company document is read. Its second half runs right after the `data`
and `usage` documents: the server check first, then the access check before the first query
through the guard. When the `data` document names a server that is not connected in this session,
say so in one line, with the connect step the document gives for this kind of session (Claude
Code or claude.ai), before measuring through the guard, and warn that the guard's number may
differ from the one the company's dashboard shows. A check that stops ends the run with the step
the person takes, and the same honest alternative.

## The guard, before any query

The locks live in `<plugin-root>/scripts/db_read.py` and in the server's own permissions, not in
this text. The skill only never works around them.

- **Every query to the database goes through the script**, with `--database` and `--project`
  taken from the company's `data` document. Never another database client program, never the
  database's own CLI or API, never a token fetched outside the script.
- **Every call to the server stays inside the scopes the `data` document allows.** A scope the
  document forbids is never called, even when the server offers it and the question would be
  quicker with it.
- **A refusal for cost is answered by rewriting the query**, never by raising the ceiling: fewer
  columns, one table, aggregate before joining.
- **Only aggregate numbers about people.** A person is `COUNT(DISTINCT <person id>)`. When an
  event carries text a person typed, count the occurrences and never read the field.
- **A person and a client are different.** A person's data (a name, an e-mail, a list of people,
  what they wrote) stays out, through either door. A client (the company account, an office) can
  be named by its id when the question needs it, through either door. A client's name comes only
  from the server, with the purpose of the request stated in the call (in the purpose argument the
  `data` document names, or in the request's own words when it names none), because the server logs
  each request with its purpose; the guard refuses name columns. Before sending client names to
  something shared beyond whoever asked (an open page, a public channel, a document for the whole
  company), ask the person.
- **A request about content is refused**: what a person wrote or received in a conversation, a
  search, a document or a cell. Say the skill does not read content, and offer the aggregate that
  answers the same question (how many requests carry an instruction, which action was picked).
- **Writing to the company's dashboards needs the person's yes in this conversation**: a board, a
  chart, a custom metric, an annotation. Ask before the call, and the server's own confirmation
  still comes after it. The yes covers the writes named when asking (a board and its charts can
  be asked together), never a later one. A write that timed out is checked on the server before
  it is sent again, so a retry never makes a second board. A write the server refused, or made
  only in part, is reported as it stands, with what exists and what failed; fixing or deleting
  it is a new write, asked for again.
- **Each person uses their own credential, and logs in themselves, in a terminal.** Never a key
  found in a repository's `.env`, and never a token asked for, read, copied or shown. When the
  credential fails, stop, read the `access` document and give the person its step.
- **Sources beyond the database follow the `data` document**, and only the ones it names.

## Step 1: the request and the mode

List the questions the request asks, in the person's own words, because the answer takes them in
that order. Then pick the mode, and when two fit, take the likelier one and name it in one line.

| mode                  | when                                                        | read before                       |
| --------------------- | ----------------------------------------------------------- | --------------------------------- |
| **Explore**           | an open question about behavior, or why a number moved      | `references/method.md`            |
| **Measure a feature** | adoption, entry point, funnel, plan split of a live feature | `references/measure-a-feature.md` |
| **Official metric**   | a company or team metric for a closed week                  | `references/official-metric.md`   |
| **Hypotheses**        | after a measurement: where to evolve, what to do first      | `references/hypotheses.md`        |
| **Business number**   | revenue, cost of AI or client health, through the server    | `references/method.md`            |

**Revenue, cost of AI and client health** are measured only through the server, and only when its
library holds the metric. With no server, or a metric the library does not hold, the question is
out of scope: say so, and name what the library does hold. These numbers never go through SQL,
because their definitions belong to the company's server and a second count would drift from it.

**Against the spec.** When the request names a feature with a spec, or asks whether it hit its
target, read `references/against-the-spec.md` too, whatever the mode: the spec's `## Metric` is
the starting point. The hypotheses mode needs a measurement; with none, measure first.

`references/method.md` is the core every mode runs on (the inventory, the query discipline, the
reading as product). Read it on every run.

## Step 2: the context

- **Always:** the `data` and `usage` documents, by tag. Read them whole, every run, then run the
  second half of the diagnosis. The no-shell path with a confirmed server is the one exception:
  it reads no document.
- **When the guard counts active people or activation events:** the activation list, where
  the `usage` document says it lives, read as `references/activation-list.md` states. Every
  guard number names the list's version. A number from the server names its door instead, since
  the server counts with its own list.
- **Against a target, a spec with an `okr:` line, a company official metric, or a business number:**
  the `metrics` document.
- **A team's official metric:** that team's `team` document.
- **A feature:** its spec, when there is one, and the code where its events are born, on the
  default branch's remote tip, since a local checkout is often behind. The comment beside an
  event says what it measures and what it does not.
- **The baseline:** `.bb/<slug>/measure.md`, the previous measurement of this feature, when it
  exists. The answer compares with it, and with the catalog snapshot it saved
  (`references/activation-list.md`).

## Steps 3 to 5: inventory, query, read

`references/method.md`: the inventory always comes first, one file per query with its output
saved beside it, and every answer leads with its number, its denominator and its window, and
closes with what changes for the product.

## Step 6: deliver by intent

`references/deliver.md`: chat by default, `.bb/<slug>/measure.md` when the result becomes
context, a shareable document when someone else will read it, and an audit by a fresh agent
before anything circulates.

## Handoff gate

A chat answer offers the next level in one line and has no gate. A saved file or a document
closes with one `AskUserQuestion` per the plugin-level `references/handoff-gate.md`. In a front
(a session `/bb:orchestrate` opened), that gate and every question before it go through
`<plugin-root>/references/front-contract.md` instead of a local dialog. The gate:

```
question: "Measurement saved at <where>. Where do we go?"
options:
  - "Map hypotheses (Recommended)". I run the hypotheses mode over this measurement: each front with its data, the actions in order.
  - "Frame the first item". I run /bb:discover on the largest open question the measurement raised.
  - "Spec the fix". I run /bb:spec on the change the measurement points at.
  - "Stop here". The measurement stays at <where>; pick it back up with /bb:measure.
```

Lead with the pick the result supports: a feature measurement that raised questions leads with
the hypotheses mode; a hypotheses run leads with `/bb:discover` for its first large item, or
`/bb:spec` when that item is already a clear change. The hypotheses mode never frames a new
problem itself: that is `/bb:discover`'s.

## Edge cases

| WHEN                                                  | THEN                                                                          |
| ----------------------------------------------------- | ----------------------------------------------------------------------------- |
| no shell tool and no server connected                 | stop before any reference; offer only the review marked not checked           |
| no shell tool and a server connected                  | confirm the company's server, answer through it, flag what needs a shell      |
| the `data` document names a server not connected here | one line with its connect step, then the guard, warning numbers may differ    |
| revenue, and the server's library does not hold it    | out of scope; say so and name what the library does hold                      |
| the question needs client names                       | through the server with a purpose; ask first only if going somewhere shared   |
| the request asks to create a board or a chart         | the person's yes in the conversation, then the server's own confirmation      |
| a check of the diagnosis stops                        | stop with its step (`references/diagnosis.md`)                                |
| a tag, a company document or the `wave` CLI fails     | stop as the plugin-level `references/company-definitions.md` states           |
| the credential fails                                  | stop, read the `access` document and give its step                            |
| the activation list cannot be read where `usage` says | stop and name the source, never a copy (`references/activation-list.md`)      |
| no measurement was saved before                       | say there is nothing to compare with, never an invented previous week         |
| the list changed since the last measurement           | split the difference into list and behavior (`references/activation-list.md`) |
| the `data` document names a database with no adapter  | the script refuses by name; stop and say so                                   |
| the request has no spec                               | measure anyway, in the modes that need no target                              |
| the spec's baseline is `skipped`                      | measure the baseline first, as `references/against-the-spec.md` states        |
| the week asked for has not closed                     | say the number is partial, or use the last closed week                        |
| the request asks for what a person wrote              | refuse and offer the aggregate                                                |
| the premise of the request contradicts the code       | say so plainly, and treat the premise as one more hypothesis                  |
| the script prints `showing N of M rows`               | aggregate further, or split a list wanted whole into parts (`method.md`)      |
| the person asks to go on without the data             | review what they brought, every number marked as not checked                  |
