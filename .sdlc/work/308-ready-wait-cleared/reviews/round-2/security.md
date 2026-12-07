VERDICT: PASS

## Notes

**Trust boundaries in the reworked paths.** The boundary that matters is still `precheck`. It runs commands an agent wrote in `checks.md` before the person has seen them. The rework touched its record and its metrics, and left its gate alone.

- **Tampering / elevation of privilege (`landing.py`, `cmd_precheck()`).** The gate is unchanged, and the new tests now exercise it:
  - The loop calls `read_only_command()` on every check and stops at the first one off the list.
  - `tests/test_land.py:2013` puts a read-only check first and `touch <marker>` second, so a `checks[:1]` regression would now fail.
  - When the checks can't be read, the attempt is held and nothing runs (`held = unread`).
  - The earlier refusals are unchanged: stage `build`, a decision in, `checks.md` present, and a vouched record.
  - `accept` is still never pre-approved.
  - Whether the read-only list is enough on its own is D1, still open. I'm not raising it again.
- **Spoofing (the `By: precheck` marker, `factory_records.landing_accepts()`).**
  - Can a landing attempt's own output forge the marker and hide a real stop? I checked:
    - Check output is written indented by four spaces.
    - Problem lines are written as `- problem: …` and held lines as `- held: …`.
    - `landing_accepts()` matches only a whole line equal to `By: precheck`.
  - So nothing a check prints can produce the marker.
  - Anyone who can write the change's folder could add the line by hand, but that would only skew a retrospective figure. Nothing reads the marker as a verdict or uses it to grant anything.
- **Information disclosure.** Unchanged since round 1, and still Medium. A read-only check such as `cat .env` would have the last `GATE_TAIL` lines of its output recorded in `build/land-accept.md` before the person's yes. That file stays uncommitted in the worktree until the landing, whose question shows every command. D3 keeps the "acceptance checks to run" signal, so a batch with checks never approves itself.
- **Denial of service / integrity (train log, `ready-waits.jsonl`, cumulative rounding).**
  - `_log_train()` ignores write errors.
  - `write_train(None)` tolerates a state file it can't read.
  - `train_spans()` and `ready_waits()` skip rows that are malformed or out of order, and the split is computed inside close's `try`.
  - The new cumulative rounding in `metrics.py` writes only numbers into trailers. `wait_rest` is clamped at zero.

**Kept changes from round 1.** I checked each kept change against the rework. All look done, so none is raised again:
- **The precheck marker.** `PRECHECK_BY` is written through `_write_accept()` and left out by `landing_accepts()`. REFERENCE.md and the README are updated.
- **Cumulative rounding.** Done in `metrics.py` as asked.
- **The tests asked for.** The multi-check held test is at `test_land.py:2013`. There is a test that unreadable checks are held. The Step 3 `not \`passed\`` assertion is at `test_land.py:2106`.
- **README wording.** Lines 142 and 173 now say a check already passed isn't run again after the yes.

**What I checked and ran.**
- Read the rework diffs of `landing.py`, `factory.py`, `factory_records.py` and `metrics.py`, plus `decisions.md` and my round-1 review.
- Read `build/round-2.gate.md`: a PASS of `./check.sh`. I ran no tests.

**Done well.**
- The held attempt and the run attempt share one writer (`_write_accept()`), which vouches before it writes, so the marker can't skip vouching.
- `landing_accepts()` counts by line, not by substring, so a check's output can't hide a real stop.
