# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 17eb2707-79ba-4b3f-ab0e-c49d28afc992
Task: review

### Call 1

Command:
    cd .sdlc/work/693-defaults-confirmed-not-asked && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -20
Exit: 0
Stages: 0 0
Output:
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    A default is a call an agent made and built on without waiting. The retrospective of 2026-12-30
    found the person was asked about 20 of them, one question each, and kept every one (n 20), beside
    86 the approver settled and 8 the landing's yes confirmed.

    The ledgers of the changes closed since 2026-12-24 say why those 20 were asked, and what the
    answers did:

    - **A rule sends them.** The approver may not settle or carry (`- CONFIRM:`) a default about scope,
      policy or cost, nor carry any default on a change that touches a sensitive path or closes an
      issue (202). So 17 of the 20 were escalated, almost all as a scope or policy call: a skill's line
      budget raised by three lines, a test left out of a set, which release impact to propose. Two
      more were on a `- CONFIRM:` line, and were asked only because the person ran
      `/sdlc-factory:decide` for something else, and one has no line in the approver's last decision.
    - **They stop the change.** Those 20 were on 17 changes. On 10 of them the person answered nothing
    ...
    </persisted-output>

### Call 2

Command:
    git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
     plugins/factory/skills/land/SKILL.md         |   7 +-
     scripts/retro.py                             |  47 ++-
     scripts/run_records.py                       | 111 ++++++-
     tests/prompts/approve-defaults-bare.txt      |   2 +-
     tests/prompts/approve-defaults-closes.txt    |   1 -
     tests/prompts/approve-defaults-sensitive.txt |   1 -
     tests/prompts/approve-defaults.txt           |   2 +-
     tests/prompts/mend-confirm.txt               |   2 +-
     tests/test_autopilot.py                      |  12 +-
     tests/test_factory_decisions.py              | 459 +++++++++++++++++++++++++--
     tests/test_factory_gate.py                   |  19 ++
     tests/test_factory_seed.py                   |   4 +-
     tests/test_land.py                           | 208 +++++++++++-
     tests/test_prompts.py                        |  44 ++-
     tests/test_register_github.py                |   6 +-
     tests/test_retro.py                          |  72 ++++-
     tests/test_skills.py                         |  19 +-
     tests/test_train.py                          |   2 +-
     tests/test_train_lifecycle.py                |  11 +-
     30 files changed, 1328 insertions(+), 269 deletions(-)

### Call 3

Command:
    cat spec.md checks.md; head -20 build/round-1.gate.md; cat decisions.md | head -30
Exit: 0
Stages: 0 0
Output:
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    Nits taken in: 2026-12-30-47

    **Carrying a default to the landing**

    R1. `weigh_text()` offers `- CONFIRM:` on every change. If it is given sensitive paths and a `closes:` value, it still returns `common.md`'s `weigh` part. The `weigh-no-confirm` part and `no_confirm_why()` are removed. `test_weigh_offers_co

    R2. `run_state.uncarried()` no longer takes sensitive paths or `closes:`. Take a READY whose open defaults each have one `- CONFIRM:` line, on a change that touches a `[review] sensitive` path and closes an issue. It gives no problem, provi

    R3. A new `factory.unfollowed_defaults(root, folder)` lists each open default the build doesn't follow yet, in id order, as `{id, source, question}`. Such a default:
    - was raised by a role other than the builder;
    - has no unfenced `- BUILT: D<n>` line for it, either in a builder report of a loop round after the round its `source` names, or in the report of a done patch round (`built_lines()` with `done_patches()`);
    - doesn't name only builder defaults the build follows (`echoes_followed_builder()`).

    ...
    </persisted-output>

### Call 4

Command:
    sed -n 30,200p spec.md | cut -c1-600; echo ======; cat checks.md; head -20 build/round-1.gate.md
Exit: 0
Output:
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 7ff3ecbf6bc718fbf11ae84924eaf70b9603ed97
    Untracked: 2
    Changed: 0a0697c57a8c6306e04027345d2325ad99e3e264712e22318ed931d7f3fc57b1
    Build: b7422014e09ee9d1
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 525.1s, ended 2026-12-30T15:29:56Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/693-defaults-confirmed-not-asked && for f in plugins/factory/agents/approver.md plugins/factory/prompts/common.md plugins/factory/prompts/mend.md; do echo "== $f"; tr '\n' ' ' < $f | grep -oE "(Never SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it|Never settle or carry a blocking line, a default the prompt names as unfollowed|never CONFIRM on a change whose diff|never CONFIRM one: those)" ; tr -s ' \n' ' ' < $f | grep -oE "Never +SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it|Never settle or carry a blocking line, a default the prompt names as unfollowed" ; done; f=plugins/factory/skills/decide/SKILL.md; grep -cF 'argument-hint: "[NNN] [D<n>,… — a settled or carried call to answer now]"' $f; grep -cF 'factory.py ask <NNN> --take <D3,D5>' $f; grep -cF '`carried` list as' $f; grep -cF '`leave it settled`, which records nothing' $f; grep -cF 'replace its ` → settled by the approver: <reason>` with ` → decided: <answer>`' $f; grep -cF '`  - OVERTURNED: <reason>`' $f; tr -s ' \n' ' ' <$f | grep -c 'as the last indented line under it'
Exit: 0
Output:
    Never settle or carry a blocking line, a default the prompt names as unfollowed
    Never SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it
    Never settle or carry a blocking line, a default the prompt names as unfollowed
    == plugins/factory/prompts/common.md
    Never SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it
    Never settle or carry a blocking line, a default the prompt names as unfollowed
    Never SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it
    Never settle or carry a blocking line, a default the prompt names as unfollowed
    == plugins/factory/prompts/mend.md
    Never SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it
    Never settle or carry a blocking line, a default the prompt names as unfollowed
    Never SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it
    Never settle or carry a blocking line, a default the prompt names as unfollowed
    1
    1
    1
    1
    1
    1
    1

### Call 6

Command:
    grep -n "^def test.*\(unbuilt_default\|never_confirmed_at_landing\|confirm_on_a_sensitive\|carried\|take\|overturn\|behind\|landing_hashes\)" tests/test_factory_decisions.py tests/test_land.py tests/test_retro.py tests/test_train.py | cut -c1-120 | head -40
Exit: 0
Stages: 0 0 0
Output:
    tests/test_land.py:2921:def test_the_nits_taken_in_line_is_read_in_its_forms(tmp_path) -> None:
    tests/test_land.py:2927:def test_core_reads_nits_taken_in_as_the_factory_does(tmp_path) -> None:
    tests/test_land.py:2981:def test_a_landings_record_never_takes_in_a_path_outside_its_folder(tmp_path, capsys) -> None:
    tests/test_land.py:3465:def test_an_accept_is_given_the_time_its_checks_may_take(
    tests/test_land.py:4247:def test_a_carried_note_keeps_its_continuation_lines(tmp_path, capsys) -> None:
    tests/test_land.py:4624:def test_a_nit_that_cant_be_filed_is_carried_as_a_seed(tmp_path, tail, title, why) -> None:
    tests/test_land.py:5677:def test_a_far_behind_change_signals_behind(tmp_path, capsys) -> None:
    tests/test_land.py:5703:def test_the_bring_up_reads_only_how_far_behind(tmp_path, monkeypatch) -> None:
    tests/test_land.py:5719:def test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack(tmp_path, capsys):
    tests/test_land.py:5773:def test_a_far_behind_change_git_cant_bring_up_stays_in_the_train(
    tests/test_land.py:5814:def test_a_far_behind_conflict_is_reviewed_again_before_it_closes(
    tests/test_land.py:5889:def test_a_kept_far_behind_change_stops_where_it_was(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land.py:6062:def test_the_behind_bound_is_the_base_branchs(tmp_path) -> None:
    tests/test_land.py:6768:def test_a_landing_records_each_step_it_takes(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land.py:6941:def test_a_landing_holds_its_carried_seeds_bugs_and_nits(tmp_path, capsys) -> None:
    tests/test_land.py:7555:def test_a_carried_fix_it_cant_vouch_for_is_none(tmp_path, capsys, monkeypatch, vouch, ticked):
    tests/test_land.py:8000:def test_a_timed_out_probe_takes_its_children_with_it(tmp_path, monkeypatch) -> None:
    tests/test_land.py:9045:def test_the_landing_shows_an_overturned_call_with_both_calls() -> None:
    tests/test_land.py:9070:def test_land_parts_gives_each_overturned_call(tmp_path) -> None:
    tests/test_retro.py:1066:def test_retro_commit_never_takes_a_hand_edit_beside_a_file(tmp_path: Path, capsys) -> None:

### Call 7

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_factory_decisions.py::test_a_confirm_on_a_sensitive_change_is_carried tests/test_factory_decisions.py::test_a_confirm_for_an_unfollowed_default_is_uncarried tests/test_factory_decisions.py::test_ask_takes_a_settled_or_carried_call_back tests/test_factory_decisions.py::test_a_change_whose_only_open_line_is_carried_says_ship tests/test_factory_decisions.py::test_an_overturned_call_is_unbuilt_until_a_patch_round_builds_it tests/test_land.py::test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing tests/test_land.py::test_the_landing_shows_an_overturned_call_with_both_calls tests/test_land.py::test_the_bring_up_reads_only_how_far_behind tests/test_land.py::test_carried_defaults_keep_the_gate_the_persons 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........                                                                [100%]
    9 passed in 16.41s

