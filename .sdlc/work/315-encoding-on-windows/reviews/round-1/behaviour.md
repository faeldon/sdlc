Behaviour checks for 315 have passed so far; I'm now writing up the verdict.

VERDICT: PASS

## Notes

**Checks:** the change folder has no `checks.md`, so there are no acceptance checks to predict. It has no `decisions.md` either.

**Outcomes:**
- **`_git()` and the Windows failure:** I stood in for Windows with an ISO8859-1 locale and Python's UTF-8 mode off. Under it, `test_mark_spec_records_the_blob_of_spec_md` passes. The write after it passes `newline="\n"`.
- **The helper check:** its tests pass, including the planted-helper one. Run against `HEAD`'s `test_sdlc.py` and `conftest.py`, the new check reports `_git:738` and eight other places, so it would have caught the original bug.
- **One file-or-empty read:** both new tests in `test_modules.py` pass. A ledger with a stray `0x97` byte is read past by `card_reading`, `confirmed_defaults` and `reading`. `open_ledger()` and `vouched_in()` stay strict, each with a comment saying why.

**What I couldn't verify:**
- Whether CI's Windows job on `main` goes green can only be seen after this lands. The locale run is a stand-in, not Windows.
- I didn't rerun the whole suite. This round's gate record, `build/round-1.gate.md`, shows `./check.sh` passing with exit 0.

## Evidence

$ env LC_ALL=en_US.ISO8859-1 PYTHONUTF8=0 uv run --group dev python -c "import locale; print(locale.getpreferredencoding(False))"
$ env LC_ALL=en_US.ISO8859-1 PYTHONUTF8=0 uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_mark_spec_records_the_blob_of_spec_md
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -k "helper"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_a_stray_byte_in_the_ledger_reads_past_it tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
$ uv run --group dev python -B -c "
import subprocess, sys
sys.path.insert(0, 'tests')
import test_windows as w
show = lambda p: subprocess.run(['git', 'show', 'HEAD:' + p], capture_output=True, encoding='utf-8', check=True).stdout
found = w._helper_findings(show('tests/test_sdlc.py'), show('tests/conftest.py'))
print(len(found), found)
"
