VERDICT: PASS

## Notes
- There is no `checks.md` in the change folder, so there were no acceptance checks to read.
- The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, exit 0). I did not rerun the gate.
- The change is uncommitted in the worktree. It touches `holding.py`, `build/SKILL.md`, `build/hold.md`, the factory README and `tests/test_holding.py`.
- Which answer drops to typed differs from the intent's open question. In a change's dialog the answers shown are hold, `yes`, `show the details` and `change the reviewers or rounds`. The one pushed to typed is `no`, with `hold.plain`, not `change the reviewers or rounds`. This is minor. `no` was already `typed` and the dialog can be dismissed, so I did not raise it as a CHANGE.
- Nothing was left unrun.

## Evidence
- I read `intent.md` (Tier 1, so the Approach is the spec) and the diff against HEAD.
- I ran `uv run --group dev pytest tests/test_holding.py -q -n 2`. All 83 tests passed.
- Those tests call `start`/`held_question` end to end, which is the path a `/sdlc-factory:build` takes. They show:
  - **Same-code overlap:** `hold.recommended` is `hold`. The dialog is the hold, then `yes`, then `show the details`, then `change the reviewers or rounds`. `hold.typed` is only `hold.plain`. The question says "Recommended: hold, since it reaches the same code as 288-open-one's named_fn".
  - **Files-only overlap:** `recommended` is `yes`, with `yes` first and the hold second. The hold answer is not in `typed`.
  - **Seeds:** Tier 1 and Tier 2 seeds both get the hold first, then `yes`.
  - **Unchanged cases:** a `depends_on:` wait (`first` true) and a seed's `hold_only` question behave as before.
- Code reading agrees with the Outcome:
  - `_recommended()` produces the one-line reason.
  - `held_lines()` adds the "Or `<answer>` sets depends_on…" line only when nothing holds.
  - SKILL.md Step 2 now says both are offered, with the `recommended` one marked `(Recommended)`.
  - The README and `hold.md` wording match.
  - An overlap still holds nothing unless the hold is chosen.
