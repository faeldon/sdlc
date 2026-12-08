ACCEPT: PASS

## Attempt 1

Held: _run_check()'s docstring names it the one function for the check and the build: `tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'the one function that runs a host' && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "other commands are \`open-seed\`'s worktree setup, \`_run_setup()\`, and \`shots()\`" && ! grep -qF "the one place this script runs a host's command" plugins/factory/scripts/factory.py` isn't read-only: `<` outside single quotes
Build: ccc5fe89bd65df56
By: precheck

- held: _run_check()'s docstring names it the one function for the check and the build: `tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'the one function that runs a host' && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "other commands are \`open-seed\`'s worktree setup, \`_run_setup()\`, and \`shots()\`" && ! grep -qF "the one place this script runs a host's command" plugins/factory/scripts/factory.py` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: ccc5fe89bd65df56

- _run_check()'s docstring names it the one function for the check and the build: exit 0, passed
    (no output)
- The feature map's checks.md entry names the factory landing's accept, and when it runs: exit 0, passed
    (no output)
- The process guide says when the factory landing reruns the checks: exit 0, passed
    (no output)
- The land skill's fullest question reads as land_question() words it: exit 0, passed
    (no output)
