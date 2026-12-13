VERDICT: PASS

The round 4 rework changes only the `gate-jobs` shim's `remove_in`, now `1.16.0`, and its test. It behaves as D4's answer ("a later minor") and the spec's Verification describe, and nothing needs another round.

- **Release reading:** `unreleased` shows the current version as 1.14.1 and the next as 1.15.0, with no shim overdue, due or unversioned. The shim therefore isn't due in the release that ships this change, which leaves one release where hosts see the warning.
- **Tests:** `tests/test_machine.py` and `tests/test_deprecations.py` passed, 144 tests.
- **Config:** `factory.py config` shows 10 slots, `gate_jobs` 1 and a gate weight of 7. It still warns that `gate_jobs` is deprecated, as expected while the base branch sets it.
- **Vet:** `vet --strict` reports 0 problems.

## Notes

- **`checks.md`, *The docs name the machine budget*:** I didn't run it, and I expect exit 0. This round's rework changed neither the factory README, `docs/REFERENCE.md` nor `.sdlc/factory.toml`. My earlier rounds found both docs naming `[machine] slots`, and the diff of `.sdlc/factory.toml` shows the `gate_jobs = 1` line removed.
- **End-to-end pool run:** I didn't repeat the scratch-repo run, because this round's rework touches no runtime code.
- **Not run:** no real agent session (a paid model call), and neither the hand gate nor the board end to end. The load check with parallel builds and a landing is the person's, as the spec says.
- **Suite:** the result for this round is the gate record `build/round-4.gate.md`, which passed with `Scope: round`.

## Evidence

$ uv run --quiet --script scripts/sdlc.py unreleased
$ uv run --group dev pytest -q tests/test_machine.py tests/test_deprecations.py -n auto
$ uv run --quiet --script scripts/sdlc.py vet --strict
$ uv run --quiet --script plugins/factory/scripts/factory.py config
