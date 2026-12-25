DECISION: READY

## Why
All 15 requirements map to tests or `checks.md` sections that would fail without the change. The round-1 reviews (code, test, security, behaviour, docs) are all `VERDICT: PASS`, with no Critical, High or Required findings, and no reviewer and the builder disagree. The four steps the builder left to a person all spend the real mirror's runner minutes, so no test the repo could run stands in for them. The spec lists them under *Verification* as the person's.

## Open items
- None. The reviewers raised only nits, and `notes.md` doesn't exist, so nothing was carried forward.
  - code: the `REMOTE_PAIRS.get(...)` key at `factory.py:7107` folds two conditions together, and the `pipeline_counts` docstring has an orphan line.
  - test: three `bisect_remote` tests sit in `test_factory_gate.py`, where the spec says `test_train.py`.
  - security: `conftest._failed_ids()` prefers `SDLC_FAILED_IDS` over the red record whenever it is set.
  - docs: the older `round_remote` paragraph in `REFERENCE.md` could point to the new one.

## Decisions to confirm
- D1 is a `finding` line, not a decision. It is shown below and asks nothing of the build.
- No open defaults.

## What the person should see at the landing
- SHOWN: D1: change 571 edits the same files (`factory.py`, `test_factory_gate.py`), so whichever lands second may need conflicts resolved. That change also edits `take_check()`, and a `round_remote` attempt it writes would lack the `Remote:` line.
- SHOWN: three `bisect_remote` tests sit in `tests/test_factory_gate.py`, not `tests/test_train.py` as R3 and R5 say. They still cover the requirements.
- SHOWN: the reviewers read the `checks.md` sections and the gate record, and ran the named test subsets (100, 84 and 52 passed). They did not run a live remote gate.
- SHOWN: nothing in the repo yet says how long the full suite takes on the mirror's four runners, and the 15-minute `BUDGET` has not been timed. Step 1 below decides whether the shards or `BUDGET` need a follow-up.
- SHOWN: the `check.sh` and `tests/remote_gate.py` edits are on the `[review] sensitive` list. The security review covered them: the failed ids go only to the private mirror, as `Failed:` lines in the scratch commit's message, and `shard_command()` strips the caller's `SDLC_CHANGED` and `SDLC_FAILED_IDS`.

## PERSON
- Run `./check.sh --remote` once against the real mirror with `gate.mirror` set. Note the time. This is the maintainer's step.
- Run `SDLC_RED_GATE=<absolute path to a red record> SDLC_RED_ATTEMPT=<n> ./check.sh --failed --remote` once. The record must name failed ids. This is the maintainer's step.
- After this lands, check that the first factory landing's `build/land-<n>.gate.md` says `Remote: land_remote` and `gate=full`, and that the pool shows one `remote-gate` hold of weight 1 at level `land`. This is the maintainer's step.
- At the next red train tip, check that its prefixes record `Scope: bisect` and `Remote: bisect_remote`. This is the maintainer's step.

## For the person at ship
- Look first at `plugins/factory/scripts/factory.py`'s `_gate_step()`, the `REMOTE_PAIRS` choice and the fallback `why`, then `check.sh`, then `tests/remote_gate.py`.
- Published interfaces: the two new `[commands]` keys, `land_remote` and `bisect_remote`, and the new `Remote:` gate-record line. The person approved the bisect key at R1 in `decisions.md` (`revise`), and the approved spec's *Contracts touched* names the rest.
- `gate.yml` is unchanged, as R13 requires.

- IMPACT: minor — a host can now set `land_remote` and `bisect_remote` to run a landing gate and a bisect off its machine. With them unset, nothing anyone receives changes.
