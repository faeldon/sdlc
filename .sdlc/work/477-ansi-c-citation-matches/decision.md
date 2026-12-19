DECISION: READY

**Why:** Every outcome in the intent has code and tests, and the round-1 gate is green. All three reviewers returned PASS. The code reviewer found only nits. The behaviour reviewer ran `_command_key()` on pairs and got the expected results: the escape and the character key alike, `\u00a0` and `\u00a1` stay different, and an unclosed quote keys as before. D1 and D2 are the same question, whether a quoted NBSP is part of its word. The intent's Outcome 2 and its constraint "No command a session never ran passes" both answer it.

**Open items:**
- None. Code reviewer (nits only): the tests are in `tests/test_evidence_record.py` where the intent named `tests/test_evidence.py`, and the new cases are hand-built. The builder explained the file choice: `tests/test_evidence.py` tests a different module.

**Decisions to confirm:**
- SETTLED: D1: The intent's Outcome 2 says a non-ASCII space inside quotes is part of its word, and its Constraints say no command the session never ran may pass. The build follows both, as `plan.md` and `reviews/round-1/code.md` confirm. The `'a<NBSP>b'` versus `'a b'` case was an accidental match, which the intent's Constraints rule out.
- SETTLED: D2: This is D1 raised again by the code reviewer, who raised nothing new. The same intent text settles it, and the reviewer reviewed against the "part of its word" default, which the build follows.

**What the person should see at the landing:**
- SHOWN: `tests/test_evidence_record.py` holds the new tests, not `tests/test_evidence.py` as the intent says — that file tests a different module, so this is a wording mismatch only.
- SHOWN: Citations that hold a `$'…'` word or a quoted non-ASCII space get a different citations digest (`Replaced:`). Any other command keys exactly as before.
- SHOWN: A command that held a quoted NBSP and was cited with a plain space matched before and is now refused. This is the intended reading of Outcome 2, and it departs from Outcome 3's "every citation that passes today still passes" for that one case.

**For the person at ship:** Look first at `plugins/factory/scripts/evidence.py`: `_command_key()`, the ANSI-C decoder, `_part_run` and `_shown()`. The change touches no published interface.

- IMPACT: patch — the factory's evidence check now accepts a citation that matches the recorded call and no longer refuses a valid one. Nothing new for anyone to do or call.

**Undone items:**
- UNDONE: `_split()` and `_still_open()` read a `$'…'` word as a `'…'` one, so a `\'` inside it (`$'it\'s'`) closes their quote early: a call holding one may be split at the wrong place, or kept whole as an open quote, and a citation of it read on past its line. The key (477) reads it right; the splitting doesn't. → seed: Read `$'…'` words by ANSI-C rules in `_split()` and `_still_open()`
- UNDONE: A `$'\u2028'`, `$'\x85'` or `$'\x1c'` the harness decoded holds a character `str.splitlines()` breaks a line at, so the record writes the call over two lines and reads it back with a newline there. Rare; a citation of it would not match. → seed: Keep a recorded call on one line when it holds a `splitlines()` break character
