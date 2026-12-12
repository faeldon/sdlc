VERDICT: PASS

The end-to-end path does what the spec says. I found nothing to change.

- PREEXISTING: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so close's commit fails with `cannot run gpg` when `commit.gpgsign` is true (the gate record's attempt 1; the builder also put it in `notes.md`)

## Notes

**Checks:** there is no `checks.md` or `decisions.md` in the change folder, so there is no acceptance check to predict.

**Gate:** `build/round-1.gate.md` is green on attempt 2. It is `Scope: round`, so the full `./check.sh` in the spec's Verification waits for the landing's gate. I did not run it.

**Named tests:** the 19 tests my `-k` filter picked for the new behaviour pass. They include the real-close tests for the idle and ready-wait splits.

**Past changes:** my scratch script ran the new code over this repo's history.
- **Setup:** the base comparison used a `git archive HEAD` copy of the plugin in the same scratch directory. `HEAD` has none of this change, which is still uncommitted.
- **Sums:** for 166 past factory closes, the five `idle_*` fields add up to `idle` and the six `wait_*` fields add up to `ready_wait`, with no negative value.
- **`idle` unchanged:** it is within a minute of the value recorded at close for all 166.
- **Older commits:** `ready_causes`, the lead shares and the report text are identical under the old and new `lead_view()`, and `idle_causes` is empty.
- **Mixed history:** with the last five lines swapped for new-form ones, the report adds "Idle by cause (of 5): …" after the ready sentence, and `gate` carries its own "(of 5)".

**Limit of that run:** it passed no `answer` events, so `asked` is 0 in its idle figures. The close tests cover that cause.

**Not run:** the spec's three checks for the person need a later real close and retrospective. I also did not run `sdlc.py drift`; the script diff and `git status` show no change under `defaults/` or `guide/`.

## Evidence

$ uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py -n 4 -k "idle or decide_waits or round_gates or answer_tasks or ready_split or ready_wait or ready_causes or lead_trailer or lead_shares or cause_field"
$ uv run --group dev python <tmp>/tmp.rRyJO5jw7X/e2e.py "$PWD" <tmp>/tmp.rRyJO5jw7X/base
