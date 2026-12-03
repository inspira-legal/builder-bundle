---
name: spec
description: Agrees on what to build before any code, then builds it when you say so. It writes a spec with you, settling the open questions one at a time, the expected behavior and the order of the work, and its build mode runs a written spec task by task, reviewing and shipping the result when you ask it to. Use when someone says "escreve a spec", "vamos planejar", "o que a gente deve construir", "vamos discutir antes de construir", "quero fazer uma feature nova", "write the spec", "let's plan", "spec this out", and to build one, "implementa a spec", "constrói as tarefas", "bora construir", "executa a spec", "constrói e já sobe", "faz tudo", "implement the spec", "build it", "run the tasks". Not for a small mechanical change (just make it), framing whether the problem is worth solving (use /bb:discover), designing the screens (use /bb:brisar) or landing a branch that is already built (use /bb:ship).
license: MIT
metadata:
  author: Athena Briana - github.com/athenabriana
  version: 4.0.0
---

# Spec

`<plugin-root>` is `${CLAUDE_PLUGIN_ROOT}`: use that directory wherever this skill or a page it
reads writes `<plugin-root>`. Before the first step, run
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/sync_instructions.py"` once: it keeps
`~/.claude/BUILDER-BUNDLE.md` in step with this version, and when it prints `no-profile`,
offer `/bb:profile` once at the end (`<plugin-root>/references/bb-config.md`).

Reach a **shared understanding of the idea before any code**, then build against it. What matters is the alignment; the spec is where it lands: a document written to be read, not a form to fill. You and the model converge on what you're building, then build fast against it.

> The point was never a template; it was building context and discussing before building. The spec keeps that: the converged conversation, written down for whoever builds from it.

**A spec is a plan.** It says what gets built, the business rules, the expected behavior and the order the work runs in. The technical details are the builder's: the task agent settles them at build time, with the code open. A technical risk you see goes in `## Attention points`, named and with no solution. `references/spec-format.md` carries the whole format.

## Pick the mode

Read the request, then load only the reference of the mode it asks for.

| mode                | when                                                                                                                              | read                        |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------- | --------------------------- |
| **Align** (default) | an idea to agree on: `/bb:spec`, "write the spec", "let's plan"                                                                   | `references/align.md`       |
| **Build**           | `/bb:spec build [slug]`, or a request to build a spec that exists: "implement the spec", "build it", "run the tasks", "do it all" | `references/build.md`       |
| **Export**          | a shareable product or UX document for readers outside this session                                                               | `references/export-spec.md` |

The modes chain in one run. Align ends at its exit gate, and a `Build` pick there goes straight into build mode with the scope the gate already settled, so build mode asks nothing more. A build request with no spec for the work runs align first. A build that finds a business rule or a behavior missing stops and comes back to align to re-spec it.

## Export mode: a shareable product/UX spec

When the audience is beyond this session (a designer picking it up in Figma, a dev team without the spec's context, stakeholders), export the converged spec as a product spec document. Format, auto-sizing (spec/content/tasks), the hypothesis-OKR-metric trio rule, and UI copy voice rules live in `references/export-spec.md`; load it only when exporting. The spec in `.bb/` stays the source of truth; the export is a rendering of it.

## Don't fabricate

Before asserting how something works: check the codebase, then its docs, then the web (the research report, when the idea needed one); if you still don't know, **say so**. A wrong assumption here cascades into the build, and a draft full of confident guesses is worse than one that flags what it's unsure of. Uncertainty flagged beats confidence invented.

## Don't fabricate

Before asserting how something works: check the codebase, then its docs, then the web (the research report, when the idea needed one); if you still don't know, **say so**. A wrong assumption here cascades into the build, and a draft full of confident guesses is worse than one that flags what it's unsure of. Uncertainty flagged beats confidence invented.

## Hand off: the gate decides whether to roll on

Align always ends at a validated `.bb/<slug>/spec.md`; the spec is the durable asset either way. The gate's two answers decide what happens next, and every build path is build mode on that slug, at the scope the second answer sets:

- **Build, nothing ticked:** it loads this spec as the intent, builds every task, and stops ready to ship, where it offers `/bb:ship`.
- **Build, with `Review the branch`:** the tasks, then `/bb:review` over the branch, with the findings applied before that same offer.
- **Build, with `Ship`:** the tasks, then `/bb:ship` settles the destination and ships it.
- **Build, with both:** the review runs on the branch before the ship, so the fixes land in the same branch the tasks produced and the PR opens from code that was already read.
- **Stop here:** leave the spec and say the next step plainly: "Spec saved at `.bb/<slug>/spec.md`. To build it later: `/bb:spec build <slug>`, which asks what runs after the build."

**Safety valve:** if building reveals that a business rule or a behavior is missing, or contradicts another, the build stops and hands back to align to re-spec. That's the signal alignment was incomplete. A technical gap is not: the task agent settles it and records the choice.

## Bundled resources

- `references/align.md`: the align mode. Sizing, the upstream records, the loop, the behavior map, the exit gate, the spec review and how the alignment lands on disk.
- `references/build.md`: the build mode. Spec selection, the scope question, the dispatch through `<plugin-root>/workflows/build-tasks.js`, the `status` lifecycle, and the chain into review and ship.
- `references/spec-format.md`: the spec's format, paired with `scripts/lint_spec.py`, which enforces the mechanical half.
- `references/draft-first.md`: what a draft spec must cover, and how its gray areas become tool questions with a recommended pick.
- `references/export-spec.md`: the shareable product or UX spec format, loaded only in export mode.
