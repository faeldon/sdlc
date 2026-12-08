VERDICT: PASS

## Notes

- NIT: AGENTS.md:498: "every text-mode `subprocess.run` names `encoding="utf-8"`" is still true, but the scans now cover `subprocess.Popen` too. "every text-mode `subprocess.run` or `Popen`" would tell a script author the whole rule before the gate does. The new test's docstring already says it, so this isn't a CHANGE. {docs S low}

**Done well:** the change is tests only, so no command, flag, key, path or behaviour in the docs changed. Both new tests have docstrings that name their seed and state the rule they pin. The `shell=True` rule at AGENTS.md:499 was already worded for every call, and the scan now covers more of it.

**Read:**
- `intent.md` and `build/round-1.md`. This is Tier 1, so there is no `spec.md` or `plan.md`, and there is no `decisions.md`.
- `git status` and `git diff`.
- The "scripts run on Windows" section of `AGENTS.md`.
- Searches of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the touched topics, plus `plugins/factory/README.md` for the vouched-record and `gate --land` rules. I searched these docs rather than reading them end to end.
