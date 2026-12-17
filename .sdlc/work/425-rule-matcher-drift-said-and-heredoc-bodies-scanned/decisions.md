# Decisions

- [x] D1 (builder round 1, default): A call that falls back for a quoted shell heredoc is no longer also matched with `RUN_RE` across the whole call. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: scan the rest of the call properly — this is what "an apostrophe no longer forces the coarse fallback" asks for. The only thing that stops being refused is a run-shaped mention inside quotes or a comment, such as `-m "a; sdlc.py new x"`, which the guard already treats as no run.
  - OPTION: also add `RUN_RE`'s matches over the whole call — never allows anything refused today, matching the constraint literally, but keeps refusing those mentions, so the apostrophe still makes the call read coarsely.
  - WHY: the intent's Outcome asks for the coarse fallback to end. The constraint's "never allows what it refuses today" reads as being about runs, and every run is still refused.
- [x] D2 (builder round 1, default): Say the newer-`claude` line on every `start` and `agent` output while it holds, rather than once per version ever. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: every output — one line, nothing to store, and you can't miss it; it repeats once per session in a run.
  - OPTION: once per version — quieter, but needs a "said" record, and a missed line is never repeated.
  - WHY: the intent's "once, in one line" reads as once per output, and `status` already repeats it.
- [x] D3 (approver round 3, look): `scripts/guard.py: run_steps()` and `_shell_heredoc()` — the build departs from the intent's "never allows what it refuses today" for a run inside a quoted string handed to a program outside `WRAPPERS`/`SHELLS`, when the same call carries a quoted shell heredoc with an apostrophe. No test covers this shape, and `plan.md` doesn't explain the departure. → decided: seen
