DECISION: READY

**Why:** The three outcomes are built and tested: a `none` or empty finding files nothing, an escalation whose reasons are all ticked `D<n>` lines reads as Ready, and the approver prompt says a ticked line is answered. Round 3 is all PASS, the only change in it was a docs rewording, and the round-3 gate record is `GATE: PASS`. Nothing in the reviews suggests the spec was wrong.

**Open items**
- None. The round-3 docs reviewer's two nits (`docs/REFERENCE.md:1028` could name `refs`, and `plugins/factory/README.md:865` runs past the wrap width) are formatting only, and the arbiter dropped the wrap one.

**Decisions to confirm**
- No blocking decision and no open default is named for this change. `decisions.md` isn't in the folder.

**What the person should see at the landing**
- SHOWN: The intent's open question is not answered. A resumed approver that names a ticked `D<n>` is only read as ready afterwards. `verdicts` doesn't refuse it so the run mends it. The intent said this change takes the reading only.
- SHOWN: `checks.md` has one check, that `approver.md` contains the "already ticked … is no reason to escalate" sentence. The behaviour reviewer's run of it exited 75 (machine slots short), so it didn't run and the reviewer didn't count it as evidence. The reviewer confirmed the sentence by `grep` instead.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py` (`raised_findings()` and `no_finding()`), `scripts/factory_records.py` (`reading()`, `ledger_refs()`) and `scripts/sdlc.py` (`needs_of()`).
- No published interface is touched. The change adds no key, record or step, and the docs edits are in `docs/REFERENCE.md` and `plugins/factory/README.md`.

- IMPACT: patch — a false `none` finding and a false Needs you are removed, and nothing anyone holding the previous release has to do changes.

There is no `notes.md`, so no `- UNDONE:` lines apply. No irreversible paths were named, so there are no `- RECOVER:` lines.
