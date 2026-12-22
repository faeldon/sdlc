VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1124: the board's **Stalled** definition still says only "at a step its supervisor owes". It defers to `■ Stalled` above, which now also covers a run with no record, so adding "or whose run ended before it recorded one" (as `docs/FEATURES.md` does) would make it complete. {docs S low}
- NIT: docs/REFERENCE.md:1043: the `■ Train` paragraph gives two closing lines. `_train_lines()` has a third, "no loop runs it, and nothing in it is left to land", used when no change is live, and `command` is then null. {docs S low}

**Done well**
- The new `■ Factory: enabled`, `■ Train` and wider Stalled behaviour are all described in `docs/REFERENCE.md`, including `train`'s JSON keys and the null `by` for a run with no record.
- The factory README lists the new reads: the train state, `runs/land-step.md`, and `runs/step.md` when there is no owed record.
- `AGENTS.md`, `README.md` and `docs/FEATURES.md` no longer describe the old behaviour. `orienting.md` now points to Step 3 instead of repeating the layout, and the `factory.py sdlc-path` command it names exists.

**What I read**
- `intent.md`, `spec.md`, `plan.md` and the build's gate record, which is `PASS` with `Scope: round`.
- The diff of the docs, skills, prompts and scripts, plus the new `skills/status/factory.md`. I did not read the test diffs.
- The passages of `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `AGENTS.md` that a search for the changed terms matched, with the surrounding sections of `docs/REFERENCE.md`. I did not read the four docs end to end.
- Commands: `git status`, `git diff`, `grep`, `sed -n` and `git ls-files`. One command exited 75 because the machine's slots stayed short, and it ran on the second try.
