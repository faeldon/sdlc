
Resolved from the code:
- **Why one fix:** `factory.py`'s `arg("--fix", …)` has no `action="append"`, `_train_begin` takes one string, and the state holds one top-level `fix` (landing.py lines 2414–2431 and 2573–2590).
- **Whether the train already brings a far-behind change up to date:** it does. Every change is rebased onto the base tip (`resolve --onto`) and gated there, so the missing piece is the person seeing it before the yes, which the `behind` signal gives.
- **Where the resolution is lost:** `_put_back()` resets to `pre` and deletes `runs/land-resolved`, and nothing kept the resolved content, so the next stack ran a fresh resolver.
- **Where the checks rule lives:** the builder's `checks.md` block must equal `templates/checks.md` verbatim (`tests/test_defaults.py:296`), so the rule goes in the template, and `setup.json` must be re-recorded.
- **Nits taken in:** none. The intent groups three ideas (2026-12-07-2, -3, -4) and names no nit, so the spec has no `Nits taken in:` line.

Left for you:
- **The default for `[land] behind`, set here to 20.** Lower catches more stale builds but signals more often, which costs auto-landings. Higher signals less but would have missed a change only about 20 behind. 265 and 273 were about 50 behind.
- **Whether `train --stop` keeps a resolution, as R5 has it.** Keeping it saves a resolver after a stop caused by base moves or a red build. Dropping it limits replay to the gate-fault case the intent names.
- **Whether the `behind` signal should also fire below the bound when the change and the base share a changed path.** That would catch a small, sharp drift, but it adds signals that the existing landing-conflict signal partly covers already.
