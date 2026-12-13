VERDICT: PASS

- PREEXISTING: scripts/sdlc.py:12135: `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given. From a change's worktree, the change's own `[git] base` picks what the context-doc list is diffed against. I read this in the code and did not run it.

## Notes

- **End-to-end path:** the intent names no command, so I ran `factory.py config` from a scratch repo's change worktree. That worktree names its own branch, `own`, as `[git] base`, uncommitted. The branch holds `[land] auto = false` and `batch = 1`, while `main` holds `auto = true` and `batch = 4`.
  - The script at `HEAD`, without this change, printed `auto: false` and `batch: 1`, which is the hole.
  - The changed script printed `auto: true` and `batch: 4`, the base branch's values, as the intent's Outcome says.
- **Scratch setup:** the unchanged copy was extracted from `HEAD` into the same temporary directory as the scratch repo. I wrote nothing in the worktree.
- **`checks.md`:** the change has none, and no `spec.md` or `decisions.md`, so there is no check to predict.
- **Suite:** the round's gate record, `build/round-1.gate.md`, is `GATE: PASS` with `Scope: round`. I ran only the tests the change added, picked with `-k`; three matched and all passed.
- **Not exercised end to end:** `land --by auto`'s recheck of `[land] probe` and the `[review]` lists rest on those named tests.

## Evidence

$ S=$(mktemp -d) && echo "$S" && cd "$S" && git init -q -b main repo && cd repo && mkdir .sdlc && printf '[review]\nsensitive = ["src/"]\n' > .sdlc/config.toml && printf '[land]\nauto = true\nbatch = 4\n' > .sdlc/factory.toml && git add -A && git commit -qm init && git worktree add -q -b own .claude/worktrees/own && cd .claude/worktrees/own && printf '[land]\nauto = false\nbatch = 1\n' > .sdlc/factory.toml && git commit -qam loosen && printf '[git]\nbase = "own"\n' > .sdlc/config.toml && git -C "$S/repo" show main:.sdlc/factory.toml
$ cd <tmp>/tmp.l6jtGwpRNS && git -C <path-to-clone> archive HEAD plugins/factory scripts templates | tar -x -C "$PWD"
$ cd <tmp>/tmp.l6jtGwpRNS/repo/.claude/worktrees/own && uv run --quiet --script <tmp>/tmp.l6jtGwpRNS/plugins/factory/scripts/factory.py config
$ cd <tmp>/tmp.l6jtGwpRNS/repo/.claude/worktrees/own && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py config
$ cd <path-to-clone> && uv run --group dev pytest -q tests/test_land.py -k "never_picks_the_base_branch or naming_its_own_base_still"
