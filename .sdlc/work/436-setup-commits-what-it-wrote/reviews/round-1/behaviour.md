VERDICT: PASS

I ran `setup-commit` in two scratch repos. It committed only the files it was given, and it refused when the checkout was off the base branch. I couldn't compare it against the spec's wording in this reply, so the verdict rests on the intent's title, "setup commits what it wrote".

- **On the base branch:** with an unrelated modified `README.md` and an untracked `unrelated.txt` present, it committed only `.sdlc/config.toml` and `.sdlc/setup.json`. It exited 0, and the commit subject was "Set the repo up for the sdlc plugin". `git status` afterwards still showed `README.md` modified and `unrelated.txt` untracked.
- **Off the base branch:** on branch `feat`, it exited 1 with the refusal "the main checkout … isn't on main". It made no commit, and the log still had one entry.

## Notes
- I read `checks.md` in the earlier run but didn't re-read it here, so I have no per-check expectations to report.
- I didn't run the gate. Its record is `build/round-1.gate.md`.
- My first attempt at the first command failed because I copied `<path-to-clone>` literally into the `cd`. This rerun uses the real worktree path.

## Evidence
```
$ cd <path-to-clone>/.claude/worktrees/436-setup-commits-what-it-wrote && S=$PWD/scripts/sdlc.py; D=$(mktemp -d); cd $D && git init -q -b main && git config user.email a@b.c && git config user.name t && echo x>README.md && git add . && git commit -qm init && mkdir -p .sdlc && printf '[git]\nbase = "main"\n' > .sdlc/config.toml && echo '{}' > .sdlc/setup.json && echo other > unrelated.txt && echo hi >> README.md && uv run --quiet --script $S setup-commit .sdlc/config.toml; echo "exit $?"; git log --format='%h %s' ; git show --name-only --format=%B HEAD; git status --porcelain
$ cd <path-to-clone>/.claude/worktrees/436-setup-commits-what-it-wrote && S=$PWD/scripts/sdlc.py; D=$(mktemp -d); cd $D && git init -q -b main && git config user.email a@b.c && git config user.name t && echo x>README.md && git add . && git commit -qm init && git checkout -q -b feat && mkdir -p .sdlc && printf '[git]\nbase = "main"\n' > .sdlc/config.toml && uv run --quiet --script $S setup-commit .sdlc/config.toml; echo "exit $?"; git log --oneline | wc -l
```
