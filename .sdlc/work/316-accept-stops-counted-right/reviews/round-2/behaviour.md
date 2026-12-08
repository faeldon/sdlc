Checking round 2: the reworked doc sentence matches what the code does, and the two named tests pass. Writing up the review now.

VERDICT: PASS

The kept change is made. `docs/REFERENCE.md` now says that a loop's attempt recorded before its `By:` line existed can't be told from a person's, and is counted. The code does that: an unmarked attempt counts 1, and attempts marked `By: precheck`, `By: train` or `By: autopilot` count 0. Both tests for the change's two outcomes pass.

## Notes
- **`checks.md`:** the change has none, so there is no acceptance check to predict. There is also no `decisions.md` and no spec (Tier 1).
- **Gate:** `build/round-2.gate.md` records a pass. I did not run the suite again.
- **End-to-end path:** the rework named only `docs/REFERENCE.md`, so I did not repeat round 1's runs in throwaway host repos (the refused-commit rerun, the train loop and the retrospective report).
- **Line wrap, cosmetic:** the reworked paragraph still has one line much longer than its neighbours, the one beginning "resolved conflicts (`landing`)". It doesn't change how the page renders.

## Evidence
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python -c "
import importlib.util
s = importlib.util.spec_from_file_location('fr', 'scripts/factory_records.py')
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
old = '## Attempt 1\n\nVerdict: PASS\n'
marked = ''.join(f'## Attempt {n}\n\n{by}\nVerdict: PASS\n\n' for n, by in enumerate(['By: precheck', 'By: train', 'By: autopilot'], 2))
print('unmarked', m.landing_accepts(old))
print('marked', m.landing_accepts(marked))
print('both', m.landing_accepts(old + '\n' + marked))
"
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept
