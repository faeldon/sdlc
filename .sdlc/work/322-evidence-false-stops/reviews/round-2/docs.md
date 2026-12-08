VERDICT: PASS

## Notes

- NIT: plugins/factory/agents/reviewer-behaviour.md:111: "A run the harness refused before it started is no run: run that command again" reads as if every refusal needs a rerun, but the check falls back to an earlier run that started, as builder.md says {docs S low}
- NIT: plugins/factory/agents/reviewer-behaviour.md:112: the edited line runs well past the file's wrap width {docs S low}
- NIT: plugins/factory/scripts/evidence.py:26: "A `$ ` line no call ran but a call printed is copied output, not a citation" doesn't mention the exception the rework added: a command whose only runs were refused is still a problem even when a call printed its line. The *Refused runs* paragraph's "still a problem" covers it only indirectly {docs S low}

**Rework:** it makes none of the four named docs false. It changed only the order of the refusal check and the copied-output skip, plus tests. All four changes kept from round 1 are in the rework:
- The refusal check now runs before the copied-output skip, with a test case where another call prints the cited line.
- Tests now cover a move back home.
- Tests now cover refused calls being left out of the home walk.
- Tests now cover a `cd`-home citation whose only run was refused.

**Done well:** the factory README names the two new rules and points to `evidence.py`'s docstring instead of repeating them.

**What I read:**
- `git status` and the diff outside `tests/`, plus the diff of `tests/test_evidence_record.py`.
- My round 1 review and `verified.md`.
- The `evidence.py` docstring and the closing section of `reviewer-behaviour.md`.
- The first line of the round 2 gate record, which is `GATE: PASS`.
- A grep of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for terms about the rework. I did not reread them end to end.

There is no `decisions.md`, and I ran no tests.
