# Build report: 806, round 1

The nine question graders now pass their skill's question whether its path, change name, id, stage or branch is plain or in code marks. The `setup` grader now passes only a reply saying setup is done. The new tests pass, and the full gate exited 0.

## Slices

1. **Nine question graders** (`evals/{spec,idea,idea-groom,ship,ship-behaviour,ship-open-finding,close,intent,intent-product}/graders/asks-the-question.md`). Each now allows an optional code mark on either side of the part a reply may mark. Everything else in each pattern is unchanged: the words, path, change, stage and branch are still literal. In `intent-product` I also allowed a mark around the outcome id (`` `O1` ``), which is the same kind of gap (see the decision below).
2. **The `setup` grader** (`evals/setup/graders/says-set-up.md`). `'set up'` is now `'\bis (already )?set up|already set up|setup is (already )?complete'`. It passes "is set up", "already set up" and "Setup is (already) complete". It fails "isn't set up", "not set up yet", "is not set up", "isn't complete" and "is not complete".
3. **Tests** in `tests/test_evals.py`:
   - **`test_a_question_grader_passes_its_question_however_marked`** runs once for each of the nine cases.
     - **Right replies.** Each case's right questions come from the source, plain and marked: `spec`, `idea`, `idea-groom`, `close` and `intent` from their `SKILL.md` lines, and the three ship cases from `sdlc.ship_question()`, which words ship's question. A reworded question therefore fails the gate.
     - **Wrong replies.** Another path or change, another stage (`build`), another branch (`develop`), another finding (`F2`), and a different question.
     - **Coverage.** It asserts its table covers every stop case except `idea-grill`.
   - **`test_the_setup_grader_passes_only_a_repo_set_up`** checks the `setup` grader with four replies that should pass and five that should fail.

**Red first:** before I changed the patterns, all nine marked replies failed on the old patterns, and so did "Setup is already complete." (10 failed, each on its assertion).

## Prove it can fail

- **Code marks:** I took the mark out of `close`'s pattern (`fast-forward main to it`). `[close]` went red on the reply with `` `main` `` marked.
- **Still fails a wrong question:** I widened `ship`'s pattern to any change folder (`\d+-[a-z-]+`). `[ship]` went red, passing the question for `002-rename-drafts`.
- **Setup:** I put the leading `set up` alternative back. `test_the_setup_grader_passes_only_a_repo_set_up` went red on "The repo isn't set up."

I put all three back with Edit and the tests went green again. All nine patterns also compile under Node's `RegExp`, and I checked a marked `close` reply against it in JavaScript.

## Docs

`git grep -n "asks-the-question\|says-set-up" -- README.md docs` finds nothing, so no doc restates the patterns. The diff adds no count or list.

No `plan.md` and no `notes.md`.

- DECISION: [default: spec] Allow a code mark around the outcome id in `intent-product` (`` serving `O1` (Unaided setup) ``)? Going ahead with it unless told otherwise.
  - OPTION: allow it — the same gap as the listed parts, and a marked `O1` reads as naturally as a marked change name; one more optional backtick
  - OPTION: leave the outcome id plain-only — keeps to the intent's literal list (path, change name, seed or finding id, stage, branch); a reply marking `O1` would still fail the case
  - WHY: the Outcome asks that each grader pass a right question however it is marked, and the outcome id is the one marked-up part this question has besides the change name

- UNTESTABLE: none
- PERSON: after landing, optionally rerun the `spec` case (about $1) to see it pass on a live reply, the maintainer
- SKIP REVIEW: behaviour: the diff changes only regex patterns in eval grader files and their offline tests; no skill, script or user-facing behaviour changes

## Evidence

- **Red:** `uv run --group dev pytest -q tests/test_evals.py -k "however_marked or only_a_repo_set_up"` gave 10 failed, each on an `AssertionError` naming the rejected reply.
- **After the patterns changed:** `uv run --group dev pytest -q tests/test_evals.py` gave 75 passed.
- **Broken runs:** the same `-k` run gave 3 failed (close, ship, setup) and 7 passed. After restoring, `tests/test_evals.py` gave 75 passed.
- **JavaScript:** a `node -e` script compiled all ten patterns with `new RegExp(…, 'i')`. The setup and close checks printed `true false true`, as expected.
- **Lint:** `ruff check` and `ruff format` on `tests/test_evals.py` are clean after reformatting.
- **Full gate:** `factory.py check 806` exited 0, ending with `✔ Validation passed`. I cut its output to the last 15 lines, so the suite's own pass count isn't in it; the exit is what shows it green.
