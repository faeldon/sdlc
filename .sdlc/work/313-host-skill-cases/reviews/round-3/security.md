VERDICT: PASS

## Notes

**The change kept from round 2 is done.** In `scripts/sdlc.py:4699-4706`, when a host's `run` exits 1 with no failed case, `run-cases` now adds `; run: <its own folder>` to the end of the note, even when the host's note already names its own `run:`. Both readers of the note keep the last `run:` they see: `cases_note_lists()` at `scripts/sdlc.py:4316-4319` and `read_cases_note()` at `plugins/factory/scripts/factory.py:8116-8119`. So `_case_record()` now opens `run-cases`' own `scope.json`, and `_case_inconclusive()` reports true.

The new test, `test_an_inconclusive_note_naming_its_run_still_reaches_run_cases_folder` in `tests/test_host_cases.py`, covers the round-2 example (`Skill evals: ran, 1 of 2; run: own-results/latest`, exit 1). It checks the note, then reads the folder back through `cases_note_lists()`, and finally checks that the landing's `_cases_part()` reports `inconclusive: True` with `run-cases`' folder. It would fail without the fix. The note-format text in `docs/REFERENCE.md` now says the same thing.

**Trust boundaries in the reworked paths:**
- **The host's `run` output.** Only its last line is trusted. If a passing note names its own `run:`, the landing reads `scope.json` from the folder the host chose. The host's own runner could already print a passing note, so this gives it no new power. An inconclusive result can no longer be hidden this way, because `run-cases`' own folder now comes last.
- **The host's `[cases]` commands.** They are still read from the base branch's config, and their `{base}` and `{out}` values are quoted with `shlex.quote` (`_fill`). `run` is started only by `run-cases`, and the gate record confirms that.

**Round-2 nits that are still true:**
- NIT: plugins/factory/scripts/landing.py:222: refuse a note's `run:` path that resolves outside `.sdlc/reports/` before reading its scope.json {robustness S low}
- NIT: scripts/sdlc.py:4463: run a host's `scope` in its own process group and kill the group on timeout, so a runaway child isn't left behind {robustness S low}

**What I checked:** I read the round-3 diff of `scripts/sdlc.py` (`_host_scope`, `_cases_report`, `_run_host_cases`, `cases_note_lists`), `landing.py` (`_case_record`, `_case_inconclusive`), `factory.py` (`read_cases_note`), and the new test. The gate record `build/round-3.gate.md` is green (`./check.sh`, exit 0). I didn't run the gate or any test myself.
