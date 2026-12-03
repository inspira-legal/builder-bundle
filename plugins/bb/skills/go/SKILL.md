---
name: go
description: Routes a non trivial engineering request to the bb skill that holds its steps, before any code is edited. It matches the request (a feature, a bug, a review, a screen, a bar to reach, a lesson, an error in a running environment, outside research, a project of several fronts), sizes the route from five facts with scripts/route.py, runs that skill from the todo list, and stays on for later turns. While it runs it never estimates time or effort, asks through the question tool or a decision sheet with a recommended default, and leaves the merge to a person. Use when someone says "/bb:go", "usa o bb", "faz isso direito", "por onde eu começo", "qual skill do bb eu uso", "corrige e já sobe", "quanto tempo isso leva", "use bb", "do this properly", "where do I start", "which bb skill", "fix it and ship it", "how long will this take". Not for a one line change (just make it), a question about Claude Code, or a request that already names its bb skill (run that skill).
license: MIT
metadata:
  author: Athena Briana - github.com/athenabriana; ported from ss's /ss:go
  version: 1.0.0
---

# Go

`<plugin-root>` is `${CLAUDE_PLUGIN_ROOT}`: use that directory wherever this skill or a page it
reads writes `<plugin-root>`. Before the first step, run
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/sync_instructions.py"` once: it keeps
`~/.claude/BUILDER-BUNDLE.md` in step with this version, and when it prints `no-profile`,
offer `/bb:profile` once at the end (`<plugin-root>/references/bb-config.md`).

One entry point. Match the request to the bb skill that holds its steps, size the route, run
the skill. The skills keep their own entry points and their own steps; this router picks one,
sizes it, and holds the run to the rules in step 3.

## 1. Match a skill

| request                                                                                             | skill                   |
| --------------------------------------------------------------------------------------------------- | ----------------------- |
| a feature or a change of behavior: agree on it, then build it                                       | `/bb:spec`              |
| a spec that already exists, to build: "implement the spec", "run the tasks"                         | `/bb:spec build [slug]` |
| a defect with a short report: a pasted error, a stack trace, "this fails"                           | `/bb:bug-fix`           |
| an error in a running environment, development or production, whose cause the code alone can't show | `/bb:debug`             |
| judge a diff: the current branch, or a PR by number; "what could break" runs its `edges` front      | `/bb:review`            |
| land a branch: commit, push, open or finish a PR, green CI                                          | `/bb:ship`              |
| design a screen, a prototype, or judge one with no diff                                             | `/bb:brisar`            |
| improve what exists until a measured bar is met: "until parity", "until it passes"                  | `/bb:iterate`           |
| a lesson to keep: "remember this", "make this mistake impossible"                                   | `/bb:learn`             |
| a decision that rests on facts outside this repo: other projects, docs, libraries, references       | `/bb:research`          |
| a project of several fronts, PRs or parallel sessions                                               | `/bb:orchestrate`       |

Read the matched skill's `SKILL.md` and run it from its first step.

- **Two fit:** ask through the question tool which one, recommended pick first.
- **A whole flow** ("fix it and ship it", "spec it and build it") is one run with its scope set:
  `/bb:bug-fix` then `/bb:ship`, or `/bb:spec` with `Build` and the ship ticked at its gate,
  without asking again between them.
- **None fits:** say which skill is closest and why it falls short, then do the work by hand
  under the rules in step 3. A question about the code alone is answered in place, with the
  evidence; a summary of the branch is `/bb:gather-branch-context`.

## 2. Size the route

A request that changes code, and runs through a skill with no route of its own, records five
facts before the first edit: **blast radius** (low, medium, high), **reversible** (yes, no),
**data or auth** (yes, no), **coverage** (good, some, none) and **files** (how many). Then:

```bash
python3 <plugin-root>/scripts/route.py --blast-radius <low|medium|high> --reversible <yes|no> \
  --data-or-auth <yes|no> --coverage <good|some|none> --files <n>
```

It prints one line, `<route>: <reason>`, the same for the same facts on every run. Say the
route and its reason in one line. `references/route.md` says what each route runs around the
matched skill, the overrides, and the mechanical gate; read it once the route is known.
`/bb:bug-fix` sizes its own route with the same script, and `/bb:spec build`'s scope question
already settles how far its run goes.

## 3. Run it

Read `references/run.md` before the first step: it holds each rule below in full.

- **Todo list.** The matched skill's steps, ticked only with their evidence.
- **Ask once, then run long.** One decision sheet before the first step, the endpoint among
  its blocks, then every step to the endpoint without asking, except on a real blocker
  (`<plugin-root>/references/decision-sheet.md`).
- **Show it before asking for a review** (`<plugin-root>/references/show-for-review.md`).
- **In a front** of `/bb:orchestrate`, every question goes to the orchestrator
  (`<plugin-root>/references/front-contract.md`).
- **No time or effort estimates**, relative ones included. Size is scope: files, steps, PRs.
- **The merge stays with a person**, and only once the review loop's verdict covers the head
  (`<plugin-root>/references/review-gate.md`). Green CI alone is not enough.
- **Be honest, not agreeable**: a decisive recommendation, the tension named. Prose follows
  `<plugin-root>/references/doc-style.md`.

## 4. Watch for a repeated correction

When the same class of correction lands a second time in one session, offer `/bb:learn`
through the question tool, once per class, after the current step finishes.
`references/repeated-correction.md` says what a correction and its class are, and what
follows a yes or a no.

## 5. Close

Say what changed, what is verified and by what evidence, the `Goals:` line on the standard and
intensive routes, what is left, where the run stopped and why, and the choices made without
asking. End at the matched skill's own gate (`<plugin-root>/references/handoff-gate.md`),
unless the scope was authorized up front.

The router stays on for later turns: it applies when a request matches and keeps out of the
way otherwise. The person turns it off by saying so.
