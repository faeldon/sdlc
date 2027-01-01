---
id: 812
slug: change-records-for-every-repo
kind: spec
created: 2027-01-01
updated: 2027-01-01
---

# 812 — The change records answer for every repo, and the file is reused until something changes · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Tests go in `tests/test_change_records.py` unless another file is named. Each scratch repo is built the way close leaves one.

R1. **`stage`.** Each `Sdlc-Stage` line on a change's `Close` commit becomes one row. The values are taken from what `metrics.parse_trailers()` reads as `stages`, unchanged. The columns are:
- `change` and `stage`;
- minutes: `elapsed`, `agent`, `response`, `away`, `blocked`;
- counts: `gate`, `question`, `extra`, `stops`, `prompts`, `words`;
- tokens: `tokens_in`, `tokens_cache_create`, `tokens_cache_read`, `tokens_out`.

A field the line lacks is null. For example, an older line has no `words`, and has `permission=` instead of `prompts`. `stops` is `gate + question + extra`, worked out by one helper in `metrics.py` that `summarize()` also uses for its totals. `stops` is null when any of the three is null. A test closes a hand-built change whose lines give known values and gets exactly those rows. A second test uses an older line and gets null, never 0, for each field that line lacks.

R2. **`review`.** Each closed change gets one row: `change`, then `state` in `_review_at()`'s words:
- `file`: its own commit holds `findings.md`;
- `trailer`: it has only the `Sdlc-Findings` counts;
- `unknown`: it has neither.

Then the counts from the `Sdlc-Findings` trailer on its own commit: `important`, `nit`, `preexisting`, `fresh`, `fresh_wrong` and `agents`. Each count is null when there is no trailer or the trailer lacks that key. A test builds one change in each state. The `unknown` change's counts are null, never 0. A trailer from before `fresh` gives a null `fresh`.

R3. **`finding`.** Each finding in the `findings.md` at a change's own commit becomes one row: `change`, `id`, `rank`, `pass`, `disposition`, `by`, `title`, `class`, `evidence`, `reason`. The file is parsed by `sdlc._findings_from_text()` alone. `by` is kept as written, and is null for ship's own passes. So a factory reviewer's finding keeps its role and is never counted as ship's. A test checks that:
- a `By: code` finding holds `code`, and one with no `By:` holds null;
- a section that doesn't parse gives no row;
- stubbing `_findings_from_text()` changes the rows, which proves the module has no parser of its own.

R4. **`fixed_bug`.** Each bug a change fixes becomes one row, taken from its intent's `fixes:` and its `Close` commit's `Sdlc-Fixes:` lines, each id once. The columns are:
- `change`, `bug`, `severity`, `reported`, `paths`;
- `introduced_by`, as the line records it;
- `introducer`, the closed change that `introduced_by` names by `sdlc.names_change()`, or null where it names none.

`unknown` is null. A bug on `fixes:` with no `Sdlc-Fixes` line gets a row whose details are all null. Building the table never asks GitHub. A test sets `[register] backend = "issues"` with a fake `gh` that fails the test if it is called. The details stay as recorded, and `unknown` stays null.

R5. **Any repo gets an answer.** A scratch repo with no factory, no remote, no product doc and only hand-built changes gets rows in `stage`, `review`, `finding` and `fixed_bug`. Its changes' `Close` commits carry `Sdlc-Stage` and `Sdlc-Fixes`, and their own commits carry `findings.md` and `Sdlc-Findings`. In that repo, `sdlc.py records` answers one query joining `finding` to `fixed_bug` on `introducer` ("what did review find, and what got through?") and one query over `stage`, and neither comes back empty. Test: `test_records_answer_in_a_repo_with_no_factory`.

R6. **Other repos' rows hold counts and fixed words alone.** This applies only in the plugin's own repo with a host list. Each listed host's changes get rows in the new tables:
- `stage`: only values that are numbers (never a bool), for a stage named in `metrics.STAGES`;
- `review`: its `state` and counts;
- `finding`: its `rank`, `pass` and `disposition`, and `by` when it is one of `sdlc.FINDING_BY`. No `id`, `title`, `class`, `evidence` or `reason`.
- `fixed_bug`: `severity` only when it is one of the guide's severity words, `reported` only when shaped as a date, and `introducer` as the host's own label `host-<k>:<n>`. No `bug`, `introduced_by` or `paths`.

Every string passes `_scrub()` before it is stored. A test plants a marker string in a host's title, evidence, class, reason, bug id and paths, and finds it in no cell of any table.

R7. **The file keeps what it was built from.** The file holds a one-row `built` table with one `key`: a SHA-256 over these parts, each read in the same pass that builds the file:
1. the base branch's name and the commit it points at here;
2. the test names the build matched by (each kept case's `test` and `file`);
3. `sdlc.plugin_version()`;
4. a digest of every `.py` file in the running plugin's `scripts/` (`RECORDS_CODE`);
5. the config `load_config()` resolved, whole;
6. only in the plugin's own repo with a host list: the list's text, each listed row's state word and the commit it would be read at, and the words host rows are scrubbed to.

The key is written in the same transaction as the rows, before `os.replace`. The file holds only the digest, so no host commit id is in it. `built` is not in `TABLES`, `--schema` or `tables`.

R8. **A second query reuses the file.** When the key `records` works out equals the stored one, the query runs on the file as it is and the output says `"rebuilt": false`. Otherwise the file is rebuilt as 811 builds it, and the output says `"rebuilt": true`. A test runs a query, then stubs `change_records.build` to raise and runs a second one: the second answers with `"rebuilt": false`.

R9. **Each part, changed alone, rebuilds.** There is one test per part in R7, each changing that part alone after a first query:
- a commit on the base branch;
- a commit on a listed host's base branch (own repo stubbed true);
- `TEST_CASES` rewritten with another case name;
- `plugin_version()` stubbed to another version;
- a `[retro] guards` entry added to `.sdlc/config.toml`;
- a file edited under a scratch `RECORDS_CODE`;
- a line added to `.sdlc/hosts.local`.

Each sees `"rebuilt": true` and the new rows.

R10. **It rebuilds whenever it can't tell.** In each of these cases the key is none, matches nothing, and every query rebuilds:
- a file with no `built` table, which is the file 811 left;
- a file that isn't SQLite;
- a base branch that doesn't resolve;
- a listed host whose state is `failed`;
- a `RECORDS_CODE` file that can't be read.

There is one test for each case.

R11. **The retrospective and the survey read the same file, and their figures don't change.**
- `_failures()`, behind both `retro`'s JSON run and `_report_failures()`, reads the file through `_records_current()`. That function works out R7's key, rebuilds a stale file as `records` does (hosts included), and opens it read-only.
- `_survey_failures()` reads the file only when it is current. Otherwise it builds in memory as today and writes nothing, so `test_survey_writes_nothing` (in `tests/test_retro.py`) passes unchanged.
- Where the file can't be written or opened, each builds in memory as today.

A test builds the fixture's figures both ways: through the file, and with the file unavailable (`_ledger_dir` stubbed to None). `_failures()` and `_survey_failures()` give equal output. A second `retro` run with nothing changed doesn't rebuild.

R12. **811's tables keep their names and meaning.** `--schema` prints the five existing `CREATE TABLE` statements byte for byte as before, followed by the four new ones. A test pins the five as literals, and the existing `test_records_schema_prints_each_create` now counts 9. The query guard is unchanged, and its tests stay as they are.

R13. **The docs say the rule.** These docs say the reuse rule, the four tables, `rebuilt`, the null rule and what other repos' rows hold:
- `docs/REFERENCE.md`, *The change records: `sdlc.py records`*;
- `docs/FEATURES.md`, the `change records` entry, which no longer says "rebuilds … each run";
- the `scripts/change_records.py` row in the *Layout* table of `docs/CONTRIBUTING.md`.

Check: `checks.md` section *The records docs say the reuse rule*.

## Design

**Where each piece lives.**
- `change_records.py` stays pure. It gains the four tables in `TABLES`, a `built` table outside it, and `read_key(conn)` / `write_key(conn, key)`. It fills the new rows from dicts it is handed and parses no text.
- `retro.py` does everything that reads git or files: the key's parts, the reading of findings, and the choice of reuse or rebuild.

**Filling the rows.** `build()` already gets each change's row and `rec`. `rec["metrics"]` (the `Close` commit's trailers, through `parse_trailers()`) gives `stages` and `fixes`. `rec["findings"]` gives the `Sdlc-Findings` counts and `rec["fixes"]` the intent's `fixes:`. So the new tables need no new reading of commit bodies.

`findings.md` is already among `_record_paths()`, which `_records_readers()` batch-reads. `_review_at()` is changed to take a `show` instead of calling `_records_at()` itself. `bugs_retro()` keeps calling it as before, and the build hands each change's `review` (state, counts, entries) to `build()` beside `records_of`.

`introducer` is resolved in `retro.py` by the same `names_change()` walk over history's names that `bugs_retro()`'s `introducer()` uses, and is handed in as text. `stops` uses a new `metrics.stops(stage)` that `summarize()` calls too, so the rule lives in one place.

**Other repos.** `_records_host()` adds each host change's stage numbers, review row, finding words and fixed-bug words. Every string goes through the `_scrub()` it already runs, with `FINDING_BY`, the ranks, passes, dispositions and the guide's severity words added to `words`.

**The key.** `_records_key(home, cfg, cases)` returns the digest, or None when any part can't be read. The parts are hashed as sorted-key JSON. Reading a host's head reuses the first half of `read_host()`: main root, base, `_read_at()` and `rev-parse`. That half is split out as `_host_at(path)` and called by both, so it isn't copied. `_read_hosts()`'s full history read runs only on a rebuild.

**Reuse or rebuild.** `_records_current(home, cfg, cases, write)` works out the key, then:
1. If the key is not None, it opens the file read-only and compares the stored key. On a match it returns the connection with `rebuilt=False`.
2. Otherwise, with `write`, it builds as `cmd_records()` does today, into a temporary name, writes the key and calls `os.replace`, then returns the file read-only with `rebuilt=True`.
3. Without `write`, or when the build or the replace raises `OSError` or `sqlite3.Error`, it returns `_records_conn()`'s in-memory connection.

`cmd_records()` calls it with `write=True` and keeps its current refusal when the build fails. `_failures()` also calls it with `write=True`. `_survey_failures()` calls it with `write=False`.

**Edge cases.**
- Two processes building at once each use their own temporary name, and the last `os.replace` wins. Both builds are whole.
- On Windows, a replace over a file another process holds open raises `OSError`. `records` refuses with the old file left, and the retrospective falls back to memory.
- Each worktree of this repo runs its own `scripts/`, so a worktree with changed code rebuilds the shared file, and the next worktree with other code rebuilds it back. That is correct, only slower.

**The name** stays "change records" throughout, and no identifier says "metrics".

## Contracts touched

- **Modules loaded by path; a pure module runs no subprocess.** `change_records.py` gains only SQLite statements and dict handling. Every git read and file read is in `retro.py`, which already loads it by path (`test_modules.py`'s 811 R3 test stands).
- **`records` in neither `READ_ONLY` nor `ALLOW_RULES`.** Unchanged, and no skill runs it.
- **The trailer format is a contract: read, never redefined.** No trailer is added or changed. Rows come from `parse_trailers()` and `_findings_from_text()`, which already exist. `metrics.stops()` is a refactor of a sum `summarize()` already does, and the numbers written are unchanged.
- **Writes with no WAIT, state like the main lock.** `RECORDS_FILE` is already one of them, and the `built` table is inside it. `retro` now refreshes it as well as writing `TEST_CASES`, which it already does. The *Retrospectives* map line ("read-only but for its report") already lives with that one state write, and this adds a second of the same kind, so the map needs no change. The survey still writes nothing (676 R6).
- **Nothing about a project.** Host rows keep numbers, fixed words and their own `host-<k>` labels (R6). The key holds a digest, never a host's commit id or path.
- **Windows.** No new text write. Files are hashed as bytes, and paths are compared with `as_posix()`.
- **`git.base`.** The key reads `cfg["git"]["base"]` as `trunk` and never names `main`.
- **Review's "a finding counted for the wrong reviewer."** `finding.by` is stored as written. The `review` counts are the trailer's, which count ship's own findings alone.
- **Review's "a new rule blind to a kind already there."** R1–R4 name every older shape: stage lines without `words` or `prompts`, `findings.md` before `By:`, `Sdlc-Fixes` before `paths=`, a change with only the trailer, and a `Close` commit with no trailers.

No invariant needs to change.

## Alternatives rejected

- **Dropping the file and building in memory every time.** It would stop storing the file to no purpose, but every query, retrospective and survey would still pay the full rebuild, 3.7 s here.
- **Adding only the newly closed changes.** A full rebuild is quick and can't drift from git, while an incremental one would need rules for rewritten history and changed readers.
- **Refreshing the file when a change closes.** It misses a teammate's changes, which arrive by a pull, and it would put a write into close for a file close never reads.
- **Staleness by file times** (the ref's or the config's mtime). A pull, a checkout or a copied repo can move content without moving the time the check looks at. Comparing digests of what was read can't be fooled that way.
- **The key in a sidecar file, or in `PRAGMA user_version`.** A sidecar isn't replaced atomically with the file, and `user_version` holds 32 bits, too few for a digest that must never match by chance.
- **Storing the key's parts, not their digest.** The notes say the file "keeps what it was built from". The parts would put host commit ids into a file a query prints from. A digest decides the same thing.
- **A hand-bumped schema version instead of the code digest.** It is a rule someone forgets to follow. In this repo the plugin is read in place, so the version doesn't move with each edit. The digest is a fact.
- **A parser of `Sdlc-*` lines or `findings.md` inside `change_records.py`.** That would be a second reader that drifts from the first.
- **Filling unknown fix details from GitHub** (`fixed_bugs()`). It needs the network, and the file would then hold what git doesn't.
- **Open bugs from the register as "what got through."** A register on issues isn't in git. A fixed bug's `Sdlc-Fixes` line is what close writes for every repo.
- **Tables for `Sdlc-Totals`, `Sdlc-Rework`, `Sdlc-Review` and `Sdlc-Lead`.** The Outcome asks for findings, what got through, and each stage's time, tokens and stops. Each of these can be added later the same way.
- **`retro.indicators`' rows.** They are measured once per retrospective, too rarely to set beside single changes, and each committed report keeps them.
- **The survey rebuilding and writing the file.** It would break 676's promise that the survey writes nothing before its WAIT. It reads a current file and otherwise builds in memory.

## Verification

- `./check.sh`: ruff and the format check are clean. pytest passes, with the new tests in `tests/test_change_records.py` and `test_survey_writes_nothing` unchanged. `claude plugin validate --strict` passes.
- `uv run --group dev pytest tests/test_change_records.py tests/test_retro.py -q -n auto --dist worksteal` passes.
- The person runs, in this repo, `uv run --quiet --script scripts/sdlc.py records 'select stage, count(*), sum(stops) from stage group by stage'` twice. The first prints `"rebuilt": true` after a few seconds. The second prints `"rebuilt": false` in well under a second with the same rows. After a `git commit --allow-empty` on the base branch, the next run prints `"rebuilt": true`.
- The person runs one query in a host repo with no factory, for example `select f.change, f.rank, f.disposition, b.bug from finding f left join fixed_bug b on b.introducer = f.change`, and gets rows.
- The person runs `/sdlc:retro` and `/sdlc:survey` once each. The failures table and the survey's "failed in N recorded gates" lines match the last report's figures for the same window.

