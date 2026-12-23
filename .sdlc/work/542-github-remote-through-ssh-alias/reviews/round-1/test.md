VERDICT: CHANGES
- CHANGE: tests/test_pull_review.py: the Outcome's "with a timeout" has no test that would fail without it. In `test_with_no_ssh_to_ask_a_remote_is_read_as_written[hangs]` the fake is `exec sleep 30`, then exits 0 with no output. With `timeout=SSH_TIMEOUT` removed from `_ssh_host()`, the test still gets `(False, False)` and passes, only about 30 s slower per call. Make the hanging fake answer after the deadline, e.g. `#!/bin/sh\nsleep 3\necho "hostname github.com"\n` with `SSH_TIMEOUT` patched to 0.2. The `(False, False)` assertion then fails without the timeout, with no timing assertion needed.

## Notes

- **Covered by tests that would fail without the code:**
  - An alias resolving to `github.com` is matched by both readers, in scp and `ssh://` forms (`test_an_ssh_alias_is_the_host_ssh_says_it_is`).
  - An alias resolving elsewhere is not matched (`gitlab-work`, `spoof-work`).
  - A failing `ssh -G` keeps today's answer. The `broken` fake prints `github.com` and exits 255, so the return-code check is what makes it pass.
  - Each host is asked once, with `-G` only.
  - A plain `github.com` remote never asks ssh.
  - A host that starts with a dash is never passed to ssh.
  - The absent and unrunnable `ssh` cases are covered too.
- **Level and isolation:** the tests run the real tracker against real git remotes and fake only `ssh`, which is the right boundary. The names describe the behaviour.
- NIT: tests/test_pull_review.py:349: no case has the fake `ssh` print a mixed-case hostname (`GitHub.com`), so the `.lower()` on ssh's answer is untested {tests S low}
- **Checks:** the change has no `checks.md`.
- **Run:** I ran no tests. `build/round-1.gate.md` records `./check.sh --round` with `Scope: round`, `Exit: 0` and `GATE: PASS`. Its kept tail holds only the plugin validation output, so it gives no test count. The builder's evidence reports `746 passed in 119.82s` for six test files, including `tests/test_pull_review.py`.
