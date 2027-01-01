# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3714b017-d848-4b54-b66e-daab06eb3e7a
Task: review

### Call 1

Command:
    cd .sdlc/work/835-landing-takes-only-what-was-asked && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat 3dcb5903b4bad5e2e994d041aab681a998d7e85d | tail -20
Exit: 0
Stages: 0 0
Output:
        its output went to the session that ran the check
    3dcb5903b Close 817-a-landing-records-what-made-it-ask
    700b96ee4 A landing records what made it ask, and drops the git reads it never uses
    1c8807811 Close 818-retro-skill-says-only-what-misleads
    bfa09e32e The retro skill explains only the figures that could mislead
    d9cddde8b Close 815-review-noise-and-escapes-read-true
     docs/REFERENCE.md                    |  3 +-
     plugins/factory/README.md            |  4 +-
     plugins/factory/scripts/landing.py   |  9 +++--
     plugins/factory/scripts/train.py     | 30 ++++++++++++--
     plugins/factory/skills/land/SKILL.md |  3 +-
     tests/test_land_base.py              | 11 ++++++
     tests/test_land_pr.py                |  4 +-
     tests/test_land_question.py          | 11 +++++-
     tests/test_train.py                  | 76 +++++++++++++++++++++++++++++++-----
     tests/test_train_gate.py             |  4 +-
     tests/test_train_lifecycle.py        |  5 ++-
     tests/test_train_loop.py             | 32 +++++++--------
     tests/train_driver.py                | 28 +++++++++++++
     13 files changed, 180 insertions(+), 40 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/835-landing-takes-only-what-was-asked && git diff 3dcb5903b -- plugins/factory/scripts; uv run --group dev pytest -q tests/test_train.py -k "begin_by_person or relanded or outside or subset or unreadable" -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    +    """Why `--begin --by person` may not begin with `idents` (835), or None: the person's yes
    +    covers only the changes its last landing question asked about, so each change named is in the
    +    batch `LAND_SHOWN` records, and a record that is missing or won't read covers none. Read
    +    before the base is pulled or the state written; a part of the batch begins (`leave one
    +    out`)."""
    +    record = factory.landing.read_shown(main)[0]
    +    if not (missing := uncovered(record, idents)):
    +        return None
    +    which = ("no landing question is recorded that reads, so none asked" if record is None
    +             else "the last landing question didn't ask")  # fmt: skip
    +    named = ", ".join(missing)
    +    return (f"train --begin --by person lands only what its question asked about, and {which} "
    +            f"about {named}: nothing moved. Ask again (/sdlc-factory:land)")  # fmt: skip
    +
    +
     def _begin_pull(main: Path) -> dict:
         """Begin's own pull of the base (683): `sdlc.py pull-base`'s report as its `pull` entry,
         `change` null and its `line`. One that can't run or prints no report is a `left` entry
    ................                                                         [100%]
    16 passed, 65 deselected in 5.43s

