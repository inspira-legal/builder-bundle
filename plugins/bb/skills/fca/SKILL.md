---
name: fca
description: Builds and reviews FCA reports (Fato, Causa, Ação), the root cause method for a result that missed or beat its target, an incident or a problem that keeps coming back. It writes the Fato with numbers and no cause, walks the 5 porquês down to a cause you can act on, plans the actions in 5W2H and closes with how the result gets checked. Quality tools (Pareto, Ishikawa, GUT, control chart) come in only when they change the conclusion. Use when someone says "faz um FCA", "por que a meta não bateu", "analisa esse desvio", "causa raiz disso", "monta o plano de ação", "revisa esse FCA", "do an FCA", "why did we miss the target". Not for an error in a running environment (use /bb:debug), for pulling the usage number itself (use /bb:measure) or for stress testing a plan you already hold (use /bb:challenge).
license: MIT
metadata:
  author: Vinicius Salgueiro - github.com/Viniciusalgueiro
  version: 1.0.0
---

# FCA

Explain a deviation with the FCA method: the _Fato_ (what happened, measured), the _Causa_
(the root cause, reached with the 5 porquês), the _Ação_ (the plan in 5W2H), and the
_Resultado_ (how the team checks that it worked). The method follows the FCA and 5 porquês
literature used in Brazilian management (Siteware, Treasy) and pulls in the classic quality
tools only where they change the answer.

## Pick the mode

The request decides the mode. An FCA the person already has is a review.

| Mode   | Input                                                                  | Read                                                                       |
| ------ | ---------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Build  | a result off its target, an incident, a problem that keeps coming back | `references/build.md`, `references/value.md`, then `references/report.md`  |
| Review | an FCA that already exists, written by anyone                          | `references/review.md`, `references/value.md`, then `references/report.md` |

Read only the references of the mode that runs. Both modes read `references/value.md`: it puts
the value at stake into the report without changing its format.

## The FCA format

`references/report.md` is the format, and every run keeps it: the order of the sections, the
columns of each table, and the block of each cause. The section names stay in Portuguese
(Fato, Causas, Plano de ação, Resultado), because they are the method's names and the team
searches for them. When the person writes in another language, translate the prose and keep
the structure. `/bb:xray` borrows `references/report.md` and `references/build.md` for the FCA
that closes its reports, so a change to the format reaches it too.

## The data rule

- **Nothing is invented.** A Fato without a number someone can check is not a Fato. A cause
  without evidence goes in marked `hipótese`.
- **A usage number comes from a measurement.** Read `.bb/<slug>/measure.md`, or run
  `/bb:measure` first. A technical error comes from `/bb:debug`'s conclusion. A number heard in
  a meeting or read in a transcript gets confirmed with the person before it becomes an
  argument.
- **A source you cannot reach** does not stop the run. Write which source was missing, and
  what it would change, under "Premissas e lacunas".
- **Review mode checks the report against itself:** numbers that add up, statuses that agree.
  It checks the sources only when the person asks.

## Where the report goes

Build mode writes `.bb/<slug>/fca.md`. The slug is the feature's when the deviation belongs to
one, otherwise a short name for the subject. Resolve the `.bb/` root and follow the folder's
rules as `<plugin-root>/references/spec-state.md` states. A second deviation on the same
subject becomes another FCA block in the same file, as `references/report.md` describes.
Review mode writes nothing and rewrites the report only when the person asks.

## In a front

In a front (a session `/bb:orchestrate` opened), the gate and every question before it go
through the orchestrator, as `<plugin-root>/references/front-contract.md` states.

## Handoff gate

Close with one gate, in the format of `<plugin-root>/references/handoff-gate.md`.

After a build, with `.bb/<slug>/fca.md` saved:

- **"Spec the fix (Recommended)"**: I invoke `/bb:spec` for the first `corretiva` action that
  changes the product, with the FCA as the source. Offer it only when such an action exists.
- **"Measure the baseline"**: I invoke `/bb:measure` for the Resultado's metric, when its
  baseline is still unmeasured.
- **"Challenge the root cause"**: I invoke `/bb:challenge` on the main cause before anyone acts
  on it.
- **"Stop here"**: the report stays at `.bb/<slug>/fca.md`; review it later with `/bb:fca`.

After a review:

- **"Apply the fixes (Recommended)"**: I rewrite the report with the corrections the review
  listed, in the format of `references/report.md`.
- **"Stop here"**: nothing changes; the review stays in this conversation.
