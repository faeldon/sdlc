DECISION: READY

**Why**

The code and test reviews account for R1 to R9 as built and tested, and every round 2 verdict is `PASS`, with both changes the arbiter kept from round 1 done. R10 rests on green round-scope gates, so the full `./check.sh` still has to pass at the landing's tip; the builder's own full run was stopped before it finished. What's left is three nits, all marked `minor` in `findings.md`, and one open default for you to confirm.

**Open items**

No CHANGE is unresolved, and there is no `notes.md`. The minor nits are:
- F2 (test): no test covers a command run by both `batch.md` and a `SKILL.md`.
- F3 (test): no test pins the idle why winning over `UNSEEN_READ_WHY` when a key also has an outside-only reader.
- F5 (code): one short wrapped line in `docs/REFERENCE.md` near line 1533 needs a reflow.

**Decisions to confirm**

- CONFIRM: D1: The build keeps `sdlc.py:lookup` on the retire list while a by-hand `/sdlc:intent` runs recorded, as the spec's Design says. Your yes is enough because it only changes what a retrospective lists and retires nothing. Note that `lookup` is called there only when `docs.project.fields` names fields, and this repo names none, so the intent's aim of taking it off the list is not met here. Changing that would need a further rule, as a change of its own.

**For the person at ship**

- **Look first:** `_states()`' `measured()` in `scripts/retro.py`, where the order of the whys decides what can still read `unused`.
- **`sdlc-factory:spec` stays on the retire list:** the intent named it among the items to leave. The approved spec keeps it (R7 and Design), because every run of it is recorded.
- **New `surface` why:** `no skill that records its calls ran` is new text in `retro`'s output, approved in the spec's R2 and *Contracts touched*, and quoted in `docs/REFERENCE.md`.
- **Not run:** no one ran `sdlc.py retro` itself. The behaviour check called `retro.surface()` on this repo's history: `groups`, `mark-spec` and `write-spec` left the retire list.
- **Outside this change:** `runs/spec-questions.md` notes that a call later in an `&&` chain is never recorded yet still counts as callable. It also notes that host figures for `mark-spec` look odd. Either may be worth a seed.

- IMPACT: patch — the retrospective no longer calls a command unused when no record could have shown it running, and nobody has to do anything differently.
