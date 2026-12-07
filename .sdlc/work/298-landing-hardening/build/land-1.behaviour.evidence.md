# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f9c51b4b-d000-4ca7-9cc1-3050604e67cc
Task: land-review

### Call 1

Command:
    git status --short | head; git log --oneline 4e8fa754fd610ad60ad49b9358e1e54023b42053..HEAD; git diff --stat 4e8fa754fd610ad60ad49b9358e1e54023b42053...HEAD; ls -R .sdlc/work/298-landing-hardening
Exit: 0
Output:
    test.md

    .sdlc/work/298-landing-hardening/runs:
    approver.sessions
    arbiter.sessions
    builder.sessions
    costs.jsonl
    held.md
    land-step.md
    land-times.jsonl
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

### Call 2

Command:
    cat .sdlc/work/298-landing-hardening/decisions.md .sdlc/work/298-landing-hardening/checks.md 2>&1; git diff 4e8fa754fd610ad60ad49b9358e1e54023b42053...HEAD -- plugins AGENTS.md
Exit: 0
Output:
     `runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    -session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the vouched answered
    +session changed `decisions.md`, `spec.md` or `runs/unrecorded`, a stop (`session_edits()`), and the
    +vouched answered
     and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
     clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
     `[park] exit` parks the change on the resource it names until a retry,
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index ca3c4475..1b72fcc7 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -550,9 +550,17 @@ round.
                                     record is, removed by the next attempt that isn't busy
       runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; written
                                     by hold, read by status and the board at plan or design
    -  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
    -                                session, WAS: its hash before and COPY: the copy of it as it was,
    -                                runs/<name>.<session>.before, offered only while it still holds
    ...
    </persisted-output>

### Call 3

Command:
    git diff 4e8fa754fd610ad60ad49b9358e1e54023b42053...HEAD -- tests | grep -E '^\+(def |@pytest)|^@@|^\+\+\+'; cat .sdlc/work/298-landing-hardening/reviews/round-2/behaviour.md; grep -n "def load\|^factory\|spec_from_file" tests/test_land.py | head; grep -n "def test_read_only_command\|def test_a_train.*refus\|factory.py resolve 002 --continue" tests/test_train.py
Exit: 0
Output:
    - The whole suite's result is the round 2 gate record, `build/round-2.gate.md`, which is green.

    **One edge left in the fix, not raised as a change**
    - A tampered note can still become trusted again in one sequence. After the tampering, a second reply records, then fails, then records again. The note then holds only that reply's line, so it is vouched again, and the first reply no longer
    - It comes from the exception last round's kept change asked for ("every line was this reply's own"). It needs a hand edit and more runs of another reply while every reply is already stopped.
    - The stop's own advice, "remove it, then rerun", clears the note in the same way.

    **checks.md**
    - The change folder has no `checks.md`, so there are no acceptance checks to predict.

    ## Evidence

    $ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python "$TMPDIR/b298r2/repro.py" "$PWD" "$TMPDIR/b298r2"
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run tests/test_evidence_record.py::test_an_unrecorded_note_with_a_line_deleted_is_a_stop tests/test_evi
    29:    spec = importlib.util.spec_from_file_location(name, path)
    35:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    1866:    assert "factory.py resolve 002 --continue" in plain, "a plain line first"
    2556:def test_a_train_names_a_readiness_refusal_as_its_cause(tmp_path, capsys) -> None:
    3328:def test_read_only_command_passes(tmp_path, command) -> None:
    3337:def test_read_only_command(tmp_path, command, named) -> None:

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_a_recover_line_in_backticks_counts_as_written tests/test_land.py::test_a_wrapped_recover_line_ends_the_item_above_and_is_quoted_as_written tests/test_land.py::test_a_recover_subject_with_too_many_brace_paths_is_none tests/test_land.py::test_a_fix_reads_an_untracked_list_it_didnt_write_as_none tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_land.py::test_conflict_markers_outside_a_train_keep_their_words tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_evidence_record.py::test_an_unrecorded_note_with_a_line_deleted_is_a_stop tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run tests/test_evidence_record.py::test_a_note_the_script_rewrote_is_still_read tests/test_factory_edits.py::test_a_builder_that_deletes_an_unrecorded_line_is_stopped tests/test_train.py::test_conflict_stages_keep_each_sides_mode tests/test_train.py::test_a_replay_never_writes_through_a_symlink tests/test_train.py::test_a_sed_backup_refusal_quotes_each_path tests/test_train.py::test_resolve_continue_reads_status_once tests/test_train.py::test_resolve_continue_refuses_when_status_cant_be_read tests/test_train.py::test_a_train_stop_has_a_plain_line_over_its_raw_text tests/test_train.py::test_read_only_command
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [100%]
    72 passed in 170.83s (0:02:50)

### Call 5

Command:
    mkdir -p "$TMPDIR/b298land" && cat > "$TMPDIR/b298land/e2e.py" <<'EOF'
    import importlib.util, sys, pathlib
    root = pathlib.Path(sys.argv[1]); scratch = pathlib.Path(sys.argv[2]) / "change"
    scratch.mkdir(exist_ok=True)
    spec = importlib.util.spec_from_file_location("factory_e2e", root / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules[spec.name] = f; spec.loader.exec_module(f)
    L = f.landing
    for text in ("- RECOVER: db/m.sql: restore the dump\n", "`- RECOVER: db/m.sql: restore the dump`\n", "- `RECOVER: db/m.sql: restore the dump`\n", "- `RECOVER: db/m.sql`\n"):
        (scratch / "decision.md").write_text(text, encoding="utf-8")
        print(repr(text.strip()), "->", L.read_recover(scratch))
    for n in (8, 9, 20):
        got = L.recover_subjects("p/" + "{a,b}" * n)
        print(n, "groups ->", None if got is None else len(got))
    print(L.read_only_command("grep --config=x a", scratch))
    EOF
    cd <path-to-clone>/.claude/worktrees/298-landing-hardening && PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python "$TMPDIR/b298land/e2e.py" "$PWD" "$TMPDIR/b298land"
Exit: 0
Output:
    '- RECOVER: db/m.sql: restore the dump' -> ([('db/m.sql', 'restore the dump')], [])
    '`- RECOVER: db/m.sql: restore the dump`' -> ([('db/m.sql', 'restore the dump')], [])
    '- `RECOVER: db/m.sql: restore the dump`' -> ([('db/m.sql', 'restore the dump')], [])
    '- `RECOVER: db/m.sql`' -> ([], ['- `RECOVER: db/m.sql`'])
    8 groups -> 256
    9 groups -> None
    20 groups -> None
    `--config=x` makes grep (ugrep) run a program, write a file or read options from one

### Call 6

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/298-landing-hardening/runs/land-step.md
     M .sdlc/work/298-landing-hardening/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/298-landing-hardening/build/land-1.gate.md
    ?? .sdlc/work/298-landing-hardening/runs/land-times.jsonl

## Run 2

Session: 3cba9833-4154-401e-a716-9be3b9cd5f72
Task: land-mend

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/298-landing-hardening; ls .sdlc/work/298-landing-hardening .sdlc/work/298-landing-hardening/build .sdlc/work/298-landing-hardening/reviews .sdlc/work/298-landing-hardening/reviews/land-1; ls -la "$TMPDIR/b298land"; git status --short; git log --oneline -3; git diff --stat 4e8fa754fd610ad60ad49b9358e1e54023b42053...HEAD
Exit: 0
Output:
     .sdlc/work/298-landing-hardening/runs/mended       |    1 +
     .../runs/reviewer-behaviour.sessions               |    3 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../work/298-landing-hardening/runs/spec-draft.md  |  111 ++
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/298-landing-hardening/runs/step.md      |    6 +
     .sdlc/work/298-landing-hardening/spec.md           |  111 ++
     AGENTS.md                                          |    3 +-
     plugins/factory/README.md                          |   14 +-
     plugins/factory/scripts/evidence.py                |   55 +-
     plugins/factory/scripts/factory.py                 |   25 +-
     plugins/factory/scripts/landing.py                 |  144 +-
     tests/test_evidence_record.py                      |   67 +
     tests/test_factory_edits.py                        |   23 +
     tests/test_land.py                                 |  151 ++
     tests/test_train.py                                |  130 +-
     53 files changed, 4410 insertions(+), 82 deletions(-)

### Call 2

Command:
    cat "$TMPDIR/b298land/e2e.py"; find "$TMPDIR/b298land" | head -20
Exit: 0
Output:
    import importlib.util, sys, pathlib
    root = pathlib.Path(sys.argv[1]); scratch = pathlib.Path(sys.argv[2]) / "change"
    scratch.mkdir(exist_ok=True)
    spec = importlib.util.spec_from_file_location("factory_e2e", root / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules[spec.name] = f; spec.loader.exec_module(f)
    L = f.landing
    for text in ("- RECOVER: db/m.sql: restore the dump\n", "`- RECOVER: db/m.sql: restore the dump`\n", "- `RECOVER: db/m.sql: restore the dump`\n", "- `RECOVER: db/m.sql`\n"):
        (scratch / "decision.md").write_text(text, encoding="utf-8")
        print(repr(text.strip()), "->", L.read_recover(scratch))
    for n in (8, 9, 20):
        got = L.recover_subjects("p/" + "{a,b}" * n)
        print(n, "groups ->", None if got is None else len(got))
    print(L.read_only_command("grep --config=x a", scratch))
    <tmp>//b298land
    <tmp>//b298land/change
    <tmp>//b298land/e2e.py
    <tmp>//b298land/change/decision.md

### Call 3

Command:
    ls .sdlc/work/298-landing-hardening/checks.md .sdlc/work/298-landing-hardening/decisions.md; git diff 4e8fa754fd610ad60ad49b9358e1e54023b42053...HEAD -- plugins AGENTS.md
Exit: 0
Output:
    -session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the vouched answered
    +session changed `decisions.md`, `spec.md` or `runs/unrecorded`, a stop (`session_edits()`), and the
    +vouched answered
     and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
     clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
     `[park] exit` parks the change on the resource it names until a retry,
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index ca3c4475..1b72fcc7 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -550,9 +550,17 @@ round.
                                     record is, removed by the next attempt that isn't busy
       runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; written
                                     by hold, read by status and the board at plan or design
    -  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
    -                                session, WAS: its hash before and COPY: the copy of it as it was,
    -                                runs/<name>.<session>.before, offered only while it still holds
    +  build/land-<n>.untracked      the untracked paths outside the folder as a fix at landing
    ...
    </persisted-output>

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_a_recover_line_in_backticks_counts_as_written tests/test_land.py::test_a_wrapped_recover_line_ends_the_item_above_and_is_quoted_as_written tests/test_land.py::test_a_recover_subject_with_too_many_brace_paths_is_none tests/test_land.py::test_a_fix_reads_an_untracked_list_it_didnt_write_as_none tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_land.py::test_conflict_markers_outside_a_train_keep_their_words tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_evidence_record.py::test_an_unrecorded_note_with_a_line_deleted_is_a_stop tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run tests/test_evidence_record.py::test_a_note_the_script_rewrote_is_still_read tests/test_factory_edits.py::test_a_builder_that_deletes_an_unrecorded_line_is_stopped tests/test_train.py::test_conflict_stages_keep_each_sides_mode tests/test_train.py::test_a_replay_never_writes_through_a_symlink tests/test_train.py::test_a_sed_backup_refusal_quotes_each_path tests/test_train.py::test_resolve_continue_reads_status_once tests/test_train.py::test_resolve_continue_refuses_when_status_cant_be_read tests/test_train.py::test_a_train_stop_has_a_plain_line_over_its_raw_text tests/test_train.py::test_read_only_command
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [100%]
    72 passed in 88.68s (0:01:28)

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python "$TMPDIR/b298land/e2e.py" "$PWD" "$TMPDIR/b298land"
Exit: 0
Output:
    '- RECOVER: db/m.sql: restore the dump' -> ([('db/m.sql', 'restore the dump')], [])
    '`- RECOVER: db/m.sql: restore the dump`' -> ([('db/m.sql', 'restore the dump')], [])
    '- `RECOVER: db/m.sql: restore the dump`' -> ([('db/m.sql', 'restore the dump')], [])
    '- `RECOVER: db/m.sql`' -> ([], ['- `RECOVER: db/m.sql`'])
    8 groups -> 256
    9 groups -> None
    20 groups -> None
    `--config=x` makes grep (ugrep) run a program, write a file or read options from one

### Call 6

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/298-landing-hardening/runs/costs.jsonl
     M .sdlc/work/298-landing-hardening/runs/land-step.md
     M .sdlc/work/298-landing-hardening/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/298-landing-hardening/build/land-1.behaviour.evidence.md
    ?? .sdlc/work/298-landing-hardening/build/land-1.gate.md
    ?? .sdlc/work/298-landing-hardening/reviews/land-1/
    ?? .sdlc/work/298-landing-hardening/runs/land-times.jsonl

