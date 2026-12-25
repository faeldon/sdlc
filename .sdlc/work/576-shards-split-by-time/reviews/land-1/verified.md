Confirmed.

- KEPT: code: C1: tests/remote_gate.py:333: a bisect run (`ids` set) prints `remote-gate-time` lines from a partial run, and `keep_times` overwrites each file's kept time with them (`read_times(path) | found`). No test covers it.

## Notes
I read `shard()`, `keep_times()` and the existing shard tests. I ran nothing. The existing test of `shard()` with `Failed:` ids stubs pytest and never checks the time lines.
