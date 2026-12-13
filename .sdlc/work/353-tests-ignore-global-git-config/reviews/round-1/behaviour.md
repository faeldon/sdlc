VERDICT: PASS

## Notes

**End-to-end path (the intent's Approach and Outcome):** I built a stand-in home and system git config that sign every commit with a nonexistent `gpg`, set a `core.hooksPath` whose `pre-commit` fails, and set `init.defaultBranch=hostile`. With those in the environment, the named tests passed (29 passed). They were `test_suite_shape.py`, all of `test_adoption.py`, all of `test_resolve.py` and the lock test the intent names. A plain commit with an identity under the same home, outside the test fixture, exited 1, so the stand-in config does take effect. Your real `~/.gitconfig` was not touched.

**The whole suite** was not rerun. The gate record `build/round-1.gate.md` shows PASS for `./round-check.sh`, scope round, exit 0.

**Other checks on the diff:**
- A search of `tests/` found one session-scoped fixture, the new `empty_git_config`, and no module-scoped one that could run git before the autouse fixture applies.
- The environment dicts for child processes that the search showed are copied from `os.environ`, so they inherit both variables.
- `test_adoption.py`'s per-test override is folded into the shared fixture, as the intent allows.

**checks.md:** the change folder has none, so there is nothing to predict.

**Not covered by the change, and not a CHANGE:** git still reads its default ignore file, `$XDG_CONFIG_HOME/git/ignore` (usually `~/.config/git/ignore`), with both variables set. In a scratch repo, a file listed there showed as ignored. The default attributes file probably behaves the same way, though I didn't try it. Neither is git config, which is what the Outcome names. A person whose global ignore matches files the tests commit could still see different results. Pointing `XDG_CONFIG_HOME` at an empty directory would close this, if you want it.

**Windows:** I couldn't run the new `portable` test there.

## Evidence

$ S=$(mktemp -d /tmp/b353.XXXXXX) && mkdir -p "$S/home" "$S/hooks" && printf '#!/bin/sh\nexit 1\n' > "$S/hooks/pre-commit" && chmod +x "$S/hooks/pre-commit" && printf '[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = /nonexistent/gpg\n[core]\n\thooksPath = %s\n[init]\n\tdefaultBranch = hostile\n' "$S/hooks" > "$S/home/.gitconfig" && cp "$S/home/.gitconfig" "$S/system" && echo "$S"; sed -n 115,205p <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config/tests/in_process.py

$ HOME=/tmp/b353.3FoNTL/home XDG_CONFIG_HOME=/tmp/b353.3FoNTL/home/.config GIT_CONFIG_SYSTEM=/tmp/b353.3FoNTL/system UV_CACHE_DIR="$(uv cache dir)" uv run --group dev pytest -q tests/test_suite_shape.py tests/test_adoption.py tests/test_resolve.py tests/test_train.py::test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads

$ cd /tmp/b353.3FoNTL/control && HOME=/tmp/b353.3FoNTL/home git -c user.name=t -c user.email=t@t commit -q --allow-empty -m init

$ cd /tmp/b353.3FoNTL && mkdir -p xdg/git ig && printf 'hidden.md\n' > xdg/git/ignore && : > empty && git init -q ig && touch ig/hidden.md && XDG_CONFIG_HOME=/tmp/b353.3FoNTL/xdg GIT_CONFIG_GLOBAL=/tmp/b353.3FoNTL/empty GIT_CONFIG_NOSYSTEM=1 git -C ig status --porcelain --ignored
