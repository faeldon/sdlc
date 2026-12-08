VERDICT: PASS

## Notes

- **The person's fix, `spec_running()`:** its `runs/costs.jsonl` read now goes through `_text_or_empty()`. I ran it in a temporary folder:
  - With no sessions file it returns None.
  - With a session and no costs file it reads as running.
  - A stray non-UTF-8 byte in the costs file doesn't break it. It reads as running when the row is another session's, and as returned when the row is its own.
  - Its two remaining direct reads are not file-or-empty reads, so leaving them is consistent with the intent.
- **The person's fix, `_land_round`:** the request was to add `encoding='utf-8'` to its file reads. It reads no files, and its writes already named the encoding. The builder added `newline="\n"` to its four writes instead, and `build/land-3.md` says so.
- **End to end:** the intent names no command to run, so I ran the closest tests.
  - The test that had turned CI's Windows job red, `test_mark_spec_records_the_blob_of_spec_md`, passes here.
  - The Windows encoding checks pass, including the new helper check and the test showing it catches an unencoded helper.
  - The stray-byte test and the one-helper test pass.
- **Not run:** I couldn't run anything on Windows or under cp1252, so a green Windows job on `main` is confirmed only by CI after landing.
- **Suite:** the full result for this round is in `build/land-3.gate.md`, which records a PASS for `./check.sh`.
- **checks.md:** the change has none, so there is nothing to predict.

## Evidence

$ cd <path-to-clone>/.claude/worktrees/315-encoding-on-windows && uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -k "names_its_encoding or helpers_name_their_encoding or helper_of_a_portable_test or unencoded_read"
$ cd <path-to-clone>/.claude/worktrees/315-encoding-on-windows && uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_mark_spec_records_the_blob_of_spec_md tests/test_modules.py::test_a_stray_byte_in_the_ledger_reads_past_it tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
$ cd <path-to-clone>/.claude/worktrees/315-encoding-on-windows && uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py::test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round tests/test_modules.py::test_spec_sessions_is_the_spec_writers_file
$ cd <path-to-clone>/.claude/worktrees/315-encoding-on-windows && PYTHONDONTWRITEBYTECODE=1 python3 -I - <<'EOF'
import importlib.util, tempfile, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("fr", "scripts/factory_records.py")
fr = importlib.util.module_from_spec(spec); spec.loader.exec_module(fr)
with tempfile.TemporaryDirectory() as d:
    f = Path(d); (f / "runs").mkdir()
    now = time.time()
    print("no sessions:", fr.spec_running(f, now))
    (f / fr.SPEC_SESSIONS).write_text("abc\n", encoding="utf-8")
    print("no costs file, running:", fr.spec_running(f, now) is not None, fr.specifying(f))
    (f / fr.COSTS).write_bytes(b'{"session": "zzz", "note": "\x97"}\n')
    print("stray byte, other session, running:", fr.spec_running(f, now) is not None)
    (f / fr.COSTS).write_bytes(b'{"session": "abc", "note": "\x97"}\n')
    print("stray byte, returned:", fr.spec_running(f, now), fr.specifying(f))
EOF
