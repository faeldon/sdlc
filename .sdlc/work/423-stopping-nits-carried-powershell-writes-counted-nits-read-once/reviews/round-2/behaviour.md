VERDICT: PASS

## Notes

- **Kept change, `ac`/`ni` aliases: made.** In a `Bash` call, `ac -p`, `ac -d` and `ni --version` count as no write. In a `PowerShell` call, `ac` and `ni` count as writes, but `ni -ItemType Directory` doesn't.
- **Kept change, `docs/REFERENCE.md:2183`: made.** `shell_edits=` now names the four cmdlets and both aliases, excludes `New-Item` of a directory, and says the aliases count only in a PowerShell call, which matches the code.
- **End-to-end path:** the intent names no command, so I ran the changed classifier on 12 commands, each with its tool name, and all 12 came out as intended. The named tests also pass (156): the whole-transcript alias test, `tests/test_guard.py`, the pinned brief wording, and the open-seed test that counts one `nits` call.
- **`checks.md`:** this change has none, so there was no acceptance check to read.
- **Suite:** not rerun. The round 2 gate record shows `./check.sh` passing.

## Evidence

```
$ uv run --group dev python -B -c "
import importlib.util
s = importlib.util.spec_from_file_location('m', 'scripts/metrics.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
cases = [('Bash','ac -p',False),('Bash','ac -d',False),('Bash','ni --version',False),('PowerShell','ac n.txt more',True),('PowerShell','ni n.txt',True),('PowerShell','ni -ItemType Directory b',False),('PowerShell','Set-Content a.py x',True),('PowerShell','\'x\' | Out-File n.txt',True),('PowerShell','Add-Content n.txt x',True),('PowerShell','New-Item -ItemType File n.txt',True),('PowerShell','New-Item -ItemType Directory b',False),('PowerShell','Get-Content a.py',False)]
bad = 0
for t, c, want in cases:
    got = m._shell(c, None, t)[0]; bad += got is not want; print(t, repr(c), got)
raise SystemExit(bad)
"
$ uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command tests/test_metrics.py::test_a_powershell_alias_writes_only_in_powershell tests/test_metrics.py::test_an_alias_counts_as_a_write_only_from_the_powershell_tool tests/test_metrics.py::test_a_powershell_call_is_counted_as_a_bash_one tests/test_guard.py tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
```
