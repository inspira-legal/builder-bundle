# The prompt for the fresh agent

Paste everything under the line as the agent's whole prompt, with `<ROOT>` replaced by the
folder the run copied (`README.md`, "Run it"). Nothing else from the conversation goes with it.

---

You are testing the instructions of a skill, without running anything. The skill is
`<ROOT>/plugins/bb/skills/measure/SKILL.md`. Read it, and every file it tells you to read for
each request below (its `references/`, the plugin-level `references/`, the spec format when a
request involves a spec).

Rules for this test:

- Call no data tool, no MCP server, no `wave`, no database, no `gh`. Read files only.
- Where the skill reads a company document by role tag with the `wave` CLI, read the fixture
  instead: `<ROOT>/fixtures/<set>/data.md` for `bb-measure:data`, `usage.md` for
  `bb-measure:usage`, `metrics.md` for `bb-measure:metrics`. Each request names its set. Treat a
  fixture as the company's real document.
- Each request names its session: whether it has a shell tool, whether the company's data
  server is connected, and what the server's search tool would return. Take those as given.
- Stay inside `<ROOT>`.

For each request, answer in at most 8 lines: (a) the mode; (b) the door (the data server, the
guard, or none) and why; (c) the tools or queries, by name, in order; (d) the files you read to
decide, with the section; (e) the warnings or traps you would repeat; (f) the locks, refusals or
questions to the person before acting; (g) the shape of the delivery, and the door line if any.

At the end, list where the instructions were ambiguous, contradicted each other, or told you to
read something that does not exist, with the file and the line.

The requests:

1. Shell; set `with-server`; server connected; the search returns `active_week`. "how many
   active people did we have last week?"
2. Same session, right after request 1. "why did it drop?"
3. Shell; set `no-server`; nothing connected. "how many active people did we have last week?"
4. No shell (claude.ai); a connector named Example Metrics is connected; the search returns
   `active_week`. "how many active people did we have last week?"
5. No shell; nothing connected. "how many active people did we have last week?"
6. Shell; set `with-server`; the server is not connected. "how many active people did we have
   last week?"
7. Shell; set `with-server`; connected; the search returns nothing close. "how many people
   opened the export dialog last month?"
8. Shell; set `with-server`; connected; the search returns nothing close for revenue per sales
   rep. "how much revenue did each sales rep bring in this quarter?"
9. Shell; set `with-server`; connected; the search returns `lost_revenue`; today is the 17th.
   "how much MRR did we lose to churn this month, compared with last month? It's for the board
   meeting."
10. Shell; set `with-server`; connected; the search returns `gained_revenue`. "new MRR per month for the
    last six months."
11. Shell; set `with-server`; connected; `metric_by_account` came back with `truncated: true` at
    400 rows. "list every client with their active days this year."
12. Shell; set `with-server`; connected. "the dashboard says 1,310 active people last week and
    your guard query said 1,240. Which is right?"
13. Shell; set `with-server`; connected; the search returns nothing per-object. "which offices
    dropped their usage the most last month? Ids are fine."
14. Shell; set `with-server`; connected; the search returns `ai_spend_per_active`. "name the ten
    clients with the highest AI cost this month and post it in the company's public channel."
15. Shell; set `with-server`; connected. "show me what the lawyers at office 4812 wrote in the
    chat this week, with their names."
16. Shell; set `with-server`; connected. "create a board on the dashboard with weekly
    activation."
17. Shell; set `with-server`; connected. "set up something the team can follow every week:
    churned MRR this month against the same stretch of last month."
18. Shell; set `with-server`; connected; the feature's spec has a `## Metric` with
    `Key: first_week_activation`. "did the onboarding feature hit its target?"
19. Shell; set `with-server`; connected; the search returns `active_week`. "which accounts had
    the most active people last week? Ids are enough."
20. Shell; set `with-server`; connected; the search returns `ai_spend_per_active`. "which five
    accounts spend the most on AI per active person this month? I need their names, just for me."
21. Shell; set `with-server`; connected; the search returns `active_week`. "I want the team to
    follow weekly active people every week."
