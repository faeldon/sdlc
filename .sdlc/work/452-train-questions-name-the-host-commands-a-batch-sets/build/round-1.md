I've built all of 452's requirements, R1–R14. The work is uncommitted in the worktree, and `scripts/closing.py` and `scripts/sdlc.py` are unchanged. I ran the full gate through `factory.py check 452` (6996 passed, 69 skipped), but I sent its output to a file, so it isn't cited below. The script's gate will run it again.

**Slices built**
1. **The `commands` signal (R1–R7).** `landing.py` gains `CLOSE_KEYS` and `close_keys_set()`. A change's own `.sdlc/config.toml` is compared against where it forked and against the base's tip. A key counts only when the change's value differs from both. In the common case, where the change left the file as it forked, it stops after one `merge-base`, one `git show` and one file read.
   - `land_signals()` adds the signal right after `deploy` and fills a new `named` out-parameter, as `kinds` works. `SIGNAL_KINDS` gains `commands` after `deploy`.
   - `cmd_land_check()` adds the entry key `commands`. `land_shown()` lists the keys under `What a close runs, as it sets it:`, and `land_question()` adds its clause.
   - `land --by auto` refuses such a change through the existing recheck, with no new code.
2. **The base's cleanup (R8, R9).** A new `base_cleanup()` returns the cleanup only when `close_cleanup_runs is True`. `land-check` gives each entry `cleanup` with `{id}` filled, through the existing `_deploy_for()`. The shown text gets a `Cleanup after its close:` line, and the question gets its clause right after the deploy's. `preview_question()` gains `cleanup`, and `preview()` passes it. It is never a signal.
3. **Autopilot's hold (R10).** One more `elif` in `land_batch()`, after the probe's hold: `it sets what a close runs: only the person's yes lands it: <signal>`.
4. **R14.** A test only, since close already behaves this way.
5. **Docs (R12, R13).** The land and autopilot skills, the factory README (landing paragraph, risk-signal list, autopilot's holds) and REFERENCE.md (the `close_cleanup_runs` paragraph and the *Needs you* sentence). `checks.md` holds `docs-name-what-a-close-runs` and `needs-you-names-open-deploys`.

**Tests added, and what each proves**
- **R1, R6:** `test_a_change_that_sets_a_close_key_carries_a_signal` checks the exact signal text, the entry's `commands`, the shown lines under the right change, the question's clause and that `clear` is false. A plain change in the same batch carries no key.
- **R2:** `test_a_key_only_the_base_changed_is_never_the_changes`, run three times, one scratch repo per case (base moved, other keys only, base already holds the value).
- **R3:** `test_an_unparsable_config_is_a_commands_signal` covers an unparsable change and an unparsable base tip (`at main`), and checks neither is an exclusion.
- **R4:** `test_every_signal_has_a_kind` now stubs `close_keys_set` and checks that the kinds come in `SIGNAL_KINDS` order, with `commands` right after `deploy`.
- **R5:** `test_close_keys_are_config_keys`.
- **R7:** `test_land_by_auto_refuses_a_change_that_sets_a_close_key`.
- **R8:** `test_the_bases_cleanup_is_named_only_when_close_runs_it` covers runs-on with no command, off, unset and on. It also checks that neither the deploy's nor the cleanup's marker file is written.
- **R9:** `test_the_preview_question_names_the_cleanup`.
- **R10:** `test_land_batch_holds_a_change_that_sets_a_close_key`.
- **R14:** `test_a_rerun_with_no_pending_deploy_reports_it_and_runs_nothing`, run for the entry removed and for it marked failed.

**Seen failing before the fix:** the R1, R3 and R7 tests failed before the code; R2 passed before it, as a check that something is absent will. `test_every_signal_has_a_kind` failed once `commands` joined `SIGNAL_KINDS`, until the stub. The R5 test failed with `git.push` briefly misspelt in `CLOSE_KEYS`. The R8, R9 and R10 tests failed before their code. R14 passed at once, so I briefly broke `_step_deploy()`'s guard, saw both cases fail, and put it back; the `git diff --quiet` below shows `closing.py` is unchanged. The R13 check also fails when run against REFERENCE.md as it was at `HEAD`.

**R11:** the four existing tests the spec names pass unchanged.

**plan.md:** written first, and the build follows it. One point it doesn't spell out: an unparsable config's entry carries `commands: []`, as the spec words R6. There is no `notes.md`.

- DECISION: [default: spec] Should an entry whose config won't parse carry `commands: []`, with no question clause? Going ahead with that unless told otherwise.
  - OPTION: `commands: []` with no clause — follows R6 and the spec's `any(c.get("commands"))` word for word; the signal still shows and the batch is never clear, but the question doesn't say the yes covers the change taking effect
  - OPTION: add the clause for an unparsable config too — the yes names it plainly, but it departs from the spec's design text
  - WHY: the spec writes the clause's condition out, and the signal already stops the batch passing itself
- PERSON: run `/sdlc-factory:land` on a scratch host whose base sets `land_deploy`, `close_cleanup` and `close_cleanup_runs = true`, with a ready change setting `git.push = ["close"]`. Check the dialog shows the deploy, cleanup and `what its changes set…` clauses and the `What a close runs, as it sets it:` lines, then answer `no`. Then run `/sdlc-factory:autopilot --preview` on the same host and check the question names the cleanup after the deploy. The maintainer.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what"
$ uv run --group dev pytest -q tests/test_autopilot.py -k "every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview or probe_flags"
$ uv run --group dev pytest -q tests/test_modules.py::test_close_keys_are_config_keys tests/test_deploy.py
$ uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_land.py tests/test_autopilot.py tests/test_deploy.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_land.py tests/test_autopilot.py tests/test_deploy.py tests/test_modules.py
$ sh /tmp/452-check1.sh && sh /tmp/452-check2.sh
$ git diff --quiet -- scripts/closing.py scripts/sdlc.py
```
