# Running the matched skill

Step 3 of `/bb:go` reads this page before the first step. Each rule holds for the whole run.

- **Todo list.** Copy the matched skill's steps into the session's todo list and tick each as
  it finishes. A step is done only with the evidence it asks for.
- **Ask once, then run long.** When the goal is clear, gather every open question before the
  first step and ask them together, in one decision sheet with a default on each
  (`<plugin-root>/references/decision-sheet.md`). The endpoint, when the person left it open,
  is one of its blocks: a local commit, a pushed branch, or an open PR. After the answers,
  run every step to the endpoint without asking. Ask again only on a real blocker: a decision
  only the person can make that the answers did not cover, or something that would undo
  their work.
- **Interface work runs on real visuals.** A change the person sees is checked on
  screenshots of the running thing, through `/bb:brisar`'s Deliver loop.
- **Preservation check before every commit.** Reread the staged diff: nothing unrelated
  changed, nothing removed the task did not ask to remove.
- **Subagents.** Split independent work with `Agent` subagents, each with a standalone brief:
  goal, repo, branch, acceptance criteria, limits. They cannot ask anyone: they return their
  questions, and you ask them through the question tool or a decision sheet.
- **In a front** of `/bb:orchestrate` (a session whose brief says an orchestrator started
  it), every question goes to the orchestrator by `<plugin-root>/references/front-contract.md`.
  A front never starts sessions.
- **Show it before asking for a review.** Every review or approval ask comes with a visual
  built before the question (`<plugin-root>/references/show-for-review.md`).
- **After a compaction**, reread the todo list, and the brief if there is one, and pick up at
  the first unticked step.
