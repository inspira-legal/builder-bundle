# Sources

Read this in both modes, before the first query. It says which company documents to read, how
the anchor becomes ids, what each of the two lanes reads, and how to tell an empty answer from an
absence.

## The company documents

Read them by tag, as the plugin-level `references/company-definitions.md` states, and read each
one whole.

| tag                     | what this skill takes from it                                               |
| ----------------------- | --------------------------------------------------------------------------- |
| `bb-measure:data`       | the warehouse, the event table, the filters every query carries, the users  |
| `bb-measure:usage`      | the activation rule and where the list lives: which events count as use     |
| `bb-debug:environments` | the projects, the services, where each service writes its logs              |
| `bb-debug:service`      | for each feature the journey touches: its ids, log messages, known failures |
| `bb-measure:access`     | the step to give when the warehouse credential fails                        |
| `bb-debug:access`       | the step to give when a log read is denied                                  |

Then the postmortems closest to the symptom, found by kind as that page states. A known failure
in a `service` document or a postmortem is checked first, before any new hypothesis.

## From the anchor to ids

The anchor is already an id (`SKILL.md`, Step 0). No query returns an id: a column named like a
person or an account is refused by the guards, so every query filters by the id inside it and
returns counts.

1. **The user or the account.** For a user, one `warehouse --id` read: whether the account
   belongs to the company itself, the first and the last event. For an account, one `db_read.py`
   read: the people in it, with the internal ones counted apart, and the first and the last event.
2. **The account's state.** Active or not, the plan, the seats, and the date it left when it did,
   from the table the `data` document names for accounts.
3. **The decider.** The person who signs or decides the renewal, named by role. Take the role from
   the voice lane (a sale message, a meeting note), never from a guess, and ask the person for
   the decider's user id from the admin. Read the decider's use with that id, apart from the rest:
   an account can look stable while the decider stopped.
4. **The numbering.** Inside the account queries, number the people by their first event
   (`ROW_NUMBER` over the first event, in a `WITH` step) and return that number, never the id.
   That number is `user_N` in the report, the same on every query of the run.

## The product lane

Per day, for the user or the account, from the event table:

- **Use:** the requests or messages sent, and the people active that day by the activation rule.
- **Failures the person saw**, each type apart, with its breakdown (an upload failure by reason,
  a search with no result by source). Every type goes through the false positive step of
  `complaint.md` before it counts.
- **Latency:** the response time against the platform's median in the same week.
- **Features shown and not used:** a help, a suggestion or a new feature highlighted, against the
  clicks it got.
- **Fixes and deploys** that touched the path of a failure, as dated markers.

The logs and the traces fill what the events do not carry. Read them through `logs`, by the ids
the events gave (a task, a request), in the services the `environments` document names. When a
trace says which model answered, it wins over the label a log line carries, which can be stale.
A trace tool or a session replay tool is read only where a `service` document says how;
otherwise it is a gap.

## The voice lane

What the client said and what the team did, per event: the sale (seats, monthly value, channel,
who sold), each request for help, each feedback, how the team rated the account that week, each
bug reported and whether someone told the client it was fixed, the stated reason to leave.

Search by the account's name, by the symptom and by the feature, in every source the session
reaches: the team chat, the support inbox, the meeting notes, the CRM, the documentation base.
Name each source read, and each one that was out of reach, in "Premissas e lacunas". A meeting
transcript and a summary written by a tool both get names and numbers wrong: confirm a number
heard there with the person before it becomes an argument.

## An empty answer

An empty read is never "no use" or "no error". Before saying something did not happen, name which
of the four you ruled out: the event name (the catalog renames events between the code and the
warehouse), the table, the retention of the source, and the region of the query.

## Times

The warehouse and the logs store UTC. The report writes the company's local time and says so in
its header line.
