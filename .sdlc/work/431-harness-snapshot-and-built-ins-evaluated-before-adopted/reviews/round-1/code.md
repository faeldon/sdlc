I've finished reading the diff, the spec, the build report and the green gate record. I'm writing the verdict now.

VERDICT: PASS

## Notes

I checked each requirement against the code and found nothing that breaks it.

- **R1–R7:** `cmd_harness()` writes the day's snapshot through `_reports_dir()`, which creates the ignoring `.gitignore`. A part it can't read is `None` with a reason under `why`. A bare rerun keeps the day's `session`. `session_parts()` reads only `tools`, `slash_commands`, `skills` and `agents`. It drops names holding `:`, names starting `mcp__`, and the user's own.
- **R9–R11, R13–R14:** `harness_figures()` reads files only. A kind that is null on either side goes to `unmeasured`. With one snapshot, `before` is `None` and `appeared` is empty. The proposal check uses the exact `Evaluates:` key line, never a title. `_underneath_text()` is untouched, and the report line names no plugin.
- **R12:** `overlap_markers()` reports a bad kind, a bad state and a built-in named twice as problems.
- **Directed R1:** `tests/fixtures/harness-init.jsonl` is a real init event with its identifiers neutralised. It uses `example-connector` and `example-plugin:*`, a zero-pattern session id and a `/tmp` cwd.
- **Directed R2:** `Evaluates` is in `BODY_KEYS`. `_seeded()` reads it from `fields`.
- **`_plugin_rows()`:** it is now the one reader of `claude plugin list --json`, and `plugin_installs()` filters its rows as before.
- **Gate:** the `round-1.gate.md` record is PASS (`./check.sh`, exit 0).

- NIT: scripts/retro.py:5985: When only one snapshot has a `session`, the session kinds report `appeared` and `disappeared` as empty lists instead of saying there is nothing to compare. The report text covers this with "one snapshot" only when there is no earlier snapshot at all. A first probe taken after earlier non-probed snapshots reads "no built-in appeared or went", which is slightly misleading. Add a `probed.before is None` case to `_harness_text()`. {robustness S low}
- NIT: scripts/retro.py:5700: `_claude_text()` returns the stdout of a nonzero `-p` exit without a reason. `_probe_session()` then reports "printed no init event", which is accurate but hides the exit code. {robustness S low}

**Done well:**
- The one-reader rule for `claude plugin list` is kept.
- The reasons recorded in `why` name only the failure's kind, never a path.
- The probe's stdout is read only for its init event.
- The tests use recorded fixtures: the init event is from a real session, and `--help` is a recorded real output.

**Not run:** I ran no tests and no `checks.md` section. I relied on the green gate record for the suite result.
