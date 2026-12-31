I built all of 795, test first, and left it uncommitted (`HEAD` is still `332fcbe7`). The full gate is green: `factory.py check 795` passed and a second run did nothing because the code had already passed. I raised one default decision, about the R14 check, below.

## What was built

1. **The passage and its check (R1–R6).** In `scripts/sdlc.py`, `guide_passage(root)` gives `present`, `target`, `declined` and `text`, reading only files. The other pieces are the `GUIDE_PASSAGE` text, the import reader `_guide_imports()`, the boolean `[docs] guide_passage` key (default true), `_policy_doc()` split out of `_resolve_docs()`, and the key added to `config`'s `docs` JSON.
2. **Readiness and the fixture (R7, R11).** There is a new `passage` item after `context`, plus a top-level `passage` object. `complete` stays false while the item is `missing`. The `set-up` fixture's `AGENTS.md` now holds the passage.
3. **Nudge, uninstall, commits (R8–R10).** `passage_unasked()` joins the nudge's rule and `readiness` reads it too, so the two share one rule in code. The three docstrings name it. Uninstall now lists the passage's lines, and `setup_writable()` includes the passage's target.
4. **The prose (R12–R15).** `skills/setup/drafts.md` gets Step 2's question and Step 3's draft, `docs/REFERENCE.md` gets *The guide passage*, this repo's `AGENTS.md` gets the passage, and `docs/FEATURES.md` gets a `guide passage` entry. `setup/SKILL.md` gained no line.

I also made three edits the spec didn't list:
- **Test fixture:** the `repo` fixture in `test_setup_lifecycle.py` now has a guide holding the passage. Without it, the two existing nudge tests (land, direct) expect no nudge and would fail.
- **Setup record:** I reran `sdlc.py record`, which adds the one line `docs.guide_passage` to `.sdlc/setup.json`. Without it, `test_this_repos_setup_record_is_current` fails on the new key.
- **Plan:** `plan.md` was an unfilled scaffold; it is now filled in briefly.

## Each requirement's broken run

Each break was undone with Edit and the test run green again.
- **R1:** I added a `_git(root, "rev-parse", "HEAD")` call to `guide_passage()`. `test_the_passage_check_reads_files_alone` went red on its "guide_passage ran" assertion.
- **R2:** I stopped reading imports in place of an import-only file. The table still passed, because its `.claude/` import lands on `AGENTS.md`, which is read anyway. I added the row "an import of a file no session loads by name" (`@docs/GUIDE.md`), which then went red (`None == 'docs/GUIDE.md'`). Separately, I let imports outside the repo through, and the "outside the repo" and "absolute import" rows went red.
- **R3:** I dropped the policy step. `test_the_passage_goes_in_the_file_that_holds_the_guide[the policy before AGENTS.md]` went red (`AGENTS.md` instead of `CLAUDE.md`).
- **R4:** I filled the text with the default process path instead of the configured one. `test_the_passage_names_the_configured_process_doc` went red.
- **R5:** I hard-coded `declined` to False. `test_a_declined_passage_is_an_answer` went red.
- **R6:** I read `docs["policy"]` without `_policy_doc()`. `test_the_passage_reads_the_policy_as_config_does[AGENTS.md with no CLAUDE.md]` went red.
- **R7:** I first reported a missing passage as `ok`, and after restructuring the code I cut the `passage_unasked()` branch. `test_a_guide_without_the_passage_is_not_complete` went red both times.
- **R8:** I took `passage_unasked()` out of the nudge. `test_a_missing_passage_keeps_the_nudge_until_setup_records` went red.
- **R9:** I matched `MENTIONS_RE` alone. `test_uninstall_lists_the_passage_s_lines` went red, with the heading missing from the list.
- **R10:** I removed the target from `setup_writable()`. `test_setup_may_commit_the_passage_s_target` went red ("docs/GUIDE.md: not a path setup writes").
- **R11:** this is proved by R7's test, which asserts the fixture is complete and holds the rendered passage. `test_the_set_up_fixture_is_complete` passes.
- **R12–R15:** proved by the four `checks.md` sections. Each failed before its prose existed and passes now. All four pass the factory's read-only list.

## The lists the docs restate

I searched the docs for each rule the diff changes:
- **The nudge rule:** restated in two paragraphs of `docs/REFERENCE.md` (*After an update*, and the `.sdlc/setup.json` paragraph). Both now include the passage.
- **What setup writes:** `README.md`'s list now says setup offers the passage.
- **Uninstall's `mentions`:** `skills/uninstall/SKILL.md` now names the passage's lines.

## Left in `notes.md`

- [ ] Uninstall reads only `docs.policy` and `docs.context`, as R9 says. So a passage setup put in a guide that `CLAUDE.md` only imports (`docs/GUIDE.md`) is never listed. Also reading `guide_passage()`'s `present` would close that gap.

- DECISION: [default: spec] Write R14's check as greps of the passage's lines in `AGENTS.md`, not a run of `sdlc.py readiness`? Going ahead with the greps unless told otherwise.
  - OPTION: greps of the five rendered lines — the factory runs it with no one present; it proves the lines are there, and R4's test proves `readiness` reads such lines as present
  - OPTION: `uv run … sdlc.py readiness | grep` — exactly what the spec words; `uv` isn't on the read-only list, so a person has to run it at every landing
  - WHY: the read-only list refuses `uv`, and the two together prove the same outcome

- PERSON: run `sdlc.py run-cases` for the setup cases (a paid run) and check the `set-up` fixture still reads as complete there, the maintainer
- PERSON: run one `/sdlc:setup` by hand in a scratch repo that already has a guide file, to see Step 2's question and the diff, then run it again after a no to see it isn't asked again, the maintainer

## Evidence

- `uv run --group dev pytest -q tests/test_readiness.py -k passage` went red first (23 failed, on missing names) and is green now. With the R7 test, `tests/test_readiness.py` has 87 passed.
- `uv run --group dev pytest -q tests/test_setup_lifecycle.py` went red first (3 failed, each on its assertion) and is green now.
- The related files together (`test_readiness`, `test_setup_lifecycle`, `test_evals`, `test_update`, `test_config_resolution`, `test_factory_docs`, `test_feature_map`, `test_modules`, `test_defaults`, `test_skills`): 1541 passed.
- `uv run --quiet --script scripts/sdlc.py accept 795`: all four failed before the prose existed, and now all four exit 0, with nothing left in the tree and no warnings.
- `read_only_command` from `factory.landing`, run on each check block: all four passed (None).
- `sdlc.py readiness` here: the `passage` item is `ok`, detail `AGENTS.md`.
- `sdlc.py drift` showed `docs.guide_passage` as `new`; after `sdlc.py record`, `git diff .sdlc/setup.json` shows only that line added.
- `ruff check` and `ruff format --check` on the three changed Python files: clean.
- `factory.py check 795`: passed, ending "✔ Validation passed". The second run said "this code already passed an earlier check … nothing ran".
- `git rev-parse --short HEAD`: `332fcbe7`, unchanged.
