# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c58aef68-7b6b-4d47-9d4e-f2d61e1bf85f
Task: review

### Call 1

Command:
    D=.sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof; ls -R $D; git log --oneline -8; git diff --stat $(git merge-base HEAD main)
Exit: 0
Output:
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    step.md
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading
    889628c1 A missing serves: line, the tracker's refusal and a command written message-first each read one way
    73f081ee Close 416-train-tests-build-each-setup-once
    0d43c04c The train tests build each setup once
    e7435448 Close 415-landing-follow-ups-ignore-retry-and-behind
    f43f6039 Three landing follow-ups: the staleness signal honours the base's ignore, a retried fix keeps its note, a far-behind change is brought up to date once
     plugins/factory/agents/arbiter.md  |  4 +-
     plugins/factory/scripts/factory.py | 34 ++++++++++------
     plugins/factory/scripts/landing.py | 82 +++++++++++++++++++++++++++-----------
     tests/test_factory_gate.py         | 20 ++++++++++
     tests/test_land.py                 | 78 ++++++++++++++++++++++++++++++++++++
     tests/test_skills.py               | 10 +++++
     6 files changed, 192 insertions(+), 36 deletions(-)

### Call 2

Command:
    D=.sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof; cat $D/intent.md $D/decisions.md $D/plan.md $D/build/round-1.gate.md $D/build/round-1.md; ls $D/checks.md
Exit: 1
Output:
    - that the recorded undo is `sdlc.py base`'s own `reset --keep`, which refuses when the base and the uncommitted work edited the same file. The crash test therefore moves the base by commits that touch only other files.

    Nothing was left in `notes.md`.

    - DECISION: [default] When a far-behind change had no landing commit before its move (the usual case: fast-forwarded with its work uncommitted), an ejection or stop puts it back at its landing commit on the base it was moved to, and `--stop
      - OPTION: keep the change at its landing commit and show the move's undo — no work is put at risk; the branch stays on the newer base
      - OPTION: always reset to the commit from before the move — matches the intent's wording, but a `reset --keep` back to the old commit would take the landing commit's work out of the tree
      - WHY: before its move, such a change had no commit holding its work, so the reset the intent describes would drop that work from the tree

    - UNTESTABLE: none

    ## Evidence

    ```
    $ uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_factory_gate.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/landi
    $ uv run --group dev pytest -q tests/test_factory_gate.py tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores tests/test_land.py::test_a_begin_killed_af
    $ uv run --group dev pytest -q tests/test_land.py -k "behind or stop or eject or put_back or accept or begin or ignore or digest"
    $ uv run --group dev pytest -q tests/test_train.py -k "stop or eject or begin or put_back"
    ```
    ls: .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof/checks.md: No such file or directory

### Call 3

Command:
    git diff $(git merge-base HEAD main)
Exit: 0
Output:
    index 0085a7b3..4c770d91 100644
    --- a/tests/test_skills.py
    +++ b/tests/test_skills.py
    @@ -2134,6 +2134,16 @@ def test_the_approver_raises_a_look_only_for_what_no_one_approved() -> None:
         assert "`- ESCALATED: look: <what to look at> — <why>`" in flat


    +def test_the_arbiter_counts_a_checks_md_proof() -> None:
    +    """422: a requirement only a revert could fail, proved by a `checks.md` check, is not "no
    +    test" to the arbiter either: its brief carries the clause in the code reviewer's and the
    +    approver's words."""
    +    clause = "nor a `checks.md` check that proves it (only a revert could fail it)"
    +    for agent in ("reviewer-code", "approver", "arbiter"):
    +        flat = " ".join((FACTORY / "agents" / f"{agent}.md").read_text("utf-8").split())
    +        assert clause in flat, agent
    +
    +
     def test_decide_names_what_a_look_asks_to_see() -> None:
         """182: decide's look question names the look's target and says what each answer records."""
         flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())

### Call 4

Command:
    grep -n '"relanded"\|\["pre"\]\|get("pre")' plugins/factory/scripts/landing.py; sed -n 3318,3372p plugins/factory/scripts/landing.py
Exit: 75
Output:
    422-landing-robustness-undo-first-ignored-digest-checks-proof: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 5

Command:
    grep -n '"relanded"\|\["pre"\]\|get("pre")' plugins/factory/scripts/landing.py
Exit: 0
Output:
    2062:    out["pre"] = pre
    2768:    if not named or named[0].get("by") != "person" or not named[1].get("relanded"):
    3340:                          "relanded": _landing_commit(Path(r["worktree"]), r["change"]) is not None,
    3417:    if moved.get("from") and moved.get("state") != "refused" and mine.get("relanded"):
    3419:    return mine.get("pre")
    3577:        if mine.get("pre") is None:
    3578:            mine["pre"] = head
    3648:        if tree is None or not state["changes"][other].get("pre") or factory._rebasing(tree):
    3915:    if mine.get("pre"):
    3950:        if mine.get("pre"):
    4475:    kept, pre = mine.get("conflict") or {}, mine.get("pre")

### Call 6

Command:
    sed -n 3905,3968p plugins/factory/scripts/landing.py; sed -n 3565,3585p plugins/factory/scripts/landing.py; grep -n '_put_back(' plugins/factory/scripts/landing.py
Exit: 75
Output:
    422-landing-robustness-undo-first-ignored-digest-checks-proof: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 7

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 9.24s

