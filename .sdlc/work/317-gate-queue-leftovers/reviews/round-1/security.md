VERDICT: PASS

## Notes

I found nothing Critical or High. This change only touches local locking: advisory locks on files in the git common dir, which the same user owns, plus some gate-queue timing. It adds no new place where outside data enters, no new commands or shell calls, no new dependencies and nothing that deletes data.

**Trust boundaries checked (STRIDE)**
- **Lock files and gate-queue tickets** live in the git common dir and are reached only through the same user's processes. Tampering with or deleting them needs the same user. That is not new: 309 and the autopilot docstring already accept it as outside what the run can defend.
- **`closing.py` (`[review] sensitive`)**: `_flock_unlock()` now calls `LOCK_UN`. In `_main_lock()` that call happens only at the outermost exit, after `depth[key] = 0`, and the `os.close` follows as before. So close's hold from its merge to its `Close` commit is not shortened, and a nested `with` still only decrements the depth count.
  - The handoff (`_handoff()`, `LOCK_HELD_ENV`) does not pass the descriptor down. Python's `os.open` makes descriptors non-inheritable, so the child never shares the parent's open file description. The parent's `LOCK_UN` therefore can't release a lock the child relies on, and the child relies on the parent's hold through the env marker, not the fd. The intent's rule that no lock is released before its holder is done with it is kept.
- **`board.py` `_release()`**: it is only used by `_lock_held()`, on a descriptor the board opens read-only for a test-and-release check. A flock belongs to one open file description, so `LOCK_UN` here cannot drop a lock held by a train run or by autopilot. The board's read-only promise is unchanged.
- **Windows**: `fcntl` is still imported inside the function, and the `msvcrt` path is untouched.
- **`gate_slot()` / `_hand_slot()`**: moving the grace check ahead of the memory read, and letting a gate behind the head read memory, changes only what a waiter reports and which exception ends its wait. It doesn't change who gets a slot. A waiter that sees a free slot but isn't at the head still never takes it, because `_take_place` releases every slot it took when there are too few. So a queued gate can't jump the line. Under memory pressure it now reads `memory_pressure()` once per `MEMORY_POLL` (5 s), the same rate the head already used, so there's no extra load worth worrying about.

**Secrets and data**: the tests use `tmp_path` and neutral change names (`009-ahead`). There are no secrets, home-directory paths or host names in the diff or in the change's own files.

**Decisions**: I accept D1 (each gate reads memory itself, and only while it sees a slot free). It adds no shared state and so nothing new to tamper with. I have no decision to add.

**What I checked**: I read `intent.md`, `decisions.md` and the full diff, including the tests. I read `_main_lock()`, `_inherit_lock()` and the board's `_lock_held()` to see how the new unlock is used. I read `build/round-1.gate.md`, which records `./check.sh` with exit 0. I didn't run the gate.
