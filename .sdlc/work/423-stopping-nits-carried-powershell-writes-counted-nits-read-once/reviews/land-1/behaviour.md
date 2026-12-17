VERDICT: PASS

## Notes

The change does what the intent's Approach says.

- **PowerShell file writes:** I loaded the built `scripts/metrics.py` and called `_shell()` on ten commands.
  - `Set-Content`, `Out-File`, `Add-Content` and `New-Item` of a file counted as writes, as did `ac` and `ni` from the PowerShell tool.
  - `New-Item -ItemType Directory`, `Get-Content`, and Bash's `ac -p` and `ni --version` did not.
  - The named metrics tests passed, including the one that counts `shell_edits` from a session transcript.
- **Guard:** `tests/test_guard.py` passes (114 tests), and this diff doesn't touch it.
- **`open-seed` reads the nits once:** the named seed test, which now asserts exactly one `nits` call and still gets the refusal naming the claiming change, passed.
- **Approver and arbiter briefs:** both carry the pinned sentence, and the approver's brief bars `→ nit:` and `→ dropped:` for such a nit. The wording test passed. I didn't run a live approver or arbiter session.
- **`checks.md`:** the change has none, so there is no acceptance check to predict.
- **Gate:** `build/land-1.gate.md` records `./check.sh` green on this landing build. I didn't run the suite again.
- A `git status --porcelain` after the runs exited 75 once for lack of slots and succeeded on retry. It showed only the factory's own run and gate records changed. My verdict doesn't rest on it.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_metrics.py -k "shell_edit_is_known or powershell_alias_writes_only or alias_counts_as_a_write or powershell_call_is_counted" tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
$ uv run --group dev pytest -v -p no:cacheprovider tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor
$ uv run --group dev python -B -c "
import importlib.util as u
s = u.spec_from_file_location('m', 'scripts/metrics.py'); m = u.module_from_spec(s); s.loader.exec_module(m)
for tool, c in [('PowerShell', 'Set-Content a.py x'), ('PowerShell', '\"x\" | Out-File a.txt'), ('PowerShell', 'Add-Content a.txt x'), ('PowerShell', 'New-Item -ItemType File a.txt'), ('PowerShell', 'New-Item -ItemType Directory build'), ('PowerShell', 'ac a.txt x'), ('PowerShell', 'ni a.txt'), ('PowerShell', 'Get-Content a.py'), ('Bash', 'ac -p'), ('Bash', 'ni --version')]:
    print(tool, repr(c), m._shell(c, None, tool)[0])
"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_guard.py
```
