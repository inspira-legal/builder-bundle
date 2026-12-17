---
key: DOC-26
title: Activation, what counts as using the product
tags: [bb-measure:usage]
---

# Activation

**The rule:** an event is an activation event when a person chose to use a feature to do their
work (sent a request, generated a document), not when they only looked or were shown something.

**Where the list lives:** a catalog in code, `example-org/app`, file `src/analytics.config.ts`,
branch `main`. An event marked `activation: true` counts.
