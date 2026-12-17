---
key: DOC-5
title: Product data, where it lives and how to count it
tags: [bb-measure:data]
---

# Product data

## 1. The database

Events live in the warehouse `bigquery`, project `example-analytics`, table
`events.product_events`. Every query filters `environment = 'production'` and drops the test
workspaces (`is_internal = FALSE`). Days are counted in `America/Sao_Paulo`, and weeks run Monday to Sunday. The plan is the
`plan` column. A person is `user_id`. A client (an office, the company
account) is `workspace_id`; its display name is in `workspaces.workspace_name`.

## 2. The dashboard

The company's charts live at `https://dashboard.example.com/analytics`. Each board has its own
link, shown by the server's board listing.

## 3. The data server

The company serves its metric library through an MCP server, **Example Metrics**.

- **Connect:** in Claude Code, `claude mcp add example-metrics https://metrics.example.com/mcp`;
  on claude.ai, Settings > Connectors > Example Metrics.
- **Find a metric:** `find_metrics`, with the question in plain words. It returns the closest
  library keys with their definition.
- **Query:** `run_metric` (a key, a period, a granularity), `metric_clients` (the per-client
  listing behind a metric), `list_boards`, `create_board`, `create_chart`.
- **Scopes a measurement may use:** `data`, `finance`.
- **Scopes a measurement must not use:** `people:read` (names and e-mails of people).
- **Limits:** a listing stops at 500 rows and says `truncated: true`; a period longer than 92
  days is refused at day granularity.

The library holds usage (active people, activation), funnels, retention, revenue (MRR, new MRR,
churned MRR), cost of AI and client health.

## 4. Traps

1. `churned_mrr` counts a reduction as churn; `mrrAfter = 0` is an exit.
2. Revenue is dated by the registration date, not the contract date.
