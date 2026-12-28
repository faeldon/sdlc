VERDICT: PASS

## Notes

I read each `checks.md` section and ran none of them.

- **`## Close's docs say an unreachable GitHub refuses`:** I expect it to exit 0. Each of its five greps matches the text as it now stands.
  - `skills/close/SKILL.md` no longer contains "GitHub can't be reached". The new text reads "a GitHub close can't reach", which the regex doesn't match.
  - SKILL.md has "only where `archive.target` is `none`", wrapped across two lines.
  - SKILL.md has "put `gh` on the PATH of the process that runs close".
  - `docs/REFERENCE.md` has "close refuses before it writes anything".
  - REFERENCE has "a rerun once both are there lands it archived".
  - The `[[:space:]]+` in each regex covers the line wraps, and `-z` makes grep treat the file as one line.
- **Not run:** I didn't run `./check.sh`, the suite or the `tests/test_sdlc.py` and `tests/test_adoption.py` close tests. `build/round-1.gate.md` records the gate as PASS (`./check.sh --round --remote`, exit 0, tree unchanged).
- **Spec silent on stdout:** the spec doesn't say what the refusal text looks like on stdout, beyond naming the tracker's reason and "close again". The implementation covers both.

## Evidence

I read the diff against the base branch. It changes `scripts/closing.py` (15 lines), `skills/close/SKILL.md`, `docs/REFERENCE.md` and three test files. `train.py` and `landing.py` are untouched, as the spec says.

- **`_close_target()`:** `kept_because` is now set only for target `none`. Target `github` with an unavailable tracker appends an `archive:` refusal. That refusal gives the tracker's reason, says nothing was written, and says a rerun lands it archived once `gh` is on the process's PATH and a remote points at GitHub. Any other target keeps its plain `archive: <reason>` refusal.
- **Where the refusal lands:** it goes into `report["refusals"]`, which every close path reads before it writes. That covers a shipped change before its merge, `--check`, a drop, a rerun past the merge and a pull-request close (R1, R2, R3, R5).
- **Removed line:** `_tracker_refusals()` no longer has its `if c.unavailable:` line, as the spec says. No target reaches it any more: a pull-request close refuses earlier on the report's refusals.

I ran the named tests with `SDLC_CPUS=2`:

```
uv run --group dev pytest -q -n 2 tests/test_archive.py tests/test_land.py tests/test_pull_request.py -k "unreachable or target_none or host_command or without_a_command"
```

All 13 passed. They cover R1's parametrized test (both tracker reasons and `--check`), R2, R3, R4's `none` and `command` tests, R5 and R6.
