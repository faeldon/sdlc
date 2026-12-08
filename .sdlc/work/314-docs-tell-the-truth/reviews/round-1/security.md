VERDICT: PASS

## Notes

This change is text only. Nine files change: docstrings, docs, a config comment, the `checks.md` template note and the builder's quote of it, and the `templates` hash in `.sdlc/setup.json`. No code path, permission rule, `allowed-tools` line, config value or dependency changes. I found nothing exploitable.

**Trust boundaries and STRIDE.** The diff adds no new way for untrusted data to enter. What matters for security is whether the docs are right about which host commands the factory runs unasked. That list is what a person or agent reads to decide what to approve. Before this change the docs left commands out, which hid how far host commands reach. This change makes the list complete:
- `landing.py`'s docstring, the factory README and REFERENCE.md now name `open-seed`'s `worktree_setup` (`_run_setup()`, factory.py:9681).
- They also name `shots`' `[ui] serve` and `[ui] shoot` (`shots()`, factory.py:10072).

I checked the new `SDLC_CPUS` claim against the code. `child_env()` (factory.py:5511–5522) sets `SDLC_CPUS` only when given `jobs`. Without it, the variable is passed on as this process has it. That matches "see `SDLC_CPUS` only as the factory's own environment has it".

**Destructive operations.** None are added. The edit to `templates/checks.md` is under `[review] irreversible`. It is note text that a host gets only when it sets up fresh or refreshes the template, and it carries no security risk. The landing still needs its `How to recover:` line, but that is for the contract pass, not this one.

**Secrets.** There are none in the diff or the change folder. The `setup.json` hash changes only for `checks.md`, which matches the template edit.

**Gate.** The round-1 record (`build/round-1.gate.md`) is green. I did not run the gate myself.

- PREEXISTING: plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls itself "the one place this script runs a host's command", the same claim this change corrects in `landing.py`'s docstring, the README and REFERENCE.md. `_run_setup()` and `shots()` also run host commands.
- NIT: plugins/factory/scripts/factory.py:5528: reword `_run_check()`'s docstring the way `landing.py`'s now reads ("the one function that runs a host's check and build"), so all the host-command lists agree {docs S med}

**What is done well.** Each fix points to the function that holds the rule (`_run_setup()`, `shots()`, `evidence_problems()`) and doesn't restate it. The list of state files `verdicts` reads in AGENTS.md now matches what `evidence_problems()` reads (`runs/unrecorded`).

**What I checked.** I read the intent, the full diff, `git status` and the gate record. I also grepped `factory.py` for `SDLC_CPUS`, `child_env`, `_run_check`, `_run_setup` and `shots`.
