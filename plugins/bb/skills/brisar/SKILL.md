---
name: brisar
description: Designs an interface with you in your brand, from the first idea to a reviewed prototype, researching before drawing and showing directions before building, and judges a screen that already exists. Its review loops on screenshots with a design critic and an accessibility auditor until both are pleased, WCAG AA always a goal. Use when someone says "quero desenhar uma tela", "monta um protótipo", "cria uma tela na nossa marca", "me mostra direções de design", "revisa o protótipo", "tenho uma ideia de interface", "critica essa tela", "essa tela está boa?", "design a screen", "build a prototype", "show me design directions", "ui critique", "is this UI good", "critique this screen". Not for framing the product problem (use /bb:discover), writing the build contract (use /bb:spec), or reviewing a diff or a PR (use /bb:review).
license: MIT
metadata:
  author: Inspira
  version: 2.10.1
---

# Brisar

`<plugin-root>` is `${CLAUDE_PLUGIN_ROOT}`: use that directory wherever this skill or a page it
reads writes `<plugin-root>`. Before the first step, run
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/sync_instructions.py"` once: it keeps
`~/.claude/BUILDER-BUNDLE.md` in step with this version, and when it prints `no-profile`,
offer `/bb:profile` once at the end (`<plugin-root>/references/bb-config.md`).

The design trilha in one skill. **The whole double diamond**, for designers and
non-designers alike. Get ANY builder (executive, senior, junior, content) from "I
have an idea / I need to work on X" to a reviewed artifact, calibrating depth and
vocabulary by profile.

**First diamond, understand the space before drawing in it:**

- **Research**: market bench, the design system read from source, and what the
  product actually has to show (`references/phase-research.md`).
- **Brief**: the research consolidated into a written contract, reconciled
  against the problem framing (`references/brief.md`).
- **Diverge**: distinct directions, all described at the same depth, then
  converge (`references/phase-diverge.md`).

**Then the medium**, because the brief serves any of them and only the build
changes: code, Claude design, Figma, Paper or Pencil (`references/phase-medium.md`).

**Second diamond, build it and hold it to account:**

- **Develop**: build the clickable prototype against the contracts
  (`references/phase-develop.md`).
- **Deliver**: the Deliver loop judges every built surface on screenshots, a fresh design
  critic and a fresh accessibility auditor each round, fixes what they send back, round 1 and
  at most 2 scoped rounds, WCAG AA always a goal (`references/deliver-loop.md`); then the
  contract read and the record, and it invokes `/bb:spec` (`references/phase-deliver.md`).

**Critique mode** skips both diamonds: it judges a screen, mockup, canvas, page or folder
that already exists, with no diff, through the same loop, and fixes nothing unless asked
(`references/critique.md`). It runs when the request names `critique` or uses a critique
phrase of the description ("critica essa tela", "is this UI good") about something that
exists. Say in one line which reason set the mode, then load `references/critique.md` and
skip Step 0's resume. A request about a branch, a diff or a PR goes to `/bb:review`.

Each stage is entered explicitly (the builder asks, a shortcut routes there, or
the previous stage's gate suggests it). The skill never rolls from one stage to
the next silently.

## Execution principles

1. **Every question via `AskUserQuestion`**: rationale in the plugin-root
   `references/handoff-gate.md`. In a front (a session `/bb:orchestrate` opened), every
   question, the gate included, goes through `<plugin-root>/references/front-contract.md`
   instead of a local dialog.
2. **The profile is already in the session.** `~/.claude/BUILDER-BUNDLE.md`
   carries it, written from `~/.claude/bb.config.json`; brisar never asks who is
   building. No profile block in the session means one of two things: read
   `~/.claude/bb.config.json`, and use the four flags in it when it is there,
   which is a person who turned the custom instructions off. With no file either,
   run `/bb:profile` once and continue with the answers.
3. **Adapt depth and vocabulary to the profile.** Each phase reads the flag it
   needs: `reads_code` sets how many questions and in what language,
   `technical_vocabulary` alone decides whether `scaffold`, `embed` and `MCP`
   appear at all, `uses_terminal` decides whether a path needs a command,
   `technical_instructions` decides how a command is written, and `design_tools`
   orders the medium question. The contract is the plugin-level
   `references/bb-config.md`.
4. **Detect > ask.** Step 0 cross-references cwd with the product registry; a
   match settles brand and hosting without asking. Tooling gaps are detected in
   preflight, not asked. **Exception: the medium is always asked**, assuming it
   scaffolds a repo for someone who wanted a canvas, or opens a canvas for
   someone shipping today. The product's `medium_default` and the profile's
   `design_tools` set the order and the recommendation, never the answer
   (`references/phase-medium.md`).
5. **Lightning intake max 3 questions.** If you find yourself preparing a
   fourth, stop, it's turning into a form. (With `reads_code` false it goes up
   to 5-6, but in everyday language.)
6. **Maturity gate is an invitation, not a block.** An override costs one line
   in the brief's decision log; blocking costs trust.
7. **Scaffold ≠ planning.** This skill WRITES real files. If Bash fails,
   surface the error. Don't fake success.
8. **The research floor never scales down, and what is skipped is said.**
   Every mode runs market bench + the DS read from source + "does this need a
   new component?". Everything else is judged and **declared** in one line.
   Silent scope reduction reads as thoroughness and is the opposite.
9. **Directions get equal treatment.** A recommendation is fine; describing one
   direction in depth and the others in a sentence decides for the builder while
   pretending to offer a choice.
10. **`design.md` is a living record.** Every round updates it, without being
    asked, and its sections replace rather than accumulate. Where the record and
    the spec disagree, **the spec wins**: `design.md` records the journey,
    `spec.md` is the contract, and the reversal is registered here on the next
    round (plugin-level `references/spec-state.md`).
11. **Suggest, never auto-invoke.** Other skills (/bb:discover, /bb:challenge,
    /bb:review) are always suggested via handoff gate. Internal phase
    transitions also go through a gate. The builder crosses them on purpose.
    Two exceptions, both named: Research flows straight into Brief, because the
    research is the brief's input and does not stand alone; and **Deliver's gate
    invokes `/bb:spec`**, because the journey has to reach the contract and this
    skill is not the contract's writer. The precedent is the bootstrap protocol,
    where Phase 2 writes `status: bootstrapped-to-discover` and routes out.
12. **The review may disagree with the contract.** With the argument, as a
    `divergence`, never as a blocker and never as a silent rewrite. Disagreeing
    is the job; deciding belongs to the owner.
13. **Never block due to missing tooling.** git missing → manual instructions.
    MCP missing → markdown handoff, or a medium that needs no MCP. There's always
    a fallback.
14. **Write for the non-designer.** Expand an internal pointer on first use, gloss
    a design concept in 5–10 words. Dense is fine; needing a decoder is not.
15. **Deliver visual direction before Develop.** The Develop phase needs the
    surface's direction file; without it the builder is back to guessing the
    screen.

---

## Step 0: pre-flight (silent)

Before any question, five checks, without printing anything to the user.
Nothing is written yet: the answers are held in context until Phase 1 confirms
the slug, and the first write is the brief itself.

### 0.1: is there a journey already in this project?

The brief is what carries a journey, so finding one is the whole resume:

```bash
BB=$(d=$PWD; while [ "$d" != / ] && [ ! -d "$d/.bb" ]; do d=$(dirname "$d"); done; echo "$d/.bb")
ls "$BB"/*/design.md "$BB"/tasks/*/design.md 2>/dev/null
```

The walk-up matters: a re-entry from inside the project folder would miss a brief that lives in
the `.bb/` one level up, and "never re-run the research over an existing brief" would fail
silently, the worst way for that rule to fail. If more than one brief matches, ask which one.

A brief on disk means the journey already ran, possibly in a much earlier session, possibly by
someone else. **Do not re-run it and do not rewrite it.** Read its frontmatter, `phase` and
`status`, and resume from there:

| Frontmatter                                | Resume at                                    |
| ------------------------------------------ | -------------------------------------------- |
| `status: bootstrapped-to-discover`         | Research, with the record next to it (below) |
| `status: completed`                        | ask: Develop, a new surface, or a new round  |
| `phase: research`, findings, no directions | Diverge                                      |
| `phase: diverge`, none marked `chosen`     | Diverge, at convergence                      |
| a chosen direction, nothing built          | the medium question                          |
| a chosen direction and surfaces built      | Deliver                                      |

On `status: bootstrapped-to-discover`, the maturity gate fired earlier and the builder went to
/bb:discover. The record it wrote is the file next to this one in the same slug folder (the
spec-state contract, plugin-level `references/spec-state.md`: `.bb/<slug>/discovery.md`
carrying `## Problem` / `## Fit`). Let the appetite and the cuts inform fidelity and scope,
and resume at the **Research phase**: the intake is already in the brief, and the framing is
exactly what the research has to test.

Say in one line what you found and where you are resuming, then continue. Re-running research
over a brief that already exists is the most expensive mistake available here, and it destroys
the record of rounds the brief was keeping.

### 0.2: detect Brisa DS

Heuristic in order (stop at the first one that works):

1. Variable `BRISAR_DS_PATH`.
2. The DS the detected product declares (`ds_source`).
3. Bundled: `references/ds/` **in this skill's own directory**. Ships with the
   plugin; contains `brand/DESIGN.md` + sub-brands + voice references.

The bundled copy is the floor, not the last resort: it travels with the plugin,
so Develop always has a design system to read and there is no per-project
synthesis to keep in sync. If `BRISAR_DS_PATH` is set but unreadable, fall back
to it and say so once. Only a missing bundle records `ds_path: not-found` and
continues in brand free-text mode.

This resolves the **brand**: voice, principles, sub-brand identity. It is not the
production token source, and its bundled `brand/tokens/tokens.json` must not be
used as one; the research phase locates the real one from the repo, or remotely
via `gh` (`references/phase-research.md`, Front B).

### 0.3: build the brand registry

If DS found, glob `brand/DESIGN.md` (base) + `brand/*/DESIGN.md` (sub-brands).
Read the first line of each (`# {Brand}. Style Reference`) for the canonical
name. Always add `No brand / custom` and `I do not know yet` as final options.

### 0.4: tooling preflight

Detects what's installed: git, gh + auth, MCPs (unframer, figma, etc). Details
in `references/preflight-tooling.md`. The result is held in context, the
questions it removes are simply not asked.

**Critical principle:** preflight informs the path, never blocks. If git is
missing and `uses_terminal` is true, warn and offer to resolve. If MCP unframer
is missing on the Framer path, fall back to the markdown handoff.

### 0.5: detect product by cwd

Reads `references/product-registry.yaml` and evaluates each product's
`detection[]` against the cwd. First match wins (registry order is priority).

When detected:

- Skip the brand question in Phase 1 (already known by `product.brand`)
- Skip the hosting question (already known: `mode_default: embed`)
- Load `repo_url`, `ds_source`, `requires_mcp`, and `medium_default` for the later flow
- Hold it in context; the brief records the product it landed on

If no match: record `product.detected: unknown` and continue. Phase 1 asks
brand normally.

**Important:** detection is by marker in the filesystem (file/dir/contains),
never by folder name.

---

## Navigation map (lazy load)

Each phase lives in a separate file under `references/`. **Don't load all files
in Step 0**, open only what the current phase needs.

| Phase                                                              | When to load                                                                                                                                                                                                                         | File                                                                                          |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------- |
| Pre-flight tooling                                                 | Step 0.4                                                                                                                                                                                                                             | `references/preflight-tooling.md`                                                             |
| Product registry                                                   | Step 0.5 + Phase 1                                                                                                                                                                                                                   | `references/product-registry.yaml`                                                            |
| Phase 1, Lightning intake                                          | First phase. Depth adapts to `reads_code`.                                                                                                                                                                                           | `references/phase-1-intake.md`                                                                |
| Phase 2, Maturity gate                                             | After Phase 1, EXCEPT when `brand.workflow == framer-harpa`                                                                                                                                                                          | `references/phase-2-gate.md`                                                                  |
| **Research, the first diamond**                                    | After Phase 2, before anything is drawn. Skip only for a trivial mechanical change.                                                                                                                                                  | `references/phase-research.md`                                                                |
| **Brief, the design contract**                                     | Straight after Research (no gate between them) and again on **every later round** that changes a decision                                                                                                                            | `references/brief.md`                                                                         |
| **Diverge, directions in equal standing**                          | After the Brief gate, when the builder chooses to diverge                                                                                                                                                                            | `references/phase-diverge.md`                                                                 |
| **Medium, where to explore**                                       | After Diverge, before Phase 3. Also when Develop is reached by shortcut with no `medium` recorded.                                                                                                                                   | `references/phase-medium.md`                                                                  |
| Phase 3, Scaffold the prototype                                    | After the medium question, and **only** when `medium.chosen == code`. `uses_terminal` picks the variant: true = normal scaffold; false = `prototype-hosted`                                                                          | `references/phase-3-scaffold.md`                                                              |
| Phase 4, Design direction                                          | After Phase 3. **Skip only the per-surface prose** when a design brief already carries the chosen direction, but Step 4 (recording `surfaces[]` in the direction's own frontmatter) always runs, because four readers join that list | `references/phase-4-design-direction.md`                                                      |
| **Phase Framer-handoff** (replaces Phase 2+3+4 on the Framer path) | When `brand.workflow == framer-harpa`                                                                                                                                                                                                | `references/phase-framer-handoff.md`                                                          |
| Phase 5, Terminal report                                           | Always, last phase of the direction stage.                                                                                                                                                                                           | `references/phase-5-handoff.md`                                                               |
| **Develop**, hi-fi surface construction                            | Builder asks to build, a shortcut routes here, or the Phase 5 gate chose it                                                                                                                                                          | `references/phase-develop.md` (+ `references/develop-modes.md` per mode)                      |
| **Deliver**, review, accessibility, handoff                        | Builder asks to review/hand off, a shortcut routes here, or the Develop gate chose it                                                                                                                                                | `references/phase-deliver.md` (+ `references/deliver-loop.md`, `references/deliver-modes.md`) |
| **Critique mode**, judge what exists                               | The request names `critique` or uses a critique phrase about an existing screen, mockup, canvas, page or folder                                                                                                                      | `references/critique.md` (+ `references/deliver-loop.md`)                                     |
| The brief's frontmatter, the journey's only state                  | When you need to know or record where the journey stopped                                                                                                                                                                            | `references/brief.md`                                                                         |

---

## Cooperation contract: who produces, who consumes

| Artifact                                                        | Produced by                                                    | Consumed by                                                                                              |
| --------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| **`.bb/<slug>/design.md`**                                      | **Brief**, and updated by every later round, including Deliver | every phase (each reads it in its Step 0), Diverge, Develop, Deliver, the implementing dev, later rounds |
| `.bb/<slug>/design.md`, `## Surfaces`                           | Phase 4                                                        | builder, Develop: per-surface hierarchy, states and components, under the chosen direction above it      |
| `<slug>/...` (vite, package.json, src/)                         | Phase 3                                                        | builder (`pnpm install && pnpm dev`), Develop                                                            |
| `.bb/<slug>/prototype/`                                         | Phase 3, filled by Develop                                     | the builder (opens it), Deliver (reviews it)                                                             |
| `.bb/<slug>/design.md`, `## Built`                              | Develop                                                        | Deliver, builder                                                                                         |
| `.bb/<slug>/design.md`, `## Design review` + `## Accessibility` | Deliver                                                        | builder, `/bb:spec`                                                                                      |
| `.bb/<slug>/spec.md`                                            | `/bb:spec` only, **invoked by Deliver's gate**                 | Step 0.1 (bootstrap return), Research, Brief, Diverge, Develop, Deliver                                  |
| `.bb/<slug>/design.md`, `## Harpa handoff`                      | Framer/content path                                            | builder inside `harpa-lpbuilder/`                                                                        |

Each phase reads the whole brief in Step 0 and writes **only its own
sections** at the end, cross-awareness without coupling. The brief's
frontmatter (`status`, `phase`, `round`) is the journey's state; there is no
second file holding a copy of it (`references/brief.md`).

### Framer path (Site Institucional)

When the builder chooses "Site institucional (Framer)" on Question 2, or the
brand carries `brand.workflow == framer-harpa`, brisar forks: **does not scaffold**, **does
not create `prototype/`**. Instead, the harpa context becomes a section of
`.bb/<slug>/design.md`, with intent + visual direction in Framer idiom +
instructions to open Claude Code inside `harpa-lpbuilder/`.

**Variant when MCP unframer is missing:** write the `## Harpa handoff` section
anyway, without MCP. The dev/designer takes it to Framer manually. The Develop phase
is not used on this path. Details in `references/phase-framer-handoff.md`.

### Bootstrap protocol (brisar → /bb:discover → brisar)

When the maturity gate fires and the builder accepts framing the problem first, brisar
opens `.bb/<slug>/design.md` with `status: bootstrapped-to-discover` and
`phase: research` in the frontmatter, the intake's answers (intent, brand, artifact) in
prose, and the gate's resolution in the decision log.

…then suggests running `/bb:discover <ideia>` and stops (never auto-invokes).
/bb:discover keeps its own state in `.bb/<slug>/discovery.md`. When the builder
returns and runs `/bb:brisar` again, Step 0.1 reads that frontmatter, finds the record
next to the journey, and resumes at the **Research phase** with the framing carried
over.

### The framing and the journey: they coexist, neither replaces the other

Two documents in the same slug folder, two different questions, and later phases read
both:

| File                                                                        | Answers                                              | Written by           |
| --------------------------------------------------------------------------- | ---------------------------------------------------- | -------------------- |
| `.bb/<slug>/discovery.md` (`## Problem`/`## Hypothesis`/`## Fit`/`## Cuts`) | Is it worth building, for whom, and what did we cut? | `/bb:discover`       |
| `.bb/<slug>/design.md`                                                      | How should this surface be, and why?                 | the Brief phase here |

**Never substitute one for the other.** Reviewing against the research alone loses the
problem; reviewing against the hypothesis alone loses everything the research learned.
The Brief phase reconciles the two when it closes, and Deliver reconciles them again
against the built thing, the artifact that did not exist the first time.

### Critical path rule

The paths are derived, not persisted. The prototype is `.bb/<slug>/prototype/` and
the visual direction is `## Surfaces` inside `.bb/<slug>/design.md`, next to the
spec in the task folder (plugin-level `references/spec-state.md`). Develop and
Deliver derive both from the slug, no hardcoded string on either side, and the
design system comes from the plugin (0.2) rather than from the project.

**On canvas mediums there is no `prototype/` folder**, by design
(`medium.scaffold: skipped`). The artifact is the canvas, named in the surfaces list.
Its absence on those paths is the normal state, not a failure to report.

---

## Full flow

```
Critique mode (a critique phrase about something that exists)
  → skips Step 0's resume and both diamonds; the Deliver loop on the target

Step 0: Pre-flight (silent)
  0.1 → detect existing session (incl. bootstrap return → Research)
  0.2 → detect Brisa DS (bundled at references/ds/)
  0.3 → build brand registry (from the DS)
  0.4 → tooling preflight (git, gh, MCPs, incl. paper/figma/pencil/mobbin, both scopes)
  0.5 → detect product by cwd (product-registry.yaml)

Phase 1: Lightning intake (max 3 questions, depth by reads_code)
  → shortcut router may jump straight to Develop, Deliver, or /bb:discover
  → brand.workflow == framer-harpa: skips straight to Phase Framer

Phase 2: Maturity gate (senior/junior only)
  → production/will-scale → suggest /bb:discover or /bb:spec (bootstrap protocol)

╭─ FIRST DIAMOND ─────────────────────────────────────────────────────────────╮
│ Research: research before the pixel                                         │
│   → declare the mode (pocket|full): what runs, what was skipped, why,       │
│     and what any degraded front invalidates                                 │
│   → floor, always: bench · DS read from source · new component?             │
│     no Mobbin → galleries/prints (login wall) · no repo → gh remote read    │
│   → discretionary: biases w/ provenance · heuristics · mental models ·      │
│     what the product has to show                                            │
│   → fan-out in parallel subagents; only the distillate returns              │
│   → NO GATE, flows straight into Brief                                      │
│                                                                             │
│ Brief: the design contract                                                  │
│   → .bb/<slug>/design.md, the journey in its own frontmatter                │
│   → reconcile vs the framing: confirms · contradicts · does not reach       │
│   → close on an unresolved tension (none found = research was shallow)      │
│   → present it in chat: findings · references · directions · tension        │
│     (round ≥2 = the delta only; each block must enable a decision)          │
│   → gate: build the paths / resolve the contradiction / stop here           │
│                                                                             │
│ Diverge: directions on equal footing                                        │
│   → declare the base common to all directions first                         │
│   → ≥2 directions, each with all 5 parts (bet·composition·copy·             │
│     rationale·risk); equal-treatment check BLOCKS the gate                  │
│   → converge: chosen + runner-up + discarded + pivot condition              │
│   → recommendation MANDATORY when reads_code is false                       │
│   → gate: build / switch path / search further / stop here                  │
╰─────────────────────────────────────────────────────────────────────────────╯

Medium: where to explore (1 question, offers only what's detected)
  → code | claude design | paper | figma | pencil
  → ordered by medium_default (product), then design_tools (profile), then fit
  → canvas mediums set scaffold: skipped

Phase 3: Scaffold OR prototype-hosted     [medium == code only]
  → everything lands in .bb/<slug>/prototype/
  → senior/junior = local Vite scaffold
  → executive = prototype-hosted (static HTML, no local npm install)

Phase 4: Design direction        [prose skipped when the brief has it]
  → .bb/<slug>/design.md, section ## Surfaces (max 5)

Phase Framer (replaces Phase 2-4 on the Framer/content path)
  → a harpa section of .bb/<slug>/design.md, with or without MCP unframer

Phase 5: Terminal report + gate
  → report what was created, written for the profile
  → gate: continue to Develop / run /bb:discover / stop here

╭─ SECOND DIAMOND ────────────────────────────────────────────────────────────╮
│ Develop (entered via gate, shortcut, or direct ask)                         │
│   → build in the chosen medium, against the direction + tokens              │
│   → record a precise locator per surface × variant, plus deviations         │
│   → gate: continue to Deliver / add surface / stop here                     │
│                                                                             │
│ Deliver (entered via gate, shortcut, or direct ask)                         │
│   → one decision sheet: goals (WCAG AA always), cap, fix or judge only      │
│   → LOOP: screenshots per surface × variant at desktop and 390 px           │
│     critic first (isolated) · auditor beside it · checks script after       │
│     verdict word: recapture · fix · ship; at most 8 fix groups a round      │
│     round 1 + at most 2 scoped rounds; refusals in refusals.md              │
│     build vs mockup: region by region (match · missing · contradicted)      │
│   → contract read: fidelity · hypothesis · claims · TRIANGULATION           │
│   → severity: blocker · significant · DIVERGENCE · minor                    │
│   → ## Design review + ## Accessibility into design.md                      │
│   → gate: more rounds / settle the divergences / build in code              │
│     / INVOKE /bb:spec / stop here                                           │
╰─────────────────────────────────────────────────────────────────────────────╯
```

Two sharp cautions:

**Never overwrite an existing brief without asking**: a restart appends a new round
to `.bb/<slug>/design.md`, it does not replace what is there.

**Changing medium does not reopen the first diamond.** Explore on a canvas, then build
in code, is the normal path. The research, brief and chosen direction are already
settled. Say so out loud when it happens, so nobody expects a fresh interview.
