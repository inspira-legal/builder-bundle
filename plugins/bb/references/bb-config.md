# The config: `~/.claude/bb.config.json`

One calibration, asked once, that every bb skill reads. What the person does is a fact
about the person, so it is not asked per project and it is not stored per project. The
same file carries the one setting that is about the plugin instead of the person:
whether bb writes its custom instructions into `~/.claude` at all.

`/bb:profile` is the only writer of this file, and `scripts/sync_instructions.py` is the
only writer of the two files this one decides. Every other reader is a skill reading a
flag it needs.

## Location

`~/.claude/bb.config.json`, expanded from `Path.home()`. Outside the plugin on purpose:
the install path carries the version (`plugins/cache/inspira-legal/bb/<version>`), so
anything written inside it is lost on the next update. JSON because the writer is Python
and `json` is stdlib; a script every skill runs first cannot carry a dependency.

## Schema

```json
{
  "version": 1,
  "custom_instructions": true,
  "profile": {
    "reads_code": true,
    "uses_terminal": true,
    "technical_instructions": true,
    "technical_vocabulary": true,
    "design_tools": ["figma"],
    "calibrated_at": "2026-08-19"
  }
}
```

| flag                     | true means                                              |
| ------------------------ | ------------------------------------------------------- |
| `reads_code`             | reads and edits the code, wants the reasoning behind it |
| `uses_terminal`          | runs commands and git without being walked through them |
| `technical_instructions` | reads a command on one line and knows where to run it   |
| `technical_vocabulary`   | reads `scaffold`, `branch` and `MCP` without a gloss    |

`calibrated_at` is an ISO date, written by `/bb:profile` and read by nobody. It is there
so a person can see how old the answers are.

`design_tools` is a list, not a flag: the canvas design tools that are part of the
person's day, drawn from `figma`, `paper` and `pencil`. Code and Claude design are not
values here because they need nothing and are always offered. The list has one rule of
its own, missing and empty are different answers, and it lives under Reading it below.

## `custom_instructions`

Whether bb keeps its custom instructions in `~/.claude`. `true`, the default, and
`BUILDER-BUNDLE.md` holds the operating frame plus the profile block while `CLAUDE.md`
imports it. `false` and both go away: the import block leaves `CLAUDE.md` and the file is
deleted. Frame and profile travel together, because the frame names the profile block as
the section that closes it, and half of it is worth less than either half whole.

It sits beside `profile` rather than inside it because it is not a fact about the person.
Turning it off costs what the frame is for, re-establishing the thread after a context
compaction; what it buys is a session where nothing from bb arrives unasked. The four
flags stay written either way, and every skill that runs still reads them, from this file
rather than from the session: with `false` there is no `BUILDER-BUNDLE.md` to read them
from, so a skill that needs a flag reads `~/.claude/bb.config.json` itself.

## What gets written, and where

`scripts/sync_instructions.py` owns two files. `/bb:profile` runs it right after writing
the config, and every other bb skill runs it once before its first step, through the line
that opens its `SKILL.md`. bb registers no session hook, so this is how an update reaches
`~/.claude`: the frame lives inside the versioned install path, and the first bb skill
after an update finds the file missing or written by an older version and rewrites it.
A session that never asks for a bb skill runs nothing of bb's.

The script prints the state it left, one word: `current`, `written`, `no-profile`,
`opted-out` or `frame-missing` (a broken install with no `references/operating-context.md`,
so nothing was written), with `import-blocked` on a second line when a half written block
kept the import out. A skill reads only `no-profile`, and offers `/bb:profile` once at its
end; `frame-missing` is said once in its close, with a reinstall as the fix.

| file                          | what is in it                                                                                                                     |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `~/.claude/BUILDER-BUNDLE.md` | the whole file is bb's: `references/operating-context.md` plus the profile block, under a header naming the version that wrote it |
| `~/.claude/CLAUDE.md`         | three lines fenced by `<!-- bb:start -->` and `<!-- bb:end -->`, holding the import `@BUILDER-BUNDLE.md`                          |

Five rules bound the writing, and together they are what makes it safe to run on every
skill run:

- **A half written block stops the writer.** A `<!-- bb:start -->` with no
  `<!-- bb:end -->` after it is a file in a state the writer does not understand, so it
  writes nothing into it at all. The instructions file is still written; the import is
  not, until the markers pair up again or both go.
- **Only between the markers.** `CLAUDE.md` is a file the person writes by hand.
  Everything outside the two markers is theirs and is never rewritten, line endings
  included.
- **Nothing before consent.** With no config there is nothing to write, so neither file
  is created on install or by a skill run alone. Until the first `/bb:profile`, the
  script prints `no-profile` and the skill that ran it offers the calibration.
- **Written only when it changed.** The rendered text is compared to what is on disk, so
  a session that changes nothing writes nothing.
- **The opt out is a removal.** `custom_instructions: false` deletes
  `BUILDER-BUNDLE.md` and takes the block out of `CLAUDE.md`, rather than leaving behind
  a file nobody reads.

What this shape cannot do is clean up after itself: nothing runs at uninstall time, so
both files stay and keep shaping sessions until someone deletes them. That is why the
header of `BUILDER-BUNDLE.md` names what wrote it, which version, and how to make it
stop.

## Reading it

The rules below are what keep the writer from ever stopping the skill that ran it:

- **Missing file: no profile.** Not an error, not a warning. The frame carries the
  invitation to run `/bb:profile`.
- **Unreadable or malformed: no profile.** A truncated file, bad JSON, a `profile` that
  is not an object, all read the same as missing. Never raise, never print to stderr.
- **A missing flag is `false`.** A file written by an older version stays valid, and the
  safe default is more explanation, not less. All four flags point the same way, so this
  holds on every one of them: absent reads as the person not being used to it yet.
- **A missing `design_tools` is not an empty one.** Absent means the question was never
  asked, so no reader renders or leans on it; `[]` means the person answered "none".
  The flags collapse absent into `false` because more explanation is always safe; a
  list collapsed into "none" would invent an answer, which is why this key keeps the
  distinction. A value the reader does not recognize is skipped, and a list holding
  nothing it recognizes reads the same as unasked: silence beats inverting the answer.
- **Only an explicit `false` opts out.** `custom_instructions` absent, or holding
  anything other than `false`, reads as `true`. A file nobody has answered yet keeps the
  instructions.

## What the flags decide

Each flag answers one question, and a reader reads the one it needs rather than
inferring a whole person from a single id.

| flag                     | who reads it                                                    |
| ------------------------ | --------------------------------------------------------------- |
| `reads_code`             | the intake's depth, the medium's lean, how a decision is argued |
| `uses_terminal`          | scaffold or hosted, and whether the preflight walks through git |
| `technical_instructions` | whether a command prints as one line or as numbered steps       |
| `technical_vocabulary`   | whether `scaffold`, `embed`, `MCP` and `branch` are replaced    |
| `design_tools`           | the medium question's option order in `/bb:brisar`              |

The three skills ported with the goal loop read the profile the same way:

- **`/bb:bug-fix`**: `reads_code` decides how the cause and the fix are explained;
  `technical_vocabulary` whether "focused test" and "route" get a gloss;
  `technical_instructions` how the reproduction command prints.
- **`/bb:iterate`**: `technical_vocabulary` decides the words for the judge kinds;
  `reads_code` how much of each round's change the round line shows;
  `technical_instructions` how the check command prints.
- **`/bb:learn`**: `reads_code` decides how each layer (a check, a review rule, a project
  fact) is offered; `technical_vocabulary` whether "lint" and "CI check" get a gloss.
- **The decision sheet and the review visual** (`decision-sheet.md`, `show-for-review.md`):
  `technical_vocabulary` and `reads_code` decide whether a choice about code is asked in
  the product's words.

`uses_terminal` is about knowing how, not about having it installed. What is installed
and authenticated is the preflight's question, detected and never asked.

`technical_instructions` decides how a command is written, never what runs. True and it
is `pnpm install && pnpm dev` on one line; false and the same commands come as numbered
steps, each with where to run it, what it prints while it runs, and what success prints.
