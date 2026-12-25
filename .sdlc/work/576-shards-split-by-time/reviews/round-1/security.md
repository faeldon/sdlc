VERDICT: PASS

## Notes

I found no Critical or High issue. Measuring stays best-effort: nothing in it can change what a gate returns, and its input can do no more than skew how shards are weighted.

**Where untrusted data comes in, checked with STRIDE**

- **The run's log (`gh run view --log`) into `log_times()`.** A line counts only if it comes from the `pytest` or `UNKNOWN STEP` step and matches `^remote-gate-time <digits> <\S+\.py>$`.
  - **Tampering:** a test in the change could print a fake tag line. The runner already runs that same code, so this is no new trust. The worst it can do is unbalance the next split.
  - **Path injection:** the file name is never opened as a path. It is a key in a JSON map, and `split()` only looks up keys for files `suite_files()` found. An unknown name has no effect.
- **The times file in the git common dir into `read_times()`.** Only this user writes it. It is parsed as JSON, and only non-negative numbers that aren't booleans are kept. It is written whole through a temp file named by pid and `os.replace`. Two gates writing at once can lose one update, but can't leave a partial file.
- **The scratch commit's `tests/remote_gate_times.json` on the runner.** It reaches only `split()`'s weights. Nothing in it is run, turned into a path or put into a shell command.
- **The runner's junit XML.** `ElementTree` parses the shard's own pytest output, in a temp dir it makes for itself. A bad file gives `{}`.

**Other checks**

- **Exits can't change:** `carry_times()` and `keep_times()` catch `Exception`, which covers `Fallback` from a `CALL_TIMEOUT`, and re-raise only `Interrupted`. So a slow or failing `gh run view --log` can't turn a gate into a fallback or a red.
- **No branch, index or `HEAD` moves:** `update-index --cacheinfo` runs with the temp index's `GIT_INDEX_FILE`. `hash-object -w` only adds a loose blob.
- **Nothing pushed to a public place:** the times go only to the private mirror's `refs/gates/` ref, the same as the rest of the scratch commit. `keep_times()` prints nothing, so it can't name the mirror. `check_workflow()` compares `gate.yml` alone, so the new tracked path doesn't affect it.
- **The changed set comes from this side's `SDLC_CHANGED`, not the scratch tree.** So the added times file doesn't change which tests the round leaves out.
- **Secrets and dependencies:** no new dependency (only the standard library's `xml.etree`), and no secret in the code, logs or artifacts.
- **Gate:** `build/round-1.gate.md` is green (attempt 2, `./check.sh --round --remote`, `Scope: round`, exit 0). I didn't run it myself.

**Low**

- `read_times()` accepts `Infinity`, since Python's `json.loads` reads it and `inf >= 0` is true. One infinite time would make the rate infinite, so an unmeasured file of size 0 would weigh NaN and the sort order would become unpredictable. Only a hand-edited local file can cause this. The fix is to also require `math.isfinite(v)`.

- NIT: tests/remote_gate.py:222: `read_times()` keeps `inf` from JSON `Infinity`, which can make `split()`'s weights NaN; filter with `math.isfinite` {robustness S low}

**Done well:** the regex for a time line is tightly anchored. Times are used only as numeric weights, never as paths or commands. The broad `except` comes with a stated reason and re-raises `Interrupted`.
