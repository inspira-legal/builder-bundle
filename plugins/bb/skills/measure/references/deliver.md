# Deliver by intent

The delivery follows what the request is for, read from its own words.

| intent                 | the signal in the request                                         | the delivery                         |
| ---------------------- | ----------------------------------------------------------------- | ------------------------------------ |
| a quick answer         | a direct question: "how many", "are they using it", "the rate"    | chat, and a one line offer to save   |
| context for later      | "save it", it feeds a spec or a decision, it belongs to a feature | `.bb/<slug>/measure.md`              |
| someone else will read | "to show", "for the team", a meeting, a presentation              | the shareable document, and the file |

"The team will follow this" is a delivery of its own, for a number someone will keep watching. When
the `data` document names the company's dashboard and a data server (on the no-shell path, the
server the person confirmed), deliver it in this order:

1. **A board on the company's dashboard**, when the library's numbers suffice. Creating it writes
   to the company's dashboards, so it needs the person's yes in the conversation, on top of the
   confirmation the server asks. The answer then carries the board's link.
2. **A live page**, when the board cannot carry the question: a same-stretch comparison (the month
   in progress against the same days of the last), a grouping the dashboard does not make, or reading
   written beside the number. The page calls the server on every opening, so it never holds a
   stale copy of the number. Build it only when the session's page tool can call the person's
   connectors, and say on the page whose login its calls use, so a viewer without the permission
   reads a permission error and not an empty number. With no such tool, deliver the shareable
   document with dated numbers and say why in one line. The page carries clients' ids, not their
   names: a page can be shared later with anyone, so names go on it only when the person agrees
   for everyone who may open it.

With no server, the saved file or the shareable document below is the delivery.

On the no-shell path there is no folder to save in: the server's answers stay in the
conversation, the shareable document is the only saved delivery, and the audit below reruns its
numbers from the server's answers, or says in one line that no audit ran.

When the intent is unclear, answer in chat and offer, in one line, to save it or to build the
document.

## What every delivery carries

Whatever the level, four things travel with the number:

- **The list's version**, when a guard number counts activation events: `list: OWNER/REPO@SHA, N
  activation events` (`activation-list.md`). A number without it cannot be compared next week.
- **The door**, on every number: `door: server, <tools>` or `door: guard, NN-name.sql`, as
  `method.md` states. A number saved without its door cannot be compared with the one the other
  door gives next week.
- **The dashboard link**, when the `data` document names the company's dashboard: the link beside
  the number it belongs to, so a reader can open the chart. The no-shell path reads no document,
  so it gives the link only when the server returned one.
- **The mark _not checked_** on every number the skill did not query, from the first line to the
  last: a number read off what the person brought, after the diagnosis stopped.

## The chat answer

The answer to each question in one sentence with its number, a small table when it helps, and the
caveat. Then one line offering the next level.

## The saved file: `.bb/<slug>/measure.md`

The feature's measurement record, beside its spec. `/bb:measure` is its only writer, under the
folder contract in the plugin-level `references/spec-state.md`. When the feature has no spec
folder, ask where to save, with the folder of the closest spec as the lead option.

It opens with its own frontmatter:

```yaml
---
slug: <slug> # matches the dir name
last_measured: 2026-10-05 # the date of the newest reading below
---
```

Each measurement is a dated section, the newest on top, so the next reading compares with the one
right under it:

```markdown
## 2026-10-05: did board sharing hit its target?

- mode: against the spec, measure a feature
- window: 2026-09-07 to 2026-10-04 (the landing to the last closed week)
- sources: the company documents read, by key and title
- catalog: orbit/app@3f9c2a1, `src/events.config.ts`, 41 events, 12 activation events
- queries: `measure-sql/2026-10-05/`
- door: guard, `03-adoption.sql`

<the answer, one sentence per question, the tables, what changes for the product, the caveats>
```

The queries and their outputs go to `.bb/<slug>/measure-sql/<date>/`, one `NN-name.sql` beside its
`NN-name.out`, and a server call as `NN-name.call` beside its `.out`. The guard's outputs hold
aggregate numbers and, at most, clients' ids. A server output can hold clients' names, and this
folder is committed with the spec, which shares it with everyone who reads the repository: before
saving one, replace the names with the clients' ids, or ask the person whether the names may stay.
A section saved before the door line existed came through the guard: read it as `door: guard`.
When the door of today's number differs from the door of the section it is compared with, show
both under the rule for two doors that disagree (`method.md`), before calling the difference a
change of behavior.
When the measurement read the activation list, the snapshot `catalog.csv` goes in the same folder:
it is what the next measurement compares with, and the `catalog:` line names its version. A
measurement that read no list leaves the line out.

## The shareable document

Build it with the document tool the session offers, and prefer a claude.ai artifact: people can
share it, edit it, comment on it and see its versions, which is what an analysis that circulates
needs. With another document tool, use that one. With none, the saved file is the document, and
say so in one line.

It has two parts:

1. **The answer.** A title with the theme and the cut, a byline with the date and who asked, an
   opening with the answer and its number, and a pointer to the second part. Then one section per
   question of the request: a chart when there are five values or more over time or across items,
   a table for the rest, a table by plan when there is a plan split. "What changes for the
   product" and "Caveats before it circulates" close the part.
2. **How the analysis was built.** The window, the filters, the list's version, and a table of each step with the
   event that measures it. The measurement gaps. What stayed out and why. The list of queries,
   with the main one in SQL and the path of the folder.

In the hypotheses mode, the second part of the answer is "Where to evolve", after the caveats
(`hypotheses.md`).

## Audit before it circulates

When the delivery goes to another person, hand the saved file and the `.out` outputs to a fresh
subagent before anything leaves. It recomputes every number from the outputs, checks the window of
each one, and points at every sentence that says more than the data shows. Fix the file and the
document before delivering, and tell the person what the audit changed the meaning of. An audit
that finds nothing is reported in one line too.
