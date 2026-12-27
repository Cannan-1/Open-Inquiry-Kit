# Checkpoint and recovery

Confirm the user-signed [dispatch route](dispatch.md) (`compact` vs. `campaign`) and record authorization before substantial work, before expensive runs and at consequential changes or handoff. Keep derivations in `inquiry/`. One writer saves. Avoid concurrent edits to evidence. A standalone edit, positioning dossier or status inquiry needs no new checkpoint.

## Save

Start with the [draft](../assets/draft.template.json). Preserve `problem` verbatim. Fill all fields with nonempty text. Record authority and amendments, original budget, spend including failures, remaining amount, reserve, deadline, meter source, time and live job handles as applicable. Use “unknown” for missing facts. List existing project-relative evidence including the card, amendments and results. For `OPEN` with `DELIVERED`, add `stop_reason` explaining what the strongest alternative still lacks.

For a result, assumption or obstacle that changes a decision, include a [memory delta](memory.md) in this draft. Omit the field on routine saves. The journal includes a signed route and its separate approval automatically when present.

From the project root use the actual interpreter and installation path. Use base 0 only on the first save, then the latest verified sequence. A dash accepts UTF-8 JSON on stdin.

```bash
python .agents/skills/open-inquiry/scripts/journal.py --root . status
python .agents/skills/open-inquiry/scripts/journal.py --root . save inquiry/draft.json --base 0
python .agents/skills/open-inquiry/scripts/journal.py --root . verify
python .agents/skills/open-inquiry/scripts/journal.py --root . inspect
```

[Claims](claims.md) are optional. When present, save checks the original target's status and audit and archives graph files. When first linking a graph verify that its target matches the recorded problem. Later saves bind its id, statement and assumptions. Change the working lemma through `active_target`.

**Only for an explicit author revision**, record the earlier and revised goal, reason and authorization in a fresh local text file and append `--amend-target inquiry/amendment.md` to save. Keep earlier results scoped. A legacy hash-only graph cannot supply a readable anchor. Recover the original from backup for comparison or document the author's fresh confirmation with that flag.

## Resume before spending

1. Start with the [brief](continuity.md), then run `status` and `verify`. Preserve divergent files. For a missing or stale index, run `restore` and recheck. It rebuilds metadata only. Never replace user changes on recovery.
2. Under `RECOVERY_PENDING_CONFIRMATION` old authorization, budget and next action are suspended. Use `inspect` after rebuilding the index. Check the live card, `UPDATE.md`, current messages, files, jobs and actual spend. Reconfirm unresolved authority. Use the reported fallback base and `--confirm-recovery` on a fresh save, then verify. This flag cannot change the goal. Preserve an unreadable HEAD or a journal with no valid record and recover from independent backup.
3. Even if clean, use targeted reads of the index as needed. Inspect live changes and unrecorded work. Run `claims.py check` if tracked. Reconcile before acting. A new session never resets a cap.

`verify` checks the newest recoverable archive and index. `inspect` compares live bytes and lists recent files. Files above 10 MiB by default or saved with `--hash-only` retain metadata only, except amendment notes. Back up originals. A complete rollback of every marker is undetectable locally. Windows uses a byte lock and flushed replacements. POSIX also syncs directories.
