
**What changed in this revision:**

- **R9 and R10:** `alone` is replaced by the running `clearing` count.
  - **A tie** goes to the kind earlier in `SIGNAL_KINDS`.
  - **Kinds raised together** (`open` with `assumed`): when no single kind clears another change, the step removes the best pair as one step, shown as `open+assumed`. Nothing fixes the pairs ahead of time.
  - **Changes recorded `none`** are counted in `none`, never in the running total. So the first step equals the old `alone` figure for that kind (your `shown` 12).
  - **`CLEARING_STEPS` is 7**, the length of your example. Say if you want a different number.
- **R12:** the merge base, the diff and the paths are read only at `[land] behind` commits or more. The signal and its words are unchanged.
- **R14:** the check is now a suite test that compares against a reference reading the test keeps itself, plus the existing tests of each signal's words. Nothing in `checks.md` names `$SDLC_BASE`. The only `checks.md` section left (R16) searches doc files alone.
- **The rebase note is gone.** 814 is in this checkout (`landing.py` cites it). 820 isn't cited anywhere in the scripts, so there was nothing of it to re-check. Every line I relied on reads as it did in the first draft.

**Open questions answered:**

- **When the kinds are taken:** as the landing question (or autopilot's own `land-check`) read them, not at commit.
- **Where they're written:** `signals=` on `Sdlc-Landed`, before `gate=`, rewritten together with `by=`.
- **A change that joins mid-train, or lands by itself:** `none`, by the script's own refusal.
- **Autopilot:** its own reading, passed as `--signals`.
- **Kinds raised together in the running count:** the pair step.
- **The probe between the two readings:** `land_parts()` is read again only when the probe ran.

**Left for you:**

- **Counting by batch as well as by change.** The design counts by change. A figure by batch would need a train id on the line.
- **Splitting the count by `by=`.** It's one count now. A split would separate the person's stops from the ones autopilot passed by.
- **The intent's Problem bullet** still says `_behind_base()` reads paths "even when the base branch hasn't moved". Its Outcome now names `[land] behind`, and the spec follows the Outcome. You may want the Problem reworded to match.

**Design notes:**

- The notes' "Return first" for `_behind_base()`, when the base hasn't moved, disagrees with the edited intent. The intent wins: R12 returns first below `[land] behind`, and the narrower form is under Alternatives rejected.
- The notes' 814 rebase warning isn't taken, as you asked.
- The rest of the notes are accounted for as before:
  - `ready()` asks for no paths: R11;
  - the `land_parts()` reuse, with the probe question: R13;
  - the direct test the notes ask for: R12;
  - the bounds: R15;
  - keeping worktree answers: Alternatives rejected.
- "The tests' own `_begin()` helpers can ask for none too" isn't a separate requirement, since every helper goes through begin.
- The notes' savings estimates aren't repeated in the spec; R15 measures instead.
- The notes cover only seed 2027-01-01-12. They name no image or file I couldn't read.

**Nits:** none were offered and none are taken in.
