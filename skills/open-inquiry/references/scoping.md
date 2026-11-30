# Scope a Broad Direction into a Problem Card

## When to Load

Load this module when the user provides a general topic, paper lead, rumor, or broad phenomenon without a finalized `problem-card.md`.

## Procedure

1. **Confirm a small scoping budget**: Keep scoping lightweight (literature verification + small sanity checks); do not launch heavy computation before a concrete question is approved.
2. **Trace leads back to primary sources**:
   - Locate the exact paper, version/revision, errata, and direct follow-up papers.
   - Search terms like `conjecture`, `remains open`, `we expect`, or `not known` are only entry points—verify exact definitions and hypotheses in context.
   - Report literature absence strictly as *"not found within this search as of [date]"*, never as a universal claim about the entire field.
3. **Identify genuine structural gaps**: Look for one of three concrete openings:
   - *Scope mismatch*: existing proof or numerics covers a finite size, special subclass, or specific parameter regime while the stated conclusion claims a wider class.
   - *Unproved equivalence*: nearby conditions (e.g., same phase/invariant, same low-order response, exact vanishing vs asymptotic smallness, average-case vs worst-case) have not been shown equivalent.
   - *Unfixed degrees of freedom*: quantities not constrained by the hypotheses (boundary conditions, interaction range/body-number, geometry, input distribution, or resource model) that can be varied controllably.
4. **Compare 2–4 concrete candidates** without fake numeric scores. For each candidate specify:
   - **Scientific value**: what changes under a positive vs negative answer.
   - **Precision**: exact object class, conventions, quantifiers, and order of limits.
   - **First discriminating entry**: the cheapest analytical limit, toy/zero model, controlled deformation, or finite check that separates live explanations.
   - **Budget fit**: what uncertainty can be resolved within the available resources even if the full question remains `OPEN`.
5. **Draft the recommended `problem-card.md`**: Populate the structure in `assets/problem-card.template.md` and highlight any red flags that justify pausing (ill-defined terms, inaccessible required data, mere restatement of a known theorem, or unclear significance of either outcome).

## Hard Rules

- **NEVER** presuppose that only a counterexample (or only a positive proof) is worth pursuing; preserve both directions until evidence discriminates them.
- **STOP** and wait for author approval of the problem card, hard conditions, and budget before transitioning into full autonomous execution.

## Output Contract

Deliver a short scoping memo comparing 2–4 candidates plus a ready-to-edit `problem-card.md` for the top recommendation.
