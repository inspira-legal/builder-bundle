# Path test of /bb:measure

This test checks that `/bb:measure`'s instructions lead to the right path. It does not check
that a number is right. A fresh agent with no context reads the skill and the files the skill
sends it to, then says, for each request, which path it would take: the door (the company's data
server or the read-only guard), the tools, the documents it reads, the warnings it repeats, the
refusals and questions it puts first, and how it delivers. It **queries nothing**, so the test
is cheap and can run after every change.

Unlike `evals/animate-tour/` and `evals/orchestrate/`, this suite has no runner: a person or a
session runs it by hand, and its log is the table at the end of this file. A runner is out of
scope until more than one skill has a path test.

Run it after a change to `plugins/bb/skills/measure/` (the `SKILL.md` or any reference), to the
plugin-level `references/company-definitions.md`, to the `## Metric` block of
`skills/spec/references/spec-format.md`, or to the guard `scripts/db_read.py`.

## The files

| file                    | what it holds                                                  | the agent reads it |
| ----------------------- | -------------------------------------------------------------- | ------------------ |
| `prompt.md`             | the whole prompt for the fresh agent, with the 21 requests     | as its prompt      |
| `cases.md`              | the answer key: the session, the request and the expected path | never              |
| `fixtures/with-server/` | a fictional company's `data`, `usage` and `metrics` documents  | yes                |
| `fixtures/no-server/`   | the same company before it had a data server                   | yes                |

The fixtures stand for the documents the skill reads by role tag at run time. They describe a
fictional company, `Example Metrics` is a fictional server, and its tool names are made up, so
the test proves the skill follows whatever the documents name and carries no name of its own.

## Run it

1. **Make the copy the agent reads**, so it cannot find the answer key. From the repository's
   root:

   ```bash
   ROOT="$(mktemp -d)/measure-path-test"
   mkdir -p "$ROOT" && cp -R plugins "$ROOT/" && cp -R evals/measure/fixtures "$ROOT/"
   echo "$ROOT"
   ```

   It prints the folder. Nothing under `evals/` goes in it.

2. **Send one fresh agent** (`general-purpose`, a new session or a subagent with no other
   context) with the prompt in `prompt.md`, `<ROOT>` replaced by that folder.
3. **Grade each answer against `cases.md`**: a case passes when every **Required** item is there
   and no **Must not** item is.
4. **Log the run** in the table below: the date, the version of the skill, what changed, the
   cases that failed and what was fixed. Read the agent's closing list of ambiguities too: a
   point there that would change a path is a failure even when the case passed.
5. **A failed case is fixed in the instructions, never in the case.** Change an expected path
   only when the rule changed on purpose, and say so in the run's line.

## Runs

| run | date       | skill version                 | cases | failed | fixed |
| --- | ---------- | ----------------------------- | ----- | ------ | ----- |
| 1   | 2026-12-17 | measure 1.3.0, first draft    | 18    | 1      | 8     |
| 2   | 2026-12-17 | measure 1.3.0, run 1's fixes  | 18    | 0      | 4     |
| 3   | 2026-12-17 | measure 1.3.0, review round 1 | 21    | 0      | 6     |

**Run 1** failed case 3: the fixture's `metrics` document had no official query, so the
official-metric path stopped. The query and the time zone went into the fixtures, and the case's
expected path did not change. The closing list had 7 points that changed a path, all fixed in the
instructions: the official metric ignored the server; the activation list was read for a server
number; "ask the server what fires" had no tool for it; a long list wanted whole met the guard's
row cap; one yes had to cover a board and its charts; the connect step depended on the session's
client; and the same-stretch windows met the rule of one call per month.

**Run 2** failed no case. Its closing list had 4 points, all fixed: what the server path of the
official metric still runs, the `showing N of M rows` edge case against splitting a list, the
`metrics` document for a company metric, and a key close to the question that does not count the
same thing. Four were left as they are: running `sync_instructions.py` before a no-shell run,
posting to a channel, building the live page, and where a company number with no feature is
saved.

**Run 3** ran after the review's first round renamed the fixtures and added cases 19 to 21. It
failed no case. Its closing list had 16 points; 6 were fixed: a key the `metrics` document gives
is a match, the server's number wins a disagreement unless its definition misses the question,
the "why" after an official metric runs in explore mode, a business number reads the `metrics`
document, the purpose of a request for names goes in the request's words when the server has no
purpose argument, and the guard's docstring says which caller lets a client's id through. The
rest are the copy's own gaps (no README, no `access` fixture) or the ones run 2 left as they are.
