VERDICT: PASS

## Notes

The end-to-end path from the spec's Verification does what the spec says on the rebased build, in a fresh scratch host made from `evals/scaffold.sh set-up` with `gate_jobs = 3` committed on line 2 of `main`'s `factory.toml`.

- **`drift` on `main`:** one `report` entry with `class: "deprecated"`, `line: 2`, the line as written, `now: "[machine] slots"` and `until: "1.16.0"`. Its `proposed` drops only that line. `breaking` is empty.
- **`factory.py config`:** the warning names `.sdlc/factory.toml on main`, line 2, the line as written, `[machine] slots` and 1.16.0.
- **After the removal:** I made the edit with `printf`, standing in for setup's `Edit`. `drift` then reported no factory entry, and `readiness` listed `.sdlc/factory.toml` under `uncommitted`.
- **From a change's worktree:** the entry has no `proposed`, and its `fix` says to run `/sdlc:setup` from the main checkout.
- **Named tests:** the factory, `gate_jobs` and `key_line` tests passed (170).
- **`checks.md`:** the change has none, so there is no check to assess.
- **Suite:** the latest gate record, `build/round-2.gate.md`, is green with `Scope: round`. I did not run the suite again.
- **Not run:** the `/sdlc:setup` dialog, which the spec leaves to the person. I also did not run the retired path (1.16.0 and later) by hand.

## Evidence

$ ROOT="$PWD"; mkdir /tmp/beh357-l1 && cd /tmp/beh357-l1 && sh "$ROOT/evals/scaffold.sh" set-up && git branch --show-current && ls -a .sdlc && git status --short

$ cd /tmp/beh357-l1 && printf '# the budget\ngate_jobs = 3   # two gates swapped\n\n[machine]\nslots = 8\n' > .sdlc/factory.toml && git add .sdlc/factory.toml && git commit -qm factory && git log --oneline | head -3

$ cd /tmp/beh357-l1 && uv run --quiet --script <path-to-clone>/scripts/sdlc.py drift

$ cd /tmp/beh357-l1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py config

$ printf '# the budget\n\n[machine]\nslots = 8\n' > /tmp/beh357-l1/.sdlc/factory.toml && cd /tmp/beh357-l1 && git diff --stat && uv run --quiet --script <path-to-clone>/scripts/sdlc.py drift

$ cd /tmp/beh357-l1 && uv run --quiet --script <path-to-clone>/scripts/sdlc.py readiness

$ cd /tmp/beh357-l1 && git checkout -q .sdlc/factory.toml && git worktree add -q -b 001-x .claude/worktrees/001-x && cd .claude/worktrees/001-x && uv run --quiet --script <path-to-clone>/scripts/sdlc.py drift

$ uv run --group dev pytest -q -n 1 tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py -k "factory or gate_jobs or key_line"
