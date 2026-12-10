I made the fix you asked for in both places, and ran no git command.

- **`README.md`, Install, around line 42:** the old text said Claude Code on Windows needs Git Bash "anyway", which isn't true now that it may run in PowerShell. It now says Git for Windows' `sh` runs the commands a host configures. It adds that Claude Code may run its own commands in PowerShell or Git Bash, and that configured commands still go through that `sh` either way.
- **`docs/REFERENCE.md`, around line 125:** the old text said the skills' own commands run in Git Bash on Windows. It now says the config means the same thing whichever shell Claude Code uses for its own commands, PowerShell or Git Bash, because the commands a host configures still run through Git for Windows' `sh`. I also rewrapped an overlong line in that paragraph.

Five test files that cover the docs and Windows rules passed (902 tests), and a grep confirms both new sentences are in place. I didn't rerun the full suite, since only these two docs changed.

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_nothing_local.py tests/test_feature_map.py tests/test_defaults.py tests/test_windows.py tests/test_skills.py
$ tr -s '[:space:]' ' ' < README.md | grep -qF "Claude Code may run its own commands there in PowerShell or in Git Bash; the commands you configure still run through Git for Windows' \`sh\` either way." && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "whichever shell Claude Code runs its own commands in there, PowerShell or Git Bash: the commands a host configures still run through Git for Windows' \`sh\`."
