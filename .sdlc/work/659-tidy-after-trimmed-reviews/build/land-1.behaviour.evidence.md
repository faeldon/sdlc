# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5d8840bd-8763-4260-87d8-173570e69b83
Task: land-review

### Call 1

Command:
    ls .sdlc/work/659-tidy-after-trimmed-reviews .sdlc/work/659-tidy-after-trimmed-reviews/build; cat .sdlc/work/659-tidy-after-trimmed-reviews/intent.md; git diff 8b093dd3f8c44f525928cbc19d18f020463d1e71...HEAD --stat
Exit: 0
Output:
     .../runs/land-step.md                              |    6 +
     .../runs/machine-use.jsonl                         |   80 +
     .../runs/machine-waits.jsonl                       |   13 +
     .../runs/marshal-1.checked.md                      |    5 +
     .../runs/marshal-1.md                              |   10 +
     .../runs/marshal.sessions                          |    1 +
     .../659-tidy-after-trimmed-reviews/runs/owed.md    |    5 +
     .../runs/ready-waits.jsonl                         |    2 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    6 +
     .../659-tidy-after-trimmed-reviews/runs/step.md    |    6 +
     plugins/factory/scripts/factory.py                 |   16 +-
     plugins/factory/skills/build/SKILL.md              |    9 +-
     tests/test_board.py                                |   22 +
     tests/test_factory_depth.py                        |   50 +-
     tests/test_skills.py                               |    4 +-
     tests/test_train.py                                |   95 +-
     40 files changed, 2627 insertions(+), 63 deletions(-)

### Call 2

Command:
    W=.sdlc/work/659-tidy-after-trimmed-reviews; cat $W/checks.md $W/build/round-1.gate.md; git diff 8b093dd3f8c44f525928cbc19d18f020463d1e71...HEAD -- plugins scripts tests/test_board.py tests/test_factory_depth.py tests/test_skills.py
Exit: 0
Output:
    -        assert "(or code and behaviour in up to 2 rounds, less any of behaviour its" in said, said
    +        assert "(or code and behaviour in up to 2 rounds, less the behaviour reviewer" in said, said


     def test_a_host_s_light_list_keeps_its_test_reviewer(tmp_path, capsys) -> None:
    diff --git a/tests/test_skills.py b/tests/test_skills.py
    index cc7696df..d321fc70 100644
    --- a/tests/test_skills.py
    +++ b/tests/test_skills.py
    @@ -2418,8 +2418,8 @@ def test_the_build_verifies_before_rework_and_states_its_depths() -> None:
         question = " ".join(w for w in wait.split() if w != ">")  # the quoted question, unwrapped
         assert (
             "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to "
    -        "<light rounds>, less any of <skippable> its builder's first report skips with a reason, "
    -        "plus one docs-only round when the last keeps only doc changes, when the "
    +        "<light rounds>, less the <skippable> reviewer, if its builder's first report skips it "
    +        "with a reason, plus one docs-only round when the last keeps only doc changes, when the "
             "diff touches no sensitive path), and, on a diff touching "
             "<ui paths>, the ui and ux reviewers, which start <serve>, each left out of a round "
             "whose screenshots match the base's, an arbiter weighs each "

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py::test_a_closed_landing_card_keeps_the_review_it_left_out tests/test_factory_depth.py::test_the_build_question_names_one_skippable_reviewer_singly tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths 2>&1 | tail -5; sh -e -c "$(sed -n '/^```sh/,/^```/p' .sdlc/work/659-tidy-after-trimmed-reviews/checks.md | sed '1d;$d' | head -0)"; grep -nF 'def _repo(tmp_path: Path, check: str | None = None, light: bool = True) -> Path:' tests/test_train.py; grep -nF 'n: int = 3, light: bool = True' tests/test_train.py; grep -cF 'light: bool = False) -> Path:' tests/test_train.py; git diff 8b093dd3...HEAD -- scripts | head
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 44.26s
    head: illegal line count -- 0
    829:def _repo(tmp_path: Path, check: str | None = None, light: bool = True) -> Path:
    1037:    tmp_path: Path, check: str | None = None, n: int = 3, light: bool = True
    0

