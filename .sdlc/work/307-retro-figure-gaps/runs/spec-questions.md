
Resolved:
- **Where does the `vanished` verdict come from?** `sdlc._milestone_verdicts()` (`scripts/sdlc.py`) matches only `ideas_of(c)`. The change's `fixes:` and the `Close` commit's `Sdlc-Fixes` trailers are already on each `closed_changes()` record (`rec["fixes"]`, `rec["metrics"]["fixes"]`). `_seed_follow()` in `retro.py` already reads `fixes`, so only the milestone path was wrong.
- **Can a hash alone give "the same drift figure"?** No: drift is a line diff (`metrics._drift()`). The hash is git's blob id from `hash-object -w`, so the text can be fetched while the blob exists, and an equal id proves drift 0 without it.
- **Does a record for autopilot's overturns already exist?** Yes, as a pair: the committed `runs/autopilot.md` (`autopilot.note()`) and the landed `decisions.md`. A reversal after landing has none, and the figure's `missing` says so.
- **Is `OVERTURNED` autopilot's figure?** No. It is "an approver's settled call the person overturned" (`retro.py:76`), and it stays unmeasured. Autopilot's figure is a new one beside it.
- **Can the key scan follow calls only?** Not safely on its own, because callbacks would be missed. Calls set the `every run` label; mentions still set the union (`_code_reads()` docstring, 204's reasoning).
- **Are there nits to take in?** None. All four entries are ideas, so the Requirements section has no `Nits taken in:` line.

Left for the person:
1. **Keep the approved spec's text as an unreferenced blob, or commit a copy?** A blob (the default) adds no file, but after `gc` prunes it, a changed spec's drift reads unknown. A committed `spec.approved.md` always gives drift but puts a second spec in every Tier 2 folder.
2. **Should `mark-spec` also pin the blob with a ref until close?** Yes keeps drift through `gc` on this machine, at the cost of local state close must delete. No (the default) is simpler.
3. **Count the approver's settled-call overturns too?** That means comparing `- SETTLED:` lines in `decision.md` and its archives against the ledger. It's possible, but it would count guesses on hand edits. The default leaves it unmeasured.
4. **Should a key whose readers ran but read it only on a branch stop counting as `used`?** Yes would make it `unmeasured`: the key share drops, and the key never becomes a retire candidate. No (the default) reports `read_on` only and leaves the shares as today.
