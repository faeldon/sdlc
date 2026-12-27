VERDICT: PASS

I made no `CHANGE` findings.

- **Requirements:** each requirement in `intent.md` has code and a test. This change is Tier 1, so there is no `spec.md`.
- **Test race fix:** `tests/test_machine.py` now runs `set -e; true | false`. The first stage writes nothing, so it can't die of a broken pipe and exit 141. The expected stage line is unchanged, and the test still checks that each captured call leaves exactly one stage line.
- **`_patched_line()`:** `plugins/factory/scripts/landing.py` falls back to the round's cause when the ask record has no answers, kept lines or directions. A gate round now reads `the landing gate (<file> attempt <n>)`. Any other cause reads `the landing's <cause>`, and a missing cause reads `no recorded cause`. It no longer says `the person's words`.
- **Data shape:** `read_patch_ask` returns `cause` and `gate` (`{file, attempt}`) as `_patched_line()` uses them. I confirmed this from its docstring and its parsing lines in `factory.py`.
- **Contract:** no trailer, record format or lifecycle table changes. The new docstring text points at the requirement and states the behaviour. It adds no comment I'd ask to have removed.
- **Gate:** the round-1 gate record shows PASS (`Scope: round`). I did not run the gate or any test.

## Notes
- **Done well:**
  - The test builds the ask record in the real on-disk format and reads it back through `read_patch_ask`.
  - It also covers the person's-words case with a `DIRECTION` round.
  - The comment in `test_machine.py` explains the constraint it works around.
- **Not covered:** I found no test for the non-gate cause fallback (`the landing's <cause>`) or the `no recorded cause` branch. This is not a `CHANGE`: the intent's two named tests are met, and the other branch is plain string formatting.
- **Ran:** `git diff`, `git status`, and read-only greps. No tests were run.

- NIT: tests/test_land.py:2222: add a one-line assertion for the non-gate cause fallback (`the landing's <cause>`) {tests S low}
