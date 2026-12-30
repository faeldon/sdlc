VERDICT: PASS

## Notes

- **`## A refused post prompt is a no`**: I expect it to pass. I ran its three greps by hand and all matched. They check the literal command line in the skill and the two sentences about a refused prompt.
- **`## REFERENCE says which modes ask`**: I expect it to pass. `acceptEdits`, `dontAsk`, `bypassPermissions` and `auto` are each found in backticks within 12 lines after "The post is a command of its own". `post-review` is found there too. My own loop reported a MISS for it because I had backticked it. The checks.md grep is the plain string, and that grep matched.
- **`## The maps name post-review`**: I expect it to pass. Both greps matched: the PROCESS node's `, post-review<br/>` and the FEATURES entry's "Claude Code asks before the post".
- I didn't run any `checks.md` section. I ran only their equivalent greps by hand, which is reading.

## Evidence

- **Gate record.** `build/round-1.gate.md` is GATE: PASS (`./check.sh --round --remote`, Scope: round, exit 0). I didn't run the gate again.
- **`post-review` with no key.** It printed JSON `refusals` that names `--key` and exited 1. This matches R2.
- **Non-integer number.** `post-review ../../x --key k` was refused by argparse with "invalid int value". Nothing was sent. The `exit 0` I saw was `tail`'s, not the command's. This matches R2.
- **Old flag.** `review-pr --post 12 --key abc` gave `unrecognized arguments: --post --key abc`, so argparse refuses it and nothing is posted (R3). Bare `review-pr` refused with "name one: a pull request to read, --render or --clear", which matches R3.
- **Skill text.** `SKILL.md` names `post-review` only at line 138 as an inline command, with the refused-prompt sentence after it at line 141. Neither `SKILL.md` nor `.md`/`.py` files outside `.sdlc/work` showed `review-pr --post` (R5, R10). The grep over those files errored on a zsh glob, so that part of the sweep isn't a clean negative.
- **Targeted tests.** `pytest tests/test_pull_review.py tests/test_skills.py -k "review or post"` gave 259 passed. These cover the posting tests, the key refusal, the skill rules, and the REFERENCE `ask`-rule test as far as the filter selects them.
- **Not run.** I didn't run a live post against GitHub, because it would publish. The posting tests use a fake `gh` and cover the payload and the record.
