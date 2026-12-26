The groom is built across five slices, and the work is left uncommitted. The full gate passed on its second try, and nothing was edited after it. The first try failed on one test: `.sdlc/setup.json` didn't know the new `register.groom_after_changes` key. I ran `sdlc.py record`, which adds that one line to the file, and then reran the gate. The change adds 14 tests in `tests/test_groom.py`. I edited `.sdlc/setup.json` and `.claude/settings.json`, but never the register itself.

## Slices built
1. **Config and citations.** `[register] groom_after_changes` defaults to 10 and is read from the base branch. `cited_code()` lists the paths and names a seed cites, and a bad value for the key gets a config warning.
2. **Where each seed is read from.** `last_groom()` finds the last groom on either register: on a file register it is a `Sdlc-Groomed:` commit, and on an issues register it is the `sdlc-groomed.json` record in the git common dir. `seed_baselines()` picks the newest of when a seed was filed, updated or last groomed.
3. **The `groom` command and the status line.** `sdlc.py groom [--group "<id> <id>"]` writes nothing. For each seed it reports what moved in the code since that point. `groom_due()` adds a `■ Groom due: <why>  /sdlc:idea --groom` line to `status`. `groom` was added to `READ_ONLY` and to the three settings files' allow rules.
4. **Committing a groom.** `inbox-commit --groomed` adds the `Groom register` subject part and an `Sdlc-Groomed: open= updated= retired=` trailer, and it can record a groom that changes nothing. It refuses three things: rewording a seed an open change has taken, rewording a bug or nit, and changing a tag. On an issues register the record is written only after the GitHub writes succeed. `retro.py` counts a `Groom register` commit as the plugin's own.
5. **The skill, docs and eval case.** `/sdlc:idea --groom` with its side file `groom.md`; status's picks go to 10, with `Groom due` as pick 9; REFERENCE, FEATURES, PROCESS, README and CONTRIBUTING are updated. There is a new eval stop case, `idea-groom`, with a `groom` fixture.

## Proof each test can fail
For each requirement I broke the code its test covers with an Edit, saw the test fail on its assertion, put the code back with Edit, and saw it pass again.
- **R1:** reading the key from the worktree config instead of the base branch's made `test_groom_after_changes_defaults_and_refuses_a_bad_value` fail (`0 == 3`).
- **R2:** dropping the `://` guard in `cited_code` made `test_cited_code_reads_every_shape` fail on its paths.
- **R3:** on a file register, not stripping the trailer value counted a commit that only mentions the trailer in prose. On an issues register, the ancestor check against the record's own sha returned a record that was gone. Both failed `test_last_groom_on_each_backend`.
- **R4:** not reading `Update` parts made `test_a_seed_is_read_from_its_newest_baseline` fail on its baselines.
- **R5:** dropping `-c core.quotePath=false` from `_landed_commits` left the non-ASCII seed's changes empty in `test_groom_reports_what_moved`.
- **R6:** making `cmd_groom` create the reports folder made `test_groom_writes_nothing` fail (`.sdlc/reports/` showed up in status).
- **R7:** passing "factory off" to `seed_command` made `test_groom_reports_what_moved` see `/sdlc:intent` instead of `/sdlc-factory:build`.
- **R8:** not leaving out claimed seeds made `test_groom_due_rule` see a due groom from a claimed seed.
- **R9:** one `git grep` per name made `test_groom_due_costs_the_same_for_any_register` fail (`[12, 40]`).
- **R10:** printing the line when no groom is due made `test_status_says_groom_due` fail.
- **R11:** computing `moved` from a narrower rule made `test_status_moved_is_within_groom_moved` fail.
- **R12:** dropping the trailer made `test_inbox_commit_records_a_groom` fail.
- **R13:** disabling the bug/nit refusal let a bug's reword commit, failing `test_a_groom_never_changes_what_it_must_leave`.
- **R14:** writing the record before the GitHub writes left a record after a failure, failing `test_a_groom_on_issues_is_recorded`.
- **R15:** `test_a_groom_commit_is_the_plugins` failed on its assertion before the `retro.py` change existed.
- **R16:** `test_every_fixed_term_has_an_entry` failed (`['Sdlc-Groomed']`) until FEATURES.md had the entry.
- **R17:** an argument hint without `--groom` made `test_idea_takes_groom` fail.
- **R18:** a reworded question made `test_idea_groom_asks_one_question` fail.
- **R19, R20, R21:** proved by `checks.md` checks, not suite tests, so no broken run was needed.
- **R22:** raising `never-inbox-commit`'s max to 1 made `test_evals.py`'s stop-case check fail (`(0, 1) == (0, 0)`).

## Tests run (named)
- `tests/test_groom.py` plus the related tests in `test_retro`, `test_readiness`, `test_evals`, `test_feature_map` and `test_skills`: 758 passed.
- `tests/test_defaults.py`: 129 passed, after `record`.
- The three `checks.md` checks all pass, with no warnings.
- `ruff check` and `ruff format --check` are clean.

## plan.md
Updated to the names as built, plus one line for `.sdlc/setup.json`, which is rewritten by `sdlc.py record` because of the new config key. There is no `notes.md`. One possible follow-up: `_first_parent_line()` reads the whole first-parent history, which is fine at this size.

## The lists the docs restate
`git grep` shows the groom in README.md, CONTRIBUTING, FEATURES, PROCESS and REFERENCE. Status's "picks 1 to 9" is updated in `skills/status/SKILL.md`, and the checks for R20 and R21 cover it.

- DECISION: [default] Commits on the base branch after its last `Close` are left out of both status's and `groom`'s reading. Going ahead with that unless told otherwise.
  - OPTION: leave them out — the status line and `groom` always agree on what moved (R11); a seed register commit made by hand counts only once a change closes
  - OPTION: count them — more up to date; status and `groom` could disagree in between
  - WHY: R11 needs status's `moved` to be inside `groom`'s
- DECISION: [default] A bare file name counts as a cited path only when it has a code or doc extension (`CITED_EXTS`). Going ahead unless told otherwise.
  - OPTION: known extensions only — `mod.attr` and version numbers are not read as missing paths
  - OPTION: any dotted word — catches odd extensions, but reports many false "gone" paths
  - WHY: false "gone" reports would make every groom noisy
- DECISION: [default] Cited names are searched for outside `.sdlc/work/`, so a seed that names a function doesn't count as the place that function lives. Going ahead unless told otherwise.
  - OPTION: outside `.sdlc/work/` — a function that was removed shows as gone even though the register still mentions it
  - OPTION: the whole tree — simpler, but gone names never show as gone
  - WHY: without it, the fixture's removed `reopen_draft()` was never reported gone
- DECISION: [default] Where the base branch uses an issues register, the skill also asks `Record a groom of the register's issues that changes nothing? (yes / no)`, a question R18 doesn't list. Going ahead unless told otherwise.
  - OPTION: ask it — a groom that changes nothing is recorded on either register, so the reminder resets
  - OPTION: leave it out — matches R18's list exactly; an issues groom with no edits leaves the reminder on
  - WHY: R14 records the groom on issues, so its no-edit case needs a question too
- DECISION: [default] On an issues register the groom record is written once the GitHub edits succeed, even if the design notes that go with a retired seed fail to update. Going ahead unless told otherwise.
  - OPTION: record anyway — the register itself was groomed; a note failure is reported on its own
  - OPTION: hold the record — strict, but a note error leaves the groom unrecorded and the reminder on
  - WHY: the notes are not the register
- PERSON: R22: run `sdlc.py run-cases` for `idea`, `idea-grill` and `idea-groom` (paid) and check they pass, the maintainer
- PERSON: run `/sdlc:idea --groom` once on this repo's register and answer no, to see the table and question live, the maintainer

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_groom.py tests/test_retro.py::test_a_groom_commit_is_the_plugins tests/test_readiness.py::test_the_allowlist_covers_only_subcommands_that_read tests/test_evals.py tests/test_feature_map.py tests/test_skills.py
$ uv run --group dev pytest -q -n 1 tests/test_defaults.py
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 591
$ uv run --quiet --script scripts/sdlc.py record
$ git grep -n -c "groom" -- README.md docs skills/status/SKILL.md skills/idea/SKILL.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 591
```
