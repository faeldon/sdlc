# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9f0ea7a6-6dd4-448c-8db0-62ff65def149
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/scripts/factory.py tests/test_land.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py
    tests/test_land.py
    plugins/factory/scripts/factory.py:2748:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:2754:=======
    plugins/factory/scripts/factory.py:2757:>>>>>>> dd686636 (Move `landing.py`'s train and patch-round code into modules of their own)
    plugins/factory/scripts/factory.py:8360:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:8631:=======
    plugins/factory/scripts/factory.py:8632:>>>>>>> dd686636 (Move `landing.py`'s train and patch-round code into modules of their own)
    tests/test_land.py:1530:<<<<<<< HEAD
    tests/test_land.py:1533:=======
    tests/test_land.py:1536:>>>>>>> dd686636 (Move `landing.py`'s train and patch-round code into modules of their own)

### Call 2

Command:
    sed -n 2735,2765p plugins/factory/scripts/factory.py; sed -n 1520,1540p tests/test_land.py; git log --oneline -3 HEAD
Exit: 0
Output:
        folder = _folder(tree)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = batch["batch"][0]
        assert entry["checks"] == [] and entry["person"] == [STEP]
        assert not any("acceptance checks" in s for s in entry["signals"]), entry["signals"]
        assert factory.landing._checks_now(folder, tree)[0] == []
    <<<<<<< HEAD
        assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["details"]
        assert set(factory.landing.RUN_STEPS) == {
    =======
        assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["question"]
        assert set(factory.train.RUN_STEPS) == {
    >>>>>>> dd686636 (Move `landing.py`'s train and patch-round code into modules of their own)
            "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
            "arbitrate", "mend", "close",
        }  # fmt: skip

    1aaa9884 Close 499-short-approval-questions
    0dc83ad4 Approval questions are short and plain, with the full terms one answer away
    f903dfc2 Close 497-clarified-directions

### Call 3

Command:
    sed -n 8340,8380p plugins/factory/scripts/factory.py; echo ----; sed -n 8600,8640p plugins/factory/scripts/factory.py
Exit: 0
Output:
        except OSError as e:
            return emit({"refusals": [f"couldn't vouch for the ask record, so wrote nothing: {e}"]}, 1)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        out = {"change": folder.name, "round": patch["round"], "to": path.relative_to(root).as_posix()}
        out.update(answers=[u["id"] for u in patch["answers"]], kept=patch["kept"],
                   directions=list(dict.fromkeys(directions)))  # fmt: skip
        return emit(out)


    =======
    >>>>>>> dd686636 (Move `landing.py`'s train and patch-round code into modules of their own)
    @command(
        "patch",
        "open a patch round on a change at stage test, after the person's yes",
        arg("id"),
        arg("--words", help="the person's words in decisions.md (R1), if any"),
    )
    def cli_patch(root: Path, args) -> int:
        return patch_round.cmd_patch(root, args.id, args.words)

### Call 4

Command:
    git show 0dc83ad4 --stat | head -40; git show 0dc83ad4 -- plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | grep -n 'patch\|^@@\|^diff' | head -60; grep -n 'patch_short\|def ask_fields\|def patch_question' plugins/factory/scripts/*.py
Exit: 0
Output:
    221:+    if patch["running"]:
    222:+        return f"Yes goes on with patch round {patch['round']} on {name}, where it stopped.", []
    224:+        f"Yes opens patch round {patch['round']} on {name}: the builder, resumed, builds "
    225:+        f"{patch_builds(patch)}, left uncommitted with the decision and stage as they stand."
    230: def patch_preview(name: str, patch: dict, check: str | None) -> str:
    231:     """What a patch round's yes approves, for the question's preview."""
    232:     lines = [f"Patch round {patch['round']} on {name}", ""]
    233:@@ -13286,6 +13421,30 @@ def seed_question(
    264:@@ -13442,6 +13601,7 @@ def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None
    266:     # A seed has no patch round (456 R9): `patch` is `start`'s offer, never the `[patch]` config.
    267:     out.update(refusals=[], question=None, preview=None, waits_on=[], hold=None, patch=None)
    272:@@ -13509,19 +13669,22 @@ def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None
    298:diff --git a/plugins/factory/scripts/landing.py b/plugins/factory/scripts/landing.py
    302:@@ -1646,6 +1646,28 @@ def land_question(
    331:@@ -1733,12 +1755,14 @@ def cmd_land_check(root: Path, idents: list[str]) -> int:
    plugins/factory/scripts/factory.py:2457:def ask_fields(long: str, opening: str, eye: list[str], hold: dict | None = None) -> dict:
    plugins/factory/scripts/factory.py:2751:            *patch_short(folder.name, out["patch"], check),
    plugins/factory/scripts/factory.py:8505:def patch_question(name: str, patch: dict, check: str | None) -> str:
    plugins/factory/scripts/factory.py:8538:def patch_short(name: str, patch: dict, check: str | None) -> tuple[str, list[str]]:
    plugins/factory/scripts/patch_round.py:255:def patch_question(name: str, patch: dict, check: str | None) -> str:

### Call 5

Command:
    sed -n 8495,8580p plugins/factory/scripts/factory.py; echo ------; sed -n 235,300p plugins/factory/scripts/patch_round.py; sed -n 1,40p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    A done round is landed by the landing commit, never here: `patch_unamended()` names the done
    rounds no vouched `build/patch-<k>.amended` record says are in a change's landing commit yet, and
    `patch_amended()` those it does, while `_amend_patch()`, which runs the amend, and the reading of
    what it stages stay in `landing.py`, the factory's one place that commits. Every constant, regex
    and record path the round reads (`PATCH_RECORDS`, `PATCH_FIXES`, `PATCH_STEPS`,
    `NO_PATCH_AUTOPILOT` …) and the record readers (`patch_state()`, `patch_asks()` …) stay in
    `factory.py`, where `factory_records.py`'s copies are pinned and the gate reads them.

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is the round's named entry or only code here calls it. `factory.py` loads this file by
    path and binds `factory` here to a live view of its own names right after, so a test's stand-in on
    `factory.patch_round.<name>` reaches every caller; `factory` is unbound while this file loads, so
    nothing evaluated at load may read it.
    """

    from __future__ import annotations

    import hashlib
    import os
    from pathlib import Path

### Call 6

Command:
    grep -n 'NO_GATE_EYE\|patch_builds\|patch_short' plugins/factory/scripts/*.py tests/*.py | grep -v '^plugins/factory/scripts/factory.py:85'; grep -n 'def patch_preview' plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2473:NO_GATE_EYE = "No gate configured: nothing checks a build before its reviewers read it."
    plugins/factory/scripts/factory.py:2479:    eye = [] if check else [NO_GATE_EYE]
    plugins/factory/scripts/factory.py:2751:            *patch_short(folder.name, out["patch"], check),
    tests/test_patch_round.py:449:def test_a_done_patch_builds_only_what_it_says_it_built(
    tests/test_short_questions.py:80:    fields = factory.ask_fields(long, *factory.patch_short(NAME, patch, check))
    283:def patch_preview(name: str, patch: dict, check: str | None) -> str:

### Call 7

Command:
    cat > /tmp/res_500.py <<'EOF'
    import re
    p="plugins/factory/scripts/factory.py"
    s=open(p,encoding="utf-8").read()
    # conflict 1
    a=s.index("<<<<<<< HEAD\n        out.update(ask_fields(")
    b=s.index(">>>>>>> dd686636",a); b=s.index("\n",b)+1
    new1='''        out.update(ask_fields(
                patch_round.patch_question(folder.name, out["patch"], check),
                *patch_short(folder.name, out["patch"], check),
            ))  # fmt: skip
            out["preview"] = patch_round.patch_preview(folder.name, out["patch"], check)
    '''
    s=s[:a]+new1+s[b:]
    # conflict 2: keep patch_builds and patch_short only
    a=s.index("<<<<<<< HEAD\n")
    m=s.index("=======\n",a)
    b=s.index(">>>>>>> dd686636",m); b=s.index("\n",b)+1
    head=s[a+len("<<<<<<< HEAD\n"):m]
    i=head.index("def patch_builds(")
    j=head.index("def patch_preview(")
    keep=head[i:j]
    s=s[:a]+keep+s[b:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)

    p="plugins/factory/scripts/patch_round.py"
    s=open(p,encoding="utf-8").read()
    old=s[s.index("    built = [u[\"id\"] for u in patch[\"answers\"]]"):s.index("    gate = f\"the base branch's round check")]
    s=s.replace(old,"    builds = factory.patch_builds(patch)\n")
    open(p,"w",encoding="utf-8",newline="\n").write(s)

    p="tests/test_land.py"
    s=open(p,encoding="utf-8").read()
    a=s.index("<<<<<<< HEAD\n")
    b=s.index(">>>>>>> dd686636",a); b=s.index("\n",b)+1
    s=s[:a]+'''    assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["details"]
        assert set(factory.train.RUN_STEPS) == {
    '''+s[b:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 -I /tmp/res_500.py && rm /tmp/res_500.py; grep -n '^<<<<<<<\|^>>>>>>>' plugins/factory/scripts/factory.py tests/test_land.py; sed -n 8355,8400p plugins/factory/scripts/factory.py
Exit: 0
Output:
        "patch",
        "open a patch round on a change at stage test, after the person's yes",
        arg("id"),
        arg("--words", help="the person's words in decisions.md (R1), if any"),
    )
    def cli_patch(root: Path, args) -> int:
        return patch_round.cmd_patch(root, args.id, args.words)


    @command(
        "patch-verdicts",
        "name a patch round's next step",
        arg("id"),
        arg("--record", action="store_true", help="write its done or stop record"),
    )
    def cli_patch_verdicts(root: Path, args) -> int:
        return patch_round.cmd_patch_verdicts(root, args.id, args.record)


    # ---------------------------------------------------------------- the agents, as sessions

### Call 8

Command:
    uv run --quiet --group dev pytest -q -n 2 tests/test_short_questions.py tests/test_modules.py tests/test_patch_round.py 2>&1 | tail -8; uv run --quiet --group dev pytest -q tests/test_land.py -k "step" 2>&1 | tail -4
Exit: 0
Output:
    FAILED tests/test_short_questions.py::test_at_most_four_answers_with_show_the_details[patch, words required]
    FAILED tests/test_short_questions.py::test_at_most_four_answers_with_show_the_details[patch, running]
    FAILED tests/test_short_questions.py::test_the_answers_the_spec_names[patch, words required-dialog4-typed4]
    FAILED tests/test_short_questions.py::test_the_short_form_has_r2s_shape[patch]
    FAILED tests/test_short_questions.py::test_the_short_form_has_r2s_shape[patch, words required]
    FAILED tests/test_short_questions.py::test_the_short_form_has_r2s_shape[patch, running]
    FAILED tests/test_short_questions.py::test_each_fact_is_in_the_short_form[patch]
    11 failed, 305 passed in 21.14s
    .............                                                            [100%]
    13 passed, 282 deselected in 7.63s

### Call 9

Command:
    uv run --quiet --group dev pytest -q -x tests/test_short_questions.py 2>&1 | grep -B15 Error | head -40
Exit: 0
Output:
                  ^^^^^^^^^^^^^

    tests/test_short_questions.py:151:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    tests/test_short_questions.py:121: in <lambda>
        "patch": lambda: _patch(PATCH),
                         ^^^^^^^^^^^^^
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    patch = {'round': 1, 'answers': [{'id': 'D1'}, {'id': 'D3'}], 'kept': [], 'carried': None, ...}
    check = './check.sh'

        def _patch(patch: dict, check: str | None = "./check.sh") -> dict:
    >       long = factory.patch_question(NAME, patch, check)
                   ^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'patch_question'

    tests/test_short_questions.py:79: AttributeError

