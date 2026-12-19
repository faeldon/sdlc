VERDICT: PASS

The rework made the kept change this role asked for. The board test and `status` tests cover it. Two things remain: how staleness is handled, and one nit raised again from round 1.

Round 1's kept changes from the test side:
- **Culprit in the nowrap headline.** `test_machine_line_names_the_culprit` now asserts the culprit text is outside the headline. It also asserts the span sits right after `m-gauge`, and that the CSS rule has `white-space: normal`. It would fail if the span moved back into the headline.
- **Staleness.** The reviewer asked for a null when the reading is stale. The rework did something different. The board mutes the culprit (`m-culprit stale`) and `status` dates it. The tests pin both: the board test covers ages 60 and 7200, and `test_status_dates_the_culprit_line` asserts `· 2h ago` on the heading, with and without memory figures. A reading is never shown as current. That meets the intent, so I'm not raising it again. It is a deviation from "return null", which the person may want to know.
- **Docs.** Both `docs/REFERENCE.md` additions are present, the park-line sentence and the `Machine:` paragraph. The second points to the README rather than repeating the rule.

Everything else is unchanged from round 1:
- R10 is covered by `test_an_agent_park_reads_as_memory_held_outside`, which asserts `park_line` and the board card's label.
- R14 is covered by the `status` tests. They cover the culprit line, a missing culprit or no pressure, control characters in a name, and `read_reading` validation. These tests can fail: the strings are asserted exactly and each negative case has its own case.
- R15 is covered by the board test above.
- R18 and R19 are covered by the acceptance checks in `checks.md`.

## Notes
- NIT: `.sdlc/work/468-park-under-outside-memory-pressure/checks.md`: the second check's three long-phrase `grep -qF` lines break on a rewrap of the `factory.py` comments. Grep a short token such as `outside the factory` per comment name instead {tests S low}
- Gate: `build/round-2.gate.md` is `GATE: PASS`, `Scope: round`, command `./check.sh --round`, exit 0. I ran no tests myself.
- Checks in `checks.md`, read but not run:
  - "The agent park is in the docs" folds whitespace for the file loop, so it should pass.
  - The three long-phrase greps in the same check are the rewrap-fragile ones, as the nit says.
  - "The board's .flag rule is retired" is a plain grep and should pass. It fails on a revert.
