VERDICT: CHANGES

- CHANGE: scripts/metrics.py:833: `PS_WRITES` includes the aliases `ac` and `ni`, and `_shell()` applies it to Bash commands too, so `ac -p` and `ac -d` (BSD's accounting command, `/usr/sbin/ac` on this Mac, which only reads) and `ni --version` (@antfu/ni's binary) each count as a file write in `shell_edits=`. The intent allows aliases only "where unambiguous", `shell_edits=` must keep its meaning, and the comment's "where no program shares them" is false. Drop both aliases or count them only for a `PowerShell` call, and add `ac -p` as a no-write test case.

## Notes

- There is no `checks.md` and no `spec.md` (Tier 1), so there were no acceptance checks to read. I ran the end-to-end paths the Approach names.
- **PowerShell cmdlets:** `_shell()`, run directly, counts `Set-Content`, `Out-File`, `Add-Content` and `New-Item` of a file as writes. It counts none for `New-Item -ItemType Directory`, `Get-Content` or `Get-ChildItem`. The same run shows the `ac` and `ni` false positives.
- **`open-seed`:** the existing refusal test, which now asserts exactly one `nits` call, passes with the same refusal.
- **Briefs:** both contain the pinned clause in the same words, and the pinning test passes. I did not run a live approver or arbiter session.
- **Guard:** `tests/test_guard.py` is untouched by the diff and passes.
- The suite's result is the gate record `build/round-1.gate.md` (PASS, `./check.sh`), which I read and did not rerun.

## Evidence

```
$ uv run --quiet --group dev python -B -c '
import importlib.util as u
s = u.spec_from_file_location("m", "scripts/metrics.py"); m = u.module_from_spec(s)
import sys; sys.modules["m"] = m; s.loader.exec_module(m)
for c in ["Set-Content a.py x", "Get-Date | Out-File a.txt", "Add-Content a.txt x", "New-Item a.txt", "ni a.txt", "ac a.txt x", "New-Item -ItemType Directory d", "Get-Content a.py", "Get-ChildItem", "ac -p", "ac -d", "ni --version", "ni react"]:
    print(repr(c), "writes =", m._shell(c, None)[0])
'
$ ls /usr/sbin/ac
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_guard.py tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command
```
