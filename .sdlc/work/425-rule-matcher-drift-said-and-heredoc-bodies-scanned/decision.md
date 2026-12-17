DECISION: ESCALATE

**Why**
Both Outcomes are built and tested, the round-1 findings are fixed and the round-3 gate is green. But D1 loosens the user-only guard against the intent's constraint "The guard never allows what it refuses today", and its stated reason, "every run is still refused", doesn't hold for every shape when I read the code. No reviewer raised this shape, and whether to accept it is your call.

**Open items**
- No CHANGE is unresolved. There is no `notes.md`, so no undone items. The remaining reviewer nits (F3, F6, F7, F9) were weighed minor.

**Decisions to confirm**
- ESCALATED: D1: this is a policy default. It relaxes what a permission guard refuses, against the intent's literal constraint. From reading `scripts/guard.py` (I ran nothing), a real run is newly allowed, not only a mention: `bash <<'EOF'` / `echo we don't wait` / `EOF`, then `flock f bash -c "cd /x; uv run --quiet --script /x/sdlc.py new x"`. At HEAD the whole call falls back to `RUN_RE`, which matches after the `;`. Now the rest of the call is scanned, `flock` is not in `WRAPPERS`, the `-c` string is never read, and no step is found. Only you can accept that (the same command is already allowed without the heredoc) or take D1's second option, keeping `RUN_RE` over the whole call.
- CONFIRM: D2: the build prints the newer-`claude` line on every `start` and `agent` output while it holds, where the intent says "once, in one line". It is one advisory line that refuses nothing and is easy to make quieter later, so your yes at the landing is enough.

**Other reasons**
- ESCALATED: look: `scripts/guard.py: run_steps()` and `_shell_heredoc()` — the build departs from the intent's "never allows what it refuses today" for a run inside a quoted string handed to a program outside `WRAPPERS`/`SHELLS`, when the same call carries a quoted shell heredoc with an apostrophe. No test covers this shape, and `plan.md` doesn't explain the departure.

**For the person at ship**
- Look first at `scripts/guard.py:407-442` and at `test_an_apostrophe_in_a_shell_heredoc_no_longer_reads_the_call_coarsely`, which pins the loosened reading for a mention.
- If you accept D1, the rest looks ready. If not, the fix is small: union `RUN_RE.findall(command)` on that path and flip that test's last assertion.
- New surface: `status`'s `■ Machine` section can print with no slots held, and the git common dir gains `sdlc-factory-claude-seen.json`, which outlives a revert (plan, Rollback).
- Rechecking Bash rule matching on a `claude` newer than 2.1.346 stays the maintainer's step, using the recipe in the factory README. It doesn't stand in for a test the repo could run.

- IMPACT: patch — nobody has to do anything differently; the guard reads one heredoc shape more precisely and `start`, `agent` and `status` gain an advisory line
