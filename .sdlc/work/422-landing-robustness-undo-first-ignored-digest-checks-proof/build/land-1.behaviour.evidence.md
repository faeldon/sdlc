# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 90b48f91-4b66-482d-bdfd-ce9bd80556b4
Task: land-review

### Call 1

Command:
    git diff 2859f9a40bb60655f033b7200f8e497f8410656f...HEAD --stat; ls .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof -R; echo $SDLC_CPUS
Exit: 0
Output:
     .../runs/step.md                                   |    6 +
     plugins/factory/agents/arbiter.md                  |    4 +-
     plugins/factory/scripts/factory.py                 |   34 +-
     plugins/factory/scripts/landing.py                 |   85 +-
     tests/test_factory_gate.py                         |   20 +
     tests/test_land.py                                 |  101 ++
     tests/test_skills.py                               |   10 +
     49 files changed, 2969 insertions(+), 36 deletions(-)
    ls: -R: No such file or directory
    .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof:
    build
    decision.md
    decisions.md
    entries.md
    findings.md
    intent.md
    plan.md
    reviews
    runs
    1

### Call 2

Command:
    git diff 2859f9a40bb60655f033b7200f8e497f8410656f...HEAD -- plugins tests
Exit: 0
Output:
    index 07a2fe71..c36d4e58 100644
    --- a/tests/test_skills.py
    +++ b/tests/test_skills.py
    @@ -2150,6 +2150,16 @@ def test_the_approver_raises_a_look_only_for_what_no_one_approved() -> None:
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

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 39.44s

### Call 4

Command:
    grep -n -A75 "^def _train_begin" plugins/factory/scripts/landing.py
Exit: 0
Output:
    3340-                          "relanded": _landing_commit(Path(r["worktree"]), r["change"]) is not None,
    3341-                          **approved[r["change"]],
    3342-                          **({"impact": given[r["change"]]} if r["change"] in given else {}),
    3343-                          **({"fix": stored[r["change"]]} if r["change"] in stored else {})}
    3344-            for r in picked
    3345-        },
    3346-        "base_tip": tip, "expected": tip, "moves": 0, "register_moves": 0, "gates": [],
    3347-        "ejections": [],
    3348-        "began": factory._utc_now(),
    3349-    }  # fmt: skip
    3350-    # Each far-behind change's undo is in the state before its branch moves (422).
    3351-    brought, left = _bring_up_behind(main, cfg, state, picked, base)
    3352-    if len(left) == len(picked):
    3353-        # Nothing moved, and no train began: the provisional state goes, logged as no train.
    3354-        if path := train_path(main):
    3355-            path.unlink(missing_ok=True)
    3356-        return factory.emit({"refusals": list(left.values())}, 1)
    3357-    # A far-behind change git couldn't bring up to date is left out from the start, as ejected
    3358-    # on a refusal: nothing was stacked or committed, so there is nothing to put back (415).
    3359-    for name, reason in left.items():

