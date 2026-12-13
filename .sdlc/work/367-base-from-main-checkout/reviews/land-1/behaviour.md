VERDICT: PASS

## Notes

- **End-to-end path:** the intent names no command, so I ran `factory.py config` from a scratch repo's change worktree. That worktree names its own branch, `own`, as `[git] base`, uncommitted. The branch holds `[land] auto = false` and `batch = 1`, while `main` holds `auto = true` and `batch = 4`.
  - The script at `89da0181`, without this change, printed `auto: false` and `batch: 1`, which is the hole.
  - The rebased script printed `auto: true` and `batch: 4`, the base branch's values, as the intent's Outcome says.
- **Tests:** I ran only the tests picked by `-k` for the change's two new ones. Three matched and all passed. `land --by auto`'s recheck of `[land] probe` and the `[review]` lists rest on those tests; I didn't run them end to end.
- **Suite:** the landing's gate record, `build/land-1.gate.md`, is `GATE: PASS` with `Command: ./check.sh`. I didn't run it again.
- **`checks.md`:** the change has none, and no `spec.md` or `decisions.md`, so there is no check to predict.
- **Known pre-existing item:** core's `cmd_context()` still takes its default base from the checkout it is given. It is already recorded as F2 in `findings.md` and filed as seed `2026-12-14-15`, so I haven't raised it again.

## Evidence

$ S=$(mktemp -d) && echo "$S" && cd "$S" && mkdir old && git -C <path-to-clone> archive 89da0181b8bcfae44b2869ce4a9ebd0eaf473910 plugins/factory scripts templates | tar -x -C old && git init -q -b main repo && cd repo && mkdir .sdlc && printf '[review]\nsensitive = ["src/"]\n' > .sdlc/config.toml && printf '[land]\nauto = true\nbatch = 4\n' > .sdlc/factory.toml && git add -A && git commit -qm init && git worktree add -q -b own .claude/worktrees/own && cd .claude/worktrees/own && printf '[land]\nauto = false\nbatch = 1\n' > .sdlc/factory.toml && git commit -qam loosen && printf '[git]\nbase = "own"\n' > .sdlc/config.toml && git -C "$S/repo" show main:.sdlc/factory.toml
$ cd <tmp>/tmp.CgYUGqlSoW/repo/.claude/worktrees/own && uv run --quiet --script <tmp>/tmp.CgYUGqlSoW/old/plugins/factory/scripts/factory.py config
$ cd <tmp>/tmp.CgYUGqlSoW/repo/.claude/worktrees/own && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py config
$ cd <path-to-clone> && uv run --group dev pytest -q tests/test_land.py -k "never_picks_the_base_branch or naming_its_own_base_still"
