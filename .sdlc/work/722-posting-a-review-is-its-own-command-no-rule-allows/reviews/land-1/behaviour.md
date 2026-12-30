VERDICT: PASS

## Notes

- **`## A refused post prompt is a no`:** I expect it to pass. I ran its three greps and each matched, so Step 4 has the literal command and both lines on a refused prompt.
- **`## REFERENCE says which modes ask`:** I expect it to pass. `acceptEdits`, `dontAsk`, `bypassPermissions` and `auto` each matched in backticks within 12 lines of the anchor. The plain `post-review` the check actually greps for matches on 2 lines. My own loop looked for `` `post-review` `` in backticks, and the text doesn't write it that way, so its MISS was my mistake, not a failure.
- **`## The maps name post-review`:** I expect it to pass. Both greps matched, in `docs/PROCESS.md`'s node and `docs/FEATURES.md`'s entry.
- I ran none of the `checks.md` sections as written.

## Evidence

- **Gate:** `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, exit 0). I didn't rerun it.
- **Post with no key:** `sdlc.py post-review 12` printed JSON `refusals` that names `--key`, and the exit was 1.
- **Non-integer number:** `post-review ../../x --key k` was refused by argparse with `invalid int value`.
- **Old flag:** `review-pr --post 12 --key abc` failed with `unrecognized arguments: --post --key abc`. Nothing was posted.
- **`review-pr` with no ref:** its refusal reads "name one: a pull request to read, --render or --clear".
- **Skill text:** `skills/review-pr/SKILL.md` names `post-review` only at lines 138 and 141, which are prose after the WAIT.
- **Posting tests:** the `post`, `key` and `unclear` tests in `tests/test_pull_review.py` gave 10 passed.
