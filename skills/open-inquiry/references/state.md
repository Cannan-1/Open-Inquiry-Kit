# Checkpoint State, Budget, and Crash Recovery

## When to Load

Load this module:
- At the start of a new inquiry (to write checkpoint 1);
- At the start of **every** resumed or new context (before choosing work or spending budget);
- Before launching a long or expensive calculation;
- After any discriminating test, audit verdict, or user amendment changes a claim or authorization;
- Before pausing or handing off deliverables.

For long derivations, split checkpoints at recoverable intermediate lemmas. Store detailed proofs, scripts, and raw data in ordinary project files (`inquiry/`, `deliverables/`), not stuffed inside JSON strings.

## 1. Checkpoint Schema

Each checkpoint requires non-empty UTF-8 strings for 9 fields plus a non-empty `evidence` list of existing relative project paths (template bundled in `assets/draft.template.json`):

| Field | What to record |
|---|---|
| `problem` | Exact question currently being settled (including domain/quantifiers). |
| `authorization` | Active user authorization, superseding amendments, and local evidence path. |
| `assumptions` | Hard conditions, conventions, and explicit extra assumptions. |
| `status` | Current claim statuses using the controlled vocabulary (`OPEN`, `PROVED`, `CONDITIONAL`, etc.). |
| `obstacle` | Sharpest open bottleneck (or `"none observed"` when closed). |
| `failed` | Ruled-out claims/routes and re-entry conditions (or `"none observed"`). |
| `jobs` | Live/background jobs and handles (or `"none observed"`). |
| `budget` | Original budget origin, spent/remaining balance or last observed meter + timestamp, delivery reserve, and deadline. |
| `next` | Single concrete next discriminating action (or bounded exploratory derivation with explicit cap). |
| `evidence` | Array of existing relative project file paths (at least `problem-card.md` plus current proof/raw data/amendment). |

Use `"none observed"` for a known absence and `"unknown"` for missing information.

## 2. Journal CLI Commands

Run from the project root (replace `.agents/skills/open-inquiry` if installed under another target directory):

```bash
# Check current state and recovery_state safely (works even before checkpoint 1)
python3 .agents/skills/open-inquiry/scripts/journal.py --root . status

# Save a checkpoint via stdin (preferred: avoids leaving a stray draft.json in root)
python3 .agents/skills/open-inquiry/scripts/journal.py --root . save - --base 0 <<'EOF'
{
  "problem": "...",
  "authorization": "...",
  "assumptions": "...",
  "status": "OPEN",
  "obstacle": "...",
  "failed": "none observed",
  "jobs": "none observed",
  "budget": "...",
  "next": "...",
  "evidence": ["problem-card.md"]
}
EOF

# Verify newest checkpoint integrity & STATE.md match
python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify

# Check live working-tree divergence and post-checkpoint files
python3 .agents/skills/open-inquiry/scripts/journal.py --root . inspect

# Repair a missing or stale .research-journal/STATE.md index (never touches working files)
python3 .agents/skills/open-inquiry/scripts/journal.py --root . restore

# After resolving RECOVERY_PENDING_CONFIRMATION (re-confirmed authorization, budget, and next)
python3 .agents/skills/open-inquiry/scripts/journal.py --root . save - --base <N> --confirm-recovery < confirmed-draft.json
```

- Always pass `--base <current_sequence>` using the sequence printed by the previous `save`/`verify`/`status`.
- **Large files**: Files up to `10 MiB` (configurable via `--max-inline-mb`) are archived byte-for-byte in `.research-journal/objects/`. Larger evidence files (or runs with `--hash-only`) are stream-hashed and recorded by path, byte size, and SHA-256 without duplicating huge binaries.

## 3. What `verify` Actually Checks (and Does Not Check)

- **`verify` DOES check**:
  1. That the highest-numbered record in `.research-journal/records/` is intact, with **no newer damaged/unconfirmed checkpoints** ahead of it (if newer damage exists, `verify` fails with `RECOVERY_PENDING_CONFIRMATION`);
  2. That the newest record's canonical JSON matches its envelope `sha256` and filename sequence number;
  3. That every `inline` evidence entry in that newest record exists under `.research-journal/objects/<sha256>` and matches its archived SHA-256 (and every `hash-only` entry has valid digest and size metadata);
  4. That `.research-journal/STATE.md` exists and matches the exact byte rendering of that newest valid record.
- **`verify` does NOT check**:
  1. Live working-tree files against archived hashes (run **`inspect`** to detect modified/missing live files and post-checkpoint files);
  2. Older historical records below the newest valid checkpoint;
  3. Scientific validity of proofs, live external API/quota balances, or authentication against a malicious local writer.

## 4. Mandatory Recovery Checklist & Authorization-Rollback Protection

Execute in order **before** deciding work or spending resources:

1. Run `status` and `verify`. If `STATE.md` is missing or stale, run `restore` then re-check `status` and `verify`.
2. **If `status` or `restore` reports `RECOVERY_PENDING_CONFIRMATION`** (because the newest checkpoint record or one of its archived evidence blobs was damaged):
   - Older intact **scientific evidence** from checkpoint `N` remains readable in `STATE.md`.
   - **STOP — NEVER auto-resume older `authorization`, `budget`, or `next` from checkpoint `N`**: a damaged newer checkpoint may have contained a superseding scope change, deadline, cancellation, or spent budget. `STATE.md` explicitly marks those three control fields `[SUSPENDED — RECOVERY_PENDING_CONFIRMATION]`, `verify` continues to fail, and plain `save` is blocked.
   - Run `inspect`, inspect `git status`, `problem-card.md`, `UPDATE.md`, active jobs, and actual spend records. If live authorization or remaining budget cannot be confirmed unambiguously, **ask the author** before proceeding.
   - Once live `authorization`, `budget`, and `next` are freshly confirmed, save a new checkpoint with `--base <N> --confirm-recovery` (which preserves the damaged record on disk and logs `recovered_from_damage` in the new checkpoint), then run `verify`.
3. When `recovery_state: CLEAN`, read `.research-journal/STATE.md`, run `inspect`, and independently check `git status`, live/background job handles, new user amendments (`UPDATE.md` or newer user messages), and the latest budget meter + timestamp.
4. **Re-admit post-checkpoint artifacts carefully**: File modification timestamps are leads, not authorizations. Preserve significant post-checkpoint work, verify it on its own evidence, and record conflicts explicitly.

## 5. Hard Safety & Budget Rules

- **NEVER** overwrite a modified working file with archived bytes from `.research-journal/objects/` without asking the author first.
- **NEVER** treat a new session, crashed job, or stale usage meter as fresh budget. Always calculate remaining spend and delivery reserve against the **original** authorized budget.
- If proposed work cannot be bounded within remaining budget (excluding reserve), switch to cheaper authorized work or stop at the reserve and deliver.
- Reconnect to paid or subscription compute/sessions only when explicitly authorized.
- **Threat model**: This POSIX journal detects crashes, partial writes, concurrent save races, and accidental corruption; it cannot authenticate a malicious writer or recover unwritten thoughts.
