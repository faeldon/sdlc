# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f4f7e89c-790c-45e6-bc50-16bb0160aca5
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables; W=.sdlc/work/523-lifecycle-tables; ls -R $W; git log --oneline -8; git status --short | head
Exit: 0
Output:
    spec-writer.sessions
    step.md
    0557a75b Close 522-handover-is-a-close-key
    0ed6a1c2 A change that sets `land_deploy_handover` is a `commands` signal at its landing
    438ee483 Close 521-board-page-tests-under-node
    6f695d18 The board's page-text tests that still read the page's source run its code under node instead
    dba21484 Close 520-autopilot-ranking-file-safe
    677c6d54 Autopilot's ranking file is ignored before it is written, and its ranking never pushes the bounds out of the dialog
    5d37c5e0 Close 519-patch-round-lifecycle
    de5a1210 A patch round's states are declared once, and every reader of them, the landing first, handles each
     M AGENTS.md
     M README.md
     M docs/CONTRIBUTING.md
     M docs/PROCESS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables; cat .sdlc/work/523-lifecycle-tables/build/round-3.files; git diff --stat; grep -n "While a landing train" -A8 plugins/factory/README.md; cat .sdlc/work/523-lifecycle-tables/decisions.md 2>/dev/null
Exit: 1
Output:
     plugins/factory/scripts/landing.py     |   9 ++-
     plugins/factory/scripts/parking.py     |   3 +-
     plugins/factory/scripts/patch_round.py |   8 +-
     plugins/factory/scripts/train.py       |  10 +--
     scripts/closing.py                     |  21 ++---
     scripts/run_records.py                 | 143 +++++++++++++++++++++++++++++++++
     scripts/sdlc.py                        |  68 +++++++++-------
     tests/test_factory_agent.py            |   4 +-
     tests/test_factory_seed.py             |   3 +-
     tests/test_patch_lifecycle.py          | 114 +++++++++-----------------
     16 files changed, 516 insertions(+), 169 deletions(-)
    796:and at `stage: shipped` for a change a train put back. While a landing train still has the change
    797-to land, `start --for build`, `patch` and `restart` refuse, naming the train: finish it or stop it
    798-first. `fresh` leaves its branch where it is, `held` or refused. A patch round's question and
    799-preview name each answer with your words for it, each kept line, a carried fix and the round's gate
    800-and review. After your yes, `patch` records what the round is sent and the tree it opens on,
    801-`build/patch-<k>.ask.md`,
    802-then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    803-branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    804-only when it touches a `[review] sensitive` path or passes `[patch] review_lines`, and

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables; grep -n "def cmd_fresh" -A110 plugins/factory/scripts/factory.py; grep -n "def test_fresh_never_moves" -A40 tests/test_train_lifecycle.py; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    360-
    361-TREE_STATES = {**dict.fromkeys(("under way", "running"), True), None: False}
    362-
    363-
    364-@pytest.fixture(scope="module")
    365-def stood(tmp_path_factory) -> Path:
    366-    """Change 008 landing at `stage: test` on a branch of two commits, the base's gate named, each
    367-    record a reader asked below looks in. `_stands()` puts it in a train; copied for each reader."""
    368-    root = _member(tmp_path_factory.mktemp("stood"), None, _passed)
    369-    folder = root / ".sdlc" / "work" / NAME
    370-    (folder / "decisions.md").write_text(
    371-        "- [ ] D1 (code round 1, finding): Slow.\n", encoding="utf-8"
    372-    )
    373-    below = root / ".sdlc" / "work" / "007-below"
    374-    below.mkdir()
    375-    (below / "intent.md").write_text("---\nid: 007\nstage: test\n---\n", encoding="utf-8")
    376-    _git(root, "add", "-A")
    377-    _git(root, "commit", "-q", "-m", "below")
    378-    (root / "mine.txt").write_text("mine\n", encoding="utf-8")
    SDLC_CPUS=1

### Call 4

Command:
    uv run --group dev pytest -q -n 1 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_feature_map.py tests/test_modules.py tests/test_factory_docs.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 58%]
    ........................................................................ [ 78%]
    ........................................................................ [ 98%]
    .......                                                                  [100%]
    367 passed in 109.29s (0:01:49)

