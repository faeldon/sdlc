VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:306-307: it still says a gate and a `check` weigh three quarters of the pool, divided by `gate_jobs` when the base branch sets it, "(one gate at a time by default)". After this diff, two gates admitted by measured fit run at once under the default `gate_jobs`, as lines 347-348 of the same section now say. Edit the parenthesis to "(one gate on its fixed weight at a time by default)".

## Notes

- NIT: .sdlc/factory.toml:4: "so one gate runs at a time" now holds only for gates on their fixed weight. Gates admitted by fit can run two at once, so say that, and keep the swap figure as the history behind the fixed-weight bound. {docs S low}
- NIT: plugins/factory/scripts/factory.py:276: the `DEFAULTS["gate_jobs"]` comment, "The most `factory.py gate` runs at once, inside the pool", should say "gates on their fixed weight". {docs S low}
- NIT: docs/REFERENCE.md:319-320: "A gate admitted by fit takes no turn" leaves out the exception for a `check` inside an agent's session, which keeps its turn. The factory README states it and this paragraph could too. {docs S low}

**Done well**
- The new text in `docs/REFERENCE.md` and the factory README's measured-fit paragraph matches the code. The turn is skipped only when the cores check applies (`cores is not None and held == 0`), and a failed reading mid-wait takes a turn again.
- The README's `gate_jobs` comment, `_gate_jobs_warning()` and the docstrings in both copies were narrowed to "fixed weight" consistently.
- `AGENTS.md`'s factory paragraph says nothing about gate turns, so leaving it alone is right, although the intent listed it as affected. `README.md` and `docs/CONTRIBUTING.md` say nothing this diff makes false.

**What I read**
- Change files: `intent.md`, the spec's requirements and the start of its design, `build/round-1.md`, and part of `build/round-1.gate.md`. My first read of these was truncated, so I did not see all of `plan.md`.
- Diff: the non-test diff for `docs/`, `plugins/` and `scripts/`. I did not read the test diffs.
- Docs: `AGENTS.md`, the machine and hand-gate sections of `docs/REFERENCE.md` and the factory README, and part of `.sdlc/factory.toml`. I searched `README.md`, `docs/CONTRIBUTING.md` and the rest for claims about gate turns and concurrent gates rather than reading them in full.
- Commands: `git status`, `git diff`, `grep`, `git grep` and `sed -n`. I did not run the gate or any test.
