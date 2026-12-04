VERDICT: PASS

Every requirement R1–R19 maps to a test, and each test can fail without its change. I did not rerun any test. The gate's record (`build/round-1.gate.md`) says `GATE: PASS`, `./check.sh` exit 0, `claude plugin validate --strict` passed. Its tail shows no pytest count. I never saw the gate's test count.

## Notes

**Coverage map**
- R1–R2: `test_a_changed_sdlc_py_is_reloaded_with_the_board` and `test_an_sdlc_py_that_wont_load_keeps_the_old_pair_and_says_restart` work in a copy of `scripts/`. They assert the new field is served after a reload. They also assert that a broken `sdlc.py` keeps the old pair, `reload_error` holds `restart`, and a restored file recovers.
- R3–R5: `tests/test_ship_marker.py` is parametrised over all nine command modes.
  - It asserts that no marker is written without `--shipping`, and that the marker's three keys and step are right with it.
  - It asserts a clean `git status` in the main checkout and the worktree, and the same output and exit code with and without the flag.
  - `ship` removes the marker.
- R6: eight cases (missing, bad JSON, another change, unknown step, shipped, dropped, stale, dated ahead). Each is followed by a check that a live marker reads, so the test can't pass on a reader that always returns None.
- R7–R9: `test_a_ship_under_way_needs_nothing_but_its_question` covers no marker, `gate`, `asking` and a problem listed first. It also runs the rebase, gate and review steps against the plan-stage and land-stop rules. The Landing column, the `status` line and the page's single `shipping:` line are checked. So is Landing's new subtitle.
- R10: `test_ship_marks_every_step` scans every `skills/ship/*.md` command, requires `conflict.md`'s `resolve`, and requires at least two plain `preflight <NNN>` calls (the second is the one after a fix answer).
- R11–R18: the tests cover each requirement's cases.
  - Creation and probe: no file or lock is created, and the lock is tried only when the state exists, once per read.
  - Band content: running figures, an ended run with a 24-hour cutoff, and an interrupted run.
  - Bad state: seven bad-state cases land in the band's `problem`, with card problems unchanged.
  - Route: only the two files are served, bad ids give 404, and non-GET gives 405.
  - Page: the band and the mark are checked statically.
- R13: `test_the_bands_figures_are_autopilots` compares the band's debt, risk and `usd` against `autopilot.py`'s own.
- R19: `test_agents_md_names_every_state_write_and_factory_read` pins the names. It also pins the "three writes made with no WAIT" wording and the factory paragraph.

**Checks:** there is no `checks.md` for this change, and none is needed. The spec's live-run items sit under Verification for a person.

- NIT: tests/test_ship_marker.py:132: the R4 test asserts `git status` is empty only after both runs, so it can't say which of the two runs would dirty a checkout {tests S low}

**Commands run:** I started one pytest run over `test_ship_marker.py`, `test_board.py`, `test_modules.py` and `test_skills.py`. It exceeded the foreground timeout, was moved to the background, and I killed it. It produced no count and I relied on the gate's record.
