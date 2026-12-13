VERDICT: PASS

The `land-check` path does what the spec says on the rebased build, in a scratch host with two changes at `stage: test`. I found no new failures.

## Notes

**What the scratch runs showed:**
- **Unset:** no probe signal and no probe clause in the question.
- **Refusal:** the host's reason is quoted, `Host's probe:` appears under the change, and the question gains its clause. The batch order is unchanged, nothing is excluded and the checkouts are untouched.
- **Unread answers:** `exit 3`, a wrong last line, no `{checkout}` and a 60 s timeout each gave a "didn't read" signal.
- **`probe = 3`:** it warned and ran nothing.
- **`land 001 --by auto`:** refused, quoting the probe's words.
- **A change trying to answer for itself:** editing `probe.sh`, or naming its own branch as `[git] base`, still got the base branch's answer.
- **Clean-up:** the count of `sdlc-cases-*` folders was 0 before and after.

The fixture changes already carry an `unreviewed` signal, so `clear` was false even with the key unset. These runs don't show a probe signal turning `clear` false by itself.

**Checks:** the change has no `checks.md`, so there is none to judge.

**Gate:** I didn't run it or the whole suite. `.sdlc/work/365-land-probe/build/land-1.gate.md` records `./check.sh` as PASS on the landing build. I ran only the probe tests in `tests/test_land.py` and `tests/test_autopilot.py` (41 passed).

**Not run:**
- The `/sdlc-factory:land` dialog, which needs a person.
- The spec's manual check of a landing in this repo with no probe set.
- The autopilot hold end to end. It rests on the named tests in `tests/test_autopilot.py`.

The `_base_factory()` base-branch fault and the README's incomplete signal list are already filed as pre-existing, so I haven't raised them again.

## Evidence

$ sh /tmp/probe365land.aVwFpQ/e2e.sh <path-to-clone>/.claude/worktrees/365-land-probe
$ sh /tmp/probe365land.aVwFpQ/base.sh <path-to-clone>/.claude/worktrees/365-land-probe
$ cd <path-to-clone>/.claude/worktrees/365-land-probe && uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_autopilot.py -k probe
