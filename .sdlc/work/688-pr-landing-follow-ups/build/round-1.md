I built all of 688. The full gate passed through `factory.py check 688`, which stamps this tree as the round's gate. Nothing is committed and the register is untouched.

## Slices built

**1. An agent can't begin a train.** New `train.agent_refusal(by)`, called right after `by_refusal()` in `_train_begin()`. It refuses `--by person` and `--by auto` when `AGENT_SESSION_ENV` is set, whatever the `--way`, and names the variable. `--by autopilot` is still decided by `by_refusal()` alone. `way_refusal()` no longer checks for an agent's session itself. Its docstring, `cmd_train`'s docstring, `docs/REFERENCE.md` (*A direct train*) and the factory README are updated to match.
- The five test modules that begin trains (`test_land`, `test_train`, `test_land_pr`, `test_train_lifecycle`, `test_land_direct_train`) now use `pytestmark = pytest.mark.usefixtures("as_the_person")`. That is the existing conftest fixture, so the suite passes with the variable set. This is one line per module instead of clearing it in each helper as the Approach suggested, because about 60 call sites begin a train. A test that sets the variable itself still sees it.
- New test `test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session`, with `by` ∈ {person, auto} and `way` ∈ {None, direct}. It checks for a refusal naming the variable, no `pull-base`, and no train state written. With the variable cleared, the same command begins (except `--by auto --way direct`, which is refused by its own rule).
- The `agent` case left `test_way_direct_refuses_at_begin`, because the new test covers it.

**2. Each failing check gets its own link.**
- `scripts/trackers/github.py`:
  - `safe_link()` keeps an address only if it starts with `https://`, has no whitespace or control character, and is at most 500 characters (`LINK_MAX`).
  - `check_links()` takes each failing check's link from the first failing entry of that name (`detailsUrl` for a check run, `targetUrl` for a commit status).
  - `proposal_of()` returns the result as `check_links`.
- `closing.pr_check_links()` reports those links for the named checks only, as text, and only when the pull request was read on the commit close pushed. `_say_pr_gate()` puts them in `close --check` as `pr_check_links`.
- `landing._pr_red_attempt()` writes a check's own link when `landing._safe_link()` keeps it, otherwise `<pr url>/checks`. `_safe_link()` is a copy of the tracker's rule, and a test pins the two together.
- `docs/CONTRIBUTING.md`'s `proposal()` entry names `check_links` as optional. `docs/REFERENCE.md` mentions `pr_check_links` and the per-check link.

**3. Tests (nits 36 and 38, idea 34).**
- `unknown` joins the merged-past parametrization: a merged pull request whose head isn't the commit close pushed.
- The red-check test now asserts the whole `lint: failing, <link>` line in four cases: a check with its own link, one without, a link with a newline in it, and a newline link injected straight into close's report (`host`).
- New `test_a_train_killed_between_the_red_s_two_writes_keeps_the_red` kills the train between `_pr_red()`'s two writes. It checks that the next run records the vouched FAIL, names the patch, pushes nothing, runs no gate and runs no `close` beyond `--check`.
- New `test_the_landing_keeps_a_link_by_the_github_tracker_s_rule`, the pin between the two link rules.
- In `test_archive.py`: `check_links` for a check run, a commit status, a passing check, a pending check, a newline, another scheme, `javascript:`, too long (and exactly 500), empty, None and absent. `pr_check_links` is tested against a head that moved, an unread pull request, a non-dict answer, and a check that isn't named.

**4. Docs (nit 37).** `docs/REFERENCE.md` has a new **Guarding the gate** paragraph under `pr_checks`. It says to pin each required check to the app that reports it in the ruleset, and to list `.github/workflows/` under `[review] sensitive`, and that the plugin checks neither.

## Proving the tests can fail
- **The refusal:** limiting it to `("person",)` turned `[auto-None]` and `[auto-direct]` red on the refusal assertion. Before the code existed, `[person-None]` was red too. Restored, all 4 green.
- **The tracker's link rule:** letting a newline through made the `check_links` test fail on the `newline` entry. Removing the `break` that takes the first failing entry made it fail on `check` (it got `job/3` instead of `job/2`). Both restored, green.
- **Close's report:** dropping the head check in `pr_check_links()` turned the moved-head case red. Restored, 7 green.
- **Landing's own guard:** using the raw link without `_safe_link()` turned the red-check test's `[host]` case red. Dropping the link entirely turned the own-link case red. Restored, green.
- **The kill test:** my first two breaks left it green. Removing the `reproposes` write and skipping the FAIL on a change already marked `live` don't matter, because the resumed run goes back through close's own record. Making `_pr_propose()`'s "proposed already" branch report `waiting` without reading the red turned it red on `state == 'red'`. Restored, green.
- **`unknown` on a merged pull request:** stopping a merged change only at `red` turned the `[missing]` and `[unknown]` cases red. Restored, green.

Nothing goes in `notes.md`, and there is no `plan.md`. No new register entries: ideas 14, 34 and 35 are in the intent's `idea:` line, and nits 36–38 in its `Nits taken in:` line.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_land_direct_train.py -k agent_s_session`: 3 failed and 1 passed before the code existed; 4 passed after.
- The tracker test failed first with `KeyError: 'check_links'`, then 1 passed; `-k link_is_reported` failed with `AttributeError ... pr_check_links`, then 7 passed.
- `-k "red_check_puts or github_tracker_s_rule"` in `tests/test_land_pr.py`: 15 passed. `-k "merge_past_a_named or killed_between"`: 4 passed.
- `uv run --group dev pytest -q tests/test_land_pr.py tests/test_land_direct_train.py tests/test_modules.py tests/test_windows.py -n 1`: 738 passed.
- `uv run --group dev ruff check .`: clean. `ruff format --check .`: 530 files already formatted.
- `factory.py check 688`: passed and ended `✔ Validation passed`. A rerun said the code "already passed an earlier check (2026-12-30T12:09:07Z) … nothing ran".
- Doc searches: `git grep -n 'changes_requested, checks'` found only the two `proposal()` lists, both updated. `git grep -n '`pr_gate`'` found `REFERENCE.md:595`, updated, and the factory README's `wait` line, which needed no change. `git grep -n 'way_refusal\|way direct.*agent'` found only `train.py`, updated. Also checked: REFERENCE's direct-train sentence, the factory README's `--asking` sentence and CONTRIBUTING's *Writing a tracker*.
