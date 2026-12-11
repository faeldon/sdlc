I've addressed all five kept changes and both nits. Two were real bugs that could let a command run in a subfolder pass as run at the checkout root. Both are fixed, and each fix has a test that failed before it. This session reran every cited command: the six targeted evidence tests pass, the six test files this change touches pass (539 tests), ruff format and check are clean, and the R11 acceptance check exits 0. I didn't run the full gate this round; the script runs it next.

**The kept changes:**
- **code, the echoed exit:** a call like `cd plugins/factory && false; echo "exit: $?"` is recorded with the echoed exit, though the shell call itself exited 0, so its move carries. Such a call no longer counts as failed, and the session leaves the root as before. The new case expects "the session never ran it", and it failed before the fix. The docstring's *A move inside the checkout* now says this.
- **code, PowerShell paths:** `_inside()` now rejects any path with a backslash, and any path outside the checkout prefix that contains `:`. Six shapes were added to `test_a_failed_call_s_move_away_still_leaves`: `..\..`, `..\..\x`, `sub\x`, `C:/other`, `C:\other` and `Env:/x`. Before the fix, `..\..` was read as inside the checkout.
- **test, part and `cd`-root runs:** two cases added to the R8 test. In one, the reask's own session ran a cited command only inside a chain (`<cmd> && git status`). In the other, it ran it bare while the reply cites it as `cd <path-to-clone> && <cmd>`. Each reply repeats what it replaced and cites one command that never ran. Both expect "the session never ran it", not the copied wording. They pass on the current code; they exist to catch the cut-down `_ran_in()` the reviewer described.
- **test, a call with no exit:** a background call that moves into `plugins/factory`, followed by a bare command, now expects "the session never ran it". It also passes on the current code and guards against `failed = call["exit"] != 0`.
- **test, R11:** `checks.md` is new, with one check. It looks for `copied reply` in each of the three files separately, and for `inside the checkout` in the README and `evidence.py`. Each file's lines are joined and spaces squeezed first, so a rewrap can't break it. `plan.md` now points R11 at this check instead of the single `grep`.

**The nits:**
- The 327 test now also asserts that no problem mentions `evidence record`, so a "record the script didn't write" problem can't slip through.
- The docstring now says "no `..` part, no leading `~` or `-`", which is what `_inside()` actually checks.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py -k "failed_call or copied or 327"
$ uv run --group dev ruff format tests/test_evidence_record.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ for f in plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'copied reply' || exit 1; done && for f in plugins/factory/README.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'inside the checkout' || exit 1; done
$ uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_land.py tests/test_nothing_local.py
