VERDICT: PASS

## Notes

Both changes kept from round 1 were made.

- **Nested definitions (R16):** `_exits()` now returns False when the statement is itself a definition. `KINDS_SCANNED` has a `def early(): return 1` followed by `s["after_def"]`, ahead of any real exit, and expects `every run`.
- **Hand spec wording:** the sentence in `docs/REFERENCE.md` is the wording asked for, with the `mark-spec` sentences kept after it. The docstring in `scripts/metrics.py` says the same.

I found nothing the rework broke. D1 in `decisions.md` is still an open default, and I add no new decision.

Both round 1 nits are still true:

- NIT: [correctness] scripts/factory_records.py:996: `_autopilot_calls()` compares answers as exact text. A person's `→ decided:` that keeps autopilot's answer but adds ` @ <version>`, or reads `CONFIRMED` where autopilot wrote `KEPT_ANSWER`, counts as `overturned`. Drop a trailing version and treat the two confirmation phrases as one answer. {robustness S low}
- NIT: scripts/sdlc.py:2547: `cmd_mark_spec()` repeats `cmd_upgrade()`'s checks (base branch, this checkout's change, `intent.md` present) almost line for line, and `_stamp()`'s frontmatter-bounds code. A shared helper for the "this checkout's change" checks would keep the two from drifting apart. {refactor S low}

**Done well:** the new fixture case puts the nested `def` before every later unconditional read, so a regression in `_exits()` would mislabel many keys and fail the test clearly.

**What I ran:** three named tests in `tests/test_surface.py`, all passing: `test_the_scan_tells_every_run_reads_from_branch_reads`, `test_surface_keys_say_when_they_are_read` and `test_the_scan_follows_what_a_command_reads_by_name`. The gate record for round 2 shows `./check.sh` passing; its last 80 lines don't include a test count.
