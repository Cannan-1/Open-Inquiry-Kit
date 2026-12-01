#!/usr/bin/env python3
"""Exercise journal interruption, authorization-rollback protection, v2 features, and installer safety."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "skills/open-inquiry/scripts/journal.py"
INSTALLER = REPO_ROOT / "install.py"


def run_cli(cli, *args, succeeds=True, input_text=None):
    result = subprocess.run(cli + list(args), input=input_text, capture_output=True, text=True)
    assert (result.returncode == 0) == succeeds, (args, result.stdout, result.stderr)
    return result


def example_draft(**overrides):
    draft = dict(
        problem="A test problem",
        authorization="Local test authorization",
        assumptions="Test assumptions",
        status="OPEN",
        obstacle="none observed",
        failed="none observed",
        jobs="none observed",
        budget="Test budget",
        next="Test next step",
        evidence=["proof.md"],
    )
    draft.update(overrides)
    return draft


def test_invalid_drafts_and_nonfinite_inline_limit():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "proof.md").write_text("proof\n", encoding="utf-8")
        cli = [sys.executable, str(SCRIPT), "--root", str(root)]

        for payload in ("[]", "null", '"text"'):
            result = run_cli(cli, "save", "-", "--base", "0", succeeds=False, input_text=payload)
            assert "draft must be a JSON object" in result.stderr, (payload, result.stderr)
            assert "Traceback" not in result.stderr, result.stderr

        result = run_cli(
            cli, "save", "-", "--base", "0", "--max-inline-mb", "inf",
            succeeds=False, input_text=json.dumps(example_draft()),
        )
        assert "--max-inline-mb must be a finite number" in result.stderr, result.stderr
        assert "Traceback" not in result.stderr, result.stderr

        run_cli(cli, "save", "-", "--base", "0", input_text=json.dumps(example_draft()))
        run_cli(cli, "verify")


def test_uninitialized_journal_errors_are_readable():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        cli = [sys.executable, str(SCRIPT), "--root", str(root)]
        for command, message in (
            ("verify", "empty journal"),
            ("inspect", "empty journal"),
            ("restore", "no checkpoint to restore"),
        ):
            result = run_cli(cli, command, succeeds=False)
            assert message in result.stderr, (command, result.stderr)
            assert "Traceback" not in result.stderr, result.stderr


def test_noncanonical_record_files_do_not_block_saves():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "proof.md").write_text("proof\n", encoding="utf-8")
        cli = [sys.executable, str(SCRIPT), "--root", str(root)]
        draft = json.dumps(example_draft())

        run_cli(cli, "save", "-", "--base", "0", input_text=draft)
        records = root / ".research-journal" / "records"
        (records / "1abc.json").write_text("{}", encoding="utf-8")

        status = run_cli(cli, "status").stdout
        assert "recovery_state: CLEAN" in status and "sequence: 1" in status, status
        run_cli(cli, "save", "-", "--base", "1", input_text=draft)
        assert run_cli(cli, "verify").stdout.split()[0] == "2"


def test_journal_recovery_and_authorization_rollback_guard():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        cli = [sys.executable, str(SCRIPT), "--root", str(root)]

        # 1. status works cleanly before checkpoint 1
        uninit = run_cli(cli, "status")
        assert uninit.stdout.strip() == "uninitialized", uninit.stdout

        proof = root / "proof.md"
        proof.write_text("Complete first proof module.\n", encoding="utf-8")
        draft_data = dict(
            problem="Fixed-state soft limit",
            status="OPEN",
            obstacle="Uniform derivative bridge not yet proved",
            next="Test the second ordering",
            authorization="local authorization v1 (original scope)",
            assumptions="see proof",
            failed="none observed",
            jobs="none observed",
            budget="10 runs total, 0 spent, 2 reserved",
            evidence=["proof.md"],
        )
        (root / "draft.json").write_text(json.dumps(draft_data), encoding="utf-8")

        # 2. Save via file + verify + status
        run_cli(cli, "save", "draft.json", "--base", "0")
        first = run_cli(cli, "verify").stdout
        status_out = run_cli(cli, "status").stdout
        assert "recovery_state: CLEAN" in status_out and "sequence: 1" in status_out and "index: ok" in status_out, status_out

        journal = root / ".research-journal"
        state = journal / "STATE.md"
        proof.write_text("Independent resolution of the ordering.\n", encoding="utf-8")

        # 3. Crash after durable record write, before index publication
        inject = (
            "import argparse,os,runpy,sys; "
            "m=runpy.run_path(sys.argv[1]); "
            "f=m['run']; f.__globals__['publish_index']=lambda *_, **__: os._exit(73); "
            "f(argparse.Namespace(root=m['Path'](sys.argv[2]),command='save',"
            "draft=m['Path']('draft.json'),base=1,max_inline_mb=10.0,hash_only=False,confirm_recovery=False))"
        )
        interrupted = subprocess.run([sys.executable, "-c", inject, str(SCRIPT), str(root)])
        assert interrupted.returncode == 73
        run_cli(cli, "verify", succeeds=False)
        stale_status = run_cli(cli, "status").stdout
        assert "stale (run restore)" in stale_status, stale_status
        recovered = run_cli(cli, "restore").stdout
        assert recovered.split()[0] == "2" and "RECOVERY_PENDING_CONFIRMATION" not in recovered and recovered != first

        # 4. Truncated index recovery (no newer record damaged -> clean restore)
        state.write_bytes(b"partial")
        run_cli(cli, "verify", succeeds=False)
        assert run_cli(cli, "restore").stdout == recovered
        run_cli(cli, "verify")

        # 5. Concurrent writers lock + base guard
        writers = [
            subprocess.Popen(cli + ["save", "draft.json", "--base", "2"],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            for _ in range(2)
        ]
        for process in writers:
            process.communicate()
        assert sorted(p.returncode for p in writers) == [0, 1]
        assert run_cli(cli, "verify").stdout.split()[0] == "3"

        # 6. Fault injection A: newest checkpoint's archived evidence blob is corrupted
        # Checkpoint 4 records a superseding stricter authorization and spent budget.
        proof.write_text("A separate fourth result.\n", encoding="utf-8")
        draft4 = dict(
            draft_data,
            authorization="SUPERSEDING authorization v2: stop exploration and freeze",
            budget="10 runs total, 8 spent, 2 reserved (at reserve limit)",
            next="Deliver report only; do NOT run further exploration",
        )
        run_cli(cli, "save", "-", "--base", "3", input_text=json.dumps(draft4))
        record4 = json.loads((journal / "records/000000004.json").read_bytes())["record"]
        (journal / "objects" / record4["evidence"][0]["sha256"]).write_bytes(b"corrupt")

        # Verify fails and reports damaged checkpoint 4
        error = run_cli(cli, "verify", succeeds=False)
        assert "skipping damaged checkpoint 000000004.json" in error.stderr

        # Restore recovers checkpoint 3's scientific evidence ONLY, entering RECOVERY_PENDING_CONFIRMATION
        restored4 = run_cli(cli, "restore").stdout
        assert restored4.split()[0] == "3" and "RECOVERY_PENDING_CONFIRMATION" in restored4, restored4
        state_text = state.read_text(encoding="utf-8")
        assert "RECOVERY_PENDING_CONFIRMATION" in state_text
        assert "[SUSPENDED — RECOVERY_PENDING_CONFIRMATION]" in state_text
        assert "Archived Pre-Damage Reference (Checkpoint 3 — NOT ACTIVE)" in state_text
        # Checkpoint 3's scientific evidence list is preserved, while control fields are NOT active
        assert "## Evidence" in state_text and "proof.md" in state_text
        assert "## Authorization\n\nlocal authorization v1" not in state_text
        assert "## Budget\n\n10 runs total, 0 spent, 2 reserved" not in state_text
        assert "## Next\n\nTest the second ordering" not in state_text
        assert (journal / "records/000000004.json").is_file()

        # status reports pending confirmation and suspended control fields
        pending_status = run_cli(cli, "status").stdout
        assert "recovery_state: RECOVERY_PENDING_CONFIRMATION" in pending_status
        assert "authorization: SUSPENDED" in pending_status
        assert "budget: SUSPENDED" in pending_status
        assert "next: SUSPENDED" in pending_status

        # verify MUST still fail while recovery confirmation is pending
        pending_verify = run_cli(cli, "verify", succeeds=False)
        assert "RECOVERY_PENDING_CONFIRMATION" in pending_verify.stderr

        # inspect still works for workspace forensics and emits a clear warning
        pending_inspect = run_cli(cli, "inspect").stdout
        assert "WARNING: RECOVERY_PENDING_CONFIRMATION" in pending_inspect

        # Plain save without --confirm-recovery MUST be blocked (cannot silently resume old auth/budget)
        blocked = run_cli(cli, "save", "draft.json", "--base", "3", succeeds=False)
        assert "RECOVERY_PENDING_CONFIRMATION" in blocked.stderr
        run_cli(cli, "save", "draft.json", "--base", "1", succeeds=False)

        # 7. Confirmed recovery via stdin + hash-only large evidence + object self-healing
        big_data = root / "big.bin"
        big_data.write_bytes(b"A" * 2048)
        confirmed_draft = dict(
            draft4,
            status="PROVED",
            obstacle="none observed",
            authorization="Re-confirmed live authorization v2 after checkpoint 4 damage",
            budget="10 runs total, 8 spent, 2 reserved (re-confirmed)",
            next="Archive and deliver",
            evidence=["proof.md", "big.bin"],
        )
        saved5 = run_cli(
            cli, "save", "-", "--base", "3", "--max-inline-mb", "0.001", "--confirm-recovery",
            input_text=json.dumps(confirmed_draft),
        ).stdout
        assert saved5.split()[0] == "5", saved5
        rec5 = json.loads((journal / "records/000000005.json").read_bytes())["record"]
        assert rec5["recovered_from_damage"][0]["file"] == "000000004.json"
        big_entry = [e for e in rec5["evidence"] if e["path"] == "big.bin"][0]
        assert big_entry["stored"] == "hash-only" and big_entry["size"] == 2048
        assert not (journal / "objects" / big_entry["sha256"]).exists()
        # Now verify passes cleanly again and status is CLEAN
        run_cli(cli, "verify")
        clean_status = run_cli(cli, "status").stdout
        assert "recovery_state: CLEAN" in clean_status and "sequence: 5" in clean_status
        assert "## Recovery Audit" in state.read_text(encoding="utf-8")

        # 8. Fault injection B: newest checkpoint record JSON itself is corrupted/truncated
        big_data.write_bytes(b"B" * 2048)
        insp = run_cli(cli, "inspect").stdout
        assert "changed/missing evidence: big.bin" in insp, insp
        draft6 = dict(confirmed_draft, next="Final check before archive")
        saved6 = run_cli(
            cli, "save", "-", "--base", "5", "--max-inline-mb", "0.001",
            input_text=json.dumps(draft6),
        ).stdout
        assert saved6.split()[0] == "6", saved6
        (journal / "records/000000006.json").write_bytes(b"{truncated-json")

        run_cli(cli, "verify", succeeds=False)
        restored6 = run_cli(cli, "restore").stdout
        assert restored6.split()[0] == "5" and "RECOVERY_PENDING_CONFIRMATION" in restored6
        run_cli(cli, "verify", succeeds=False)
        run_cli(cli, "save", "-", "--base", "5", input_text=json.dumps(draft6), succeeds=False)
        saved7 = run_cli(
            cli, "save", "-", "--base", "5", "--max-inline-mb", "0.001", "--confirm-recovery",
            input_text=json.dumps(dict(draft6, authorization="Re-confirmed after truncated record 6")),
        ).stdout
        assert saved7.split()[0] == "7", saved7
        run_cli(cli, "verify")


def test_archived_v1_journals_backward_compatible():
    for rel in ("validation/transfer", "validation/onboarding", "validation/onboarding-retest"):
        target = REPO_ROOT / rel
        if (target / ".research-journal").is_dir():
            out = run_cli([sys.executable, str(SCRIPT), "--root", str(target)], "verify").stdout
            assert out.strip(), f"empty verify output for {rel}"


def test_installer():
    with TemporaryDirectory() as directory:
        proj = Path(directory) / "demo-inquiry"
        run_cli([sys.executable, str(INSTALLER), str(proj), "--with-card"])
        assert (proj / ".agents/skills/open-inquiry/SKILL.md").is_file()
        assert (proj / ".agents/skills/open-inquiry/assets/draft.template.json").is_file()
        assert (proj / ".agents/skills/open-inquiry/profiles/Letter.md").is_file()
        assert (proj / "problem-card.md").is_file()
        again = run_cli([sys.executable, str(INSTALLER), str(proj)]).stdout
        assert "Already up to date" in again
        skill = proj / ".agents/skills/open-inquiry/SKILL.md"
        skill.write_text(skill.read_text(encoding="utf-8") + "\nlocal edit\n", encoding="utf-8")
        run_cli([sys.executable, str(INSTALLER), str(proj)], succeeds=False)
        diff_out = run_cli([sys.executable, str(INSTALLER), str(proj), "--diff"]).stdout
        assert "~ SKILL.md (modified)" in diff_out, diff_out
        upg_out = run_cli([sys.executable, str(INSTALLER), str(proj), "--upgrade"]).stdout
        assert "Upgraded:" in upg_out, upg_out
        run_cli([sys.executable, str(INSTALLER), str(proj), "--target", ".claude/skills"])
        assert (proj / ".claude/skills/open-inquiry/SKILL.md").is_file()

        no_card_project = Path(directory) / "no-card"
        no_card_out = run_cli([sys.executable, str(INSTALLER), str(no_card_project)]).stdout
        assert "Create" in no_card_out, no_card_out
        assert not (no_card_project / "problem-card.md").exists()


def main():
    test_invalid_drafts_and_nonfinite_inline_limit()
    test_uninitialized_journal_errors_are_readable()
    test_noncanonical_record_files_do_not_block_saves()
    test_journal_recovery_and_authorization_rollback_guard()
    test_archived_v1_journals_backward_compatible()
    test_installer()
    print(
        "Input validation, uninitialized-journal errors, noncanonical record names, "
        "atomic recovery, authorization-rollback guard (corrupted evidence + truncated record), "
        "truncated index, competing writers, stale base, stdin save, hash-only large evidence, "
        "v1 journal backward compatibility, and installer: ALL PASSED."
    )


if __name__ == "__main__":
    main()
