VERDICT: PASS

I've read both screenshots, the intent, the spec's R10, the gate record and the board and register code. This change is mostly command-line text, so little of it shows in the screenshots.

## Notes

- **What I read:**
  - The 1280×800 and 390×844 screenshots of the board.
  - `intent.md` and spec R10.
  - `build/round-1.gate.md`. The round gate (`./check.sh --round --remote`) passed on both attempts.
  - `scripts/board.py` (`_copy_only`, `state`, `register`), the register-related lines of `board.html`, and `register_github.status_line`.
- **Screenshots:** both show the board for the fixture repo. That repo uses the file register, so they show no register-on-issues state. At 390px the header chips wrap and the cards stack, so the board stays usable.
- **States I couldn't see:** the board's register drawer when the register is on issues, and the filing questions in the idea, bug, triage and close skills. I judged these from the code.
  - A register that can't be read reaches the board as `reg.problem`. The page shows `register: can't read` in the header and the problem text in the drawer, so it is never blank or a raw error.
  - `status_line` says how old the copy is and why GitHub couldn't be reached. With no copy, it says the register couldn't be read.
  - Every write and its plan refuse until GitHub answers. They don't fall back to stale data.
- **Smaller findings:**
  - The board serves the cached register copy without saying how old it is. This matches spec R10, which asks for the age only in `status`, so it isn't a CHANGE. A person who has seen "showing the register as read 3 hours ago" in `status` could still read stale seed counts on the board as current. `register()` could pass `register_github.status_line(home)` through as a muted note in the drawer. That would be a small follow-up.
  - `status_line` shows nothing while GitHub answered the last ask, even if the copy is up to `REGISTER_EVERY` seconds old. That is acceptable, because it only shows the copy while it is still fresh.
- **Done well:**
  - The failure states are worded for the person: they say what was shown, how old it is and why.
  - The board's reading is wrapped in `_copy_only`, so it can't reach GitHub or write.
  - Writes refuse rather than guess, so a person never files against an unreachable register.
