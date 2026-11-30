# Research Problem Card (Template)

> Instructions: Replace bracketed `[...]` placeholders with your open problem and remove unused hints. Leave the scientific verdict open—do not pre-commit to an expected answer.

## 1. Core Question & Primary Source
- **Question to answer**: [State the core claim in 1–3 sentences, e.g., over object class M satisfying conditions A and B, does quantity X obey a uniform upper/lower bound, or does claim P hold?]
- **Primary source** (if from literature): [Paper title / arXiv ID and version / exact theorem or equation number; write "Self-contained problem" otherwise]
- **Scientific significance**: [What changes in theory, modeling, or inference under a positive vs. negative answer?]

## 2. Hard Conditions & Exact Scope
- **Object / model class**: [e.g., all $n \ge 4$ symmetric positive-rate rings; or gapped local Hamiltonians with symmetry S; or all valid instances in a specified computational model]
- **Normalization, units & conventions**: [e.g., mean edge rate fixed to 1; energy/time units; asymptotic base]
- **Quantifiers & order of limits**: [Which constants are fixed per instance vs. uniform across the entire family? In what order are limits taken?]
- **Non-negotiable conditions**: [List conditions that the agent must NEVER relax without author approval]

## 3. Answer Criteria (Status Definitions)
- **`PROVED` requires**: [Complete deductive proof covering the entire authorized object class]
- **`REFUTED` requires**: [Explicit admissible counterexample retaining every hard condition while strictly violating the target claim]
- **`CONDITIONAL` vs. `OPEN`**: [Label `CONDITIONAL` **only** when a complete, closed proof has been finished under explicitly stated additional hypotheses; any unclosed proof **must** remain `OPEN` with the sharpest remaining obstruction stated]

## 4. Existing Materials & Known Leads
- **Verified special cases / local data**: [List existing project files such as `pilot.csv`, prior notes, or scripts—mark each as "verified" or "unverified"]
- **Failed routes**: [Summarize ruled-out approaches to avoid repeating them, or write "None"]
- **Optional first focus**: [Specify competing hypotheses to separate first, or let the agent choose / run a bounded exploratory derivation]

## 5. Budget & Permission Boundaries
- **Compute / usage cap**: [e.g., local CPU, at most 10 small runs with **2 reserved for verification/reproduction**; or explicit time/usage cap including audit & delivery reserve]
- **Allowed environment & network**: [e.g., this project directory only, local CPU only, no external network or modification of other projects; or public literature queries allowed without exposing private text]
- **Reserved for author decision**: [Relaxing hard conditions, extra budget, confirming recovery after checkpoint damage, external publication/submission]

## 6. Desired Deliverable
- **Format**: [e.g., 2–5 page standalone PDF with ≥1 scientific figure and reproduction command / Markdown technical report + proof notes / optional Letter author-reading edition via `profiles/Letter.md`]
- **Must include**: [Editable sources, raw data, reproduction entry point, independent audit & cold-read records, and final verified `.research-journal/STATE.md`]
