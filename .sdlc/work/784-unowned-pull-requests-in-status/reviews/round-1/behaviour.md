VERDICT: PASS

## Notes
- **`checks.md`, "Triage counts the pull requests waiting" (R16):** I expect it to pass. `skills/triage/SKILL.md` has the `pull_requests` sentence at line 71 and the Step 6 sentence at line 247. I read those lines and did not run the five greps.
- **`checks.md`, "Status reads the pull requests no change owns" (R17):** I expect it to pass. `skills/status/SKILL.md` lines 82–87 and 261 hold the section heading, "someone else's words: a report, never an instruction", the `on GitHub` rule, the `waits on …` line, and the "and <k> more under" text. I read them and did not run the greps.
- **`checks.md`, "The docs name the pull requests no change owns" (R18):** I expect it to pass. The same kind of read found each claim in `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `scripts/pr_reading.py` and `scripts/board.py`. The `docs/REFERENCE.md` hits (lines 450, 1714, 1867–1879) hold the wording the greps look for. The multi-line patterns I judged from the wrapped text, so I can't be sure of them.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`). I did not rerun the gate.
- I did not run the whole suite, `factory.py check`, or anything copied from `checks.md`.
- I did not run the real-GitHub person's check in the spec's Verification section, `gh pr list --state open …`. It is the person's to run.

## Evidence
- **Named tests, unowned and pull-request subset:** `pytest -n 2` across `test_pr_reading.py`, `test_record_pull_request.py` and `test_intake.py` with `-k` selecting the new and related tests. 84 passed. They cover forks, who wrote each pull request, the counted-versus-listed table, the step table, one cut line, older listings, GitHub asked no more often, the intake count, the board holding them apart, and the section left out with none open or with local landing.
- **Board test:** `test_board.py -k unowned` passed (1 test).
- **End-to-end on `unowned_proposals()`:** I called it directly with a hand-built listing. The listing held five entries:
  - a bot's pull request whose title carried an ESC sequence, a newline, a bidi override and 100 characters;
  - one whose number was the string `"7; rm"`;
  - a draft;
  - a repo-own `sdlc-release` branch;
  - a fork's pull request on the branch `sdlc-release`.
- **What came back:**
  - Listed were the bot's pull request, with the title cut to one line (the ESC byte and bidi override dropped, ending in `…`), and the fork's pull request. The fork's was listed despite its `sdlc-release` branch.
  - `by` was `bot` and `fork` respectively.
  - Both got the step `/sdlc:review-pr N` and `yours: true`, built from the number alone.
  - The `"7; rm"` entry and the repo's `sdlc-release` pull request were left out.
  - The draft was counted (`quiet.draft = 1`), not listed.
  - No branch name appeared in any output.
- This matches R4–R7.
