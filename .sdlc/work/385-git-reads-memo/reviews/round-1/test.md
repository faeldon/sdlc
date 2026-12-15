VERDICT: CHANGES

- CHANGE: tests/test_git_reads.py:215: R2's second sentence (a `Popen` child empties the memo again once it has ended) has no test that would fail without it. The AST walk passes if a function calls `_git_forget()` anywhere. Deleting the trailing call in `landing._run_group()`, the `finally` in `run_probe()`, or the calls after `_stop(proc)` in `_serve()` and `shots()` leaves it green. Add a test that stands in for `subprocess.Popen` so a `keep` read is made, and `HEAD` then moved, while the child "runs" under an open memo. It should assert that the read after `_run_group()` and `run_probe()` returns git's new tip, with `_serve()`/`shots()` covered the same way or by an AST rule that a forget follows the child's end.
- CHANGE: tests/test_git_reads.py:263: R6 says the parent's memo is restored and emptied on the way out, "an exception included", and no test takes the exception path. Moving the restore in `tests/in_process.py`'s `_as_a_child()` out of its `finally` would pass. Add a case where the stood-in `main()` moves `HEAD` and raises, then assert `factory._GIT_MEMO is parent and parent == {}`.

## Notes

- NIT: tests/test_git_reads.py:251: the sleep check is per function, so removing three of the four `_git_forget()` calls in `machine_slots()` still passes; require a forget right after each `time.sleep` in its own block {tests S med}
- NIT: tests/test_git_reads.py:215: the child-process check ignores order, so a forget placed only after `subprocess.run` in `run_step()` or `_claude()` passes, though R2 says before it starts; compare line numbers {tests S low}

**Gate:** `build/round-1.gate.md` records PASS with `Scope: round` (`./round-check.sh`, exit 0, tree unchanged). Its last 80 lines hold only the plugin validation output, so I have no pytest count from it. The builder's own full run reported 6,298 passed, 62 skipped and 2 failed. It puts both failures down to `BASH_*_TIMEOUT_MS` being raised inside the agent session; I did not rerun them.

**What I ran:** `test_a_factory_command_asks_each_read_once` with only `main()`'s memo stood out (in-process stand-in through `pytest.main`, nothing edited). It gave 1 failed, "asked again" for `branch --show-current`, `rev-parse --verify -q main` and `show main:.sdlc/config.toml`. So the R1 test does fail without the change.

**Well covered:**
- **R1:** shown failing above.
- **R4:** both loops have their own test, which also checks that the outer memo comes back emptied.
- **R5:** a real child moves a branch and the parent reads it again.
- **R7 and R9:** call counts, and a failed read is not cached.
- **R8:** one `worktree list`, and a rebase probe only in the detached checkout.
- **R10:** the reshaped step-memo test.

**R11:** the bound of 588 would fail against the base's 593, though by only 5 calls. It is settled by D1.

**Check in `checks.md`:** `The measurements are recorded` (R12). I expect it to pass against `notes.md` as it stands. It would fail if the section or any of the three figure lines were missing, and it only reads, so it leaves the tree unchanged. I did not run it.
