# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 823753af-adde-4a1b-8348-71c1aef9e0f5
Task: review

### Call 1

Command:
    cat .sdlc/work/510-*/build/round-2.gate.md | head -30; ls .sdlc/work/510-*; git diff --stat $(git merge-base HEAD main) | tail -15
Exit: 0
Output:
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    build
    checks.md
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md
     AGENTS.md                            |   9 +-
     plugins/factory/README.md            |  10 +
     plugins/factory/scripts/factory.py   |   3 +-
     plugins/factory/scripts/landing.py   | 205 ++++++++++++++++++-
     plugins/factory/skills/land/SKILL.md |  35 +++-
     tests/test_autopilot.py              |   3 +-
     tests/test_land.py                   | 368 ++++++++++++++++++++++++++++++++++-
     tests/test_skills.py                 |   2 +-
     8 files changed, 610 insertions(+), 25 deletions(-)

### Call 2

Command:
    cat .sdlc/work/510-*/spec.md | head -80; cat .sdlc/work/510-*/checks.md; git diff $(git merge-base HEAD main) -- AGENTS.md; grep -n "def test.*shown\|def test_land_check_names\|def test.*gone\|def test.*lines" tests/test_land.py
Exit: 0
Output:
    @@ -556,7 +561,7 @@ Changing a skill or the script usually means satisfying these, so know them befo
       answers, publish's `no` first, only a chosen yes approves), its yes options carrying what the yes
       writes as their `preview` (cut past 40 lines to its approving part, naming where the rest is;
       the script's own text where a script renders it, as `preflight --preview`, `start`'s and
    -  `agent`'s `preview` and `land-check`'s `shown`), and as text, right after the preview's text,
    +  `agent`'s `preview` and `land-check`'s `preview`), and as text, right after the preview's text,
       where none can be shown (`test_every_wait_asks_in_a_dialog`,
       `test_every_wait_names_its_preview`); where the script gives `details` beside its `question`,
       the dialog offers `show the details`, which prints them and asks again, approving nothing;
    1016:def test_shown_notes_are_asked_shown_and_committed(tmp_path, capsys) -> None:
    1047:def test_a_shown_note_keeps_the_batch_from_passing_itself(tmp_path, capsys) -> None:
    1641:def test_land_shown_names_each_changes_impact() -> None:
    3583:def test_a_carried_note_keeps_its_continuation_lines(tmp_path, capsys) -> None:
    5205:def test_a_check_joining_lines_survives_a_rewrap(tmp_path, capsys) -> None:
    6266:def test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown(tmp_path: Path) -> None:
    6304:def test_an_unread_scope_is_shown_before_the_yes() -> None:
    7513:def test_a_broken_shown_record_is_a_warning_never_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    7579:def test_the_shown_record_keeps_each_change_until_it_is_gone(tmp_path, capsys) -> None:
    7607:def test_land_check_names_a_line_gained_between_two_questions(tmp_path, capsys) -> None:
    7730:def test_land_check_names_a_line_gone_and_one_changed(tmp_path, capsys) -> None:

### Call 3

Command:
    sed -n 7500,7580p tests/test_land.py; sed -n 7690,7860p tests/test_land.py
Exit: 0
Output:
            intent={"title": "a title"},
            impact="major",
            person=["upload the build"],
            cases={"scope": ["one"], "cap_usd": 5, "failed": [{"case": "one", "graders": []}]},
            probe="refused: the probe said no",
            deploy="make deploy",
            cleanup="make clean",
        )
        lines = factory.landing.land_blocks([entry])[0].splitlines()
        singles = [ln for ln in lines if ln.startswith("  ") and not ln.startswith("  - ")
                   and not ln.endswith(":")]  # fmt: skip
        assert [s.split(":")[0].split(" (")[0].strip() for s in singles] == [
            "Impact", "Skills' cases", "Host's probe", "Deploy after its close",
            "Cleanup after its close",
        ], singles  # fmt: skip
        items = factory.landing.block_items(lines)
        for single in singles:
            assert (None, single.strip()) in items, (single, items)
        assert ("Person's steps", "upload the build") in items, items
        assert ("Skills' cases", "failed: one") in items, items

### Call 4

Command:
    grep -n "def read_shown" -A45 plugins/factory/scripts/landing.py
Exit: 0
Output:
    982-    )  # fmt: skip
    983-    if not shaped:
    984-        return None, (
    985-            f"{LAND_SHOWN} isn't a record of what the landing showed: nothing is named as changed"
    986-        )
    987-    return record, None
    988-
    989-
    990-def shown_changes(names: list[str], blocks: list[str], record: dict | None) -> str | None:
    991-    """What changed in each change's block since its last landing question (510 R4), item by item
    992-    (`block_items()`), multiples counted: each change of `names` in order, then each of the
    993-    record's last batch it left. None when no change in `names` has an entry: a first showing."""
    994-    changes = (record or {}).get("changes") or {}
    995-    if not any(n in changes for n in names):
    996-        return None
    997-    last = record.get("batch") or []
    998-
    999-    def said(sign: str, item: tuple[str | None, str]) -> str:
    1000-        head, text = item
    1001-        return f"  {sign} {head}: {text}" if head else f"  {sign} {text}"

### Call 5

Command:
    uv run --group dev pytest -q -n 2 tests/test_land.py -k "shown or gone or two_copies or asking or changed or preview or single_line" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................                                                   [100%]
    22 passed in 10.45s

### Call 6

Command:
    grep -q "sdlc-factory-land-shown" plugins/factory/README.md && grep -q "land-check\`'s \`preview\`" AGENTS.md && ! grep -q "land-check\`'s \`shown\`), and as text" AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

