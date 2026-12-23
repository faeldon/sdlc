Both changes are made, in `tests/test_pull_review.py` only. The script is the same as in round 1, and the work is still uncommitted. All 150 tests in that file pass and ruff is clean. I didn't run the full suite.

- **KEPT C1, the timeout:** the hanging fake `ssh` now prints `hostname github.com` after 3 s, against a timeout patched to 0.2 s. With `timeout=SSH_TIMEOUT` removed from `_ssh_host()`, `test_with_no_ssh_to_ask_a_remote_is_read_as_written[hangs]` failed on its assertion: `(True, True) == (False, False)`.
- **Nit, the ` [blob:none]` suffix:** the new `test_a_partial_clone_s_remote_is_read` sets up a partial clone's remote, once as `github.com` and once as an alias. It first checks that git really prints the suffix. With the suffix group dropped from the pattern in `_remotes()`, both cases failed on their assertion: `(False, True) == (True, True)`.

I put the code back after each break and confirmed it matches the round 1 version.

This round added nothing to `notes.md` and raised no new decisions. D1, whether `ssh.github.com` should count too, is still open, and the code still accepts `github.com` only.

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_pull_review.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
