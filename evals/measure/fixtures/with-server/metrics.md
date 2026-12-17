---
key: DOC-7
title: Official metrics and OKRs
tags: [bb-measure:metrics]
---

# Official metrics

| metric               | definition                                    | library key             |
| -------------------- | --------------------------------------------- | ----------------------- |
| weekly active people | people with one activation event in the week  | `active_week`           |
| activation rate      | new people active in their first 7 days / new | `first_week_activation` |
| churned MRR          | MRR lost in the month (includes reductions)   | `lost_revenue`          |
| AI cost per active   | AI cost in USD / weekly active people         | `ai_spend_per_active`   |

## The official query: weekly active people

Who is left out: internal accounts. Split by plan (`plan`). Reference week: 2026-11-02 to
2026-11-08, 1,187 active people.

```sql
SELECT COUNT(DISTINCT user_id) AS active
FROM `events.product_events`
WHERE environment = 'production' AND is_internal = FALSE
  AND event_name IN UNNEST(@activation_events)  -- the activation list, from the usage document
  AND DATE(event_time, 'Europe/Lisbon') BETWEEN @week_start AND @week_end
```

## OKRs

- Q1: weekly active people from 1,200 to 1,500.
