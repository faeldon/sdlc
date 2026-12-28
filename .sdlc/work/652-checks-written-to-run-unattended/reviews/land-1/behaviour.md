VERDICT: PASS

## Notes

I read the `checks.md` sections and expect both to pass. I ran neither.

- **The builder is told its checks must pass the read-only list.** I expect exit 0. `builder.md` holds all four phrases the section greps for. They are "only when the read-only list passes every command", "sent back to you in the same round", `unless it names "$SDLC_BASE"` and "say in your report why no such shape". Each wraps across a newline, and `grep -qzE` with `[[:space:]]+` spans the wrap.
- **The docs name the off-list tell and no tr shape.** I expect exit 0.
  - `grep -c 'tr -s' docs/REFERENCE.md` prints 0.
  - `REFERENCE.md` holds `a[[:space:]]+b` and "sent back to its builder in the round".
  - The factory README holds all of these:
    - the `fix` row's "also answers the round's checks off the read-only list";
    - "`snapshot` also records the acceptance checks";
    - `build/round-<N>.off-list.md`;
    - `runs/checks-told`;
    - "most such checks are told to the builder first".
  - The build skill holds "sent its record or the off-list checks".
  - `land-accept.md` shows both sections passing under precheck and under the train.
- **The `land-1.gate.md` failure isn't this change's.** The record is `Scope: bisect` and bisects change 653's gate. It reports the build skill's `SKILL.md` at 31,716 bytes against a 31,700 budget. After this rebase the file is 31,696 bytes, and the budget test passes here. The margin is 4 bytes, so any later edit to that skill will trip it.
- **I found nothing that stops the run.** The off-list record, the `fix` branch, the told lines and the `"$SDLC_BASE"` exclusion match the spec.

## Evidence

I read the spec, the intent, the gate record and the full diff against `e21d3fc…`. I did not rerun the gate.

I ran the spec's named verification tests in the worktree, with `SDLC_CPUS=2`:

| Test selection | Result |
| --- | --- |
| `tests/test_factory_loop.py -k "off_list or checks_told or snapshot"` | 8 passed |
| `tests/test_land.py -k precheck` | 13 passed |
| `tests/test_train.py -k read_only_command`, plus all of `tests/test_acceptance.py` | 115 passed |
| `tests/test_defaults.py -k "checks or template"` | 62 passed |
| `tests/test_skills.py -k budgets` | 2 passed |

`sdlc.py drift` reported nothing.

I traced the end-to-end path by reading the code:

1. `snapshot` calls `record_off_list()`. It asks `sdlc.py checks` and judges each command with `landing.read_only_command()`. It skips `"$SDLC_BASE"` checks and writes a vouched `round-N.off-list.md`. It removes a stale file when nothing is off the list.
2. `loop_state()` reads the record through `_off_list()`, which drops checks already told in the session. It names `fix` after `direct` and before `parked`.
3. `_task_prompt()` sends the `checks` part of `fix.md`. It adds the `main` part only when the gate is red.
4. `cmd_agent()` records the told lines in `runs/checks-told` once the fix's report is filed.

The `read_only_command` refusal table and the precheck-PASS test both pass, so the prescribed shapes reach the unattended path. The spec's last verification item, a paid factory run, is the person's.
