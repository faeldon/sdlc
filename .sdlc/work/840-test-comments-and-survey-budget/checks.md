# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The factory's beside-list docstring holds no count

Only restoring the count to the docstring could fail it.

```sh
grep -qF '"""The modules bound to `factory.py` but `name`."""' tests/test_modules.py
grep -cF 'all eight others' tests/test_modules.py | grep -qx 0
```

## The static gate runs the survey skill's budget

Only removing the id from `STATIC` could fail it.

```sh
grep -qF '"tests/test_skills.py::test_survey_s_skill_stays_under_its_budget",' tests/static_gate.py
```

## The two git bounds say they don't guard 817's cuts, and name what does

Only rewording the comments back could fail it; the limits' values are pinned as they were.

```sh
grep -cF "with 817's cuts to the landing's reads" tests/test_train_gate.py | grep -qx 0
grep -qx 'READING_GIT_BOUND = 267' tests/test_train_gate.py
grep -qx 'STEP_GIT_BOUND = 187' tests/test_train_gate.py
grep -qF 'test_begin_asks_git_for_no_changes_paths' tests/test_train_gate.py
grep -qF 'TRAIN_GIT_BOUND' tests/test_train_gate.py
grep -qF 'test_a_change_below_the_bound_is_never_compared_with_its_base' tests/test_train_gate.py
grep -qF 'test_a_change_entry_reads_its_parts_once_but_after_a_probe' tests/test_train_gate.py
```
