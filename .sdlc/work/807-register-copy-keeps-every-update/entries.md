# 807-register-copy-keeps-every-update — entries

Retire 2026-12-31-57: taken in by 807-register-copy-keeps-every-update
Retire 2026-12-31-58: taken in by 807-register-copy-keeps-every-update
Retire 2026-12-31-63: taken in by 807-register-copy-keeps-every-update

## [2026-12-31-68] [idea] The register's copy keeps the newer of two overlapping readings (compare `checked` under the lock in `fresh()`)

Left undone by 807-register-copy-keeps-every-update, carried forward when it landed: code: scripts/register_github.py:264: With two readings at once, the newer one's `holders` can still be lost, even though the change says two updates each keep the other's. `fresh()` reads the listing and computes `now` before it takes the lock, then overwrites `holders` and `checked` with no check that the saved copy is newer. Fix: compare `checked` under the lock and keep whichever listing is newer. The new parametrized test does not cover the "fresh, fresh" case. Failure scenario: Session A lists the holders at T1. Session B lists at T2, after a new entry was filed, and saves. Session A then takes the lock and saves its T1 holders with checked=T1. For up to REGISTER_EVERY seconds, every copy-only reader (`status`, the board) shows the register without B's newer entry. (true, but against the spec or a recorded answer: intent.md, *Constraints*, puts this out of scope in so many words: "A slower `fresh()` that read GitHub earlier and saves later is out of scope: a lock doesn't settle which reading is newer". Its Outcome covers only what is lost between one update's load and its save.)
See .sdlc/work/807-register-copy-keeps-every-update/notes.md in its commit.
Raised 2026-12-31.
