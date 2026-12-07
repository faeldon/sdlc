# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: [context] AGENTS.md:369: the list of state files `verdicts` reads ("reads no state file but …") leaves out `runs/unrecorded`. `run_state.py` already read it through `evidence_problems()` before this change. → seed: 2026-12-08-1
