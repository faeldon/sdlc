VERDICT: PASS

The end-to-end `land-check` path does what the spec says in a scratch host with two changes at `stage: test`.

## Notes

**Kept changes, all made:**
- **Behaviour (and security):** a change that names its own branch as `[git] base` no longer picks the tree its probe runs from. In both scratch runs, `main`'s script still answered.
- **The two test gaps:** `test_an_unread_probe_is_a_signal_that_stops_an_auto_landing` and `test_the_probe_runs_the_base_branchs_tip_given_the_fork` are in `tests/test_land.py`, and both ran in the `-k probe` run (40 passed).
- **Docs:** the `AGENTS.md` sentence about which host commands run with no prompt now reads as the kept change asked.

**What the scratch runs showed:**
- **Unset:** no probe signal and no clause in the question.
- **Refusal:** the host's reason is quoted, `Host's probe:` appears under the change, and the clause appears in the question. The batch order is unchanged, nothing is excluded and the checkouts are untouched.
- **Unread answers:** `exit 3`, a wrong last line, no `{checkout}` and a 60 s timeout each gave a "didn't read" signal.
- **`probe = 3`:** it warned and ran nothing.
- **`land 001 --by auto`:** refused, quoting the probe's words.
- **Clean-up:** no `sdlc-cases-*` folder was left behind.

`clear` was already false with the key unset, because the fixture changes carry an `unreviewed` signal. The scratch runs therefore don't show a probe signal turning `clear` false by itself.

**Checks:** the change has no `checks.md`, so there is none to judge.

**Gate:** I didn't run it or the whole suite. The round's record is `.sdlc/work/365-land-probe/build/round-2.gate.md` (`Scope: round`).

**Not run:**
- The `/sdlc-factory:land` dialog, which needs a person.
- The spec's manual check of a landing in this repo with no probe set.
- The autopilot hold end to end. The rework didn't touch `autopilot.py`.

The security review already filed the `_base_factory()` issue as pre-existing, so I haven't filed it again.

## Evidence

$ sh /tmp/probe365b.3GMCEr/e2e.sh <path-to-clone>/.claude/worktrees/365-land-probe
$ sh /tmp/probe365b.3GMCEr/base.sh <path-to-clone>/.claude/worktrees/365-land-probe
$ cd <path-to-clone>/.claude/worktrees/365-land-probe && uv run --group dev pytest -q -n 1 tests/test_land.py -k probe
