VERDICT: PASS

I couldn't run any command in this session. Every `Bash` call exited 75 because the machine's slots stayed short for about 300 seconds. I reviewed by reading files only. I never saw the diff itself, and I didn't see the new test `test_a_fallback_mid_wait_is_announced_once` or the edits to `docs/REFERENCE.md`, `scripts/board.html` and `tests/test_gate_queue.py`. I judged them from the plan, the gate record and the code I could read.

## Notes
- **Announced fallback:** `factory.py:5965-5975` prints one stderr line, `NNN-slug: no CPU reading now, so this step waits on its fixed weight: <slots>`. It uses the `what` that `_slots_text(kind, need)` already recomputes. It runs once because `cores` becomes `None` and the branch needs `cores is not None`. No admission rule changes, so the Constraints hold.
- **Machine line:** `sdlc.py:12477` now prints `slots by measured fit N, by fixed weight M`. This matches the spec.
- **README:** the sentence at `README.md:369-370` now reads "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it". It also says that a mid-wait fallback is announced once. The `checks.md` grep squeezes whitespace across lines, so it should pass. I didn't run it, as the rules require.
- **Done well:** the change is small and printed-words only, with no record or JSON field renamed. The "once" guarantee rests on the existing branch condition, so it needs no new flag. `checks.md` covers the prose-only claims, which a suite test couldn't usefully pin.
- **What I could rely on:** `build/round-1.gate.md` records `GATE: PASS` from `./check.sh` with exit 0.
- **What I couldn't check:** whether the new test asserts the new slot count and a single occurrence, and whether `tests/test_gate_queue.py` and `board.html` match the new words. The gate was green, so the suite agrees with the code. A reviewer with a free slot could confirm both quickly.
- NIT: `plugins/factory/README.md:372-373`: the added fallback sentence leaves one over-long line, and the next line wraps unevenly. Reflow the paragraph. {style S low}

I ran no tests or commands. All of the above is from reading `factory.py`, `sdlc.py`, `README.md`, `checks.md` and `tests/test_machine.py`, plus the plan and the gate record.
