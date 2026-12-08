VERDICT: PASS

No Critical or High findings. The change adds an in-memory cache of git answers that lasts only while one function call runs. It opens no new place where untrusted data enters, and no authorization, secret or dependency path changes.

## Notes

**Trust boundaries and STRIDE:**
- **What goes into git:** only argvs the factory builds itself, as before. `_git_call()` keeps the list form, never uses `shell=True`, and passes `encoding="utf-8"`. That rules out injection. The cache key is `(str(root), kind, args)` held in this one process, so no other process or worktree can plant an answer in it.
- **Tampering, or acting on an old answer:** this is the real risk here. A train reading or a `load_config()` call could act on a ref that has since moved, for example judging a change landed or gated against a tip that is no longer current. How the change guards against it:
  - The memo exists only inside `git_memo()`, and the `finally` empties it even when an exception is raised. It is opened only by a plain `cmd_train(root)` (not `--begin`, `--eject`, `--stop`, `--run` or `--cancel`) and by `load_config()`.
  - `_git_class()` keeps nothing it doesn't recognise. Any argv it doesn't know counts as a write and empties the memo. Reads of the working tree or index (`status`, `ls-files`, `show :path`, `diff` naming fewer than two revisions or with `--cached`) always run again.
  - `_sdlc()` empties the memo before each subprocess.
  - I checked every direct `subprocess.run(["git", …])` call left in `landing.py`: `commit` (1786), `rebase` (2044, 3547, 3554, 3899) and `reset --keep` (2497). Each is on a landing step, never inside `_train_reading()`. That function runs no subprocess other than git, so no host command runs while a memo is open. Its own write is `write_train()`, a file, not a ref.
- **Repudiation, information disclosure, denial of service, elevation of privilege:** nothing changes. No new output, log or artifact carries data, and nothing grants new permissions.
- **Destructive operations:** none added. I checked that the existing `reset --keep`, `rebase` and `commit` behave as before and never run while a memo is open.

**Medium/Low:**
- Low: `_git_class()` treats any `log` as cached, including `log` with no revision, which reads `HEAD`. The spec says "log with an explicit revision". This is safe today because nothing moves `HEAD` during a reading, and any write through `_git_call` empties the memo first. Still, an argv like `log -1` with no revision now relies on that. A follow-up could require a revision argument before caching `log`, or record the difference in the docstring. I'm not raising it as a CHANGE.
- Info: D2 (opening the memo inside `load_config()`) is also fine for security. `load_config()` only reads, and the memo nests, reusing a memo that is already open, so a config read inside a train reading shares that reading's memo and never outlives it.
- Info: `.sdlc/evidence.py` swaps `text=True` for `encoding="utf-8"`, a Windows-encoding fix with no security effect. `test_every_script_is_a_windows_script` now also checks the scripts in `.sdlc/`, so that check got stricter, not weaker.
- Info: `test_records_ledger.py` changes only a docstring, and the test it now points to for the landing case exists (`tests/test_land.py:339`). The diff's added lines under `tests/` contain no `skip`, `xfail` or deselection.

**What's done well:** when the memo can't place a command, it runs git again rather than reuse a stored answer. It never lasts beyond the call that opened it. `_git` and `_git_z` answers are stored under separate keys, so the leading-space rule from 246 still holds.

**What I checked:** I read `intent.md`, `spec.md`, `decisions.md` and the gate record (`round-1.gate.md`, PASS, exit 0). I read the diffs of `factory.py`, `landing.py` and `.sdlc/evidence.py`, and the test diffs for weakened checks. I grepped every direct git subprocess call in `landing.py` and `factory.py` and checked whether a reading can reach it, and confirmed the test the edited docstring points to exists. I did not run the gate.
