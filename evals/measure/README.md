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
| `prompt.md`             | the whole prompt for the fresh agent, with the 18 requests     | as its prompt      |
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

| date       | skill version                      | what changed                   | failed                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | fixed                                                                                                                                                                |
| ---------- | ---------------------------------- | ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-12-17 | measure 1.3.0, before the commit   | first version of the two doors | case 3 (the fixture's `metrics` document had no official query, so the official-metric path stopped); 7 points in the closing list that changed a path: the official metric ignored the server, the activation list read for a server number, "ask the server what fires" with no tool for it, a long list wanted whole against the guard's row cap, one yes for a board and its charts, the connect step for the session's client, the same-stretch windows against one call per month | the 7 in the instructions; the official query and the time zone added to the fixtures (the case's expected path did not change)                                      |
| 2026-12-17 | measure 1.3.0, after run 1's fixes | the fixes above                | none of the 18; 4 points in the closing list: what the server path of the official metric still runs, the `showing N of M rows` edge case against splitting a list, the `metrics` document for a company metric, a key close to the question but not the same count                                                                                                                                                                                                                     | the 4. Left as they are: `sync_instructions.py` before a no-shell run, posting to a channel, building the live page, where a company number with no feature is saved |
