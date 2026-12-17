VERDICT: PASS

## Notes

Both changes kept from round 1 were made:
- **Aliases:** `ac` and `ni` now count as writes only when the call's tool is `PowerShell`. `_behaviour()` passes the tool name through to `_shell()`. The tests pin `ac -p`, `ac -d` and `ni --version` as no-writes in Bash, and `test_an_alias_counts_as_a_write_only_from_the_powershell_tool` covers the whole path from transcript to role line.
- **Docs:** `docs/REFERENCE.md:2184` names the four cmdlets and both aliases, limits the aliases to a PowerShell call as the code does, and excludes `New-Item` of a directory.

Neither of my round 1 nits is still true, so I don't raise them again. I have no new findings.

Done well: the full cmdlet names match in any shell call and only the ambiguous aliases depend on the tool, so the fix stays narrow.

What I ran:
- I read `build/round-2.gate.md`: `./check.sh`, PASS, exit 0. I did not run the gate.
- `uv run --group dev pytest -q tests/test_metrics.py -k "shell_edit_is_known or powershell or alias_counts"`: 40 passed.
