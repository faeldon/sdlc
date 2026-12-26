
- **Resolved: where the check lives.** In `tests/remote_gate.py`, cached at most once a day in the git common dir (R5), as the notes recommend. The helper already keeps state there and already holds the mirror and `gh`.
- **Resolved: how the warning reaches the person.** A host-generic `SDLC-REMOTE-WARN:` line that `factory.py` reads from any remote and keeps as a note in the git common dir. It shows in `gate`'s JSON, in `check`'s stderr and in `status` (R11–R14). It's generic because the factory never knows which host's remote it runs, as with `SDLC-REMOTE-CHECK:`. The text is the host's.
- **Resolved: the forecast.** As R2, with a 3-day threshold. **Where I departed from the notes:** the burn comes from the helper's own billed-minutes log (R4), not the factory's machine history. That history times the step on this machine; it doesn't count billed job minutes. Taking the larger of that and the report's newest complete day covers gates on a second clone. If you'd rather have the notes' version, say so.
- **Resolved: the amount.** Yes, the warning names it: the rate times the days to the reset, less what's left, rounded up to whole dollars.
- **Left for you: time.** The Outcome says no gate's time changes. The design adds one bounded read a day (two calls, 10 s each at most) to the first gate after the cache goes stale; every other gate makes no call. A background read would keep that promise exactly, at the cost of a thread beside the signal handling. Say if you want it.
- **Left for you: the record's tail.** The warning's amount can land in a committed gate record's tail, as `SDLC-REMOTE-CHECK:` does. The intent allows amounts "the warning needs". The other choice is for the factory to drop `SDLC-REMOTE-WARN:` lines from the committed tail: the amount then never reaches public history, but the record no longer quite shows what the check printed.
- **Left for you: included compute.** It's treated as spent while the month's net is 0, so early in a month the warning can come up to the included compute's worth early. A `gate.included` setting would remove that, at the cost of one more knob.
- **Left for you: which budgets count.** Only budgets scoped to the organization, with `prevent_further_usage` on. A repo-scoped budget, or one that doesn't stop usage, gives no warning.
- **Left for you: asking you.** Nothing tells the supervisor to put the question to you. You see it in `status` and in the gate's JSON. A line in the build skill would be a prescription, so I left it out.
- **Left for you: the API shapes.** The readers follow GitHub's documented shapes. One real reply of each endpoint, captured before the build (Verification 1), is needed so the fixtures match. Until then, a wrong guess means no warning, never a failed gate.
- **Nits taken in:** both offered, each cost S on `factory.py`, which this change edits.
  - **2026-12-26-20 (R16)** is already fixed at the base (factory.py's `_spike_row()`, pinned by `test_a_spike_row_why_is_fixed_words_and_the_exit`). Taking it in only lets the landing retire it.
  - **2026-12-26-21 (R17)** is a real edit.

  Neither is this change's theme. Say if you'd rather they rode on a spike change.
- **The design notes:**
  - Both decisions of yours, no refusal memory and a warning that asks you to raise the budget, are taken: under Alternatives rejected, and as R1–R15.
  - The "looked up" facts are used, but the amounts aren't copied into the spec, since they're tied to the org.
  - "No token, no warning" is R7, "nothing names the mirror or org" is R3, and "raising is yours" is R6 and the Boundaries.
  - No disagreement between the notes and the intent.
  - The notes name no image or file I couldn't read.
