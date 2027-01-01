---
id: 811
slug: query-change-records
kind: spec
created: 2027-01-01
updated: 2027-01-01
---

# 811 — Query a repo's change records, and see when a test last failed · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

R1. `sdlc.py records` rebuilds `sdlc-records.sqlite` in the git common dir from history each time it
runs. It writes it to a temporary name first, then puts it in place with `os.replace`, so a run that
fails partway leaves the old file whole. It never writes inside a checkout. A test in
`tests/test_change_records.py` closes two changes in a scratch repo and runs `records`. It fails if
the file isn't in the git common dir, if `git status --porcelain` shows anything in the main
checkout, or if a run after a third close still shows two changes.

R2. The file holds the tables `change`, `session`, `gate_attempt`, `failed_line` and `failed_test`,
with the columns listed under Design. `records --schema` prints each table's `CREATE` statement. A
test built from a fixture fails if a table or column is missing. It also fails if a row differs from
what `closed_changes()`, `parse_costs()` and `read_gate_attempts()` give for the same records.

R3. The build parses no record text of its own. It reads changes through `closed_changes()`, a
change's files through `retro._records_at()`, gate files through `run_records.gate_kind()`,
`run_records.HAND_GATE` and `read_gate_attempts()`, and sessions through `parse_costs()`. The new
module is pure: no subprocess, no import of `sdlc.py`. `tests/test_modules.py` fails if it is
imported, or isn't bound the way the other pure modules are. The `checks.md` section *The readers
are reused* fails if the module stops calling `read_gate_attempts` and `parse_costs`, or holds a gate
record's own headings (`## Attempt`, `Verdict:`).

R4. A query can't change the file, open another one or reach anything else. The file is opened
`mode=ro` and an authorizer allows only reads, selects and functions other than `load_extension`.
Each of these is refused with exit 1 and a reason, and the file's sha256 is the same before and after:
`INSERT`, `UPDATE`, `DELETE`, `CREATE`, `DROP`, `ATTACH`, a writing `PRAGMA`, `load_extension()`,
and two statements in one query. A test checks each case, and it also fails if `ATTACH 'x' AS y`
leaves a file named `x`.

R5. `records '<query>'` prints one JSON object: the file's path, the rows each table holds, the day of
the test names it matched by (null with none), and the query's `columns` and `rows`. It prints at most
`ROWS_SHOWN` (200) rows and gives the number it left out as `more`. A test fails on a 201-row query
that prints 201 rows or no `more: 1`.

R6. `failed_test` gets one row for each failed attempt (`Verdict: FAIL`) and each kept test case
whose name and file stem both appear as whole words on one line of that attempt's kept output. Where
the case names no file, its classname's last part stands in for the stem. A parametrised case
(`test_y[a]`) is a case of its own. A case named on two lines of one attempt is one row. `test_a`
never matches inside `test_ab`. A test over a fixture tail checks each of these.

R7. `sdlc.py retro`'s JSON run keeps test names when `_times()` reads `ok`. It writes each case's id,
file, seconds and whether it was skipped, with the day, to `TEST_CASES`
(`sdlc-retro-cases.json`) in the git common dir. That is a write with no WAIT, state like the main
lock: its comment says so, and it joins `WRITES_WITH_NO_WAIT` in `tests/test_modules.py`, whose
scan fails otherwise. A `failed` or `unset` reading leaves the kept file as it was. Where none is
kept, `records` still builds, leaves `failed_test` empty and prints `names: null`. A test covers
the keep, the reading that leaves it alone, and the missing file.

R8. Rows from other repos exist only in the plugin's own repo with `.sdlc/hosts.local`, and only in `change` and `gate_attempt`. Each one is labelled `host-<k>`, `k` by the list's order, with the change named `host-<k>:<n>`. They come after `_host_safe()`, and every string left in them is a word of `_vocabulary()`, one of the gate record's fixed words (kinds, verdicts, scopes, remotes, `check`), or a `change` row's `close_at`, `claude`, `models` or `plugin`, each kept only when it is shaped as a date, a version or a Claude model name (`claude-…`, or `opus`, `sonnet`, `haiku` or `fable`), else null. There are no `session`, `failed_line` or `failed_test` rows for a host, and no commit id. A test gives a host fixture a unique title, slug, path, test name and a model name of another shape, and fails if any of them appears anywhere in the file's bytes, or if a well-shaped close date, version or model is missing from its row. It also fails if any host row is written outside the plugin's own repo. (changed by D5)

R9. A new config key, `retro.guards` (default `[]`), lists a repo's guard tests. An entry names a
kept case when it equals the case's id, or is the start of the id with `::` or `[` right after it.
It is in `CONFIG_KEYS` and `LIST_KEYS`, and `sdlc.py config` resolves it. A test fails if the
default or that matching rule changes.

R10. `sdlc.py retro`'s JSON gains `tests.failures`. It has one row for each of `_times()`'s
`slowest` and each guard, each with its `test`, `file`, `guard`, `failed` (the recorded gate
attempts that name it), and `last` (the change, its close date, and the `claude` and `models` it ran
on, null with none). It also has `coverage` (attempts recorded, failed, and those naming a test),
`note` (`FAILURES_NOTE`, saying the figures undercount), and a `state`. The state is `unset` without
`retro.test_times`, `none` with no gate attempt recorded, else `ok`. A guard no kept case matches
is a row with `state: unmatched`. A test over a fixture with two failed attempts fails on any wrong
field.

R11. No figure lists every test that never failed, and no text calls a test quiet, useless or ready
to remove. A test fails if `failures` holds more rows than `slowest` plus the guards. It also fails
if the new constants or the rendered table hold the words `quiet`, `useless`, `unused` or `remove`.
Nothing this change adds edits or deletes a test.

R12. The report's `## Tests` gets a second table after the times table, under its own header
(`FAILURES_HEAD`, never `TESTS_HEAD`), then `FAILURES_NOTE`. Its rows are rebuilt in memory at
report time from the `TEST_CASES` kept for the report's day. With no cases kept that day, no
`retro.test_times`, or no gate attempt, the table is one "Nothing recorded: <why>" sentence. A test
renders all four states. It also fails if `_last_rows()` reads the times table back differently
from before.

R13. Each test file `survey` lists gains `failures`: its kept cases' failed attempts, counted once
each, and the last one. The preview's line for the file gives `failed in <n> recorded gates, last
<date>`, or `nothing recorded`. One added line says these are gate records alone, a minimum. `survey`
still writes nothing and runs no host command. A test fails if a file's figure is wrong, if the
preview passes 40 lines for the default list, or if `survey` writes anything.

R14. A repo with no factory records, no `retro.test_times`, no guard and no kept cases gets
`records`, `retro` and `survey` exiting 0, with "nothing recorded" where a figure would be and no
traceback. A test runs all three on a bare scratch repo.

R15. A change's runtime (the Claude Code versions, models and plugin version it ran on) is read by
one function, `_ran_on()`. It reads `Sdlc-Runtime` and falls back to `Sdlc-Role`'s `model=` for a
change closed before that line. `_underneath_side()` and the failures' `last` both use it.
`tests/test_retro.py`'s existing underneath tests still pass unchanged. A new test fails if a change
with only `Sdlc-Role` lines gives no models.

R16. The build and the query run on Windows. Nothing platform-specific is imported, and paths in rows
are `as_posix()`. R4's and R6's tests are marked `portable`, so CI's Windows job runs them.

R17. `records` stays out of `READ_ONLY` and `ALLOW_RULES`, and no skill's `allowed-tools` runs it.
The `checks.md` section *Records asks first* fails if `records` appears in either list or in a skill.

R18. The docs say what was added. `docs/REFERENCE.md` names `sdlc.py records`, its file, its tables,
`retro.guards` and the new figures. `docs/CONTRIBUTING.md`'s *Layout* has a row for the module.
`docs/FEATURES.md` maps the command and the key, which `tests/test_feature_map.py` already fails
without. `skills/retro/SKILL.md`'s `tests` entry and `skills/survey/SKILL.md`'s Step 0 describe
`failures`. The `checks.md` section *The docs name it* fails if REFERENCE.md lacks `sdlc.py
records`, `sdlc-records.sqlite` or `retro.guards`.

## Design

**Assumptions, each checked in the code.**
- Python's standard library holds `sqlite3`, so there is no PEP 723 entry and nothing in the `dev`
  group.
- `sdlc._ledger_dir()` is the git common dir, where `TESTS_READING` already lives.
- Every gate file `gate_kind()` names, and the hand gate's `build/gate.md`, use the attempt format
  `read_gate_attempts()` reads. Each attempt's output tail is its last lines only.
- A gate attempt has no time of its own. When it last failed is therefore the close date of the
  change that holds it.
- `Sdlc-Runtime` on a `Close` commit gives `claude=`, `models=` and `plugin=`, and `closed_changes()`
  parses it into `metrics.runtime`.
- `runs/costs.jsonl` rows give a session's role, model, round, cost and end time.
- `retro.test_times` prints JUnit XML, and `indicators.junit_times()` reads each case's id
  (`classname::name`), `file` and `classname`.

**The module: `scripts/change_records.py`.** It is pure, in the manner of `run_records.py`, and
loaded by path by `retro.py`. It owns:
- the schema;
- `build(conn, changes, records_of, cases, hosts)`, which fills any connection. `records_of(rec)`
  returns the `(show, listing)` pair of `retro._records_at()`. `cases` is the kept case list or
  None. `hosts` are the rows already reduced by `_host_safe()`.
- `match(cases, lines)`: the R6 rule.
- `failures(conn, wanted)`: the one query behind R10, R12 and R13.
- `open_read_only(path)` and `run(conn, sql, limit)`: the R4 guard and the R5 cap.

It reads no git itself. `retro.py` gathers its inputs, as `_pipeline()` does for `run_records`.

**Tables.**
- `change`: `name`, `host`, `sha`, `close_sha`, `close_at`, `tier`, `way`, `claude`, `models`,
  `plugin`. `way` is `factory` or `manual`, from `metrics.mode`. `host` is null for this repo. The
  last three come from `_ran_on()`.
- `session`: `change`, `session`, `role`, `model`, `round`, `usd`, `ms`, `ended`. One row a session:
  its last line, as `parse_costs()` keeps its total.
- `gate_attempt`: `id`, `change`, `record`, `kind`, `n`, `attempt`, `verdict`, `exit`, `seconds`,
  `waited`, `scope`, `remote`, `source`. `kind` is one of `gate_kind()`'s kinds, or `hand` for
  `HAND_GATE`. `n` is the number in the record's name.
- `failed_line`: `attempt`, `n`, `text`. Each kept output line of a failed attempt, for this repo
  alone.
- `failed_test`: `attempt`, `test`, `file`. From `match()`.

A change built by hand gets its `change` row and, where `sdlc.py gate` ran, its hand gate's
attempts. It has no `costs.jsonl`, so it gets no session rows and needs no tables of its own.
Reading gate records alone also leaves out the tests broken on purpose in this repo's own suite to
prove they fail: those run inside a passing gate.

**The file and the query.** `cmd_records()` in `retro.py`:
1. Builds into `sdlc-records.sqlite.<pid>.tmp`, closes it, and `os.replace`s it into place. On
   Windows a replace refused because another process holds the file is a refusal, and the old file
   stays.
2. Opens the new file read-only with `file:…?mode=ro`, `uri=True`, and sets an authorizer that
   allows only `SQLITE_SELECT`, `SQLITE_READ` and `SQLITE_FUNCTION` (but `load_extension`). It never
   calls `enable_load_extension`.
3. Runs the one query. `sqlite3`'s `execute` already refuses a second statement, and the refusal is
   reported as R4 says.

`--schema` prints the `CREATE` statements instead. The file is the person's to open with any
SQLite tool afterwards, and deleting it loses nothing.

**Test names.** The names are what `retro.test_times` gives, not a runner's failure line: the plugin
reads the format, never the runner, as `CONFIG_KEYS` says of `test_times`. They are kept in
`TEST_CASES` because this repo's `test_times` refuses a suite record older than two days, so a
fresh reading isn't always there on the day of a query. It is a separate file from `TESTS_READING`,
whose docstring (674 R6) says it holds aggregates and never a test's id. The rows a match writes
still point at lines git holds: `failed_test` says which kept line of which attempt named a case.
Read this way, 112 of the 131 tests pytest's `FAILED` lines name were found here. The 15 not found
were missing from the report used, and there were 8 hits on traceback lines. So the figures are
minimums for a test that still exists. A test can also be counted where another test's traceback
names it, which `FAILURES_NOTE` says.

**Retro.**
- `_tests()` builds in memory (`:memory:`) with its fresh reading's cases as the names, and adds
  `failures`.
- `cmd_retro` keeps `TEST_CASES` beside `_keep_tests()`.
- `render_report()` rebuilds in memory from `TEST_CASES` for its day, in the same way that
  `_kept_tests()` gates on the day. It never runs `test_times` again (674 R9).
- `_ran_on()` comes out of `_underneath_side()`, which then calls it. That is the one place where
  retro's own reading moves and loses code. The rest of retro's history reading stays as it is
  (see the questions).

**Survey.** `survey()` builds in memory from `TEST_CASES` of any day and gives that day. Each listed
file's figure is over the cases whose `file` (or classname path) is that file.

**Hosts.** In the plugin's own repo with a host list, `records` reads each host the way
`hosts_figures()` does: `read_host()`, then `_host_safe()`. It then reads each host change's gate
files through `_records_at()` on the host checkout, keeps their numbers and fixed words, and runs
`_scrub()` over every row last.

### Boundaries

- **Always:** rebuild the file from git, open it read-only to query, and say that the failure
  figures undercount.
- **Asks first:** nothing in this change runs `records` unasked. It isn't in `READ_ONLY`, so the
  harness asks the person each time.
- **Never:**
  - commit the file or the kept cases;
  - reach the network, or run a host command (`retro` runs `test_times` as it already does);
  - edit, skip or remove a test;
  - name a host, its paths, titles or tests in a row;
  - list the tests that never failed.

## Contracts touched

- **Modules loaded by path.** `change_records.py` is loaded by path and is pure, as
  `run_records.py` is. It is pinned in `tests/test_modules.py` and gets a row in CONTRIBUTING.md's
  *Layout* (R3, R18).
- **Writes with no WAIT.** Two new files in the git common dir, `sdlc-records.sqlite` and
  `TEST_CASES`. Both are state like the main lock, dirty no checkout, are tagged in the words
  AGENTS.md gives, and are added to `WRITES_WITH_NO_WAIT` (R1, R7).
- **`retro` is read-only but for its report**, and `retro.test_times` runs only in `_evidence()`.
  Both still hold. The JSON run's writes stay state, beside `TESTS_READING`'s, and no new place runs
  a host command.
- **`survey` writes nothing and runs no host command** (676 R6). It builds in memory (R13).
- **`READ_ONLY` and `ALLOW_RULES`.** Unchanged. `records` stays out (R17), so the AGENTS.md rule
  that "an `allowed-tools` rule that lets a command that writes run without asking" is Tier 2 isn't
  reached.
- **No host named** (`_host_safe()`, `_scrub()`, `test_nothing_local.py`). Host rows go through both,
  and R8's test reads the file's bytes. Test data uses neutral names.
- **Scripts run on Windows** (`tests/test_windows.py`). `sqlite3` is on every platform, `os.replace`
  is used, rows are POSIX, and R16's tests are portable.
- **Script dependencies.** None added, so the PEP 723 block and the `dev` group are unchanged.
- **The retrospective's surface** is built from the code, and `docs/FEATURES.md` maps it. The new
  command and key are mapped there (R18).
- **Setup's `breaking`.** None: `retro.guards` is a new key whose default keeps today's behaviour,
  and no template heading is read anew.

None of these needs to change.

## Alternatives rejected

- **A key for a runner's failure line** (a regex, such as pytest's `FAILED <id>`). It would keep git
  the only source of names, and would find renamed tests. But each host would have to write a regex
  for its runner before seeing any figure, and the plugin would be learning runners where today it
  reads only a format. Matching the JUnit names found 112 of 131 here with no key. This stays the
  person's call (see the questions).
- **Guards as a marker in the test** (`@pytest.mark.guard`). The script can't see a marker without
  running or parsing the runner, and each language marks differently. A config key is read by
  `config` like every other host choice.
- **Updating the file in place.** That needs a sync, a staleness rule and migrations. Rebuilding
  takes about a quarter of a second here and needs none.
- **DuckDB, a service, or a cloud store.** DuckDB is a new dependency. A service or store breaks "no
  network". The person chose the local file first. A bucket in the person's own account, and Claude
  Code's OpenTelemetry export, stay later work, each on its own.
- **Tables for review findings and landing steps now.** They were proposed in the notes but are not
  in the intent. Each table is another reader to pin, so add one when a question needs it.
- **Keeping test ids in `TESTS_READING`.** That would bump its version and break 674's
  "aggregates alone" rule for the reading the times table renders. A separate file keeps that rule.
- **Moving retro's history reading onto the file.** The intent asks this only where it deletes code,
  with every figure unchanged. Only `_ran_on()` qualifies here. The rest of the move is a change of
  its own, checked figure by figure.
- **A list of quiet tests, or a "quiet" rule** (by days, by gates, or by a model change). About 98%
  of this repo's tests would be on it, and a word would claim more than gate records can show. The
  report gives the facts, and a person decides.
- **Taking away instead of adding.** Nothing that exists can answer this. Git can't be queried by
  field, and the telemetry never sees a gate record. What is taken away is the duplicate runtime
  reading, through `_ran_on()`.

## Verification

- `./check.sh`: ruff, the format check, `pytest --static`, the suite and both validates all pass.
  `tests/test_change_records.py`, `tests/test_retro.py`, `tests/test_modules.py` and
  `tests/test_feature_map.py` are among the tests run.
- `uv run --group dev pytest -q -m portable`: R4's and R6's tests pass. This is what CI's Windows
  job runs.
- `uv run --quiet --script scripts/sdlc.py records --schema`: five `CREATE TABLE` statements.
- `uv run --quiet --script scripts/sdlc.py records "select count(*) from gate_attempt where verdict = 'FAIL'"`:
  about 140 on this repo's history (136 gate records held a failed attempt on 2027-01-01). The
  `change` table should hold roughly 695 rows and finish building in a few seconds. If it takes
  much longer, the plan reads the listings in fewer git calls.
- `uv run --quiet --script scripts/sdlc.py records "delete from change"`: exit 1, saying why.
- The person's checks:
  - Build the suite record (`uv run --group dev python tests/suite_tally.py build`), run
    `/sdlc:retro`, and read the failures table under `## Tests`. Each slowest test shows its count,
    or "nothing recorded", with the undercount sentence after it.
  - Run `/sdlc:survey` and check the preview's failure figures.
  - The skills' cases for `retro` and `survey` (`sdlc.py run-cases`) are a paid run, the person's to
    choose.

