VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:437: the new sentence covers which shells the agents list and how calls are read and counted, but not that `start --for build` on Windows warns it can't tell which shell a session will get. The warning explains itself where it appears, so this is optional. {docs S low}

**Unsure, and not filed as a finding:**
- `README.md:42` says Claude Code needs Git Bash on Windows "anyway".
- `docs/REFERENCE.md:125-126` says Claude Code runs the skills' own commands in Git Bash there.
- This change's premise is that some Windows sessions get `PowerShell` and no `Bash`, so either line may be out of date for such a machine. The diff doesn't change what is true about either.
- The spec's Windows verification would settle it: check which shell the interactive session uses for a skill's command, and whether Claude Code runs there without Git for Windows.

**Done well:**
- Both `docs/REFERENCE.md` edits match the code. `TOOL_CALL_RE` reads either prefix, and `_prompt_name()` leads each name with the shell's own tool.
- The factory README now says "shell call" in both places that said "Bash call". It explains the term once, where the evidence rules are described.
- The docstrings in `evidence.py`, `metrics.py` and `retro.py` were updated with the code. `_shell()`'s docstring also says that PowerShell's own writing cmdlets are missed.

**Read:**
- The change's `intent.md`, `spec.md`, `plan.md`, `notes.md` and `build/round-1.md`. There is no `decisions.md`.
- The `git status` output and the diff of `docs/`, `plugins/` and `scripts/`.
- `AGENTS.md`, from the session context.
- `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, by grep for shell, Windows and tool terms and then the matching passages, not end to end.
