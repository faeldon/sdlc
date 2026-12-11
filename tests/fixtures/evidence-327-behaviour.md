VERDICT: CHANGES

- CHANGE: .sdlc/round-tests.py:316: rule (e) misses `tests/test_autopilot.py`, which starts `factory.py` as a process (`[factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args]` at line 2144, and the same path at line 1905). `_strings()` reads nothing from the attribute `factory.FACTORY_SCRIPT`, so the file is absent from the selector's output for `factory.py`. The intent's first Outcome bullet says a call whose arguments name a path under the scripts' folders selects the file. Read a loaded script's own path (`<module>.FACTORY_SCRIPT`, `<module>.__file__`) as a script path, and add that case to `tests/test_round_tests.py`.

## Notes

**End-to-end path.** I ran the selector on this repo with `SDLC_CHANGED=plugins/factory/scripts/factory.py` and `SDLC_FORK=HEAD`. `factory.py` has no diff, so the output is rule (e)'s files plus `ALWAYS`: 20 files, without `test_autopilot.py`.

- **Rule (e)'s count:** calling `starts_script()` on every test file picks 15, which matches `notes.md`. I didn't re-measure the "before" counts or the two docstring-edit rows.
- **Not a loss against the old rule:** by the counts in `notes.md`, the old text match didn't pick `test_autopilot.py` either. The name graph may still pick it when a change reaches what it names. The failure is against the new rule as the Outcome states it.
- **A related, weaker case:** `tests/test_records_ledger.py` (lines 206 to 209) starts child processes that load `factory.py` and `sdlc.py`, passing `factory.__file__` and `sdlc.__file__` through a comprehension variable. It runs a temporary writer script rather than either script directly, and rule (e) doesn't pick it. I haven't raised it as a separate change.
- **D1:** it's still an open default. This finding doesn't argue against it; it's a further shape of the same reading of names.

**Tests.** `tests/test_round_tests.py` passes, 30 tests. For the suite, I relied on the gate record `build/round-1.gate.md`: PASS, `./round-check.sh`, round scope. I didn't run the gate or the whole suite again.

**checks.md.** The change has none, and no `spec.md` (Tier 1), so there are no acceptance checks to predict.

## Evidence

$ cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && python3 -c '
import importlib.util, pathlib, re
s=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importlib.util.module_from_spec(s); s.loader.exec_module(r)
root=pathlib.Path(".")
h=r.runners(root)
print("helper runners:", sorted(h[0])[:80])
picked=[p.name for p in sorted(root.glob("tests/test_*.py")) if r.starts_script(p.read_text(), h)]
print(len(picked), picked)
rest=[p for p in sorted(root.glob("tests/test_*.py")) if p.name not in picked and re.search(r"sys\.executable|uv_script|\"--script\"|\"uv\"", p.read_text())]
print("unpicked but mention an interpreter:", [p.name for p in rest])
'
$ cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -n "str(factory.FACTORY_SCRIPT)" tests/test_autopilot.py
$ cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -nE -B14 -A6 "str\(factory\.FACTORY_SCRIPT\)" tests/test_autopilot.py; grep -nE "^FACTORY_SCRIPT|^    FACTORY_SCRIPT|FACTORY_SCRIPT =" plugins/factory/scripts/*.py; grep -n -B16 -A6 "argv = \[sys.executable, str(script)\]" tests/test_records_ledger.py
$ cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 .sdlc/round-tests.py
$ cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && git status --short; grep -nE "\.(__file__|FACTORY_SCRIPT|SCRIPT)\b" tests/test_*.py
$ cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && uv run --quiet --group dev pytest -q tests/test_round_tests.py
