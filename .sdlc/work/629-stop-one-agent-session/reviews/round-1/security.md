VERDICT: PASS

## Notes

No Critical or High findings. The new trust boundary is the one between `factory.py stop` and a running `factory.py agent`, which communicate through files in the git common dir. Under STRIDE:

- **Spoofing a stop.** Only someone running as the same user can write the request file, and the change's own text says the marker guard is no stronger than that. A forged stop fails safe. The agent ends its session and records a stop that only the person's rerun can clear. Nothing gets past review this way.
- **Tampering with the record.** `runs/stopped-by-person.md` and its `RERUN:` line are vouched in the ledger before they are written. If the ledger doesn't vouch for the record, it still reads as a stop. The stop is also enforced by the script, not only by the prompt. `_task_prompt()` refuses `build`, `review`, `rework`, `fix`, `arbitrate`, `approve` and `direct` unless `verdicts` names that step. `mend` and `reask` are held by their own check on the way out, so `agent` can't run the stopped step again before `rerun` spends the record.
- **Elevation through pids.** `stop` reads no pid and signals nothing. A session counts as live only while `_ticket_alive()` holds the same-token busy lock. Each request is tied to a per-run uuid token, so a request left behind can never reach a later session. The names `_token_of()` parses come from a glob of one directory and can't hold `/`, so the lock paths built from them stay in the slot dir.
- **Denial of service.** `stop` refuses gates, checks, landing and patch sessions, and other changes. Stale session records and requests are swept by lock liveness (R14).

Medium and Low findings, with fixes:

- **Medium (availability): `plugins/factory/scripts/factory.py`, `_session()` and `_end_child()`.** After `proc.kill()` on the timeout path, and after `kill()` or `terminate()` on a stop, the code calls `proc.communicate()` with no timeout. If anything the session started still holds claude's stdout or stderr pipe, that call blocks forever. The three-hour backstop would then hang instead of ending the step, and the busy lock would stay held. The old `subprocess.run` timeout path on POSIX did only `kill()` followed by `wait()`. Most likely Claude Code's tool processes get their own pipes, so this is unlikely in practice. Fix: give the read after the kill a short timeout, and on expiry close `proc.stdout` and `proc.stderr`, call `wait()`, and keep what was read.
- **Low: `factory.py`, `person_stop()` and `cmd_rerun()` write with `path.write_text`, which follows a symlink.** If a session (the builder has Write and Bash) planted `runs/stopped-by-person.md` as a symlink, the person's later stop would overwrite the target with fixed text. The other `runs/` records are written the same way, so this is the existing pattern, not something this change introduced. The hardening, best done for every record at once: refuse when `path.is_symlink()`, or write through `_write_atomic()`, whose `os.replace` replaces the link rather than writing through it.
- **Info: `rerun *` is granted in the build skill's `allowed-tools`.** That means only the build question's yes stops the supervisor from spending a stop; the harness won't prompt. This matches `fable *`. The cost is bounded because `agent` then runs only the step that `verdicts` names, and the stop itself has no grant (`test_no_skill_grants_the_stop`).
- **Info: `decided` is not in `TASK_STEP`.** So `agent --task decided` isn't gated by a person's unspent stop. Every existing stop (`edited.md` and the others) has the same gap. The supervisor runs `decided` only on the person's answer. I'm not raising it against this change.

- NIT: plugins/factory/scripts/factory.py:_stopped_figures: `event.get("type")` is evaluated even when `event` is valid JSON but not a dict (for example a bare number on stdout), so a stray line raises `AttributeError` after the stop. The stop's cost row and record would then be lost. Test `isinstance(event, dict)` first {robustness S med}

What's done well: the request file avoids reading any pid, so a reused pid can never be hit and Windows behaves the same as POSIX. `signal` is imported only inside the function that uses it. The `Popen` call names the encoding and uses no shell. The `except BaseException` path kills the child before re-raising. The lock file still holds the pid alone, as 468 R3 and `_factory_roots()` read it. A stop records its cost row whether or not the session reached a `result` event. `rerun` refuses in an agent's session and as autopilot's child.

What I checked and ran:
- I read the intent, spec, `decisions.md`, the whole diff of `factory.py`, `run_state.py`, `run_records.py`, `autopilot.py`, the build skill's `SKILL.md`, `rerun.md` and `words.md`, and `test_skills.py`.
- I read `_ticket_alive()`, `_agent_refusal()`, `_write_atomic()`, `_vouch()`, `_task_prompt()`'s step check and `TASK_STEP`.
- The round's gate record, `build/round-1.gate.md`, is a PASS with `Scope: round`.
- I ran `pytest tests/test_factory_stop.py` with `-n 1`, my CPU share: 17 passed.
