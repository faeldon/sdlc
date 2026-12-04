# Evidence: reviews/land-3/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c455ccab-be99-4684-8931-bdf0b67ccf65
Task: land-review

### Call 1

Command:
    git diff e07faea7f988a0af3722c718791dcf808a288fc9...HEAD --stat; cat .sdlc/work/280-evidence-cleanup/build/land-3.md; cat .sdlc/work/280-evidence-cleanup/build/round-*.gate.md | tail -20; ls .sdlc/work/280-evidence-cleanup/build
Exit: 0
Output:
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    land-2.evidence.md
    land-2.gate.md
    land-2.md
    land-3.ask.md
    land-3.evidence.md
    land-3.md
    land-3.untracked
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 2

Command:
    git diff e07faea7f988a0af3722c718791dcf808a288fc9...HEAD -- tests/test_land.py; uv run --group dev pytest -q tests/test_land.py -k "reask or mend"; grep -n "^## " .sdlc/work/280-evidence-cleanup/checks.md
Exit: 2
Output:
    +        (f"{ALREADY_MADE}\n\nIt holds.\n", "## Evidence", None),
    +        (f"{ALREADY_MADE}\n\n## Evidence\n$ grep -c TWO README.md\n", "never ran it", ""),
         ):
             report.write_text(text, encoding="utf-8")
    +        _recorded(report, ran)
             code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
             assert code == 1 and "changed nothing" in out["refusals"][0], out
             assert said in " ".join(out["refusals"]), (text, out)
    @@ -3760,6 +3735,7 @@ def _already_made(root: Path, capsys, slug: str, by: str = "person") -> tuple[Pa
         code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", "R1", False)
         assert (code, out["round"]) == (0, 1), out
         (folder / "build" / "land-1.md").write_text(MADE_REPORT, encoding="utf-8")
    +    _recorded(folder / "build" / "land-1.md")
         return tree, folder, out


    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 125 deselected in 35.88s
    ugrep: warning: .sdlc/work/280-evidence-cleanup/checks.md: No such file or directory

