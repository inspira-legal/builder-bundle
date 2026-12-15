# Spec state: the `.bb/<slug>/` contract

The single on-disk contract for a slug's durable artifacts. **Every skill writes its
own document, and `spec.md` has exactly one writer.** `/bb:discover` writes
`discovery.md`, `/bb:brisar` writes `design.md`, `/bb:spec` writes `spec.md`, `/bb:measure`
writes `measure.md`, `/bb:backlog` writes `backlog.md`, `/bb:research` writes `research.md`, `/bb:fca` writes `fca.md`, `/bb:xray` writes `xray.md`, and `/bb:spec build` and `/bb:ship` read the spec. Any skill that reads or
writes this state follows this file. The contract lives here and nowhere else.

## Location

`.bb/<slug>/` is the slug's folder; `<slug>` is a short kebab name matching the dir,
and everything durable about that work lives inside it:

```
.bb/<slug>/
├── discovery.md   # the framing, /bb:discover
├── spec.md        # the contract, /bb:spec, single writer
├── design.md      # the journey and the prototype record, /bb:brisar
├── measure.md     # the measurements after the landing, /bb:measure
├── measure-sql/   # the queries and outputs behind each measurement, /bb:measure
├── backlog.md     # what the work left for later, and why, /bb:backlog
├── research.md    # the verified research report, /bb:research
├── fca.md         # the FCA report on a deviation, /bb:fca
├── xray.md        # the story of one user or one account, /bb:xray
├── xray-sql/      # the queries, outputs and chart input behind each xray, /bb:xray
└── prototype/     # the clickable artifact, /bb:brisar Develop
```

- **Eight documents, eight writers, one each.** `discovery.md` answers _is this worth
  building, and what did we cut?_; `design.md` answers _how should this be, and why,
  and what got built?_; `spec.md` answers _what exactly do we build?_; `measure.md`
  answers _did it land where the spec said, and what do people do with it?_; `backlog.md`
  answers _what did the work leave for later, and why?_; `research.md` answers _what do
  the code, the web and real screens say outside this repo?_; `fca.md` answers _why did
  this result miss its target, and what do we do about it?_; `xray.md` answers _what happened
  to this user or this account, and what do we tell them next?_. They
  coexist, and none of them replaces another. `measure.md` is read by the next
  measurement, which compares with the newest reading in it, and nothing else writes it.
- **The records are read by path, never copied.** That is `discovery.md`, `design.md`,
  `measure.md`, `backlog.md`, `research.md`, `fca.md` and `xray.md`. When the spec needs a fact that
  lives in a record, it cites the document and the section, and the reader opens it. A
  section quoted into the spec is a second copy that goes stale the next time its own
  skill runs. One exception: the spec's `## Metric` materializes the baseline and the
  target (its lint checks the values inline), each carrying the record's own source
  with the record named beside it; the reversal rule below is what keeps those copies
  honest.
- **`prototype/` is the only non-document member.** It holds a clickable prototype
  brisar's Develop phase built: the journey's screens, their states, the DS tokens
  applied. It is not the product's code, which is the output of `/bb:spec build` and lives in
  the project.
- Members are independent. A brisar run that never went through `/bb:discover` leaves a
  folder with `design.md` and no `spec.md`; a specced idea that never touched design has
  only `spec.md`.
- The `.bb/` root is the nearest ancestor of the cwd that already has one, searching
  no further up than the repository, the directory holding `.git`; if none inside it
  does, the root is created in the cwd. **Resolve it that way every time**. A bare
  relative `.bb/` mints a second root whenever a skill runs from a subfolder, and the
  slug's members end up in different trees. The repository is where the walk stops
  because past it the next `.bb/` up belongs to another project, or to the home
  directory, and a run standing in a repo of its own would adopt someone else's specs.
  `scripts/scan_specs.py` resolves it, and `find_bb_root` is that rule in code.
- **The folder may be a symlink into a canonical store** (the pattern used when a
  project's specs live outside the repo). Read through it and write to the canonical
  target. The Edit tool refuses to write through a symlink on purpose, and that refusal
  is what stops a copy being born in the repo. Two obligations: the in-repo path stays
  in place as the symlink, because every reader and every resumption glob names
  `.bb/<slug>/…`; and **all** members travel together, `prototype/` included, so a spec
  written to the canonical store cannot leave its `design.md` or its prototype folder
  behind in a local `.bb/`.

## Reversal: the spec wins, the record's writer registers it

Where a record and the spec disagree, **`spec.md` wins**: the records record, the spec
is the contract. The correction runs one way only. `/bb:spec` never edits `discovery.md`
or `design.md`, because that would give a document two writers, which is the disease
this contract cures. The record's **own writer** registers the reversal on its next
round, as a reversal (_"revokes D4, per the spec"_), so the history stays readable and a
stale record never silently outranks the contract. `measure.md` holds readings, not
decisions, so it has nothing to reverse: a reading that misses the spec's target is the
next spec round's input, and `/bb:spec` never edits it either.

## Frontmatter

**Every document carries its own frontmatter, and none of them is a state file.** What a
later session needs to know about a document is written at the top of that document, so
there is nothing beside them to keep in sync and nothing outside `.bb/<slug>/` to read
first.

**`spec.md`** opens with:

```yaml
---
status: pending # pending | in-progress | done | blocked
created: 2026-07-23 # YYYY-MM-DD, set when the spec is first written
slug: <kebab-slug> # matches the dir name
---
```

- `pending`: no task done yet.
- `in-progress`: some tasks done, not landed (resumable).
- `done`: the build→ship chain completed its landing.
- `blocked`: the build's safety valve or ship hit an unrecoverable stop; needs a human.

**The spec review reports at the gate, not in the block.** Its verdict is about the
session that ran it, so it reaches the user in the line `/bb:spec` renders there
and stops being state; a value on disk would outlive the run that earned it, and every
later session would read it as a fact about the document.

**`/bb:spec build` owns the `status` lifecycle**: it flips the value as it selects, runs
and lands a spec, and the `## Tasks` checkboxes inside the spec are the same skill's.
`spec` only writes the initial block (`status: pending`) on finalize. A spec without the
block is treated as `pending` with unknown `created` (sorted last in bare selection).

**Selection is a script, not a scan the reader repeats.**
`<plugin-root>/scripts/scan_specs.py` resolves the `.bb/` root the way this file
says to, parses every block, applies the rule above and prints the whole set plus the
`selected` one; `preflight.py` imports its `scan()` so a review's probe reads the same
answer. What stays prose here is the contract; what a caller runs is the script.

**`discovery.md`** opens with the framing's block (the contract is
`<plugin-root>/skills/discover/SKILL.md`):

```yaml
---
slug: <kebab-slug>
created: 2026-08-20
phase: frame | fit | done
verdict: build-mvp | validate-first | pivot | persevere | shelve # omitted before Phase 2
---
```

**`design.md`** opens with the journey's block (the contract is
`<plugin-root>/skills/brisar/references/brief.md`, which owns the full
`surfaces` shape):

```yaml
---
status: in-progress | bootstrapped-to-discover | completed
phase: research | brief | diverge | medium | develop | deliver | done
round: 1
slug: <kebab-slug>
created: <ISO>
canonical: <absolute path actually written, when the folder is a symlink; else omitted>
medium: code | claude-design | paper | figma | pencil
surfaces: # the locator Deliver reviews against, and the document's own index
  - name: <surface>
    artifact: <path under prototype/, or file + page + artboard on a canvas>
    states_built: [default, empty, loading, error]
    states_not_built: [<state>]
    variants: [<variant>]
    deviations: [<what departed from the direction, and why>]
wcag_aa_status: pass | fail | partial | not-assessed
blockers: [<what has to be fixed before merge>]
---
```

Those two `status` and `phase` values are their own document's, not the spec's.
`/bb:spec build` selects on `spec.md`'s block and neither reads nor writes the records'. A
`design.md` with no frontmatter reads as `phase: brief`, `round: 1`,
`status: in-progress`.

**`backlog.md`** opens with its own block (the contract is
`<plugin-root>/skills/backlog/references/destination.md`, which owns the sections and the
line format):

```yaml
---
slug: <kebab-slug>
updated: <YYYY-MM-DD>
---
```

**`research.md`** carries no frontmatter, and its sections (listed in
`<plugin-root>/skills/research/references/report.md`) are replaced whole on every run. `/bb:research`
writes it and never commits it; `/bb:spec` reads it before the draft and commits it with
`spec.md`. A folder holding only `research.md` is not a spec, since every selection globs
`.bb/*/spec.md`.

**`fca.md`** carries no frontmatter: its header line holds the date, the author and the
status, in the format of `<plugin-root>/skills/fca/references/report.md`. `/bb:fca` writes it.
A new deviation on the same subject adds an FCA block, and a new run on the same deviation
replaces its block.

**`xray.md`** carries no frontmatter: its header line holds the date, the author, the mode
(complaint or account) and the status, in the format of
`<plugin-root>/skills/xray/references/report.md`. `/bb:xray` writes it, and its slug is a short
name for the account. The FCA inside it follows `/bb:fca`'s format and stays in `xray.md`: a
folder can hold both, each with its own writer. A new run replaces the report whole. Its queries and their aggregate outputs go to
`xray-sql/<date>/`, with the chart's input, as `measure-sql/` does for `/bb:measure`.

**The sections inside a record replace, they do not accumulate.** `.bb/` is tracked in
git, so the history of rounds is `git log`, and each document carries the current state.

## Upstream records (discover → spec)

`/bb:discover` writes `## Problem` / `## Hypothesis` (problem framing) and `## Fit` /
`## Cuts` (appetite & scope) into **`discovery.md`**, and never touches `spec.md`.
`/bb:spec` reads them as the intent this work serves, echoes the framing in one line,
and drafts the spec on top; `## Cuts` is also read from there by `/bb:review`'s contract
front, and `## Hypothesis` by spec's export mode. Those four names inside a `spec.md`
are dead section names, and `scripts/lint_spec.py` fires `E003` on them pointing here.
`/bb:spec` also reads `backlog.md`, this slug's and the `## Next version` of the others, for
items whose trigger fired; it cites them and never writes the file.
The spec's own format is
`<plugin-root>/skills/spec/references/spec-format.md`.
