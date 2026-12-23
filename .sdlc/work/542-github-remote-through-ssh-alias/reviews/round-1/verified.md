- KEPT: test: C1: tests/test_pull_review.py: no test fails if `timeout=SSH_TIMEOUT` is removed from `_ssh_host()`. In the `hangs` case the fake runs `exec sleep 30`, then exits 0 with no output, so the reading is still `(False, False)`, only slower. Have the fake print `hostname github.com` after a delay longer than the patched timeout.

## Notes

- I ran only `git status`, `git diff` and reads of the change folder. I ran no test and not the gate. The gate record shows `GATE: PASS` for `./check.sh --round` (round scope).
- I settled C1 by reading the code. Without the timeout, `subprocess.run` waits out the sleep and gets exit 0 with empty output. No `hostname` line matches, so `_ssh_host()` returns `github-work` and the assertion still holds. The intent's Outcome requires the timeout ("at most once per host per call, with a timeout"), and this is the only test that exercises a hanging `ssh`.
- The suggested fake (`sleep 3` without `exec`) may leave the `sleep` running for up to 3 s after `sh` is killed. On POSIX, `subprocess.run` only waits on the killed process, so this shouldn't stall the test. I didn't run it to confirm that.
