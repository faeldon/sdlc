DECISION: ESCALATE

**Why**
Every outcome in `intent.md` is built, and the round-1 reviews are all `VERDICT: PASS`. The round gate was green: exit 0, 443.8 s. `D1` in `decisions.md` is still unticked, though. It is a builder finding that the person hasn't answered. I escalate for that alone, since an unticked line can't carry to the landing unanswered.

**Open items**
- None. No CHANGE is open from any reviewer. The docs reviewer's NIT on the `round-check.sh` header is minor and not blocking.

**Decisions to confirm**
- `D1`: `test_a_sessions_bash_timeouts_make_room_for_the_wait` in `tests/test_machine.py` fails its `host0` and `host2` cases inside a builder session, which sets `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`. A builder's own full `factory.py check` run is therefore red until the test clears both. This change doesn't touch the test, and the gate passed, so the person can answer it as "carry as a nit".
- ESCALATED: D1: it is an unticked ledger line that no agent may tick for the person.

**Other reasons**
- ESCALATED: look: `tests/test_machine.py: test_a_sessions_bash_timeouts_make_room_for_the_wait` — it is D1 above. The person can acknowledge it and answer D1 in `/sdlc-factory:decide`.

**For the person at ship**
- Start with `round-check.sh`. It should be only the header, `set -euo pipefail`, the `cd` and `exec ./check.sh`, at mode 100755.
- Then check the `.sdlc/config.toml` `[review] sensitive` list: it must still hold `check.sh`.
- Then check the new `test_the_gate_itself_is_reviewed_in_depth` in `tests/test_factory_depth.py`.
- No published interface is touched. The plugin's `commands.round_check` key is unchanged.
- This change touches sensitive paths (`round-check.sh`, `.sdlc/config.toml`), so it was reviewed at full depth.

- IMPACT: none — this changes only this repo's own gate and its tests, and nothing a host or release holder receives.

**Undone items**
- UNDONE: Delete `round-check.sh`, in a change built after this one lands, once no base branch names it in `[commands] round_check`. → seed: Delete the round-check.sh stand-in
- UNDONE: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the ambient `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: its `host0` and `host2` cases fail when the suite runs inside a factory builder session, which sets both (420000, 900000). They pass with both unset. The test should `monkeypatch.delenv` both before setting its own. → nit: tests/test_machine.py: Clear BASH_*_TIMEOUT_MS in the bash-timeouts test {tests S med}
- UNDONE: pre-existing: tests/test_machine.py: the same test. It is not touched by this change. → dropped: it duplicates the previous item, which is filed as a nit.
