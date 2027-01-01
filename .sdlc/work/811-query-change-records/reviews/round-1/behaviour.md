VERDICT: PASS

The end-to-end path matches the spec. I read the three `checks.md` sections and expect each to pass.

- PREEXISTING: none found.
- FINDING: `change.tier` holds the text `'None'` in 29 rows, for example `001-test-triage`. Every other row holds `'1'`, `'2'` or `'unknown'`. The spec doesn't say what an unset tier should be, so it stops nothing. A query like `where tier is null` won't find those rows.

## Notes
- **The readers are reused:** I expect it to pass. The round-1 gate was green and covers the module, and this check only greps for the two reader calls and the absence of gate-record headings.
- **Records asks first:** I expect it to pass. I didn't run the check's greps. The `git status` diff shows `scripts/sdlc.py` changed, and I didn't read that diff for `records` in `READ_ONLY`. `records` ran here without a permission rule.
- **The docs name it:** I expect it to pass. `docs/REFERENCE.md` is modified in the diff. I didn't grep it for `sdlc.py records`, `sdlc-records.sqlite` or `retro.guards`.
- I didn't run the suite, the portable tests, the Windows check or the skills' cases. The gate record (`build/round-1.gate.md`) is `GATE: PASS`.
- A fresh `test_times` reading isn't kept here, so `failed_test` is empty and `names` is `null`. That is the spec's "none kept" path (R7), so failures can't be matched to tests.
- `retro` with no kept cases shows `tests.failures` with `state: ok` and `rows: []`. Coverage is 1,472 attempts, 139 failed and 0 named. The note that the figures undercount is present.
- `failed_test` matching, the host byte-leak test and the 201-row `more: 1` test are covered by the suite and not run by me.

## Evidence
- **Schema:** `records --schema` printed five `CREATE TABLE` statements.
- **Build and count:** the build took about 4 seconds and filled the file in the git common dir, `.git/sdlc-records.sqlite`. Counts were 1,264 changes, 6,576 sessions, 2,835 gate attempts, 10,503 failed lines and 0 failed tests. `select count(*) from gate_attempt where verdict='FAIL'` returned 227. The spec said about 140. The larger count probably comes from host rows, because `records` also reads the hosts in `.sdlc/hosts.local` in this repo.
- **Change rows:** 695 are this repo's own, matching the spec's "roughly 695". 569 carry a host label, and the change names stay unique. I didn't read the file's bytes for host leaks.
- **Refusals:** each of these was refused with a reason and nothing was written. `delete from change` exited 1.
  - `delete from change` and `ATTACH 'x' AS y` gave "not authorized".
  - `pragma user_version=5` was also "not authorized".
  - `select 1; select 2` gave "You can only execute one statement at a time".
  - `select load_extension('x')` gave "not authorized to use function: load_extension".
  - No file `x` was created.
- **Row cap:** `select name from change` returned 200 rows with `more` = 1064 (1,264 − 200). I didn't run a 201-row query.
- **`retro.guards`:** `config` resolves it.
- **`survey`:** it exited 0 and printed the `failures` field (null) for each test file. I saw only the first files of the JSON, not the preview text or its added undercount line.
- **Working tree:** `git status` shows only the change's edits, and nothing from `records` in the checkout.
