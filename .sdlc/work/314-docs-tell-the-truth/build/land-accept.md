ACCEPT: PASS

## Attempt 1

Held: landing.py's docstring names every host command the factory runs: `! grep -q "the only$" plugins/factory/scripts/landing.py && tr -s '[:space:]' ' ' < plugins/factory/scripts/landing.py | grep -qF '`_run_setup()`, and `shots()`'"'"'s `[ui] serve` and `[ui] shoot`'` isn't read-only: `$` outside single quotes
Build: 2f286cad10c82500
By: precheck

- held: landing.py's docstring names every host command the factory runs: `! grep -q "the only$" plugins/factory/scripts/landing.py && tr -s '[:space:]' ' ' < plugins/factory/scripts/landing.py | grep -qF '`_run_setup()`, and `shots()`'"'"'s `[ui] serve` and `[ui] shoot`'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 2f286cad10c82500

- landing.py's docstring names every host command the factory runs: exit 0, passed
    (no output)
- The factory README's host-command list names shots: exit 0, passed
    (no output)
- REFERENCE.md names the host commands not given SDLC_CPUS: exit 0, passed
    (no output)
- The retro.indicators comment counts no scripts: exit 0, passed
    (no output)
- AGENTS.md's verdicts list reads runs/unrecorded through evidence_problems(): exit 0, passed
    (no output)
- The checks template names the factory's landing: exit 0, passed
    (no output)
- Ship's factory brief points to the evidence record: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 1ad4d8a179d89af8

- landing.py's docstring names every host command the factory runs: exit 0, passed
    (no output)
- The factory README's host-command list names shots: exit 0, passed
    (no output)
- REFERENCE.md names the host commands not given SDLC_CPUS: exit 0, passed
    (no output)
- The retro.indicators comment counts no scripts: exit 0, passed
    (no output)
- AGENTS.md's verdicts list reads runs/unrecorded through evidence_problems(): exit 0, passed
    (no output)
- The checks template names the factory's landing: exit 0, passed
    (no output)
- Ship's factory brief points to the evidence record: exit 0, passed
    (no output)
