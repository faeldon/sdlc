# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bb91ed8a-7ab3-4723-9378-42680f6cf65f
Task: review

### Call 1

Command:
    ls .sdlc/work/789-a-patch-round-owns-only-its-own-edits/ .sdlc/work/789-a-patch-round-owns-only-its-own-edits/build 2>/dev/null; cat .sdlc/work/789-a-patch-round-owns-only-its-own-edits/build/round-2.gate.md | head -30; cat .sdlc/work/789-a-patch-round-owns-only-its-own-edits/checks.md; git diff --stat 82fb52554867e4737b0a93d22aec9fa9e03df00a | tail -20
Exit: 0
Stages: 0 0
Output:
    grep -qzE 'its[[:space:]]+end[[:space:]]+tree' plugins/factory/README.md
    grep -qzE 'changed[[:space:]]+after[[:space:]]+it[[:space:]]+ended' plugins/factory/README.md
    grep -qzE 'takes[[:space:]]+in[[:space:]]+the[[:space:]]+edits' plugins/factory/README.md
    grep -qF '| `done` | nothing: `patch-verdicts --record` wrote its done record, its snapshot and `DONE-TREE:`' plugins/factory/README.md
    grep -qF 'with `STOP-TREE:`' plugins/factory/README.md
    grep -qzE 'DONE,[[:space:]]+REVIEWED:[[:space:]]+yes[[:space:]]+or[[:space:]]+no[[:space:]]+and[[:space:]]+DONE-TREE:' plugins/factory/README.md
    grep -qzE 'STOP,[[:space:]]+WHY:[[:space:]]+and[[:space:]]+STOP-TREE:' plugins/factory/README.md
    ```
     plugins/factory/README.md                   |  37 ++-
     plugins/factory/scripts/factory.py          |   8 +-
     plugins/factory/scripts/landing.py          | 286 +++++++++++++----
     plugins/factory/scripts/patch_round.py      |  58 ++--
     plugins/factory/skills/build/patch-round.md |   8 +-
     tests/test_autopilot.py                     |   2 +-
     tests/test_land.py                          |   2 +-
     tests/test_land_base.py                     | 464 +++++++++++++++++++++++++++-
     tests/test_patch_round.py                   |  52 +++-
     tests/test_stage_lifecycle.py               |   2 +-
     tests/test_train_patch.py                   |  53 ++++
     11 files changed, 862 insertions(+), 110 deletions(-)

### Call 2

Command:
    grep -n "def round_owners\|unmade_said\|def _amend_patch\|floor" plugins/factory/scripts/*.py | head -60; sed -n 25,40p plugins/factory/skills/build/patch-round.md; cat .sdlc/work/789-a-patch-round-owns-only-its-own-edits/build/round-2.md | head -40
Exit: 0
Stages: 0 0
Output:
    The code was restored after each break and the tests re-ran green.

    ## Other edits

    - My helper is named `_landed_put_back()`, because `train.py` already has a `_put_back()`.
    - The stage check moved into that helper. The stage registry in `tests/test_stage_lifecycle.py` lists it in place of `unmade_edits`.
    - Two tests stand in for `_unreviewed_at_test()` with lambdas; they now accept `owners=None`.
    - The README paragraph now says a round's opening uses the landing's words, and that a take-in is of edits still uncommitted. The `checks.md` check still exits 0.

    ## Evidence

    - New tests, red before the code: 7 failed (`KeyError: 'unmade_said'`, the strays refusal, `['kept.txt'] == []`, three reads counted).
    - After the code: those plus the placement tests, 62 passed. `test_a_stopped_rounds_edit_an_amend_took_in_is_taken_in_once`: 1 passed.
    - `tests/test_skills.py tests/test_output_checks.py`: 831 passed.
    - `test_land_base.py`, `test_patch_round.py`, `test_train_patch.py`, `test_patch_lifecycle.py` and `test_modules.py` with `-n 1`: 467 passed and 1 failed (`_put_back` defined in `train.py` too). After the rename, `test_modules.py` passed 24
    - First full gate: red, 5 failed of 3,418: the 3-argument stand-ins and the stage registry. After those fixes, the failing tests re-ran 61 passed.
    - Second full gate: remote run 52908297601 passed, and `✔ Validation passed`.
    - `ruff check` and `ruff format --check` over `plugins` and `tests`: clean.
    - Docs search: `git grep -n '"unmade"\|`unmade`\|unmade_said'` over `plugins`, `scripts`, `tests`, `docs` and `README.md` found only `patch_round.py`, the side file and the tests. The side file and both docstrings in `patch_round.py` now na

### Call 3

Command:
    sed -n 3880,3965p plugins/factory/scripts/landing.py; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_land_base.py -k "amend or ends or after_it_ended or owners or stopped" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    def _asks_read(root: Path, folder: Path) -> bool:
        """Whether every done patch round of change `folder` not yet in its landing commit has an ask
        record that reads (`patch_asks()`), so a reading that failed failed elsewhere (789 R8)."""
        asks = factory.patch_asks(root, folder)
        return all(k in asks for k in factory.patch_round.patch_unamended(root, folder))


    def _landed_put_back(root: Path, folder: Path) -> bool:
        """Whether change `folder` is shipped with its landing commit at worktree `root`'s HEAD, as a
        train that put it back leaves it (780), its commit not one that failed."""
        meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        if meta.get("stage") != "shipped" or factory._commit_failed(root, folder):
            return False
        message = factory._git(root, "log", "-1", "--format=%B") or ""
        return f"\n{factory.run_records.LANDED}: " in "\n" + message
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 19.24s

### Call 4

Command:
    tr '\n' ' ' < plugins/factory/README.md | tr -s ' ' > /tmp/r789.txt; for p in 'its end tree' 'changed after it ended' 'takes in the edits' '| `done` | nothing: `patch-verdicts --record` wrote its done record, its snapshot and `DONE-TREE:`' 'with `STOP-TREE:`' 'DONE, REVIEWED: yes or no and DONE-TREE:' 'STOP, WHY: and STOP-TREE:'; do grep -cF -- "$p" /tmp/r789.txt; done; rm /tmp/r789.txt
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1

