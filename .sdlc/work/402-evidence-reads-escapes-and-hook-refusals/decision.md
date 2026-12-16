DECISION: READY

**Why:** Both outcomes are built and tested. They are the doubled-backslash fallback and the hook-refusal handling. A captured real hook-refusal stream is the fixture. All three round-1 reviewers returned PASS. The gate is green (`./check.sh`, exit 0). The only findings are minor nits, and no Critical or High finding is open. `decisions.md` doesn't exist, so there are no open defaults or blocking decisions. I read the reviews, `intent.md`, `plan.md` and `notes.md`. I did not read the diff or run anything.

**Open items:**
- Code reviewer, NIT: `evidence.py:1050`, the fallback's condition indexes a tuple (`undone[2:4] != (None, None) or undone[5] is not None`). It should unpack the tuple into names. This is style only.
- Docs reviewer, NIT: the README.md:580 rule list leaves out the two new rules. It is illustrative, and `evidence.py`'s docstring states both rules.
- Docs reviewer, NIT: the `by_cause` examples at REFERENCE.md:1764 don't name `hook-refused`. The list ends with "and the rest", so it isn't false.

**Decisions to confirm:** none.

**For the person at ship:**
- Look first at `plugins/factory/scripts/evidence.py`: `_hook_refused()`, `_undoubled()` and the fallback in `evidence_problems()`.
- Check that `! X` for a refused `X && ls` still fails. That keeps the "nothing an agent didn't run passes" constraint.
- No published interface is touched. `hook-refused` is a new mend cause, added to `factory.py` and to its pinned copy in `factory_records.py`.
- Records written before this change, such as #395's, read the same, and nothing is rewritten.
- `closes: [395]`.

- IMPACT: patch — a change every reviewer passed is no longer stopped for good by how its evidence was quoted. Nothing anyone holding the previous release must do differently, and nothing new to use.

- UNDONE: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the running session's `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS` (a factory agent's session sets both), so its `{}` and `x` cases fail when the suite runs inside such a session; it should `monkeypatch.delenv` both before setting `host`'s. Passes with them unset. → nit: tests/test_machine.py: test_a_sessions_bash_timeouts_make_room_for_the_wait should delenv both timeout vars before setting host's {tests S med}
