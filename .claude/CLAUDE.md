# Builder Bundle (bb)

A **Claude Code plugin** (`bb`) published through a one-plugin marketplace, the
unified skill set for Inspira builders. Install via
`claude plugin marketplace add inspira-legal/builder-bundle` then
`claude plugin install bb@inspira-legal`. Skills are invoked as `/bb:<skill>`
(e.g. `/bb:spec`). The plugin writes its operating context into
`~/.claude/BUILDER-BUNDLE.md` and imports it from `~/.claude/CLAUDE.md`, from the
first `/bb:profile` on. It registers no session hook: nothing of bb runs until a bb skill
is asked for, and updates come from Claude Code's own marketplace auto-update.

## Structure

```
.claude-plugin/marketplace.json        # lists `bb`
plugins/bb/
├── .claude-plugin/plugin.json
├── agents/                            # pipeline roles (auto-discovered, no plugin.json entry)
│   ├── bb-a11y-auditor.md              # brisar Deliver loop: WCAG AA walk each round beside the critic, read-only by `tools:`
│   ├── bb-debug-investigator.md        # debug: one hypothesis per brief, every read through the guard, narrowed by `tools:`, held by the guard and the prompt
│   ├── bb-design-critic.md             # brisar Deliver loop and critique: one fresh critic per round, verdict recapture / fix / ship, read-only by `tools:`
│   ├── bb-iterate-judge.md             # iterate: one fresh judge per measured round, goals achieved or not, trusts the measurement, read-only by `tools:`
│   ├── bb-reuse-check.md               # build stage zero: one run, every reuse note, read-only by `tools:`
│   ├── bb-review-judge.md              # review loop: one fresh judge per round, the goals, the verdicts, pleased; read-only by `tools:`
│   ├── bb-review-finder.md             # review fan-out: finds candidates, narrowed by `tools:`, held by the prompt
│   ├── bb-review-verifier.md           # review fan-out: CONFIRMED / PLAUSIBLE / REFUTED
│   └── bb-spec-reviewer.md             # spec's gate option: one pass, happy path, edge cases, coherence, attention points
├── references/                        # plugin-level docs (not skill-scoped)
│   ├── doc-style.md                    # the style rules for every sentence bb writes
│   ├── handoff-gate.md                 # the one convention for end-of-skill gates (+ AskUserQuestion rationale)
│   ├── front-contract.md               # how every skill runs in a front of /bb:orchestrate: questions and pages go to the orchestrator
│   ├── confidence-and-steelman.md      # shared reasoning protocols (think, challenge)
│   ├── spec-state.md                   # the .bb/<slug>/ folder contract
│   ├── bb-config.md                    # ~/.claude/bb.config.json: the schema and who reads it
│   ├── consult-manifesto.md            # runtime stack decisions from inspira-legal/manifesto
│   ├── company-definitions.md          # a company's data definitions, found by role tag: measure, spec, debug
│   ├── events-convention.md            # EVENTS.md's format: five parts, the template, closed payload types
│   ├── build-tasks-workflow.md         # how the skills call workflows/build-tasks.js, and what it returns
│   ├── finding-levels.md               # Bloqueante / Sugestão, HIGH / LOW in a guide: review, review-setup
│   ├── goal-loop.md                    # the one loop engine: goals, a fresh judge, scoped rounds, the cap: review, brisar, iterate, bug-fix
│   ├── review-gate.md                  # the ready to merge seal: the depth rule, the verdict line, never a merge: review, ship, spec, orchestrate
│   ├── show-for-review.md              # a rendered visual before every review ask
│   ├── decision-sheet.md               # several decisions in one form, a recommended default on each
│   ├── operating-context.md            # the operating frame sync_instructions.py writes from (edit to tune)
│   └── scheduling-decision.md          # /loop vs Desktop task vs Channels decision table: ship, review
├── scripts/                           # shared executables (2+ skills, or a plugin-level reference), ref via <plugin-root>/scripts/
│   ├── fetch_comments.py               # ship, review
│   ├── reply_resolve_thread.py         # ship, review
│   ├── gather_context.py               # ship (the PR body), review, gather-branch-context
│   ├── preflight.py                    # ship (Prerequisites + Step 0), review (the fronts probe)
│   ├── resolve_checks.py               # spec build (step 4 + args.checks), ship (Step 2)
│   ├── scan_specs.py                   # spec build (selection); preflight.py imports its scan(); backlog's harvest.py imports find_bb_root and parse_frontmatter
│   ├── check_events.py                 # spec (step 6), review (the instrumentation front): EVENTS.md checker
│   ├── normalize_workflow.py           # the dispatch (references/build-tasks-workflow.md): the CR-free copy
│   ├── inspect_pr_checks.py            # ship (CI failures), review (the ci front)
│   ├── db_read.py                      # measure (every query), debug (the warehouse locks gcloud_read.py imports), xray (the account's fields)
│   ├── route.py                        # bug-fix and go (sizes the route: lightweight, standard, intensive)
│   ├── patch_id.py                     # review and spec build (the verdict line), ship and orchestrate (does the verdict cover the head)
│   └── sync_instructions.py            # every skill's opening and profile: ~/.claude/BUILDER-BUNDLE.md + the CLAUDE.md import
├── skills/                            # all 27 skills flat; trilha grouping is a docs concept
│   ├── Pensar:        discover, challenge, think, legal-lens
│   ├── Desenhar:      spec (align and build), backlog
│   ├── Construir:     ship, iterate, measure, gather-branch-context, orchestrate
│   ├── Revisar:       review, bug-fix, learn, debug, fca, xray, maintain-repo, takeover, review-setup
│   ├── Design:        brisar (its own scripts/design_checks.py runs the Deliver loop's checks)
│   ├── Pesquisar/Doc: research, write-readme
│   └── no trilha:     go (the router), profile, reel (videos as code; its studio and bootstrap live in skills/reel/),
│                      animate-tour (first-steps tour animations; GIF mode records on reel's studio)
└── workflows/                         # dispatched by a skill, not read by one
    └── build-tasks.js                  # one agent per task, run via Workflow's scriptPath
```

### Naming conventions

- Skills live in `plugins/bb/skills/<name>/SKILL.md`. Names are **verb-led** where
  possible, invoked as `/bb:<name>` (`/bb:ship`). No trilha prefix in the name;
  the trilha grouping (Pensar / Desenhar / Construir / Revisar / Design /
  Pesquisar-Doc) is a docs concept (README sections), not part of the name. Keep
  the dir name identical to the frontmatter `name`.
- Each skill is self-contained: `scripts/` and `references/*.md` relative to the
  skill dir.
- Agents live in `plugins/bb/agents/<name>.md`, auto-discovered (no `plugin.json`
  entry). What an agent buys is a **system prompt the harness delivers**: the
  invariant half of a role travels with it instead of being re-composed into every
  prompt by the context that fans out, which is the half a caller trims first.
  That single ownership is the reason to reach for an agent; the skill references
  defer to it rather than restating it. The `tools:` list narrows the surface on top
  of that (CI fails a bb agent that lists a write tool), but with `Bash` on the list
  it narrows the surface without closing it, so don't write it up as a guarantee.
  Without it, the way `bb-spec-reviewer` is, the surface does close and the guarantee
  is real. Name agents by **role in the pipeline**, not by front or phase: what varies between
  fronts is prompt content the caller already assembles. The `description` sits in
  context globally, so keep it narrow and name the skill that is the real entry
  point.
- The plugin ships no hooks: no `hooks/hooks.json`, so nothing of bb runs in a session
  until a skill is asked for. A change that needs something at session start goes in the
  opening of the skills that need it instead.

## `<plugin-root>`, and who fills it in

Every document in the bundle writes the plugin's own directory as `<plugin-root>`, and
each `SKILL.md` resolves it in the paragraph under its title:

```markdown
`<plugin-root>` is `${CLAUDE_PLUGIN_ROOT}`: use that directory wherever this skill or a page it
reads writes `<plugin-root>`. Before the first step, run
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/sync_instructions.py"` once: ...
```

Claude Code substitutes `${CLAUDE_PLUGIN_ROOT}` with the installed plugin's directory in a
skill's `SKILL.md` body when the skill loads. It does not do so in the `references/` a skill
reads at runtime, so those keep writing `<plugin-root>` and the reader takes the path from
the skill's opening. An agent under `agents/` names the variable too, and its caller passes
the plugin's directory in the prompt for the case where it arrives unfilled (the judge's
prompt in `references/goal-loop.md`, "A round").

The second sentence keeps the operating context current:
`scripts/sync_instructions.py` rewrites `~/.claude/BUILDER-BUNDLE.md` when it is missing or
an older version wrote it, and prints `no-profile` when nobody has run `/bb:profile` yet
(`plugins/bb/references/bb-config.md`). `/bb:profile` carries only the first sentence,
because it runs the writer itself after writing the config.

A new skill copies that paragraph whole. A skill installed through `npx skills` into another
agent gets no substitution; there, the reader finds the plugin directory by the skill's own
path, two levels up.

## Skills

Each skill is a folder with a `SKILL.md` containing YAML frontmatter (`name`,
`description`, `license`, `metadata`) followed by Markdown instructions. The
`description` field doubles as the trigger. It tells the agent when to invoke
the skill.

### Progressive disclosure (mandatory for fused skills)

A skill that fuses sources or has phases/modes keeps its `SKILL.md` lean, a
router: what the skill is, how it decides which phase/mode applies, and one line
per phase pointing at its reference. The per-phase material lives in the skill's
`references/` and is loaded **only when that phase runs**. A monolithic SKILL.md
that inlines every phase is a defect, not a style choice.

### Handoff gates

Every skill with a natural next step ends with a single `AskUserQuestion` gate, whose
format and journey map live in `plugins/bb/references/handoff-gate.md`. Gates suggest,
never auto-invoke (exceptions documented there). Skills without a natural next
step just report and stop.

### Scripting principle

Skills are folders. They can contain scripts alongside the SKILL.md. **Prefer
Python scripts for deterministic operations** (parsing, formatting, data
transformation, file manipulation, JSON processing) over having the LLM do it
inline. Reserve LLM reasoning for judgment calls, synthesis, and creative
decisions.

The **`workflows/` exception is JavaScript**: a file under `plugins/bb/workflows/` is
`.js` because the `Workflow` tool takes a JavaScript script and nothing else. It gets
no shell and no filesystem, so it only coordinates agents and reads their structured
returns; the deterministic work Python would do belongs in a script an agent calls. The
repo's own tooling under `.github/scripts/` follows the repo instead, which is bun and
TypeScript.

### Writing guidelines

- The prose of this repo, and every document a skill generates, follows
  `plugins/bb/references/doc-style.md`, which states every rule it asks for instead of
  pointing at a guide on the web. The rules name no language: they govern how a
  sentence is built, in whatever language the reader arrived in.
- Keep SKILL.md focused on the workflow and decision-making logic
- Keep guidance positive and lean by default; enforce irreversible hazards with
  capability scoping, not prose. Don't write catalogs of anti-patterns / "DO NOT"
  lists; a single sharp caution is allowed where negation is genuinely the
  clearest signal.
- Use `references/` for static context the LLM needs (per-phase material,
  checklists, formats)
- Trigger descriptions should be specific; list exact phrases the user might say
- Skill workflows reference their **own** scripts relatively (e.g.
  `scripts/foo.py`). Scripts shared by 2+ skills live at the plugin root in
  `plugins/bb/scripts/` and are referenced with
  `<plugin-root>/scripts/<x>.py`, and so does a script whose reader is a
  plugin-level reference rather than a skill, the way
  `normalize_workflow.py` is read by `references/build-tasks-workflow.md`. A
  skill's own, non-shared script stays relative.
- **Borrowing another skill's reference** is allowed when one skill owns a method
  two entry points must share, and duplicating it would mean two definitions that
  drift. Path it via `<plugin-root>/skills/<owner>/references/<x>.md` and
  say in both skills who owns it. Reading a reference is not invoking a skill;
  the borrower still orchestrates its own run, which is why borrowing beats
  invoking when the owner's router would ask questions the borrower answers by
  policy. The borrows that exist today: `/bb:ship`'s LexFlow landing reads review's
  `fronts.md` and `verify.md`, review's `front-correctness.md` points at ship's
  `land-lexflow.md`, review's `front-instrumentation.md` reads the payload rule from
  spec's `spec-format.md`, `/bb:discover`'s frame capture reads the provenance
  shape from the same file, and `/bb:measure`'s `against-the-spec.md` reads its
  `## The Metric section` as a measurement plan. Bug-fix owns `prove-the-fix.md` and
  `attack-the-premise.md`: `/bb:ship`'s CI loop reads attack-the-premise on a second
  failed fix, `/bb:iterate`'s `judge-tests.md` reads prove-the-fix, and `/bb:brisar`'s
  `deliver-loop.md` reads attack-the-premise. Brisar's Deliver loop and `bb-a11y-auditor`
  read review's `front-a11y.md` for the WCAG AA walk. `/bb:xray` reads fca's `report.md`
  and `build.md` for the FCA that closes each report, and runs every read through debug's
  `scripts/gcloud_read.py`, the guard debug owns. Review owns `front-edges.md`, whose categories table `/bb:iterate`'s
  `judge-parity.md` reads, and `loop.md`, which `/bb:spec build`, `/bb:ship` and
  `/bb:bug-fix` run. The rest of the review engine (the fronts' methods, the
  verify pass, the apply guard and the `{review,quality,design}-checklist.md`
  criteria they point at) stays `/bb:review`'s alone under
  `skills/review/references/`; `/bb:ship` reads none of it, and on the PR path runs only
  the loop, whole, when no verdict covers the head. The one guard its Step 2 still needs (one
  change at a time, untested code left flagged) is two lines in its own Step 2,
  which beats a cross-skill read for a principle that short.

## Scripts

- Python scripts use `gh api graphql` for GitHub data (not the REST API directly)
- Scripts are invoked via `Bash` tool from within skill workflows
- Scripts write to stdout (JSON or plain text) for the LLM to consume
- New scripts should use Python, stdlib only (no third-party imports), with the two
  exceptions the scripting principle names: `plugins/bb/workflows/*.js` and the repo's
  own `.github/scripts/*.ts`

## Spec state

The on-disk contract is `plugins/bb/references/spec-state.md`: `.bb/<slug>/` holds
eight documents and a prototype, and **every skill writes its own document, with
`spec.md` having exactly one writer**. `/bb:discover` writes `discovery.md` (the
framing), `/bb:brisar` writes `design.md` (the journey) plus `prototype/` (the clickable
artifact), `/bb:spec` writes `spec.md` (the contract, with its
`status`/`created`/`slug` frontmatter and the status lifecycle owned by its build mode),
`/bb:measure` writes `measure.md` (the readings after the landing) plus `measure-sql/`,
`/bb:backlog` writes `backlog.md` (what the work left for later), `/bb:research`
writes `research.md` (the verified research report, which `/bb:spec` commits with the spec),
`/bb:fca` writes `fca.md` (the FCA report: the fato, the root causes, the plan and how it is checked),
and `/bb:xray` writes `xray.md` (the story of one user or one account, closed by an FCA and a summary).
The spec reads the records by path and never copies their prose; where a record and
the spec disagree the spec wins, and the record's own writer registers the reversal on
its next round. Members are independent, and a folder can carry any one of them alone.
Skills reference that file instead of restating the contract.

The spec's **form** belongs to `plugins/bb/skills/spec/references/spec-format.md`:
a free top half (opening plus whatever sections the problem asks for) over a fixed
set (`Decisions`, `Behavior`, `Metric`, `Attention points`, `Tasks`, `Out of scope`,
`Open`), fixed because each member has a reader. `skills/spec/scripts/lint_spec.py` enforces the
mechanical half of that and runs in CI over the `.bb/*/spec.md` files a PR touches.

## Commits

- No AI attribution in commits, PRs, or code comments
- Conventional commit style: `<type>(<scope>): <description>`
- Scope is the skill name (`spec`, `maintain-repo`, …), or `repo` for repo-wide changes
- **The commit body carries the rationale.** Why a decision changed, what a
  closer read of the source corrected, which alternative lost and on what
  grounds. That belongs here, not in the file being changed. A spec in
  `.bb/` describes what to build as it stands now; the history of how it
  got there is what `git log` is for, and duplicating it into the document is
  what makes specs unreadable.
