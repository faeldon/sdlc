
Nits: the prompt offered none on these paths, so none were taken or left. `Nits taken in: none`.

Settled in this revision:
1. **The pair test** stops once the two builders have met, in one real `_run_group()` call (R3),
   as you answered.
2. **`moved-base`** stays driven (R8), as you answered.
3. **R27** is now the builder's proof in its worktree. It makes each break, sees the named test
   fail on its assertion, restores the exact bytes, and records the result by its M number. Nothing
   reruns it at the landing. So it is the one requirement whose check is a record, not a run.
4. **R28** is plain fixed-string `grep` searches joined by `&&` and `|`, all on the read-only list.
   To give some dropped combinations text of their own, R16, R17 and R20 now write their kept cases
   as explicit rows. The fixup combinations, the changed-command combinations and the `pr-check`
   rows are left to the gate, because their text recurs in the rows or tables kept. I checked each
   searched text: today it is found exactly once, in its own file.
5. **R29** diffs from `"$SDLC_BASE"` to the working tree, so it reads the tree before the commit.

Settled earlier, from the code:
6. **Change 814** moves none of the functions named here. It edits `tests/test_train_patch.py`,
   which R4 edits too, so a text conflict is possible there, but no semantic one.
7. **The weak assert holds as the notes say:** `_read_proposal()` refuses before `_say_pr_gate()`
   runs.
8. **`other-digest` is not "contained in others".** It is the only test of `land_rest_for()`'s
   digest comparison, so R11 gives it a direct pair.
9. **The four finish twins** were read against `closing._run_close_steps()`.
10. **R13 also repoints two docstrings** that named the removed test.

Left for you:
1. **R29 as worded is off the read-only list.** `read_only_command()` refuses a `$` even inside
   double quotes. The factory exempts a `"$SDLC_BASE"` check from being sent back to the builder,
   but not from the list.
   - What it costs: the precheck holds all of `checks.md`, R28's searches included, and runs none
     of it before the landing. A held check is a risk signal there, so the landing never approves
     itself, and under autopilot, `hold_causes()` would hold the change.
   - No read-only form says the same thing. `git diff main` compares with the base branch's tip,
     which picks up other changes once that tip moves or the change is stacked.
   - The options: keep R29's section as drafted, with its checks held to a landing you approve; or
     drop it, and leave "only `tests/` changed" to the gate and the review. That would let R28's
     searches run at the precheck.

Notes, read again as they stand: unchanged since the first draft, they agree with the intent, and
they name no image or file I couldn't read. Three of their points aren't taken, or are taken as
something else:
- "Use `monkeypatch.context()`" is taken as a design rule, not for the cut `leave it out` case.
- "1606 and 1699 lack `ejecting`" doesn't apply: R9 removes both.
- The notes fold all of `test_a_train_of_one_is_gated_at_its_tip` away. Its `rebased` case stays,
  because nothing else checks a change brought onto a moved base.
