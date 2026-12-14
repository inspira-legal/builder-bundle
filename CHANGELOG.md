# Changelog

## 3.33.0 (2026-12-14)

**`/bb:xray` tells the story of one user or one account, and ends in a summary for the next
conversation.** A complaint or an account at risk used to take a person reading the warehouse,
the logs and the team chat by hand, and the answer came back as a long text with more questions
than answers. The skill ran first as a personal skill of one builder, on client complaints and on
an account at risk in a pilot, and the customer success team asked for its closing summary to
read before a meeting, since each account manager looks after many accounts. It is the
27th skill, in the Revisar trilha.

### Added

- **`/bb:xray`**: it asks first whether the case is a bug or a use. The complaint x-ray
  (`references/complaint.md`) rebuilds the journey, tells a real error from a false positive,
  says whether it is new, a regression, chronic or isolated, checks what shipped in the window and
  whether it was already reported, and says whether the complaint holds. The account timeline
  (`references/account.md`) puts use and failures per day beside what the client said and what
  the team did, with a fixed set of weekly fields and of usage fields (one type per conversation,
  read from metadata only, and the mix of who stayed against who stopped). Both close in an FCA in
  `/bb:fca`'s format, with a non-detection cause on every account, and in a one minute summary
  (`references/report.md`).
- **`skills/xray/scripts/timeline.py`** draws the timeline chart (use above the axis, failures
  below it, weeks, fixes and numbered markers) as one SVG for the shareable page.

### Changed

- **The `.bb/<slug>/` contract has eight documents.** `references/spec-state.md` adds `xray.md`
  and its `xray-sql/` folder, written only by `/bb:xray`.
- **`references/company-definitions.md`** lists `/bb:xray` among its readers. It reads the roles
  `/bb:measure` and `/bb:debug` already read, and adds none.

## 3.32.0 (2026-12-14)

**`/bb:fca` explains a deviation with the FCA method.** When a result misses its target, an
incident repeats or a number moves for no clear reason, the team writes the fato, the causa and
the ação by hand, and the cause often stops at the first symptom. The skill ran first as a
personal skill of one builder, on real deviations of the weekly recurrence target and on client
incidents, and the team adopted its report format. It is the 26th skill, in the Revisar trilha.

### Added

- **`/bb:fca`**: build mode writes `.bb/<slug>/fca.md` in a fixed format
  (`references/report.md`): the fato with numbers and no cause, the 5 porquês down to a cause
  the team controls with the elimination test and a `confirmada` or `hipótese` status, the plan
  in 5W2H with each action's type, and the resultado with its check date and effectiveness
  rule (`references/build.md`). Quality tools (Pareto, Ishikawa, GUT, control chart, the test
  against the target) come in only when they change the conclusion. Review mode checks an
  existing FCA against the same checklist (`references/review.md`).
- **The value lens** (`references/value.md`): both modes put the value at stake into the
  report, in the unit of the goal it serves, rank the plan by value ÷ cost with the upkeep
  cost counted, and check a value metric with a named benefit owner until the benefit holds.
  It comes from the value management office (VMO) practice and fills the existing fields of
  the report, with no new section, column or action type.

### Changed

- **The `.bb/<slug>/` contract has seven documents.** `references/spec-state.md` adds `fca.md`,
  written only by `/bb:fca`.

## 3.31.0 (2026-12-08)

**`/bb:review` no longer asks to fix a gap someone already recorded for later.**

### Changed

- **A recorded gap is known, not found.** The review reads the places a gap gets written
  down: the spec's `## Out of scope` and `## Open`, discovery's `## Cuts`, and the slug's
  `backlog.md`, every section of it, with or without a spec in the folder. A missing
  behavior, test or case one of them names, found by any front, gets the verdict `KNOWN`
  from the verifier, or from the loop's judge in round 1: it goes to the end of the report
  with the line quoted, is offered for no fix and posts no PR comment. The record has to
  name the same gap, and a recorded gap that breaks the happy path is still a finding.
- **"Already recorded" is a ground to refuse a finding.** A finding that reaches the owner
  anyway, a new one of a scoped round, can be refused by quoting the record and its file.
  The judge accepts the refusal when the line names the same gap and the happy path holds,
  and contests it otherwise. An accepted one is never asked for again.
- **The probe reports the slug's records.** `preflight.py` gains `branch_records`: the
  branch's `.bb/<slug>/` folder and which of `spec.md`, `discovery.md` and `backlog.md` it
  holds. The `contract` front now runs on records alone, and with no spec it only lists the
  recorded gaps. Every field that was there before is unchanged.

## 3.30.0 (2026-12-02)

**bb no longer runs anything when a session starts, `/bb:implement` is now
`/bb:spec build`, and `/bb:go` routes any request to the right skill.** Nothing from bb reaches a session until someone asks for a bb skill,
so a session that never uses bb spends no tokens on it.

### What changes for you

- **Turn on auto-update once.** bb's own daily self-update is gone; updates now come from
  Claude Code's marketplace auto-update, which is off by default for a marketplace outside
  Anthropic's. Run `/plugin`, open **Marketplaces**, pick `inspira-legal` and choose
  **Enable auto-update**. Claude Code then refreshes the marketplace after a session starts
  and updates `bb` on disk; the new version loads on the next session, or now with
  `/reload-plugins`. Without it, update by hand with
  `claude plugin marketplace update inspira-legal` and then
  `claude plugin update bb@inspira-legal`. `DISABLE_AUTOUPDATER=1` and `DISABLE_UPDATES=1`
  turn every auto-update off unless `FORCE_AUTOUPDATE_PLUGINS=1` is set too. The stamp the
  old worker left under `~/.claude/plugins/data/bb-inspira-legal/` can be deleted.
- **`/bb:implement` is now `/bb:spec build`.** `/bb:spec build <slug>` runs a named spec, and
  bare `/bb:spec build` takes the spec this session is on or the oldest pending one. The
  phrases that used to start implement ("implementa a spec", "bora construir", "build it",
  "run the tasks", "faz tudo") now start `/bb:spec` in build mode. The build itself is the
  same: one scope question, the phases through `workflows/build-tasks.js`, the spec's
  `status`, and the review and the ship when you ask for them. The exit gate's `Build` goes
  straight into build mode in the same run.
- **`~/.claude/BUILDER-BUNDLE.md` is refreshed by the skills.** `/bb:profile` still writes it;
  every other bb skill runs `scripts/sync_instructions.py` before its first step, which
  rewrites the file when it is missing or an older version wrote it. With no profile yet the
  skill writes nothing and offers `/bb:profile`. Until a profile exists, a session no longer
  opens with bb's operating frame.

### New

- **`/bb:go`**, ported from ss's router: one door for a request when the skill is not
  obvious. It matches one of `/bb:spec` (align or build), `/bb:bug-fix`, `/bb:debug`,
  `/bb:review`, `/bb:ship`, `/bb:brisar`, `/bb:iterate`, `/bb:learn`, `/bb:research` or
  `/bb:orchestrate`, sizes the route with `scripts/route.py`, asks every open question once
  in a decision sheet, runs the skill to the endpoint, and offers `/bb:learn` when the same
  correction lands twice in a session.

### Changed

- **The SessionStart hook is removed**: `hooks/hooks.json`, `hooks/check_version.py` (the
  detached update worker) and `hooks/enter_worktree.py`, which no skill used.
  `sync_instructions.py` moves to `scripts/`, and `operating-context.md` and
  `scheduling-decision.md` move to `references/`.
- **`<plugin-root>` is resolved by each skill.** Every `SKILL.md` opens with a paragraph
  naming `${CLAUDE_PLUGIN_ROOT}`, which Claude Code fills in when the skill loads, in place of
  the line the hook published. The three agents that read plugin pages name it too, and the
  judge's prompt carries the path.
- **`/bb:spec` is a router** over `references/align.md` (the loop, the behavior map, the exit
  gate, the spec review), `references/build.md` (what `/bb:implement` did) and
  `references/export-spec.md`. `skills/implement/` is deleted.
- **`route.py` moves** from `skills/bug-fix/scripts/` to `scripts/`, shared by `/bb:bug-fix`
  and `/bb:go`. bb has 25 skills.

## 3.29.0 (2026-12-02)

**Every bb loop runs against approved goals with a fresh judge, and a PR carries a ready
to merge seal.** The review loop, brisar's Deliver phase and the new `/bb:iterate` and
`/bb:bug-fix` share one engine: goals settled once, a judge that did not build the work
each round, round 1 plus at most 2 scoped rounds, and a cost line per round. The review
loop ends in a verdict line in the PR description with the patch-id of the head it read;
bb still never merges on its own.

### New

- **`/bb:bug-fix`**: the cause (or the one `/bb:debug` proved), a reproduction, a focused
  test that fails before and passes after, the smallest fix sized by `route.py`, the review
  loop, then `/bb:ship`. Its `prove-the-fix.md` and `attack-the-premise.md` are borrowed by
  ship's CI loop and by iterate.
- **`/bb:iterate`**: improves something that exists until a measured bar is met (parity,
  benchmark, test reruns, conversations, rubric), judged each round by the new
  `bb-iterate-judge`.
- **`/bb:learn`**: keeps a lesson in the strongest layer that holds it, a check, a review
  rule through `/bb:review-setup`, a stack choice pointed at the manifesto, or one line of
  project facts, which it alone writes (`check_project_facts.py`).
- **`references/goal-loop.md`**: the loop engine. **`references/review-gate.md`**: the
  seal, the depth rule and the verdict line. **`scripts/patch_id.py`**: whether the verdict
  still covers the head.
- **`bb-review-judge`**, **`bb-design-critic`** and **`bb-a11y-auditor`**: read only agents,
  dispatched fresh each round.
- **The `edges` front** of `/bb:review`: the inputs a diff does not handle, category by
  category, on a deep run or `/bb:review edges`.
- **brisar's Deliver loop and critique mode**: a critic and an accessibility auditor each
  round on screenshots, WCAG AA always a goal, the verdict words recapture, fix and ship,
  at most 8 fix groups per round, recorded refusals, a degraded banner when a check could
  not run, the build checked region by region against the mockup (`design_checks.py`), and
  `critique` to judge an existing screen, mockup or folder with no diff.
- **`references/show-for-review.md`** and **`references/decision-sheet.md`**.

### Changed

- **The review loop** replaces the outside reviewer (Codex CLI, `loop-reviewer.md`,
  `loop_reviewer.py`) with `bb-review-judge` on Sonnet, fresh each round. Goals come from
  the spec's `## Behavior`, else are proposed once. The budget of 3 rounds (5 on
  security) becomes round 1 plus at most 2 scoped rounds, and deep depth turns on by
  itself when the diff touches a secret, a permission or money.
- **`/bb:ship`** checks the verdict with `patch_id.py` once CI is green and runs the review
  loop on the head when none covers it. **`/bb:implement`** writes the verdict line with its
  patch-id. **`/bb:orchestrate`** checks the verdict before an authorized merge.
- **`/bb:debug`**'s "Fix now" hands the proved cause to `/bb:bug-fix`.
- **The operating frame** adds three rules: a decision sheet with a recommended default for
  several decisions, a rendered visual before every review ask, and no time or effort
  estimates ever, the scope said instead. The estimates left in brisar's intake, gate and
  handoff and in `bb-config.md` are gone, and `/bb:spec`'s draft skips a metric value with
  no source instead of guessing it.
- **The battery** gains 12 cases for the new skills, the edges front and brisar's critique:
  63 requests. Its isolation check lets a builtin plugin through, since one ships inside the
  CLI and is the same on every machine.
- **`patch_id.py`** leaves `.bb/` out of the measured change, so a spec's `status` flip after
  the verdict keeps it covered, and a `gh` failure is reported instead of read as no PR.

## 3.28.0 (2026-11-06)

**The skill descriptions lead with the request, and a battery measures it.** The 15
descriptions now open with what the person gets, quote trigger phrases the way people
type them in Portuguese and in English, and name a bb neighbor only where one competes.
Together they are a quarter shorter, which leaves the skill listing less crowded in a
session with many skills installed.

### New

- **The battery**: `bun run battery <plugin-dir> <requests.json> --ceiling <usd>` runs
  each request three times against a staged copy of the plugin, isolated from the
  machine's other skills, and prints the score, the misses by skill and the cost. The
  requests live in `.github/battery/requests.json`, run by hand, never in CI: 48 when the
  score below was taken, 51 since three cases joined them, a `none` case for "limpa esse
  código que eu mexi" (a phrase that belongs to `/simplify`) and two between `review` and
  `ship`.

### Changed

- **The 15 descriptions**, picked by the battery among three candidates:

  | candidate                        | hits  | score | characters, all 15 |
  | -------------------------------- | ----- | ----- | ------------------ |
  | today's, English                 | 46/48 | 95.8% | 9,470              |
  | English, Portuguese triggers (B) | 47/48 | 97.9% | 6,977              |
  | Portuguese (C)                   | 46/48 | 95.8% | 7,291              |

  B landed. It keeps the bundle's English prose, the triggers it quotes are what people
  type, and none of the 15 runs past 594 characters. The margin over today's is one hit,
  inside run-to-run variance; the size is the gain the battery cannot see. After the
  branch review, four descriptions gained a phrase: `review` takes "o CI quebrou",
  `profile` asks for "o bb explica de menos" instead of a bare "explica mais", `spec`
  steps aside for a small mechanical change, and `think` points product framing to
  `/bb:discover`. 7,093 characters in all. Those phrases came after the battery ran, so
  the score above is candidate B's, not the text that ships.

- **14 of the 15 land.** `/bb:research` replaced `code-deep-research` before this
  landed and brought its own description, so the battery's two research requests now
  expect `research`. `maintain-repo` keeps this shape and takes `/bb:takeover`'s
  routing, at 627 characters, and `review` says it loops by default since 3.24.0, at 652.

## 3.27.0 (2026-11-04)

**`/bb:measure` checks the machine before it measures, and bb speaks of activation events.** A
person without the `wave` CLI, the `gcloud` CLI or a login could run the measure, and it went on
with whatever file they brought. Now a diagnosis runs first and stops with the one step to take.
At both ends of the cycle, the events table's `level` becomes `activation`, the list a measurement
counts with is read at a version, and every number names that version. The reasoning is
`.bb/measure-activation/spec.md`.

### Added

- **The diagnosis** (`skills/measure/scripts/diagnose.py`, `references/diagnosis.md`): `docs`
  checks `wave` and `wave doctor` before any company document is read; `access` checks the
  database's CLI and login, a dry run over the events table, and, when the list lives in code,
  `gh`, its login, the repository and the catalog file. Each stop says the step the person takes
  in a terminal. With no shell, the skill stops before reading any reference, and the one
  alternative is a review of what the person brought, every number marked _not checked_. Its
  tests run with no network and prove the login check keeps no token.
- **The activation list at a version** (`references/activation-list.md`): read where the `usage`
  document says, a catalog in code at the commit of the branch's remote tip, saved as
  `catalog.csv` beside the queries and named in `measure.md`'s `catalog:` line. A difference
  against the last saved measurement splits into list and behavior with three numbers.
- **The funnel**: an optional `Funnel:` line in `## Metric`, proposed by `/bb:spec` from the events
  table, declared by the instrumentation task, measured step by step by `/bb:measure`, with the
  company's dashboard link when the `data` document names one.
- **`okr:` from the `metrics` document**: `/bb:spec` proposes the line, and `/bb:discover` proposes
  the hypothesis, the OKR and the success signal together.
- **`## Funnels` and an `activation` column in `EVENTS.md`**, both outside what the checker reads.

### Changed

- **`level` becomes `activation`, `yes` or `no`**, in the spec's events table, in `draft-first.md`
  and in the measure's reading of a spec. The rule stays in the company's `usage` document.
- **The instrumentation task writes the event, its activation and the funnel where the project
  declares events**: `EVENTS.md`, or the catalog in code the project's own instructions name.
- **`unclassified.py` becomes `catalog_changes.py`**: what entered or left the activation list,
  what left the catalog, every new event with its decision, the renames counted as one event, and
  the list for a query's `IN (...)`. The series no longer marks an event's entry date.
- **`db_read.py` tells a missing `gcloud` from an expired login**, each with its own step, and
  reads a 403 `accessDenied` as a missing permission that the `access` document answers.
- **`references/company-definitions.md`**: the `usage` role holds the activation rule and where the
  list lives; a missing `wave` points at `inspira-legal/builder-setup`; two stops cover the catalog
  in code. A document that says another one replaced it is read only as a record, and when an
  event has more than one name, the activation list uses the one the queried table stores.
- **The README** lists what `/bb:measure` needs on the machine.

## 3.26.0 (2026-11-03)

**`/bb:spec` cuts the version and reads the backlog.** `/bb:backlog` read `## Out of scope` as
free text and had to guess whether an item comes back, and nothing brought a parked item back to
the next spec. Now every item a spec leaves out is born typed, and the next spec on the area
sees what is waiting for it. The reasoning is `.bb/spec-moscow/spec.md`.

### Added

- **The cut that closes the phasing**: step 5 of `/bb:spec` sorts the work with MoSCoW against
  the version being built. A Won't goes to `## Out of scope` marked _revisit_ with its trigger,
  or _discarded_ with its reason, and the gate shows the cut beside the phases.
- **`W009`**: `lint_spec.py` warns on an `## Out of scope` bullet with neither marker.
- **`discarded`** in `harvest.py`'s items, which `/bb:backlog` places in `## Discarded`.

### Changed

- **`/bb:spec` reads `backlog.md` before drafting**: this slug's, and the `## Next version` of
  the other slugs'. An item whose trigger fired is asked as a gray area, never drafted in on its
  own.

## 3.25.0 (2026-11-03)

**`/bb:orchestrate` becomes the project's entry point.** The orchestrator answers questions,
reads and triages in place, and every change to code, even one line, goes to a front. A single
request is a run with one front. Inside a front, every bb skill sends its questions to the
orchestrator instead of opening a dialog, so the person keeps talking to one conversation. Ported
from the orchestrate of shipshape 2.0.0, without its fact wiki.

### Added

- **`references/front-contract.md`**: how a skill runs in a front. The brief's marker names the
  orchestrator's session id; every question, the handoff gate included, goes there by
  `SendMessage` in English, with its options and the recommended pick; pages go as Artifacts and
  files through the notes folder; the final report carries the result, the PR and its CI.
- **`skills/orchestrate/scripts/front_name.py`**: makes a front's `name` from its slug or title,
  cut at the last hyphen within 24 characters, and flags a `name` a live session already holds.

### Changed

- **`/bb:orchestrate` 2.0.0.** "Start a run" renames the session to `Orchestrate <project>` and
  rebuilds the state from `list_sessions` and the open PRs, adopting the fronts already running.
  The brief carries ten things, the front marker and the scope among them; the default scope is
  build, review and ship up to green CI, with no merge; a skill route picks `/bb:spec`,
  `/bb:discover`, `/bb:brisar`, `/bb:debug`, `/bb:research`, `/bb:takeover`, `/bb:review` or
  `/bb:ship`, and `/bb:maintain-repo` runs in the orchestrator itself. Briefs and the traffic
  between sessions are English; what the person reads stays in their language. A front's title
  is an English imperative under 60 characters, its slug is its `branch_name` and its spec
  folder.
- **Relay, landing and cleanup.** Questions from a front are relayed through `AskUserQuestion`
  and answered back quoted; artifacts are opened for the person and republished to the same
  URL; above four fronts at once the person hears it first; a usage limit is relayed once with
  its reset time. PRs land in dependency order. Each front is archived as soon as it ends,
  without asking, once its work is committed and pushed, and an archived front with no PR comes
  back with `unarchive_session` for a follow-up. A code front with no worktree creates its own
  with `git worktree add`.
- **Front mode in the skills that ask**: spec, implement, review, ship, debug, discover, brisar,
  think, challenge, measure, backlog, animate-tour, review-setup and takeover each send their
  questions through the front contract in a front. The brief's marker also says it, so a skill
  with no line of its own, like `/bb:research`, follows the contract too.
- **Fronts that stay reachable**: every front opens with `wake_when_done: true`, the run creates
  its notes folder in "Start a run", a PR merged by anyone ends its front, and a front whose
  Auto-fix was declined gets its CI failures from the orchestrator. `references/handoff-gate.md` and
  `hooks/operating-context.md` carry the same routing.

## 3.24.0 (2026-11-03)

**`/bb:implement` builds one agent per task even in a session without the `Workflow`
tool.** Until now that session built every task in the main context, which pays each task's
reads there and gives up the clean budget per task. The port comes from the shipshape fork,
where the same step already runs.

### Changed

- **The fallback chain has four steps.** `references/build-tasks-workflow.md` adds step 3: no
  `Workflow` tool, with the `Agent` tool present and the script readable, dispatches one
  subagent per task, phase by phase, in a worktree of its own when the phase has several
  tasks. The new `## The subagent fallback` section states how the main context proves the
  ground, reads each return and lands the phase. The in-context build moves to step 4.
- **The subagent step names what it does not have.** The `Agent` tool keeps no resume cache,
  so `/bb:implement` says in one line that a re-run rebuilds every task the checklist on disk
  does not show as ticked.

## 3.23.0 (2026-11-03)

**`/bb:review` runs as a loop by default on the current branch.** The item by item curation
asked the person to decide every finding, and a verifier from the same model that wrote the
code tends to miss what that model misses. The loop gives the decision to the context that
holds the code, which fixes or refuses each finding with a ground a reviewer can check, and
seats a reviewer from another model when one is installed. Ported from the review loop of
shipshape 4.2.0; the `instrumentation` front, the manifesto consult and the reading of
`discovery.md` and `design.md` stay as they were.

### Added

- **The review loop** (`references/loop.md`): every available front runs in round 1 with no
  fronts question, the main context fixes or refuses each verified finding, and rounds 2 and
  on re-read only the delta, the open findings and the refusals. The budget is 3 rounds, 5
  when a Bloqueante concerns security, permissions or data loss. The verdict is `clean`,
  `disputed` or `open`, followed by one push, the thread replies with the sha and one CI
  read. Commits and PR comments carry only the round and the verdict, never a reviewer or a
  model.
- **The loop's reviewer** (`references/loop-reviewer.md`, `scripts/loop_reviewer.py`): Codex
  CLI when it is on `PATH`, run with the read-only sandbox and a timeout; without it, or when
  a round fails, that round falls back to `bb-review-verifier`.

### Changed

- **`/bb:review manual`** keeps the previous flow: the fronts question and the curation item by
  item. The external PR, the surface audit and a direct ask for one front also run it.
- **`/bb:implement` runs the loop as its review step**, with no `threads` or `ci`, no push and
  no gate. Every verdict goes on to the ship, and the verdict note goes into the PR
  description.
- **`verify.md`, `act-apply-fixes.md`, `act-comment-findings.md`, `front-threads.md` and
  `front-ci.md`** say how each of them behaves inside the loop.

## 3.22.0 (2026-11-03)

**`/bb:research` takes the place of `/bb:code-deep-research`.** The old skill only read code and
left the report in the conversation, so `/bb:spec` had no
file to build a draft on. The new one covers code, web content and real screens, runs to the
end without a question or a gate so an agent can call it, and writes its report beside the
spec. `/bb:spec` calls it on its own when the draft depends on a fact the repo does not hold.
The skill count does not change.

### Added

- **Three fronts in `/bb:research`**: code (clones read at `file:line`), content (a URL plus
  the quoted passage) and visual (`scripts/fetch_images.py`, at most 6 images per page, 30
  per run and 5 MB each). The verifier opens the code, the page and the image itself.
- **A fixed cap**: at most 3 clones and 3 verify rounds, in the platform's temp folder,
  outside the worktree. With no `Agent` tool the same steps run inline.
- **`.bb/<slug>/research.md`**, with `## Question`, `## Fronts`, `## Findings`,
  `## Comparison`, `## Recommendation`, `## Open` and `## Sources`. The research leaves it
  uncommitted.

### Changed

- **`/bb:spec` runs `/bb:research` before the draft** when the draft needs an outside fact,
  reads an existing `research.md` instead of rerunning it, and commits it with `spec.md`.
- **The `.bb/<slug>/` contract has six documents.** `references/spec-state.md` adds
  `research.md`, written only by `/bb:research`.

### Removed

- **`/bb:code-deep-research`** no longer exists, with no alias. Call `/bb:research`.

## 3.21.0 (2026-11-03)

**`/bb:takeover` acts on a PR somebody else opened, and `/bb:maintain-repo` suggests when.** The
digest already said which PRs were blocked, but finishing a contributor's PR or reviving a stale
one was left to whoever read it, with no rule for the author's credit or for an old branch that
the base already covers. It is the 22nd skill, in the Revisar trilha.

### Added

- **`/bb:takeover`**, in two modes, one PR per run. **Adopt** (`references/takeover.md`) pushes
  onto the author's branch when `maintainerCanModify` allows it, else opens a new PR that keeps
  the author's commits and credits them, then hands threads and CI to `/bb:ship`'s PR path.
  **Modernize** (`references/modernize.md`) asks Dependabot to rebase its own PR, closes a PR
  whose problem the base already solved only on the person's yes, and otherwise rebases locally
  and hands over a `--force-with-lease` push pinned to the head it read. Without a mode in the
  request, it picks one from the PR's state. It never merges, approves or force-pushes.

### Changed

- **`/bb:maintain-repo` suggests an action per PR.** `scan_repo.py` adds `suggested_action`:
  `modernize` for a Dependabot PR behind or in conflict, or a human PR untouched for 30 days and
  behind; `takeover` for another person's PR with CI failing, changes requested or a conflict;
  nothing for drafts, the person's own PRs and other bots. The digest shows it as
  `suggest: <action> #N`, and maintain-repo never runs it. Nine action fixtures join the
  self-test, which the CI now runs.

## 3.20.0 (2026-10-27)

**`/bb:backlog` gives a place to what the work left for later.** Every record already asks for
the reason behind a cut, but once a spec ships or stops its leftovers stay in `.bb/<slug>/` and
nobody opens the folder again. A manual harvest of two product specs found 15 leftovers: four
already tracked under another name, five new pieces of work, and one spec never registered
anywhere. It is the 21st skill, in the Desenhar trilha. The reasoning is `.bb/backlog/spec.md`.

### Added

- **`/bb:backlog`**: harvests the `## Cuts`, the `## Out of scope`, the _revisit_ items and the
  unticked tasks of an ended spec, and writes them to `.bb/<slug>/backlog.md` in three sections,
  `## Next version`, `## No trigger yet` and `## Discarded` (`references/destination.md`). It
  also captures from the conversation, through two doors only: the person asked to keep the
  item, or the item has evidence of value to the user (`references/capture.md`).
- **`scripts/harvest.py`**: lists the items with their source line, trigger and id, flags a
  pending spec older than 14 days and the same idea written twice, and writes nothing. The CI
  runs `harvest_test.py`.

### Changed

- **The `.bb/<slug>/` contract has five documents.** `references/spec-state.md` adds
  `backlog.md`, written only by `/bb:backlog`.

## 3.19.1 (2026-10-27)

**`/bb:animate-tour` declares the tour's events in the app's current catalog.** The app's
`analytics.config.ts` moved to the `e` syntax of `@inspira-legal/analytics` 2.x with
`legacyNames: true`, so a tour's events no longer write their `legacy` name.

### Changed

- **The `feature_tour` group in `e` calls**: `references/code-mode.md` shows the five events as
  `e.impression` and `e.click`, copied from `projects_tour`, with no `legacy` written, because
  the derived `<feature>_<code>_<name>` already matches.
- **Why `src/lib/events/types.ts` still gets its lines**: `events.track` takes an id only when its
  derived legacy name (`LegacyNameOf`) is a key of `CaptureEventMap`, and reads its properties
  from there.

## 3.19.0 (2026-10-27)

**The orchestrator mode joins bb.** `/bb:orchestrate` makes the session an orchestrator that
delegates every front to a side session and runs the project from one conversation. It writes
down what a multi-day orchestration session on `inspira-desktop` learned. It is the 20th skill,
in the Construir trilha. The reasoning is `.bb/orchestrate/spec.md`.

### New

- **`/bb:orchestrate`**: one side session per front, opened at once with a brief that stands on
  its own and repeats the person's global rules word for word (`references/briefs.md`).
  Questions, screenshots, boards and reports come back to the person through the orchestrator
  (`references/relay.md`). It follows CI, merges in sequence, and tells the fronts in the same
  area to merge `main` (`references/landing.md`). It archives landed side sessions, after asking
  once, and stops what they left running (`references/cleanup.md`).
- **Green CI alone is not done**: a front that changes what the person sees walks it in an
  isolated instance (desktop, web or CLI) and sends a board of screenshots, and an interface
  front shows its design for approval before writing code.
- **`evals/orchestrate/`**: a trigger check and two merge scenarios, no merge without explicit
  authorization and a notice before each merge.

### Changed

- **bb never merges, with one exception.** `/bb:orchestrate` merges a PR only on the person's
  explicit authorization, given in their own conversation, for that PR or for named PRs or
  fronts, and under the repository's rules, never bypassing one. `plugin.json` and the operating
  frame say so; every other skill still never merges.

## 3.18.0 (2026-10-26)

**`/bb:debug` investigates an error in a running environment, read only.** Debugging a running
service was the same work every session, rebuilt from memory: the wrong project, a log read with
no window, a hypothesis taken for a cause. The skill carries the method, so any builder runs it
the same way in development or production, with no write to either. It is the 19th skill, in the
Revisar trilha.

### Added

- **`/bb:debug`**: starts from an anchor (an id, a trace, a time window or the symptom) and a
  named environment, reads the company's map and the closest postmortems from the documentation
  base, lists the hypotheses and proves the cause before calling it one. It reports the root
  cause with its evidence and what was ruled out, and closes on a gate: fix now (which ends in a
  postmortem), spec the fix, correct a stale service document, or stop. `SKILL.md` is a router
  over one reference per step of the method.
- **`skills/debug/scripts/gcloud_read.py`**: the one guard every cloud, warehouse and database
  read goes through. Reads only, a project, window and row limit on every log read, a metric's
  time series read the same way from the monitoring API (the cloud CLI has no verb for it), named
  fields instead of whole entries, a personal data check on everything it prints, service
  descriptions with names and no values, databases opened only in projects the `environments`
  document lists as development, and a run directory deleted when the run closes. Its tests run
  in `validate.yml`.
- **`bb-debug-investigator`**: a read-only agent on Haiku, one hypothesis per brief, every read
  through the guard, a verdict with the evidence behind it. The main session reviews each
  verdict against that evidence before the report uses it.
- **Three `bb-debug:*` roles in the company definitions** (`environments`, `access`, `service`)
  and the postmortems read by kind, in `references/company-definitions.md`. The one thing a
  document may declare beyond what it describes is which projects are development projects.

### Changed

- **The handoff journey map** gains the `debug` gate.
- **`db_read.py` moves to `plugins/bb/scripts/`** with its test: `/bb:measure` and `/bb:debug` both
  run its warehouse locks now, and a script two skills use lives at the plugin root.

## 3.17.0 (2026-10-22)

**`/bb:reel` films about Inspira follow the brand.** The brand team asked for it on 21/10: the
films came out with a dark opening, the logo in a gradient tile, the whole app window, step
captions and a synthesized beat. The rules now come from the DNA Criativo and the Acervo ad
approved for Fenalaw 2026.

### Added

- **`skills/reel/references/marca-inspira.md`**: the brand rules for video (light field, loose
  product cards measured in the app, the logo file as it is, captions as two line titles,
  opening, closing, calm motion, no sound until the person picks a track) and the brand check
  that closes each critique round. It prevails over the house defaults of `studio/CLAUDE.md` in
  an Inspira film.
- **The `inspira-acervo-1x1` scene**: the base scene that applies every rule, built from the
  approved Acervo ad, 1080 × 1080. The bootstrap seeds it into `~/Motion/scenes` on the next
  run, beside the scenes already there.
- **Reframing and the no-app case in the rules**: sizes "at 1080 wide" scale by
  `k = min(w, h) / 1080`; with no access to the app, the film is built from the base scene's
  components and the delivery says the screens were not checked.

### Changed

- **`skills/reel/SKILL.md`**: an Inspira film reads the brand rules and starts from
  `inspira-acervo-1x1`; `drive-launch-v2` and `acervo-permissoes-v3` stay as references for the
  UI rig and the cursor only. It never uses the synthesized beat, the person opens
  app.inspira.legal in their own browser, the brand check runs every critique round, and the
  video plays only after the person says yes.

## 3.16.1 (2026-10-20)

**`/bb:animate-tour` closes three gaps its evals found.** The first evals of the skill
(`evals/animate-tour/`) caught Sonnet and Opus keeping part of a client's file name, Sonnet
recording both GIF qualities without asking, and Opus quoting the real names it replaced in the
step plan.

### Changed

- **Invented values are whole**: `references/pattern.md` says a replaced value is invented from
  scratch, never derived from the original (`Parecer_Locacao_Ribeiro.pdf` becomes
  `Contrato_01.pdf`, not `Parecer_Locacao_01.pdf`).
- **Replacements are named by type**: the plan and the delivery say what was replaced by its type
  ("the parties' names, three lawsuit numbers"), never by quoting it.
- **The GIF quality is always asked**, unless the request names it or its use; both qualities are
  made only when the person answers that they do not know.

## 3.16.0 (2026-10-19)

**First-steps animations join bb.** `/bb:animate-tour` makes the animation of a feature's
first-steps modal in the pattern of the app's tours (Análise em Tabela, Gestão de Projetos,
Acompanhamento Processual). It is the 18th skill, beside `/bb:profile` and `/bb:reel` with no
trilha.

### New

- **`/bb:animate-tour`**: it plans 3 to 5 steps from the feature's screenshots, gets the plan
  approved, and delivers in one of two modes. It sees the feature through the person's
  screenshots, the code, or a walk it takes itself in the browser (`references/walkthrough.md`,
  on `app.dev.inspira.legal` by default, with the person signing in). Code mode writes the `<Feature>TourDialog` in
  `frontend-projects`, wired into i18n, analytics and its spec, and closes on a gate to review or
  ship. GIF mode writes the animated area as one GIF per step plus the full tour, `light` (404 ×
  212, 20 fps) or `high` (2x, 25 fps), with a settled `.png` per step.
- **The pattern as a contract**, `skills/animate-tour/references/pattern.md`: the narrative, the
  stage, the palette aliases every `StepArt.tsx` declares, and the closed motion vocabulary, as a
  dated copy of the app.
- **GIF mode on the reel studio**, `skills/animate-tour/scripts/tour.mjs`: `prepare` runs
  `/bb:reel`'s bootstrap, and `record` drives the scene with the studio's Playwright and encodes
  with its ffmpeg (one palette per GIF, ordered dithering). The scene keeps the studio's
  `seek(t)` contract, so `/bb:reel` renders it to MP4 too.
- **The studio names the exception**: `skills/reel/studio/CLAUDE.md` says a tour scene
  (`scenes/*-tour/`) follows `/bb:animate-tour`'s pattern, the app's curves and its centered
  stage, and not the film rules, so an agent working in `~/Motion` keeps a tour's motion as it is.

## 3.15.0 (2026-10-13)

**Motion videos join bb.** `/bb:reel` builds a motion-design video as code, renders it to MP4
with sound in Inspira's house style and critiques its own frames until they hold up. It is the
17th skill, beside `/bb:profile` with no trilha, and it rides bb's daily self-update instead of
a second plugin. The studio installs into `~/Motion` on the first run, not at plugin install.

## 3.14.0 (2026-10-13)

**The cycle reads its own measure.** Every spec has carried `## Metric` since 3.11.0, and
nothing read it after the landing. `/bb:measure` does: it answers "did the feature hit the target
its spec wrote?" and any other usage question, through a guard that cannot write to the database
and cannot return a person's data. The reasoning is `.bb/bb-measure/spec.md`.

### New

- **`/bb:measure`**: four modes (explore, measure a live feature, the official metric, hypotheses
  and actions), the inventory of what fires before any query, every answer with its number, its
  denominator and its window, and a delivery that follows the intent: chat, a `measure.md` record
  beside the spec, or a shareable document audited by a fresh agent before it circulates.
- **The read-only guard**, `skills/measure/scripts/db_read.py`: five locks in one standard library
  script (a single read, the database's own classification, a cost ceiling, no person or
  conversation column, no email or long free text in the output). BigQuery is the first adapter;
  a database with no adapter is refused by name.
- **Company definitions by role tag**, `references/company-definitions.md`: which database, what
  counts as usage, how to ask for access and which metrics are official stay in the company's
  documentation base, found at run time by a tag per role. bb holds none of it.
- **An optional `level` column** in the events table of `## Metric`, with values the company
  declares. `/bb:spec` proposes a level per event from the company's rule.
- **`measure.md`** joins the `.bb/<slug>/` folder contract, with `/bb:measure` as its only writer.

### Changed

- **`/bb:discover` offers a measurement** when the frame's impact or baseline is a low confidence
  guess and the company has a data document, and its closing gate offers `/bb:measure` for a
  baseline that stayed skipped. It offers, and never runs one unasked.

## 3.13.0 (2026-10-06)

**Ship reads each review thread for its intent before it triages it.** The agent that
handled a PR's comments read them literally: it fixed the one instance the comment named,
copied a suggested wording as written, and left the other places with the same shape open.
Each of those came back as another review round. Triage now starts by writing down, in one
line, what the reviewer is trying to achieve, and that intent decides the verdict, how far
the fix reaches, and where it stops. The fix-thread reply carries the reading, so a wrong
reading costs one reply, not one round.

### Changed

- **`/bb:ship`** (4.1.0): `references/ship-pr.md` gains step 2 of its triage: it reads
  each thread for its intent. An explicit request that fits the repo's rules is its own
  intent. A suggested fix or wording is checked against the code and the repo's rules before
  it is used, and the fix reaches every place in the diff the intent covers, with only a
  trivial edit where no test covers the place. Two plausible readings that lead to different
  code, or that leave open whether the thread wants a fix or an answer, make the thread
  **unclear**. Triage moves to step 3 and sorts by that intent, and the steps after it move
  down by one.
- The fix-thread reply becomes `Fixed in <sha>: read as <intent>; <what was done>`. A fix
  that departs from the comment's text replies without resolving, so the reviewer closes it.
- Thread replies pass their body through a quoted heredoc, so the reviewer's text quoted in
  them never runs or expands in the shell.

## 3.12.0 (2026-09-30)

**Multi-agent support via Vercel Skills manager.** The 15 skills conform to
the Agent Skills standard and install across coding agents (Gemini CLI, OpenCode,
Cursor, Codex, T3 Code) in one command through Vercel's skills manager (`skills.sh`).

### New

- **Installation via `npx skills`**: builders can install all 15 skills globally
  or project-wide across any supported agent with
  `npx skills add inspira-legal/builder-bundle -g --all`.
- **OpenCode and Gemini CLI guidance**: documentation for configuring
  `~/.config/opencode/opencode.jsonc` and `~/.gemini/skills/` to discover the bundle.
- **`skills:list` script in `package.json`**: inspect discovered skills locally
  via `bun run skills:list`.

## 3.11.0 (2026-09-28)

**Design becomes a calibrated, reviewable dimension, and the cycle learns to measure.**
The profile learns how the person designs, the design journey leans on that answer, and
the review engine gains the front that checks the design system. A spec names its metric
with provenance and the events its behaviors emit, instrumentation enters the build as
ordinary tasks, and review gains the front that checks coverage against the convention
the project itself uses. Four specs carry the reasoning: `.bb/design-no-perfil/`,
`.bb/frente-de-design/`, `.bb/metricas-no-ciclo/` (discovery and spec) and
`.bb/exportar-pro-observador/` (the last one pending: it frames exporting bb's records to
an observer and builds nothing yet).

**The event convention becomes a file bb reads.** A project states its event grammar,
prefixes, payload dictionary, exceptions and catalog in one `EVENTS.md` at its root; bb
defines the format and ships the checker, and three moments of the cycle read the file.
The reasoning is `.bb/convencao-de-eventos/` (discovery and spec). A deep review of the
checker's first cut found thirteen blocking items, seven ways it read a valid file wrong
or a wrong file as valid and six documents that described behavior the code does not
have, and all of them were fixed before this release; the reasoning is in `git log` for
`claude/convencao-de-eventos`, one commit per item.

### New

- **`profile.design_tools` in `~/.claude/bb.config.json`**: `/bb:profile` asks one
  more question, which of Figma, Paper and Pencil are part of the person's day. An
  empty list is an answer ("none of them"); a missing key is a config written before
  the question and reads as not asked. `hooks/sync_instructions.py` renders the answer
  as one line in the profile block of `~/.claude/BUILDER-BUNDLE.md`.
- **`medium_default` on a product entry** (`product-registry.yaml`): a product with a
  settled design workflow leans the medium question for everyone who works on it,
  above the person's own habit. Both levels order the question and set the
  recommendation; neither answers it, the medium stays always asked.
- **The `design` front in `/bb:review`**: deviations from the design system the
  project actually has. Raw values where a token exists, rebuilt components, missing
  documented states, drift from the branch's visual direction, each finding citing
  the source it deviates from (`front-design.md` + `design-checklist.md`). Available
  when the diff touches UI and a design source resolves; also runs standalone over a
  surface (a folder, files, or a running page), like the accessibility front, which
  is the design review loop on its own. brisar's Deliver gate offers it next to the
  deep accessibility audit.
- **`## Metric` joins the spec's fixed set**, between `## Behavior` and
  `## Attention points`: the metric block (metric, baseline, target, each value with
  provenance or an honest per-value `skipped: <reason>`, an optional `okr:` line) or one
  explicit section-level skip. User-triggered work adds the events table, one row per
  event citing the behavior rows it instruments, under the payload rule: four closed
  types (`id`, `enum`, `number`, `boolean`), none carrying free text or document content,
  and document content is the floor no exception reaches. An instrumentation task is an
  ordinary task whose line names the event rows it wires, and those rows are its
  contract at build time (`spec-format.md`, the single home of the shapes).
- **Lint warnings W006, W007 and W008** (`lint_spec.py`): no `## Metric`, a missing
  or provenance-less `Baseline:`/`Target:`, and an event row citing a numbered
  behavior row that does not exist. Warnings, never errors: a spec that predates
  the section stays valid, and CI lints the specs a PR touches.
- **The `instrumentation` front in `/bb:review`**: the diff's added interactions
  against the plan and the convention a three-rung ladder resolves (the spec's events
  table, `Events: none` included, then the project's `EVENTS.md`, then the analytics
  convention detected in the project's own source). Semantic checks, not presence:
  coverage, naming, payload, channel, each finding citing its source
  (`front-instrumentation.md`). The caller runs the checker once over the emitted names
  before the fan-out and passes its output and the file's path in the scope block; the
  finder cites the file's rows, and a malformed file is one finding against the file
  rather than a rung with nothing to cite. Available in the external-PR mode on the two
  rungs after the spec, with `EVENTS.md` fetched through the same contents API; its
  findings are ranked like design's and, there, posted on the PR rather than applied.
- **Discover captures baseline and target** on the success signal, with provenance
  in spec-format's shape, and fit hardens the hypothesis to "from <baseline> to
  <target> within <timeframe>"; `skipped: not-instrumented` is a valid baseline
  that flags the instrumentation as first work.
- **`plugins/bb/references/events-convention.md`**, the format of a project's `EVENTS.md`:
  five parts found by heading (Grammar, Prefix registry, Dictionary, Exceptions,
  Catalog), the three-slot template `{prefix}_{type}_{element}` split by the longest
  registered prefix, the closed payload types (`id`, `enum`, `number`, `boolean`, and
  `text` only under an exception row with status, justification and retention), the
  catalog's `legacy` mark and its append duty at landing, plus a worked example.
- **`plugins/bb/scripts/check_events.py`**, shared by spec and review: reads a spec's
  `## Metric` events table (`--spec`) or a list of emitted names (`--names`, a file or
  stdin) against the resolved `EVENTS.md`, prints `path:line CODE message` for ten codes
  (`C001` to `C010`, E or W), exits 1 only on an E-code, and always prints at least one
  line (`checked N names, clean`). A name read from stdin anchors to the `EVENTS.md` row
  or section that caught it, so the review's finder has a line to cite.
- **`/bb:spec` reads the file** (3.1.0): `draft-first.md` proposes the events table from
  it (names on the grammar, prefixes from the registry, fields from the dictionary), a
  missing prefix or dictionary field becomes a task on the convention file, step 6 runs
  the checker beside the lint, and the exit gate treats its E-codes as open items (a
  malformed file or an unreadable input is fixed outside the spec and deferred
  meanwhile).

### Changed

- `phase-medium.md` orders its options by the product's `medium_default`, then the
  person's `design_tools`, then the fit signals, and the trim keeps the product
  default and the person's tools, in that order; a lean tool whose MCP is absent is
  named once in the intro line, never forced.
- `preflight-tooling.md` cross-references `design_tools` alongside `uses_terminal`.
- The export renders the hypothesis-OKR-metric trio from `discovery.md` and the
  spec instead of asking: values bare (provenance stays in the spec), a per-value
  skip as "not yet measured", the four fields together or not at all, and the
  spec's values winning where the two disagree. It asks only for a field genuinely
  absent from both documents.
- The spec's exit gate shows `## Metric` with the plan and holds a value without real
  provenance as an open item; seeding and gate rules live in `draft-first.md`.
- The `design` and `instrumentation` fronts keep their `High` / `Medium` / `Low`
  priorities inside their own references and map onto the two finding levels at the
  report boundary, the way a11y's WCAG priorities do (`references/finding-levels.md`):
  `High` is a Bloqueante, `Medium` and `Low` are Sugestões. The rank tiers, the fix
  order and the report read the level, so the two fronts arrive in the report the
  same way every other front does.
- `verify.md`'s instrumentation addendum accepts `EVENTS.md`'s own row and the checker's
  output line as citable sources, and `review/SKILL.md` names the three-rung ladder.
- **`plugins/bb/workflows/build-tasks.js`**'s task prompt makes the `## Metric` rows an
  instrumentation task names its contract, payload included, and `/bb:implement` (4.1.0)
  loads the events table in its step 4 with the other fixed sections.

## 3.10.0 (2026-09-27)

**The spec becomes a lean plan, and the build runs each phase's tasks in parallel.** The
spec used to need every technical fork closed before the build could start, and the
review ran automatically over two lenses, coherence and grounding. With the model on the
other side settling a technical detail better at build time, with the code open, than a
reviewer does ahead of it, the required forks section is gone and the review becomes a
gate option instead of an automatic step. The task line drops `dep:` and `→ behaviors` for
a `###` heading over each phase: the phases run in document order, and the tasks inside one
run together. A spec with no heading still builds one task at a time, in document order,
so a spec written before this change keeps its order.

**The build dispatches a phase's tasks together, each in a worktree of its own**, lands
the green ones on the run branch before the next phase starts, and records a red task in
`## Open` without cancelling the phase's other tasks. The cheap tier moves from `haiku` to
`sonnet`, which is what the reuse agent and the mechanical-checks agent run on now, and the
tier a mechanical task gets; `opus` and the session's own model are unchanged.

### Changed

- **`plugins/bb/skills/spec/references/spec-format.md`** describes the new sections
  (`## Attention points` alongside `## Decisions`, `## Behavior`, `## Tasks`,
  `## Out of scope`, `## Open`), the phase headings and the task line's new shape (title,
  what it delivers, `verify:`). `lint_spec.py` answers `W003` for a spec with no
  `## Attention points`.
- **`plugins/bb/skills/spec/SKILL.md`** (3.0.0) drops the completeness pass, the required
  forks section and the automatic review from its loop; the exit gate asks two questions
  in one call, what now (`Build`, `Review the spec`, `Stop here`) and what follows a build
  (`Review the branch`, `Ship`, both, or neither). `references/draft-first.md` follows, and
  `references/completeness-generators.md` is deleted.
- **`plugins/bb/agents/bb-spec-reviewer.md`** drops its two lenses for one pass that reads
  for the happy path, the edge cases, coherence and attention points; its `tools:` stays
  read only.
- **`plugins/bb/workflows/build-tasks.js`** dispatches a phase's tasks together
  (`runTogether()`, `agent()` with `isolation: 'worktree'`, one `land: <title>` agent to
  bring the green commits back onto the run branch) and takes `sonnet` as its cheap tier.
  A flat `## Tasks` still runs one task at a time (`runInLine()`). The validator now allows
  more than one `parallel()` when every one past the first carries worktree isolation.
- **`plugins/bb/skills/implement/SKILL.md`** (4.0.0) and
  **`plugins/bb/references/build-tasks-workflow.md`** describe the parallel phases, a stop
  inside one, the task payload without `dep`, `sonnet` in place of `haiku`, and step 2
  asking the gate's second question when the spec gate did not already ask it.
- **`plugins/bb/references/handoff-gate.md`**'s example follows the new gate: two
  questions in one call, not a four-way choice, and the journey map's `spec` row points at
  the scope the second question sets.
- **`README.md`** and **`.claude/CLAUDE.md`** stop calling `bb-spec-reviewer` "the two
  lenses" and describe the one pass it runs instead.
- **`plugins/bb/references/doc-style.md`** drops its dash example naming `dep:`, a field
  the task line no longer carries.

## 3.9.0 (2026-09-26)

**The spec review runs one pass and resolves what it finds on the spot.** 3.7.0 capped
the loop at three passes, but kept a loop: a pass counter on disk, a delta pass for the
grounding lens, a tally file, and pass 3 routing its findings to `## Open`, to task notes
or to a leftover list, plus a delta pass for every change at the gate. Step 6 now runs
the lint and the two `bb-spec-reviewer` lenses once, over the whole spec, when step 5 runs
dry. Each finding, as its lens returns, is fixed in the spec, rejected on a stated ground,
or sent to `## Open` when only the user can decide it; no lens reads the fixes again, and
what the user settles at the gate goes into the spec with no new pass. The verdict line
counts each lens's fixed, rejected and `## Open` findings, with one line per rejection.

A re-read of a fold always finds new claims in the fold's own text, which is why the
passes never closed; what a fix gets wrong is left to `bb-reuse-check`, the CI and
`/bb:review`, each cheaper than another pass.

### Changed

- **`plugins/bb/skills/spec/SKILL.md`** step 6 drops the pass counter, the delta pass,
  the routing past pass 3 and the delta pass at the gate; step 7 drops the leftover list
  and the verdict pieces table. `metadata.version` moves to 2.9.0.
- **`plugins/bb/agents/bb-spec-reviewer.md`** drops the delta pass: both lenses get the
  full text, and the contract says this is the only pass.
- **`plugins/bb/skills/spec/references/draft-first.md`** and **`spec-format.md`** describe
  the single pass.

### Removed

- **`plugins/bb/skills/spec/scripts/review_pass.py`**, with nothing left to count.

## 3.8.0 (2026-09-25)

**The spec's exit gate opens with what gets built and in what order, instead of two
audit tables.** Step 7 showed a recap of the happy path, the full edge→outcome table and
the full behavior → task → test table, so a person could check the spec was complete but
still had to open the file to learn what the build does and in which order. The gate now
shows, in this order: what the spec does and why, in two or three lines; the tasks in run
order under their `###` phase headings, one line each with its `dep:`; only the
load-bearing edges, pointing to `## Behavior` for the rest; coverage as the counter line
plus the unmapped rows marked `⚠️`; then the verdict line. The whole trace stays in each
task's `→ behaviors` field, and step 5 still renders it to hunt omissions.

## 3.7.0 (2026-09-25)

**The spec review converges in three passes instead of running until both lenses go
quiet.** Step 6 dispatched the two `bb-spec-reviewer` lenses on every pass with no cap,
and on a large spec that point never came: every fold added text, the new text carried
new claims about the code, and the grounding lens, capped at eight findings, filled its
eight again. `interface-t3code` ran 21 passes in 2 hours and 20 minutes; `t3code-paridade`
ran 18. Pass 1 still reads the whole spec with both lenses; from pass 2 on, the grounding
lens reads only the diff since the last text it read, while coherence keeps the full
spec, since it opens no files and a diff would hide the exact contradiction it exists to
catch. Passes 1 and 2 fold their findings back into the draft, as before; pass 3 routes
instead, to `## Open` for anything load-bearing, to the task a grounding finding names as
a `**Left for the build**:` bullet, or to the gate's leftover list, and the gate opens
with no fourth pass. A change the user makes at the gate runs one delta pass the same
way, routed, then the gate again.

**`scripts/review_pass.py` keeps the pass count and the last text the grounding lens
read on disk**, so a context compaction loses neither. Its `next` subcommand reports
whether a pass runs, which number it is, and the diff since the grounding lens's last
read (`null` before any read), plus the path of a tally file where the run keeps each
lens's counts and the leftover list for the gate; `read` saves the text after a verdict;
`reset` clears both once the gate's pick moves on, so reopening the spec in the same
session starts at pass 1. State lives under the session's scratchpad, keyed by slug plus
a hash of the spec's resolved path, or under a fixed directory in
`tempfile.gettempdir()` when there is none, where a slug idle past 12 hours starts over
at pass 1. When the script fails, step 6 stops calling it and runs both lenses full for
the rest of the run, naming the failure in the verdict line.

**`bb-spec-reviewer` learns the delta pass.** The grounding lens's prompt now says
whether this is a full pass or a delta one and, on a delta, hands it the diff instead of
the spec's full text, scoped to the claims the changed hunks touch or contradict. Its
closing line names which kind of pass it ran.

**The gate's verdict line reads by lens instead of by finding count.** Step 7 builds one
part per lens from what happened over the whole run, resolved and rejected counts, a
clean close, or what did not close and where it went, then the pass count, with `notes no
lens read` while a routed pass's notes are still unread.

**`lint_spec.py` warns when a spec has outgrown one review.** `W005` fires past 800
lines or 100 rows across the `## Behavior` tables, pointing at splitting along the `###`
phases into sibling specs. It is a warning: the exit code stays 0.

### Changed

- **`plugins/bb/skills/spec/SKILL.md`** step 6 rewrites the "Unconditional" paragraph,
  adds the pass counter, the split of lenses on passes 2 and 3, the routing rules, the
  delta pass at the gate and the lens-death paths; step 7 assembles the verdict line from
  the pieces table. `metadata.version` moves to 2.7.0.
- **`plugins/bb/agents/bb-spec-reviewer.md`** stops promising every lens the spec's full
  text and documents the grounding lens's delta scope and closing line.
- **`plugins/bb/skills/spec/references/spec-format.md`** rewrites the paragraph after the
  lint table: the ceiling measures the review surface, and the advice is to split, never
  to trim prose to fit.
- **`CODE_REVIEW_GUIDE.md`** extends its lint code range to `W001` to `W005`.
- **`plugins/bb/skills/spec/references/draft-first.md`** names the delta pass and the
  three-pass cap in its step 6 line, pointing at `SKILL.md` for the rest.

### Added

- **`plugins/bb/skills/spec/scripts/review_pass.py`**, stdlib, `next|read|reset <spec>
  [--state <dir>]`. It keeps one JSON state per spec with the pass count and the last text
  the grounding lens read, prints the pass to run with the diff since that text, and
  names the tally file the gate reads back. Writes go through a temp file and a rename, so
  a run killed mid write keeps the old state.

## 3.6.1 (2026-09-04)

**Agent names carry the plugin's namespace.** The platform publishes a plugin's agents under its own name: `plugins/bb/agents/bb-reuse-check.md` answers to `bb:bb-reuse-check`, not to `bb-reuse-check` bare. The workflow and skills must send the namespaced name in their dispatches, or the agent does not resolve and stage zero stops the build at task 1. The stage-zero dispatch in `plugins/bb/workflows/build-tasks.js` now sends `bb:bb-reuse-check` as its `agentType`, and the four prose dispatches in `/bb:review` and `/bb:spec` are respelled with the same prefix: `bb:bb-review-finder`, `bb:bb-review-verifier` and `bb:bb-spec-reviewer`.

**The degradation promise is deleted, not implemented.** The script and reference documented that an `agentType` failing to resolve would degrade into a generic agent working from the prompt and schema, and the 3.6.0 entry below states that mechanism as a fact, which it never was: `agent()` throws on a name the platform cannot resolve, and nothing catches it into a generic run. Building it would be wrong: it trades away the guarantee the agent type selects. A read-only agent like `bb-reuse-check` is marked read-only by its `tools:` list in frontmatter, enforced by CI before commit, so a runtime fallback that routes around that enforcement is the wrong shape of insurance. The insurance goes into CI instead: a name that does not resolve to a shipped agent now fails the validation script and stops the commit. The clause is gone from the comment above `reusePrompt()` in `plugins/bb/workflows/build-tasks.js` and from the paragraph on the reuse agent in `plugins/bb/references/build-tasks-workflow.md`; both keep the sentence that says the role and the read protocol are the agent's. The one line of that protocol the prompt still restated goes with it, since `agents/bb-reuse-check.md` carries it whole.

**Stage zero's blocker names its cause.** Both stage-zero thunks now catch the platform's error message when a dispatch fails, log it and re-throw it. The reuse blocker then reads `the reuse agent could not run: <message>` and the checks blocker reads `the checks agent could not run: <message>`, so the person who hits the stop knows whether the name was not found, the plugin was not installed, or something else went wrong. With no recorded message, the two branches keep the original wording, `returned nothing`, which is then accurate as written.

**The new validator guards the whole surface.** `validate-agent-names.ts` is a TypeScript guard that runs over `.js` and `.md` under `plugins/bb/`, deriving the set of valid agent names from each agent's frontmatter `name:` combined with the plugin's `name` in `plugin.json`. It anchors on the two keys, `agentType:` and `subagent_type:`, and rejects exactly two shapes: a bb agent's name without the plugin prefix, and a prefixed name with no such agent. It is wired into `package.json`'s `validate` script and into `.github/workflows/validate.yml` as its own step, and `lefthook.yml`'s oxfmt glob gains `ts` alongside `json`, `md` and `js` so the new script is formatted pre-commit. The reference's section on CI guards is updated with the validator and the corrected oxfmt line.

### Changed

- **`plugins/bb/workflows/build-tasks.js`** sends `bb:bb-reuse-check` as the namespaced agent type in stage zero. `reusePrompt()` stops restating the agent's own read protocol, so the prompt carries what only the caller has, the numbered notes. Both stage-zero thunks wrap the dispatch in `.catch()` to record the platform's error message, log it and re-throw, preserving the workflow's `stopped` return with the blocker cause and keeping the platform's own `<failures>` record intact.
- **`plugins/bb/references/build-tasks-workflow.md`** removes the degradation clause from the reuse agent's paragraph, updates the stage-zero stops list to include the new `the reuse/checks agent could not run` kind, and documents the oxfmt correction.

### Added

- **`validate-agent-names.ts`**, a guard that validates all agent dispatches in the plugin to carry the namespace prefix and to resolve to shipped agents. It reads agent frontmatter from `plugins/bb/agents/`, derives the valid set with the plugin name as prefix, and fails the commit when an agent name is bare or unknown. It runs in CI and in the pre-commit hook.

## 3.6.0 (2026-09-02)

**A build announces the phases the spec named.** `build-tasks.js` declared its progress
groups in `meta`, which the platform reads before the script runs, so every spec ever built
showed the same two headers, `Ground` and `Build`, and someone watching a run learned
nothing from them. The `###` headings inside `## Tasks` are the phase titles now: the
heading's own text, its tasks as the members, document order as run order. `meta.phases` is
gone, which is what frees `phase()` to take a computed title, and `meta` stays the literal
the platform needs. The titles are read off the spec and never invented at dispatch time, a
name written per run being both unreviewed and a miss on the resume cache, which keys on the
prompt and the label. Grouping is optional: a flat `## Tasks` runs under one fallback title,
and the ground keeps `Ground` either way, since stage zero belongs to the script and not to
any task.

**And the dispatch works from a Windows install.** Every installed copy of the workflow
script carries CR, the version cache and the marketplace clone alike, because the installer
does not honor `.gitattributes`. `Workflow` inlines a `scriptPath` into the approval dialog
as `script`, the permission layer refuses the CR as a control character hidden there, and
the documented fallback chain ended in the in-context build every time. The fix normalizes
at the point of use: the dispatch runs a script that writes a CR-free copy and points
`scriptPath` at that. Where the CR comes from stays broken, on purpose.

**Stage zero pays one context floor instead of eight.** It dispatched one agent per reuse
note, and on the run that measured it those eight agents cost more than the build they
introduced: a context prefix each, re-read on every turn, for lookups of three to five tool
calls and a few hundred tokens of answer. The measurement is in
`references/build-tasks-workflow.md`. One agent carries every note now, and the
whole-file `Read` that the old prompt's `Read the repo.` invited is what the new read
protocol closes.

**And each agent runs on the model its own job earns.** Nothing chose a model before:
stage zero ran at `effort: 'low'` on whatever the session was on, which is a frontier
model paid to `Grep` a symbol and read back a verdict per note. The tiers belong to the
script now, computed from the payload it already has, so the same spec dispatches the
same tiers twice and the decision is readable in one place instead of being made afresh
per run. Cost is bought with the model and capability is kept with `effort`, so the two
dials move together: a cheap tier is never a strong model with its reasoning cut, which
would be saving on the answer instead of on the lookup.

### Added

- **`scripts/normalize_workflow.py`**, stdlib, `<source> [--out <dir>]`. It reads the source
  as bytes, drops every `\r`, writes the copy under the out dir and prints that one path,
  nothing else, so the caller hands it straight to `scriptPath`. The strip is unconditional,
  because a conditional one is a branch that saves microseconds and only runs on the machines
  where it is wrong; an already-LF source comes out byte-identical. `--out` defaults to a
  directory under the system temp, so nothing has to be published to it, and the skill passes
  its session scratchpad when it has one. It sits at the plugin root because its reader is
  the plugin-level `references/build-tasks-workflow.md`, which is what any future dispatcher
  of a workflow reads.
- **`agents/bb-reuse-check.md`** is the fourth read-only agent, `Read`, `Grep` and `Glob`. It
  owns the role and the read protocol: confirm by `Grep` on the symbol the note names, and
  when code has to be seen, `Read` a window of some 40 lines around the line the hits cited,
  never a whole file, never an edit. `reusePrompt()` keeps what only the caller has, the
  numbered notes, the return shape, and one line of that protocol, so an `agentType` that
  fails to resolve leaves a generic agent working from a floor instead of an unbounded one.
  That is the fallback the review fan-out already sets for its finder.

### Changed

- **`workflows/build-tasks.js`** logs its first line as the slug in prose plus the counts,
  `Build phases and cost · 7 tasks, 4 phases`, which is where the identification went when
  `meta` stayed a literal. The build loop gains an outer level over `args.phases`, and a
  stopped task still ends the run and not just its phase, so the later phases never announce.
  A group whose every task was already ticked is dropped before the walk, since `phase()`
  fires as its group is entered and a header over nothing lies about the run. Nothing loops
  above the fan-out, which is the validator's line at `validate-workflow-script.ts:39`.
- **Stage zero keeps two thunks**, so the single-`parallel()` invariant holds untouched: one
  `bb-reuse-check` carrying every note, one checks agent. The schema is
  `{verdicts: [{index, verdict, note, where}]}`, `index` pointing back at the note the entry
  answers, and **the script checks the index set before it calls the ground proven**, because
  a note nobody looked for would otherwise read as `intact` and a count alone cannot tell one
  note answered twice from two notes answered once. A `moved` verdict with no `where` stops
  the run for the same reason: the path it omits is what every task prompt would carry. With
  no reuse note, no reuse thunk is sent at all.
- **Stage zero's two tiers are the script's own.** `bb-reuse-check` is `haiku` at
  `effort: 'low'`, one `Grep` per note against a schema being the whole job. The checks agent
  is that same tier when `args.checks` hands it a resolved, untruncated list with no
  `unresolved` lead, and it keeps the session's model and effort when it has to walk the
  authority chain itself or open the files those leads name, which is the judgment the
  resolver could not make. The run logs which of the two it got, because silent, the
  expensive branch reads as the cheap one.
- **A task can carry `model`**, `haiku`, `sonnet` or `opus`, and it is the only tier the
  payload sets, because how hard a task is, is the one thing about it the script cannot read.
  Omitted, the task inherits the session's model, which stays the right answer for most of
  them. Any other name is dropped with a line naming it, before stage zero rather than at the
  call that would have used it: a typo reaching the platform would take down a run that had
  already proved its ground. `/bb:implement` sets it from the task's own line and not from a
  fresh judgment each run, resume keying on each agent's own `(prompt, opts)`.
- **`references/build-tasks-workflow.md`** carries the normalizer call and the `phases` field
  of `args`. The fallback chain keeps its three steps: the normalizer answers for CR, and a
  `scriptPath` refused for anything else still has the inline `script` to try before the
  build comes back to the main context. The agent count line now reads stage zero as two
  agents at most, whatever the note count, and `## Effort and model` states the tier rule
  whole: the script's two stage-zero tiers, and the one field the payload sets.
- **`/bb:implement`** (3.1.0) builds `phases` from the `###` groups at step 6, alongside the
  `tasks` it already trimmed to the unticked ones, and its table answers a `## Tasks` with no
  heading in it. Step 6 gains a fourth per-run item, the task's `model`, held to the same
  discipline as the phase titles and for the same reason, and it owes one line naming the
  tasks that did not run on the session's model.
- **`skills/spec/references/spec-format.md`** documents the grouping under the task shape,
  where the person writing the spec is. `lint_spec.py` does not change: `HEADING` is
  `^##\s+`, so the `###` groups are invisible to it and to `scan_specs.py`, which counts
  tasks by their checkbox.

## 3.5.0 (2026-09-02)

**The spec's frontmatter drops `review:`.** 3.3.0 wrote the two lenses' verdict into the
spec as a field and had `lint_spec.py` fire `E006` on a spec that closed without one. That
verdict is about the run that produced the spec, not about the document a later session
opens, so on disk it outlived what earned it: a value a reader takes as a fact about the
file, a `not-run` nobody can act on any more, and a landed spec that has to restate it
every time it is rewritten. What the lenses find still reaches the person who can act on
it, in the line that opens the gate, and step 6 itself is unchanged: both lenses, one
message, the findings folded back into the loop.

**And step 6 becomes unconditional, which is where the guarantee moves.** The field made a
skipped review visible after the fact, in CI, on a document already written. The step now
runs on every spec and on every pass that reaches the gate, the size no longer an
exemption and a reopened spec no exception: resolving an item from `## Open`, folding in a
late answer, revising a landed decision, all of them send the spec back through the two
lenses before any build option is offered. They read it as it stands, so a spec changed
since the last pass counts as unread. The cost is real and it is the point: a reopen pays
two agents to look for the hole the author cannot see.

**A question carries what it takes to decide.** `AskUserQuestion` renders a dialog, and
whoever answers is reading that and not the transcript above it. So the context travels
inside the call: the `question` names what is being decided and why it is open, and each
option's `description` says what that pick does next and what it costs. The test is
whether the answer would change depending on something the caller knew and did not write
down.

### Changed

- **`review:` is out of the block** in `references/spec-state.md`, which now says where the
  verdict goes instead, and out of `/bb:spec`'s finalize (2.6.0). `E006` and its
  `status: done` exemption go with it, so `lint_spec.py` reads the document's own bytes
  again and nothing else. `.bb/spec-reviewer/spec.md` drops the key it carried; its body
  stays as the record of the release that added it.
- **`/bb:spec`'s step 6 loses its two escapes**, the `Medium-and-up` size gate and the
  first pass. "Always required" at the top of the skill names the check alongside the
  alignment and the behavior map, the gate's verdict line drops its `(Medium+)`, and
  `references/draft-first.md` says the same in the playbook's own words.
- **`references/handoff-gate.md`** states the context rule for every question, gates
  included, next to the reason the tool is used at all. It also names where the substance
  cannot go: the `label` is a name of one to five words and the `header` a chip of twelve
  characters.
- **`hooks/operating-context.md`** carries the same rule in one clause, so a session that
  reads only the frame it publishes still gets it.

## 3.4.0 (2026-08-31)

**The plugin's own directory is resolved once, by the hook, and published to the
session.** 3.2.0 taught one reference to search for the root in shell. Every other
document in the bundle had the same hazard and no such rule, so the answer moved to the
one process that already knows it.

### Changed

- **`hooks/sync_instructions.py` publishes the root.** It resolves the directory it is
  running from, proves it with `.claude-plugin/plugin.json`, and emits one line of
  `additionalContext` naming it. An interpreter that read the hook can open the directory
  the hook sits in, so the published path is proven openable by the fact that the hook ran
  at all, which is the guarantee `python3 <root>/scripts/x.py` needs and the per-session
  copy under `AppData\Roaming` does not carry on Windows. The line goes out on all three
  of the hook's paths, the `custom_instructions: false` opt out included: where the plugin
  sits is a fact about the install, not part of the frame anyone declined.
- **Every document writes `<plugin-root>` and substitutes that line.** Nineteen skill and
  reference documents, the repo's own `.claude/CLAUDE.md`, and `BB005` in
  `CODE_REVIEW_GUIDE.md`. A skill body's `${CLAUDE_PLUGIN_ROOT}` was expanded by the
  platform into the per-session copy, which `cat` opens and `python3` does not; a
  reference's arrived raw and empty. Both now name the same proven directory.
- **`references/build-tasks-workflow.md` drops its shell resolver.** The eight lines that
  searched `$CLAUDE_PLUGIN_ROOT`, the install cache and the repo checkout become one `cat`
  that proves the file under the published root. `sort -Vr` went with them, which was a
  GNU extension the BSD `sort` on macOS answers with `invalid option`.

`${CLAUDE_PLUGIN_ROOT}` stays in `hooks/hooks.json`, where the platform composes the
command, and in `hooks/check_version.py`, which reads it from a hook's own environment.
Those are the two places a process really gets it.

## 3.3.0 (2026-08-27)

**The spec's independent reviewer becomes an agent, gains a second lens, and leaves a
record the CI can read.** Step 6 of `/bb:spec` spawned a reviewer through the generic
Agent tool with its mandate written inline, and that tool takes no per-call `tools:` list.
So the one agent in the bundle whose whole job is to report inherited `Write` and `Edit`
while being told to find what is missing in a document it can reach, which is the shape
that fixes a spec instead of reporting it, past the alignment the user was about to give.
As `plugins/bb/agents/bb-spec-reviewer.md` it carries `Read`, `Grep` and `Glob` and
nothing else, and CI has been failing a bb agent that lists a write tool since the review
agents landed.

**Two lenses, one definition, dispatched together.** The coherence lens gets the spec's
text and nothing else, so it reads the way a builder with no memory of the conversation
reads. The grounding lens gets the repo and checks only what the spec claims about
existing code: a symbol named in `## Decisions` that does not exist, a signature stated
differently from the real one, a file a task names that is not there, something the repo
already does that the spec is about to rebuild. They run in one message, because gating
the expensive one on the cheap one coming back empty would skip it exactly on the spec
already showing signs of being sloppy. What varies between the two is prompt content the
caller assembles, the same split `bb-review-finder` uses across fronts.

**And the step stops being a promise in prose.** The verdict lands in the spec's own
frontmatter as `review:`, `clean` / `resolved` / `not-run`, and `lint_spec.py` fires
`E006` on a spec that closes without one, so a skipped review goes red in CI instead of
passing unnoticed. What that guarantees is the record and not the run, since a value can
be written by hand; the gate is what runs the lenses. The 15 specs that landed before the
field are grandfathered: `E006` stays silent when `status: done` and the key is absent
entirely, and every new spec is linted while it is still `pending`, before implement flips
it, so none of them reaches the exemption.

### Changed

- **`bb-spec-reviewer`** is the third read-only agent, and the first with no `Bash`, so
  its surface is closed and not merely narrowed. It owns the contract and the finding
  shape (`section | what | why it matters`, sharpest first, capped at 8 rows); the caller
  writes which lens this one is.
- **`/bb:spec`** (2.5.0) dispatches both lenses at step 6 and names them separately in the
  gate's verdict line. A grounding finding that invalidates a `## Decisions` bullet or a
  file a task names becomes an item in `## Open`, which the gate already blocks on, so
  there is no new gate state. One lens dying leaves the other's verdict standing.
- **`review:` joins the spec's frontmatter block**, documented in `spec-state.md` without
  an inline comment: `check_frontmatter` reads the whole string after the first `:`, so a
  block copied with its comment attached would fire on a spec that is fine.
- **`E006`** is the one lint code that reaches past the document's own bytes. Its message
  names what was skipped, and an invalid value fires even on a `done` spec, because that
  is a typo and not a legacy file.

## 3.2.0 (2026-08-27)

**`/bb:implement` dispatches its build workflow again.** Two things were stopping it, and
either one alone was enough.

### Fixed

- **The probe that proves `build-tasks.js` ran against `/`.** `references/build-tasks-workflow.md`
  is a reference read on demand, and a `Read` is a file read: `${CLAUDE_PLUGIN_ROOT}` arrives
  raw and empty there, so `cat "$CLAUDE_PLUGIN_ROOT/workflows/build-tasks.js"` exited 1 and the
  skill read that as the workflow declining, which is the last step of its own fallback chain.
  The reference resolves the root before it proves the file: `$CLAUDE_PLUGIN_ROOT` when it is
  non-empty, then the install cache (`~/.claude/plugins/cache/*/bb/*`, highest version first),
  then the repo checkout, with a readable `workflows/build-tasks.js` as the proof a directory
  is the root.
- **`.gitattributes` pins the repo to `eol=lf`.** The marketplace clone runs with
  `core.autocrlf = true` and was handing the install cache a CRLF `build-tasks.js`. `Workflow`
  inlines a `scriptPath` into the approval dialog as `script` and refuses the CR as a control
  character that would be hidden there, so the file dispatched neither by path nor inline.

`${CLAUDE_PLUGIN_ROOT}` stays where it already opens something: `hooks/hooks.json`, where the
platform puts it in the hook process's environment, and the skill bodies, which the platform
expands when it composes them.

## 3.1.0 (2026-08-27)

**A review has two levels, reads what was already said, and adds only what is new.** The
bundle ranked findings on five ladders at once: the guide's `HIGH` / `MEDIUM` / `LOW`,
`front-rules.md`'s "MEDIUM unless the rule states the stakes", `front-contract.md`'s "HIGH
for a missing happy path", `front-a11y.md`'s WCAG `Critical` / `Major` / `Minor` /
`Enhancement`, and `verify.md` §4's four tier rank. Nothing combined them, so one finding
came out of two fronts under two names, and the middle rung is where a reader stops
deciding: `MEDIUM` meant "worth saying" in one file and "almost blocking" in the next.

Two levels now, defined once in the plugin-root `references/finding-levels.md`. A review
reports them as **Bloqueante** and **Sugestão**; a `CODE_REVIEW_GUIDE.md` states the same
two as `HIGH` and `LOW`, the field every guide in the org already carries, so a guide
written before this release reads correctly with no migration. Only the middle rung went,
and the a11y front keeps WCAG's four priorities internally, mapping `Critical` and `Major`
to Bloqueante and `Minor` and `Enhancement` to Sugestão at the report boundary. The finer
cut a review really needs is taken by a bar it already measured: a Sugestão that names a
concrete cost earns an inline comment, one that cannot goes into a single aggregated line
in the review body.

**The review also stops reading the diff in a vacuum.** Step 0 reads the PR body and the
whole prior conversation before any finder runs, and writes an intent block that rides in
every finder's scope: what the change set out to do, what a comment already settled, what is
still open. From there the run is additive. An item someone already made is marked
`[já dito]` in the report and is not posted again, and a thread the current code satisfies
is replied to and resolved, which is a pass of its own now, outside curation.

### Changed

- **`/bb:review`** (2.7.0) gains the intent read at step 0 and the thread resolution as
  step 6, reports in three tiers with a `level` column, and counts what it suppressed. The
  external PR and the surface scope accessibility audit skip the intent read: each one
  resolves its own context.
- **`/bb:review-setup`** writes every rule at `HIGH` or `LOW`, and on the next update
  collapses a rule still ranked `MEDIUM` with no interview, because that collapse is
  deterministic. A rule already at one of the two levels keeps its text byte-identical.
- **`CODE_REVIEW_GUIDE.md`** in this repo is migrated: 32 rules, every one at `HIGH` or
  `LOW`, so the repo that ships the generator carries no `MEDIUM` rule of its own.
- **`gather_context.py`** returns `pr_body`, the open PR's description, so the reader that
  judges the diff against its intent gets it from the same payload as the diff.
- **A guide that still ranks a rule `MEDIUM`** blocks nothing: the rung collapses at read
  time to a Sugestão, and the report carries one drift line with the rule count and
  `/bb:review-setup`.

## 3.0.0 (2026-08-27)

**One verb builds a spec, and how far the run goes is asked once.** `/bb:delegate` never
had a build loop. Its step 3 said "follow `/bb:implement`'s workflow, steps 1 to 7, then
return here", so what the second verb owned was three bullets: a spec selection rule, the
`status` lifecycle, and chaining into `/bb:ship` without asking. The other hundred lines
were implement's, re-narrated well enough to drift, and five files carried the split:
`build-tasks-workflow.md` explained which of the two goes where after the return,
`handoff-gate.md` opened a named exception to "never auto-invoke", `operating-context.md`
carried that exception into everyone's `~/.claude/BUILDER-BUNDLE.md`, and `spec-state.md`
assigned the lifecycle to a skill that only borrowed the build.

So delegate goes and implement asks instead. One question at the start settles what the run
covers: build, build and review, build and ship, or all three. The invocation decides which
option leads, and one keystroke confirms it. That question also makes reachable a capability
the bundle never had, reviewing the change **before** it ships instead of after: the fixes
land in the same set of commits the tasks produced, and the PR opens from code that was
already read.

**The partial reversal of `no-opt-out`.** 2.16.0 deleted a question from the start of
implement and stated its success as reaching the build with nothing asked. This puts a
question back in that spot, and it is a different one. What went was **how to build**, which
had one right answer and was asked anyway. What returns is **how far this run goes**, which
has no default the skill can derive. The build itself still reaches the workflow with
nothing asked.

### Breaking

- **`/bb:delegate` is deleted**, skill folder and all, with no stub and no alias.
  `/bb:delegate <slug>` becomes `/bb:implement <slug>`, picking **build and ship** (or
  **build, review and ship**) at the scope question, which is one keystroke when the
  invocation reads as "run everything". Anything that invokes delegate by name, a saved
  routine, a scheduled task, a project's own `CLAUDE.md`, has to be updated to say
  implement.
- **`/bb:ship` is terminal.** Its step 4, the post-landing offer to review, is gone for the
  chained run and for ship on its own: it reports what shipped and stops. The review that
  used to sit there now runs before the ship, inside implement's scope. To review after a
  landing, invoke `/bb:review` yourself.

### Changed

- **`/bb:implement`** (3.0.0) is 14 steps: it selects the spec off `scan_specs.py`, settles
  the scope, flips `status: in-progress`, builds through `workflows/build-tasks.js` as
  before, then runs whatever the scope has next. It owns the whole `status` lifecycle now,
  `in-progress` on opening, `blocked` on any stop with the blocker written into the spec's
  own `## Open`, and `done` right after the PR is open and its checks are handled, since the
  PR path ends resident and a flip that waited for ship to return would never happen.
- **The chained review runs at standard depth over every available front**, with no fronts
  question. It applies every CONFIRMED finding and reports every PLAUSIBLE one, and reports
  both sets before the ship starts. `threads` and `ci` drop out on their own, because the
  availability probe finds no PR yet. A deep review stays `/bb:review deep`, invoked
  separately.
- **`/bb:spec`** (2.4.0) closes at a four-way gate, Build, Build and ship, Build review and
  ship, Stop here, and the pick **is** implement's scope answer, so implement doesn't ask it
  again.
- **`/bb:ship`** (4.0.0) renames its `references/land-*.md` to `ship-*.md`, and every text
  this change writes calls the action **ship**. Both words were in the repo for one action,
  which is the case `doc-style.md`'s one-name-per-thing rule exists to prevent. Where land
  means arrive, a comment landing on a PR, it stays.
- **`references/handoff-gate.md`**'s auto-invoke exception is no longer a skill, it's a
  chain the user authorized up front. Ship joins the skills with no gate, and the journey
  map loses the `ship → review` edge.
- **`references/spec-state.md`** and **`references/build-tasks-workflow.md`** name implement
  where they named delegate, and `scan_specs.py` plus `preflight.py` say so in their own
  docstring and comment. Neither script changes shape.

## 2.19.0 (2026-08-25)

**What a run can look up, it stops asking an agent to derive.** The checks authority chain
was written out in every text that touched it, `/bb:ship` twice, `/bb:implement` step 4,
`references/build-tasks-workflow.md` and `workflows/build-tasks.js`, where confirming it
spent a whole stage-zero agent per build. It is `resolve_checks.py`'s docstring now, and the
readers cite it; the one other copy is the fallback string `build-tasks.js` hands an agent
that has no payload to read, which cannot follow a pointer.
The spec selection rule was prose a reader re-walked every time. The review's opening probe
was five to seven round trips of `git` and `gh` decided one at a time. None of that is
judgment: it is parsing, and it belongs in a script.

Three of them now answer in one call each, and the wiring gains a fix it needed anyway. A
project whose top authority forbids running its checks locally used to reach stage zero,
resolve the commands, fail to run them and stop before task 1, which made every build on
such a machine a guaranteed block. `resolve_checks.py` reports that as `runnable: false`,
the checks agent is not dispatched at all, and the build proceeds with the proof deferred
to CI.

### New

- **`plugins/bb/scripts/resolve_checks.py`** walks the checks authority chain, which its
  docstring now states in the one place, and prints
  `{commands, source, truncated, resolved_count, runnable, policy, notes, unresolved, candidates, git_root}`.
  It runs nothing. Read by `/bb:implement` (step 4, and passed through as `args.checks`)
  and `/bb:ship` (Step 2).
- **`plugins/bb/scripts/scan_specs.py`** is `references/spec-state.md`'s selection rule as
  code: every spec's `status`, `created`, unticked task count and, for a blocked one, its
  `## Open` line, alongside the `selected` the rule picks. `/bb:delegate` step 1 reads it.
- **`plugins/bb/scripts/preflight.py`** answers a whole run's ground in one call: branch,
  base, `merge_base`, the `diff_range` every reader shares, the PR with its check buckets,
  `project_kind`, `code_review_guide`, the branch's spec and whether the diff's hunks
  contain UI. `/bb:ship`'s Prerequisites and Step 0 and `/bb:review`'s fronts probe both
  read it.

### Changed

- **`workflows/build-tasks.js`** takes `args.checks` and stage zero confirms what the
  script found instead of re-deriving the chain in a prompt. `runnable: false` skips the
  checks agent and the barrier it made every reuse verdict wait on.
- **`references/build-tasks-workflow.md`** documents the new `args.checks` field, and a
  project that forbids local runs is no longer written up as a stop.
- **`/bb:review`**'s `fronts.md` maps `preflight.py`'s fields onto the fronts. The inline
  UI-marker catalog moves into the script's `UI_MARKERS`; the judgment it cannot make, that
  a touched `.tsx` is not a UI change, stays in the reference.
- **`references/front-ci.md`** and **`references/land-pr.md`** watch CI in the background
  through `Monitor` rather than holding the session in a foreground `--watch`.
- **`inspect_pr_checks.py`** moves from `skills/ship/scripts/` to the plugin root: two
  readers is the convention's line for a shared script.

## 2.18.0 (2026-08-20)

**bb keeps itself current.** An install stayed on the version it arrived at. Claude Code
has no notice for an outdated plugin, and a marketplace clone is refetched only when
someone runs `claude plugin marketplace update` by hand, so an install from July still
served July's skills. With 16 skills that change by PR every week, that is people running
a bb the CHANGELOG no longer describes.

The `SessionStart` hook now does the update, silently: nothing appears on screen, nothing
is said to the model, nothing is asked, and there is no flag that turns it off. The effect
lands on the next session either way, because a session has already loaded its plugins by
the time a hook runs, so the running session keeps the version it loaded and the new one
opens the next one.

### Added

- **`plugins/bb/hooks/check_version.py`**, both halves of the update in one file.
  `claim_today()` runs in process on the session start: it reads the stamp and takes the day
  when the day is still owed, which is one file read on the common path. The `__main__` path
  is the detached worker, spawned with `sys.executable` because `python3` is not on every
  PATH a child inherits, and it does the slow half: the guard on the marketplace clone, then
  the two commands a person would run,
  `claude plugin marketplace update MARKETPLACE` and
  `claude plugin update bb@MARKETPLACE -s SCOPE -y`. It calls the CLI instead of writing
  into the cache and rewriting `installed_plugins.json`, which would be a hook
  reimplementing the installer that owns those files.
- **The stamp, `update-stamp.json`, holds the claimed day and the last outcome.** Its fields
  are `date`, `outcome` and `reason`, and it sits under `CLAUDE_PLUGIN_DATA`, falling back to
  `~/.claude/plugins/data/bb-MARKETPLACE`, because the install path carries the version and
  is replaced on every update. Nothing reads it back into a session: it is there for whoever
  is diagnosing a quiet install, which is why a finished run records `ran` and not
  `installed`: without a version compare the worker knows both commands exited 0 and nothing
  more. The session start pays one file read: no network, no
  install, and no wait. **The day is claimed with an exclusive file create**, so
  two sessions starting at the same moment leave only the first one spawning a worker, and a
  run that fails records the reason and leaves tomorrow as the retry.
- **The guard on a clone that is a working tree.** `claude plugin update` installs what
  the marketplace clone holds in its working tree, not what the default branch holds, so
  the worker installs only when the clone sits on the remote default branch with a clean
  tree. Any other state writes the branch name or the dirt into `reason` and installs
  nothing. Checking the branch out is never an option, because the clone is someone's
  checkout.
- **Never a downgrade, and no compare of bb's own.** `claude plugin update` is forward only
  and does the comparison itself, on the `version` in
  `plugins/bb/.claude-plugin/plugin.json`, so the worker runs it on the day it owns instead
  of fetching that file first. The bump is still the release: a commit that lands on `main`
  without one reaches nobody, and with a daily check and no opt out, keeping `main` green is
  the gate this leans on.

### Changed

- **`hooks/sync_instructions.py` carries the update on every path it has.**
  `spawn_update()` claims the day through `check_version.py` and spawns the worker; `emit()`
  is now the single print, so the paths that do speak merge into one JSON document. The
  child gets the null device on all three streams, plus
  `DETACHED_PROCESS | CREATE_NO_WINDOW` on Windows and `start_new_session` elsewhere: the
  hook's stdout is the payload the runner parses, and a child that inherits it corrupts
  the session start.
- **The update sits outside the instructions opt out.** `custom_instructions: false`
  governs `~/.claude/BUILDER-BUNDLE.md` and the `CLAUDE.md` import, which is all it ever
  governed; the version bb runs is not an instruction. Every failure in the new path stays
  silent, which is the hook's existing contract: exit 0 and print nothing.

## 2.17.0 (2026-08-20)

**One skill, one document.** `/bb:discover` used to seed `## Problem` / `## Hypothesis` /
`## Fit` / `## Cuts` inside `spec.md`, and `/bb:brisar` used to write a brief, a handoff
and a design file beside it. Three skills wrote into the same folder with overlapping
claims on the same sections, so a later run could not tell whose sentence it was reading
or whether the spec's copy of a framing was still the framing.

Each skill now owns exactly one document, and `spec.md` has exactly one writer.
`/bb:discover` writes `discovery.md`, `/bb:brisar` writes `design.md` plus a `prototype/`
folder, `/bb:spec` writes `spec.md`, and the build side reads the spec. The two records
are read **by path and never copied**: when the spec needs a fact one of them carries, it
cites the document and the section. A quoted section is a second copy that goes stale the
next time its own skill runs.

The correction runs one way. Where a record and the spec disagree the spec wins, and
`/bb:spec` still does not edit the record: the record's own writer registers the reversal
on its next round, so the history stays readable.

### Changed

- **`references/spec-state.md`** is the contract for the new layout: `discovery.md`,
  `spec.md`, `design.md`, `prototype/`. Each document carries its own frontmatter, and
  `discovery.md` gets a `phase` / `verdict` block of its own.
- **`/bb:brisar`**'s Deliver phase drops `handoff.md` and invokes `/bb:spec` at its gate,
  so the design work reaches the contract instead of a document nobody reads next.
- **`/bb:spec`** reads the two records as upstream and cites them.
- **`/bb:review`**'s contract front and `fronts.md` follow the spec to its single writer.

### Breaking

A `.bb/<slug>/` written by an earlier version carries `brief-design.md` and a seeded
`spec.md`. Nothing migrates it. Move the framing sections into `discovery.md` and rename
`brief-design.md` to `design.md` before running the new skills against that slug.

## 2.16.1 (2026-08-20)

**The dispatch carries its own opt-in, and the fallback chain is stated once.** A run read
2.16.0's "the fallback for a session that cannot run it" as covering a session carrying a
standing rule against workflows, and built the whole spec in the main context. The fix says
opposite in the place the run reads: invoking `/bb:implement` or `/bb:delegate` is the
request for the workflow, and that request is the opt-in.

Saying it three times is what the first attempt got wrong. The count of fallbacks landed in
five sentences across three files, in two spellings that contradicted each other, and one
of them read a refusal of `scriptPath` as a reason to build in the main context, when that
refusal still has an inline `script` dispatch after it. The chain is now a numbered list in
`references/build-tasks-workflow.md` and nowhere else; the skills point at it by name.

### Changed

- **`references/build-tasks-workflow.md`**: the fallback chain is three ordered steps, with
  step 2 marked as still a dispatch. Two stops that are not steps of it are named: a denied
  permission dialog, which is reported and asked about, and a stage zero that cannot run
  the project's checks, which is a blocker naming the command it could not execute.
- **`/bb:implement` and `/bb:delegate`** carry no count of their own, and the opt-in covers
  the build it was invoked for. Both name the `description` triggers alongside the slash
  command, so a run that started from "build it" is covered too.
- The one line a fallback owes now names which step the run landed on.

## 2.16.0 (2026-08-19)

**The build has one path.** 2.7.0 gave `/bb:implement` and `/bb:delegate` a second
build path and made it a question asked once per run. The question is gone: the build
is one agent per task, dispatched as a workflow, and the in-context build survives only
as the fallback for a session that cannot run it.

The mode question cost more than it bought. Both answers had to stay documented and
both had to stay correct, so every change to the build loop was written twice, and the
user was asked to pick between an argument they already agreed with (a spec of eight
tasks built in one context hits compaction mid-build) and the path that argument
rejects. What the answer never was is a preference: it was the session's capabilities,
which the skill can read for itself.

### New

- **`plugins/bb/workflows/build-tasks.js`**, the script the run dispatches, fixed and
  versioned instead of authored per run. `references/build-tasks-workflow.md` now
  documents it, and **the script is the definition**: the task agent's contract is the
  prompt string inside the file, not a paraphrase kept next to it. This reverses
  2.7.0's `build-slices-workflow.md`, which was the contract a generated script had to
  meet, re-derived by whoever ran the build.
- **`.github/scripts/validate-workflow-script.ts`**, the guard that replaces most of
  the old pre-invoke checklist. It blanks comment, string, template and regex bodies
  first, so every check reads code and not text, then asks: the script parses;
  `export const meta` is present, a pure literal (no interpolation, no spread, and no
  bare word other than `true`, `false`, `null`, `undefined`) and carries a `name` and a
  `description`; `meta.phases`, when declared, has one entry per `phase()` call and the
  titles match one for one, since the title is what pairs an entry to a call; there is
  exactly one `parallel()` and it precedes the task loop; and no spelling of
  `Date.now()`, `new Date()` or `Math.random()` is reachable, optional chaining and
  `Date[...]` included. It runs inside `package.json`'s `validate`, which is what lefthook's
  pre-commit job runs, and as its own step in `validate.yml`.
- **`.github/scripts/lib/validate-common.ts`**, the tree walk, the argv resolution and
  the report tail both validators had a copy of. Two argv bugs died with the
  duplication: a mixed `dir file.js` call inferred its branch from the extension and ran
  `readdir` on a file, and a path the validator does not read was dropped silently,
  printing the same `0 errors` a clean run prints.

### Changed

- **`/bb:implement`** (2.5.0) keeps its 8 steps, and step 3 no longer asks. It builds
  `args` by reading the spec, confirms the three items that are genuinely per-run,
  proves the script with one `Bash` call, and invokes `Workflow` with `scriptPath`. The
  fallback chain lives in `build-tasks-workflow.md` and step 3 points at it instead of
  restating it; what the step keeps is the rule that the downgrade **names its reason in
  one line**, so it doesn't read as a preference. With every task already ticked there
  is nothing to dispatch: the step says so and goes to step 8, and the script returns
  the empty report before stage zero for a caller that invoked anyway.
- **`/bb:delegate`** (2.6.0) lost 2.7.0's step 3 entirely, and the rest renumbered.
  Nothing about how to build is asked at either end of the chain, and the report no
  longer names a mode; a run that fell back to this context says so instead. A blocked
  run now records **why**: the blocker goes into the spec's own `## Open` with the
  status flip, which is the line bare `/bb:delegate` reads back when it skips that spec,
  and the skip names where the blocker sends it instead of pointing everything at
  `/bb:spec`.
- **A stage-zero stop names every blocker it found.** Both agents have already
  returned when the verdicts are read, so a reuse note pointing at code that is gone no
  longer hides a check the run cannot execute, or a tree that was already red. The old
  `if / else if` reported the first and dropped the rest, which cost a whole round trip
  to discover the second.
- **The task loop has a fourth exit.** A task that returns `green` with a missing
  `verify` result, or with `failed`, stops the build instead of landing in `built`:
  `verify:` is what makes a task done, so green over an absent proof is a task the
  caller and ship would both read as proven.
- **oxfmt formats `js`** alongside `json` and `md` in the lefthook glob. CI already
  formatted the file through `oxfmt --check .`; the hook did not.

### Removed

- **`references/build-mode.md`**: with the question deleted there is no reader left.
  Its argument for why the build runs outside the main context moved into
  `build-tasks-workflow.md`, which is where the build now lives.

## 2.15.0 (2026-08-19)

**bb's context is a file you own, and having it is a choice.** The frame used to arrive
as something a hook printed into every session, which nobody could read, edit or refuse.
It is now `~/.claude/BUILDER-BUNDLE.md`, imported from `~/.claude/CLAUDE.md`, written by
`/bb:profile` with the profile already in it.

### Added

- **`~/.claude/BUILDER-BUNDLE.md`**, written by `hooks/sync_instructions.py`: the
  operating frame plus the four profile sentences, under a header naming the version that
  wrote it and how to make it stop. `~/.claude/CLAUDE.md` gets the `@BUILDER-BUNDLE.md`
  import, three lines fenced by `<!-- bb:start -->` and `<!-- bb:end -->`. Everything
  outside those markers is the person's, and is never rewritten, line endings included.
- **`custom_instructions`**, a top level field beside `profile`. `false` and both go away:
  the file is deleted and the block leaves `CLAUDE.md`, because an opt out that leaves a
  file behind is not one. Absent, or holding anything other than `false`, reads as `true`.
  `/bb:profile` asks it as its own two option question, apart from the four about the
  person. The contract is in `references/bb-config.md`.

### Changed

- **The SessionStart hook stopped being the injector.** `hooks/sync_instructions.py`
  replaces `inject_operating_context.py`, and what it does on a session is keep the file
  in step with the installed plugin: the frame lives inside the versioned install path, so
  without this an update would leave the previous version's text in `~/.claude` for good.
  It writes only when the rendered text differs from what is on disk.
- **Nothing is written before it is asked for.** With no config there are no files, so
  installing the plugin writes nothing into anyone's `~/.claude`. Until the first
  `/bb:profile`, the hook still carries the frame in the session itself, with one line
  saying where it will live once it is asked for. What this shape cannot do is clean up at
  uninstall time, which is why the file's own header says what wrote it.

### Fixed

- **The hook is invoked as `python3`.** `hooks/hooks.json` said `python`, which is absent
  on a machine that only ships `python3`. Because the hook must never block a session, it
  failed the only way it can: silently, with no frame arriving at all.

## 2.14.0 (2026-08-19)

**The profile is asked once, globally, and the journey lives in the brief.** Calibration
used to be Phase 0 of `/bb:brisar`: every design journey opened by asking the same person
the same four things, and the answer died with the project. It is now `/bb:profile`, asked
once, written to `~/.claude/bb.config.json` and carried into every session by the
`SessionStart` hook. With the profile out of brisar, the last reason for a session file
went with it, and `.brisar/` is gone: the brief carries the journey.

### Added

- **`/bb:profile`**: a checklist of four habits the person either has or does not,
  `reads_code`, `uses_terminal`, `technical_instructions` and `technical_vocabulary`. All
  four point the same way, so checked always means say less about it and nothing checked
  is the most careful profile there is. It writes `~/.claude/bb.config.json`, shows the profile on disk and
  recalibrates it. It is the only writer of that file. The contract, the JSON shape and
  what each flag changes are in `references/bb-config.md`.
- **The hook always injects.** `inject_operating_context.py` composes the frame with the
  profile block when the file exists, and with an invitation naming `/bb:profile` when it
  does not, so a session is never silently uncalibrated. A missing flag reads `false`, and
  a malformed file reads as no profile. (2.15.0 replaced that script with
  `hooks/sync_instructions.py`, which writes the file instead of printing into a session.)
- **An old persona is derived, not re-asked.** A project brisar ran before the profile
  carries `profile.persona_id` in its `.brisar/session.yaml`. When there is no profile, the
  four flags are derived from it once and pre-fill the `/bb:profile` checklist, which the
  person confirms. The old file is read, never written.

### Changed

- **brisar reads the profile instead of asking for it.** Each phase that changed its voice
  by persona now reads the flag it actually needs: the intake reads `reads_code` and
  `technical_instructions`, the scaffold reads `uses_terminal`, the handoff reads both of
  those, and the vocabulary bans key on `technical_vocabulary`. Tooling stays where it
  was, in the preflight, and the output path stays a project decision.
- **The brief carries the journey.** `brief-design.md` opens with `status`, `phase`,
  `round`, `slug` and `created`, and the resume reads that block instead of a state file.
  Phase 1 opens the brief, and every phase after it updates it where it hands off. The
  Develop and Deliver artifacts, `develop-notes.md`, `design-review.md`,
  `accessibility-checklist.md` and `handoff.md`, each summarize themselves in their own
  frontmatter, and the surfaces list lives in `design.md`'s. `spec-state.md` states the
  shape: no member of `.bb/<slug>/` is a state file.

### Removed

- **`.brisar/` entirely**, with `session.yaml` and `config.yaml`. Everything durable about
  a journey lands in `.bb/<slug>/`, beside the spec it serves.
- **`phase-0-calibration.md`** and the four personas it asked between, and
  **`references/persistence.md`**, the page that described the state file.

## 2.13.0 (2026-08-18)

**One language: the bundle writes English.** Since `vocabulario-pt` the plugin
carried two, English instruction bodies over a Portuguese layer for everything the
user sees. That layer existed to guarantee the user is answered in their language,
which Claude already does by reading the user, so what the mandate actually bought
was a second vocabulary to maintain, a reference to police it, and a bilingual
document every time a gate question sat inside an English step. The layer is gone,
and every line that ordered an output language was deleted instead of reversed.

### Changed

- **The fixed sections of a spec are English again**: `## Decisions`, `## Behavior`,
  `## Tasks`, `## Out of scope`, `## Open`, with `dep:` and `verify:` as the task
  fields. `lint_spec.py` still resolves the Portuguese spelling of every section and
  of both fields, so a spec written before this still builds; `W003` now names the
  English one to write instead.
- **Every sentence the user reads is English**: the 15 skill descriptions, the 2 agent
  descriptions, the gate questions, the option labels and the report templates, plus
  the `README.md` (all lowercase kept) and both manifests.
- **The record was translated with the code.** The 12 CHANGELOG entries and the 8
  landed specs in `.bb/` are English now. What an entry quotes from the version it
  describes stays as written: an old section name, a deleted filename, an old option
  label, a trigger phrase the user types.
- **A style rule names no language.** `doc-style.md` scoped itself to "every English
  sentence" and carried a spelling rule for one language, which is not what the page
  does: its rules are about how a sentence is built, so they hold in whatever language
  the reader arrived in. The spelling rule is gone, the date format and the pointer to
  a document's subsections became the outcome they buy instead of a literal wording,
  and so did the serial comma. `.claude/CLAUDE.md`, `hooks/operating-context.md`,
  `write-readme/SKILL.md` and the discovery table stopped qualifying the prose they
  govern. The compat rule for the section names points at the older spelling and the
  current one instead of at two languages, in `spec-state.md`, `spec-format.md` and in
  `lint_spec.py` (`RENAMED_SECTIONS`, and the `W003` message with it). The scaffold
  templates carry `lang="<locale>"`, a placeholder like the `<slug>` next to it, in
  place of a locale nobody chose.
- **A figure of speech has to name a mechanism the code has.** `spine` for the fixed
  sections and `ruler` for a style page named nothing, so they became what they are,
  and `doc-style.md` states the test. `safety valve`, `gate`, `front` and `trilha`
  stay: each names a real mechanism.

### Removed

- **`plugins/bb/references/vocabulario.md`**, and with it the hybrid language policy
  in `.claude/CLAUDE.md` and `hooks/operating-context.md`. The one rule that survives
  it, call each thing by the name the code gives it, lives in `doc-style.md`, and its
  four readers point there.

## 2.12.1 (2026-08-18)

**The style rules became self-sufficient.** `doc-style.md` pointed at the source on
the web as the thing that settles what the page does not, which puts a read in the
cloud in the middle of a local write. The page now carries every rule: whoever
writes reads one file in the repo and nothing else.

### Changed

- **The citation of the source is gone**, from the title, the precedence and the
  framing. It is no longer "Google's guide as the way bb writes", it is bb's style,
  with the rules written out. Precedence came down to two steps, the skill's
  contract first and the page second, and what neither settles goes to the closest
  rule right there.
- **The two divergences became rules of their own.** The dash has its own section
  now, instead of existing as a difference from another guide. The figure of speech
  became a voice bullet and got the test it was missing: it holds when it names a
  mechanism, like the safety valve that fires. Where the literal sentence is already
  short, write the literal one.

### New

- **A colon does not work inside frontmatter.** The dash section records that a `: `
  in an unquoted YAML value reads as a nested mapping and fails
  `validate-frontmatter.ts`. There a dash becomes a period, parentheses or a comma.
  This is the rule that was missing in writing when 2.12.0 broke CI in 10 SKILL.md
  files.

## 2.12.0 (2026-08-18)

**bb's English prose got style rules, and the dash is gone.** The documents bb
generates outward and the instruction agents read had no standard at all:
`## How It Works` sat next to `## Style contract`, and the dash showed up 1737 times
in 84 files, even with `/bb:write-readme` banning its own since the first version.
Now [Google's documentation guide](https://developers.google.com/style) is the rule,
distilled into a reference whoever writes reads before writing.

### New

- **`plugins/bb/references/doc-style.md`**, plugin level rather than skill scoped,
  because it governs the prose of every skill and of the repo. It covers tone and
  voice, headings, text formatting, lists and tables, links, numbers, dates and
  punctuation, all in positive form: no recommended/not recommended pair, because
  writing the wrong one next to the right one primes the wrong one.
- **Two divergences, recorded in the opening** so nobody reads them as oversights.
  Never a dash, which is stronger than Google (it allows the dash without spaces).
  And the figurative voice stays: Google avoids metaphor because it travels badly
  through translation, but here the metaphor is what makes the instruction stick to
  the agent reading the `SKILL.md`.
- **Precedence written down**: the house rule first, the guide second, which is the
  hierarchy Google itself publishes. Where `/bb:write-readme` already has a contract
  (all lowercase, four blocks, one badge per verifiable fact), the contract wins,
  and its `SKILL.md` points at the reference instead of repeating the rule.

### Changed

- **The dash left 87 files.** Every removal was a judgment per sentence, not `sed`:
  where it went, a comma, a colon or a period went in, or the sentence was
  rewritten. Where a pair of dashes was an aside, it became parentheses.
- **The headings in declared title case outside `ds/` became sentence case**, with
  proper nouns and identifiers keeping their case.
- **The rules reach any session**: `hooks/operating-context.md` points at the
  reference alongside `vocabulario.md`, and so do `.claude/CLAUDE.md`,
  `write-readme/SKILL.md` and `review-setup/references/guide-template.md`.
- **The dash rule crosses both languages**, because it is punctuation rather than
  vocabulary: the 22 dashes that lived in a `description:` are Portuguese lines and
  fell with the rest. The remaining Portuguese stays governed by `vocabulario.md`.

### Unchanged

- **`references/ds/` stays untouched.** It is Inspira's brand package, brand content
  with a voice of its own: 383 dashes and 70 title-case headings that stay where
  they are.
- **The older entries in this CHANGELOG and the 7 specs in `.bb/`.** They are a
  landed record; rewriting changes what was already published.
- **The dash that is a functional token.** The 5 occurrences of `depende: —` a task
  line carries when nothing blocks it stay: there the character is a value the
  format reserves, and removing it would be a change in behavior. An en dash in a
  numeric range (`3–5 bullets`) stays for the same reason.
- **No CI check and no script.** The enforcement is the reference being read: a dash
  detector over mixed Portuguese and English prose flags functional tokens and
  quotations, and the false positive costs more than the drift.

## 2.11.0 (2026-08-18)

**The skills' `description:` fields got leaner.** Every `description:` in the bundle
enters the context of every session: it is the text Claude reads to decide which
skill to call, and it is paid for even when no skill is used. Ten of them had turned
into a summary of the SKILL.md: `/bb:review` listed the seven fronts, the verdict
rubric and the surface mode; `/bb:brisar` narrated the four phases. None of that
helps routing, because the skill explains all of it once loaded.

### Changed

- **~2,000 characters less in every session's preamble.** The descriptions added up
  to 11,431 characters; they now add up to 9,460. What left was execution detail
  (which agents it dispatches, in what order, under which rubric); what stayed is
  what decides routing: what the skill does in one sentence, the user's trigger
  phrases, and the "don't use it for … (use /bb:other)".
- **Skills touched**: `review` (1780 to 1087), `brisar` (1203 to 779), `discover`,
  `spec`, `legal-lens`, `maintain-repo`, `review-setup`, `think`, `challenge` and
  `write-readme`. The other five already fit the budget and stayed as they were.

## 2.10.0 (2026-08-18)

**Reviewing got cheap, and `/bb:ship` stopped reviewing.** A routine `/bb:review`
fired ten agents on Opus: the two fan-out agents declared no `model:`, so they
inherited the session's model, and the depth table escalated to the most expensive
tier on its own as soon as the diff grew. Reviewing cost more than the change under
review. On the other side, `ship` ran the whole engine before landing, without
asking, so the most expensive pass in the bundle happened every time someone wanted
to push a branch.

### Changed

- **Both agents declare `model: sonnet`.** Without the declaration an agent inherits
  the session's model, which is Opus. Deep can still ask for Opus, but it is a choice
  now, not a silent default.
- **Depth became an axis you decide**, not a function of the diff's size.
  **Standard**: three correctness angles, one agent per front, no sweep, the whole
  fan-out on Sonnet, which is what runs on any diff, large or small. **Deep**: only
  on request (`/bb:review deep`, "review it deeply", or the option in the fronts
  question), with the whole angle set, the closing sweep, a larger cap and the agents
  on Opus.
- **Verify got a cap and changed its dispatch unit.** It used to send one agent per
  location, and locations come from the raw candidates, so 25 candidates in 20
  locations funded 20 agents to deliver a report that keeps 10. Now it is **at most 4
  agents** (6 on deep), dispatched **per file** instead of per location: one agent
  opens `src/a.ts` once and judges the five candidates in it. Above the cap the files
  go in batches, correctness first; no candidate goes unjudged.
- **`bb-finder` and `bb-verifier` became `bb-review-finder` and
  `bb-review-verifier`.** The prefix says which pipeline they belong to and clears
  the risk of an agent being picked in place of `/bb:review`, which is the real entry
  point.
- **The accessibility front stopped firing by extension.** A `.tsx` that only touched
  a handler, a hook, a type or an import is not a UI change, so availability now
  reads the content of the hunks (markup, an attribute that decides semantics, focus
  or contrast CSS) and the front is simply not offered when there is nothing to read.
- **`/bb:ship` lands; reviewing is a question afterward.** Ship does only the
  mechanical half: it greens the **project's checks** (lint, format, typecheck,
  tests, whatever CI runs), commits, and lands through the chosen destination. After
  landing, a two-way gate: **"Review now"** (invokes `/bb:review`, which asks about
  the fronts as always) or **"Stop here"**.
- **"Local gate" left the vocabulary.** The word already meant the handoff gate, the
  brisar gate and the LexFlow gate; lint and tests are now called the **project's
  checks** across the whole Construir trilha.
- **`review-checklist.md` and `quality-checklist.md` changed homes**, from
  `references/` at the plugin root to `skills/review/references/`. They were shared
  because ship reviewed; with ship out, the criteria belong to whoever uses them.
  **Ship stopped reading the whole engine**, including `act-apply-fixes.md`, whose
  useful half for ship (one change at a time, untested code left trivial or flagged)
  is now two lines in its own step 2. Reading 55 lines of finding ordering to fix a
  red lint cost more than it saved.

## 2.9.0 (2026-08-15)

**One word per thing, in Portuguese.** The item of `## Tarefas` is a **tarefa**, the
top-level artifact is the **spec**, the spec's fixed sections became Portuguese and
the folder on disk lost a level. Along with it comes the rule that prevents the next
coinage: `references/vocabulario.md`.

The symptom was the plugin writing `slice` 125 times and the session answering
"fatia", a word that exists neither in the code nor in the conversation, with its
gender shifting inside one session. When the name is the concept, changing the name
kills the leak at the source. When it is ordinary English in an English document,
like `load-bearing`, `fan-out` or `seam`, the document stays as it is and the table
says what to write when the sentence is Portuguese. Two causes, two remedies.

### New

- **`references/vocabulario.md`**, carrying the principle (call each thing by the
  name it has in the code or in the repo), the `chave`→`escreva` table and the
  capitalization: Portuguese in sentence case, proper nouns and identifiers with
  their exact case. Written as a positive instruction: the column is "escreva", and
  the English term enters only as a search key. The pointer lives in
  `hooks/operating-context.md`, which is injected at the start of the session **and
  after every compaction**, so it holds for every skill and for a plain chat;
  `spec/references/spec-format.md` gets a line of its own, because the spec is the
  text the builder repeats afterward.
- **`W003` in `lint_spec.py`**, so an English section stays valid and gains a warning
  with the translation next to it. A spec written before the rename, in any repo,
  still builds.

### Changed

- **`slice` to tarefa (task in English).** They are cognates, so the concept has one
  name and no third word enters. 12 files, including `lint_spec.py`'s `W002` message;
  `references/build-slices-workflow.md` became `build-tasks-workflow.md`.
- **`brief` to spec** at the top level, in both languages: the file is `spec.md`, the
  command is `/bb:spec`, and `references/task-state.md` became `spec-state.md`.
  Inside `skills/brisar/**` the word "brief" stays: there it is `brief-design.md`,
  another artifact, with a file and a name of its own. The exception to the exception
  is where brisar's text points at `spec.md`.
- **The folder loses a level: `.bb/<slug>/`.** `.bb/` held nothing but `tasks/`, and
  the intermediate level only repeated the word being retired. The scan glob became
  `.bb/*/spec.md`, and `validate.yml` with it, while `.bb/tasks/*/spec.md` stays in
  the scan for a spec that lives in another repo. The folder's slug is the key, so
  the same spec in both places counts once. The 7 specs in this repo already
  migrated.
- **The spec's fixed sections in Portuguese:** `## Decisões`, `## Comportamento`,
  `## Tarefas`, `## Fora de escopo`, `## Em aberto`, plus `## Problema`,
  `## Hipótese`, `## Encaixe` and `## Cortes`, seeded by `/bb:discover`, and
  `## Jurídico`, from `/bb:legal-lens`. `dep:` became `depende:`. The readers take
  both names, and the EN/PT pairing lives in one place, `references/spec-state.md`;
  the others cite that file instead of repeating the list. The frontmatter stays
  English: `status`, `created` and `slug` are data keys, validated by `E001` and
  written by `/bb:delegate`.
- **The `description:` of `bb-finder` and `bb-verifier`** rewritten from the table:
  "só leitura", "despacha em paralelo", "veredito", "ângulo/lente", "formato do
  achado". The skills' trigger phrases stay intact: "landa essa branch", "esverdeia a
  PR" and "shapeia essa ideia" are how the user speaks and are what routes.

### Unchanged

- The English prose of the reference documents and the SKILL.md files. An English
  document writing "load-bearing decision" is ordinary English; swapping it for
  "decisão estruturante" mid-sentence produces broken text.
- The capitalization of the Portuguese text was already right: the sweep found two
  lines in Title Case outside the design system, and both defend themselves. What was
  missing was the written rule, not a correction pass.

## 2.8.0 (2026-08-11)

**The unattended path left the plugin.** `BB_UNATTENDED` and the Cloud Routines
guide no longer exist: bb now has one way to run, the supervised one.

The path was never switched on, no routine ever ran a `/bb:delegate`, but it
charged a toll in almost every skill of the Construir trilha. The whole debate
about where the blocker appears (the PR description or the brief's `## open`),
`ship`'s fixed destination, build-mode's "unattended is always workflow" rule, the
retry cap on the slices, the `claude/<slug>` line repeated in three skills and the
four "under `BB_UNATTENDED` there is no question" lines scattered through `review`
existed only because of it. A branch nobody walks is a branch nobody fixes: step 4
of `/bb:implement` already carried a retry cap that contradicted the gate right
above it.

### Removed

- **`hooks/unattended-context.md`** and `inject_operating_context.py`'s
  `is_unattended()`: the hook injects one frame, the same one in every session.
- **`references/routines.md`** and **`references/scripts/scaffold_routine.py`**:
  the Cloud Routine guide and the scaffold of the routine prompt.
- **`skills/maintain-repo/references/routines-setup.md`** and the skill's routine
  setup section: triage is still decision support, now only as a supervised run.
- The Cloud Routine line in `hooks/scheduling-decision.md`, and with it the
  `Survives laptop closed?` column, which only separated routine from everything
  else.
- The `## Unattended` section of `references/build-mode.md` and the gate bullet of
  `references/handoff-gate.md`.
- The "run without supervision" section of the README.

### Changed

- **`/bb:delegate`** (2.4.0), **`/bb:implement`** (2.3.0) and **`/bb:ship`**
  (2.3.0) lost the double branches: one destination, one branch question, one
  behavior per step. `references/land-pr.md` loses the cap on comment rounds and
  the AFK watch, because the PR loop lives and dies with the session, and to go
  past it there are Channels or a scheduled task on the Desktop.
- **Never-merge still holds, anchored in what is left.** The guarantee used to be
  capability scoping in the routine; now it is what was always true at the desk
  too: the skills have no merge step and the protected branch is the server-side
  backstop.
- **Stage zero is still justified.** The fact holding it up was not the unattended
  path, it was the runtime: a slice agent runs under `claude -p` and the Agent SDK,
  where there is nobody to ask, so a command outside the allowlist fails instead of
  pausing. That is now said in `references/build-slices-workflow.md` without going
  through the routine.
- **`/bb:review`** (2.4.0) dedupes against an earlier review comment. On a PR that
  already carries one, each point appears once: the still-open ones as a status
  line, the new ones in full, the resolved ones as a count
  (`references/act-comment-findings.md` §3, which `mode-external-pr.md` now points
  at too).

## 2.7.0 (2026-08-06)

`/bb:implement` and `/bb:delegate` gain a **second build path**: dispatching a
dynamic workflow with one agent per slice, instead of building the whole brief in
the main context. The old path stays exactly as it was, and the choice is the
user's, once per run.

The problem was not speed. An eight-slice brief built in a single context hits
compaction mid-build, and that is where the loop degrades: the `## behavior` falls
out of context and the build starts drifting from the `## decisions`. One agent per
slice starts on a clean budget carrying only the brief and its own piece; what gets
lost of the tacit context is paid for by a conventions note that crosses the
stages, lossy on purpose instead of lossy by accident.

### New

- **`references/build-mode.md`**: the choice between workflow and context. When it
  is asked (once, at the start of every supervised run, with no size threshold),
  the question in PT-BR, the unattended rule (always workflow, no question) and the
  fallback for when `Workflow` does not exist in the session: `disableWorkflows`,
  org policy or an old client. Without it, both paths build in context **and say
  why**, because a silent downgrade reads as a preference.
- **`references/build-slices-workflow.md`**: the contract the generated script has
  to meet. The slices run in a `for` with `await`, not in `pipeline()`: they share
  one working tree, and `dep:` exists precisely to say that 2 leans on what 1
  created. `parallel()` appears once, in **stage zero**, which is read-only: one
  agent per reuse note, plus one that resolves the gate's commands **and runs all
  of them once**. Running is the point: it proves the permission and establishes
  the green baseline, so a tree that is already red becomes a blocker before slice
  1 instead of a false-red slice halfway through.

### Changed

- **`/bb:implement`** (2.2.0) picks the mode inside step 3, and step 7's safety
  valve now also catches the blocker that comes back from inside the run, from
  stage zero or from a slice agent. The tree stays as the run left it, for the
  diagnosis.
- **`/bb:delegate`** (2.3.0) chooses once and passes the decision along, so
  implement's loop does not ask again. A workflow stopped halfway lands where the
  valve already landed: `status: blocked`, blocker named, no landing. What came
  back green is already committed and ticked.
- **`references/routines.md`** lost the "single-agent only until you've measured
  cost" rule. It existed because fan-out had no defined shape; now it has one, and
  it is in a run with nobody awake that mid-build compaction hurts most.
  Provisioning gained the **allowlist of gate commands**: a command outside it does
  not pause in a routine, it fails.

The commit is the checkpoint: each agent commits only the files it touched, with
its slice's `- [x]` in the same commit. The workflow's resume works only in the
same session and re-runs everything that started after the first unfinished agent;
the commits survive anything, so re-running a half-built brief picks up from the
checkboxes, not from the run.

## 2.6.0 (2026-08-05)

`/bb:brisar` now covers the **whole double diamond**. It used to start at the
scaffold: the builder arrived with an idea and left with a screen, with no step
between the two beyond their own repertoire. The first diamond, researching the
space before designing inside it, existed in no skill of the bundle.

Nothing was removed and no existing phase changed its contract. Phases 0 to 3
(calibration, intake, maturity gate, scaffold) stay as they were.

### New: the first diamond

- **`references/phase-research.md`**: research before pixel, in parallel
  subagents. **The floor, which runs in any mode:** a market bench (Mobbin), the
  design system **read from the source** (not from memory, not from a frozen copy),
  and an explicit answer to "does this need a new component?".
  **Discretionary, and declared:** behavioral biases with provenance (a primary
  source or `[não verificado]`), heuristics, mental models, and "what the product
  already has to show" (assets in the repo, data that actually exists, live copy in
  the i18n, locales). The mode (`pocket`/`full`) is judged, not asked, and whatever
  was skipped is said out loud. A silent cut reads as full coverage.
- **`references/brief.md`**: the design brief as a **living contract** in
  `.bb/tasks/<slug>/brief-design.md`, recorded in `gate.design_brief`. Updated
  every round without being asked, and at the end it becomes a delta for the spec.
  It brings the **mandatory reconciliation** against `/bb:discover`'s framing
  (_confirms · contradicts · does not reach_) and the **read in chat** as part of
  the delivery, not a courtesy.
- **`references/phase-diverge.md`**: directions **on equal footing**. Each one with
  five mandatory parts (the bet · the composition · the copy it expects · a
  rationale anchored in the research · risk and cost), after declaring the base
  common to all of them. Recommending is allowed; describing one in detail and the
  others in a paragraph is not, and the equal-treatment check **blocks the gate**.
- **`references/phase-medium.md`**: the medium became a **question**: code, Claude
  design, Figma, Paper or Pencil, offering only what the preflight detects and
  **naming** what is missing. The brief serves all five; only the build changes. A
  canvas medium skips the scaffold, and canvas-first-code-later is a normal path,
  not a restart.

### Changed: the second diamond became medium-aware, and the review senior

- **Develop** reads `medium.chosen` and builds in the chosen medium. It now records
  a **precise locator** per surface × variant (the file, or the file plus the page
  plus the boards) and the deliberate **deviations**. Without those, Deliver cannot
  open or judge what was made.
- **Deliver** gained what it was missing:
  - it **reads the artifact from any medium** (files, a preview, the Paper/Figma/
    Pencil MCP). The input used to be literally "HTML/React in `src/`": whoever
    designed on a canvas had nothing it could open;
  - **the unit of review is surface × variant**, not surface. It is in the deltas
    between variants that the contract gets violated;
  - **seven lenses** instead of four. The three new ones: **copy read word by
    word** (a label naming a process that does not exist, a claim the source does
    not support, a Portuguese error in the hero), **contrast computed as a number**
    against the WCAG minimum, and the **triangulation**;
  - **triangulation of problem × research × what was built.** The
    `gate.design_brief` **adds to** the `gate.discover_brief`, never replaces it.
    Three questions: does what was built honor the research? does the research
    honor the problem? where they disagree, who is wrong? The answer can be **the
    framing**;
  - **the `divergência` severity**: the build is faithful and the review disagrees
    with a decision of the brief or of the spec. It never blocks; it opens a
    decision, and it demands the argument (without one it is a preference, and a
    preference does not enter a review);
  - **a delta for the spec** at the handoff, so the contract reaches what the
    design learned.
- **`preflight-tooling.md`** detects `paper`/`figma`/`pencil`/`mobbin`, and now
  reads **both scopes** of `mcpServers` (global and project). A server configured
  only for the current directory did not show up at the top and was reported as
  absent, which silently removed a medium the builder had.
- **Resuming**: a `brief-design.md` on disk is a signal of resumption on its own,
  with or without a session. brisar continues from where the brief stopped and
  **never re-runs the research on top of an existing brief**.

### The stance kept on purpose

Deliver's editorial stance did not change: it only flags what matters, every issue
comes with a solution, **one specific piece of praise** ("it is not cheerleading,
it is information"), non-blocking when context is missing, review and a11y in
separate files. What changed was the reach of the lenses, not the tone.

And one new rule that crosses everything: **legibility is a requirement of the
artifact.** The audience is not only designers. An internal pointer carries its
meaning at first use, and a design concept gets a 5 to 10 word gloss. Dense is
good; needing a decoder is not.

### When the tool is not there: degrade without lying

The research floor is non-negotiable, which means it needs a path for when the tool
is missing. That path used to be one sentence ("degrade and say which front"), so
the floor ran and the result got worse without anybody knowing by how much.

- **Front A without Mobbin**: an explicit ladder, and its first rung is deciding
  whether the screen is **public or behind a login**, because that defines which
  rungs exist. **Behind a login, which is most of a product** (paywall,
  expiration, upgrade modal, empty state, post-signup onboarding): the
  competitor's app **is not a source**, and the skill does not plan on getting
  into it, since brisar creates no account and does not log in. What is left:
  **public galleries via `site:`** (Land-book, SaaS Landing Page, Refero,
  Pageflows, Nicelydone, some of which index a recorded flow instead of a loose
  frame, which is the closest substitute for a logged-in screen), **the
  screenshots the builder already has** (the most signal per token, and the rung
  most often skipped out of politeness), **the product's own precedent**, and only
  then a generic search. **Public, meaning a landing page, pricing, an
  institutional site:** there the browser earns its place, with the caveat that it
  reads the _marketing_ surface and says nothing about how the platform behaves
  inside. And one obligation **tightens**: a negative finding now travels with
  **the size and the origin of the corpus**, or it does not travel. "None of the 18
  screens uses urgency" only carries weight if the 18 were not handed over by a
  ranking.
- **Front B: "it is not in the cwd" is not "it is not on the disk".** A new rung
  **before** the remote one: look for the repo in the rest of the machine (`mdfind`
  on macOS, `find` as the portable option, always excluding `node_modules`),
  searching for **the artifact and not the repo's name**, because the folder can be
  called anything. It was the silliest and the most expensive hole: brisar run from
  a neighboring folder declared the repo absent with the file right there,
  degrading three fronts for no reason. And this rung is worth **more** than the
  remote one, because it reads real source, so it recovers the component inventory
  and the "how many places use this" that the remote path does not give. With two
  caveats: confirm the hit is the right checkout (an old worktree or a vendored
  copy answers confidently and wrong), and more than one plausible hit is a
  question for the builder, not a coin toss.
- **And when `gh` is not available**, which is not an edge case: it may not be
  installed, may not be authenticated, or may be on an account with no access to
  the private repo. That path got designed instead of shrunk: search the disk
  **before** offering authentication · offer `gh auth login` (never run it alone,
  because it is authentication, and it is the builder's) · **ask the builder where
  it is**, which is the cheapest answer and the one most often skipped out of a
  self-sufficiency reflex · ask for **the repo's own rules file** instead of the
  tokens, which is better because it is authored guidance and **stays right when
  the paths change** · and only then the brand package, with the gap declared.
- **Where the paths should live, and it is not inside the skill.** Hardcoding a
  product's token path into the plugin leaves the plugin wrong on the day of the
  refactor. Two better homes, in this order: **the rules file of the product's
  repo** (the only thing capable of keeping that true) and the `ds_source` of
  `product-registry.yaml`, or a `.brisar/config.yaml`/`BRISAR_DS_PATH` for a
  per-machine override. When the search takes work, the skill **suggests
  registering it**, because the next round should not repeat the hunt.
- **Front B with the repo nowhere**: the remote rung, **reading the repo via
  `gh`** without cloning. Two calls: the **whole tree** of paths
  (`git/trees/HEAD?recursive=1`) as the map, and `contents` to read the files the
  map pointed at. It solves the common case (`gh` authenticated, repo not here) and
  covers **tokens and live copy in the i18n**. What it does **not** cover: the
  component inventory with its traps (a component's real semantics needs a source
  sweep, not two reads) and "how many places use this". **Don't use
  `gh search code`:** it has a budget of **10 requests per minute**, a subagent
  fan-out exhausts it in one round, the 403 comes back empty (exactly like "found
  nothing"), and the `path:` qualifier takes no glob, so a reasonable query
  returns zero and reads as absence. The tree stays in the normal 5,000/hour
  budget, comes complete in one call and is greppable locally; when
  `truncated: false`, **the absence of a path is conclusive**. brisar **does not
  clone on its own**, because a company's private repo on somebody's computer is
  the builder's decision.
- **The packaged fallback stopped passing itself off as a design system.**
  `references/ds/brand/` is a **brand package**: voice, principles, the meaning of
  a color, logo usage. Its `tokens.json` is a brand artifact and is **not** the
  production token vocabulary. It still serves visual intent; it stopped being
  presented as tokens read from the source, which produced classes the codebase
  does not have.
- **The mode line gained a fourth part: what the degradation invalidates.** Naming
  the tool that was missing informs nothing. "I did not read the tokens from the
  source, so the values are second-hand, the component inventory does not exist,
  and I did not verify whether this page is already in production" informs what not
  to trust.

### Not a designer: the calibration contract now holds in the new phases

Phase 0 defines a forbidden vocabulary for the `executive` profile (`scaffold`,
`embed`, `npm`, `MCP`, `repo`, `branch`, `slug`) and the four new phases of the
first diamond did not honor it, since none of them read `profile.persona_id`.

- **The phases name themselves by the result, not by the method.** "I put together
  2 or 3 different paths and you choose" instead of "diverge into directions".
  Someone who is not a designer has no reason to know what divergence is, and the
  gate was asking them to choose exactly that.
- **The medium question sells the consequence, not the tool.** Nobody without the
  repertoire chooses between Paper and Figma; they choose between "see it fast",
  "show it and get comments" and "this goes to production". `MCP` left the user's
  text.
- **The recommendation became mandatory** for the `executive` and `content`
  profiles. N paths at the same level of detail and no criterion is not
  neutrality: it is handing the hardest judgment of the flow to whoever has the
  least repertoire, and the result is usually picking the first one. It does not
  loosen the equal treatment, because the rule forbids **asymmetric description**,
  never a declared recommendation.
- **And the vocabulary contract gained a mechanical check.** The profile rule was
  aspirational: two places said "write for someone who is not a designer" and
  nothing checked. Now the self-check before presenting has **two passes with a
  target of zero**: a bare pointer (which already existed) and, when the profile is
  `executive`/`content`, the forbidden vocabulary **plus the names of the method
  itself** (`divergência`, `reconciliação`, `piso`, `pocket`/`full`), each
  occurrence **replaced** by what it means, never annotated. A rule with a check is
  followed; a rule with an adjective drifts, and that is exactly how the contract
  slipped past four phases.

### The read in chat got shorter without getting poorer

Legibility had a mechanical self-check and concision had only an adjective, so the
text had a structural bias toward inflating: glossing, expanding a pointer and
citing evidence all push it up. Three necessity tests, plus a symmetrical
self-check: each block exists to enable **one decision or one opinion**; the
finding travels with **the consequence, not with the journey**; and the
**evidence lives in the document, the chat carries the conclusion**. And **the chat
presents the delta when the reader has already read**, because "assume nobody read
it" is true for the stakeholder and false for the builder on the fourth round of a
brief they helped write. The discriminator is **the reader, not the round number**:
presenting to someone new is round 1 for that person, and the whole read comes
back.

And the tie between the two rules got resolved instead of staying implicit:
**legibility wins.** A sentence the reader cannot decode costs them the whole
point; a sentence ten words longer costs ten words. So the gloss stays and the
pointer stays expanded, always, and concision aims somewhere else: **it cuts whole
items, not the words inside them.** Concision decides **what** enters the read,
legibility decides **how** each surviving thing is written. Shortening by scraping
the gloss is the one move that fails both at once.

## 2.5.0 (2026-08-05)

### brisar's visual direction lives next to the brief

`/bb:brisar` wrote the visual direction inside the scaffolded folder
(`<slug>/design/<surface>.md`), far from the brief it serves. Now it is a member of
the task's folder: one surface becomes `.bb/tasks/<slug>/design.md`, two or more
become `.bb/tasks/<slug>/design/<surface>.md` plus an index. The project's folder
keeps the code and `design-context/` (tokens and components, which belong to the
scaffold); what left it is only the screen brief.

The folder's two members are independent: brisar without `/bb:discover` leaves a
task with design only, and a spec with no design is fine. `/bb:delegate`'s
selection scans `spec.md`, so a folder without a brief is simply not a candidate.

Whoever reads does not hardcode a path: `.brisar/config.yaml` gained `design_path`
(absolute, in the same language as the existing `ds_path`) and `surfaces[].file`
became relative to it. The choice between one file and a folder happens once, in
Phase 4, and is never re-derived downstream.

## 2.4.0 (2026-08-05)

### The spec became a document meant to be read

`/bb:spec`'s briefs were a form: six fixed sections saying the same thing three
times, a table with a 300 character paragraph inside a cell, and a whole section
recounting the conversation that produced the brief. Whoever was going to build
preferred re-reading the chat. Now the spec has **two halves**:

- **a free top**: a 1 to 3 paragraph opening and as many sections as the problem
  asks for, with the names it asks for. Architecture, when the case has any, lives
  here under a name of its own: "the seam between agent and caller" says more than
  "design".
- **a fixed set**: `decisions`, `behavior`, `tasks`, `out of scope`, `open`, in
  this order. Fixed because each one has a reader: `implement` consumes `tasks`,
  review's `contract` front walks `behavior`, the gate blocks on `open`.

One criterion separates the two halves: **the prose describes, it does not
recount.** What the thing is stays in the spec; how we got there goes into the
commit body. `## design` is gone for good, because in bb the word already means
screen design.

### The independent reviewer became a step of its own

It was a sub-bullet of a conditional step; now it is a mandatory step in every
Medium+ brief, before the gate, in fresh context and with nothing but the brief in
hand. The mandate gained the half it was missing: beyond what is missing, find
**what is redundant**, a fact repeated in three sections, prose that recounts the
conversation. The verdict shows up at the gate in one line.

### A mechanical lint, and CI running it

`lint_spec.py` (stdlib, no dependency) bars what is objective: a dead section
(`## design`, `## still open`), a table cell over 100 characters, a row with the
wrong cell count (the unescaped `|` bug), invalid frontmatter and a missing
section. No line ceiling, because size is judgment, and judgment belongs to the
reviewer. `validate.yml` runs it over every `.bb/tasks/*/spec.md`.

### A slice ready for a workflow

Every slice of `## tasks` now carries its dependency and its verification:

```
- [ ] **3. name** — what it delivers → behaviors 1,3 · dep: 2 · verifica: CI verde
```

`implement` reads `dep:` as the build order (not the order of the list) and runs the
`verifica:` before ticking the checkbox. It is the DAG that a workflow adoption
consumes without reinterpreting prose.

### `shape` left the vocabulary

A brief is a **spec**; the verb is **especificar**. In `/bb:discover` and
`/bb:brisar`, where "shaping" meant framing the problem, it became **enquadrar**.
`Finding shape` and `return shape` stay: they are a data format, another sense of
the word.

## 2.2.0 (2026-08-03)

### `/bb:review` became seven fronts you choose

`review` did too much at once: it ran the diff, the threads and CI in sequence
without asking, and what was a "project rule" stayed diluted inside the
correctness and quality lenses. Now it **detects what there is to review on this
branch and asks which fronts to run**:

| front         | what it looks for                                                                          |
| ------------- | ------------------------------------------------------------------------------------------ |
| `correctness` | bugs in the diff, across 2 to 5 named angles                                               |
| `quality`     | reuse, simplification, dead weight, efficiency, altitude, consistency                      |
| `rules`       | deviations from `CODE_REVIEW_GUIDE.md` and from the `CLAUDE.md` files that govern the diff |
| `contract`    | the brief's `## behavior` map as the acceptance contract                                   |
| `a11y`        | WCAG AA in whatever the diff touched in the UI, static, no browser                         |
| `threads`     | unresolved review comments on the PR                                                       |
| `ci`          | red checks, evidence before editing                                                        |

The question offers only the available fronts (with no open PR there is no
`threads` and no `ci`; with no brief there is no `contract`; with no UI file in the
diff there is no `a11y`), and it says the depth the diff resolved before spending
an agent.

### Parallel execution, with independent verification

The chosen fronts become a fan-out of read-only agents in a single message: they
report candidates and never edit, and the main context is the only one that writes.
Then comes the barrier: the candidates are grouped by `file:line` and each group
passes through an independent verifier that answers **CONFIRMED / PLAUSIBLE /
REFUTED**. An unverified candidate is discarded, never promoted. Every candidate
that left a finder ends up in one of four places, and the stats line closes the
account: reported, **refuted** (one line each), **without a verdict** (the
discarded one, with the location and the reason the verdict is missing) or counted
in the cap.

The size of the diff sizes the fan-out; **the content** decides which angles enter
it. A code diff runs all five. A prompt/skill/markdown diff swaps the
language-footguns angle, which has nothing to grip there, for
`instruction-integrity`: two sections that contradict each other, a pointer that
does not resolve from where it is cited, a rule in the negative that writes into
the prompt the behavior it forbids, an instruction left over from a deleted guard,
an output with no cap in a doc that caps the others, and an action offered without
a probe for its precondition. A config/manifest diff gains an angle of validity
against the format's schema. A dropped angle is named in the report with the
reason, because the reported depth is the one that ran.

The angle and verification architecture is adapted from Claude Code's
`/code-review` (Anthropic, Apache-2.0).

### A rule deviation now comes with the rule quoted

The `rules` front is the one that answers "did it follow the project's rules?".
Each finding carries **the rule's exact text** (with an ID or `path§section`) next
to **the line that breaks it**, which is what kills a hallucinated rule, because
the verifier checks the citation, not a crash. Three sources in order of
precedence: `CODE_REVIEW_GUIDE.md` (read fresh), the set of `CLAUDE.md` files that
govern the touched files (scoped by ancestor directory), and guidance comments in
the code itself. A divergence between the guide and the code becomes a separate
item pointing at `/bb:review-setup`, both a rule citing a path that no longer
exists and a **rule deviated from in 40%+ of the files it reaches**, which at that
density says more about the outdated guide than about the diff (the finding stays,
the verdict does not change, and the report offers to regenerate the rule instead
of asking for seven edits).

### The report says what passed, and you choose to fix or to comment

Two things the old plugin's generated skill did well came back. The report closes
with **what came out clean**, one line per front saying what it covered without
finding anything, and in the `rules` front a PASS/FAIL/SKIP checklist rule by rule,
with the SKIPs collapsed into one line. A silent rule now reads as checked, not as
forgotten.

And in the curation, fixing is not the only outcome: item by item you choose
between **fixing** and **commenting on the PR**, and you can mix (fix 1 to 3,
comment 4 to 6). The comment goes out anchored to the diff's line, with the rule's
citation or the WCAG criterion alongside, and only after you have seen the exact
body and approved it, because a PR comment faces outward. A finding whose location
is outside the diff (a bug on an unchanged line of a function the branch touched)
has nowhere to anchor: it goes in a summary comment with the `file:line` written in
the text, and the re-report says which ones went that way. The option only appears
when there is an open PR. The re-report now has three outcomes: `corrigido`,
`comentado` and `deixado no relatório`.

### Accessibility came in as a front, and `/bb:ui-accessibility` left

When the diff touches UI, the `a11y` front runs what can be proven from the code:
semantic role, accessible name, field label, keyboard reach, visible focus, live
region, and contrast when both colors are in the diff or resolve through the
tokens. Each finding says **who ends up blocked**, which is that front's
`failure_scenario`, and it carries a Critical/Major/Minor/Enhancement priority.

The same front runs in **surface scope**: point it at a folder, a set of files or a
running page and it audits everything, with no diff and no git repo, with the
browser resolving what the code does not settle (computed contrast, the real focus
order, what the screen reader announces, reflow at 320px). The report is grouped by
priority, with a `WCAG AA: pass | fail | partial` verdict.

With that, **`/bb:ui-accessibility` was removed**, since they were two skills
asking for the same checklist. `/bb:review` answers the same triggers ("auditoria
de acessibilidade", "WCAG", "contraste", "leitor de tela"), and the gate of
`/bb:brisar`'s Deliver now offers that audit. There are **15 skills** now.

### `/bb:ship` started using the same engine

ship had a review pass of its own, four fixed lenses, no probe, no independent
verification, and that was the one running in `/bb:delegate` and in the nightly
routine. Which means: on the path that actually puts code next to main, the repo's
`CODE_REVIEW_GUIDE.md` was not checked and accessibility did not exist.

Now ship's Step 2 **reads `/bb:review`'s references**
(`${CLAUDE_PLUGIN_ROOT}/skills/review/references/{fronts,verify,front-*,act-apply-fixes}.md`) and
runs every available front except `threads` and `ci`, which stay ship's own work.
No question and no gate: ship is a delivery path. Reading a reference is not
invoking a skill, so ship stays self-contained; what died was the second definition
of "how you review". The direct consequence: `/bb:delegate` now checks project
rules, the brief's contract and accessibility, and every finding passes through the
verifier before becoming a fix.

### SKILL.md became a router

Each front and each action became its own reference, loaded only when that front
was chosen: `references/front-{correctness,quality,rules,contract,a11y,threads,ci}.md`,
`references/fronts.md` (catalog + probe + depth), `references/verify.md`,
`references/act-apply-fixes.md`, `references/act-comment-findings.md`,
`references/mode-external-pr.md`.

In `/bb:review-setup`, the rules' `Lens` field became `Categoria`: it no longer
routes anything (the `rules` front reads every rule), it only says what kind of
concern the rule is. Guides already generated with `Lens` stay valid.

## 2.1.0 (2026-07-30)

### `/bb:ship` gained the **LexFlow** destination

Whoever builds a LexFlow app had `ship` always ending in a PR, and part of the team
does not have `gh`. Now LexFlow is a **4th destination**, next to branch / main /
PR. The destinations are exclusive: whoever wants a PR **and** a deploy runs `ship`
twice.

What the path does: it detects `lexflow.toml` at the root, runs a gate of its own,
reviews the YAML workflows with lenses that fit a declarative app, commits, pushes
the app's repo, and **hands over** `lexflow deploy --ref <sha>` with the sha that
went through the review. `ship` never deploys; the deploy mechanics stay with
`lexflow-builder`, the platform team's skill.

The gate has three layers, each with an authority of its own:

- `scripts/check_lexflow_manifest.py`: parses `lexflow.toml` through `tomllib`,
  requires `[app]`, and checks that every declared `source` (deployments,
  workflows, middlewares) points at a real file. It runs in milliseconds, with no
  network, and works logged out. With `--changed`, it maps the diff's files onto the
  deployments they affect, directly or by a reference from inside a YAML.
- `lexflow deploy --dry-run`: the authority over the manifest. `Manifest error:`
  **blocks** (it is the app's error, and it happens before any network call); a 5xx
  in the diff phase **reports** platform instability; a missing or logged-out CLI
  **skips** the check and points at `lexflow login`.
- the opcode check: `lexflow opcodes list` crossed against the touched YAMLs.

### `/bb:delegate` followed the new destination

`delegate`'s landing step asserted a draft PR for the unattended path, which does
not exist in a LexFlow repo. Now it forks by destination, and the blocker of a
stopped run lands in the brief's `## still open` when there is no PR to write it in.

### The landings were extracted into `references/`

`ship`'s `SKILL.md` became a router: the four landings now live in
`references/land-{branch,main,pr,lexflow}.md`, loaded only when that destination is
the chosen one. The `SKILL.md` went from 170 to 135 lines while carrying one more
destination.

## 2.0.0 (2026-07-23)

The `ofc` plugin (Oficina) became the **Builder Bundle** (`bb`): 28 skills from 4
sources (ofc, the brisar bundle, copies from the inspira-skills store,
inspira-code-review) consolidated into **16 skills** organized in 6 trilhas. The
repo was renamed from `inspira-legal/ofc-skills` to
`inspira-legal/builder-bundle` (GitHub redirects the old name).

### Migrating from ofc

This repo's marketplace now lists **only the `bb` plugin**: the `ofc` entry was
removed on purpose (a major break). The consequences:

- **`claude plugin update` on the old ofc fails.** That is the expected behavior:
  there is no `ofc` left to update. Migrate like this:

  ```bash
  claude plugin uninstall ofc@inspira-legal
  claude plugin marketplace add inspira-legal/builder-bundle
  claude plugin install bb@inspira-legal
  ```

- **ofc + bb coexistence works, but do not stay there.** The prefixes are distinct
  (`/ofc:` and `/bb:`), so nothing breaks, but both plugins have a `SessionStart`
  hook, so you start injecting the operating context **twice** in every session.
  Uninstall ofc first.
- **Old briefs have to be moved.** The only path read now is
  `.bb/tasks/<slug>/spec.md`; there is no fallback to `.ofc/`. Migrate with:

  ```bash
  git mv .ofc/tasks .bb/tasks
  find .bb/tasks -name shape.md -execdir git mv shape.md spec.md \;
  ```

- **The routine's env var is `BB_UNATTENDED`**: the old `OFC_UNATTENDED` is no
  longer read. Update the Cloud Routine to set the new one and run `/bb:delegate`.
- **maintain-repo's sticky comment marker changed from `ofc:` to `bb:`**:
  `/bb:maintain-repo` does not recognize the old comment and creates a new one, so
  delete the old `/ofc:maintain-repo` sticky in the triaged repo.
- **A custom skill generated by the old code-review-setup** keeps working in
  isolation in its own repo, but we recommend removing it and using `/bb:review` +
  `/bb:review-setup` (which now generates only the `CODE_REVIEW_GUIDE.md`, with no
  per-repo skill).

### Mapping: 28 skills → 16

| source              | old skill               | destination in bb                                         |
| ------------------- | ----------------------- | --------------------------------------------------------- |
| ofc                 | `frame-problem`         | `/bb:discover` (the framing phase)                        |
| ofc                 | `assess-fit`            | `/bb:discover` (the fit phase)                            |
| brisar              | `nise`                  | `/bb:discover` (discovery material)                       |
| brisar              | `esperanca`             | `/bb:discover` (hypothesis material)                      |
| store               | `desafio`               | `/bb:challenge` (renamed)                                 |
| store               | `think`                 | `/bb:think` (the base of the method)                      |
| ofc                 | `answer-yourself`       | `/bb:think` (take mode: a direct verdict)                 |
| ofc                 | `legal-lens`            | `/bb:legal-lens`                                          |
| ofc                 | `shape`                 | `/bb:spec` (the method came from here)                    |
| store               | `spec`                  | `/bb:spec` (export format in `references/export-spec.md`) |
| ofc                 | `implement`             | `/bb:implement`                                           |
| ofc                 | `ship`                  | `/bb:ship`                                                |
| ofc                 | `delegate`              | `/bb:delegate`                                            |
| ofc                 | `gather-branch-context` | `/bb:gather-branch-context`                               |
| ofc                 | `review-changes`        | `/bb:review` (the diff source)                            |
| ofc                 | `tidy`                  | `/bb:review` (the quality pass)                           |
| ofc                 | `tidy-pr`               | `/bb:review` (the threads source)                         |
| store               | `pr-review`             | `/bb:review`                                              |
| store               | `fix-ci`                | `/bb:review` (the CI source, absorbed)                    |
| ofc                 | `maintain-repo`         | `/bb:maintain-repo`                                       |
| inspira-code-review | `code-review-setup`     | `/bb:review-setup`                                        |
| inspira-code-review | `code-review-update`    | `/bb:review-setup` (update absorbed)                      |
| brisar              | `brisar`                | `/bb:brisar`                                              |
| brisar              | `tarsila`               | `/bb:brisar` (the Develop phase)                          |
| brisar              | `clarisse`              | `/bb:brisar` (the Deliver phase)                          |
| store               | `ui-accessibility`      | `/bb:review` (the `a11y` front, since 2.2.0)              |
| ofc                 | `code-deep-research`    | `/bb:code-deep-research`                                  |
| ofc                 | `write-readme`          | `/bb:write-readme`                                        |

### The bundle's architecture

- **Progressive disclosure** in every fused skill: a lean `SKILL.md` that routes;
  the material of each phase/mode lives in `references/` and loads only when the
  phase runs.
- **Handoff gates**: a skill with a natural next step ends in an
  `AskUserQuestion` that suggests the next trilha, and it suggests, never
  auto-invokes (the exception: `delegate` and the implement→ship auto-chain when
  pre-authorized). The single convention lives in
  `plugins/bb/references/handoff-gate.md`.
- **The manifesto at runtime**: `implement`, `ship`, `review` and `review-setup`
  consult `inspira-legal/manifesto` for stack decisions; without access, they
  follow the current repo's patterns and say so.
- **A review engine shared** between `ship` and `review` in
  `plugins/bb/references/` + `scripts/`: distinct roles, one engine.

The history before 2.0.0 (the `ofc` plugin up to 1.16.0) lives in this repo's git
log.
