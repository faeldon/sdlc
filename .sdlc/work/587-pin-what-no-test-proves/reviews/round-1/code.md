VERDICT: PASS

I read the diff and the gate record. I ran no tests myself.

- The change is covered. The record, `build/round-1.gate.md`, shows a green round gate.
- **Digest test** (`tests/test_train.py`): `test_a_remote_round_gate_taken_before_the_report_runs_land_rest` takes the round gate before `build/round-1.md` exists. It then lands on a host that sets `land_rest`. It checks the `SDLC_CHANGED` text the round's remote check and the landing's `land_rest` were each told, and that the change folder is in neither. It also checks the digests match and that `land_rest` ran in place of `check`.
- **Lagging listing test** (`tests/test_register_github.py`): `test_a_lagging_listing_reruns_no_landed_write` runs a filing and a retirement, each stopped after every write in turn, under a new `FAKE_GH_LAG` mode in the fake `gh`. A rerun then sends none of the writes that landed before the stop. This is the `done` skip's test.
- **Star-run case** (`tests/test_pull_request.py`): the long `"* "` run runs in a child Python killed after 30 seconds, so a backtracking regex fails the case instead of hanging the gate.

## Notes
- The `sending` skip and its three `landed()` readers in `scripts/register_github.py` are removed. This is the removal the intent allows, and the builder recorded it as default D1. The `done` skip stays. The module docstring and `once()`'s docstring both say what is gone. Their claim is that each caller checks `plan()`'s fresh read before it reaches `once()`. I confirmed that for `holder()` and the `post()` path, whose view checks sit in the callers. I did not trace every caller.
- D2 records that a rerun still resends the one stopped write while the listing lags. That was true before this change, so it is not a finding here.
- I did not re-run the "put `*` back in `[-+]`" or "remove each skip" proofs the plan describes. The diff alone doesn't show them.
- Done well: the child-process timeout is the right tool for a regex that can't be interrupted. The fake's lag is opt-in and reset in the `gh` fixture. The test docstrings say what each one proves and what it can't.

- NIT: tests/test_register_github.py:497: `assert total > 2` guards the loop's range, but its failure message is just a number {tests S low}
