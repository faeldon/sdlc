VERDICT: CHANGES

- CHANGE: tests/remote_gate.py:333: `shard()` prints a `remote-gate-time` line for every file it ran, including on a bisect run (`ids` set). That run executes only the named failing tests, so each file's time is a fraction of its real one. `keep_times` then overwrites the kept time with it ("each file's newest"). The next gate would weigh a slow file as nearly free and split badly until a full run re-measures it. The landing resolution kept this on purpose ("A bisect run with ids still reports its times"), but I found no test of it. Fix: print no time lines when `ids` is non-empty. Add a test that a shard run with `Failed:` ids prints none and a normal run still prints them.

## Notes
- NIT: tests/remote_gate.py:323: `shard()` rebuilds the `light` set that `shard_command` already computed from the same `runner_changed` call. Have `shard_command` return it, or share a helper. {refactor S low}
- NIT: tests/remote_gate.py:329: the `-o junit_family=xunit1` and `--junitxml` pair is needed for the `file` attribute. A one-line comment would say so. {docs S low}
- Done well: measuring is wrapped so it never changes an exit. `split()` with no times is exactly the old split. The times file is written atomically through a temp file and `os.replace`. The scratch commit gets the times through a blob in the temp index only. Tests cover balance, fallback, unreadable times and scratch-commit carriage.
- Ran nothing. The landing gate record, `build/land-1.gate.md`, was read as the gate's result.
