VERDICT: PASS

The tests and checks cover every outcome the intent sets, apart from the wall-time comparison, which the builder deferred. That one can't be tested.

The Tier 1 intent has no numbered requirements, so I mapped its Outcome bullets:

| Outcome | What would fail without the change |
|---|---|
| `check.sh` runs worksteal | `tests/test_hand_gate.py::test_check_sh_takes_the_share` pins the exact line, and the new flag is what makes it pass. |
| `round-check.sh` runs worksteal | `test_round_check_runs_its_steps_in_order` and `test_round_check_with_no_changed_path_runs_the_always_set_and_validates` in `tests/test_round_tests.py` compare the logged command lines exactly. They fail without the flag. |
| CI's Linux job runs worksteal, Windows unchanged | The first section of `checks.md`. |
| `pytest-xdist` floor is `>=3.2` | The second section of `checks.md`. |
| `./check.sh` passes | The gate record. |

- **Checks:** both sections in `checks.md` grep fixed strings and leave the tree unchanged. Both fail against the old files and pass against the edited ones. The CI check uses `grep -qxF` on one whole line, so it isn't affected by a rewrap.
- **Test count:** I didn't run the suite. `build/round-1.gate.md` says `GATE: PASS` for `./round-check.sh` at `Scope: round` (636.9 s, tree unchanged). Its output tail is only a `claude plugin validate` listing, so I could not read a test count from the record.
- **Other pinned lines:** nothing else in the repo pins the old `-n` line. `docs/REFERENCE.md`, `plugins/factory/README.md` and `factory.py` quote `pytest -n "${SDLC_CPUS:-auto}"` as a generic example of taking a share. The plan leaves those alone on purpose.

## Notes
- **Wall-time outcome:** the third Outcome bullet (a `-n auto` run before and after) is not met. `notes.md` records the intent's figures (647 s against 616 s) and leaves the rerun as an unticked item. This is a person's step and can't be tested, and the plan says so.
- **Unrelated failure the builder found:** `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` fails inside a builder session, because it doesn't clear `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS`. That is not an order dependency and not this change's.
- PREEXISTING: tests/test_machine.py: `test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0` and `host2` cases) fails when the caller's `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set; it should `monkeypatch.delenv(..., raising=False)` both first.
- NIT: tests/test_hand_gate.py:1272: the pin checks the whole `check.sh` line, so it would also fail on a harmless flag reorder; that is acceptable and matches how the test already worked {tests S low}
