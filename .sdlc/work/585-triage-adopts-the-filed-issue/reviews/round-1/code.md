VERDICT: PASS

I found no Critical or Required findings. I read the spec, decisions and the full diff. I ran no tests. The gate record `build/round-1.gate.md` is PASS, from `./check.sh --round --remote`, and I did not run the gate or any `checks.md` section.

- DECISION: [default] D1 and D2 (builder's) stand as logged. The D1 default (refuse an issue the register has already marked) is safe because the entry then goes to an issue of its own. D2 (byte-for-byte keeping only off Windows) is a known limit, logged in `notes.md`.

## Notes
- Adoption has the order the spec asks for. `_Run.filed()` labels before it posts, and its `adopt:<id>:<N>` key makes a rerun safe. A read failure returns `why` and never opens a copy. Both requirements R1 and R2 are covered.
- `view()` reads the seed id from a member's entry comment and raises a `problems()` line for a seed-labelled issue with neither a marker nor an entry (R4).
- `adopt()`, `sync()`, `archive()` and the give-back path all go through `FILED_MARK` and `_kept()`. A single helper is used on both the core side and the tracker side, so the tracker carries no copy of the mark text.
- Landing treats `filed` and `filed_unread` as an `issue` signal, and `_closes_report()` errs towards the signal when the register can't be read. That is the safe direction.
- The file register path is untouched. `mark()` keeps `label=True` as its default, and `mark_issues()` passes `label` only when it is false.
- NIT: scripts/sdlc.py:13165: `recorded_issues()` calls `holder_of()` once per entry, and each call goes through `_holders()` and `view()`. If those hit the cached copy it costs only parsing; if not, it is one listing per entry. The spec says the cached copy is used, so I didn't verify further. {robustness S low}
- Done well: the fixed-text comments, the docstring for each new function, and the spec's edge cases (filer edits, a deleted mark) accepted and named rather than designed around.
