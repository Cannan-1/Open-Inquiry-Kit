# Formalize Claims, Sources, and Discriminating Theory

## When to Load

Load this module when:
- Turning a prose question into a formal quantified statement;
- Running a bounded exploratory derivation to uncover a new mathematical structure or candidate mechanism;
- Checking whether an external theorem or prior proof applies to your local object;
- Distinguishing exact equality/attainment from asymptotic approximation; or
- Designing a probe when two candidate explanations agree on your current observable.

## 1. Pin Down Quantifiers, Limits, and Equality

1. **Write one exact quantified sentence**: Explicitly separate constants fixed *within each instance* from constants *uniform over the whole object family*, and specify the exact order of limits, scalings, or differentiations.
2. **Audit class membership before measuring violation**: For any candidate counterexample, verify every admissibility constraint (positivity, symmetry, domain, complexity/resource restriction, normalization) *before* computing the target quantity.
3. **Separate exact equality from approaching equality**:
   - For **exact equality** (or exact attainment of a bound), identify the nullspace, constraint, or matched pair of inequalities that forces equality in a single admissible instance.
   - A sequence of instances approaching equality tests continuity or sharpness of an infimum/supremum; it produces an **equality witness** only if an admissible limit object exists, preserves every hypothesis, and converges in the target observable.

## 2. Verify Primary Literature and Map Hypotheses

1. **Read primary text, not secondary summaries**: Search both standard domain terms and equivalent mathematical/physical mechanisms. Inspect the exact theorem statement *and* its proof range; record paper version, section/equation locator, normalization, symmetry/regime sectors, and constant dependencies.
2. **Record unavailable texts as leads**: Never cite an unread source as verified proof support.
3. **Build an explicit assumption map** whenever importing an external theorem:
   - `External hypothesis` -> `Local object/fact` -> `Bridge proof needed` -> `Constant dependencies`
   - Any unproved bridge leaves the proof **unclosed (`OPEN`)**. Only when the complete proof is closed by explicitly adopting an additional hypothesis as an explicit assumption may the resulting claim be labeled **`CONDITIONAL`** (relative to the original statement).
4. **Use literature for tools as well as priority**: Look for transferable lemmas, inequalities, or constructions. Protect private/unpublished project text when querying external search engines.
5. **Self-contained problems**: A direct mathematical proof settles internal validity without a literature search; scope priority/novelty claims strictly to what was actually checked.

## 3. Bounded Structural Exploration & Degeneracy-Breaking Probes

1. **Bounded free derivation**: When no clear mechanism or candidate construction exists yet, allocate an explicit small time/step cap to freely derive reformulations, test ansatz families, or explore new mathematical structures. Once a concrete candidate emerges, switch to a discriminating test before committing larger resources.
2. **Choose a symmetry-breaking or degeneracy-breaking probe**: When two representations or hypotheses agree on a scalar/control check, pick an observable or test regime where they diverge—for example:
   - operator ordering, non-diagonal/phase or polarization response, symmetry/charge sector, ensemble, boundary condition, or scale (physics/math);
   - adversarial instance family, worst-case gadget, or edge-case input distribution (TCS/discrete math).
3. **Expand full observables in perturbative or asymptotic work**: Include normalization factors, background terms, boundary/contact terms, and parameter-dependent generators. Test the **combined** expression on an exact zero/control model where cancellations are forced by symmetry or identity (so sign errors cannot hide behind nonnegative terms).

## 4. Record Failed Routes Cleanly

- Keep exact equalities, inequalities, asymptotic estimates, and domain restrictions in separate claims.
- For every failed proof route, record the exact missing condition that would reopen it (e.g., a uniform tail estimate, a realizability/positivity construction, or a missing tightness reduction).

## Output Contract

Return in `inquiry/`: (1) the formal quantified statement, (2) any primary-source assumption-mapping table with locators, and (3) the discriminating observable, new structural candidate, or explicit gap preventing closure.
