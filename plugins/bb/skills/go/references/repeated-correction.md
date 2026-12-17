# Repeated correction

Step 4 of `/bb:go` reads this page when the same class of correction lands a second time in
one session, before asking.

A **correction** is a fix the person asks for on work an agent did here: "no, use X", "that's
wrong, do Y", an edit they undo. Its **class** names the mistake, so a second occurrence reads
as the same one. While the router is on, keep the classes of this session's corrections in
mind.

When the same class lands a second time, ask through the question tool whether to run
`/bb:learn` on it, which picks the layer that holds it: a check, a review rule (through
`/bb:review-setup`), a stack choice pointed at the manifesto, or a project fact. The question
names the class and both occurrences; "Learn it" is the recommended pick, and "Not now" the
other option. Ask once per class, after the current step finishes, and go on with the task
either way.

- **On a yes**, run `/bb:learn` once the current task reaches its endpoint or the person says
  to switch. A check it picks lands on its own branch from the base, never on the branch of
  the task that surfaced it.
- **On a no**, drop the class for the rest of the session.
- **In a front**, the question goes to the orchestrator like any other.

Nothing about a correction runs unasked: the router offers, the person decides.
