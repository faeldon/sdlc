VERDICT: PASS

## Notes

I read `checks.md` and did not run it.
- **"The build skill reports the landing facts" (R17):** I expect it to pass. Both phrases are in `skills/build/SKILL.md` and `skills/build/patch-round.md`, and they match once whitespace is normalised.
- **"The docs name the paired rounds" (R18):** I expect it to pass. I looked for each of the eight phrases it requires. Each is in its file: the factory README (three phrases), `skills/land/steps.md` (two), `AGENTS.md`, the marshal agent file and the marshal prompt. Each matches once whitespace is normalised.

I ran no full suite and no gate. The gate record, `build/round-1.gate.md`, shows PASS for `./check.sh --round --remote`.

## Evidence

The spec names no single shell command for this path. It is internal to the factory's train and handback, so I ran the closest path, the tests that exercise it. I read `build/round-1.gate.md`: PASS, Scope round, exit 0, 624.6s.

I then ran the named tests with a keyword filter across `tests/test_train.py`, `tests/test_patch_round.py` and `tests/test_factory_loop.py`. The filter was `paired or pair or mend or landing_facts or nearly_ready`, with 2 workers (`-n ${SDLC_CPUS:-2}`). All 40 passed in 108.7s. They cover:
- paired rounds and their fallbacks
- the train round's `mend` for an unreadable arbiter reply
- the handback's `landing` facts
- `nearly_ready()`

I then checked each phrase `checks.md` looks for by running grep on the whitespace-normalised files. Every one matched exactly once. The diff touches all the files the intent lists: `train.py`, `patch_round.py`, `factory.py`, the README, the skills and the tests.

I found nothing failing and no unsettled decisions.
