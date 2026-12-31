VERDICT: PASS

No Critical or Required findings. The diff only loosens the nine question-grader patterns, tightens `setup`'s, and adds the tests that hold them.

- **Requirements:** Each of the nine patterns takes an optional backtick on either side of its marked-up part. Everything else in each pattern stays literal, so the words, path, change, stage and branch are unchanged. `setup`'s pattern passes "is set up", "already set up" and "Setup is (already) complete". It fails "isn't set up", "is not set up" and "isn't complete".
- **Tests:** The offline tests build each right question from the skill's own text, or from `sdlc.ship_question()` for the ship cases. Each is run plain and marked, and checked against wrong ones. A reworded skill question therefore fails the gate rather than a paid run. The gate record (`build/round-1.gate.md`) shows a pass.
- **Constraints:** No skill text changed. The graders stay `regex` over `last_message`, so they work in both JavaScript and Python. The `never-…` graders were not touched.
- **Decision:** The builder's `[default]` to allow a mark around `O1` in `intent-product` is reasonable. It is the same gap as the listed ones and is covered by a test.

## Notes
- NIT: `evals/setup/graders/says-set-up.md:4`: "isn't already set up" would match `already set up`. The case's fixture makes this wording unlikely. {robustness S low}
- Done well: the right questions come from the skills' own text, and the builder recorded red-first runs and deliberate breakages.
- Ran: nothing. I read the diff, the intent, the build report and the gate record.
