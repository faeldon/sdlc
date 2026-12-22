The one KEPT change is done, and the work is uncommitted. This round changed only the factory README and two docstrings, so no requirement's behaviour moved. I didn't run the full suite.

## Kept change

- **C1, `plugins/factory/README.md`:** you were right that `fresh` often returns `held` before it asks about the train. The passage now says `start --for build`, `patch` and `restart` refuse, naming the train, and then: "`fresh` leaves its branch where it is, `held` or refused."

  I used the arbiter's wording rather than the reviewer's. `held` also comes back for a run at `stage: build` and for one upgraded to Tier 2 part way, and "where a patch round is on offer" leaves those two out.

Two docstrings had the same gap, so I corrected them as well:
- **`cmd_fresh()`:** it now says the train refusal is for a change that isn't `held`.
- **`test_fresh_never_moves_the_branch_of_a_change_live_in_a_train`:** it now says the refused change is one no run holds.

## Tests

- **Broken runs:** none this round, because no code or assertion changed.
- **Named tests:** the train, factory docs, feature map, nothing-local and factory gate files gave 213 passed.
- **Other checks:** `ruff format --check`, `ruff check` and the acceptance check pass, and a search finds none of the old wording.

`plan.md` needed no change: it says `cmd_fresh()` asks before it moves the branch, which is still true. There are no decisions to raise, and nothing is left in `notes.md`.

## Evidence

```
$ uv run --group dev pytest -q tests/test_train_lifecycle.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_factory_gate.py
$ uv run --group dev ruff format --check .
$ uv run --group dev ruff check .
$ uv run --quiet --script scripts/sdlc.py accept 523
$ ! git grep -n -e '`fresh`, `patch` and `restart`' -e "all refuse, naming the train" -- docs AGENTS.md README.md plugins/factory
```
