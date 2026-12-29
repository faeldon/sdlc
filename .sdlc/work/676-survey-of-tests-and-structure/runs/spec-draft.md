---
id: 676
slug: survey-of-tests-and-structure
kind: spec
created: 2026-12-29
updated: 2026-12-29
---

# 676 — A survey of tests and structure the retrospective points at · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

Taken as given, each checked in the code: change 674 has landed (`TESTS_HEAD`, `_last_rows()`'s
`tests`, `indicators.junit_files()`, the per-kind `hotspots()` and `co_change()` lists are on this
branch). No retrospective has committed a `## Tests` table or a cost row yet. The last committed
report, `.sdlc/retros/2026-12-24.md`, holds `<path>::<symbol>` indicator rows in `commits` and
`lines` only. `/sdlc:idea` already grants `Agent(Explore)`, and `test_idea_grants_explore_alone`
pins that grant. `SKILL_RUNS` marks a skill run outside any change `outside`, which leaves its use
`unmeasured`.

**The command: `sdlc.py survey`**

1. R1. `sdlc.py survey` prints one JSON object, the reading list. Its `report` field holds the
   date of the last committed retrospective report and its age in days. It is null when no
   retrospective has committed one. The rows come only from that report as committed
   (`sdlc.last_retrospective()`, then `_last_rows()`), and from git. Check:
   `test_survey_reads_the_last_committed_report_and_its_age` in `tests/test_retro.py` builds a
   scratch repo with two retrospectives. It fails if the older report's rows appear, if an
   uncommitted edit to the newer report changes the output, or if the age is wrong.
2. R2. **Test clusters, by cost.** When the report holds a Tests table, `tests` lists its files
   ranked by `Seconds:`, at most `--tests` of them (3 by default). Each entry carries its
   `seconds` and its `share`. When the file is a path on the base branch, the entry also lists the
   code files that file loads (`indicators.loads()`). A file the report names that isn't a path
   stays in the list with `path: false`. With no Tests table, `tests` lists the drifted test files
   (`indicators.drifted_tests()` over `_lookback()`), and `cost.tests` says cost is unmeasured and
   names `retro.test_times`. Check: `test_survey_ranks_test_files_by_the_reports_seconds` and
   `test_survey_falls_back_to_drifted_tests_with_cost_unmeasured`.
3. R3. **Code units, by a unit the person names.** A unit is a committed indicator row whose name
   is `<path>::<symbol>`, where `<path>` is a code file on the base branch (`_kind()`).
   - Ranking: units are grouped by their row `unit` and ranked by value under the unit `--unit`
     names, at most `--code` of them (3 by default).
   - Without `--unit`, or when the named unit has no such row, `code` is empty. `units` then lists
     each unit with its row count, and `cost.code` says why and names `retro.indicators`.
   - Each unit is joined by path with:
     - the number of lookback changes that touched its path, and the lines changed there;
     - its file's lines on the base branch;
     - the files `co_change()` pairs its path with;
     - the clusters from R2 that load it (`paid_by`).
   - A `<path>::<symbol>` row whose path is gone from the base branch goes in `unread`, with the
     reason.
   - A row naming no such unit (a directory, a label) goes in `other` and is never a unit.
   - No whole file is ever a unit.

   Check: `test_survey_ranks_code_units_only_by_a_named_unit`,
   `test_survey_keeps_rows_naming_no_unit_apart` and
   `test_survey_lists_a_gone_unit_as_unread`.
4. R4. **`--paths`** keeps only the clusters and units under the given paths, matched as
   `[review]` lists are (`sdlc.risk_paths()`). `runs` is twice the sum of the clusters, the units
   and the harness reader. There is one harness reader when there is at least one cluster, and none
   otherwise. Check: `test_survey_narrows_by_paths_and_counts_its_runs`.
5. R5. **The script words the question and the preview.** `question` names the clusters, whether
   the harness is read, the units and the unit they were ranked by, and `at most <runs> agent
   runs`. Its answers are `(yes / change the scope / no)`. `preview` lists every cluster, every
   unit with its figures, `unread`, `cost` and the report's date and age. When there are no
   clusters and no units, `question` is null and `why` says there is nothing to read. Without a
   base branch, `question` is null and `why` is `trunk_refusal()`'s text. Check:
   `test_survey_words_its_question_and_preview` and `test_survey_with_nothing_to_read_asks_nothing`.
6. R6. **`survey` runs no host command and writes nothing.** It never calls `_evidence()`,
   `_times()`, `_tests()` or `_architecture()`. With `retro.evidence`, `retro.indicators` and
   `retro.test_times` each set to a `touch` command, a run creates none of their files and leaves
   the checkout and the git common dir as they were. Check: `test_nothing_but_retro_runs_test_times`
   gains `survey` beside `vet`, `status`, `config`, `readiness` and `retro --report`, and
   `test_survey_writes_nothing` compares the state before and after a run.
7. R7. With a config that won't parse, `survey` says why and exits 1, as `tune` does. Check:
   `test_survey_refuses_a_config_that_wont_parse`.
8. R8. **`sdlc.py survey-report`** makes `.sdlc/reports/` in the main checkout, ignoring itself,
   through `_reports_dir()`. It prints `{"report": ".sdlc/reports/survey-<date>-<n>.md"}`, with a
   number no file there has yet, and writes no report itself. Neither `survey` nor `survey-report`
   is in `READ_ONLY` or `ALLOW_RULES`: `test_the_allowlist_covers_only_subcommands_that_read`
   stays as it is and fails if either is added. Both are in `HELP_ORDER` after `tune`, and both are
   registered (`test_the_permission_lists_name_registered_commands`,
   `test_help_order_names_only_registered_commands`). Check:
   `test_survey_report_gives_a_fresh_ignored_path`.

**The skill: `/sdlc:survey`**

9. R9. `skills/survey/SKILL.md` meets every skill invariant, through the existing parametrized
   tests and an entry in each table they read:
   - `test_skills_were_found` names `survey`;
   - `GATED` holds `sdlc:survey`;
   - `PREVIEW_NAMES["sdlc:survey"]` is ``["`survey`'s `preview`"]``;
   - `READS_CONFIG["sdlc:survey"]` is `["retro.test_times", "retro.indicators"]`;
   - `SKILL_RUNS["sdlc:survey"]` is `"outside"` (`test_every_skill_says_where_it_runs`).

   So it has one WAIT heading, asked in an `AskUserQuestion` dialog whose yes option previews
   `survey`'s `preview`. It has a description over 80 characters that says when not to use it, and
   `disable-model-invocation: true`. It has no side file.
10. R10. Its `allowed-tools` are exactly `AskUserQuestion`, `Read`, `Write`, `Agent(Explore)` and
    the three `Bash(...)` rules for `config`, `survey` and `survey-report`, with no plain `Agent`,
    no `Edit` and no `model:` key in the frontmatter. Check: `test_survey_grants_explore_alone`,
    modelled on `test_idea_grants_explore_alone`.
11. R11. Nothing is written before the yes. Above the WAIT heading the skill's text names no
    `Write` and no `survey-report` call. Check: `test_survey_writes_nothing_before_its_wait`,
    modelled on `test_instruct_writes_nothing_before_its_wait`.
12. R12. The skill's `SKILL.md` stays at or under 6,500 bytes (O7). Check:
    `test_survey_s_skill_stays_under_its_budget`.
13. R13. The skill's rules are stated in its text. Check: `checks.md`, section
    `survey-skill-says-its-rules`, which greps `skills/survey/SKILL.md` for each of these:
    - readers and checkers are the Explore agent, each set spawned in one message;
    - a reader's prompt holds only its rows from the reading list and their paths, never a host
      command's output or `retro.evidence`, and tells it to run no command and write nothing;
    - each checker tries to refute each finding, and gives a verdict (`holds`, `in part` or
      `does not hold`) and a corrected figure;
    - a finding that changes production code says what the fix would break and what still covers
      the behaviour;
    - the report shows the corrected figure, never the reader's;
    - the report has a `## Tests` list and a `## Code` list;
    - with `cost.code` unmeasured, the report proposes no structure seed;
    - it prints one `/sdlc:idea` line per theme, with a code theme before any test theme whose
      cost it causes;
    - it files nothing.

**The retrospective**

14. R14. **The retrospective points at the survey instead of proposing a pruning seed.**
    - Step 2's pruning-seed paragraph goes, and so does the clause "A hotspot or growing code file
      that a coupled pair backs is weighed for a split". The rest of the architecture pass stays.
    - Step 7 ends, when `tests.due`, with `Tests are due a look: run /sdlc:survey to read the
      costliest tests and the code they pay for.`
    - The `No test times` end line becomes `No test times, so /sdlc:survey ranks no test by cost:
      set retro.test_times to time them.`
    - Step 0's `tests` bullet keeps `times`, `drifted`, `due`, `slow` and `retro.test_times`.
    - Out of scope keeps "editing or deleting a test".

    Check: `test_the_retro_proposes_pruning_as_one_seed_and_edits_no_test` is rewritten in place as
    `test_the_retro_points_at_the_survey_when_tests_are_due`. It fails while the old paragraph,
    clause or end line remains, or while either new end line is missing.
15. R15. **The docs say what is now true.** In `docs/REFERENCE.md`:
    - *Retrospectives* says `due` prints the survey's end line, not a pruning pass;
    - a subsection there, *A survey of tests and structure: `/sdlc:survey`*, gives `survey`'s
      fields, `survey-report`, and that neither runs a host command.

    Check: `test_reference_names_test_times_and_its_format` needs `` `/sdlc:survey` `` and
    `` `sdlc.py survey` `` in place of "pruning pass".
16. R16. **Both maps name the skill.** `docs/FEATURES.md` gets an entry for `/sdlc:survey` with
    `Specified: skills/survey/SKILL.md`. `docs/PROCESS.md`'s retro loop gets a `/sdlc:survey` node
    (`calls: config, survey, survey-report`), its `WAIT: /sdlc:survey` node, an edge from the
    WAIT to `/sdlc:idea`, and an edge from `/sdlc:retro` to the survey. Check:
    `test_every_fixed_term_has_an_entry`, `test_the_feature_map_points_at_real_things` and
    `test_the_process_map_holds_every_stage_skill_and_wait`.
17. R17. **No doc describes the pruning pass any more, and README and AGENTS name the skill.**
    Check: `checks.md`, section `pruning-pass-retired`. It exits 0 only when:
    - `git grep -n "pruning pass" -- skills docs scripts AGENTS.md README.md .sdlc/config.toml`
      finds nothing;
    - `README.md` holds a `/sdlc:survey` row;
    - `AGENTS.md`'s list of skills that write names `survey`.

    The docstrings of `_tests()`, `_skip()` and `_lookback()`, the comment at `scripts/sdlc.py`'s
    `test_times` default, and the `retro.test_times` comment in `.sdlc/config.toml` all say what
    reads them now.

## Design

**Two commands, both in `scripts/retro.py`, with adapters in `scripts/sdlc.py`.** This follows
`tune`. `survey()` builds the reading list and `cmd_survey()` prints it. `cli_survey` takes
`--tests N`, `--code N`, `--unit <unit>` and `--paths <path…>`. Both run from the main checkout
(`sdlc.main_root()`) and read the base branch, so they give the same answer from any worktree.
`survey()` reuses what the retrospective already reads, and works nothing out again:

- **`_lookback(home, trunk)`** gives the last `ARCH_LOOKBACK` closed changes' numstat rows and
  every path on the base branch. From these come the drifted tests, each unit's touch count and
  lines changed, and the `present` set used to check a unit's path.
- **`indicators.drifted_tests()`, `co_change()` and `loads()`**, with `_kind(cfg)`, `_skip(home)`
  and `_reader(home, trunk)` for a test file's text at the base branch, as `_tests()` reads it.
- **`_line_counts(home, trunk)`**: one `git grep -c` for every file's lines.
- **`_last_rows(home, sdlc.last_retrospective(home, trunk))`**:
  - `tests` holds the Tests table's rows by figure; `Seconds: <file>` and `Share: <file>` are read
    back into `{file, seconds, share}`.
  - `indicators` holds every indicator row by `(name, unit)`. A new pure helper in
    `scripts/indicators.py`, `code_unit(name)`, splits a name at its first `::` into
    `(path, symbol)`, or returns None. That is the only new parsing, and it reads only cells the
    retrospective already wrote.

`survey()` never calls `_evidence()`, `_times()`, `_tests()` or `_architecture()`. The last two
run host commands. So AGENTS.md's "`_evidence()`, the only place they run" stays true, and
`retro.evidence` output can never reach a reader.

**The output.** `{report, tests, harness, code, units, ranked_by, other, drifted, unread, cost,
runs, question, preview, why}`:

- `cost` is `{tests, code}`, each `"rows"` or a sentence saying why it is unmeasured.
- `question` and `preview` are worded by the script, as `preflight --question` and `spike
  --question` are, so the skill asks what the script prints and never words its own.
- The preview is kept under 40 lines: past three clusters and three units it says how many more
  there are.

**`survey-report`** calls `_reports_dir(home)` and prints the next free
`.sdlc/reports/survey-<today>-<n>.md`, as `_case_run_dir()` numbers its folders. It is a separate
command because a flag on `survey` would make the reading command write. It exists at all as a
guard: without it, a host's `.sdlc/reports/` might have no `.gitignore`, and the report could be
committed by accident.

**The skill, `skills/survey/SKILL.md`**, is outlined like `/sdlc-factory:review`: what would be
read, show it, the WAIT, run, report and stop.

- **Step 0.** Run `config`, then `survey <args>`. When `question` is null, print `why` and stop.
- **Step 1.** Show `preview`.
- **Step 2 (WAIT).** Ask `question` as printed. A preview past 40 lines keeps its approving part
  and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds
  them yet. `change the scope` asks which paths, counts or `--unit` to use, runs `survey` again,
  and asks again.
- **Step 3.** Run `survey-report`.
  - Spawn the readers in one message: one Explore agent per cluster, one for the test harness
    (the shared setup the clusters use), and one per code unit. Each reader's prompt holds only
    its rows from the reading list (a unit also gets its `paid_by` clusters) and says: read only,
    run no command, write nothing.
  - Each reader returns findings. Each finding says which list it belongs to, the cluster or unit,
    what's wrong, the change, and the figure it would save, in the unit of the row it rests on. A
    production-code finding also says what the change would break and what still covers the
    behaviour.
  - Then spawn the checkers in one message: one Explore agent per reader, given that reply and the
    whole reading list. Each tries to refute each finding and returns `holds`, `in part` or
    `does not hold`, with a corrected figure.
- **Step 4.** `Write` the report:
  - `# Survey <date>`, the report's age, the unit ranked by, the runs made, and the findings
    counted by verdict;
  - `## Tests` and `## Code`, each finding with its verdict and corrected figure;
  - `## Unread`;
  - `## Seeds`: the themes, each from findings that hold or hold in part.

  No script parses an agent's reply: the session reads both replies and writes the report. So
  there is no reply shape for a script to misread.
- **Step 5.** Print one `/sdlc:idea <theme>: <what to do> (findings in <report path>)` line per
  theme. A code theme is printed before any test theme whose cost it causes, and that test line
  says it follows the code theme (the person's decision that code changes first). With
  `cost.code` unmeasured there is no Code theme. Then stop. Nothing is filed and nothing is
  committed.

**The edge cases the requirements name:**

- No retrospective yet: `report` is null and both costs are unmeasured. The clusters are the
  drifted tests, or there is nothing to read.
- This repo today: the clusters are the drifted tests. Units exist in `commits` and `lines`, and
  none is ranked until `--unit` names one.
- No base branch: no question.
- A unit's path gone from the base branch: it goes in `unread`.
- A cluster named by classname, not by path: it is kept, with `path: false`.

**The retrospective.** In Step 2, the "Then the test suite. When `tests.due`…" paragraph is
removed, and the weighed-for-a-split clause is cut from item 2. In Step 7, the two end lines from
R14 are added beside the existing ones. Step 0's `tests` bullet says the end line reads it. The
retrospective still reads no code (its Step 1 file list is unchanged), and `tests.due` keeps its
rule (`test_due_is_slow_or_drifted`).

## Contracts touched

- **Skills.** Covered by R9 to R11:
  - `name` is the folder;
  - the description is over 80 characters and says when not to use it;
  - `disable-model-invocation: true`;
  - each command in a bash block has a `Bash(...)` rule written exactly as it runs, and every
    rule is used;
  - every call is `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py`;
  - the bash blocks hold plain commands joined by `&&`;
  - one WAIT, in a dialog, with only a chosen yes approving and the preview named;
  - it runs `config` and lists its keys in `READS_CONFIG`;
  - no side file.

  The only branch in Step 0, a null `question`, is a fact the script prints, not shell logic.
- **`_evidence()` is the only place a host's retro commands run** (AGENTS.md, *Retrospectives*;
  REFERENCE.md). Neither command calls it, or anything that does. R6 is the test.
- **Writes before a WAIT.** None. `survey-report` and the `Write` both come after the yes (R11), so
  AGENTS.md's list of ten exceptions doesn't grow.
- **`READ_ONLY` and `ALLOW_RULES`.** Unchanged (R8). `.claude/settings.json`, a `[review]
  sensitive` path, and the two eval fixtures' settings copies (`test_every_settings_copy_holds_every_rule`)
  are left alone, and no host's readiness gains a missing rule.
- **Mechanism vs. policy.**
  - No runner is named and no row unit is fixed: a unit ranks only when the person names it.
  - No config key, guide slot, `defaults/` or `templates/` file is added, so `sdlc.py record` and
    `drift` are untouched (`tests/test_defaults.py`).
  - `CONFIG_KEYS` doesn't grow.
- **`agents/` is a pinned set, and no core skill sets `model:`.** Readers and checkers are the
  built-in Explore agent. There is no new agent file and no `model:` key (R10).
- **`INSIGHT_LEFT_OUT`** (change 189) is untouched. It covers the insight agents' bundles, not
  another skill. This design rules that indicator row names and test file names from the
  committed report may enter a reader's prompt. Only already-committed text goes there, never a
  command's output.
- **Modules loaded by path.** The new code is in `retro.py` and calls what it shares as
  `sdlc.<name>`. `indicators.code_unit()` stays pure: no subprocess, no import of `sdlc.py`.
- **The maps and the surface.** The skill is added to `docs/FEATURES.md`, `docs/PROCESS.md`, the
  README table, AGENTS.md's list of skills that write, and `SKILL_RUNS` (R9, R16, R17). Since it
  runs `outside`, `surface` shows it as `unmeasured`, never `unused`.
- **The scripts run on Windows.** Paths are printed `as_posix()`, and the only write is
  `_reports_dir()`'s `write_text(..., newline="\n")`.
- **Nothing about a project.** The test data uses neutral paths (`src/drafts.py`,
  `tests/test_drafts.py`).
- **The Design rule and O7.** The fact (the reading list), the question (the WAIT) and the readers
  (a built-in) add no prescription. The prescriptions this change adds, each with its reason:
  - **The refute step.** In the hand-run, 40 of 179 test findings were weakened, and 19 of 24 code
    findings were cut or refuted.
  - **The harness reader, a second scope beside the per-cluster readers.** Four cross-cutting
    readers gave 41 of the 179 findings. 58% of the corrected saving was shared setup, which no
    single cluster's reader sees.
  - **The "would break / still covers" fields.** The intent asks for them.

  The reading order and a separate correctness skeptic are left out (*Alternatives rejected*).
  The new prose is held to 6,500 bytes (R12). About 800 bytes leave the retrospective's skill.

## Alternatives rejected

- **The built-in Workflow tool instead of a skill.** The hand-run used one. But the person decided
  hosts must be able to run this. A workflow is not something this plugin ships, and Claude Code
  lets an install switch workflows off. A skill can also hold the one question that prices the
  runs.
- **A new core agent with `Read`, `Grep` and `Glob`.** That means another file in the pinned
  `agents/` set and more prose, for what Explore already does. Explore is granted as
  `/sdlc:idea` grants it.
- **A separate correctness skeptic over every production-code finding.** In the hand-run it cut
  the claimed processes on its twelve findings by about half. But each checker already returns a
  corrected figure, and each production-code finding must now say what it would break and what
  still covers the behaviour, which the checker tries to refute. It would be a second
  prescription, a fixed panel of the kind M36 removes. The spec leaves it out until one real run
  shows what the checkers miss.
- **A prescribed reading order (the code, then its callers, then the tests).** It dictates how
  the reader thinks (*The saddle, not the steering*). Explore chooses its own order.
- **One reader per unit holding both lists.** It loses the harness findings, which were worth the
  most.
- **Running `retro.indicators` or `retro.test_times` live.** Here that is the whole suite, up to
  its 600-second stop. It would make `survey` a second caller of `_evidence()`, and put raw host
  output within a reader's reach. The committed rows and their age are enough. A stale reading
  shows as an old report.
- **`survey` in `READ_ONLY`, as `tune` is.** It would touch the sensitive `.claude/settings.json`
  and two fixture copies, and every host's readiness would report a missing rule after an update.
  All of that would buy nothing, since the skill's own grant covers the only caller.
- **A `--report` flag on `survey` instead of `survey-report`.** That would make the reading
  command write.
- **A default ranking unit.** The plugin can't tell a cost row from a churn row. Here,
  `commits` and `lines` would rank structure by git alone, which is exactly what the intent says
  went wrong. The person names the unit.
- **A token estimate in the question.** No figure the plugin holds computes one. The question
  prices the work in agent runs, which it can count.
- **A model-advice line.** No measured figure backs any advice. The constraint allows one line,
  and none is added until a run gives a reason.
- **Leaving out units that already have an open seed.** No entry shape requires a
  `<path>::<symbol>`, so a match would be a guess. `--paths` lets the person leave such units
  out.
- **Keeping the pruning seed beside the end line.** This is the subtraction the intent invites,
  and it was taken. The seed can only say "look again" at ten slow cases (4.6% of the time on the
  quiet run). The end line points at a look that reads the code.
- **Removing the architecture pass's churn findings outright.** The pass names boundaries from
  more than churn. Only the split clause, which weighed size and coupling with no cost beside
  them, goes.
- **"A production-code finding cites a figure that is not test cost, or moves to the Tests
  list."** This conflicts with the person's decision that where the code's design causes test
  cost, the code changes first.
- **"Harness and test-level seeds first, then any refactor still standing."** This conflicts with
  the same decision. Here a code theme comes before the tests it causes, and nothing else is
  ordered.
- **From the research's turned-down list**, still not done:
  - a separate architecture skill, a lens argument, side files or a second due rule;
  - a pitfall catalogue, score, parser, import graph or cycle detector;
  - a pitfall doc, guide slot, defaults file or config key;
  - a status nudge or a record of the last run;
  - `crosses`, `regrew` or `series` as triggers;
  - whole files as units;
  - a five-kind taxonomy or label field, or four-way verdicts;
  - an order-of-work section or a premortem;
  - bug hunting on standing code (`/sdlc-factory:review` owns it);
  - a report-to-register route in `/sdlc:idea`.

## Verification

- `./check.sh`: ruff, format, `pytest --static`, pytest and `claude plugin validate --strict` all
  pass. Healthy output has no failures, and includes the new tests from R1–R12 and the rewritten
  ones from R14–R15.
- `uv run --quiet --script scripts/sdlc.py survey` in this repo. Healthy output today:
  - `report` is 2026-12-24 with its age in days;
  - `cost.tests` is unmeasured and names `retro.test_times`, since that report has no Tests
    table;
  - `tests` holds the drifted test files, or is empty;
  - `units` lists `commits` and `lines`, `code` is empty and `ranked_by` is null;
  - `other` holds any row that isn't `<path>::<symbol>`;
  - `git status` is unchanged afterwards.

  With `--unit lines`, three `scripts/…::…` units are ranked, each with its `paid_by` and
  co-change files.
- `uv run --quiet --script scripts/sdlc.py survey-report` prints a fresh
  `.sdlc/reports/survey-<today>-1.md`, and `git status --ignored` shows `.sdlc/reports/` as
  ignored.
- `factory.py accept 676` (or ship's rerun) passes the `checks.md` sections
  `survey-skill-says-its-rules` and `pruning-pass-retired`.
- **The person's:** one real run of `/sdlc:survey` in a session. It costs about 15 agent runs at
  the default size, a paid model call each. It confirms three things:
  - `Agent(Explore)` in the skill's `allowed-tools` spawns without a prompt, since Claude Code's
    docs give no `Agent(<type>)` form for that list. Read the docs page alongside the run.
  - Each checker's verdicts and corrected figures reach the report.
  - The `/sdlc:idea` lines print and nothing is filed.

  After the next retrospective commits a Tests table and the `test processes` rows, a run with
  `--unit "test processes"` should read `_changed_with_fork` and `_config_at` among its units.
  That is the person's to run, and its result is evidence for the next retrospective, not a
  check here.

