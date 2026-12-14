VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:350-351: the rework's new sentence, "While it waits for cores it keeps a free turn from the steps behind it, so a gate on its fixed weight never starts ahead of it", is true only under the default `gate_jobs = 1`. `take_plan()` holds back one free turn, so with `gate_jobs = 2`, which is deprecated but still read, a fixed-weight gate behind takes the second turn and starts. I ran `factory_records.take_plan()` on 10 slots, with a fit gate of weight 2 waiting on `cpu` ahead of a fixed gate of weight 3: `gate_jobs = 1` gave `None`, and `gate_jobs = 2` gave `[1, 4, 5]`. Edit the end to "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it".

## Notes

- NIT: plugins/factory/README.md:385: the gate queue bullet's "Each step ahead claims the free slots it may take, up to its weight" now has an exception: a fit gate waiting for cores also keeps one free turn, which can be beyond its weight. The measured-fit paragraph above says so, and a few words or a pointer here would too. {docs S low}
- NIT: .sdlc/factory.toml:4: "so one gate runs at a time" now holds only for gates on their fixed weight. Gates admitted by fit can run two at once, so say that, and keep the swap figure as the history behind the fixed-weight bound. {docs S low}
- NIT: plugins/factory/scripts/factory.py:276: the `DEFAULTS["gate_jobs"]` comment, "The most `factory.py gate` runs at once, inside the pool", should say "gates on their fixed weight". {docs S low}
- NIT: docs/REFERENCE.md:319-320: "A gate admitted by fit takes no turn" leaves out the exception for a `check` inside an agent's session, which keeps its turn. The factory README states it and this paragraph could too. {docs S low}

**Done well**
- The kept change was made: README lines 306-307 now read "(one gate on its fixed weight at a time by default)".
- The `take_plan()` docstrings in both modules describe the turn that a fit gate waiting on cores keeps back, and match the code.
- The `turn` flag now applies only to `kind == "gate"`, so the `read_ticket()` docstring and the docs' "gate" wording are accurate.

**What I read**
- Change files: `spec.md`, `decisions.md`, `build/round-2.md` and my round 1 review. I did not reread `intent.md` or `plan.md` this round.
- Diff: `git diff` for `docs/`, the factory README, `factory.py` and `factory_records.py`.
- Docs: the changed passages and their neighbours in `docs/REFERENCE.md` and `plugins/factory/README.md`, and `AGENTS.md` as given in context.
- Commands: a `git grep` for gate-turn and `gate_jobs` wording outside tests, a grep of `README.md` and `docs/CONTRIBUTING.md` for the same (no matches), and the `take_plan()` call above (run with `uv run --no-project --python 3.12`).
