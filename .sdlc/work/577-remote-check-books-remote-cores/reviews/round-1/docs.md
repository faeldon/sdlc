VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:~520: the new `remote` sentence runs on and leaves the following "Bash permission rules…" sentence on the same long line. Starting that sentence on its own line would make it easier to read. {docs S low}
- Done well: the *Per-command slots* and history paragraphs of the factory README now state the `remote` kind accurately. They say its trigger (`check.sh --remote`, or `factory.py check` where the base branch names both `round_check` and `round_remote`). They say it is measured apart from the suite. And they say a fallback takes its own gate hold. The README matches `command_kind()` and `_round_remote()` in the diff, and the `measured_cores()` docstring matches the new behaviour.
- Read: the diff, `intent.md`, and a grep of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the suite measure and `command_kind`. Those four docs say nothing about command kinds, so nothing in them went false. I ran no commands beyond reading and grep.
- Not checked: that the fallback actually takes a gate hold, which the README now states. I took that from the intent, not from the code.
