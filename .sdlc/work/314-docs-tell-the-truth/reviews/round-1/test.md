VERDICT: PASS

## Notes

**Coverage.** This is a text-only change, so acceptance checks are the right level and no suite test is needed. Each of the seven fixes has its own section in `checks.md`. I ran none of them. I judged them by reading them against the diff and the builder's record of the old wording. The builder didn't run them against the base to watch them fail. Its evidence record shows `sdlc.py accept 314` exiting 0 on the build.

| Check in `checks.md` | Expected on this build | Without the change |
|---|---|---|
| `landing.py` docstring | pass | fails: the new `_run_setup()` and `shots()` wording is absent |
| Factory README names `shots` | pass | fails |
| `REFERENCE.md` and `SDLC_CPUS` | pass | fails, on both halves |
| `retro.indicators` comment | pass | fails, on both halves |
| `AGENTS.md` and `runs/unrecorded` | pass | fails |
| Checks template and builder quote | pass | fails |
| Ship's factory brief | pass | fails, since the old line was there on one line |

All seven only read files, so they leave the tree unchanged.

**Existing tests that hold the edited texts:**
- `tests/test_defaults.py` pins the builder's quote to `templates/checks.md`, and checks the setup record for drift.
- `tests/test_feature_map.py::test_agents_md_fits_100_columns` caught one over-long line during the build, which was fixed.

**The run.** `build/round-1.gate.md` records `GATE: PASS` for `./check.sh`, exit 0, with the tree unchanged. Its last 80 lines show only plugin validation, so it gives no test count. The builder's named run of eight test files reports `1094 passed`. I ran no tests, as no finding rests on one.

- NIT: .sdlc/work/314-docs-tell-the-truth/checks.md:38: the `retro.indicators` check greps a several-word phrase on one line of a rewrappable comment, so a rewrap would fail it with the text still there; grep a short token such as `FILES` {tests S low}
- NIT: .sdlc/work/314-docs-tell-the-truth/checks.md:14: `! grep -q "the only$"` depends on where lines wrap anywhere in `landing.py`; the joined-text grep after it already proves the fix {tests S low}
