Change 561 is built: `sdlc.py tune` and `/sdlc:setup tune` both work, and everything is uncommitted in the worktree. I ran the full gate once on the finished code and its output ended in passes. I piped it, so I didn't see its exit code or test count; `round-1.gate.md` will have the real result.

## Slices built

1. **`sdlc.py tune`** (R1, R2, R7–R11), in `scripts/retro.py`. It is read-only and prints every config key with its value, its default, whether it is set, its notes and its figures. The window is the last 30 closed changes, and it crosses retrospectives. The three settings copies hold its allow rule.
2. **The figures** (R3–R6). They reuse the retrospective's own functions. A figure no record holds says why, and never shows 0.
3. **The skill** (R12–R18). `skills/setup/tune.md` is 69 lines and `SKILL.md` is 150, its limit. Setup still has one WAIT, its question's wording unchanged. Seeds are committed before the config.
4. **The docs** (R19): README, REFERENCE, FEATURES, PROCESS, CONTRIBUTING and AGENTS.md.

To make room in `SKILL.md`, I worded the `pr-check` offer once instead of twice and removed the "Removing the setup" out-of-scope line.

## Tests, and each requirement's broken run

`tests/test_tune.py` is new, with 13 tests. I broke the code for each requirement below, saw the named test fail on its assertion, then restored it.

- **R1:** gave the default as the value; `test_tune_lists_every_key` went red.
- **R2:** let a row with no records count as measured; `test_every_row_is_measured_or_says_why`.
- **R3:** read the round gate from the landing's; `test_tune_s_figures_are_the_retrospective_s`.
- **R4:** counted a missing wait as 0; `test_tune_reads_the_hand_gate`.
- **R5:** gave the never-recorded rows a value; `test_what_no_record_holds_is_unmeasured`.
- **R6:** dropped the filter on empty indicator values; `test_host_commands_results_come_from_the_last_report`.
- **R7:** started the window at the last retrospective; `test_the_window_crosses_a_retrospective`.
- **R8:** ran `retro.test_times`; `test_tune_runs_only_git_and_writes_nothing`.
- **R9:** read `factory.toml`; `test_tune_reads_nothing_of_the_factory_s_own`. Naming the machine history file in `retro.py` turned `test_the_hand_gate_admits_by_fixed_weight_alone` red.
- **R10:** dropped the `land_rest` condition; `test_tune_notes_and_guards`.
- **R11:** added `retro` to `READ_ONLY`; `test_the_allowlist_covers_only_subcommands_that_read`, `test_the_set_up_fixture_is_complete` and `test_every_settings_copy_holds_every_rule`.
- **R12:** added a 71st line to `tune.md`; `test_tune_s_side_file_stays_short`. Removing the `next-entry` rule turned `test_every_command_a_skill_runs_has_a_rule` red.
- **R17:** removed the seed clause from the preview; `test_every_wait_names_its_preview`.
- **R18:** disabled `inbox-commit`'s check for other dirty files; `test_seeds_then_config_make_two_commits`. A `checks.md` check proves the order the skill states.
- **R13, R14, R15, R16 and R19:** `checks.md` checks prove these, so they needed no broken run. `tests/test_feature_map.py` also covers R19's map entries.

**Named runs on the final tree:**
- `test_tune.py`: 13 passed.
- The six other test files, cited below: 1226 passed.
- `accept 561`: exit 0.
- Ruff check: clean.

## Plan and notes

`plan.md` was written before the code, then updated with where the build departed from it. The main departure is the output format: one key a line, with each indicator as a `[name, unit, value]` triple. Indented, this repo's output was 62 KB; it is now about 32 KB. That can still be too long for a session's shell to show whole, so `tune.md` says to read the saved file.

There is no `notes.md`; nothing was left over.

**Lists the docs restate:** I searched for setup's arguments, `setup-commit`, `inbox-commit` and `retro_insights()`. That led to two more fixes in `sdlc.py`: a comment and the `cmd_inbox_commit` docstring.

- PERSON: try `/sdlc:setup tune` in a session started with `claude --plugin-dir` on this worktree, in a repo with closed changes, the maintainer
- PERSON: run the setup skill's paid case with `sdlc.py run-cases`, the maintainer
- UNTESTABLE: none

I raised no decisions.

## Evidence

```
$ uv run --group dev pytest -q tests/test_tune.py
$ uv run --group dev pytest -q -n 4 --dist worksteal tests/test_skills.py tests/test_readiness.py tests/test_evals.py tests/test_feature_map.py tests/test_hand_gate.py tests/test_retro.py
$ uv run --quiet --script scripts/sdlc.py accept 561 > /dev/null
$ uv run --group dev ruff check .
$ git grep -n "sdlc:setup product\|setup-commit\|inbox-commit\|retro_insights()" -- README.md docs AGENTS.md scripts/sdlc.py scripts/retro.py > /dev/null
```
