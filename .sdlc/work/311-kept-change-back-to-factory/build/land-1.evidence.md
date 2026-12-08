# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5e4d704f-4b7c-441e-bd89-5447c222a32a
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' tests/test_land.py tests/test_train.py
Exit: 0
Output:
    tests/test_train.py:3959:<<<<<<< HEAD
    tests/test_train.py:4172:=======
    tests/test_train.py:4283:>>>>>>> d0ebb72f (A change the landing review kept goes back to the factory, not to ship by hand)
    tests/test_land.py:5037:<<<<<<< HEAD
    tests/test_land.py:5151:=======
    tests/test_land.py:5418:>>>>>>> d0ebb72f (A change the landing review kept goes back to the factory, not to ship by hand)

### Call 2

Command:
    git show d0ebb72fef916bb7a8671f98428a5df1ce621a77:.sdlc/work/311-kept-change-back-to-factory/spec.md
Exit: 0
Output:
    - `uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_skills.py -n auto` passes, the new tests included:
      - `test_kept_at_landing_reads_the_newest_answered_round`
      - `test_a_fix_after_a_kept_round_counts_as_tried`
      - `test_land_check_signals_or_excludes_a_kept_change`
      - `test_land_shown_offers_the_kept_lines`
      - `test_a_kept_landing_round_points_back_to_the_factory`
      - `test_only_a_kept_change_goes_back_to_the_factory`
      - `test_a_kept_change_lands_through_a_fix_at_its_next_landing`
      - `test_a_landing_fix_is_said_in_the_commit`
      - `test_land_sends_a_kept_change_back_to_its_builder`
    - `uv run --group dev pytest -q -m portable` passes (the Windows job's share).
    - The person's checks, which need paid agent sessions:
      1. In a host or a scratch repo, land a factory change whose landing review keeps a small change. Check that the loop's stop and the board say to rerun `/sdlc-factory:land NNN` and answer `yes, with a change`.
      2. Rerun the landing and check that the question is asked, not passed by itself, and that the preview shows the kept lines and the offer.
      3. Accept the offer and check that the builder makes the fix, the tip is gated, every reviewer reads it, the change lands, and `git log` shows the `Fixed while landing` paragraph above `Sdlc-Landed:`.

    Boundaries:
    - **Always:** the kept stop names the factory's way on unless a fix was already tried; the offer comes from `verified.md` through the script; a fix goes through the full gate and review.
    - **Ask first:** every fix. Only the person's `yes, with a change` sends kept lines to the builder, and they see the words before Step 3 writes them.
    - **Never:** reword another stop; add a WAIT, a command or a rule to the land skill; change `Sdlc-Landed:`; let autopilot make a fix; put a person's or a reviewer's words on a command line.

### Call 3

Command:
    git show d0ebb72fef916bb7a8671f98428a5df1ce621a77 --stat && git show d0ebb72fef916bb7a8671f98428a5df1ce621a77 -- tests/test_land.py tests/test_train.py
Exit: 0
Output:
    +    assert _git(root, "log", "-1", "--format=%B") == after, "once"
    +
    +
    +@needs_uv
    +def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:
    +    """311 D2: a file staged outside the change's folder before `land --close` of a relanded
    +    change stays out of its commit: the rewrite of `by=` amends the message alone, and close
    +    refuses the stray."""
    +    root = _repo(tmp_path, check="true")
    +    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    +    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    +    assert (code, out["state"]) == (0, "committed"), out
    +    _begin(root, capsys, "person", "001")
    +    assert factory.read_train(root)["changes"][tree.name]["relanded"] is True
    +    (tree / "stray.txt").write_text("unreviewed\n", encoding="utf-8")
    +    _git(tree, "add", "stray.txt")
    +    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    +    assert code == 1, out
    +    assert "stray.txt" not in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    +    assert "stray.txt" not in _git(root, "ls-tree", "-r", "--name-only", "main").splitlines()

### Call 4

Command:
    for c in 28b4680d3f6e6dafed883c5d88eb08f6865a7b3f ed0bb1ed7bb65c1a859efd0c95a912f9fc2ae340 8e8b91db4a0f55e67eee64e140586dce077c42fd d24644b967f48585af45af2e4aa2048256936d7f; do git show --stat $c; done
Exit: 0
Output:
     .../322-evidence-false-stops/runs/land-step.md     |    6 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../322-evidence-false-stops/runs/spec-draft.md    |  172 ++++
     .../runs/spec-questions.md                         |   14 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/322-evidence-false-stops/runs/step.md   |    6 +
     .sdlc/work/322-evidence-false-stops/spec.md        |  172 ++++
     plugins/factory/README.md                          |    3 +-
     plugins/factory/agents/builder.md                  |   16 +-
     plugins/factory/agents/reviewer-behaviour.md       |   12 +-
     plugins/factory/scripts/evidence.py                |  111 ++-
     plugins/factory/scripts/factory.py                 |    9 +-
     scripts/factory_records.py                         |    3 +-
     tests/test_evidence_record.py                      |  190 +++-
     tests/test_factory_agent.py                        |   10 +
     tests/test_modules.py                              |    4 +-
     46 files changed, 3054 insertions(+), 41 deletions(-)

### Call 5

Command:
    git log --oneline -12 HEAD && git log --oneline -3 d0ebb72f && git diff d0ebb72f^ HEAD --stat -- tests/ plugins/ scripts/
Exit: 0
Output:
     tests/test_config_resolution.py      |   30 +
     tests/test_evidence_record.py        |   23 +
     tests/test_gate_queue.py             |   65 ++
     tests/test_hand_gate.py              |   82 +++
     tests/test_host_cases.py             |  552 ++++++++++++++++
     tests/test_land.py                   |  120 +++-
     tests/test_metrics.py                |    6 +-
     tests/test_modules.py                |  163 ++++-
     tests/test_readiness.py              |   16 +-
     tests/test_records_ledger.py         |    6 +-
     tests/test_retro.py                  |   15 +-
     tests/test_sdlc.py                   |   25 +-
     tests/test_setup_lifecycle.py        |   14 +-
     tests/test_surface.py                |   18 +
     tests/test_train.py                  |  354 +++++++---
     tests/test_update.py                 |   57 +-
     tests/test_upstream.py               |  106 +--
     tests/test_windows.py                |   38 +-
     tests/test_work_folder.py            |    3 +
     37 files changed, 3177 insertions(+), 1185 deletions(-)

### Call 6

Command:
    ! grep -n -E '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' tests/test_land.py tests/test_train.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    uv run --group dev ruff check tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check tests/test_land.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 8

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 17%]
    ........................................................................ [ 34%]
    ........................................................................ [ 52%]
    ........................................................................ [ 69%]
    ........................................................................ [ 86%]
    ............................................s..........                  [100%]
    414 passed, 1 skipped in 364.64s (0:06:04)

