# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 41bd0ca3-89af-485c-851e-964790827e6b
Task: review

### Call 1

Command:
    ls .sdlc/work/298-landing-hardening .sdlc/work/298-landing-hardening/build .sdlc/work/298-landing-hardening/reviews/round-*; git log --oneline -8; git status --short
Exit: 0
Output:
    test.md
    verified.md
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
    c097e4cb The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_evidence_record.py
     M tests/test_factory_edits.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/298-landing-hardening/

### Call 2

Command:
    git diff plugins/factory/scripts/evidence.py; cat .sdlc/work/298-landing-hardening/build/round-2.md; cat .sdlc/work/298-landing-hardening/build/round-2.files; ls .sdlc/work/298-landing-hardening/runs; cat .sdlc/work/298-landing-hardening/decisions.md 2>/dev/null
Exit: 1
Output:
    89ba10d1f7752b5bbc3cf824ec7f1ce2e91f0f5ac22718ee3ecfee9c0910af0c  plugins/factory/scripts/factory.py
    b5eebf7254e25dc970737a6dd37a7560a077865f582f20f6baef1fa34c455195  plugins/factory/scripts/landing.py
    5060aa938082efc43fd87e225670dd116b31d824a742e1d77d22dd34c2535393  tests/test_evidence_record.py
    bf93ad87d809eb9ac27349d892dbee7b730c6c5473a2633309e0d4162b8b48c5  tests/test_factory_edits.py
    e81c339c779a2aafd42eb151037f8c2ac11d614ce2f6399954f779119a1adb26  tests/test_land.py
    7e579d69a3a404b1f0f3ba73342b55d38fd4c01785e9bf07bfd8bf7a357b495a  tests/test_train.py
    arbiter.sessions
    builder.sessions
    costs.jsonl
    held.md
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-writer.sessions
    step.md

### Call 3

Command:
    grep -n "unrecorded\|tampered\|^import\|^from\|^def \|_load\|spec_from" tests/test_evidence_record.py | head -90; grep -n "def _vouch\b\|def vouched\|RECORDS_LEDGER\b\|def _placeholders\|def _own_folder" -A3 plugins/factory/scripts/factory.py | head -60; grep -n "evidence\b.*_bind\|def _evidence\|evidence = " plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    4068:        lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
    4069-    except (OSError, UnicodeDecodeError, ValueError):
    4070-        return False
    4071-    for line in lines:
    --
    4203:        lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines() if where else []
    4204-    except (OSError, UnicodeDecodeError):
    4205-        return []
    4206-    found = []
    --
    4338:def _placeholders(text: str, root: Path) -> str:
    4339-    """`text` with the main checkout's root, then `root` when it lies elsewhere, written as
    4340-    `CLONE_MARK`, then the home directory as `HOME_MARK` and the temp directory as `TMP_MARK`: in
    4341-    that order, so a checkout under the home directory reads `<path-to-clone>/…`, never
    --
    4463:def _own_folder(text: str, name: str) -> str:
    4464-    """`text` with each citation of the change's own folder by its bare number, `work/NNN`,
    4465-    `work/NNN/…` or the glob `work/NNN*`, written as its full name `work/NNN-slug`, which the
    4466-    repo's own scan accepts in a committed record. Another change's number, a longer one and a
    158:evidence = _load_evidence()

### Call 4

Command:
    mkdir -p "$TMPDIR/b298r2" && cat > "$TMPDIR/b298r2/repro.py" <<'EOF'
    import importlib.util, subprocess, sys, tempfile
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("factory", Path(sys.argv[1]) / "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)
    ev = factory.evidence
    calls = [{"command": "./check.sh", "exit": 0, "why": None, "output": "ok"}]


    def fresh():
        root = Path(tempfile.mkdtemp(dir=sys.argv[2]))
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        folder = root / ".sdlc/work/008-x"
        (folder / "build").mkdir(parents=True)
        a, b = folder / "build/round-1.md", folder / "build/round-2.md"
        for r in (a, b):
            r.write_text("done\n", encoding="utf-8")
        return root, folder, folder / ev.UNRECORDED, a, b


    def show(label, root, folder, note, a, b):
        print(label, "| note:", repr(note.read_text()), "| vouched:", factory.vouched(root, folder, note))
        print("   round-1:", ev.unrecorded(root, folder, a))
        print("   round-2:", ev.unrecorded(root, folder, b))


    root, folder, note, a, b = fresh()
    ev._record_evidence(root, folder, a, "s1", "build", None)
    note.write_text("")
    show("truncated", root, folder, note, a, b)
    ev._record_evidence(root, folder, b, "s2", "build", calls)
    show("after round-2 recorded", root, folder, note, a, b)
    ev._record_evidence(root, folder, b, "s3", "build", None)
    show("after round-2 failed", root, folder, note, a, b)
    ev._record_evidence(root, folder, b, "s4", "build", calls)
    show("after round-2 recorded again", root, folder, note, a, b)
    EOF
    cd <path-to-clone>/.claude/worktrees/298-landing-hardening && PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python "$TMPDIR/b298r2/repro.py" "$PWD" "$TMPDIR/b298r2"
Exit: 0
Output:
    truncated | note: '' | vouched: False
       round-1: runs/unrecorded isn't a record the script wrote: remove it, then rerun
       round-2: runs/unrecorded isn't a record the script wrote: remove it, then rerun
    after round-2 recorded | note: '' | vouched: False
       round-1: runs/unrecorded isn't a record the script wrote: remove it, then rerun
       round-2: runs/unrecorded isn't a record the script wrote: remove it, then rerun
    after round-2 failed | note: 'build/round-2.md: the session gave no stream to read its calls from\n' | vouched: False
       round-1: runs/unrecorded isn't a record the script wrote: remove it, then rerun
       round-2: the session gave no stream to read its calls from
    after round-2 recorded again | note: '' | vouched: True
       round-1: None
       round-2: None

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run tests/test_evidence_record.py::test_an_unrecorded_note_with_a_line_deleted_is_a_stop tests/test_evidence_record.py::test_a_note_the_script_rewrote_is_still_read tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_land.py::test_a_fix_reads_an_untracked_list_it_didnt_write_as_none tests/test_land.py::test_conflict_markers_outside_a_train_keep_their_words tests/test_train.py::test_resolve_continue_refuses_when_status_cant_be_read tests/test_train.py::test_resolve_continue_reads_status_once tests/test_land.py::test_a_recover_line_in_backticks_counts_as_written tests/test_factory_edits.py::test_a_builder_that_deletes_an_unrecorded_line_is_stopped; git status --short
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed in 72.62s (0:01:12)
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_evidence_record.py
     M tests/test_factory_edits.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/298-landing-hardening/

### Call 6

Command:
    grep -n "def _record_evidence" -A45 plugins/factory/scripts/evidence.py
Exit: 0
Output:
    204-    is left: a reply with no record is a stop without it."""
    205-    path = folder / UNRECORDED
    206-    rel = target.relative_to(folder).as_posix()
    207-    try:
    208-        old = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    209-        lines = [line for line in old if not line.startswith(f"{rel}: ")]
    210-        trusted = (
    211-            not path.exists() or factory.vouched(root, folder, path) or (bool(old) and not lines)
    212-        )
    213-        if why is not None:
    214-            said = factory._own_folder(f"{rel}: {' '.join(why.split())}", folder.name)
    215-            lines.append(factory._placeholders(said, root))
    216-        if lines or path.is_file():
    217-            text = "".join(f"{line}\n" for line in lines)
    218-            if trusted:
    219-                with contextlib.suppress(OSError):
    220-                    factory._vouch(root, folder, path, text)
    221-            path.parent.mkdir(parents=True, exist_ok=True)
    222-            path.write_text(text, encoding="utf-8", newline="\n")
    223-    except (OSError, UnicodeDecodeError):

### Call 7

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python "$TMPDIR/b298r2/repro.py" "$PWD" "$TMPDIR/b298r2"
Exit: 0
Output:
    truncated | note: '' | vouched: False
       round-1: runs/unrecorded isn't a record the script wrote: remove it, then rerun
       round-2: runs/unrecorded isn't a record the script wrote: remove it, then rerun
    after round-2 recorded | note: '' | vouched: False
       round-1: runs/unrecorded isn't a record the script wrote: remove it, then rerun
       round-2: runs/unrecorded isn't a record the script wrote: remove it, then rerun
    after round-2 failed | note: 'build/round-2.md: the session gave no stream to read its calls from\n' | vouched: False
       round-1: runs/unrecorded isn't a record the script wrote: remove it, then rerun
       round-2: the session gave no stream to read its calls from
    after round-2 recorded again | note: '' | vouched: True
       round-1: None
       round-2: None

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run tests/test_evidence_record.py::test_an_unrecorded_note_with_a_line_deleted_is_a_stop tests/test_evidence_record.py::test_a_note_the_script_rewrote_is_still_read tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_land.py::test_a_fix_reads_an_untracked_list_it_didnt_write_as_none tests/test_land.py::test_conflict_markers_outside_a_train_keep_their_words tests/test_train.py::test_resolve_continue_refuses_when_status_cant_be_read tests/test_train.py::test_resolve_continue_reads_status_once tests/test_land.py::test_a_recover_line_in_backticks_counts_as_written tests/test_factory_edits.py::test_a_builder_that_deletes_an_unrecorded_line_is_stopped
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed in 57.75s

