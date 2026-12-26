VERDICT: PASS

## Notes

Both checks in `checks.md` should pass. I read them and did not run them. I ran each grep phrase on its own, as a read-only look at the text, and every phrase is present.

- **Setup asks the move's question:** I expect exit 0.
  - `skills/setup/register.md` holds the `--check` command and `--approved <approves>`.
  - `skills/setup/SKILL.md` holds the `register *)` rule, the `register.md` reference and the "argument `tune` or `register`" wording.
  - `"register"` is not in `READ_ONLY` (0 matches).
- **The docs name the move:** I expect exit 0.
  - `docs/REFERENCE.md` holds all four phrases: the `/sdlc:setup register` heading line, the `Move the register to GitHub issues` subject, the `sdlc-register-<hex7>` branch through a pull request, and "stay local: the move posts none".
  - `AGENTS.md` holds both the push-contract wording and the register paragraph's wording.

I did not run the whole suite. The gate record `build/round-1.gate.md` has two passing attempts (`./check.sh --round --remote`). I did not run a real move against GitHub. The tests exercise filing and the commit through the fake `gh` and a bare remote.

## Evidence

- **Named tests.** `uv run --group dev pytest tests/test_register_move.py -q -n 2` gave 34 passed in 43s, exit 0. That file covers the spec's R1–R14. These are the checks, the refusals, the key, the local move and the stopped-then-rerun move. They also cover the pull-request path, the config edit, the notes staying local and the leftover warning.
- **End-to-end path.** I ran `sdlc.py register --to github --check` from the change's worktree. It printed the spec's JSON shape: `subject` "Move the register to GitHub issues", `land`, `entries`, `already`, `notes`, `config`, `refusals`, `question`, `preview`, `approves` and `sha`. It refused with "run it from the main checkout … not a change's worktree" (R3). It filed and committed nothing, and the refusal arrived with `question` and `approves` null, so nothing could be approved. I did not run the move from the main checkout, because that would touch shared state.
- **Setup skill.** `skills/setup/register.md` runs the check, then the `--approved <approves>` call only after a yes. It holds no WAIT of its own. The refusals and the "question null means a yes already covers it" case are both described.
