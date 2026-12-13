VERDICT: PASS

## Notes

**D4 ("a later minor") is met.** `gate-jobs` now has `remove_in = "1.16.0"`. The plugin is at 1.14.1 here and on `main`, so this change's minor release, 1.15.0, warns hosts and can still be cut. I found nothing the rework broke.

One thing to watch at landing: if another change releases 1.15.0 first, this one would ship in 1.16.0. The release step would then refuse until the shim is removed or `remove_in` is moved.

- NIT: plugins/factory/prompts/common.md:14: The builder's and resolver's prompt still says `check` "waits for a gate slot". It now waits for a gate's weight, less what the session holds. {docs S low}
- NIT: plugins/factory/scripts/factory.py:4893: With `gate_jobs` larger than `slots` (5 on a pool of 4), only 4 gates fit, so the "gate_jobs = N gates still fit" wording is not true there. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5151: no test reads the new agents' wait line (`N of the M slots agents may hold in use`), so it could revert to the old pool-only line unnoticed. {tests S low}
- NIT: tests/test_machine.py:109: the comment says removal in the very next release is ruled out, but `remove_in > current` accepts 1.15.0 while the current version is 1.14.1. Either reword the comment or assert the minor gap in a way that still holds after 1.15.0 is released. {tests S low}

On the second nit, the quoted "gates still fit" wording now appears only in the spec's R2. The shipped code and docs say `gate_jobs` "bounds" the gates, which stays true as an upper limit.

**Done well:** the deprecation test now checks the person's answer (same major, a minor boundary, past the current version), not only that `remove_in` exists.

**What I ran:**
- **Gate record:** `build/round-4.gate.md` is green (`./round-check.sh`, `Scope: round`). I did not rerun the gate.
- **Named tests:** `uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py::test_gate_jobs_has_a_deprecation_entry tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read` gave 2 passed.
