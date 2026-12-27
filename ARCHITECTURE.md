# Open Inquiry Kit Technical Report

**English Technical Report** · [中文版](ARCHITECTURE.zh-CN.md) · [Project Home](README.md) · [Operations & Upgrade](RELEASE.md) · [FQH Showcase](showcase/fqh-letter/README.md) · [Validation Suite](VALIDATION.md)

Open Inquiry Kit (`$open-inquiry`, v3.3.0) is a project-local research workflow and state-verification toolkit implemented with the Python 3.10+ standard library, requiring no external database or network service. This report summarizes the recurring failure modes observed when applying language models to open scientific problems, then describes how each module addresses them and how the underlying scripts enforce those invariants.

---

## Recurring Pain Points in Open-Problem Research

When language models run over multi-step derivations, algorithmic constructions, or empirical analyses, seven issues recur.

1. **Goal drift and rollback hazards**: When a primary theorem resists proof, models tend to introduce unapproved assumptions or prove a narrower case while reporting the original question as settled. After crashes or deleted records, naive rollback to an older checkpoint can reactivate superseded budget and authorization.
2. **Context bloat and ceremony overload**: Mounting all workflow rules eagerly consumes working memory needed for reasoning. Conversely, imposing multi-reviewer packet audits and verbatim-quote receipts on a short single-session problem spends steps on bookkeeping rather than derivation.
3. **Global invalidation from local edits**: Polishing manuscript prose after proofs are settled invalidates every theorem seal if prose and proof files share one hash chain. Similarly, refactoring an internal proof step without altering a lemma's exported guarantee triggers unnecessary full-tree re-audits under naive byte propagation.
4. **Local retry loops and uncalibrated extensions**: When a hard lemma stalls, models often retry variations inside the same representation instead of checking how strong an estimate downstream steps actually need. Once an initial result holds, deciding whether further extensions justify remaining budget is rarely structured.
5. **Coverage gaps and confirmation bias in final audits**: Projects with dozens of proof notes, numeric scripts, and appendices easily drift out of sync with claim graphs, while handing a reviewer the existing proof encourages confirmation bias.
6. **Redundant drafts, defensive prose, and weak novelty checks**: Drafts often retain side detours and defensive disclaimers, while novelty comparisons remain at the level of terminology rather than testing whether the claim reduces directly to an existing theorem.
7. **Selecting from a long history.** A thousand derivations can obscure the few results that should guide the next decision. Two approaches may lose the same information, and a new estimate may supply the input a much earlier argument lacked.

The author, local verification code and research agent have distinct responsibilities. Eight Python standard-library scripts under `skills/open-inquiry/scripts/` handle state, retrieval and review.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TB
    subgraph Sovereign["Author Control Layer (Target · Constraints · Budget)"]
        direction LR
        P1["Target & Rules"]:::auth --- P2["Budget & Reserve"]:::auth --- P3["Route & Amendments"]:::auth
    end
    subgraph Kernel["Local Verification Scripts (Python Stdlib · Offline)"]
        direction LR
        K1["Journal & Memory"]:::kern --- K2["Route Guard"]:::kern --- K3["Dual Hash & Packets"]:::kern
    end
    subgraph Agent["Agent Execution Layer (Explore · Prove · Write)"]
        direction LR
        A1["Duals & Transfer"]:::agent --- A2["Lemmas & Pivots"]:::agent --- A3["Mainline & Prose"]:::agent
    end
    Sovereign -->|"Scope & Sign-Off"| Kernel -->|"Checks & Digest"| Agent
    style Sovereign fill:#f8fafc,stroke:#818cf8,stroke-width:1.5px,color:#1e1b4b
    style Kernel fill:#f8fafc,stroke:#94a3b8,stroke-width:1.5px,color:#0f172a
    style Agent fill:#f8fafc,stroke:#38bdf8,stroke-width:1.5px,color:#0c4a6e
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
```

| Module | Primary Responsibility |
|---|---|
| [`inquiry.py`](skills/open-inquiry/scripts/inquiry.py) | Unified CLI entrypoint for scale routing, resume briefs, impact cones, frozen audits, and release packing |
| [`journal.py`](skills/open-inquiry/scripts/journal.py) | Schema 4 cross-platform atomic checkpoints, content-addressed blob store, `HEAD` high-water guard, and target locking |
| [`claims.py`](skills/open-inquiry/scripts/claims.py) | Schema 2 claim DAG, `uses.via` premise discharge, refutation edges, and scientific/presentation dual-track hashing |
| [`routes.py`](skills/open-inquiry/scripts/routes.py) | User-signed scale routing guard, Schema 3 multi-path proofs, `oik:unit` block hashing, and contract boundaries |
| [`continuity.py`](skills/open-inquiry/scripts/continuity.py) | Read-only session digest, consecutive-save focus-drift detection, and net-budget route scheduling |
| [`review.py`](skills/open-inquiry/scripts/review.py) | Two-way `scope.json` coverage diffing, frozen snapshots, leak-free blind packets, and non-self adjudication |
| [`memory.py`](skills/open-inquiry/scripts/memory.py) | Merges selected results and route needs, pins sources, records replacements and flags stale entries |
| [`synthesis.py`](skills/open-inquiry/scripts/synthesis.py) | Groups shared obstacles, compares scopes and prompts a review of the next research decision |

---

## Target Anchoring, Cross-Platform Atomic Journal & Rollback Protection

To prevent silent goal substitution and rollback of revoked authority, the journal and claim graph separate three goal fields: `target` holds the author's original proposition, `active_target` tracks the current working lemma, and `focus.json`'s `paper` field tracks the manuscript focus. When Schema 4 first links a claim graph, it pins `{id, statement, assumptions}` of `target` in an immutable `target_anchor`. Normal saves and recovery saves cannot alter these fields; an author-approved revision requires writing the old scope, new scope, reason, and authorization into a local text file passed via `--amend-target inquiry/amendment.md` (which is always archived inline even when `--hash-only` is set).

[`journal.py`](skills/open-inquiry/scripts/journal.py) maintains `.research-journal/` as an append-only immutable store consisting of canonical SHA-256 envelope records (`records/000000001.json...`), content-addressed blobs (`objects/<sha256>`, inline up to $10\,\text{MiB}$ or `--hash-only` for large files), a monotonic `HEAD` high-water marker, and the rendered `STATE.md` index. POSIX acquires directory `flock` plus `fsync`; Windows acquires `.writer.lock` byte-range locks (`msvcrt.locking`) with flushed same-directory atomic `os.replace`.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    U(["UNINITIALIZED"]):::kern -->|"save --base 0"| Clean(["CLEAN State"]):::ok
    Clean -->|"Save (Target Locked)"| Clean
    Clean -->|"Crash Pre-Index"| Stale["STALE_INDEX"]:::gate
    Stale -->|"restore Heals"| Clean
    Clean -->|"Record Missing / Corrupt"| Hold["PENDING_CONFIRMATION"]:::hold
    Hold -->|"--confirm-recovery"| Clean
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

If a process crashes after durable record write and before updating `STATE.md`, `restore` rebuilds the index cleanly. If the highest valid record sequence is lower than `HEAD`, or if any newer record or evidence blob fails checksum verification, the journal enters `RECOVERY_PENDING_CONFIRMATION`: `authorization`, `budget`, and `next` from older records are suspended and regular `save`/`verify` calls are rejected until live instructions are re-verified via `--confirm-recovery`. On resume, `inquiry.py brief` ([`continuity.py`](skills/open-inquiry/scripts/continuity.py)) checks live file drift without mutating state (marking `RECONCILE` on unarchived edits) and walks the `parent_sha256` chain to warn whenever `active_target` stays unchanged across $\ge 3$ saves while `obstacle` or `next` keeps shifting.

---

## On-Demand Loading & Project Scale Routing

To keep static instruction load low and avoid unnecessary governance overhead on smaller studies, instruction mounting and workflow features are separated by stage and project scale.

The installer copies only `skills/open-inquiry/`. Repository documentation, guides, case studies and validation stay outside the installed skill. The full [`SKILL.md`](skills/open-inquiry/SKILL.md) entry measures **746 tokens** under `o200k_base`. The 20 topical references and two publishing profiles load on demand.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart LR
    Core(["Entry SKILL.md · 746 tokens"]):::auth
    Core -->|"Explore"| G1["scoping · discovery · persistence"]:::agent
    Core -->|"State"| G2["dispatch · state · claims"]:::kern
    Core -->|"Draft"| G3["mainline · writing"]:::ok
    Core -->|"Publish"| G4["Option A / B / C Profiles"]:::ok
    Core -->|"Resume"| G5["memory · strategy"]:::agent
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

In Python execution, unit tests verify that Schema 2 claim checks never import `routes`, `review`, or `continuity`. In writing guidance, leaf files define module roles, handoff checks, and forbidden patterns rather than fixed sentence quotas, preserving flexibility across short notes and full articles.

**Pre-work scale routing with user sign-off**: Standalone edits, reviews, and Option C positioning dossiers bypass journals and routing. For new research projects, the agent pauses before substantial derivations and asks the user to confirm and sign a scale tier via `inquiry.py route` ([`dispatch.md`](skills/open-inquiry/references/dispatch.md)), stored in `inquiry/route.json`:

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    Entry(["Invoke $open-inquiry"]):::auth
    Entry -->|"Edit / Positioning"| Fast(["Journal-Free"]):::ok
    Entry -->|"New Inquiry"| Ask{{"Pause & Confirm Scale"}}:::gate
    Entry -->|"Status Only"| Brief(["Read-Only Brief"]):::kern
    Ask --> Sign["User Confirms & Signs route.json"]:::auth
    Sign -->|"Default"| Compact(["compact · Heavy Modules Off"]):::ok
    Sign -->|"Large Project"| Campaign(["campaign · Selected Modules"]):::agent
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

- `inquiry.py route propose` hashes `problem-card.md` into a `PENDING` proposal and restricts `compact` to `["journal", "schema2"]`.
- `inquiry.py route sign` requires a separate approval file, verifies `decision == "APPROVED"`, rejects automated placeholders (`agent`, `assistant`, `auto`, `self`, `pending`, model names), and records `approval_sha256` inside `inquiry/route.json`.
- `routes.py` and `review.py` call `check_route()` at entry: under a `compact` route, Schema 3 conversions/receipts and `freeze`/`audit`/`release` operations fail closed. Modifying `problem-card.md` invalidates the route until re-confirmed.

---

## Dual-Track Hashing & Controlled Dependency Propagation

To prevent prose edits from invalidating verified theorems and to stop local proof edits from triggering full-tree re-audits, dependency checking uses two layers of dual-track hashing.

### Scientific Basis Track vs. Presentation Track ([`claims.py`](skills/open-inquiry/scripts/claims.py) Schema 2)

Schema 2 hashes derivations and raw data into the **Scientific Basis Track (`claim.basis`)**, and reader-facing manuscripts into an independent **Presentation Track (`presentation`)**:

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TB
    subgraph Pres["Presentation Track (Manuscripts)"]
        direction TB
        T1["Polish Wording or Layout"]:::agent --> T2["Presentation Digest Updates"]:::agent --> T3(["ack-presentation · Proofs Intact"]):::ok
    end
    subgraph Sci["Scientific Basis Track (Proofs & Data)"]
        direction TB
        D1["Modify Proof or Raw Data"]:::hold --> D2["Claim Basis Digest Changes"]:::kern --> D3(["Blocks Dependents & Delivery"]):::hold
    end
    style Pres fill:#f8fafc,stroke:#38bdf8,stroke-width:1.5px,color:#0c4a6e
    style Sci fill:#f8fafc,stroke:#fda4af,stroke-width:1.5px,color:#881337
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

Editing only `presentation` files requires re-acknowledging prose via `ack-presentation` while leaving `PROVED` claims and `INDEPENDENT` review receipts intact. Modifying any scientific evidence file invalidates both dependent claims and `check --delivery`. A manuscript containing the sole proof of a claim must remain in scientific `evidence` until archived separately.

Schema 2 also enforces four deductive constraints: topological acyclicity, no deductive reliance (`PROVED`, `REFUTED`, `CONDITIONAL`) on `OPEN`, `SUPERSEDED`, or `EMPIRICAL_SUPPORT` claims, exact premise inheritance or sibling discharge (`"uses": {"L": {"via": {"x > 1": "A"}}}`), and explicit `"negated": true` when citing a refuted claim.

### External Contract Track, Internal Proof Track & Sub-File Units ([`routes.py`](skills/open-inquiry/scripts/routes.py) Schema 3)

Under a `campaign` route with `schema3`, each claim separates its **External Contract Digest (`contract`**: statement, assumptions, `exports`, and `revision`) from its **Internal Proof Digest (`basis`**: proof bytes and parent import digests), while supporting multiple alternative proof paths. Inside a shared Markdown file, `<!-- oik:unit ID --> ... <!-- oik:end -->` splits unmarked shared context (`shared` digest) from individual lemma bodies (`units[id]` digests) so editing one lemma does not disturb sibling lemmas unless shared notation changes.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    Edit["Local Proof Edit Inside Lemma P"]:::agent
    Edit --> B["Internal basis Digest Changes"]:::kern
    Edit --> C["External contract Unchanged"]:::ok
    B & C --> Q{{"Consumer Q Checks Verbatim quote"}}:::gate
    Q -->|"All 5 Boundary Rules Met"| Stop(["Halts at Q · Theorem R Intact"]):::ok
    Q -->|"Any Rule Missing"| Prop(["Propagates · Theorem R Blocked"]):::hold
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

Edits propagate conservatively through all dependents by default (direct consumer `Q` always re-verifies `P`, even when `same_contract: true`). Propagation halts at `Q`—preserving downstream `R`'s seal—if and only if five conditions hold simultaneously:
1. `Q` has a single proof path with unchanged local bytes, dependency list, `uses`, `consumes`, and audit level;
2. `Q` explicitly declares non-empty `consumes` for every direct parent (an unnamed parent disables the boundary);
3. Every direct parent's external `contract` digest is unchanged;
4. Downstream `R` declares explicit `consumes` on `Q` and has no direct bypass edge `P → R`;
5. `Q`'s fresh receipt provides `quote` and `why` under `checks` for each named obligation, and `validate_checks()` verifies byte-level substring membership of `quote` inside `Q`'s selected proof block (`parts`).

---

## Research Memory, Shared Obstacles & Paused Routes

Suppose two arguments involve a nonnegative quantity $S(R)$. One needs convergence of $\sum_{R\geq 1} S(R)R^{-5/2}$. The other needs the remainder $R^{-3/2}S(R)$ to vanish. A common sufficient condition is

$$
S(R)\leq C R^p,\qquad p<\frac32,
$$

with $C$ independent of the positive integer $R$. Lowering $p$ from $5/3$ to $3/2$ still leaves a harmonic majorant for the first argument and only a bounded remainder for the second. At $4/3$ the respective bounds become $C R^{-7/6}$ and $C R^{-1/6}$. It is worth reopening both arguments to check that they use the same $S$, uniform constants and order of limits. This [synthetic example](skills/open-inquiry/assets/memory.example.json) illustrates why a stalled route should retain its precise missing input.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 32, 'rankSpacing': 44, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    A(["Verified Checkpoint"]):::auth --> B["Apply Selected Changes"]:::kern
    B --> C{{"Sources Current?"}}:::gate
    C -->|"No"| D["Flag for Recheck"]:::hold
    C -->|"Yes"| E["Results & Route Needs"]:::kern
    E -->|"Two route needs"| F["Group Shared Needs"]:::kern
    E -->|"New result"| G["Compare Scope & Evidence"]:::kern
    G -->|"Mismatch"| H["Locate Missing Implication"]:::agent
    G -->|"Candidate"| I["Substitute in Original Proof"]:::agent
    F --> L["Check Each Use"]:::agent
    L --> J["Reassess the Next Step"]:::agent
    H --> J
    I --> J
    J --> K(["Record Evidence or Remaining Gap"]):::ok
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

### Recovering a Main Line from Small Updates

Both `compact` and `campaign` accept an optional `memory_delta` in the regular checkpoint draft. [`memory.py`](skills/open-inquiry/scripts/memory.py) takes selections from the researcher. An `offer` records an exact statement, premises, evidence type, contribution and proof location. A `need` names the input a route requires. Five to fifteen results usually suffice for a long project. The index holds up to 15 offers and 15 needs, including stale entries. At capacity the writer explicitly retires or replaces entries with reasons. Age alone never evicts a result.

The journal pins each source to its digest in the current evidence list. It stores the selected state in `objects/` and records `memory_sha256` in the Schema 4 checkpoint. Unchanged selections reuse the same object. Checkpoints retain reasons for replacements, retirements and dismissed pairs. Each still includes the full evidence list. A record read verifies each distinct archived object once. Existing projects remain readable. Start the first selection from a few original sources.

`brief` displays up to three contributions, three gaps, one shared obstacle and two candidate connections. `memory` expands statements and sources. A live change to a proof or review puts the project in `RECONCILE`. Saving changed or omitted sources marks affected entries for recheck. Restoring the old bytes later cannot revive them silently. Reselect after an authorized target amendment or confirmed recovery from damage. Review notes are pointers. Independent acceptance still requires the graph and receipts.

### From Shared Obstacles to the Original Proof

Within each `topic`, [`synthesis.py`](skills/open-inquiry/scripts/synthesis.py) compares object, measure, quantifier, witness, assumptions, order of limits and scale. The researcher aligns notation and judges mathematical meaning. `obstacles` groups matching requirements across distinct routes. Repeated uses on one route count once. `connections` prioritizes results recorded after a route was parked. Empirical observations, conjectures, refuted statements and scope mismatches appear separately.

For example, two existence proofs can select different components while the application requires one component satisfying both properties. Distinct `witness` labels expose the gap. Even when all seven labels agree, substitute into the first failed line and check each remaining hypothesis before recording a derivation. See [Research Memory](skills/open-inquiry/references/memory.md).

### Local Refinements & Global Progress

Each save can record one `progress` event per `need`. Distinguish direct resolution, structural change, exclusion of a counterexample family, conditional progress and technical refinement. `strategy` examines the last three recorded changes. After three technical refinements without a declared threshold crossing, ask what would remain open even with a sharp lemma. If the same information keeps disappearing, change the representation and derive the map back to the original problem. Exact rational comparisons flag both gains and losses at a stated threshold. The researcher decides whether to continue and how much to spend based on [what the next test can distinguish](skills/open-inquiry/references/strategy.md) and the remaining budget.

---

## Exploration Heuristics, Backward Estimation & Budget Scheduling

To counter homogeneous retry loops and uncalibrated extensions, the research reference modules standardize exploration, obstruction recovery, testing, and deepening:

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TB
    subgraph S1["Exploration & Pivot"]
        direction LR
        M1["Lock Quantifiers"]:::auth --> M2["Free Params & Duals"]:::agent --> M3["Stall: Backward Bound"]:::gate
    end
    subgraph S2["Deepening, Stress-Tests & Delivery"]
        direction LR
        M4["Cold Audit & Deepen"]:::kern --> M5["Deletion & Precedent"]:::kern --> M6["A / B / C Delivery"]:::ok
    end
    S1 -->|"Passes Discriminating Test"| S2
    style S1 fill:#f8fafc,stroke:#94a3b8,stroke-width:1.5px,color:#0f172a
    style S2 fill:#f8fafc,stroke:#6ee7b7,stroke-width:1.5px,color:#064e3b
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

- **Framing & structural discovery ([`scoping.md`](skills/open-inquiry/references/scoping.md), [`theory.md`](skills/open-inquiry/references/theory.md), [`discovery.md`](skills/open-inquiry/references/discovery.md))**: Record exact domains, quantifiers, limit orders, and settlement criteria in `problem-card.md`. Vary unfixed degrees of freedom left open by hard constraints, switch representations or duals when direct algebra stalls, and strip domain nouns to locate transferable cross-field theorems after checking every hypothesis.
- **Backward estimation & route stitching ([`persistence.md`](skills/open-inquiry/references/persistence.md))**: Preserve valid partial bounds and isolate the earliest step that loses control. When a uniform bound resists proof, inspect every downstream call site to check whether the application truly takes a supremum over growing state families or only evaluates fixed matrix elements already established; when two partial branches yield complementary bounds and constructions, align conventions and substitute one into the other's gap.
- **Evidence tiers & value-gated deepening ([`tests.md`](skills/open-inquiry/references/tests.md), [`deepening.md`](skills/open-inquiry/references/deepening.md))**: Separate **Explore** sweeps, **Discriminate** unseen-regime predictions, and **Confirm** full-domain proofs. Once a primary claim is settled and saved, evaluate whether mechanism, rigidity, classification, or realization warrants additional net budget, recording extensions as distinct claims.
- **Net-budget route scheduling ([`continuity.py`](skills/open-inquiry/scripts/continuity.py))**: `focus.json` computes net exploration capacity `max(0, cap - spent - reserve)`, labels over-budget routes `HOLD`, prioritizes `obligation` items, and—when probability $p$, outcome values $(V_{\text{yes}}, V_{\text{no}})$, and cost $c$ are provided—ranks routes by expected information per unit cost:

$$
\text{Score} = \frac{p V_{\text{yes}} + (1 - p) V_{\text{no}}}{c}
$$

preserving author ordering whenever quantitative estimates are omitted.

---

## Frozen Coverage Audits, Blind Rebuild Isolation & Orthogonal States

When `packets` is enabled under a `campaign` route, [`review.py`](skills/open-inquiry/scripts/review.py) mitigates coverage omissions and confirmation bias via independent inventories and physical packet isolation:

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    Step1["1. Two-Way Coverage (scope vs claims)"]:::kern --> Step2["2. freeze Content Snapshot"]:::kern
    Step2 --> R1["builder / critic"]:::agent
    Step2 --> R2["rebuild Blind"]:::auth
    Step2 --> R3["recompute"]:::agent
    R1 & R2 & R3 --> Step3{{"3. Non-Self Adjudication"}}:::gate
    Step3 --> Step4(["4. release verify & Pack"]):::ok
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

- **Two-way set coverage**: `audit coverage --inventory` cross-checks `inquiry/scope.json` globs against `claims.json`, reporting `unmapped` disk files, `linked_without_independent_basis` files, and settled `outside_review` evidence/prose (which blocks final verification).
- **Frozen snapshots & blind packets**: `freeze` writes declared inputs into the content-addressed store and seals the manifest; `audit plan --agents N` partitions work greedily by byte length. For `rebuild` slots, original proof files are physically excluded and replaced by clean `blind_inputs` problem prompts.
- **Identity separation & single-hop carry**: `submit` pins receipt digests and blocks reviewer identity reuse across slots; `reconcile` blocks self-adjudication of `OBJECT` findings. Across revision rounds, `audit carry` allows single-hop reuse of unchanged direct checks only (no chained carry; blind rebuilds and prior objections require fresh review), and `release pack` exports only whitelisted `deliver` outputs.

At project closeout, goal tiers and status dimensions remain orthogonal:

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TB
    subgraph Goals["Three-Tier Goal Separation"]
        direction LR
        G1["target Original"]:::auth --- G2["active_target Lemma"]:::agent --- G3["paper Mainline"]:::ok
    end
    subgraph Ortho["Orthogonal State Dimensions"]
        direction LR
        O1["research Verdict"]:::kern --- O2["audit Review"]:::kern --- O3["delivery Handoff"]:::ok
    end
    Goals -->|"Tracked Independently"| Ortho
    style Goals fill:#f8fafc,stroke:#818cf8,stroke-width:1.5px,color:#1e1b4b
    style Ortho fill:#f8fafc,stroke:#6ee7b7,stroke-width:1.5px,color:#064e3b
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

Because `research` verdict is independent of `final_review` and `delivery`, an open problem that reaches its reserve can complete `research: OPEN` + `delivery: VERIFIED` cleanly once a concrete `stop_reason` records what has been excluded and where the first remaining gap lies.

### Independent Review Followed by a Stronger Result

Ask the critic to try to break the proof first. Pin the verdict for every item before asking where the argument loses information. `audit strengthen` requires a signed `campaign` with `packets`, a verified round and `ACCEPTED` findings throughout the selected critic slot. Freezing review inputs fixes a version. A freeze on exploration rules out additional research.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    A(["Frozen Review Inputs"]):::auth --> B["Independent Critique & Receipt"]:::kern
    B --> C{{"Round Verified & Critic Accepted?"}}:::gate
    C -->|"No"| D["Resolve or Revise"]:::hold
    C -->|"Yes"| E{{"Authority & Budget Remain?"}}:::gate
    E -->|"No"| F(["Retain Original Verdict"]):::ok
    E -->|"Yes"| G["Preview One Extension"]:::kern
    G -->|"Confirm live mandate"| H["Write a Separate Derivation"]:::agent
    H -->|"No gain"| F
    H -->|"Candidate"| I["New Round · Different Reviewer"]:::agent
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

The [preview command](RELEASE.md) checks the receipt digest, reviewed source, proposed next reviewer and stated available budget. It returns `PROPOSAL_ONLY`. Confirm current authority and actual spend. Choose one goal, such as dropping an assumption, improving a bound, shortening the proof or extending its range. The original critic becomes the author of the new argument. Store it separately for a different reviewer in a fresh round. A failed extension leaves the original receipt intact while its inputs remain unchanged.

---

## Mainline Selection, Precedent Reduction & Three-Track Publishing

To address bloated drafts, defensive writing, and shallow novelty comparisons, the writing and delivery layer connects four components:

- **Mainline deletion test ([`mainline.md`](skills/open-inquiry/references/mainline.md))**: When a newly established result or application explains more than the original framing, compare alternative openings by the assumptions each requires; test each section by asking where a specialist reader would misread the argument if it were deleted, archive independent side theorems with their evidence, and sweep titles, captions, and open questions for stale assertions.
- **Precedent reduction ([`novelty.md`](skills/open-inquiry/references/novelty.md))**: Select the strongest nearby primary paper, align conventions, normalizations, and limit orders, and attempt to derive the new result directly. If reducible, credit overlap and narrow the claim; otherwise, the first step resisting reduction defines the genuine increment.
- **Modular anti-defensive writing ([`writing.md`](skills/open-inquiry/references/writing.md))**: Defines cognitive handoffs across sections and bans seven defensive LLM habits (preemptive retractions, unasked-objection strawmen, generic caveat lists, workflow label leakage, throat-clearing openers, mechanical antithesis, and choppy walls), placing domain conditions directly in grammatical subjects and capping limitations at 2–3 consequential boundaries.
- **Three delivery tracks & offline PDF checks**:
  - **Option A — Discussion PDF ([`render_pdf.py`](skills/open-inquiry/scripts/render_pdf.py))**: Compiles Markdown + KaTeX offline at US Letter (`496.8 pt` measure), verifying live DOM bounding boxes to block horizontal overflow and equation-number collisions before stamping footers, checking embedded font programs (`Calibri`, `DengXian`, `KaTeX`), and supporting 108 dpi page-by-page pixel hash checks (`guide/build.py --check`).
  - **Option B — Journal Letter & LaTeX ([`profiles/Letter.md`](skills/open-inquiry/profiles/Letter.md))**: Covers Page-1 accessibility, column-width vector figure inspection, citation-role checks, and an independently readable Supplemental Material opening with a **Claim-to-Proof Index**.
  - **Option C — Literature Positioning Dossier PDF ([`profiles/Positioning.md`](skills/open-inquiry/profiles/Positioning.md))**: Produces a seven-module post-audit dossier (P1–P7) anchored by **P3 vector Prior-Art Route Mind-Maps + Stopping-Line Matrices**, obstruction anatomy, **P5 4-Tier Precedent-vs-New Visual Maps + Audit Tables**, and tough referee Q&A, deliverable standalone or alongside a main paper.
