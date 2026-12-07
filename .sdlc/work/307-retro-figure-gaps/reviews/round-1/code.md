VERDICT: PASS

- DECISION: [default] Should a spec written with `/sdlc:spec` and then built by the factory get drift from its `spec_hash:`? Assuming no for this change: it ships as the Design says, and the gap stays an open item in `notes.md`.
  - OPTION: as built — it follows the Design ("only when `spec_counts()` returns None, so a factory run is untouched"). A hand spec built by the factory has a `decision.md`, so its marked hash is never read.
  - OPTION: fall back whenever `spec_counts()` has no writer — in `closing._spec_trailer()` and `retro.spec_view()`, merge `hand_spec_counts()`'s `draft` into the counts. This is a small edit that meets the intent's "a hand-written spec gets the same drift figure", and keeps the run's escalation and restart fields. It departs from the Design's sentence and needs one more test.
  - WHY: the spec disagrees with itself. R8 opens with "no spec-writer draft … and a `spec_hash:` line", which covers this case. Its parenthetical and the Design narrow that to `spec_counts()` returning None, and the builder followed the narrower rule. If you choose the second option, the `hand` sentences in `docs/REFERENCE.md` and `metrics.py` become true as written; today they overstate what a factory-built hand spec gets.

## Notes

- NIT: [correctness] scripts/factory_records.py:996: `_autopilot_calls()` compares answers as exact text. A person's `→ decided:` that keeps autopilot's answer but adds ` @ <version>`, or reads `CONFIRMED` where autopilot wrote `KEPT_ANSWER`, counts as `overturned`. Drop a trailing version and treat the two confirmation phrases as one answer. {robustness S low}
- NIT: scripts/sdlc.py:2547: `cmd_mark_spec()` repeats `cmd_upgrade()`'s checks (base branch, this checkout's change, `intent.md` present) almost line for line, and `_stamp()`'s frontmatter-bounds code. A shared helper for the "this checkout's change" checks would keep the two from drifting apart. {refactor S low}

**Done well**
- `hand_spec_counts()` leaves drift out when the approved blob is gone rather than writing 0, and checks that `spec_hash:` is an object id before handing it to git.
- The key scan keeps the old mention-based reach as the full set and only adds a label, so no key can newly look unused.
- Fixed bugs are matched by id only, with a test that retires the bug's title into history to show a quoted title still doesn't match.

**Checked**
- I read the gate record `build/round-1.gate.md`: PASS on `./check.sh`, tree unchanged. The lines I read don't include a test count.
- I ran no tests.
- I ran one read-only call of `_code_read_kinds()` over the repo's scripts. It labels 18 keys `every run`, matching the builder's report, and `git status` was the same afterwards.
