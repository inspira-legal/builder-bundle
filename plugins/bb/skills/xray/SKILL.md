---
name: xray
description: Tells the story of one user or one client account from the company's own data, read only. It opens by asking whether the case is a bug someone reported or a use to understand. A bug runs the complaint x-ray (the journey, a real error or a false positive, new or old, already reported, and whether the complaint holds). A use runs the account timeline (usage and failures per day beside what the client said and what the team did, what they use most, the warning signs). Both close with an FCA in the format of /bb:fca and a short summary to read before the next conversation. Use when someone says "raio-x do usuário", "isso é bug?", "o cliente reclamou de", "a conta X está em risco?", "por que a conta Y cancelou", "linha do tempo da conta", "o que esse escritório usa", "prepara a reunião com o cliente", "x-ray this account". Not for an error with an id and no person behind it (use /bb:debug), a usage number across the whole product (use /bb:measure) or a deviation with no user or account (use /bb:fca).
license: MIT
metadata:
  author: Vinicius Salgueiro - github.com/Viniciusalgueiro
  version: 1.0.0
---

# Xray

Tell what happened to one user or one account, since when, how many people it reached and why,
from the company's own data. The report is for whoever talks to the client next: the technical
channel after a bug, the account manager before a meeting. It ends in a summary that person
reads in one minute.

Everything that belongs to the company (the warehouse and its tables, the events that mark usage
and failure, the services and their logs, the known failures, the postmortems) is read at run
time from the documents `/bb:measure` and `/bb:debug` already read, under the plugin-level
`references/company-definitions.md`. Nothing of it is written here. The client's voice comes from
every source the session can reach, found as `references/sources.md` states.

## Step 0: bug or use

Ask before any read, unless the request already says which. With the anchor in hand it is one
`AskUserQuestion`:

```
question: "Is this a bug someone reported, or a use you want to understand?"
options:
  - "A bug". A person said something went wrong. I rebuild the journey, tell a real error from a false positive, and say whether the complaint holds.
  - "A use". An account or a user to understand: what they use, how it changed, whether it is at risk. I build the timeline and the summary for the next meeting.
```

Lead with the pick the request points at and mark it `(Recommended)`: "A bug" when it quotes a
complaint, "A use" otherwise.

The anchor is an id the product's admin shows: the user id for one user, the account id for an
account. When the request has none, ask both at once in a decision sheet
(`<plugin-root>/references/decision-sheet.md`): the bug or use block above, with the same
recommended pick, and a block where the person types the id. When the person has only an email or
a name, they look the id up in the admin themselves: an email never goes into a query. Ask the
rest only after the first reads, anchored in what the data showed, as each mode's reference
states.

## The guard, before any read

The locks live in the scripts, not in this text. The skill only never works around them.

- **The rows of one user** go through `/bb:debug`'s guard,
  `<plugin-root>/skills/debug/scripts/gcloud_read.py`, which `/bb:debug` owns: `warehouse --id`
  with the user id, one SELECT filtered by `= @id`. The same guard reads the logs (`logs`), opens
  and deletes the run directory (`start`, `close`), and runs every draft through the personal data
  check (`check`).
- **The account's fields and the whole product's numbers** go through
  `<plugin-root>/scripts/db_read.py`, which `/bb:measure` owns: a `WITH` query filtered by the
  account id inside it, with the filters of the `data` document, that returns aggregates only.
  Every number per person is computed inside the query, so no row per person leaves the
  warehouse.
- **Only through the scripts.** Never the cloud CLI, the warehouse CLI or a database client
  directly. Long reads run in the background.
- **The queries are kept.** Each query and its output go to `.bb/<account>/xray-sql/<date>/`,
  one `NN-name.sql` beside its output, so a number in the report points at the file that
  produced it. The run directory holds only the log reads and the drafts.
- **People are never named, and the report carries no id.** In the report a person is `user_1`,
  `user_2`, numbered by first use, or a role the client stated ("the partner who decides"). No
  email, no name, no id, and nothing a person wrote or received: only metadata (counts, types,
  sizes, latencies, times). Evidence cites the query file and the timeline row.
- **Each person uses their own credential** and logs in themselves. When it fails, read the
  `access` document and give the person its step.

## The modes

| mode      | Step 0 answer | read                                                                            |
| --------- | ------------- | ------------------------------------------------------------------------------- |
| Complaint | a bug         | `references/sources.md`, `references/complaint.md`, then `references/report.md` |
| Account   | a use         | `references/sources.md`, `references/account.md`, then `references/report.md`   |

The two modes cross. A complaint report carries the account's short timeline, and the account
mode runs every failure type through the false positive step of `references/complaint.md`
before it counts.

## The FCA

Both modes close in FCA, in the format of `<plugin-root>/skills/fca/references/report.md`, with
the method of `<plugin-root>/skills/fca/references/build.md`. `/bb:fca` owns both; this skill
borrows them and keeps the format whole: sections, columns and the block of each cause. The FCA
lives inside the xray report, and the timeline is its evidence.

## Where the report goes

`.bb/<account>/xray.md`, with its queries in `.bb/<account>/xray-sql/`, where `<account>` is a
short name for the account, never an email or an id.
Resolve the `.bb/` root and follow the folder's rules as
`<plugin-root>/references/spec-state.md` states. When someone else will read it, build the
shareable page too, as `references/report.md` describes.

## In a front

In a front (a session `/bb:orchestrate` opened), Step 0, the gate and every question between them
go through the orchestrator, as `<plugin-root>/references/front-contract.md` states.

## Handoff gate

Close with one gate, in the format of `<plugin-root>/references/handoff-gate.md`, after `check`
passed and `close` ran. `close` deletes only the run directory: the queries and the chart's
input stay in `xray-sql/`, where the page reads them.

After a complaint:

- **"Find the technical cause (Recommended)"**: I invoke `/bb:debug` with the task or request id
  the journey pointed at. Offer it only when the complaint holds and its technical cause
  is still a hypothesis.
- **"Spec the fix"**: I invoke `/bb:spec` for the first `corretiva` action that changes the
  product, with the report as the source.
- **"Stop here"**: the report stays at `.bb/<account>/xray.md`; run `/bb:xray` again to update it.

After an account:

- **"Build the page (Recommended)"**: I build the shareable page from the report, with the
  timeline chart inside the Fato and the summary at the end. Offer it only when it was not built.
- **"Spec the alert"**: I invoke `/bb:spec` for the action the non-detection cause produced.
- **"Stop here"**: the report stays at `.bb/<account>/xray.md`; run `/bb:xray` again to update it.

## Edge cases

| WHEN                                                | THEN                                                                       |
| --------------------------------------------------- | -------------------------------------------------------------------------- |
| the session has no shell tool                       | stop before any read; offer to review what the person brought, not checked |
| the cloud login expired                             | stop and ask the person to log in; the skill can't log in for them         |
| a company document or the `wave` CLI fails          | stop as the plugin-level `references/company-definitions.md` states        |
| the anchor matches no one, or more than one account | say what matched and ask which one; never pick by guess                    |
| the account belongs to the company itself           | say it is internal and out of the client numbers; go on only when asked    |
| a read answers empty                                | name which of the four you ruled out (`references/sources.md`)             |
| a source has no guarded path                        | write it as a gap under "Premissas e lacunas", with what it would change   |
| the person asks what a user wrote                   | refuse and offer the metadata that answers the same question               |
| `check` finds personal data in the draft            | fix the line it names before the person sees the report                    |
