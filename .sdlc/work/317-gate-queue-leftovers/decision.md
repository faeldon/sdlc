DECISION: READY

**Why:** All three outcomes in the intent are built and tested, and every round-1 reviewer returned `VERDICT: PASS`. The recorded gate (`./check.sh`) is green, and the behaviour check saw both grace tests fail with the grace set to 0. What remains is four nits, recorded as minor in `findings.md`, and one optional refactor in `notes.md`.

**Open items**
- None. No reviewer asked for a CHANGE.

**Decisions to confirm**
- SETTLED: D1: the intent's Approach already says a gate behind the head reads memory pressure on its own poll and parks on `memory`. `gate_slot()` and `_hand_slot()` do that, reading only when they hold a slot or found one free, so a wait with every slot held behaves as before, as the intent's Outcome requires. The security review accepted it as adding no shared state.

**For the person at ship**
- **Look first at `scripts/closing.py` (a sensitive path):** `_flock_unlock()` now really calls `LOCK_UN`. The code and security reviews found that `_main_lock()` still releases only at the outermost exit, just before the close, so close holds the lock as long as before.
- **Then `gate_slot()` and `_hand_slot()`:** the grace retry now runs before the memory reading, and a gate behind the head with a free slot can end its wait on memory.
- **Minor, left as is:**
  - A gate behind the head can briefly report busy slots while the head is reading memory. The code reviewer found this by reading the code and did not reproduce it.
  - The two grace tests drop the ticket from a polling thread, so they could pass without the grace if the timing fell that way.
  - The new sentence in `docs/REFERENCE.md` needs rewrapping and leaves out "while the machine reports pressure".
  - The UX review noted that a memory wait prints no place line, though the factory README says a waiting gate prints one. The head of the queue already behaved this way.
- **Not covered:** nothing was run on Windows. The Windows lock path is unchanged.

- IMPACT: patch — the gate queue now gives a waiting gate the true reason it waits, and nobody has to do anything differently.

- UNDONE: `sdlc.py`'s `_slot_unlock()` keeps its own POSIX `LOCK_UN` beside `closing._unlock()` for Windows; now that `closing._flock_unlock()` lets go too, it could be `closing._unlock(fd)` on both platforms. Left as is: a refactor this change didn't need. → dropped: an optional tidy-up with no change in behaviour, not worth a change of its own
