# Open Inquiry Kit 3.3.0 — Operations & Upgrade Guide

28 December 2026 · [Technical Principles](ARCHITECTURE.md) · [中文长任务手册](guide/长任务与复核.md) · [Validation](VALIDATION.md) · [Changelog](CHANGELOG.md)

This reference collects the practical CLI commands for scale routing, multi-session continuation, upgrading existing workspaces, dual-track claim checks, and opt-in campaign audits.

The bundled FQH showcase (`showcase/fqh-letter/final-letter/`) ships the author's 2026-12-27 edition, retitled "Range of the q^6 Coefficient of the Guiding-Center Structure Factor in the Laughlin Phase": a 6-page Letter (`main.pdf`) and the expanded 50-page Supplemental Material (`supplement.pdf`), compiled PDFs only.

---

## Pre-Work Scale Dispatch (`compact` vs. `campaign`)

Before beginning substantial derivations on a new project, choose whether the task belongs on **`compact`** (default for single-session or medium problems) or **`campaign`** (multi-session open problems, multiple proof routes, or multi-reviewer blind audits). Generate a proposal bound to `problem-card.md` and lock it after user approval:

```bash
python3 .agents/skills/open-inquiry/scripts/inquiry.py route propose --tier compact > inquiry/route-approval.json
# After the user sets "decision": "APPROVED" and their name in "signed_by":
python3 .agents/skills/open-inquiry/scripts/inquiry.py route sign inquiry/route-approval.json
python3 .agents/skills/open-inquiry/scripts/inquiry.py route status
```

A signed `compact` route enables `problem-card.md`, atomic checkpoints, and optional Schema 2 dependency checks while blocking Schema 3 quote receipts and `review.py` packet commands in code. Standalone edits, reviews, and Option C positioning dossiers skip routing and journals altogether. See [dispatch](skills/open-inquiry/references/dispatch.md).

---

## Resuming Across Sessions

From an installed project root, run a read-only check before spending new budget:

```bash
python3 .agents/skills/open-inquiry/scripts/inquiry.py brief
```

`brief` reports the last verified gap, live workspace changes, signed route, and remaining budget without mutating files. Repeated checkpoints on the same `active_target` with shifting obstacles trigger a focus-drift warning. Under a `campaign` route, an optional [focus note](skills/open-inquiry/assets/focus.template.json) tracks curated results and marks candidate branches `FITS` or `HOLD` against net research budget. See [continuity](skills/open-inquiry/references/continuity.md).

---

## Selecting Results & Revisiting Paused Routes

Both tiers use the same checkpoint draft. A 3.2 project can resume immediately. Keep the signed route, evidence and journal objects together. Use the 3.3 writer once you start adding selections. An older writer would drop fields it does not understand.

```bash
python3 .agents/skills/open-inquiry/scripts/inquiry.py memory
python3 .agents/skills/open-inquiry/scripts/inquiry.py obstacles
python3 .agents/skills/open-inquiry/scripts/inquiry.py connections
python3 .agents/skills/open-inquiry/scripts/inquiry.py strategy
```

At the first meaningful change, add a small `memory_delta` to the [draft](skills/open-inquiry/assets/draft.template.json). Here is one unkeyed result. Add its actual source to `evidence` before saving. Omit `memory_delta` on ordinary saves and keep listing active sources. A signed route and its receipt are included automatically.

```json
{
  "memory_delta": [{
    "kind": "offer", "id": "series", "route": "sum", "main": true,
    "text": "The weighted series converges absolutely.",
    "premises": "S(R) is nonnegative and at most C R^(4/3) uniformly for positive integers R.",
    "basis": "conditional", "effect": "Only the uniform bound remains to prove.",
    "sources": ["inquiry/series.md"]
  }]
}
```

To connect routes, adapt the [two-use example](skills/open-inquiry/assets/memory.example.json). Capture the first two needs at one checkpoint. Add the offer and progress event at a later save. `connections` flags the paused sum, and `strategy` reports the strict threshold crossing. Check the proof in each application. Scope or evidence changes require a fresh selection. See [Memory](skills/open-inquiry/references/memory.md) and [Strategy](skills/open-inquiry/references/strategy.md).

---

## Selecting the Paper's Mainline & Testing Novelty

Keep the original target and hard constraints fixed across every tactical pivot. When a side finding or closed application explains more than the chronological starting point, try opening the draft with it and compare what each version asks the reader to assume.

- **Deletion test ([mainline.md](skills/open-inquiry/references/mainline.md))**: Remove a candidate passage and ask where a specialist reader would now form a false inference; sweep titles, captions, and open questions so omitted detours leave no stale assertions.
- **Precedent reduction ([novelty.md](skills/open-inquiry/references/novelty.md))**: Align notation and limits with the strongest nearby primary paper and attempt to derive your theorem directly. The first step where reduction fails defines the real contribution.

---

## Upgrading an Existing Project

Inspect differences from the extracted kit and back up any custom skill edits before replacing `.agents/skills/open-inquiry/`:

```bash
python3 install.py ../my-inquiry --diff
python3 install.py ../my-inquiry --upgrade
```

Back up the project folder first, then run `journal.py --root . status`, `verify`, and `inspect` ([state](skills/open-inquiry/references/state.md)) to clear any `RECOVERY_PENDING_CONFIRMATION` hold before new work. Existing problem cards, journals, drafts, and claim graphs remain untouched. New saves write journal Schema 4—locking the original target's `{id, statement, assumptions}` while allowing `active_target` to move across helper lemmas. Versionless legacy graphs remain readable; run `claims.py check --strict` on a copy before migrating to `"schema": 2`. If the author explicitly revises the original question, document the prior scope, new scope, reason, and authorization in a local text file and pass `--amend-target inquiry/amendment.md` on the next `journal.py save`.

---

## Schema 2 Conditional Lemmas & Dual-Track Presentation

The [conditional-claim example](examples/conditional-claim.json) proves `x > 0` given `x > 1` in `L`, proves `x > 1` from `x = 2` in `A`, and discharges the extra premise in `Q` via `"uses": {"L": {"via": {"x > 1": "A"}}}`. Copy it to `inquiry/claims.json` in a test workspace, create `inquiry/proof.md` and `deliverables/note.md`, and bind both tracks:

```bash
python3 .agents/skills/open-inquiry/scripts/claims.py ack L A Q
python3 .agents/skills/open-inquiry/scripts/claims.py ack-presentation
python3 .agents/skills/open-inquiry/scripts/claims.py check --delivery
```

Polishing wording in `deliverables/note.md` touches only the presentation track (`ack-presentation`), keeping theorem digests `L`, `A`, and `Q` intact. Editing `inquiry/proof.md` invalidates both dependent claims and delivery readiness. See [claims](skills/open-inquiry/references/claims.md).

---

## Campaign Tools: Schema 3 Routes & Frozen Packet Audits

When enabled under a user-signed `campaign` route:
- **Schema 3 proof routes ([routes.md](skills/open-inquiry/references/routes.md))**: Preview migration on a copy with `claims.py convert`. Direct consumers always recheck a changed proof; a single-path consumer that names all parent `exports` in `consumes` and verifies verbatim excerpts (`quote` + `why`) halts further downstream invalidation when its own external contract holds steady. See the [two-proof example](skills/open-inquiry/assets/paths.example.json).
- **Frozen multi-role packets ([review.md](skills/open-inquiry/references/review.md))**: Inventory proofs, appendices, constants, and exports in [`inquiry/scope.json`](skills/open-inquiry/assets/scope.template.json), check two-way coverage (`inquiry.py audit coverage --inventory`), freeze a named round (`inquiry.py --round r1 freeze`), allocate isolated packets (`audit plan --agents 3`), submit receipts, adjudicate objections without self-approval (`audit reconcile`), and export verified deliverables (`release verify` / `release pack`).

## After the Independent Verdict

For authorized follow-up research, leave the accepted critic receipt untouched. Prepare a separate request using the [review example](skills/open-inquiry/references/review.md) and the digest from `audit submit`. This requires a signed campaign with packets, a current checkpoint, a verified round and net budget.

```bash
python3 .agents/skills/open-inquiry/scripts/inquiry.py --round r1 audit strengthen critic-1 --request inquiry/extension.json
```

The preview cannot launch a task or amend a receipt. Recheck the current mandate, stop conditions and shared budget. Keep new work outside the frozen inventory. Assign a different reviewer in a fresh round. A review-only task ends at the verdict.
