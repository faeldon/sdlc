VERDICT: PASS

I found nothing to change. The docs match the diff.

## Notes
- NIT: plugins/factory/README.md:1926: the reflowed "read from the base branch's copy" paragraph has one line longer than its neighbours, so the wrap is ragged. {docs S low}
- Done well:
  - Each doc carries one pointer to `trial.py`'s docstring, not a copy of its rules.
  - `docs/CONTRIBUTING.md` has the new Layout row.
  - `docs/FEATURES.md` has the `trial` entry and the amended `/sdlc-factory:build` entry.
  - The factory README covers the config key, the base-branch-only read and the `runs/trial*` files. It also says plainly that the blindness is what the arbiter is given, not a wall.
  - `agents/arbiter.md` and `prompts/arbitrate.md` agree on the five marks.
  - The `.sdlc/factory.toml` header lists `[trial]` among the sections that differ from the defaults.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md (grep only), docs/FEATURES.md, plugins/factory/README.md (diff and `trial` mentions), the arbiter agent and prompt, and the head of `trial.py`.
- I didn't run `factory.py trial`. The docs' description of its output rests on the diff and the docstrings.
- Not checked: whether `docs/REFERENCE.md` should mention the trial. It is the host-facing contract and `[trial]` is a factory key, so I judged it belongs in the factory README alone.
- Not checked: whether `AGENTS.md`'s factory paragraph should name `trial.py`. It says each module's docstring and the README's *Mechanism* name them, and the README does.
