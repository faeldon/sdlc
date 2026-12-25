VERDICT: PASS

I read the diff and the docs. They agree with what `slot_free()` and `cmd_command_run()` now do.

## Notes
- NIT: docs/REFERENCE.md:~3153: the edited "but a slot-free read and a UI review's screenshots" sentence is hard to parse. Adding a comma or a parenthesis would help. {docs S low}
- NIT: plugins/factory/README.md:~525: the new audit sentence is long and sits mid-paragraph. {docs S low}
- Done well:
  - The `Close`-commit caveat in REFERENCE.md says why a drop in `runs` is not agents running fewer commands.
  - The slot-free rule is stated in full once, in the README's *Per-command slots*. MACHINE.md, FEATURES.md and REFERENCE.md point to it or summarise it.
  - The README's `child_env` note now says a slot-free read keeps the session's `SDLC_CPUS` and gets no `SDLC_MACHINE_HELD`. That matches `_run_unheld()`.
- Docs I read: AGENTS.md (searched), README.md and CONTRIBUTING.md (grepped for per-command slots, no change needed), the diffs of REFERENCE.md, FEATURES.md, MACHINE.md and the factory README, and `slot_free()` and `_run_unheld()` in `factory.py`.
- I did not run any command.
