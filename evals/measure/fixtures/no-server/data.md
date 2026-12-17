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
link.
