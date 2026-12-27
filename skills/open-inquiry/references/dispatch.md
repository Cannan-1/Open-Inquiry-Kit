# Pre-Work Scale Dispatch & User Sign-Off

Resolve workflow scale with the user before starting substantial research (or before upgrading an active project to heavier governance). Skip for standalone edits, reviews or Option C positioning dossiers.

1. **Ask first.** When `inquiry.py route status` reports `UNROUTED`, briefly recommend a tier from the problem's scale, state what stays turned off, and wait for user confirmation:
   - **`compact` (default for short/medium tasks):** `problem-card.md` + [journal](state.md) + optional [schema 2](claims.md) DAG. Hard-disables `focus.json`, [schema 3](routes.md) quote receipts and [review packets](review.md) so context stays on derivations and tests.
   - **`campaign` (long-horizon or multi-agent work):** Enables only the user-selected subset of `focus` ([continuity](continuity.md)), `schema3` ([routes](routes.md)) and `packets` ([review](review.md)).
2. **Propose and sign.** From the project root:

```bash
python .agents/skills/open-inquiry/scripts/inquiry.py route propose --tier compact > inquiry/route-approval.json
# Or: --tier campaign --features journal,schema2,focus,schema3,packets
```

Never fill `signed_by` with an agent or placeholder name (`agent`, `assistant`, `auto`, `self`, `pending` are rejected). After the user confirms, record their name/handle in `signed_by` with `"decision": "APPROVED"` in `inquiry/route-approval.json`, then lock `inquiry/route.json`:

```bash
python .agents/skills/open-inquiry/scripts/inquiry.py route sign inquiry/route-approval.json
```

Include `"inquiry/route.json"` and `"inquiry/route-approval.json"` in checkpoint `evidence`. Re-propose in a fresh receipt file if `problem-card.md` or the tier changes.
