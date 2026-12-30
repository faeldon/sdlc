I built change 722, and the full gate (`factory.py check 722`) passed. Nothing is committed; the work is left in the worktree for review.

Posting a review is now its own command, `sdlc.py post-review <n> --key <key>`. `review-pr` no longer takes `--post` or `--key`. No skill rule covers the new command, so Claude Code asks before a post in the modes that ask. Reading, rendering and clearing still run under `review-pr *` with no prompt.

## Slices built

1. **The command.**
   - `cli_post_review` is new in `scripts/sdlc.py`. It takes the number as an integer and needs `--key`, and calls `pull_review.review_post()` unchanged. Without `--key` it prints JSON `refusals` naming `--key` and exits 1.
   - `cli_review_pr` now holds the ref, `--render` and `--clear`, and its "name one" refusal names those three.
   - `review_post()`'s stale-key refusal now says "show it with review-pr --render first".
   - `pull_review.py`'s module docstring and `review_post()`'s docstring describe `post-review` and name both callers (R9).
2. **The skill.** Step 4 of `skills/review-pr/SKILL.md` gives the post as an inline code span, not a bash block, and says no rule of the skill grants it. It says Claude Code asks after the skill's yes, and that a refused or denied post counts as a no: clear the workspace and report nothing was posted (R5, R6). `allowed-tools` and the WAIT's question are unchanged.
3. **The docs.**
   - `docs/REFERENCE.md`'s section on `/sdlc:review-pr` says which permission modes ask and gives the one `ask` rule, `Bash(uv run --quiet --script */scripts/sdlc.py post-review *)`. Its "never offered as a permission rule by setup" now names both commands (R7, R8).
   - `docs/PROCESS.md`'s node calls `post-review`, and `docs/FEATURES.md`'s entry says Claude Code asks before the post (R11).
   - The `post-review` wording was also brought in line in a docstring in `tests/test_pull_request.py` and a comment above `PULL_REVIEW_NAMES` in `tests/test_modules.py`.

## Tests added or changed

- **`tests/test_pull_review.py`**:
  - `host.post()` now runs `post-review`; every existing posting test passes with no other change (R1).
  - `test_a_no_or_a_stale_key_posts_nothing` now checks the missing key through the new command (R2).
  - New `test_post_review_takes_a_number_never_a_path` (R2). I made it a sibling test rather than a case in `test_an_unclear_call_is_refused`, because that test accepts exit 1 as well as 2, and so can't tell argparse's refusal from a later one.
  - New `test_the_old_post_flag_posts_nothing` (R3).
- **`tests/test_skills.py`**:
  - `test_review_pr_posts_only_after_its_wait` now asserts R5.
  - New `test_no_skill_grants_the_post`, run over every skill in both plugins (R4).
  - New `test_reference_gives_the_ask_rule_for_the_post` (R7).
- **`tests/test_feature_map.py`**: `RETIRED_NAMES` gains `review-pr --post\b`, and the fixture gains a line for it (R10).
- **`tests/test_modules.py`**: the docstring test asserts `post-review <n> --key <key>` and "`cli_review_pr` and `cli_post_review`" (R9).
- **`checks.md`** (new) holds the three sections the spec names: `A refused post prompt is a no` (R6), `REFERENCE says which modes ask` (R8) and `The maps name post-review` (R11). All three exit 0, and the factory's read-only list accepts every line. My first R8 check used `sed`, which the list refuses, so I rewrote it with `grep -A12`.

## Proof each test can fail

- **R1:** I made `cli_post_review` pass the key reversed. `test_a_yes_posts_what_was_shown_and_nothing_else` failed on `assert (1 == 0)` with the stale-key refusal. My first break (calling render instead) failed on a `KeyError`, not the assertion, so I replaced it.
- **R2:** I disabled the missing-key refusal and dropped `type=int`. `test_a_no_or_a_stale_key_posts_nothing` failed on its `'--key' in …` assertion, and `test_post_review_takes_a_number_never_a_path` failed on `assert 1 == 2`.
- **R3:** this test was red on its assertion (`assert 0 == 2`) while `--post` still posted. Removing the flag turned it green.
- **R4:** I added a `post-review *` rule to the skill's `allowed-tools`. `test_no_skill_grants_the_post[sdlc:review-pr]` failed, naming the rule.
- **R5:** I moved the post into a bash block. `test_review_pr_posts_only_after_its_wait` failed on the inline-span assertion.
- **R6, R8, R11:** proved by the `checks.md` sections, so no broken run.
- **R7:** I renamed the rule in REFERENCE to `review-pr *`. `test_reference_gives_the_ask_rule_for_the_post` failed with "REFERENCE gives no ask rule for post-review".
- **R9:** the docstring test was red on its assertion ("lacks `post-review <n> --key <key>`, …") before the docstring changed.
- **R10:** `test_no_file_names_a_retired_name` was red on `skills/review-pr/SKILL.md:140: 'review-pr --post'` before the skill changed.

Every break was undone with Edit, and the tests that cover each were run green again afterwards. One exception to the tool rule: I made the help-string edit in `sdlc.py` with `sed -i ''` once. It left no stray file; every later edit used Edit.

## Docs that restate the change

I ran `git grep -n "review-pr"` over README.md, docs/, the factory README, AGENTS.md, agents/, guide/, defaults/ and templates/. Only the REFERENCE lines changed here came up, plus AGENTS.md's two lists of skills, which name no command and stay true. AGENTS.md and `docs/CONTRIBUTING.md` name no flag, so neither needed an edit.

`plan.md` is still the unfilled scaffold; I didn't write a plan. Nothing went into `notes.md`.

- PERSON: after landing, on a throwaway pull request in a test repo that lands through pull requests: in `default` mode, refuse Claude Code's prompt for `post-review` and see nothing posted, then allow it and see the review posted once. Then add the REFERENCE `ask` rule and see auto mode ask. Run by the maintainer.

## Evidence

- `uv run --group dev pytest -q tests/test_pull_review.py` on the new harness, before the code changed: 46 failed, 107 passed. `test_the_old_post_flag_posts_nothing` failed on `assert 0 == 2`.
- `pytest -q tests/test_skills.py -k "post or review_pr"`, before the code changed: red, on `post-review` missing from `sdlc.COMMANDS` and the missing prose command.
- `pytest tests/test_feature_map.py::test_no_file_names_a_retired_name tests/test_modules.py::test_the_pull_review_docstring_holds_the_rules`, before the code changed: 2 failed, on the assertions quoted above.
- `pytest -q -n 4 tests/test_pull_review.py tests/test_modules.py`, after the code: 382 passed.
- `pytest -q -n 4 tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_pull_request.py`: 1565 passed, 1 skipped.
- `pytest tests/test_pull_review.py::test_post_review_takes_a_number_never_a_path tests/test_pull_review.py::test_an_unclear_call_is_refused`: 4 passed.
- Each broken run above was run by its test's name and went red on the assertion quoted.
- Each `checks.md` block, run with `sh -ec`: exit 0. `landing.read_only_command` refused no line.
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: 537 files already formatted.
- `factory.py check 722`: the full gate ran to the plugin validation step and ended "✔ Validation passed". The earlier lines, with the test counts, were cut off by `tail`.
