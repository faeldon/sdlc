VERDICT: PASS

## Notes

No doc the prompt names is made false by this diff, and nothing new needs a line in one. The new rule, that a call the stream marks as never executed is no run (with the hook refusal excepted), is stated in `evidence.py`'s *Refused runs* paragraph and in the docstrings of `session_calls()`, `_refused()` and `_not_executed()`. `plugins/factory/README.md:592-594` already names "a run the harness refused before it started" and points to that docstring.

Done well: the module docstring's *Refused runs* paragraph changed with the code. It names both markers and the hook exception, so the README's pointer still leads to the whole rule.

What I read:
- the change's `intent.md` and `plan.md` (Tier 1, so there is no `spec.md`, and there is no `decisions.md`)
- `git status`, `git diff --stat`, and the diff of `evidence.py`, `tests/test_modules.py` and `tests/test_unrun.py` (of the other two changed files, the fixture and `test_evidence_record.py`, I saw only the stat)
- `plugins/factory/README.md:580-604`
- greps of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README for the changed behaviour, and a grep of `docs/`, the factory's agents and skills for the fixture name, `REFUSED_BEFORE` and `classifier` (its first try exited 75 for lack of slots, and the retry ran)
