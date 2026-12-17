- KEPT: behaviour: C1: scripts/metrics.py:833: `ac` and `ni` are in `PS_WRITES` and are matched for Bash commands too, so `ac -p`, `ac -d` or `ni --version` count as a file write in `shell_edits=`. Drop both aliases or count them only for a `PowerShell` call, and add `ac -p` as a no-write test case
- KEPT: docs: C2: docs/REFERENCE.md:2183: the `shell_edits=` definition leaves out the PowerShell cmdlets this change now counts and says a shape not named isn't counted. Add them, naming the aliases only as C1's fix leaves them

## Notes

- I read `scripts/metrics.py:820-902`: `PS_WRITES` holds both aliases, and the branch at line 896 matches on the program name alone, with no check of which tool ran the command. `which ac` returned `/usr/sbin/ac` on this machine. `ni` isn't installed here, so the @antfu/ni collision is by that tool's known binary name, and I didn't run it.
- C1: the intent allows aliases only "where unambiguous". The plan lists `ac` and `ni`, but its premise that no program shares them is false, so the plan doesn't settle it.
- C2: `docs/REFERENCE.md` is in `untouched`, but the line was accurate until this change widened what is counted, so it isn't pre-existing. If C1 drops the aliases, the doc must not name `ac` or `ni`. If C1 limits them to `PowerShell` calls, it should say so.
- I ran no tests and didn't read the gate record. One combined read-only command didn't run because the machine's slots stayed short (exit 75), so I read the plan and the doc with narrower calls. Neither answer depends on a test result.
