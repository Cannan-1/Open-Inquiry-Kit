# Project state, budget and recovery

Use for authorized project research. A writing-only request does not initialize a journal. Journal data describe earlier instructions. Reconcile them with the live user request. Keep a single writer and avoid parallel edits to evidence while saving.

## When to record

At first authorization, before a costly or long job, after a result or instruction that changes the next action, at recoverable intermediate lemmas and at handoff. Keep the derivation in `inquiry/`. Use one [decision note](../assets/frontier.template.md) for a substantial change when helpful. Do not create a trail of empty checkpoints for routine algebra.

## Save

Use [the draft](../assets/draft.template.json) as a starting point. Fill in nonempty strings for `problem`, `authorization`, `assumptions`, `status`, `obstacle`, `failed`, `jobs`, `budget` and `next`. List at least one existing project-relative file in `evidence`. Include the card, amendments and actual result files. Keep `status` to one exact label from the main skill. Use `audit` and `delivery` separately. Omitting them on older drafts defaults to `PENDING` and `WORKING`. Use `stop_reason` for an OPEN delivery. State why the strongest remaining alternative cannot currently close the gap.

Record the original budget, spent amount, remaining amount, reserve, deadline, meter source and timestamp where relevant. Record live job handles. A new session or failed run cannot reset a cap. Use “unknown” for missing facts. For linked propositions see [claim tracking](claims.md).

From the project directory run the following commands as appropriate, using the actual interpreter and installation path. On Windows `python` is usually appropriate. `save -` accepts a UTF-8 draft on stdin. A file works on both platforms.

```bash
python3 .agents/skills/open-inquiry/scripts/journal.py --root . status
python3 .agents/skills/open-inquiry/scripts/journal.py --root . save inquiry/draft.json --base 0
python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify
python3 .agents/skills/open-inquiry/scripts/journal.py --root . inspect
```

Use base 0 only for the first save. Then use the actual verified sequence. Save under the original budget. Files up to 10 MiB are archived by default. Larger files and `--hash-only` entries record only digest and size. Keep irreplaceable originals backed up separately. `--max-inline-mb` changes this threshold. A graph and its evidence are included automatically when present.

## Recover before spending

1. Run `status` and `verify`. Preserve any divergent evidence. For a missing or stale derived index, use `journal.py --root . restore` and check both commands again. Restore rewrites journal metadata only. Never overwrite a changed working file with archived bytes without approval.
2. If a newer record is missing, unreadable or has damaged archived evidence, surviving records and the high-water markers can reveal a rollback. Under `RECOVERY_PENDING_CONFIRMATION` earlier science remains historical. Its authorization, budget and next action are suspended. Run `inspect` after rebuilding the index. Check live files, author amendments, actual usage and active jobs. Reconfirm any uncertainty with the author. After fresh confirmation save an updated draft with `--base N --confirm-recovery`, using the reported fallback sequence N. Verify again. Never bypass a hold by deleting a marker. If no valid evidence survives or HEAD is unreadable, preserve the journal and reconcile from an independent backup and live authorization.
3. Even when clean, read `.research-journal/STATE.md` and run `inspect`. Check the live card, `UPDATE.md`, current messages, working changes, unrecorded files, jobs and meter independently. Modification time is a lead. Resolve disagreement before dependent work. Resume the best feasible step rather than blindly executing an obsolete plan.
4. Keep exploration outside the delivery reserve. If a proposed job no longer fits, do cheaper in-scope work or close at the reserve. External paid sessions require authorization.

## What the program checks

`verify` checks the newest recoverable record against its sequence and canonical digest, archived small-file bytes, large-file metadata and the rendered index. A visible newer loss prevents clean verification. `inspect` compares live evidence and lists files with recent timestamps. `claims.py check` checks the optional live graph. Check the argument, live authorization and remaining resources separately.

The journal uses a directory lock and fsync on POSIX, and a locked byte in `.writer.lock` on Windows, with flushed temporary files and same-directory replacement. Windows has no directory fsync here. HEAD records the largest known sequence. An older complete backup that also rolls back every marker cannot be detected locally. Legacy records remain readable. New saves use schema 3. Keep a separate backup of the project.
