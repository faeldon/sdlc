VERDICT: PASS

The fix is small and correct. It covers the 2026-12-19 deadlock, and the pinned copy matches.

- **Fix:** under `strict`, `take_plan()` now lets a ticket ahead that is waiting on `cpu` claim nothing. That means neither its slots nor the kept turn. A check inside an agent's session therefore no longer waits behind a gate whose cores that session holds. The change is identical in `factory.py` and in the pinned copy in `scripts/factory_records.py`.
- **Second half of the Approach:** I confirmed the builder's claim. The cores check is already skipped for a check with `held > 0` (`factory.py` ~7301), so the nested check never counts its own session's hold. No code was needed there.
- **Docs:** the `README.md` addition states the exception to the 370 D1 turn.
- **Tests:** 6 selected tests pass when I ran them by name with `-k nested_check`.
  - The two-copy parametrized test covers the nested check taking the turn, a non-nested step still waiting as 370 D1 says, and a gate waiting on slots or memory still claiming.
  - The deadlock rebuild admits the check at slot 0 with zero wait, and the gate starts only after the command's hold ends.
  - A third test pins that the nested check does no cores wait.
- **Gate:** `build/round-1.gate.md` is PASS (scope `round`).

I did not run `checks.md` or the full gate.

## Notes
- DECISION: [default: spec] (D1, the builder's open default) Under `strict`, a waiting-on-cores ticket claims nothing, not just the kept turn. I agree. Skipping only the turn would leave the check 3 slots, so the deadlock would stay.
  - OPTION: claims nothing — clears the incident case
  - OPTION: skip the turn only — the Approach's wording, but the deadlock stays
  - WHY: only the first option makes the rebuilt incident case pass
- DECISION: [default: scope] (D2, the builder's open default) The skip applies to any ticket waiting on cores, not just a fit gate. I agree. It is one rule, and an agent command waiting on cores can't start before the check either.
  - OPTION: any ticket waiting on `cpu` — one rule
  - OPTION: fit gates only — the Outcome's literal wording
  - WHY: what can't start shouldn't hold back the check its session is waiting on
- NIT: plugins/factory/README.md:397: the new sentence runs past the wrapped line width; rewrap the paragraph {style S low}
- The intent's file list names `tests/test_gate_queue.py`, but the tests went into `tests/test_machine.py`. That is fine, because the `take_plan()` tests live there.
- Done well: the incident is rebuilt through the real `machine_slots()` with threads and holds, and the builder reverted the fix to show that test fails as the incident did.
- Commands run: `uv run --group dev pytest -q tests/test_machine.py -k "nested_check"`.
