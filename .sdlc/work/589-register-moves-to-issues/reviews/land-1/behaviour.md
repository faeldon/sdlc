VERDICT: PASS

## Notes

I read both checks in `checks.md` and didn't run them. I ran their key phrases as read-only greps.

- **Setup asks the move's question:** I expect exit 0.
  - `skills/setup/register.md` holds the `--approved <approves>` phrase (count 1). It also holds the `--check` command.
  - `skills/setup/SKILL.md` holds the `register *)` rule, the `register.md` reference and the "argument `tune` or `register`" wording.
  - `"register"` isn't in `READ_ONLY` (0 matches).
- **The docs name the move:** I expect exit 0.
  - `docs/REFERENCE.md` holds "stay local: the move posts none" (count 1).
  - The other `REFERENCE.md` phrases, and both `AGENTS.md` phrases, were present in round 1. This round's rebase had no conflict, and I didn't re-grep them.

I did not run the whole suite. The gate record `build/round-1.gate.md` shows `GATE: PASS` with two passing attempts. I did not run a real move against GitHub. A real move would write shared state, and the tests run it through a fake `gh` and a bare remote.

## Evidence

- **Named tests.** `pytest tests/test_register_move.py -q -n 2` gave 34 passed in 16s on the rebased tree. These cover the check, the refusals, the key, the local move, a stopped-then-rerun move, the pull-request path, the config edit, local notes and the leftover warning.
- **End-to-end path.** From the change's worktree I ran `sdlc.py register --to github --check`.
  - It printed the spec's JSON shape: `subject`, `land`, `entries`, `already`, `notes`, `config`, `refusals`, `question`, `preview`, `approves` and `sha`.
  - It refused with "run it from the main checkout … not a change's worktree". `question` and `approves` were null, so nothing could be approved, and nothing was filed or committed.
  - That is the spec's refusal before any issue is filed. I didn't run the move from the main checkout, for the shared-state reason above.
