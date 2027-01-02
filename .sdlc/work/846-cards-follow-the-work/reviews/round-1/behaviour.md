VERDICT: PASS

## Notes

I read `checks.md` and ran none of it.

- **The docs name the fixed landing and gone seeds.** I expect it to pass. I read each phrase in the files and found all of them.
  - `docs/REFERENCE.md` has "built and checked, waiting for its landing" at line 2043.
  - Its "lasts only until a patch round opened after it" runs across lines 2065–2066.
  - "A landing in flight is under Landing whatever its patch rounds say" is at line 2060.
  - The `` `Fixed in patch round 1 · land it` `` and `` `<id> left the register`, `<id> taken by <change>` `` phrases are there, wrapped across lines, which the check's whitespace match allows.
  - "nothing committed" no longer appears in `REFERENCE.md`. My `grep -n` for it over both files found nothing in `REFERENCE.md`. The only "nothing committed" hit it could have shown would be line 2043, which now reads "built and checked…". That is a read of the grep output, not a separate count.
  - `skills/status/SKILL.md` lines 66–67 hold the "A put-back change with a patch round running is under Building unless its landing is under way" sentence.
  - `plugins/factory/README.md` line 1636 holds `PATCH-ROUNDS: <k>`.
- **The seed card names its gone seeds.** I expect it to pass. `scripts/board.html` has line 1211, `line.textContent = g.by ? \`${g.id} taken by ${g.by}\` : \`${g.id} left the register\`;`. Line 1224 has `(d.gone || []).map(goneLine)`.

I didn't run the spec's optional scratch-repo walk-through, which is for the person. The tests below cover the same states.

## Evidence

- **Gate record:** `build/round-1.gate.md` shows `GATE: PASS`, attempt 1, `./check.sh --round --remote`, exit 0. I did not run the gate or the whole suite.
- **End-to-end path:** the spec's path is a stopped landing fixed by a patch round, then retiring a seed with a draft. The change's own tests exercise it, so I ran the named ones.
  - `tests/test_status.py -k "fix_after_a_stop or put_back_change_fixed or landing_in_flight"` passed, 3 of 3.
    - These build every cell of R6's table in a scratch repo.
    - They run `status` over it and compare each change's section and needs with what the board column rule gives.
    - A put-back change with a round done prints under Ready with `/sdlc-factory:land NNN`.
    - One with its round running prints under Building with "the factory is patching it, in patch round 1".
    - A landing in flight stays under Landing.
  - `tests/test_factory_seed.py` and `tests/test_patch_lifecycle.py` passed, 159 tests. They cover the draft and seed rules and the patch-round lifecycle cells.
  - `tests/test_board.py -k "gone or draft or stop or patch or fix"` passed, 148 tests with 33 skipped. The skips are the browser cases.
- **Diff:** the changes sit in the files the intent lists (`sdlc.py`, `board.py`, `board.html`, `run_records.py`, `factory.py`, `landing.py`, docs and tests). I saw no other change.
- **Worktree:** `git status` afterwards shows only the build's own modifications, so my runs left the tree as they found it.
