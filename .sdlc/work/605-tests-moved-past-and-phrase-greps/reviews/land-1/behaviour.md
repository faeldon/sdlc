VERDICT: PASS

The change does what the intent says. Round 1's gate record is green, and the new warning behaves correctly when I run it.

## Notes
- There is no `checks.md` in this change's folder, so I have no acceptance checks to read.
- The intent is Tier 1, so there is no spec. I read the Approach and Outcome in `intent.md` instead.
- I did not run the ten reviewed tests, apart from the targeted ones named under Evidence. For them I rely on the gate record, `build/round-1.gate.md`, which says `GATE: PASS`.

## Evidence
- **Gate record.** `build/round-1.gate.md` reads `GATE: PASS`. I did not run the gate again.
- **Targeted tests.** I ran `pytest tests/test_acceptance.py tests/test_factory_spike.py -k "phrase or both_shapes or spike_row"`, and all 20 passed. The cases cover:
  - A phrase grepped in a `.md` file warns, including `!`, `<`, `-e`, `git grep` and `&&` forms.
  - The same grep after `tr -s '[:space:]' ' '` doesn't warn.
  - A one-word grep, a non-`.md` file, a pipe fed from `echo`, and a quote left open don't warn.
  - A check that names `merge-base` and also greps a phrase gets one warning that carries both.
- **End-to-end path.** The path is the heuristic `_greps_a_phrase()`, which `acceptance()` calls to build the warnings that `sdlc.py checks` prints.
  - I loaded the changed `scripts/sdlc.py` and called `_greps_a_phrase()` directly:
    - `grep -qF 'reopen a draft' README.md` returned True.
    - The `tr -s '[:space:]' ' ' < README.md | grep -qF …` form returned False.
    - `grep -q 'a b' f.txt` returned False.
  - This matches the intent: the warning names the fix, never refuses, and sits beside the `merge-base` warning.
  - I built a scratch `checks.md` but did not run `sdlc.py checks` against it, because the command takes a change id and I did not set up a scratch change folder. The wiring in `acceptance()` and the `check_warnings` docstring in `factory.py` is covered by the tests above.
- **Nit.** In `tests/test_factory_spike.py`, the no-path check now runs on `json.dumps(row)`, so `why` is covered along with every other field, and the `/` allowance for `why` is commented. That test passed.
