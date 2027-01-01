VERDICT: PASS

## Notes

There is no `checks.md` in this change's folder, so there are no acceptance checks to read. The spec names no command for a person to run, so I ran the closest paths: the change's redaction tests and a direct probe of the cleaning code. I did not run the gate; its record is `build/round-2.gate.md`, `GATE: PASS`, `Scope: round`.

The four changes kept last round are now fixed:
- **Writer and checker clean in different orders.** The gate, the hand gate and the red attempt now clean through one function, `cleaned_block()`. The checker's `cleaned_record()` uses the same function on each 4-space block. My probe used a redact pattern matching the placeholder `home` and an anchored `^FAILED`. Cleaning once and cleaning the block again gave the same text, so the script's own record is not flagged.
- **Acceptance output cut before cleaning.** `cmd_accept` (`scripts/sdlc.py:5053`) now runs `redacted()` on the whole output and only then keeps the last 40 lines.
- **First PEM shape too broad.** It is now `\A(?:[ \t]*[A-Za-z0-9+/=]+[ \t]*\n)+…END`, so only base64-only lines before an END line are hidden. `a FAILED\nb\n-----END PRIVATE KEY-----` keeps `a FAILED` and `b`. A text that starts with base64 lines and then the END line is still hidden whole.
- **Red attempt not cleaned.** `_pr_red_attempt` (`plugins/factory/scripts/landing.py:4663`) now passes its lines through `cleaned_block()` with `evidence_redact(tree)`. `tests/test_record_redaction.py` lists it as a writer.

One thing I noticed that stops nothing: a redact pattern that matches a placeholder turns `<home>` into `<<redacted>>`. It stays stable when cleaned again, so the record is not refused.

## Evidence

- I ran `uv run --group dev pytest tests/test_record_redaction.py -q -n 2` with `SDLC_CPUS=2`. All 14 tests passed.
- I loaded `scripts/run_records.py` and ran `redacted()` and `cleaned_block()` on sample text with the host shapes `(?i)\bhome\b` and `^FAILED`. The text held a placeholder line `<home>` and a PEM END line inside an assert. The first output was `<redacted> x / at <<redacted>>/foo / assert out.endswith('<redacted>')`. `cleaned_block()` on that output returned it unchanged, so it is stable.
- The two PEM probes gave the results described above.
- I read the three writers (`factory.py:8846`, `sdlc.py:6772-6779`, `landing.py:4663`) and the checker (`factory.py:7478`). All use the same clean-then-block order.
