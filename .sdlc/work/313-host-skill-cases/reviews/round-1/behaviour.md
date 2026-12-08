VERDICT: PASS

## Notes

**End-to-end path.** I used a scratch host repo with `[cases]` set on `main`, a fake `scope` and `run`, and one change that edits a skill.

- `config` showed `cases.scope` and `cases.run` with no `[cases]` warning.
- `cases 001` and `preflight 001` showed `source: host`, the scope and `cap_usd: 2`. `preflight` listed `cases.md` in `branches` and had no problems.
- `scope` got the merge-base sha and ran from the change's checkout.
- `run-cases 001` wrote `scope.json` before `run` started. With `run` exiting 1 on a failed case, it exited 1 with `passed: false` and appended `; run: .sdlc/reports/cases-2026-12-08-1` to the note.
- `ship 001` refused while `findings.md` had no `Skill evals:` line.
- `factory.py cases 001` wrote the host's note into `findings.md`.
- `cases` with no id, `status` and `run-cases --full` started neither host command, going by the fake's call log. `--full` printed the skip R14 words.
- With the checkout's runner broken, `run-cases 001` printed `skipped: the host's scope failed: exit 3: boom`.

**This repo.** `cases 313` still reports the `evals/` suite, with `cap_usd: 5` added. `config` has no warnings, and `drift` shows nothing breaking, to refresh or to report.

**checks.md.** The change folder has none, so there is no check to predict.

**Not run.**
- No paid suite run, in this repo or in a real host. The spec leaves those to a person.
- I did not drive `land-check` or the landing question end to end, since that needs a full factory run. R16 and R17 rest on the named tests in `tests/test_land.py`, which passed.
- For an unread scope, the code shows the plugin's $5 as the landing's cap, because the host gave none. R16 words that fallback, so it is not a change.

**Whole suite.** The result is the round 1 gate record, whose second attempt passed.

## Evidence

$ cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py config
$ cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py cases 001
$ cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py preflight 001
$ cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py run-cases 001
$ cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py cases
$ cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py ship 001
$ cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
$ cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py run-cases --full
$ cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py status
$ cat /tmp/behaviour313.5fDZgZ/calls.log /tmp/behaviour313.5fDZgZ/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/findings.md; git -C /tmp/behaviour313.5fDZgZ/host status --short
$ cd /tmp/behaviour313.5fDZgZ/host/.claude/worktrees/001-reopen-drafts && printf 'echo boom >&2\nexit 3\n' > tools/fake-cases.sh && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py run-cases 001
$ uv run --quiet --script scripts/sdlc.py cases 313
$ uv run --quiet --script scripts/sdlc.py config
$ uv run --quiet --script scripts/sdlc.py drift
$ uv run --group dev pytest -q -n auto tests/test_host_cases.py tests/test_config_resolution.py tests/test_surface.py tests/test_land.py tests/test_evals.py tests/test_findings.py
