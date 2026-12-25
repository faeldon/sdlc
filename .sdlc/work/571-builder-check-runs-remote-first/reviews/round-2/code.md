VERDICT: PASS

Both changes kept last round were made in `docs/CONTRIBUTING.md`. I read the diff and the grep results. I ran no tests or commands that run tests.

- **Line 92:** `factory.py check` now gets a gate's share only "when it runs `check` here, after `round_remote` exits 75". That is the wording the kept change asked for.
- **Lines 140-141:** the `--round --remote` aside is gone. Plain `./check.sh` now lists `factory.py check` beside CI, the landing's gate, ship and the hand gate, with a clause that it first tries the remote round gate. The lines are reflowed.

## Notes
- NIT: docs/CONTRIBUTING.md:96: the reflow left a short orphan line ending "pressure:" before the next paragraph line. It's cosmetic. {style S low}
- NIT: plugins/factory/scripts/factory.py:6950: `_round_command()` is called before the local path even when no remote is set. This is cheap, but the plan's "no `round_remote` runs as today" is only true if that call has no side effects. A one-line test of `check` with none set would pin it, and the existing 559 tests probably do. {tests S low}
  - This is the round 1 nit. It is still true: the call is now at line 6958, and my grep of `tests/test_factory_gate.py` for a test of that case found nothing.
- Done well: the docs now say exactly when `factory.py check` takes a gate's share. They also name its remote-first behaviour without hiding the full-suite guarantee of a plain `./check.sh`.
