I've built 499. The factory's build, seed, patch and landing questions now come as a short `question`, the full `details`, and `typed` (the answers left out of the dialog). The full gate passed: ruff, the formatter, 7537 tests passed (69 skipped) and `claude plugin validate --strict`. Everything is uncommitted; `HEAD` and the register are untouched.

## What changed

**The helpers** (`factory.py`): `dialog_answers()` orders and cuts the answers: the yes answers first, then `show the details`, then the rest. The first four go in the dialog and the rest in `typed`, and a hold's own answers stay typed. `short_question()` puts R2's lines together and `ask_fields()` returns the three keys. The long question builders are unchanged; `details` is their text up to its answers.

**The short builders:**
- `build_short()` covers the plain, spec, restart, upgraded and reask forms. Its `⚠ ` lines cover no gate, a role on Fable, a paid reask, and a restart's Fable offer (with its reasons when recommended).
- `holding.held_lines()` gives one line for each wait that holds, a line saying what the hold answer does, and one line per overlap saying whether it is in the same code.
- `seed_short()` names every id, the tier, the GitHub issue, the worktree and branch, any nit taken in beyond the group, and the setup command.
- `patch_short()` names the round and the answer ids it builds.
- `landing.land_short()` gives each change's signals on one line, an ungated tip, and the skills' cases' ceiling.
- `cmd_start()`, `cmd_seed_start()` and `cmd_land_check()` emit `details`, `question` and `typed`, all null when the command refuses.

A plain build now reads:
```
Yes builds 008-reopen-drafts in the factory: the builder plans and builds it, reviewers check it, and it is left uncommitted for you to land.
⚠ No gate configured: nothing checks a build before its reviewers read it.
Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)
```

**Skills and docs:**
- **Skills:** the build and land WAITs now quote the short form and keep the details' fullest form. They say `show the details` prints the details and asks the same dialog again, and that an answer in `typed`, typed, is taken.
- **Docs:** the factory README has the one paragraph on the shape (R9), and four of its "the question names" sentences now say the details name it. AGENTS.md's skills invariant gained one clause.

## Tests
- **Moved goldens:** the existing goldens now check `details` instead of `question`, across `test_factory_depth`, `test_factory_seed`, `test_holding`, `test_patch_round`, `test_land` and `test_factory_agent`. Their expected strings lost their ` (answers)` tail; the new file checks the answers for every form.
- **New file**, `tests/test_short_questions.py` (89 tests over 21 forms):
  - R1: `details` is the long text, byte for byte.
  - R2: every line of the short form has its place, and metrics reads it as a question.
  - R5: R5's four points, plus the cases the spec names.
  - R3: real `start` on a fully configured base, and a Tier 2 seed: none of the run's terms, at most 70 words.
  - R4: each fact appears in the short form.
  - A few `start` runs done for real.
- **R6:** `test_show_the_details_is_never_the_approval`, for a build and a landing.
- **R7:** `test_the_seeds_shown_names_its_inputs_never_its_question`.
- **R8, R9:** two `checks.md` sections; both blocks exit 0.

Each requirement's test went red on its assertion when I broke the code, and green again once I put it back:
- **R1:** `ask_fields` returned the whole long text as `details`; the details test failed on the trailing answers.
- **R2:** I stopped the `Also, typed:` line being written; the shape test failed. It first went red on an `IndexError`, so I tightened the test until it failed on its assertion.
- **R3:** I added the gate command to the build's opening line; the R3 build test failed on `'./check.sh' not in …`.
- **R4:** `held_lines()` returned nothing; the facts test failed for both held forms.
- **R5:** I moved `show the details` to the end; the four-answers test failed on the order.
- **R6:** I added `show` to `APPROVE_RE` in metrics; `_reply('show the details')` read as `approve`.
- **R7:** I added a hash of the question to `shown`; the keys test failed.

## Decisions for you
- **Edited test:** `test_every_gate_offers_two_to_four_answers` in `test_skills.py` treated every backticked `…?` as a question with no answers. It now passes over the three details quotes (`DETAILS_QUOTES`), since no dialog asks them. The spec only expected the two skill-quote tests to change, so this edit is beyond it.
- **What a plain build's dialog keeps:** under R5's rule a plain build's dialog still holds four answers, `no` included. Only the forms with more answers lose `no` to `typed`, which is narrower than the spec's summary that `no` leaves the build dialog. I followed the rule. Under a hold, `change the reviewers or rounds` (and on a spec draft, `revise a requirement`) can move to `typed` the same way.
- **Two test-only fallbacks:** `land_short()` reads `cases.get("cap_usd")` because an autopilot test stubs cases without it. The landing quote test gives its entry `signals=[]`.

plan.md now says where R7's test lives and why the answers-count test changed; nothing is left in notes.md.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 499
$ uv run --group dev pytest -q -n 1 tests/test_short_questions.py
$ uv run --group dev pytest -q -p no:xdist tests/test_feature_map.py
$ uv run --group dev ruff format --check . && uv run --group dev ruff check .
$ for s in build land; do f=plugins/factory/skills/$s/SKILL.md; tr -s '[:space:]' ' ' < "$f" | grep -qF '**`show the details`**, chosen or typed (in Other or in the text fallback), prints' && tr -s '[:space:]' ' ' < "$f" | grep -qF '`details` whole, exactly as printed, then asks the same dialog again' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'It writes nothing and approves nothing.' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'typed, is taken as that answer' && grep -qF '> `Approve, on the full terms show the details prints? (yes' "$f" || exit 1; done
$ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**Short questions, the full terms one answer away.**' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'Your yes approves the details whether or not you opened them.' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'on `typed`, and still taken when typed' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the dialog offers `show the details`, which prints them and asks again'
$ ! git grep -nF -e "(yes / change the reviewers or rounds / no)" -e "(yes / yes, with a change / leave one out / no)" -e "(yes / edit the intent / change the tier / no)" -e "(yes / yes, <words> / no)" -- README.md docs plugins/factory/README.md AGENTS.md plugins/factory/skills
```
