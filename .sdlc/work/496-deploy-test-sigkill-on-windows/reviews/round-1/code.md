VERDICT: PASS

I found nothing that needs changing. The diff touches only `tests/test_deploy.py`, and it does what the intent's Approach says.

- **Correctness:** `_kill_group()` (`scripts/sdlc.py:5648`) imports `signal` inside the function and reads `signal.SIGKILL` on the POSIX branch. Patching the module attribute with `raising=False` therefore reaches it on Windows, and `monkeypatch.undo()` removes it again.
- **What the test still checks:** the `posix` case now asserts `groups == [(4321, 9)]`, so it says which signal goes to `killpg`. It still checks that no `taskkill` ran and that the output from before the kill is kept. The `nt` case is unchanged.
- **Scope:** no script changed, and the test stays `portable` with both cases.
- **Gate:** the round gate record (`build/round-1.gate.md`) says PASS.

## Notes
- Done well: the fix is one patch in one test. It doesn't skip the POSIX case and doesn't change shipped code to suit a test.
- NIT: tests/test_deploy.py:318: the `# 496:` change-number tag in the comment will mean little once the folder is archived {style S low}
- I ran no tests and no commands that write. I read the diff, the intent and the gate record, and checked `_kill_group()` in the script.
- I did not run the intent's proof that the test fails without the patch. The code makes it clear: `signal.SIGKILL` is read only on the non-`nt` branch, and the missing attribute is what raises on Windows.
