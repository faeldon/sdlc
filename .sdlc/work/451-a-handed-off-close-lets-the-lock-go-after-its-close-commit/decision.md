DECISION: READY

**Why:** Every requirement, R1–R11, has code and a test that fails without it, by the code, test, behaviour and security reviewers' accounts. R9 is a real-process end-to-end test. All round-1 verdicts are PASS, and the round-1 gate record is green. The change keeps the span the spec guards: the child prints the release line only after `remove folder` succeeds, and it zeroes its depth before printing. The parent asks for a release only on its own depth-1 hold, and it kills the child on any exception. The builder's manual step is a post-landing sanity check in real use, not a stand-in for a test. R9 already shows another process taking the lock during the push and the deploy, and it skips only when `uv` is missing.

**Open items:** none. Every reviewer's NIT is minor and fails safe:
- code: the stdout reader thread loses an exception, so the report reads as "exited N".
- test: the R7 test has no case where the stub never printed the line.
- security: the child's stdout pipe isn't closed on the exception path.
- docs: AGENTS.md's *Closing* paragraph is a little heavy.

**Decisions to confirm:** none. There is no `decisions.md` and no open default.

**For the person at ship:**
- Look first at `scripts/closing.py`: `_hand_back()`, `_handoff()` (the `Popen` wait, the exact line-and-token match, and kill-then-wait on `BaseException`), and `cmd_close()`'s pop of both variables.
- Then the AGENTS.md *Closing* edit.
- This change touches `[review] sensitive` code (`closing.py`). The security reviewer ran and found nothing exploitable. Its one Low is that the pop of both variables in `cmd_close()` must stay together in any later rewrite.
- No published interface beyond what the spec's *Contracts touched* names, and the person approved that. The only contract text edited is AGENTS.md's inherits-the-hold sentence (R11).
- This change's own close won't show the release, because its parent is the old code. The first later close of a change touching `scripts/` shows it. While that close is in its push or deploy, run `uv run --quiet --script scripts/sdlc.py inbox-commit` from another session and check it commits at once. That is the maintainer's step.

- IMPACT: patch — in the plugin's own repo, a landing that touches `scripts/` no longer blocks other sessions' register and number writes for the length of a push, a deploy and a cleanup. Nothing a host receives changed.

**Undone items:** `notes.md` doesn't exist, so there is no unticked `- [ ]` item to dispose of.

**How to recover:** the prompt names no irreversible paths.
