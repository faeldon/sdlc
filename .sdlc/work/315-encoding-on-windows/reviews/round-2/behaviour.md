VERDICT: PASS

## Notes

**The change kept from round 1 was made:**
- The helper check now follows a portable test's parameters, a reached fixture's parameters, and `autouse=True` fixtures in the test file and in `conftest.py`.
- Run against `HEAD`'s `test_setup_lifecycle.py`, it now reports the `plugin` fixture's three writes (`plugin:68`, `plugin:69` and `plugin:72` in `HEAD`'s numbering). All three pass `newline="\n"` in the worktree.
- The planted test covers a fixture that is requested but never mentioned, and the helper tests pass.

**End-to-end path:** I stood in for Windows with an ISO8859-1 locale and Python's UTF-8 mode off. `test_mark_spec_records_the_blob_of_spec_md` and `test_uninstall_leaves_the_pre_setup_tree` both pass under it. The two `factory_records.py` tests also pass.

**Checks:** the change folder has no `checks.md`, so there are no acceptance checks to predict. It has no `decisions.md` either.

**Not verified:**
- Whether CI's Windows job on `main` goes green can only be seen after this lands.
- I didn't rerun the whole suite. This round's gate record, `build/round-2.gate.md`, shows `./check.sh` passing with exit 0.

## Evidence

$ cd <path-to-clone> && uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -k "helper"
$ cd <path-to-clone> && env LC_ALL=en_US.ISO8859-1 PYTHONUTF8=0 uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_mark_spec_records_the_blob_of_spec_md tests/test_setup_lifecycle.py::test_uninstall_leaves_the_pre_setup_tree
$ cd <path-to-clone> && uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_a_stray_byte_in_the_ledger_reads_past_it tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
$ cd <path-to-clone> && uv run --group dev python -B -c "
import subprocess, sys
sys.path.insert(0, 'tests')
import test_windows as w
show = lambda p: subprocess.run(['git', 'show', 'HEAD:' + p], capture_output=True, encoding='utf-8', check=True).stdout
for f in ('tests/test_setup_lifecycle.py', 'tests/test_sdlc.py'):
    found = w._helper_findings(show(f), show('tests/conftest.py'))
    print(f, len(found), found)
"
