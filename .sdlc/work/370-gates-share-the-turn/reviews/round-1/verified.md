- KEPT: code: C1: plugins/factory/scripts/factory.py:5600: `turn` is computed without looking at `kind`, so an `accept` or agent step admitted by fit writes `turn: false`. R1 allows that only for a `gate`; fix it with a `kind == "gate"` condition and add a test.
- KEPT: behaviour: C2: plugins/factory/README.md:306: "(one gate at a time by default)" is now false, because two gates admitted by fit run at once under the default `gate_jobs`.
- KEPT: docs: C3: plugins/factory/README.md:306-307: the same stale parenthesis, which contradicts lines 347-348 of the same section. One edit fixes both C2 and C3, for example "(one gate on its fixed weight at a time by default)".

## Notes

- **C1:** I confirmed it by reading the code. `kind` is normalised at line 5597, and line 5600 is `turn = not (cores is not None and held == 0)`. `slot_pick()` reads `turn` only for gates, so which slots get picked is unaffected. Only the ticket's content breaks R1. A grep of the tests found no assertion on `turn` for a fit `accept` or agent step.
- **C2 and C3:** these are one defect reported by two roles. I kept both because each is true of the current text. The R11 section of `checks.md` doesn't grep for this wording, so it wouldn't catch it.
- **Gate:** `build/round-1.gate.md` reads PASS, with `Scope: round` (`./round-check.sh`). I didn't look for its test count, and I ran neither the gate nor any test.
- **Outside these changes:** `decisions.md` has D1 decided as "keep a free turn from tickets behind a fit gate waiting on cores". `take_plan()` in `factory.py` still reads only each ticket's `kind`, `weight` and `turn`, not its `cause`, so this diff doesn't yet implement that decision. The next build round should pick it up.
