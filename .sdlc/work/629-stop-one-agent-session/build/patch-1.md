I built D3: the read after a killed or terminated `claude` is now bounded, so the timeout backstop can't hang and keep the busy lock held. The full gate passed on the remote mirror. The mirror warned again that its GitHub Actions budget runs out today, so the next gate will probably run on this machine.

## What changed

- **`plugins/factory/scripts/factory.py`**
  - A new `_reap(proc)` replaces every `communicate()` that follows a `kill()` or `terminate()`. It reads for at most `REAP_WAIT` (5 seconds).
  - Past that, it decodes what was already read (the timeout error carries it), closes `proc.stdout` and `proc.stderr`, calls `wait()`, and returns what was read.
  - `_end_child()` uses `_reap()` after `terminate()` on Windows and after the `kill()` that follows the 10-second `SIGINT` grace.
  - `_session()`'s timeout backstop uses `_reap()` after its `kill()`.
  - The `communicate(timeout=STOP_GRACE)` after `SIGINT` was already bounded and is unchanged.
- **`plugins/factory/README.md`**: the stop paragraph now says the rest of the output is read for at most 5 seconds past a kill or `terminate()`, then the pipes are closed, so a tool's child holding them open can't keep the busy lock held. The same holds for the timeout's kill. I rewrapped the paragraph to the file's line width.

## Tests

`tests/test_factory_stop.py` has two new tests. Each child starts a grandchild that holds its pipes open for two minutes; the fixture kills the grandchild afterwards.

- `test_a_stopped_child_whose_pipes_stay_open_ends_and_keeps_what_it_read`: a stopped session ends within 30s, returns the stop exit and problem, and keeps the figures of the line it streamed first.
- `test_the_timeout_ends_a_child_whose_pipes_stay_open`: the timeout backstop ends within 30s with exit 124.

Both failed first on the missing `REAP_WAIT`, then passed once it was built. Each break below was made with Edit, the tests went red on their assertions, and Edit put the code back:

- Made `_reap()` call `communicate()` with no timeout again: both tests went red on elapsed time, about 120s each.
- Made `_reap()` drop the stdout it had read: the stop test went red on `figures` being None.

## Tests run

- `tests/test_factory_stop.py`: 19 passed.
- `tests/test_factory_stop.py`, `tests/test_git_reads.py`, `tests/test_windows.py`, `tests/test_modules.py`: 630 passed.
- Ruff format and ruff check: clean.
- Both `checks.md` checks: exit 0.
- The full gate passed.

- BUILT: D3: in `_session()` and `_end_child()`, every `communicate()` after a `kill()` or `terminate()` now goes through `_reap()`, which reads for at most `REAP_WAIT` (5s), then closes the child's stdout and stderr, waits for it, and keeps what was read

## Evidence

```
$ uv run --group dev ruff format --check .
$ uv run --group dev ruff check .
$ uv run --group dev pytest -q -n 1 tests/test_factory_stop.py tests/test_git_reads.py tests/test_windows.py tests/test_modules.py
$ sh /tmp/629-patch-check-1.sh
$ sh /tmp/629-patch-check-2.sh
$ uv run --group dev pytest -q -n 1 tests/test_factory_stop.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 629
```
