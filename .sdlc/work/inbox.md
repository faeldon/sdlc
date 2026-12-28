# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-28-12] [idea] Acceptance checks the builder writes pass the read-only list

40 of 42 prechecks in 556-644 were held, mostly because the plugin's own templates prescribe a
shape the read-only list refuses (`tr ... < file | grep`, `templates/checks.md:17`,
`builder.md:138`). Write the templates in shapes the list passes, refuse an off-list check at the
builder's handback so the precheck runs it, then drop the person's pre-commit accept, leaving the
train's stacked recheck as the one run.
Theme: factory
Raised 2026-12-28.

## [2026-12-28-13] [idea] Reviews run where they can catch something

In 556-644 the landing behaviour review fired once in 81 runs, ui and ux 0 in 38, patch reviews 0
in 41 and light-depth test 0 in 9. Run landing behaviour only where no full-depth behaviour review
ran or the rebase wasn't clean, no test review at light depth, a patch round's review only for the
roles its answers touch, and ui and ux as one reviewer run only when the screenshots show the change.
After: 2026-12-28-9
Theme: factory
Raised 2026-12-28.

## [2026-12-28-15] [idea] A builder's own check runs where it costs nothing

In 556-644 about 114 of builders' remote `factory.py check` runs never became a gate record (red,
or followed by an edit), about 57,000 runner-seconds, about $17.6 a window: more than test impact
selection would save. Run a builder's mid-round checks locally, or remotely only when the check is
the one the round's gate takes, so the remote's minutes go to records that count.
Theme: factory
Raised 2026-12-28.

## [2026-12-28-16] [idea] Only the shard that runs the browser tests installs Chromium

Every remote gate shard runs `playwright install --with-deps --only-shell chromium`
(`.github/workflows/gate.yml:65`), about a minute each, though only `tests/test_board_browser.py`
(24 tests) needs it: about $16 a month at the window's pace. Install it on the one shard that
holds those tests, and keep the install's own timeout.
Theme: tests
Raised 2026-12-28.

## [2026-12-28-17] [idea] A round runs only the tests its changed files reach

A round's `--round` runs about 0.70 of the suite. Selecting, within it, only the tests whose
recorded files meet the change's paths, plus the shape tests and any test the map can't place,
on as many shards as the selected seconds need, takes it to about 0.60: about 1.6 min of wall a
round run (7.3 to 5.7) and $10-11 a window, with no measured escape beyond today's `--round`. The
map is rebuilt from the base branch at most daily; the landing tip keeps the full suite.
Theme: tests
Priority: low
Raised 2026-12-28.

## [2026-12-28-18] [bug] An autopilot test that lands a seed through subprocesses fails intermittently

`tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` went red on
the remote gate in 619's run (gate-mirror run 52042763539), held for "`runs/session-start.jsonl`
isn't a record the script wrote", and passed on rerun. Its cause is not known yet.

Severity: low
Paths: tests/test_autopilot.py
Theme: tests

## [2026-12-28-20] [bug] A cached Actions budget outlives a raise, so the gate warns it is spent

The remote gate reads the org's Actions billing through a cache kept a day
(`BILLING_FRESH`, tests/remote_gate.py:158; `_cached()`, `billing()`). A budget raised within
that day isn't seen: on 2026-12-28 the cache still held the old $50 budget, so the warning
said the budget was spent and gates would fall back until 2027-01-01, while the live budget was
$100 and every remote gate ran. To see it: raise the budget, then run a remote gate within 24 h
of the last billing read; the warning uses the old figure.

Severity: low
Paths: tests/remote_gate.py
Theme: tests

## [2026-12-28-19] [idea] Find why the autopilot real-subprocess landing test sometimes ends held on session-start.jsonl

Left undone by 647-tests-pass-by-the-code-alone, carried forward when it landed: 619's red full check (its builder's call 73, 2026-12-27, output sent to /dev/null) was the gate mirror's run 52042763539: `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` ended `held`, not `landed`, with `runs/session-start.jsonl isn't a record the script wrote`. The next run, nothing changed in between, passed. It is none of 647's three tests, and its cause wasn't looked for here: a seed of its own, a bug.
See .sdlc/work/647-tests-pass-by-the-code-alone/notes.md in its commit.
Raised 2026-12-28.
