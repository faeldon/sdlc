VERDICT: PASS

I found no Critical or Required findings. Every requirement I traced has code, and the new behaviour has tests that would fail without it.

- **Tests:** I ran 50 of the new `tests/test_train.py` tests by name, and all passed. They cover the plan, put-back, stop, order, fault, loop, resolution, cancel, autopilot, older state, no-reply and failure-recording cases. The round gate record `build/round-1.gate.md` is green.
- **Decision D1:** The builder measured a stacked change from the commit it stacked on, not from its merge base, and left out `.sdlc/last-id`. This deviates from the spec's wording, but the builder's reasoning holds. Measured from the merge base, every pair of changes would overlap, so R24's "only this change edits" check could never pass.
- **Decision D2:** The fault call on a red tip takes that failure's one call. So once two or more changes are live, a gate failure never gets a round or loop call, as the builder noted. That follows R8's "one call at most" and its ordering.

## Notes

- NIT: plugins/factory/scripts/train.py:2332: `_fault_refusal` checks each `EVIDENCE:` line with `line not in tail`, a substring test. A very short line such as `error` passes the "word for word" check and also matches the evidence's own-gate-record test. Require the evidence to match a whole output line, or set a minimum length. {robustness S med}
- NIT: scripts/run_records.py:1230: `_unwrapped()` strips trailing `` ` ``, `*` and `_` from `EVIDENCE:` lines, so a quoted line that really ends in one of them won't match. The effect is safe: the fault falls back to the bisect. {robustness S low}
- Done well:
  - The ruling reader accepts the shapes agents write.
  - A reply the ledger doesn't vouch for stops the train.
  - Every call's outcome is written to a vouched checked record.
  - The loop falls back on a missing reply instead of stopping, as R12 asks.
  - Older train states read as having no marshal.
- I ran only the named tests above. I did not run the gate or any `checks.md` section.
