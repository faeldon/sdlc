DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS` from the five reviewers. It fixed the one change round 1 kept: when the filesystem refuses the copy's lock, the copy is still saved, unlocked. The round-2 gate passed. The one item left in `notes.md` is a race that `intent.md`'s Constraints put out of scope, so it carries forward as a seed.

I judged this from the files and didn't run anything. Only the round-2 gate output was read in full. The reviewers' round-2 verdicts were found by searching for them, so I haven't read their findings in full. `decisions.md` doesn't exist, so no default or blocking decision is open.

**Open items:** none. No unresolved CHANGE remains after round 2.

**Decisions to confirm:** none.

- SHOWN: the change adds a lock file beside the register's copy in the git common dir. It is deliberately not `_main_lock()`, so `status` and the board never wait on a landing. A lock that can't be taken or opened leaves the copy saved unlocked, as before. — the intent's *Adds or removes* names it, and it is the one new piece of state.
- SHOWN: two readings that overlap can still leave the newer `holders` overwritten by the older, for up to `REGISTER_EVERY` (5 minutes). Nothing on GitHub is lost. — the intent excludes it, and the undone item below carries it forward.

**For the person at ship:** look first at `scripts/register_github.py` (`_copy_lock()`, `_touched()`, `fresh()`, `_wrote()`) and then at `uninstall_plan()` in `scripts/sdlc.py`. No published interface is touched, and `sdlc-register.json` keeps its shape.

- IMPACT: patch — copy-only readers lose fewer updates, a damaged key no longer stops a command, and uninstall lists a passage in an imported guide.

- UNDONE: code: scripts/register_github.py:264: With two readings at once, the newer one's `holders` can still be lost, even though the change says two updates each keep the other's. `fresh()` reads the listing and computes `now` before it takes the lock, then overwrites `holders` and `checked` with no check that the saved copy is newer. Fix: compare `checked` under the lock and keep whichever listing is newer. The new parametrized test does not cover the "fresh, fresh" case. Failure scenario: Session A lists the holders at T1. Session B lists at T2, after a new entry was filed, and saves. Session A then takes the lock and saves its T1 holders with checked=T1. For up to REGISTER_EVERY seconds, every copy-only reader (`status`, the board) shows the register without B's newer entry. (true, but against the spec or a recorded answer: intent.md, *Constraints*, puts this out of scope in so many words: "A slower `fresh()` that read GitHub earlier and saves later is out of scope: a lock doesn't settle which reading is newer". Its Outcome covers only what is lost between one update's load and its save.) → seed: The register's copy keeps the newer of two overlapping readings (compare `checked` under the lock in `fresh()`)
