# Open Inquiry User Guide

*Open Inquiry Kit 3.2　　Inquiry, persistence, writing and publishing*

> Pages 1–2 follow a question from problem framing through obstruction and deepening. Page 3 connects partial arguments and selects a paper's focus. Page 4 covers installation and recovery.

A machine was active for six hours out of twelve. From that summary alone, can an engineer tell how often it switched state? The question is compact enough to solve completely, yet rich enough to show which boundaries belong to the author and how the research agent advances an open problem.

## 1　Frame the question before choosing a method

Start the problem card in your own words, then add the intended reader, non-negotiable conditions, budget, and deliverable genre. Showing that active time cannot determine the switch count requires only two distinct records. Finding a worst-case bound requires both an upper bound and an attaining example, while a full characterization must also establish that no intermediate value is missed.

**Conventions govern the answer.** Divide the window into twelve one-hour intervals, hold the state constant inside each interval, count changes only between neighboring intervals, and keep the last interval separate from the first. Pinning down definitions, quantifiers, and limit order matters far more than prescribing a solution method up front.

**Starting prompt.** Use `$open-inquiry` to investigate the question in `problem-card.md`. Keep the original target and hard constraints fixed, and choose methods freely. At an obstruction, locate the first missing implication and carry a promising alternative through a decisive step. Reserve budget for verification and delivery.

## 2　Turn the first counterexample into reusable structure

Placing all six active hours first gives one switch; alternating active and inactive hours gives eleven. Both records share the same utilization summary. When the goal is to characterize every attainable value, the sharp next question is whether exactly eight switches can occur.

Call a maximal block of identical states a run. Eight switches require nine alternating runs: five active and four inactive. Assign one hour to each run and attach the remaining hours of each state to its first run. The same construction realizes any target count $k$ from one to eleven, since $k+1$ alternating runs require at most six runs per state. The attainable set is therefore

$$
\{1,2,\ldots,11\}.
\tag{1}
$$

The reusable insight was recasting an ordering of twelve hours as an allocation of runs. On harder problems, strip away domain nouns to expose the objects, allowed moves, invariants, and target relation, then search for transferable tools by that abstract structure and verify every imported hypothesis against the local problem.

<!-- page -->

## 3　Pivot substantively when a route stalls

Suppose a greedy procedure fills hours left to right, trying to create a switch at every step. It finds the maximum of eleven immediately, yet overshoots at hour ten when asked for exactly eight switches. The failure is structural: a local rule chasing more switches never uses the remaining-switch budget.

**Keep what works and replace the broken premise.** The upper bound of eleven and its attaining example remain valid; only the construction for a target count needs to change. Working backwards—fixing the number of runs first and filling their lengths afterward—directly repairs the failed eight-switch case before generalizing to every $k$.

**Protect long derivations with intermediate milestones.** When the main theorem sits several steps away, isolate an intermediate lemma that removes an actual obstruction, prove and audit its hypotheses, and reconnect it to the original claim. If two branches hold complementary ingredients, combine their verified pieces before starting over.

**Separate a fallback deliverable from settling the target.** When both a primary goal and a minimum deliverable exist, preserve the minimum early and keep working on the primary target while decisive in-scope moves fit the budget. Park a branch once further trials repeat the same information loss, record what new evidence would reopen it, and deliver cleanly at an explicit stop, a missing input, or the protected reserve.

## 4　Deepen selectively and match evidence to claim strength

What changes in Eq. (1) if the final hour wraps back to the first? On a circle, every switch on is eventually paired with a switch off, forcing an even total. Partitioning both six-hour totals into $r$ alternating runs around the ring realizes $2r$ switches, yielding

$$
\{2,4,6,8,10,12\}.
\tag{2}
$$

This compact extension explains why the boundary convention mattered in the first place. When deepening a settled answer, prioritize extensions that clarify mechanism, necessity, or governing boundaries, and store each new proposition separately from the parent claim.

### Match the test mode to the inference

Enumerating all $\binom{12}{6}=924$ balanced records confirms Eqs. (1)–(2), whereas a claim over arbitrary record lengths still demands a general construction. Logically, one admissible counterexample refutes a universal claim, while refuting existence requires ruling out every legal construction. Empirical work obeys the same discipline: separate exploratory discovery from independent confirmation, declare comparators, units, and uncertainty, and state selection rules explicitly whenever data are reused.

<!-- page -->

## 5　Combine two incomplete arguments

One argument bounds the number of switches by eleven. Another constructs a record for a chosen number of switches. What remains to be proved?

The bound excludes twelve and above. The construction must still fit the six hours available for each state. At twelve runs the demand is greatest, six of each kind. Every shorter alternating list also fits. The two arguments now cover the same class of records.

**Trace a hard premise to its use.** One could try to count every record for each switch total. Which line of the proof would use that count? For attainability, one record for each total suffices. The counts become relevant if an engineer asks for the frequency of a total under a specified sampling rule.

| Situation | A useful move |
|---|---|
| A lemma resists proof | Identify the quantity the subsequent argument consumes. Check a weaker bound at every use. |
| Two routes each fall short | Align their assumptions and limits. Substitute one result into the other and calculate the remaining loss. |
| Several examples suggest a law | Predict an unseen case and derive a rival prediction before inspecting it. |
| The original question remains open | State what has been excluded and which new evidence could settle the issue. |

## 6　Choose the paper's question

The record admits every switch count from one to eleven. Does the reader also need the circular variant? If the paper explains the effect of the boundary, that variant supplies the key comparison. For a short answer about a single workday, the construction alone may suffice.

If a new result could lead the paper, try opening with it. Compare what each version explains and what each needs the reader to assume. Remove a detour before compressing a difficult idea. Keep the evidence and limitations that change the answer.

**Check both directions.** Can a colleague verify each retained claim? Does an omitted result make a caption or an open question obsolete? Try to derive the proposed advance from the closest prior work before claiming novelty.

**Delivery.** Choose A for a discussion PDF, B for journal LaTeX with a supplement or C for a literature dossier. A local edit needs no new journal.

<!-- page -->

## 7　Install and resume

Run in the extracted kit using Python 3.10 or later. On Windows use `python` if needed. Pass `--lang zh` for a Chinese card.

```bash
python3 install.py ../my-inquiry --with-card
```

Fill in `problem-card.md`. Ask `$open-inquiry` to investigate it. For upgrades, run `--diff` and back up local edits before using `--upgrade`.

From the project root, begin with the latest verified state.

```bash
python3 .agents/skills/open-inquiry/scripts/inquiry.py brief
python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify
python3 .agents/skills/open-inquiry/scripts/journal.py --root . inspect
```

Check working files, author updates, live jobs and actual spend. Under a recovery hold, old authority and budget are suspended. Follow `references/state.md`. Keep the original target fixed when the working lemma or paper changes.

## 8　When several proofs or reviewers matter

**Proofs.** Short projects can use a card and journal. Use schema 2 for dependencies or schema 3 for multiple proofs. A proof edit reaches direct users even with `same_contract`. To limit further review, document `exports` and `consumes` and verify each use. Inspect `claims.py paths`.

**Full review.** List files and roles in `inquiry/scope.json`. Check before freezing.

```bash
python3 .agents/skills/open-inquiry/scripts/inquiry.py audit coverage --inventory
```

Assign isolated review packets, collect versioned findings and reconcile objections. A file listed on a claim may still need a full reading. See `references/review.md`.

**Release.** Check the selected evidence and outputs with `inquiry.py release verify`. An unresolved question can coexist with a completed, reviewed handoff. Retain the precise gap.
