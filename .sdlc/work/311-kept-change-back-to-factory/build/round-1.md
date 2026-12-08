All ten requirements are built and left uncommitted. One gap the spec didn't foresee: a kept change whose first landing approved itself (`Sdlc-Landed: by=auto`) gets its fix made on the rerun but still stops at `land --close`. I couldn't change that without breaking 181 R9 and a spec "Never", so it's raised as D1 below. I reran both test commands without pipes: 900 and 16 passed. My full-suite run was stopped before it finished, so I'm not claiming the whole suite passes; the factory's gate runs it next.

**Plan:** `plan.md` is written, and updated where the build departed from it. `cmd_land_close()` is left unchanged and the R7 test begins its first train by person (D1).

**Slices built, all in `landing.py` unless noted:**
1. **`land_reviews()`:** the reply parsing moved out of `land_verdict()`, with behaviour and problem order unchanged.
2. **`kept_at_landing()` and `_fix_tried()`:** read the newest landing round that has a reply. They return the kept lines, a one-line offer joined by `; `, and whether a fix was already tried (the round has its own ask and an earlier round kept something). Tests R1 and R2.
3. **Ejection wording (R5):** a kept round now says to rerun `/sdlc-factory:land <NNN>` and answer `yes, with a change`. Once a fix has been tried it says `ship it by hand with /sdlc:ship <NNN>`. Both keep `kept <n> change`, so the existing train tests still hold. Every other stop is pinned as unchanged (R6).
4. **Signal, exclusion and preview (R3, R4):**
   - `kept` is added to `SIGNAL_KINDS` after `fixed`.
   - An untried kept change is a `kept` signal, so its batch is never clear; a tried one is excluded.
   - Each `land-check` entry now carries `kept`, and the preview gains a "Kept by the landing review" block with the offer.
5. **`_say_fixed()` (R8):** after `land-fix --commit` amends a fix, the commit message gets `Fixed while landing (land-<k>): <words>` just before the `Sdlc-Landed:` paragraph. The message goes in on stdin, is never added twice, and an `already_made` fix adds nothing.
6. **End to end (R7):** a two-train test in `tests/test_train.py`.
7. **Skill and README (R9, R10):** Steps 1–4 of the land skill and the README's landing section. Still one WAIT, and no new rules or commands.

**Tests added and what they prove:**
- `test_kept_at_landing_reads_the_newest_answered_round` (R1)
- `test_a_fix_after_a_kept_round_counts_as_tried` (R2)
- `test_land_check_signals_or_excludes_a_kept_change` (R3)
- `test_land_shown_offers_the_kept_lines` (R4)
- `test_a_kept_landing_round_points_back_to_the_factory` (R5)
- `test_only_a_kept_change_goes_back_to_the_factory` (R6)
- `test_a_kept_change_lands_through_a_fix_at_its_next_landing` (R7)
- `test_a_landing_fix_is_said_in_the_commit` (R8)
- `test_land_sends_a_kept_change_back_to_its_builder` (R9, R10)
- `test_every_signal_has_a_kind` now reaches `kept` (R3).

**Red before green:**
- R1, R2 and R5 failed first with `NameError: land_reviews`.
- R3 failed on the missing signal while its baseline batch read clear.
- R4 failed with `KeyError: 'kept'`, R8 on the missing paragraph, R9/R10 on the missing skill and README text.
- The R7 test, run with the first train by auto, failed at close with "landed by=auto, and a fix was made while landing: the gate is the person's". That is how D1 came to light.
- The R6 pin and the extended signal-kind test were written after the code and passed first time.

**Runs:**
- `tests/test_land.py`, `tests/test_autopilot.py`, `tests/test_skills.py` and `tests/test_modules.py` together: 900 passed.
- The train's kept and fix tests in `tests/test_train.py`: 16 passed.
- ruff check and format check are clean on the changed files.
- The full `factory.py check 311` run waited 263s for a slot and was stopped at its background time limit at about 91%, with no failure shown up to then. I didn't restart it.

**`notes.md`:** two unticked lines.
- D1's close refusal.
- A rerun landed by the person still says `by=auto` in its commit, so the retrospective counts it as auto-landed.

- DECISION: [default] Leave `land --close`'s refusal of a fix under `Sdlc-Landed: by=auto` as it is, even for a kept change whose rerun the person approved? Going ahead with leaving it unless told otherwise.
  - OPTION: leave close as is — 181 R9 and the spec's "never change `Sdlc-Landed:`" both hold; a kept change whose first landing approved itself still stops at close after its fix, for `/sdlc:close <NNN>` by hand (a close, not a ship)
  - OPTION: close reads the current train's `by=person` over the commit's old `by=auto` — the rerun lands with no stop; loosens 181 R9 (`test_a_fix_already_made_is_still_a_signal` would change), and the commit still says `by=auto`
  - OPTION: the rerun rewrites `Sdlc-Landed:` to `by=person` when the train is the person's — the record tells the truth and close passes; changes a trailer the spec rules out
  - WHY: the other two each break a rule the spec or an existing test fixes, so that is the person's call; leaving it costs one hand close in the auto case and nothing to undo

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py tests/test_skills.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py tests/test_skills.py tests/test_autopilot.py
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_autopilot.py tests/test_skills.py tests/test_modules.py
$ uv run --group dev pytest -q -n 4 tests/test_train.py -k "kept or fix or reviewed_afresh or unreadable"
