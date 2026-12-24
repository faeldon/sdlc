DECISION: READY

**Why:** The change patches `_simple_commands()` so it reads a comment as the shell does. `read_only_command()` also reads the text a second time with comments kept as text and refuses anything either reading refuses. The `true # it's` repro and its variants are now refused, naming `rm`. Ordinary trailing comments still pass. Every round-1 review is PASS with no open Critical, High or Medium finding, and the gate record is green. There is no `notes.md`, so nothing is left undone.

**Open items:** none. Two NITs, both `{docs S low}` and both in `landing.py`:
- Code reviewer: a short call-site comment would explain why `read_only_command()` reads the text twice.
- Docs reviewer: the `_simple_commands` docstring and its code agree.

**Decisions to confirm:**
- SETTLED: D1: Refusing a harmless check whose comment text the list refuses today is what the intent's Constraints require ("Nothing the list refuses today may pass after"). `read_only_command()`'s second reading and the tests that pin `true # it's` and `cat README.md # see (this)` build it that way. The security review (round 1) found nothing newly passes.
- D2 is a `finding` line (security round 1), not a blocking decision or a default, so it needs no line from me. It is shown below.

**What the person should see at the landing:**
- SHOWN: D2: change 560's `slot_free()` refuses any word starting with `#` after calling `_simple_commands()`. Once this change lands, the splitter has already dropped comment words, so that refusal never fires. This is safe, because 560 judges what the shell actually runs and `slot_free` grants no permission. 560's spec and this change's constraint disagree, so whichever lands second should either pass `comments=False` or drop the rule.
- SHOWN: a trailing comment holding an apostrophe, such as `grep x # it's`, still waits for a person. This is stricter than the shell and is D1's chosen behaviour.

**For the person at ship:** look first at `_simple_commands()` and `read_only_command()` in `plugins/factory/scripts/landing.py`. The `comments` flag, the second read-through and the `#` start-of-word rule (space, tab, newline, `;`, `|`, `&`) are where the safety rests. `landing.py` is on `[review] sensitive`, but it only sets which checks run unattended and is not a published interface. The tests are in `tests/test_train.py`.

- IMPACT: patch — the list refuses a hidden command behind a comment and still passes ordinary trailing comments. Nobody holding the previous release has to do anything differently.
