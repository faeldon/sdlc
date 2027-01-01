---
id: 813
slug: save-questions-for-the-retrospective
kind: spec
created: 2027-01-01
updated: 2027-01-01
---

# 813 — A repo saves its own questions, and the retrospective answers them · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2027-01-01-15

Facts checked in the code before these were written:
- `change_records.run()` runs one statement with no parameters and no time limit.
- `_authorize()` allows reads, selects and every function except `load_extension`.
- `_records_current()` is called today only by `_failures()` (with `write=True`) and by the survey (with `write=False`).
- `_records_write()` puts other repos' rows into the file through `_records_hosts()`, in the plugin's own repo with a host list. The in-memory build (`_records_conn()` with no `hosts`) holds none of them.
- `_records_hosts()` calls `_read_hosts(home)` with `discover` left at `True`, so every rebuild runs `claude plugin list` and then throws the `unlisted` result away.
- The report's tables are read back by their exact header line (`indicators.report_rows()`).
- `TEMPLATE_READS["retro.md"]` requires only the Scorecard, Spend and Indicators headings and placeholders.
- A landed finding's disposition is one of `sdlc.COUNTED`: `fixed`, `recorded`, `wrong`, `intentional` or `minor`.

1. **R1. A saved question is a committed file.**
   - Where it lives: the plugin ships its questions in `questions/*.sql` at the plugin root, read in place. A repo's questions are `.sdlc/questions/*.sql`, read from the base branch's commit (`git ls-tree` and `git show` at `cfg["git"]["base"]`), never from the checkout.
   - What it holds: the question's name is the file's stem. Its first line, `-- <what it answers>`, is its `asks`. The rest is its one query.
   - Overriding and turning off: a repo file with the same name as a plugin file replaces it. A repo file that holds no statement (only comments or blank lines) turns that name off.
   - Tests:
     - `test_a_repo_question_replaces_the_plugins_of_its_name`
     - `test_a_question_with_no_statement_is_off`
     - `test_a_question_only_the_checkout_holds_is_never_read`: an uncommitted file is not read, and an uncommitted edit to a committed file leaves the committed text in force.
2. **R2. `retro`'s JSON gains a `questions` list**, in name order.
   - Each entry holds `name`, `asks`, `source` (`plugin` or `repo`), `state` (`ok`, `failed`, `timed_out` or `off`), `columns`, `rows`, `more` and `why` (null unless `failed` or `timed_out`).
   - An `off` entry holds only its name, source and state.
   - With no base branch, the repo's questions are not read, `problems` says so, and the plugin's questions still run.
   - Test: `test_retro_answers_each_saved_question`.
3. **R3. The report gets a `## Questions` section.**
   - `templates/retro.md` gains `## Questions` with `{{questions}}`, placed right after `## Indicators`, and the template's note names it.
   - Each question that isn't off renders as `**<name>**: <asks>`, then either its table or one line saying why it has no answer.
   - Cells go through `indicators.cell()`, with line breaks turned into spaces, cut at `indicators.NAME_MAX` characters, a null as `—` and a blob as its length in bytes.
   - When rows were cut, the table ends with `…and <more> more rows.`
   - With no question on, the section is one sentence saying the plugin's questions are off and the repo saves none.
   - `{{questions}}` is not added to `TEMPLATE_READS`, so a host's override without it renders exactly as before.
   - Tests:
     - `test_the_report_shows_each_questions_answer`
     - `test_a_report_template_without_questions_renders_as_before`
     - `test_the_report_and_retro_give_one_answer_a_day`: for one day and one history, the report's answers match the `questions` in `retro`'s JSON.
4. **R4. A question runs under the guard `sdlc.py records` has, plus one more refusal.**
   - The existing guard: read-only, one statement, no `load_extension`.
   - The addition: the question's authorizer refuses any read of `failed_line`.
   - A refused question is `failed`, with SQLite's reason.
   - `sdlc.py records` keeps today's guard, and its `failed_line` reads stay allowed.
   - Tests:
     - `test_a_question_cannot_read_failed_output_lines`
     - `test_a_question_that_writes_is_refused_in_its_place`
     - `test_a_question_of_two_statements_is_refused`
     - `test_records_still_reads_failed_lines`
5. **R5. No question runs longer than `QUESTION_SECONDS` (10).**
   - `change_records.run()` takes an optional time limit and enforces it with `set_progress_handler`. A statement past the limit, counting `more` included, returns `timed_out`.
   - The handler is cleared before the next question runs.
   - Test: `test_a_question_past_its_time_is_stopped_and_the_next_runs`, using a recursive CTE that never ends.
6. **R6. A question that fails never stops the retrospective.** Each of these is that question's own `failed` entry with its `why`, and `retro` and `retro-commit` still exit 0:
   - a file that isn't UTF-8;
   - a first line that isn't `-- <text>`;
   - a stem that isn't `[a-z0-9][a-z0-9-]*`;
   - a query SQLite refuses;
   - a parameter the run doesn't bind.

   Test: `test_a_broken_question_says_why_and_the_retrospective_carries_on`.
7. **R7. A question only ever sees this repo's changes.**
   - Questions run on an in-memory copy of the run's reading (`Connection.backup`). `change_records.own_only()` removes from that copy every row of another repo, in every table in `TABLES`: by `change` for a table keyed by change, and by `attempt` for a table keyed by attempt. It also drops the `built` table.
   - So the answer is the same whether the file was reused, rebuilt or built in memory.
   - Tests:
     - `test_a_question_never_counts_another_repos_rows`
     - `test_a_questions_answer_is_the_same_on_every_reading`
     - `test_every_records_table_is_keyed_by_change_or_attempt`: a table added later with neither key fails here, so it can't leak another repo's rows.
8. **R8. A question can ask about the window.** Each statement gets three named parameters:
   - `:window`: a JSON array of the window's closed changes' names, exactly the `changes` `retro` gives, read with `json_each(:window)`;
   - `:since`: the last retrospective's date, or null;
   - `:today`.

   Tests:
   - `test_a_question_reads_the_window_by_its_names`: a change closed before the last retrospective is left out, even when its close time comes after the retrospective's date.
   - `test_json_each_passes_the_question_guard`
9. **R9. One reading of the records per run.**
   - `retro()` opens the records once, through `_records_current(write=True)` with this run's test cases. `_failures()` and the questions share that one connection.
   - `retro_report()` does the same with the cases kept for its day, the same ones `_report_failures()` reads.
   - When `retro.test_times` is unset and every question is off, nothing opens the records.
   - Test: `test_one_run_reads_the_records_once`, which counts the calls a stand-in sees: 1 with both needs, 0 with neither.
10. **R10. At most `QUESTION_ROWS` (20) rows** of a question are kept, in the JSON and the report, and the rest are counted in `more`. Test: `test_a_question_keeps_twenty_rows_and_counts_the_rest`.
11. **R11. A question can't pass itself off as a read-back table.** If a question's columns exactly match a table header the next retrospective reads back (`INDICATOR_HEAD`, `SCORECARD_HEAD`, `TESTS_HEAD` or `FAILURES_HEAD`), the question is `failed` with why, so its rows are never read back as those figures. Test: `test_a_question_shaped_as_a_read_back_table_is_refused`.
12. **R12. The plugin ships two questions that make sense in any repo.** Both read the window, neither reads `session`, and both use only the tables any close fills.
    - **`stops-by-stage`**, from `stage`: per stage, over the window's changes, its columns are:
      - `stage`;
      - `measured`: the changes with a row for that stage;
      - `stops`: the person's stops, summed;
      - `response_minutes` and `away_minutes`, summed.

      A null is left out of a sum, never read as 0. Stages come in the order the `Close` commits record them (`MIN(rowid)`), never from a list of the plugin's stage names.
    - **`bugs-past-review`**, from `fixed_bug`, `review` and `finding`: per `severity` (null shown as `—`), over the bugs the window's changes fixed, its columns are:
      - `fixed`: the bugs fixed;
      - `traced`: those with an `introducer`, a closed change;
      - `reviewed`: those whose introducer's `review` row has `state` `file`, so its findings can be read;
      - `left_unfixed`: those whose introducer's review holds at least one finding with disposition `minor`, `wrong`, `intentional` or `recorded`.

      Its `-- ` line and its column names say only that the review left a finding unfixed. They never say the finding was the bug, or that review saw it.
    - Tests:
      - `test_every_shipped_question_is_well_formed`: name shape, a `-- ` line, one statement.
      - `test_each_shipped_question_answers_in_a_repo_with_no_factory`: on a fixture of hand-built changes alone, each is `ok` with at least one row.
      - `test_a_first_retrospective_answers_every_shipped_question`: on an empty history, each is `ok` with no rows.
      - `test_stops_by_stage_leaves_a_null_out_of_its_sums`
      - `test_bugs_past_review_counts_each_step_apart`. Its fixture holds four bugs:
        - one with no introducer: counted in `fixed` alone;
        - one whose introducer's review is `trailer` only: counted up to `traced`;
        - one whose introducer's findings are all `fixed`: counted up to `reviewed`;
        - one whose introducer has a `minor` finding: counted in all four.
      - `test_a_bug_fixed_before_the_window_is_not_counted`
    - Check: the `checks.md` section *The bugs question claims no finding was the bug*. It greps the file's `-- ` line and its `AS` column names for `caught`, `missed`, `named` and `was the bug`, and exits 0 only when none is found.
13. **R13. This repo's own question is a file here, and no plugin code names it.**
    - `.sdlc/questions/code-review-trial.sql` asks how the `/code-review` trial is going: the changes with a `code-review` session and the dollars each cost.
    - Check: the `checks.md` section *This repo's question is a file, and no plugin code names it*. It fails when the file is missing from the branch, or when `git grep -n code-review-trial` finds it anywhere outside `.sdlc/`.
14. **R14. The retro skill's Step 0 says what `questions` holds**, in one bullet, as it says the other fields. No step is added, and no `allowed-tools` rule. Check: the `checks.md` section *The retro skill names the questions field*.
15. **R15. The docs say what the change made true.**
    - `docs/REFERENCE.md`, under *Retrospectives*, gains *Your own questions: `.sdlc/questions/`*: the file's shape, overriding and turning off, the parameters, the guard and its limits, the own-changes-only rule, and the two shipped questions. Its *The change records* sentence "`/sdlc:retro`'s failure figures read the same file" names the questions too.
    - `docs/CONTRIBUTING.md`'s *Layout* and its when-a-change-reaches-a-host table gain a `questions/` row.
    - `docs/FEATURES.md` gains an entry for `.sdlc/questions/` (`Specified: docs/REFERENCE.md`, depending on `change records` and `/sdlc:retro`).
    - Checks: `tests/test_feature_map.py::test_the_feature_map_points_at_real_things` for the entry, and the `checks.md` section *The docs name the questions* for the REFERENCE and CONTRIBUTING lines.
16. **R16. `.sdlc/setup.json` is re-recorded** after the `templates/retro.md` edit. Check: `tests/test_defaults.py::test_this_repos_setup_record_is_current`.
17. **R17. Nit 2027-01-01-15.** `_records_hosts()` reads the host list with `discover=False`, so a rebuild never runs `claude plugin list`. This matters more now that every retrospective can rebuild. Test: `test_a_records_rebuild_never_lists_the_plugins`: a stand-in `sdlc.plugin_installs` that raises is never called by `_records_write()`.

## Design

**The pieces.**

- **`scripts/change_records.py`** stays pure. It gains:
  - `run(conn, sql, limit, params=None, seconds=None)`: parameters bound by name. With `seconds`, a progress handler checks `time.monotonic()` every 10,000 steps and returns `{"error": ..., "timed_out": True}` once the limit passes. The handler is always cleared in a `finally`.
  - `_authorize_question()`: `_authorize()`'s rules, plus a `SQLITE_DENY` on `SQLITE_READ` whose table (`arg1`) is `failed_line`.
  - `own_only(conn)`: removes every row whose change isn't in `change` with `host IS NULL`, table by table, choosing the key by whether the table has a `change` or an `attempt` column, then drops `built`.
  - `questions_reading(conn)`: the in-memory copy, `own_only()` applied, under `_authorize_question()`.
  - `cmd_records` calls `run()` as today, with no parameters and no time limit.
- **`scripts/retro.py`** gains:
  - `QUESTIONS_DIR` (the plugin's `questions/`), `HOST_QUESTIONS` (`.sdlc/questions`), `QUESTION_SECONDS` and `QUESTION_ROWS`.
  - `_question_files(home, cfg)`: the plugin's files, read from disk, merged by stem with the repo's, read at the base branch. The repo's take precedence, and an empty one is `off`.
  - `_parse_question(name, text)`: the stem check, the `-- ` line and the body.
  - `_questions(reading, files, window, since, today)`: each question run on one `questions_reading()` copy, and the copy closed once they are done.
  - `_questions_text(view)` for the report.
- **`retro()`** opens the reading once after `_tests()` has gathered this run's cases. It passes the reading to `_failures()`, which gets an optional `conn` and opens its own only when none is given, so its direct callers and tests read as before. Then it runs the questions with `[c["name"] for c in changes]` as the window, and closes the reading.
- **`retro_report()`** does the same through `_report_failures()` with the cases kept for its day (None when none were kept that day, as `retro()`'s JSON run would have had none). So the report and the JSON answer alike.
- **`render_report()`** gets `questions=` and fills `{{questions}}`.

**Edge cases.**

- A question that reads only `change` still gets the window parameters, because `sqlite3` ignores a named parameter the statement doesn't use.
- A `?` placeholder, or a `:name` outside the three, is SQLite's refusal, in its place.
- The copy is made once a run. A run whose reading was built in memory copies from that connection.
- When the reading can't be opened at all, `_records_current()` already falls back to building in memory, so the questions always have one.
- Other repos' rows exist only in the plugin's own repo with a host list. Everywhere else, `own_only()` removes nothing but `built`.

**Cost.** A repo with the plugin's questions on now reads the records at every retrospective, not only with `retro.test_times` set. It reuses the file when its key matches, and rebuilds it (a history walk) when it doesn't. R17 takes the plugin-list call out of that rebuild.

**The two shipped questions.**

- **`stops-by-stage`** groups `stage` rows joined to the window (`change IN (SELECT value FROM json_each(:window))`) by `stage`. It counts distinct changes as `measured` and sums `stops`, `response` and `away`, ordered by each stage's first `rowid`. The records keep the `Sdlc-Stage` lines in the order the trailers wrote them, so no stage name is listed in the query.
- **`bugs-past-review`** starts from `fixed_bug` rows whose `change` is in the window. It left-joins `review` on `review.change = fixed_bug.introducer`, and tests for an unfixed finding with `EXISTS (SELECT 1 FROM finding WHERE change = fixed_bug.introducer AND disposition IN ('minor', 'wrong', 'intentional', 'recorded'))`, counting each bug at most once at each step. What it answers is how often a bug came from a change whose review let a finding stand unfixed, never that the finding was the bug. Which finding named which bug is the retrospective's `bugs.escapes` (`names`), read from the bug's text, and no table holds it.

## Contracts touched

- **Mechanism vs. policy.** What a question asks and what its answer means are the repo's. The plugin passes the answer through unread, as it does `retro.evidence`, and ships only questions that suit any repo. No config key is added: the files are the setting, and an empty file turns one off.
- **Retrospectives: read-only but for its report.** A question reads an in-memory copy under an authorizer that refuses every write. The only write in the path is the records file's rebuild, which already exists ("a write with no WAIT, state like the main lock"), in the git common dir. No new write and no new list entry.
- **Other repos' figures are never pooled with this repo's.** R7 removes them before any question runs, by table key rather than by trusting each query to write `host IS NULL`. R7's third test keeps a future table from slipping past it.
- **`sdlc.py records` stays off every allow list, and no skill runs it.** The questions run inside `sdlc.py retro`, which the skill already runs. The query text is committed and reviewed, never the model's, as the notes' *Looked up* says.
- **A change's own numbers are printed only with `--metrics`.** Both shipped questions give aggregates alone. A repo's own question returns what its committed query chose, capped at 20 rows, as an indicator's output is.
- **`TEMPLATE_READS` and `breaking`.** `{{questions}}` is optional, like the pillar sections, so nothing new is read from a host's override and no `RETIRED_KEYS` or `TEMPLATE_READS` entry is needed. `templates/` is under `[review] irreversible`, so the deep review applies. `.sdlc/setup.json` is re-recorded (R16).
- **Nothing about a project or a workspace.** The shipped questions name only the records' own tables and words. This repo's question names `/code-review`, a Claude Code command, and lives in `.sdlc/`.
- **Modules loaded by path, pure modules.** `change_records.py` gains only `time` and `sqlite3` calls. It runs no subprocess and imports no `sdlc.py`.
- **The scripts run on Windows.** A question file is read with `encoding="utf-8"` and a bad byte is a `failed` entry (R6). Paths compared with git's listing are `as_posix()`.
- **Design rule (a prescription added).** The skill gains one bullet saying what a field holds, a fact. It gains no step. The mechanism is a script reading committed files, because running `sdlc.py records` from the skill would make the query the model's own text.
- **Review's failure classes.**
  - *A new rule blind to a kind already there*: every table in `TABLES`, every read-back header, and every landed disposition (R7, R11, R12).
  - *A doc's claim the change made false*: the *The change records* sentence (R15).

## Alternatives rejected

- **Findings by class, as a shipped question.** On a factory change, `class` holds the reviewer and the round, which the report's "Findings by who raised them" table mostly shows already. On hand-built changes, classes rarely repeat, so a count by class says little.
- **First gate pass by tier, as a shipped question.** `gate_attempt.id` is the order the records were listed in, never the order the gates ran, so it can't say which attempt came first. And only 5 of this repo's 90 hand-built changes have a gate record.
- **Medians in `stops-by-stage`.** SQLite has no median, and a query working one out by window functions is long for a shipped default. Sums with `measured` beside them let a reader divide.
- **Keys in `.sdlc/config.toml`.** A query runs to many lines, reads badly in TOML, and would add a key's worth of surface for each question.
- **Widening `retro.indicators` to take a query.** One key would then mean two things: a shell command and SQL. And `sdlc.py records` prints JSON that isn't indicator rows. This is the subtraction the intent weighs; it keeps `retro.indicators` for figures from outside the records.
- **Running `sdlc.py records` from the retro skill.** The query would be the model's text, and `records` would need an allow rule it deliberately doesn't have.
- **Copying the plugin's questions into a repo at setup (`defaults/`).** They would stop improving with the plugin, and drift would have another file kind to track. Reading them in place, with an override by name, works as templates do.
- **A config key to turn a question off.** It adds a key (G11). An empty file of the same name says the same thing in the place the question lives.
- **Leaving each query to write `host IS NULL`.** One forgotten clause would count other repos' rows as this repo's, silently.
- **Temporary views that shadow the tables.** A query that names `main.change` walks past them, and the authorizer rules needed to stop that are subtle. An own-only copy is plain.
- **A second in-memory build without hosts, just for the questions.** It walks all of history again, against the intent's *one reading*.
- **A window by date alone (`close_at >= :since`).** Where the last retrospective counted only up to an earlier commit (the `counted` case), dates don't match the window `retro` counts. `:window` is exact. `:since` is still given, for dates like a bug's `reported`.
- **Letting a repo allow `failed_line`.** Not at first: those lines hold anything a test printed, and the report is committed and often public. This can be revisited as a key of its own once a repo asks.
- **Headings for each question in the report.** A `###` per question would bring a repo's own names into the report's heading structure. A bold lead and a table keep the sections fixed.

## Verification

- `./check.sh`: the full gate. Healthy is ruff and format clean, the static budgets passing, pytest all green with the new tests above among them, and `claude plugin validate --strict` passing.
- `uv run --group dev pytest tests/test_retro.py -q -k "question or records"`: the new tests and the records tests they sit beside, all passing.
- The change's `checks.md` sections (R12, R13, R14, R15), run by `sdlc.py accept`: each exits 0.
- The person's, from the main checkout:
  - `uv run --quiet --script scripts/sdlc.py retro | jq '.questions'` shows three entries (`bugs-past-review`, `code-review-trial` and `stops-by-stage`), each `ok` or with a readable `why`, and the run finishes within a minute of today's.
  - `uv run --quiet --script scripts/sdlc.py retro --report` shows a `## Questions` section after `## Indicators`, whose tables match the JSON.
  - Read `bugs-past-review`'s `-- ` line in the report and confirm it claims no finding was the bug.

  This runs the host's `retro.evidence` and `retro.test_times`, which only a person runs here.
- Boundaries:
  - **Always:** run every question that isn't off, under the guard and the time limit, on this repo's rows alone.
  - **Asks first about:** nothing new. The report is committed behind `retro-commit`'s existing yes.
  - **Never:** let a question write, read `failed_line`, see another repo's rows, or stop a retrospective. Never add a config key, a skill step, an allow rule for `records`, or any of this repo's questions to plugin code.

