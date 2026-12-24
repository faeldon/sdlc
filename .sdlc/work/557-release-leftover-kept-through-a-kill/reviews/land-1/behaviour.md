VERDICT: PASS

The change does what the intent's Outcome says. I found no behaviour that fails.

- **Stopped over a leftover:** the proposal was stopped before and after writing the record, and before and after moving the ref. In all four cases the rerun replaces the leftover with no refusal, and ends with one `Release 0.5.1` commit and one open pull request.
- **Commit already made:** where the record already names a commit, the rerun doesn't make another. A locked ref stops the run before the push, and the next run sends the same commit and moves the ref to it.
- **Someone else's commit:** a commit pushed over the leftover after any of those stops is still refused, with its `git push --force-with-lease` command, and the remote is left as it was.
- **Code reading:** the record is now written before `update-ref` in `_make_release()` and `_propose_release()` (`scripts/closing.py`). `--check` returns before both writes. If writing the record itself fails, the ref now stays on the leftover.

## Notes

- **`checks.md`:** the change folder has none (reading it returned "File does not exist"), so there was no acceptance check to assess.
- **End-to-end path:** the intent says to run `tests/test_pull_request.py`, but the new tests and the earlier leftover tests are in `tests/test_release_pull_request.py`. I ran a named selection from that file, and it passed (33 tests). I did not run `tests/test_pull_request.py`.
- **Gate:** `build/round-1.gate.md` is `GATE: PASS` at round scope. Its first attempt failed on an unused `monkeypatch` fixture in one of the new tests, and the second attempt passed.
- **Commands that didn't run:** several listing and search commands exited 75 because the machine's slots or memory stayed short. I read the files with the Read tool instead, and the verdict doesn't rest on any of those commands. I did not read `decisions.md`; I raise no decision.

## Evidence

$ git diff eb1c46c31db1ee0dbf27c7da0362b0744af591a8...HEAD -- scripts tests docs README.md

$ uv run --group dev pytest tests/test_release_pull_request.py -q -n "${SDLC_CPUS:-2}" -k "leftover or ref_keeps or can_t_be_moved or stopped" 2>&1 | tail -30
