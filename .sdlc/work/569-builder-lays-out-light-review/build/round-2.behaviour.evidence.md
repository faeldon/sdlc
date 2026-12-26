# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6111c0e8-c5ef-4a84-b258-a928739c79c6
Task: review

### Call 1

Command:
    ls .sdlc/work/569-builder-lays-out-light-review .sdlc/work/569-builder-lays-out-light-review/build; cat .sdlc/work/569-builder-lays-out-light-review/build/round-2.gate.md | head -30; git diff --stat HEAD | tail -5; grep -n "floor\|def panel_reading\|def _apply_panel" plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
        its output went to the session that ran the check
     tests/test_land.py                    |  70 ++++++++
     tests/test_prompts.py                 |  13 ++
     tests/test_retro.py                   |  58 +++++++
     tests/test_skills.py                  |   3 +-
     20 files changed, 990 insertions(+), 57 deletions(-)
    1471:    its floor, `[light] reviewers` as `cfg` resolves it, so none once a host set the list, and
    1473:    floor = set(cfg["light"]["reviewers"])
    1474:    return [r for r in light_reviewers(cfg, tier) if r not in floor]
    1487:    sets what its run approves or lightens: `_run_fields()`' reading, and the light panel's floor
    3114:# Why a skip a builder's first report names is refused (569 R4), fixed: the floor's, the joining
    3116:# light panel, read from the change's config, lacks a reviewer of the base branch's floor.
    3120:REFUSED_UNFLOORED = "the run's light panel lacks the base branch's floor"
    3123:def panel_reading(root: Path, folder: Path, cfg: dict, first: int, tier: int | None) -> dict:
    3126:    refused with its fixed why, the floor and what is skippable read from the base branch's
    3131:    lacks a reviewer of the base branch's floor (`REFUSED_UNFLOORED`) keeps no skip, so a
    3152:    floor = set(base["light"]["reviewers"])
    3159:            else REFUSED_FLOOR if role in floor
    3169:            f"this run's light panel lacks the base branch's floor ({', '.join(lacking)}), so "
    3182:def _apply_panel(run: dict, reading: dict | None) -> None:

### Call 2

Command:
    sed -n 3110,3215p plugins/factory/scripts/factory.py; grep -n "UNFLOORED\|lacks the base" tests/test_factory_depth.py
Exit: 0
Output:
        its `start` whether a restart or the upgrade starts a run there; and the newest restart
        (`restart`, or None) and the upgrade (`upgrade`, or None), whose round starts the run, the
        newer of the two; and the docs round's reading (`docs_round`, or None, 271), a round complete
        once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
        (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
        `UNRUN_CHANGED`); and at the light depth the panel its builder laid out (`panel`,
        `panel_reading()`, 569), its skipped reviewers out of `reviewers` before the joining ones
        are added, so every reader of the run's reviewers sees one panel."""
        unrun, forged = unrun_replies(root, folder)
        rounds, problems = read_rounds(folder, cfg["reviewers"], unrun=unrun)
        problems += [forged] if forged else []
        restarts, wrong = read_restarts(folder)
        problems += wrong
        upgrade, wrong = read_upgrade(folder)
        problems += wrong
        starts = [r["round"] for r in restarts] + ([upgrade["round"]] if upgrade else [])
        for r in rounds:
            r["start"] = r["round"] in starts
    1042:        {"role": "behaviour", "why": "the run's light panel lacks the base branch's floor"}
    1044:    assert "lacks the base branch's floor (code)" in out["panel"]["why"], out["panel"]["why"]

### Call 3

Command:
    sed -n 1005,1060p tests/test_factory_depth.py; uv run --group dev pytest tests/test_factory_depth.py -q -k "floor or panel or skip" -n 2 2>&1 | tail -5; cat .sdlc/work/569-*/checks.md | head -60
Exit: 0
Output:
    R16: only reverting the row could drop `build/round-<N>.panel.md` from *What it leaves in the
    change's folder*.

    ```sh
    grep -qF 'build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines' plugins/factory/README.md
    ```

    ## The factory README's defaults say why the builder may skip

    R16: only reverting the bullet could drop the reason from *Why these defaults*.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**The builder may skip the added light reviewers, never `code`**'
    ```

    ## The build skill quotes the question's skip clause

    R16: only reverting the quote could drop the skip clause from the build skill's quoted details,
    which `tests/test_skills.py` reads unwrapped too.

### Call 4

Command:
    grep -n "^## " .sdlc/work/569-*/checks.md; grep -c "the floor, so nothing is skipped" plugins/factory/README.md; grep -c "SKIP REVIEW" plugins/factory/agents/builder.md; git status --short | head
Exit: 0
Output:
    12:## The builder's prompt says the skip line and its limits
    21:## The factory README's [light] comment names the skips
    30:## The factory README's round rules lay out the panel
    39:## The factory README lists the panel record
    48:## The factory README's defaults say why the builder may skip
    56:## The build skill quotes the question's skip clause
    1
    2
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/build.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/board.py

