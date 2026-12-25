DECISION: READY

**Why:** The reviewers found code and a test for each of R1–R12. All four review files are `VERDICT: PASS`, and the round-1 gate is green. The builder broke each requirement's code on purpose and saw its test fail. R11 and R12 are covered by `checks.md` sections, and `sdlc.py accept 575` passes them by the builder's account. The change only decides where the host's own gate runs. Every path still runs it in full, and with too few figures the behaviour is today's.

**Open items**
- Two reviewer nits remain, neither blocking and neither in `notes.md`, which doesn't exist.
  - code: `factory.py:~7194` records a timed-out local run's `seconds` as a local figure. This can only push a step toward the remote, which is today's behaviour.
  - security: `tests/remote_gate.py: check_seconds()` has its subtraction outside the `try`. A malformed `jobs` entry could crash after the verdict was read. GitHub's timestamps are uniform, so this is unlikely.
- docs, low: `docs/REFERENCE.md:790` says `land_remote` and `bisect_remote` "run first" without "when it pays". The paragraph below it states the rule for all three.
- docs, low: some new REFERENCE.md lines are long or oddly wrapped.

**Decisions to confirm:** `decisions.md` doesn't exist, so there is no ledger line, blocking decision or open default.

- SHOWN: `tests/remote_gate.py` is on the `[review] sensitive` list, so this change gets the deep review. The security reviewer found nothing Critical or High. The only outside value, `SDLC-REMOTE-CHECK:`, moves where the gate runs. It is never vouched and never a verdict.
- SHOWN: A gate under 2 s never writes a local figure (`HISTORY_MIN_WALL`), so it stays remote as today. The spec notes this rather than changing it.
- SHOWN: The builder's last check ran with the main checkout's factory, which doesn't write the new history fields yet. The overhead side can be seen live only after this lands. The `SDLC-REMOTE-CHECK: 320.0` line was seen in that run.
- PERSON: Once this lands, the maintainer runs `./check.sh --round --remote` with `gate.mirror` set. Confirm that its `remote-gate` row in `sdlc-factory-machine-history.jsonl` carries `remote: round_remote` and an `overhead` of about 60–90 s. After five such runs, confirm a round's gate record says `Weighed: … so remote`. This spends real runner minutes, and the fixtures in `tests/test_factory_gate.py` and `tests/test_remote_gate.py` already cover the logic. So it stands in for no test the repo could run.

**For the person at ship**
- Look first at `_gate_step()` and `remote_pays()` in `plugins/factory/scripts/factory.py`, then at `cmd_check()`.
- Then look at the `_use_end()` and `_append_history()` changes in `machine_pool.py`, and at `check_seconds()` and `poll()` in `tests/remote_gate.py`.
- The one contract change is that `round_remote`, `land_remote` and `bisect_remote` go from "runs first" to "runs first when it pays". The person approved it in the spec's *Contracts touched* and the intent. No key is added, renamed or dropped.

- IMPACT: patch — A host with a remote key and a step the history shows is short now runs it here, and everything else behaves as before. No key changed, and no one has to do anything differently.

There are no unticked `- [ ]` items in `notes.md`, so there are no `UNDONE` lines.
