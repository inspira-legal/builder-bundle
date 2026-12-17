# Show it for review: a visual before every review ask

Every time a bb skill asks the person to review, approve or pick something they need to see,
it shows that thing as a visual first, then asks. This page states the rule, which form fits
what is being reviewed, how interface work is checked on screenshots, how to find each tool,
and what to do when no visual tool is there. Every skill that asks for a review or an
approval follows it.

## The rule

- **Build the visual before the question.** The question names what the visual shows and
  carries its link, because the person answers from the dialog
  (`<plugin-root>/references/handoff-gate.md`).
- **A text dump or a bare file path is not a review surface.** A path says where the thing
  lives, not what it looks like, and a long block pasted into chat is read by nobody.
- **Show a change as a before and after.** The old version next to the new one, with what
  changed marked: two columns, two artboards, or the old line above the new one.
- **Keep it small enough to take in at once.** Show what the decision rests on, and link the
  rest.
- **Open every page you rely on.** A page, a canvas or a document a skill creates, updates
  or asks about is opened in the chat with the `Artifact` tool's `open` action in the same
  turn, with one line on what it holds. A pasted link alone is not enough.

## Pick the form by what is being reviewed

| what is reviewed                           | form                                     | how to make it                               |
| ------------------------------------------ | ---------------------------------------- | -------------------------------------------- |
| anything that fits on one screen (default) | an inline visual in the chat             | `mcp__visualize__show_widget`                |
| several decisions at once                  | a decision sheet                         | `<plugin-root>/references/decision-sheet.md` |
| an interface                               | a mockup, a canvas, or screenshots of it | `/bb:brisar`, in the medium the person chose |
| something too big to show inline           | an Artifact page                         | `Artifact` `quickstart`, `intent: "other"`   |

- **Anything that fits on one screen** is a flow, an architecture, a diff summary, a choice
  between options, a line to write, a setting. Draw it inline, then ask.
- **An interface** is a screen, a component, or a flow the person clicks through. It is
  reviewed on what the user would see, never on its code alone (below).
- **Something too big to show inline** is a board of many screenshots, a report with many
  findings, a dashboard. It goes on a page, and an inline visual can sum it up next to the
  question.

How much the visual explains follows the profile (`<plugin-root>/references/bb-config.md`):
with `technical_vocabulary` false, the labels on the visual use the product's words, and a
diff summary names what changes for the user before the file it changes.

## Interface work is checked on screenshots

Any interface change is checked on screenshots of the running thing, never only by reading
code. Run it in an isolated instance and capture it with the browser tools at hand: Claude
in Chrome, the built-in browser, the `run` skill, or the app's own screenshots. Capture each
task a user does, step by step, with the states it passes by, at a desktop width and at
390 px. `/bb:brisar`'s Deliver phase is where those screenshots are judged
(`<plugin-root>/skills/brisar/references/deliver-loop.md`).

The review ask for an interface shows those screenshots: a board of the final screens, the
before next to each changed one, and the critic's last verdict. When no tool could render
the interface, say so in one line, and never present a code reading as a visual check.

## Find the tools

The visual tools are often deferred. Load each one with `ToolSearch` before its first call,
and search before saying a tool is missing:

- **The inline visual**: `mcp__visualize__show_widget`, the default form. Call
  `mcp__visualize__read_me` first, once per session, then draw. It shows in this
  conversation only.
- **`Artifact`**: query `select:Artifact`. Its `quickstart` action, with the `intent` from
  the table, names the type to start from. A page it publishes is private.
- **A rendered file**: `SendUserFile` with `display: "render"` puts a Markdown, HTML, SVG or
  image file in the side panel.

## When no visual tool is there

Use the next form in the table that is there. With none of them, write the review as a
Markdown file in the session's folder (tables, a Mermaid diagram for a flow, the before and
after as two fenced blocks), send it with `SendUserFile` and `display: "render"`, and say in
one line which tools were missing. Then ask.

## In a front

A front (`<plugin-root>/references/front-contract.md`) has no chat with the person, so the
visual travels as a page or a file: publish it as an Artifact, or write it as an SVG or HTML
file in the notes folder, and send its link or path with the question. The orchestrator
shows it before it relays the question.

## Keep it private

Pages stay private: never share one and never change its sharing. Write no secret, token or
credential into a visual; a value that has to appear is shown masked.
