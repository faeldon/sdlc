I built all 29 requirements. Everything is uncommitted in the worktree; `plan.md` is written and updated to match the build, and `checks.md` holds 14 acceptance checks (R16–R29). The lint, format check, plugin validation, the focused tests (1,244 passed) and all 14 checks pass. I didn't do a full-suite run: the gate runs it.

## Slices built

1. **Reading the ledger (R7, R8, R9).** Lines can now carry `rank` and `check`, and a new `set` row changes them later, the latest winning per field. Rows with a bad rank or check are counted as problems and skipped; a `set` row naming no line is ignored. Ranked lines sort first, by rank and then by id, with unranked lines after. Core's copy in `scripts/factory_records.py` matches, and the two new helpers are added to the pinned names.
2. **Writing a line (R1–R4, R6, R15).** `instruct` takes words of any length, kept byte for byte apart from trimming. `--names` is optional and `--rank` is new. Optional how-to-check words are read from `.sdlc/reports/instruction-check.md` and stored without being read. `--until`, `--points`, `POINT_RE` and `_point_refusal()` are gone. New lines still carry the old keys (`until: null`, `points: []`), so an older reader still reads them.
3. **`--set` (R5).** Appends a `set` row. It refuses, writing nothing: in an agent's session, with a bad rank or nothing to set, and (under the lock) for an unknown or closed id.
4. **`--hook` and its hooks file (R12, R13).** Prints plain text: the path to `orienting.md`, then the open lines ranked first, then any problem. It prints nothing in an agent's session, always exits 0, and writes nothing. `plugins/factory/hooks/hooks.json` holds the one `SessionStart`/`compact` hook.
5. **Status and the board (R8, R10, R11).** Status shows `#<rank>` and indents extra lines of words under the first. It prints names, `until` and pointers only when a line has them, and puts the how-to-check words on their own line. The board's band shows the same parts, all built with `h()`, with line breaks kept.
6. **The prompt (R14, R16–R28).** `prompts/orienting.md` is new, `SESSION_PROMPTS = ("orienting",)` is added, and the prompts test now expects the folder to hold exactly `PROMPT_PARTS` plus `SESSION_PROMPTS`.
7. **Skills and docs (R29).** Both factory skills name the new prompt. The build skill's *Words about the queue* section is rewritten. The factory README, `docs/REFERENCE.md`, `docs/FEATURES.md` (a new `orienting` entry) and `AGENTS.md` are updated.

## Tests
Every new test below failed first for the expected reason (the old signature, or the missing `rank`/`check`/`set`/hook) unless noted.
- `test_supervisor.py`:
  - **New:**
    - `test_instruct_takes_words_of_any_length_with_no_names` (R1)
    - `test_a_new_line_reads_under_the_old_keys` (R2)
    - `test_instruct_keeps_the_how_to_check_words_as_given` (R4)
    - `test_set_reranks_and_never_rewrites` (R5)
    - `test_an_old_ledger_reads_unranked` (R7)
    - `test_list_puts_ranked_lines_first` (R8)
    - `test_set_rows_apply_and_bad_ones_are_problems` (R9)
    - `test_the_hook_points_back_and_is_silent_in_an_agents_session` (R12)
    - `test_the_forms_that_take_no_line_refuse_its_flags`. I wrote this one after the code, so I never saw it fail.
  - **Reworked:**
    - `test_instruct_refuses_and_writes_nothing` now covers the rank cases (R3).
    - `test_no_flag_takes_the_persons_words` has the new flag list (R6).
    - `test_a_line_changes_nothing_start_decides` adds a ranked line naming nothing (R15).
  - **Removed:** the pointer tests.
- `test_status.py`: `test_status_lists_ranked_lines_first` and `test_status_prints_rank_words_and_check`.
- `test_board.py`: `test_the_state_lists_ranked_instructions_first`.
- `test_skills.py`: `test_the_factory_has_one_hook_after_a_summary`.
- `test_modules.py`: `INSTRUCTION_TEXTS` gains ranked lines, multi-line words, and good, wrongly typed and orphaned `set` rows. It failed until the core copy was made.

Things to know:
- **Two tests the spec calls "unchanged" are edited.** `test_a_line_closes_when_its_change_lands` and `test_list_prints_open_lines_and_writes_nothing` used to write their lines through `--until`/`--points`, which no longer exist. They now write those old-style rows straight into the ledger; their assertions are the same, except `--list` also returns `rank` and `check`.
- **Outside the spec:** I added the board's `.instruction-words` CSS class. I also had to rewrap one `AGENTS.md` paragraph to stay within 100 columns.
- **Hook inside an agent session:** if a summary happens inside an agent's session, the hook may run through the per-command wrapper. That only logs an extra line, which the command audit allows, and the hook prints nothing there.

`notes.md`: nothing left.

- DECISION: [default] `instruct --set` decides its bad-rank and nothing-to-set refusals before taking the ledger's lock, as `--close` does with its agent refusal; only the unknown-id and closed-line refusals are decided under the lock. R5 reads "each refusal is decided under the ledger's lock, as `--close` already is". Going ahead with this unless told otherwise.
  - OPTION: before the lock for refusals that don't read the ledger — matches `--close`; a refusal creates no lock file; neither way writes to the ledger
  - OPTION: every refusal under the lock — follows R5's wording exactly; a refusal takes the lock and may create the lock file
  - WHY: "as `--close` already is" points at `--close`, which decides only its ledger-state refusal under the lock

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
$ uv run --quiet --group dev pytest -q tests/test_supervisor.py tests/test_status.py tests/test_modules.py tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_windows.py
$ uv run --quiet --group dev pytest -q tests/test_board.py tests/test_land.py -k "instruction or released or band or page or state"
$ uv run --quiet --group dev pytest -q tests/test_supervisor.py -k forms_that_take_no_line
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . && claude plugin validate --strict plugins/factory
$ python3 -c "
import re, subprocess, sys
t = open('.sdlc/work/485-supervisor-keeps-the-person-oriented/checks.md').read()
bad = 0
for name, block in re.findall(r'^## (.+?)\n.*?\`\`\`sh\n(.*?)\`\`\`', t, re.S | re.M):
    r = subprocess.run(['sh', '-c', block])
    print(r.returncode, name)
    bad += r.returncode != 0
sys.exit(bad)
"
```

I stopped before building your R2 direction (deciding whether work is one change or several), because no numbered requirement covers it and it needs your answer first. Nothing changed this round. The working tree is exactly as round 1 left it.

**Why it's a stop:** this is a Tier 2 change, and R16–R28 each name a fixed section of `orienting.md`. The closest, R19 (the order of picks) and R20 (landing now or waiting), don't cover splitting work. Without a requirement, the reviewers would have nothing to check the new text against. If you agree to add it, the script adds it to `spec.md` and I build it next round: a `### One change or several` section beside *Landing now or waiting*, plus one more `checks.md` section.

- DECISION: [blocking: scope] Add R2's judgment on whether work is one change or several as a requirement? No numbered requirement covers it. Recommend adding it.
  - OPTION: add a requirement: `plugins/factory/prompts/orienting.md`'s *Reading and judging* part has a `### One change or several` section, beside `### Landing now or waiting`, saying that before filing a seed or drafting an intent the supervisor decides whether the work is one change or several: parts that would `pass or fail together` stay together; it splits `only where` one part's `open calls`, `contract or sensitive-path risk`, or `need for the person's eyes at landing` would `hold the others back`; `size alone is never a reason`, and `small related parts`, such as nits, `stay grouped`; landing `joins what was split back into one train` when their timing lines up, so a split `costs reviews and stops but not gates`. Checked by a `checks.md` section using `grep` only. — the reviewers can check it, as they check R16–R28; one more section and one more acceptance check
  - OPTION: leave it out of 485 and file it as a seed — keeps this change's scope as approved; the judgment waits for a later change
  - WHY: you asked for it in this change's prompt, and as a numbered requirement it gets the same acceptance check as the rest of `orienting.md`

- UNTESTABLE: none

## Evidence

```
$ git status --short
```

I've built D2 as a new requirement, R30, and added a matching acceptance check. Its check failed before the text existed, and now all 15 checks pass.

- BUILT: D2: a `### One change or several` section in `orienting.md`'s *Reading and judging* part, placed just before `### Landing now or waiting`, with the R30 acceptance check in `checks.md`

The new section says that before filing a seed or drafting an intent, the supervisor decides whether the work is one change or several:
- Parts that would pass or fail together stay together.
- It splits only where one part's open calls, contract or sensitive-path risk, or need for your eyes at landing would hold the others back.
- Size alone is never a reason, and small related parts like nits stay grouped.
- Landing joins split parts back into one train when their timing lines up, so a split costs reviews and stops but not gates.

I also added one sentence the decision didn't ask for: the supervisor says which way it chose, and why, when it shows you the seed or intent.

Other edits this round:
- The `orienting` entry in `docs/FEATURES.md` and the factory README's paragraph on `orienting.md` now name the new judgment.
- `plan.md` now covers R30 in its work order and tests.

The tests that read the prompt and doc prose pass (159), covering the banned phrasings, local names, machine paths and the prompts folder. No code changed this round, so I didn't rerun the code tests; the gate runs the full check.

- UNTESTABLE: none

## Evidence

```
$ python3 -c "
import re, subprocess, sys
t = open('.sdlc/work/485-supervisor-keeps-the-person-oriented/checks.md').read()
bad = 0
for name, block in re.findall(r'^## (.+?)\n.*?\`\`\`sh\n(.*?)\`\`\`', t, re.S | re.M):
    r = subprocess.run(['sh', '-c', block])
    print(r.returncode, name)
    bad += r.returncode != 0
sys.exit(bad)
"
$ uv run --quiet --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py tests/test_prompts.py tests/test_factory_docs.py
```

The round-1 gate failure is fixed. The gate's only failure was `test_every_command_function_opens_the_memo`: my new `cmd_instruct_hook` lacked `@memo_call`, the decorator every `cmd_*` function must carry.

- **Fix:** I added `@memo_call` to `cmd_instruct_hook` in `plugins/factory/scripts/factory.py`.
- **Red then green:** I ran the test alone first and it failed the same way the gate did (`['factory.cmd_instruct_hook']`). After the fix it passes.
- **Instruct tests:** all of `tests/test_supervisor.py` still passes (39 tests between the two files). That includes the hook test, which checks the hook still exits 0, writes nothing and opens no lock.
- **Lint:** ruff and the format check are clean.

`plan.md` is unchanged and `notes.md` has nothing new.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --group dev pytest -q tests/test_git_reads.py::test_every_command_function_opens_the_memo tests/test_supervisor.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
```
