VERDICT: PASS

Filing, changing and retiring register entries works end to end in a scratch repo, using this worktree's `scripts/sdlc.py`.

- **Filing from a worktree:** `inbox-commit --from` made one `File 2026-12-24-1` commit on `main`, starting the register from the template and leaving both checkouts clean.
- **Reading:** `entries`, run from the worktree, printed the main checkout's entry, and an unknown id exited 1.
- **Mixed edits:** setting a priority, updating an entry and filing another gave one `File 2026-12-24-3; Update 2026-12-24-1, 2026-12-24-2` commit. An empty `Priority:` removed the line.
- **Retiring:** the idea got its `Reason <id>: duplicate` line, and the bug got its `Sdlc-Retired:` trailer.
- **Refusals:** each of these committed nothing:
  - a missing id;
  - one id under two operations;
  - a `Set` that changes nothing;
  - a severity outside the list;
  - a bug retired as `fixed`;
  - an id already filed;
  - `inbox-commit` from a worktree without `--from`.
- **Failing hook:** with a failing `pre-commit` hook, nothing was committed, the checkout stayed clean and the edit file stayed.
- **Edit file cleanup:** an edit file under `.sdlc/reports/register/` was removed after its commit.
- **Retrospective:** `retro-commit --from` committed the report and the register as `Retrospective 2026-12-24`, and refused a `Retire` line.

I didn't run a whole close or a second backend. For those I rely on the gate's record, `build/round-1.gate.md` (`GATE: PASS`, scope: round).

- PREEXISTING: docs/REFERENCE.md:1230: it says ship deletes each nit taken in, but close does that in the `Close` commit.

## Notes

I read the checks in `checks.md` and did not run them.

- **The four skills shrank (R20):** I expect it to pass. Measured against `HEAD`, not the landing's `$SDLC_BASE`, the byte counts fall:
  - `idea`: 14013 to 13151
  - `bug`: 18466 to 17995
  - `triage`: 13506 to 13484
  - `retro`: 45143 to 45112
- **The docs name the interface (R21):** I expect it to pass. The diff adds the strings it looks for in `REFERENCE.md`, `AGENTS.md`, `CONTRIBUTING.md` and `PROCESS.md`, and removes the old description of filing by id from a worktree.
- **The register module gets the deep review (R22):** I expect it to pass, since `.sdlc/config.toml` now lists `scripts/register_file.py` under `sensitive`.
- **Close deletes a fixed bug's entry (R23):** I expect it to pass. All three files now say `/sdlc:close` deletes or removes it.

I did not do the spec's checks meant for a person: the paid `run-cases` for the idea skill, and filing from a real `claude --plugin-dir` session to watch for permission prompts.

My first read of the change folder exited 75 (the machine's slots stayed short), and the retry ran.

## Evidence

The `uv run` commands ran in the scratch repo under `/tmp/beh553.MMsGhy`, from its main checkout or its `001-x` worktree.

```
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/a.md
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py entries
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py entries 2026-12-24-1
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py entries 2026-12-24-9
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/c.md
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/f.md
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/g.md
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/h.md
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py retro-commit --from /tmp/beh553.MMsGhy/h.md
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py retro-commit --from /tmp/beh553.MMsGhy/i.md
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/repo/.sdlc/reports/register/2026-12-24-5.md
$ git diff -U1 -- docs/REFERENCE.md docs/CONTRIBUTING.md docs/PROCESS.md AGENTS.md .sdlc/config.toml skills/bug skills/intent; git diff -U0 -- skills/retro skills/triage
$ git grep -nE "ship(\.py ship)?.{0,3} (deletes|removes)" -- docs/REFERENCE.md skills/bug skills/intent; for n in idea bug triage retro; do echo "$n $(git show HEAD:skills/$n/SKILL.md | wc -c) $(wc -c < skills/$n/SKILL.md)"; done
```
