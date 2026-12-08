VERDICT: PASS

## Notes

- NIT: plugins/factory/agents/reviewer-behaviour.md:111: "A run the harness refused before it started is no run: run that command again" reads as if every refusal needs a rerun, but the check falls back to an earlier run that started, as builder.md says {docs S low}
- NIT: plugins/factory/agents/reviewer-behaviour.md:112: the edited line runs well past the file's wrap width {docs S low}

Done well:
- The factory README's *Shown, not said* names both new rules, a refused run and a `cd` home after a trip elsewhere, and points to `evidence.py`'s docstring instead of repeating them.
- That docstring now describes the refused-run and home-call behaviour the code in the diff implements.
- The builder's prompt no longer lists "refused" as a cause of "no exit", which would have been false after this change.

Still true after the diff:
- `AGENTS.md`'s evidence paragraph defers to the docstring.
- `docs/REFERENCE.md`'s list of mend causes (around line 1558) ends with "and the rest", so the new `refused` cause doesn't make it false.
- `README.md` and `docs/CONTRIBUTING.md` say nothing about these rules.

What I read:
- The change's `intent.md`, `spec.md` and `plan.md`, partly through truncated output. I found no `decisions.md`.
- `git status` and the full `git diff`.
- The four named docs, searched by grep, with the relevant passages of `docs/REFERENCE.md` and `plugins/factory/README.md` read directly. I did not read the four docs end to end.
- A search for `CLAUDE.md` and `AGENTS.md` under `plugins`, `scripts` and `tests`, which found none.
