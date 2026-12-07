<div align="center">

# builder-bundle

[![github](https://img.shields.io/badge/github-inspira--legal%2Fbuilder--bundle-111111?style=flat-square&logo=github)](https://github.com/inspira-legal/builder-bundle)

_Builder Bundle (`bb`): the unified skill set for Inspira builders, 27 skills, from the problem to the PR._

</div>

add the marketplace and install the single plugin:

```bash
claude plugin marketplace add inspira-legal/builder-bundle
claude plugin install bb@inspira-legal
```

or install across other coding agents (gemini cli, opencode, cursor, codex, t3 code) via vercel's skills manager:

```bash
# install all 27 skills globally for every detected agent
npx skills add inspira-legal/builder-bundle -g --all

# or install for a specific agent
npx skills add inspira-legal/builder-bundle -g -a gemini-cli

# or install in the current project only
npx skills add inspira-legal/builder-bundle
```

updates come from claude code's own marketplace auto-update, which is off by default for a marketplace outside anthropic's. turn it on once: run `/plugin`, open **Marketplaces**, pick `inspira-legal` and choose **Enable auto-update**. from then on claude code refreshes the marketplace after a session starts and updates `bb` on disk; the new version loads on the next session, or now with `/reload-plugins`. to update by hand instead:

```bash
claude plugin marketplace update inspira-legal
```

```bash
claude plugin update bb@inspira-legal
```

`DISABLE_AUTOUPDATER=1` and `DISABLE_UPDATES=1` turn every auto-update off, plugins included, unless `FORCE_AUTOUPDATE_PLUGINS=1` is also set.

bb registers no session hook: nothing from it reaches a session until a bb skill runs.

from the first `/bb:profile` on, it keeps its operating context in `~/.claude/BUILDER-BUNDLE.md`, imported by your `CLAUDE.md` and carrying your profile; `/bb:profile` writes it, and any bb skill rewrites it when it is missing or was written by an older version, and it ships nine read-only agents: `bb-debug-investigator`, which debug dispatches one per hypothesis, `bb-review-finder` and `bb-review-verifier`, which review dispatches in parallel, `bb-review-judge`, the fresh judge of each round of the review loop, `bb-design-critic` and `bb-a11y-auditor`, which brisar's Deliver loop and critique mode dispatch each round, `bb-iterate-judge`, which iterate dispatches each round when the bar is measured, `bb-spec-reviewer`, the pass spec runs over a draft when the gate's user picks it, reading for the happy path, the edge cases, coherence and attention points, and `bb-reuse-check`, which confirms a spec's reuse notes still hold before spec's build mode builds task 1. internal pipeline roles, not entry points. skills are invoked as `/bb:<skill>` (e.g. `/bb:discover`, `/bb:spec`, `/bb:ship`). every skill with a natural next step ends at a gate that **suggests** the next trilha, and never auto-invokes.

## what is inside

one plugin, `bb`; 27 skills, 23 of them in 6 trilhas, with `/bb:go`, `/bb:profile`, `/bb:reel` and `/bb:animate-tour` beside them.

### começar: one door for any request

| skill    | description                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/bb:go` | the router, for when you don't know which skill fits: matches the request to one of `/bb:spec` (align or build), `/bb:bug-fix`, `/bb:debug`, `/bb:review`, `/bb:ship`, `/bb:brisar`, `/bb:iterate`, `/bb:learn`, `/bb:research` or `/bb:orchestrate`, sizes the route with `scripts/route.py`, asks every open question once up front and runs the skill to the endpoint you picked. it stays on for the session and offers `/bb:learn` when the same correction lands twice |

### configurar: who is on the other side

| skill         | description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/bb:profile` | asks four questions once (are you used to reading code, to the terminal, to technical instructions, to technical vocabulary), plus which design tools are part of your day (figma, paper, pencil, or none), and writes `~/.claude/bb.config.json`, then `~/.claude/BUILDER-BUNDLE.md` with the answers in it, imported by your `CLAUDE.md`, so no skill asks again. design journeys lean their medium question on the design answer. the same calibration sets `custom_instructions`, and `false` deletes both, for whoever wants nothing from bb in their sessions |

### pensar: frame and decide before building

| skill            | description                                                                                                                                      |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `/bb:discover`   | from the itch to a bet you can spec: frames the problem, presses the fit (is it worth building, what to cut) and closes hypothesis plus appetite |
| `/bb:challenge`  | adversarial pre-mortem of a thesis: tries to break it before reality does                                                                        |
| `/bb:think`      | thinks with you and takes a position: an honest, decisive recommendation that names the tension you have not seen, with no flattery              |
| `/bb:legal-lens` | a legal pass over an idea, a flow or a document: legal and compliance risk, grounded in cited rules (Brazil by default)                          |

### desenhar: agree on the shape of what gets built

| skill         | description                                                                                                                                                                                                                                                                                                                                      |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `/bb:spec`    | align on the idea before the code: develops the draft, iterates the gray areas as questions, validates a spec at `.bb/<slug>/spec.md`. `/bb:spec build [slug]` then runs it as far as you say: asks once whether this is build, build and review, build and ship or all three, builds every task, keeps the checks green and tracks its `status` |
| `/bb:backlog` | gives a place to what the work left for later: harvests the cuts, the out of scope and the _revisit_ items of `.bb/<slug>/`, flags a spec that went stale, and captures from the conversation only what you asked to keep or what has evidence of value to the user, into `.bb/<slug>/backlog.md`                                                |

### construir: write, ship and measure what you build

| skill                       | description                                                                                                                                                                                                                                                                                                |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/bb:ship`                  | takes the branch to shipped, your way: it greens the project's checks, commits, then pushes, preps main, opens a PR and tends it, or preps the LexFlow deploy. on a PR it follows CI to green and runs the review loop on the head when no verdict covers it; it never merges                              |
| `/bb:iterate`               | improves something that already exists until a measured bar is met (parity with an old system, a benchmark, test reruns, a set of conversations, a rubric), with goals approved once, a fresh judge each round, round 1 plus at most 2 scoped rounds, and the diff reviewed at the end                     |
| `/bb:measure`               | reads a landed spec's metric and measures it against its target, or answers any usage question, through a read-only guard over the company's database. it fetches the company's definitions by role tag and reads the number as product, with the denominator, the window and what changes for the product |
| `/bb:gather-branch-context` | summarizes every change on the branch against main                                                                                                                                                                                                                                                         |
| `/bb:orchestrate`           | the project's entry point: answers in place, sends every code change to a side session per front, relays each question, screenshot and report back to you, follows PRs and CI, merges only when you allow them and the repo's rules do, and archives each front once it ends                               |

### revisar: quality and maintenance

| skill               | description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `/bb:review`        | on the current branch it loops by default against the change's goals (the spec's behavior when there is one, else proposed once for your approval): every available front (correctness, quality, project rules, the spec contract, UI accessibility, the design system, instrumentation, PR threads, CI) runs in parallel, a fresh judge checks every goal and every finding, then it fixes or refuses each one with a ground and judges again only what the fix could move, round 1 plus at most 2 scoped rounds. it follows CI to the end and writes a verdict line in the PR, a ready to merge seal with the patch-id of the head it read; it never merges. `/bb:review manual` lets you pick the fronts and the items, `/bb:review edges` hunts the inputs the diff does not handle. runs at standard depth (agents on Sonnet), and deep (the whole angle set, edges, the sweep and agents on Opus) when the diff touches a secret, a permission or money, or when you ask. the accessibility and design fronts also run alone, as audits of a folder or a live page |
| `/bb:debug`         | investigates an error in a running environment, development or production, read only: starts from an anchor and a named environment, reads the company's map and the closest postmortems from the documentation base, sends one investigator per hypothesis, and reports a proven root cause with its evidence and what was ruled out. every cloud, warehouse and database read goes through a guard, and a write is printed for you to run. closes on fix now (ending in a postmortem), spec the fix, or correct a stale service document                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `/bb:fca`           | explains a result that missed or beat its target, an incident or a recurring problem with the FCA method (fato, causa, ação): the fato measured and with no cause, the 5 porquês down to a cause the team controls, the plan in 5W2H, and how the result gets checked. reviews an existing FCA against the same checklist. writes `.bb/<slug>/fca.md`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `/bb:xray`          | tells the story of one user or one account from the company's data, read only. asks first whether it is a bug or a use: a bug gets the complaint x-ray (the journey, a real error or a false positive, new or old, already reported, whether it holds), a use gets the account timeline (use and failures per day beside the client's voice, what they use most, who stayed and who stopped, the warning signs). closes with an FCA and a one minute summary for the next conversation. writes `.bb/<account>/xray.md`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `/bb:bug-fix`       | fixes a bug with its cause and its proof: takes the cause `/bb:debug` proved or finds it, reproduces the failure, writes the focused test that fails before and passes after, makes the smallest fix sized by its route, runs the review loop and hands to `/bb:ship`. a second failed fix stops to attack the premise both shared                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `/bb:learn`         | keeps a lesson in the strongest layer that holds it: a check that makes the mistake impossible, a review rule (through `/bb:review-setup`), a stack choice (pointed at the manifesto) or one approved line of project facts, of which it is the only writer                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `/bb:maintain-repo` | triages PRs plus Dependabot and outdated deps, reports what is safe to merge (it never merges), and suggests `takeover` or `modernize` per PR in the digest                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `/bb:takeover`      | acts on one PR somebody else opened: adopt finishes it with the author's credit kept (a push to their branch, or a new PR crediting them), modernize rebases an old PR on its base or closes it once you confirm the problem is already solved. never merges, approves or force-pushes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `/bb:review-setup`  | sets up Inspira's code-review workflow in the repo and writes the `CODE_REVIEW_GUIDE.md`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |

### design: from the idea to a high-fidelity surface

| skill        | description                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/bb:brisar` | end-to-end design journey: scaffolds with the brand DS, writes a visual direction per surface, then builds (Develop) and reviews or hands off (Deliver) as internal phases. Deliver runs a critic and an accessibility auditor each round on screenshots, WCAG AA always a goal, and checks the build region by region against the mockup; `critique` mode judges an existing screen, mockup or folder with no diff |

### pesquisar and document

| skill              | description                                                                                                                                                        |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `/bb:research`     | researches code, web content and real screens, verifies every load-bearing claim against its evidence and writes `.bb/<slug>/research.md`, with no questions asked |
| `/bb:write-readme` | generates a minimal centered-header README out of the repo's own facts                                                                                             |

plugin-level reference docs live in `plugins/bb/references/`, read across skills instead of owned by one: the doc-style rules every sentence follows, the handoff-gate contract, the `.bb/<slug>/` spec-state layout, the manifesto consult for stack decisions, the event convention format (`events-convention.md`) that `/bb:spec` and `/bb:review` read once a project ships its own `EVENTS.md`, and the company definitions (`company-definitions.md`) that `/bb:measure`, `/bb:spec`, `/bb:discover`, `/bb:debug` and `/bb:xray` find by role tag in the company's documentation base.

## using with other agents

skills conform to the agent skills standard and work across coding environments.

### gemini cli and t3 code

install globally with `npx skills add inspira-legal/builder-bundle -g -a gemini-cli`, or link skills directly:

```bash
gemini skills link ~/.claude/plugins/marketplaces/inspira-legal/plugins/bb/skills --consent
```

### opencode

install globally with `npx skills add inspira-legal/builder-bundle -g -a opencode`, or point `~/.config/opencode/opencode.jsonc` to the skills directory:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": {
    "paths": ["~/.config/opencode/skills"],
  },
}
```

## measure: what the machine needs

`/bb:measure` runs on commands, so it needs Claude Code with a terminal. in a chat it stops before reading anything, and the one thing it offers is a review of what you brought, with every number marked as not checked. before the first query it runs a diagnosis, and when a piece is missing it tells you the one step that fixes it:

- **python 3**, which runs the guard and the diagnosis.
- **the `wave` cli with a valid session**, which reads the company's definitions. [`inspira-legal/builder-setup`](https://github.com/inspira-legal/builder-setup) installs it, and `wave doctor` says how to log in again.
- **the `gcloud` cli**, installed with [google's official guide](https://cloud.google.com/sdk/docs/install) and logged in with `gcloud auth login --update-adc`.
- **read permission in the company's database.** the company's `access` document says which permission to ask for, and from whom.
- **the `gh` cli, logged in with `gh auth login`**, with read access to the repository that holds the activation list, when the company's `usage` document says the list lives in code.

you always log in yourself, in a terminal: bb never asks for, reads, copies or shows a token.

## reel: videos as code

`/bb:reel` builds motion-design videos (launch films, feature walkthroughs, reels), renders them to MP4 and critiques its own frames until they hold up. a film about Inspira follows the brand rules and comes out silent until you pick the track. it is meant for anyone with Claude Code, technical or not.

inside Claude Code: `/bb:reel lançamento do Drive, 20s, vertical`, or just ask for a video.

the first run prepares `~/Motion` on its own: it copies the studio, installs its packages, downloads a headless Chromium and a bundled ffmpeg (under a minute on a fast connection, about 270MB), and renders a small test video. Node 20+ is the only prerequisite; when it is missing, the skill says how to install it from nodejs.org (on Windows on ARM, the x64 build: ffmpeg ships no ARM binary for Windows). on Linux, Chromium also needs its system libraries once (Debian/Ubuntu; other distributions install them with their package manager), and the skill hands over the exact command when they are missing. later runs skip all of that. the person's scenes and videos live in `~/Motion/scenes` and `~/Motion/out`, and an update of bb refreshes the engine (`lib/`, the scripts, `package.json`, the studio's `CLAUDE.md`) and never touches them; the bundled example scenes are added only when missing, so an edited example survives an update. any change to the bundled studio reaches people on their next call, with no extra install step. the `reel` skill is made for Claude Code: installed through `npx skills` in another agent, its permission rules and `${CLAUDE_SKILL_DIR}` don't apply. the marketplace auto-update brings new versions of it. it runs on macOS, Linux and Windows (from bash or PowerShell), and `.github/workflows/motion.yml` proves the install and a render on all three on every PR that touches the plugin.

## animate-tour: first-steps animations

`/bb:animate-tour` makes the animation of a feature's first-steps modal in the pattern of the app's tours (análise em tabela, gestão de projetos, acompanhamento processual): 3 to 5 steps, one idea each, with the design system's palette, icons and motion vocabulary. it plans the steps from the feature's screenshots, gets the plan approved, and then delivers one of two things. for a dev in `frontend-projects`, the `<Feature>TourDialog` itself, wired into i18n, analytics and its spec. for anyone else, GIFs of the animated area: one per step and the full tour, `light` for email and slides or `high` (2x) for the help center, each opening on its settled frame so a client that does not animate still shows the scene, plus a still `.png` per step.

inside Claude Code: `/bb:animate-tour GIF do acompanhamento processual para o e-mail`, or just ask for a first-steps animation. GIF mode records on the `/bb:reel` studio in `~/Motion` (the same Chromium and ffmpeg, no second install), and its scenes keep the studio's `seek(t)` contract, so `/bb:reel` can render one to MP4 as well.

## orchestrate: one conversation, many sessions

`/bb:orchestrate` is the project's entry point. it answers questions about the project and triages in place, and every change to code, even one line, goes to a side session of its own, a front, with a brief that stands on its own. a single request is a run with one front. by default a front builds, reviews and ships up to a PR with green CI, never merged. inside a front, every bb skill sends its questions to the orchestrator instead of opening a dialog, so they arrive to you as questions with a recommendation, pages open as artifacts and screenshots arrive as files; you never open a side session to unblock one. at the start it renames itself and rebuilds the state from the linked sessions and the open PRs, so a new orchestrator adopts the fronts already running. it follows each PR's CI, lands them in dependency order, merges only what you allowed and only as the repository's rules allow, and archives each front as soon as it ends. it runs on the Claude Code desktop app's session tools, so in an agent without them it says so and works in the session as usual.

## migrating from ofc?

see the [CHANGELOG](CHANGELOG.md): the full mapping from the 28 old skills to the new ones, the coexistence notice, and how to swap the plugin.

develop locally:

```bash
git clone git@github.com:inspira-legal/builder-bundle.git
claude --plugin-dir ./builder-bundle/plugins/bb    # loads the plugin off disk to test it
```

<sub>the quality pass in `/bb:review` is adapted from Claude Code's `/simplify`, its angle and verification architecture from `/code-review` (Anthropic, Apache-2.0), and the accessibility front absorbs rafael's skill in the inspira-skills store. `/bb:brisar` incorporates the skills of the brisa-ds bundle. individual components keep their original licenses.</sub>
