# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e1c95fa5-30ca-40f2-bcd0-039d5be750fe
Task: review

### Call 1

Command:
    ls .sdlc/work/614-train-patches-faults-together .sdlc/work/614-train-patches-faults-together/build; cat .sdlc/work/614-train-patches-faults-together/build/round-2.gate.md | head -40; git status --short | head; cat .sdlc/work/614-train-patches-faults-together/checks.md
Exit: 0
Output:
    ## The build skill reports the landing facts

    R17: the build skill's two handbacks report the `landing` that `stage` and `patch-verdicts
    --record` print, as facts, the call left to the person; only an edit of the skill's prose could
    take it out.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "and \`landing\`, as facts (others ready or nearly, shared paths, gate time, load, queue): waiting is the person's call" && tr -s '[:space:]' ' ' < plugins/factory/ski
    ```

    ## The docs name the paired rounds

    R18: the factory README's paragraph and *Mechanism*, the land skill's `patch` step, `AGENTS.md`'s
    line, and the marshal's agent file and prompt describe the pair, its fallbacks and the two-change
    `FAULT`; only an edit of that prose could take it out.

    ```sh
    j() { tr -s '[:space:]' ' ' < "$1"; }
    j plugins/factory/README.md | grep -qF "the two are **paired rounds**: \`train --patch\` opens both" && j plugins/factory/README.md | grep -qF "takes the serial path; a stop, an ejection or \`train --stop\` ends the pair" && j plugins/facto
    ```

### Call 2

Command:
    git diff --stat | tail -5; grep -n "aside\|def test_.*red_tip\|def test_.*pair" tests/test_train.py | head -80; grep -n "def test_a_round_paired_below" -A60 tests/test_patch_round.py | head -100
Exit: 0
Stages: 0 0
Output:
    932-
    933-def test_a_reply_rewritten_after_its_record_counts_for_nothing(
    934-    tmp_path, capsys, terms, no_evidence_check
    935-) -> None:
    936-    """581 R6, R8: a train round's reply counts only as the script wrote it. A reviewer's reply
    937-    rewritten after its record (a builder turning `CHANGES` into `PASS`) reads as missing, so the
    938-    reviewer is asked again; an arbiter's `verified.md` the script didn't record, or one rewritten
    939-    after it did, is weighed by the arbiter again."""
    940-    root = _ready(tmp_path)
    941-    folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
    942-    v = _verdicts(root, capsys)
    943-    _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
    944-    assert _verdicts(root, capsys)["next"] == "arbitrate"
    945-    where = factory.patch_path(folder, 1, "reviews")
    946-    (where / "code.md").write_text("VERDICT: PASS\n", encoding="utf-8")
    947-    v = _verdicts(root, capsys)
    948-    assert (v["next"], v["missing"]) == ("check", ["code"]), v
    949-    _reviewed(root, capsys, ["code"], {"code": "src/a.py:1: say why"})
    950-    verified = where / factory.run_records.VERIFIED
    951-    verified.write_text("- DROPPED: code: src/a.py:1: say why\n", encoding="utf-8")

### Call 3

Command:
    sed -n 9237,9330p tests/test_train.py; timeout 800 uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_train.py -k "aside or pair or red_tip" tests/test_patch_round.py::test_a_round_paired_below_is_gated_at_the_tip 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
        ends = [i for i, r in enumerate(readings) if r["next"] == "patch-end"]
        assert len(ends) == 2, [(r["next"], r.get("change")) for r in readings]
        assert len(patches) == 2 and patches[1]["change"] == names[2], patches[-1:]
        at = readings.index(patches[1])
        assert [r["why"] for r in marshal.seen].count("fault") == 2, "asked about the new red"
        assert _bisect_gates(readings[ends[1] :], at - ends[1]), "the new red was bisected"
        assert not [x for x in readings if x is not patches[1] and x["next"] == "eject"]


    @needs_uv
    def test_a_red_tip_after_a_pair_runs_the_upper_round_again(tmp_path, capsys) -> None:
        """614 R9: a tip still red with a line the pair's `FAULT` quoted, after both rounds are
        amended, opens a round on the upper change for the new red at once: no marshal call, no
        bisect, and no loop halt for the paired round's ungated `- FIXED:` line; the rerun is a
        plain round, and a red after it holding the same line is bisected, never rerun again."""
    bringing up nodes...
    bringing up nodes...

    .....................                                                    [100%]
    21 passed in 68.95s (0:01:08)

### Call 4

Command:
    for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md plugins/factory/skills/land/steps.md AGENTS.md plugins/factory/agents/marshal.md plugins/factory/prompts/marshal.md; do echo "== $f"; tr -s '[:space:]' ' ' < $f | grep -oE "waiting is the person's call|as facts, as Step 4|paired rounds\*\*: .train --patch. opens both|takes the serial path; a stop, an ejection|_fault_proof\(\)|proving two changes pairs|patch-aside. \(.train --aside|patches both as paired rounds, gated once|two independent faults|Three changes, or one named twice, is refused and bisects|at most two" | sort -u | head; done
Exit: 0
Output:
    == plugins/factory/skills/build/SKILL.md
    waiting is the person's call
    == plugins/factory/skills/build/patch-round.md
    as facts, as Step 4
    == plugins/factory/README.md
    _fault_proof()
    paired rounds**: `train --patch` opens both
    takes the serial path; a stop, an ejection
    == plugins/factory/skills/land/steps.md
    patch-aside` (`train --aside
    proving two changes pairs
    == AGENTS.md
    patches both as paired rounds, gated once
    == plugins/factory/agents/marshal.md
    Three changes, or one named twice, is refused and bisects
    two independent faults
    == plugins/factory/prompts/marshal.md
    at most two
    two independent faults

