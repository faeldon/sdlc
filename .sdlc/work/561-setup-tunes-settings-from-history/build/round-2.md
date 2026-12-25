The seed template in `skills/setup/tune.md` now puts `Theme:` on its own line, under the body placeholder and above `Raised <date>.`, as `/sdlc:idea`'s entry shape has it.

All three kept and nit lines named the same fault, and that one-line edit fixes all three:
- **code [correctness] (`tune.md` ~50):** `Theme:` now starts its own line, so a seed copied from the template is in the shape the register reads.
- **behaviour (`tune.md:53`):** same fix.
- **security nit (`tune.md:47`):** same fix.

`tune.md` is now 70 lines, exactly at its limit, with no line over 100 columns. `test_skills.py` and `test_tune.py` together pass (629 tests), and the acceptance checks still pass. I added no test and changed no code, so this round has no broken run. No list the docs restate changed.

`plan.md` and `notes.md` are unchanged.

- UNTESTABLE: none

I raised no decisions.

## Evidence

```
$ uv run --group dev pytest -q -n 4 --dist worksteal tests/test_skills.py tests/test_tune.py
$ uv run --quiet --script scripts/sdlc.py accept 561 > /dev/null
```
