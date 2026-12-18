VERDICT: PASS

The change does what the spec says on the path I ran. I ran `setup-commit --check` and then `setup-commit` in a scratch repo: one commit on `main` with the exact subject, and the unrelated dirty and untracked files left alone. I did not run the refusal cases (R4, R5) or the skill's question and WAIT text (R8). They rest on the gate record and the tests.

## Notes
- **End-to-end path.** The scratch repo had one commit on `main`, a modified `u`, an untracked file and a hand-written `.sdlc/config.toml`.
  - `setup-commit --check .sdlc/config.toml` exited 0 and wrote nothing. It gave the subject `Set the repo up for the sdlc plugin`, listed the config under `dirty` with its text, and listed `.sdlc/setup.json` as `unchanged` because `record` hadn't run yet.
  - After `record`, `setup-commit .sdlc/config.toml` exited 0 and printed sha `57bf5bf`. `git log -1 --stat` showed the subject alone as the message, with no body and no trailer. The commit held only `.sdlc/config.toml` and `.sdlc/setup.json`.
  - `git status --porcelain` afterwards listed only ` M u` and `?? untracked`, so the unrelated files were left alone (R1, R3, R6).
- **Gate.** I read `build/round-2.gate.md`: `GATE: PASS`, running `./check.sh`. I didn't rerun it.
- **checks.md:** the one section, `## Setup's docs say it commits its own paths`. I expect it to pass.
  - `skills/setup/SKILL.md` no longer holds `it never commits`, `commits nothing` or `The human commits`. A grep for the three phrases on that file returned nothing.
  - The README diff removed `never commits: it ends by printing`.
  - `docs/REFERENCE.md` names `setup-commit` at lines 544 and 617.
  - `docs/PROCESS.md`'s setup node now lists `setup-commit`.
- **Not run:** the person-only steps in Verification (the real `/sdlc:setup` session and the paid `run-cases` for setup).

## Evidence
```
$ S=<path-to-clone>/.claude/worktrees/436-setup-commits-what-it-wrote/scripts/sdlc.py; cd <tmp>/tmp.Uh9S4oWdOg && mkdir -p .sdlc && printf '[git]\nbase = "main"\n' > .sdlc/config.toml && uv run --quiet --script $S setup-commit --check .sdlc/config.toml; echo "exit=$?"; uv run --quiet --script $S record >/dev/null 2>&1; uv run --quiet --script $S setup-commit .sdlc/config.toml; echo "exit=$?"; git log -1 --stat --format=%B; git status --porcelain
```
