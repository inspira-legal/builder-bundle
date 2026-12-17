# Decision sheet: several decisions in one form

A _decision sheet_ is one inline form in the chat where each decision is a block: the
question, one short line of context under it, then the options, the recommended one first.
The person answers every block and presses **Continue** once. This page says when to use
one, how to build it, how to read the answer, and what to do when the visual tool is
missing.

## Pick the question tool or a sheet

Use the question tool (`AskUserQuestion`) for:

- **One decision whose options speak for themselves**, a handoff gate among them
  (`<plugin-root>/references/handoff-gate.md`).
- **The fallback when the visual tool is missing**, by the last section below.

Use a decision sheet for:

- **Two or more decisions at once**, such as the goals and the round cap of a loop
  (`<plugin-root>/references/goal-loop.md`).
- **A decision that needs a line of context to make sense.**
- **A decision that needs typed details**: a reason, a name, free text, or a date that is a
  calendar fact the person owns. A date is never a deadline for the agent's work.

Every decision, in either form, carries a recommended pick. A list of open questions written
in prose is not a way to ask: it has no answer path, and the run stalls on it.

When the decision rests on something the person has to see, show that first, by
`<plugin-root>/references/show-for-review.md`.

## Build the block

Every decision is one block, in this order:

1. **Question.** Asked as a question, not a field label: "Where should the status view
   live?", not "Surface:".
2. **Context.** One muted line right under the question, at most about 90 characters: the
   fact the choice rests on. No recommendation here, so the person reads the facts first.
3. **Options.** Two to four. The recommended pick comes first and its subtitle says so
   ("Recommended: ..."). Each subtitle says what that pick does or costs. A decision that
   needs typed details takes a text input instead.
4. **Other**, when a reasonable answer is missing from the list.

After the last block comes one notes field, then **Skip** and **Continue**. The header reads
"<subject> details", where the subject is what is being decided.

Draw it with the inline visual tool, by its `elicitation` guidance:

1. Load the tools with `ToolSearch` when they are deferred.
2. Call `mcp__visualize__read_me` with `modules: ["elicitation"]`, once per session.
3. Call `mcp__visualize__show_widget` with the form, each option carrying a `data-value`
   that is its id, so the answer comes back clean.

How each block is worded follows the profile (`<plugin-root>/references/bb-config.md`): with
`technical_vocabulary` false, the context line and the options use the product's words, and
with `reads_code` false a decision about code is asked as what changes for the user.

## Read the answer

The answer arrives as the person's next message, on one line:

```
Status view details · Status surface: pane · Packaging: own-plugin · Notes: start read only
```

1. **Split it** after the header on `·`, and split each part at its first `: `. Each label
   is a block's name.
2. **Map each value back** to the option's `data-value`, or take the person's own words when
   they picked **Other**.
3. **Act on what came back.** A block missing from the line is still open: ask it again on
   its own, through the question tool.

**Skip** decides nothing: take no recommended pick as chosen. Say in one line which
decisions are still open and what waits on them. When an **Other** answer or the note is a
question, answer it in plain text, keep the answers the person gave, and ask only what the
explanation left open.

## In a front

A front (`<plugin-root>/references/front-contract.md`) does not draw the sheet. It sends the
same blocks to the orchestrator in one message, each with its question, its context line,
its options and the recommended pick first, then ends the turn. The orchestrator draws the
sheet in its own chat and sends the answer back quoted.

## When the visual tool is missing

Ask the same decisions through `AskUserQuestion`, at most four per call, the highest stakes
first. Put each block's context line after its question, in the same `question`, so the
dialog still carries the facts. The recommended pick stays first, with "(Recommended)" in its
label. A typed detail becomes the **Other** answer of its question. More than four decisions
go in a second call after the first is answered.
