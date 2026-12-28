# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cbfe9021-bbaf-4b20-9d62-d6b207cf0749
Task: build

### Call 1

Command:
    ls .sdlc/work/668-train-tests-keep-light-listing && cat .sdlc/work/668-train-tests-keep-light-listing/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - None.

    ## Approach

    Add a helper beside `_repo()` (say `_config(body: str, light: bool = True) -> str`) that returns
    `LIGHT_LISTED.lstrip("\n") + "\n" + body` when light, and `body` otherwise, and have `_repo()` use
    it. At each of the eleven sites (`grep -n '".sdlc/config.toml":' tests/test_train.py`) build the
    written text with it. For the two changes' own configs (`own`, around lines 5765 and 5860), keep
    the listing too, so the base branch's config after that change closes still lists it for the
    changes after. Where a test turns out to need the full depth, pass `light=False` there and say why
    in a comment. Run the train suite (`uv run --group dev pytest tests/test_train.py -q -n auto`) and
    then the gate.

    Nits taken in: 2026-12-28-35
    ?? .sdlc/work/668-train-tests-keep-light-listing/
    9744777f Close 665-gate-queue-says-which-wait
    e182d5f3 A wait in the gate queue says which kind of wait it is
    71479f30 Close 664-remote-check-takes-no-slot

### Call 2

Command:
    grep -n 'LIGHT_LISTED\|".sdlc/config.toml":\|^def _repo\|^def _ready\|^def _commit' tests/test_train.py; echo; grep -n "2026-12-28-35" -A6 .sdlc/work/inbox.md | head -20
Exit: 0
Stages: 0 0
Output:
    3061:def _committed_step(root: Path, name: str) -> dict:
    5279:        _commit(root, {".sdlc/config.toml": '[commands]\ncheck = "true"\nbuild = "true"\n'},
    5412:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5468:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5496:    _commit(root, {".sdlc/config.toml": config, "aa.txt": "before\n"}, "the gates")
    5635:    _commit(root, {".sdlc/config.toml": config, ".gitignore": ignore}, "the gates")
    5729:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5765:    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": own})
    5800:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5825:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5858:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5860:    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": own})

    5:## [2026-12-28-35] [nit] Carry the light listing in train tests that overwrite config.toml whole
    6-
    7-Left undone by 659-tidy-after-trimmed-reviews, filed as a nit when it landed: Tests that overwrite `.sdlc/config.toml` whole after `_repo()` (`_commit(root, {".sdlc/config.toml": ...})` and friends) drop the light listing and run at the f
    8-See .sdlc/work/659-tidy-after-trimmed-reviews/notes.md in its commit.
    9-
    10-Theme: tests
    11-Paths: tests/test_train.py

### Call 3

Command:
    sed -n 825,910p tests/test_train.py; echo ----; sed -n 5270,5285p tests/test_train.py; for l in 5400 5460 5488 5625 5720 5755 5792 5815 5850; do echo "---- $l"; sed -n "${l},$((l+14))p" tests/test_train.py; done
Exit: 0
Output:
        aa, bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("aa", "bb", "cc"))
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys)
        last = readings[-1]
    ---- 5850


    @needs_uv
    def test_bisect_remote_is_read_from_the_base_branch_alone(tmp_path, capsys) -> None:
        """572 R1: a `bisect_remote` set only in a change's own checkout never runs: each bisected
        prefix runs the base branch's `bisect_check` here, and no attempt says `Remote:`."""
        root = _repo(tmp_path)
        config = f'[commands]\ncheck = "test ! -f bb.txt"\nbisect_check = {json.dumps(NARROW)}\n'
        _commit(root, {".sdlc/config.toml": config}, "the gates")
        own = config + f"bisect_remote = {json.dumps(NARROW_REMOTE)}\n"
        aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": own})
        bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("bb", "cc"))
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys)
        assert readings[-1]["landed"] == [aa.name, cc.name], readings[-1]

### Call 4

Command:
    grep -n 'config.toml' tests/test_train.py | grep -v '^5[2-8][0-9][0-9]:' | head -40; grep -n 'light' tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    1764:    more the second writes, which merges without a conflict; `light` as `_repo()` takes it."""
    1765:    root = _repo(tmp_path, check, light)
    1785:    root, trees = _conflicting(tmp_path, light=False)
    1903:    root, trees = _conflicting(tmp_path, check=_red_while(flag), light=False)
    3843:    train under way; a rerun lands the batch. Two changes are enough for a step in flight and a
    3860:    assert ran == [trees[1].name], "the step in flight finished"
    3875:    root = _repo(tmp_path, "true", light=False)
    4345:    with none) and its `checks`, each name and command as `sdlc.py preflight` gives them."""
    4470:    which `sdlc.py preflight` is stood in for to give; its train entry approved `APPROVED`."""
    4477:        factory.landing, "_preflight", lambda folder, tree: ({"checks": {"checks": current}}, "")
    7103:    landing shows hold one: its own `[review]` list, in place of the light listing."""
    7104:    root = _repo(tmp_path, "test ! -f bad.txt", light=False)
    7453:    behaviour reviewer reads it (651 R6); reviewed at the light depth, so the landing runs its own
    8950:    tmp_path: Path, capsys, by: str = "person", config: str | None = None, light: bool = True
    8954:    `config` with a `[review]` table of its own passes `light=False`."""
    8955:    root, trees = _three(tmp_path, check="true", n=2, light=light)
    9074:        tmp_path, capsys, config='\n[review]\nsensitive = ["cc.txt"]\n', light=False
    9220:        tmp_path, capsys, config='\n[review]\nsensitive = ["dd.txt"]\n', light=False
    9881:    """`sdlc.py` as it is, but for `preflight`'s cases part, which says the diff of each change
    9887:        if args[0] == "preflight" and data is not None and args[1].endswith(slugs):

### Call 5

Command:
    for l in 3072 3676 4680 6962 7100 7245 8262 8856 8952 9736; do echo "---- $l"; sed -n "${l},$((l+12))p" tests/test_train.py; done
Exit: 0
Output:
            _git(root, "commit", "-qam", "the base's config")
        _begin(root, capsys, by)
        trees.append(_ready(root, "cc", {"cc.txt": "cc\n"}))
        return root, trees, [t.name for t in trees]


    ---- 9736
        amended, opens a round on the upper change for the new red at once: no marshal call, no
        bisect, and no loop halt for the paired round's ungated `- FIXED:` line; the rerun is a
        plain round, and a red after it holding the same line is bisected, never rerun again."""
        root, trees = _two_faults(tmp_path)
        config = root / ".sdlc" / "config.toml"
        config.write_text(config.read_text("utf-8") + 'round_check = "true"\n', encoding="utf-8")
        _git(root, "commit", "-q", "-am", "a narrow round check: only the train's gate sees the red")
        names = [t.name for t in trees]

        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[2] and k == 1:
                return _claiming(tree, folder, k, reading).replace("bad.txt", "bad-b.txt")
            if tree.name == names[2]:  # the rerun claims nothing, so a loop can't halt what follows

### Call 6

Command:
    sed -n 4665,4680p tests/test_train.py; sed -n 6935,6962p tests/test_train.py | grep -n "_three\|def " ; sed -n 8270,8285p tests/test_train.py
Exit: 0
Output:
        root = _repo(tmp_path, check=check)
        lines = [f"[commands]\ncheck = {json.dumps(check)}\n"]
    12:def test_a_ran_false_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    22:def test_a_done_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "bb is sensitive")
        trees = [
            _ready(root, "aa", {"aa.txt": "aa\n"}),
            _ready(root, "bb", {"bb.txt": "bb\n"}),
            _ready(root, "cc", {"cc.txt": "cc\n", "aa.txt": "cc's aa\n"}),
        ]
        _depends(trees[2], "001")
        _begin(root, capsys)
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["failures"] = [{"key": "gate 002-bb/build/land-1.gate.md#1", "cause": "gate",
                              "hit": trees[1].name, "after": trees[0].name}]  # fmt: skip
        state["marshal"]["calls"] = [{"k": 7, "why": "round", "change": trees[1].name,
                                      "failure": "kept 002-bb patch-1", "ruling": "CONTINUE",

### Call 7

Command:
    sed -n 225,240p tests/test_train.py; grep -n '_plugin_copy\|def _scratch' tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
            sdlc.closing.LOCK_RELEASE_ENV,
        )
        return {k: v for k, v in os.environ.items() if k not in dropped}


    def _plugin_copy(root: Path, config: str) -> Path:
        """A scratch copy of the plugin at `root`, its `.sdlc/config.toml` holding `config`, all
        committed on `main`: its own repo, where close hands itself off. Its script's path."""
        for name in (".claude-plugin", "scripts", "templates", "defaults", "guide"):
            shutil.copytree(ROOT / name, root / name, ignore=shutil.ignore_patterns("__pycache__"))
        (root / ".gitignore").write_text(".claude/worktrees/\n__pycache__/\n", encoding="utf-8")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the plugin")
    230:def _plugin_copy(root: Path, config: str) -> Path:
    271:    script = _plugin_copy(root, '[archive]\ntarget = "none"\n')
    330:    script = _plugin_copy(root, config)

### Call 8

Command:
    grep -n '^import\|^from\|tomllib' tests/test_train.py | head -20; grep -n 'def test_' tests/test_train.py | awk -F: '$1>900 && $1<1100' | head -3
Exit: 0
Stages: 0 0 0
Output:
    15:import inspect
    16:import io
    17:import json
    18:import os
    19:import re
    20:import shlex
    21:import shutil
    22:import signal
    23:import subprocess
    24:import sys
    25:import threading
    26:import time
    27:from datetime import UTC, datetime
    28:from pathlib import Path
    30:import in_process
    31:import intents
    32:import pytest
    934:def test_land_commits_and_leaves_the_rebase_to_the_train(tmp_path, capsys) -> None:
    962:def test_the_question_says_the_batch_is_stacked_and_gated_once() -> None:
    1060:def test_a_train_stacks_each_change_on_the_one_before(tmp_path, capsys, monkeypatch) -> None:

### Call 9

Command:
    grep -n '^def load_config' -A12 scripts/sdlc.py | head -20
Exit: 0
Stages: 0 0
Output:
    688:def load_config(root: Path) -> tuple[dict, list[str], bool]:
    689-    """The host's settings over the defaults, the warnings, and whether the file parsed.
    690-
    691-    An unknown key is a warning rather than ignored: `buld = ...` would otherwise leave a host
    692-    believing it had configured a slow gate that never runs."""
    693-    cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
    694-    data, error = _config_data(root)
    695-    if error:
    696-        return _resolve_docs(root, cfg, set()), [error], False
    697-    if data is None:
    698-        return _resolve_docs(root, cfg, set()), [], True
    699-    warnings = _apply_config(cfg, data)
    700-    if cfg["archive"]["target"] not in ARCHIVE_TARGETS:

### Call 10

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_config_written_whole_keeps_the_light_listing 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_train.py:925: NameError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_config_written_whole_keeps_the_light_listing
    1 failed in 1.40s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_config_written_whole_keeps_the_light_listing 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.85s

### Call 12

Command:
    grep -n '".sdlc/config.toml":' tests/test_train.py
Exit: 0
Output:
    932:    _commit(root, {".sdlc/config.toml": _config(body) + 'build = "true"\n'}, "the gates")
    5300:        _commit(root, {".sdlc/config.toml": '[commands]\ncheck = "true"\nbuild = "true"\n'},
    5433:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5489:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5517:    _commit(root, {".sdlc/config.toml": config, "aa.txt": "before\n"}, "the gates")
    5656:    _commit(root, {".sdlc/config.toml": config, ".gitignore": ignore}, "the gates")
    5750:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5786:    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": own})
    5821:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5846:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5879:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5881:    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": own})

### Call 13

Command:
    grep -n '"config.toml").write_text(' tests/test_train.py; grep -n 'write_text($' tests/test_train.py | while IFS=: read n _; do sed -n "$((n-1)),$((n+1))p" tests/test_train.py | grep -q 'config' && echo $n; done
Exit: 1
Output:
    237:    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    843:        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8", newline="\n")
    3101:        (root / ".sdlc" / "config.toml").write_text(
    3702:    (root / ".sdlc" / "config.toml").write_text('[git]\npush = ["close"]\n', encoding="utf-8")
    4708:    (root / ".sdlc" / "config.toml").write_text("".join(lines), encoding="utf-8")
    6990:    (root / ".sdlc" / "config.toml").write_text('[git]\nland = "pr"\n', encoding="utf-8")
    8289:    (root / ".sdlc" / "config.toml").write_text(
    3101
    4721
    7127
    7271
    8289

### Call 14

Command:
    sed -n 4715,4725p tests/test_train.py; grep -n 'def _three\b\|def _three(' -A6 tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
        """185 R11: `gate --land --build` runs the base branch's `[commands] build`, never the
        checkout's, in a gate slot, and adds the attempt to `build/land-<n>.build.md`, first line
        `BUILD: <verdict>`, in the gate file's shape."""
        root = _build_repo(tmp_path, build="echo base-built")
        tree = _ready(root, "bb", {"bb.txt": "bb\n"})
        config = tree / ".sdlc" / "config.toml"
        config.write_text(
            config.read_text(encoding="utf-8").replace("echo base-built", "touch checkout-ran"),
            encoding="utf-8",
        )
        (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
    1057:def _three(
    1058-    tmp_path: Path, check: str | None = None, n: int = 3, light: bool = True
    1059-) -> tuple[Path, list[Path]]:
    1060-    """A host with three ready changes (or the first `n`), each editing a file of its own; with
    1061-    `light`, the default, each reviewed at the light depth (`_repo()`)."""
    1062-    root = _repo(tmp_path, check, light)
    1063-    slugs = ("aa", "bb", "cc")[:n]

### Call 15

Command:
    uv run --group dev ruff format tests/test_train.py && uv run --group dev ruff check tests/test_train.py && git diff --stat && echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
     tests/test_train.py | 72 ++++++++++++++++++++++++++++++++++++-----------------
     1 file changed, 49 insertions(+), 23 deletions(-)
    SDLC_CPUS=1

### Call 16

Command:
    git diff -U0 tests/test_train.py | grep '^@@' | sed -E 's/^@@ [^+]*\+([0-9]+).*/\1/' | while read n; do awk -v n=$n 'NR<=n && /^def /{name=$2} NR==n{print name}' tests/test_train.py; done | sed 's/(.*//' | sort -u
Exit: 0
Output:
    _build_repo
    _config
    _repo
    _round_scoped
    test_a_config_written_whole_keeps_the_light_listing
    test_a_red_remote_tip_is_bisected_remotely
    test_a_red_tip_is_bisected_by_bisect_check
    test_a_remote_round_gate_taken_before_the_report_runs_land_rest
    test_a_remote_round_pass_is_reusable
    test_a_remote_tip_gate_covers_the_train_and_lands_gate_full
    test_a_term_in_a_pushed_file_is_a_red_landing_gate
    test_bisect_check_is_read_from_the_base_branch_alone
    test_bisect_remote_is_read_from_the_base_branch_alone
    test_no_train_begins_in_pr_mode_with_a_prerequisite_unmet
    test_reusable_gate_refuses
    test_the_marshal_prompt_carries_the_trains_records
    test_train_run_stops_at_a_refused_push
    test_train_run_stops_on_a_hand_written_record

### Call 17

Command:
    users=$(grep -nE '_build_repo\(|_round_scoped\(' tests/test_train.py | cut -d: -f1 | while read n; do awk -v n=$n 'NR<=n && /^def /{name=$2} NR==n{print name}' tests/test_train.py; done | sed 's/(.*//' | grep '^test_' | sort -u | paste -sd' ' -); k="test_a_config_written_whole_keeps_the_light_listing or test_a_red_remote_tip_is_bisected_remotely or test_a_red_tip_is_bisected_by_bisect_check or test_a_remote_round_gate_taken_before_the_report_runs_land_rest or test_a_remote_round_pass_is_reusable or test_a_remote_tip_gate_covers_the_train_and_lands_gate_full or test_a_term_in_a_pushed_file_is_a_red_landing_gate or test_bisect_check_is_read_from_the_base_branch_alone or test_bisect_remote_is_read_from_the_base_branch_alone or test_no_train_begins_in_pr_mode_with_a_prerequisite_unmet or test_reusable_gate_refuses or test_the_marshal_prompt_carries_the_trains_records or test_train_run_stops_at_a_refused_push or test_train_run_stops_on_a_hand_written_record"; for u in $users; do k="$k or $u"; done; echo "$users"; timeout 1500 uv run --group dev pytest -q tests/test_train.py -k "$k" -p no:randomly 2>&1 | tail -8
Exit: 0
Output:
    test_a_build_rounds_gate_never_runs_the_build test_a_leak_in_the_folder_is_a_red_landing_gate test_a_put_back_change_takes_its_patch_into_its_landing_commit test_a_red_build_stops_the_train test_a_red_land_rest_ejects_the_change test_a_roun
    ERROR: Wrong expression passed to '-k': test_a_config_written_whole_keeps_the_light_listing or test_a_red_remote_tip_is_bisected_remotely or test_a_red_tip_is_bisected_by_bisect_check or test_a_remote_round_gate_taken_before_the_report_runs


    no tests ran in 0.68s

### Call 18

Command:
    k="test_a_config_written_whole_keeps_the_light_listing or test_a_red_remote_tip_is_bisected_remotely or test_a_red_tip_is_bisected_by_bisect_check or test_a_remote_round_gate_taken_before_the_report_runs_land_rest or test_a_remote_round_pass_is_reusable or test_a_remote_tip_gate_covers_the_train_and_lands_gate_full or test_a_term_in_a_pushed_file_is_a_red_landing_gate or test_bisect_check_is_read_from_the_base_branch_alone or test_bisect_remote_is_read_from_the_base_branch_alone or test_no_train_begins_in_pr_mode_with_a_prerequisite_unmet or test_reusable_gate_refuses or test_the_marshal_prompt_carries_the_trains_records or test_train_run_stops_at_a_refused_push or test_train_run_stops_on_a_hand_written_record or test_a_build_rounds_gate_never_runs_the_build or test_a_leak_in_the_folder_is_a_red_landing_gate or test_a_put_back_change_takes_its_patch_into_its_landing_commit or test_a_red_build_stops_the_train or test_a_red_land_rest_ejects_the_change or test_a_round_scope_gate_runs_check_without_its_remainder or test_a_round_scope_reuse_runs_land_rest or test_a_train_of_one_runs_the_build_before_it_lands or test_a_trains_lower_changes_show_its_gate_and_build or test_gate_build_records_its_own_landing_step or test_gate_build_refuses_without_a_build or test_gate_build_runs_the_bases_build_and_records_it or test_no_build_runs_unless_a_change_calls_for_it or test_which_changes_call_for_the_build"; uv run --group dev pytest -q tests/test_train.py -k "$k" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ...............................................                          [100%]
    47 passed, 455 deselected in 79.34s (0:01:19)

### Call 19

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_config_written_whole_keeps_the_light_listing 2>&1 | grep -E 'assert|Error|passed|failed' | head -5
Exit: 0
Stages: 1 0 0
Output:
            assert parsed and not warnings, warnings
    >       assert read["review"]["sensitive"] == [LIGHT_PATH], read["review"]
    E       AssertionError: {'sensitive': [], 'irreversible': []}
    E       assert [] == ['vault/**']
    tests/test_train.py:935: AssertionError

### Call 20

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_config_written_whole_keeps_the_light_listing 2>&1 | grep -E '^E|passed|failed' | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['unknown key review.build']
    E       assert (True and not ['unknown key review.build'])
    1 failed in 0.85s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_config_written_whole_keeps_the_light_listing 2>&1 | tail -1; grep -E '"\.sdlc/config\.toml": ' tests/test_train.py | grep -vc '_config(' 
Exit: 0
Stages: 0 0
Output:
    1 passed in 1.24s
    1

### Call 22

Command:
    grep -nE '"\.sdlc/config\.toml": ' tests/test_train.py | grep -v '_config('
Exit: 0
Stages: 0 0
Output:
    5306:        _commit(root, {".sdlc/config.toml": slow}, "a slow gate")

### Call 23

Command:
    f=$(git log --diff-filter=A --name-only --format= -- '.sdlc/work/*/entries.md' | head -1); echo $f; git log --diff-filter=A --format=%H -1 -- "$f" | xargs -I{} git show {}:"$f"; grep -n 'def held_entries' -A25 scripts/sdlc.py | head -40
Exit: 0
Output:
    7815-    one, as for a change's file, such a line is a problem."""
    7816-    lines = text.splitlines(keepends=True)
    7817-    out: dict = {"retire": [], "ids": [], "chunks": {}, "problems": []}
    7818-    fenced, seen = False, False
    7819-    for n, raw in enumerate(lines, 1):
    7820-        line = raw.rstrip("\n")
    7821-        if FENCE_RE.match(line):
    7822-            fenced = not fenced
    7823-        if fenced and seen:
    7824-            continue
    7825-        if line.startswith("## "):
    7826-            heading = _heading_entry(line)
    7827-            if heading is None:
    7828-                out["problems"].append(
    7829-                    f"line {n}: a `## ` line that isn't an entry's heading: write "
    7830-                    "`## [<id>] [<kind>] <title>`, or fence it"
    7831-                )
    7832-            elif heading["id"] in out["ids"]:
    7833-                out["problems"].append(
    7834-                    f"line {n}: {heading['id']} is held twice: keep one, or take a new id from "

### Call 24

Command:
    d=.sdlc/work/668-train-tests-keep-light-listing && printf '%s\n' '# 668-train-tests-keep-light-listing — entries' '' 'Retire 2026-12-28-35: taken in by 668-train-tests-keep-light-listing' > $d/entries.md && cat > $d/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
    > limit and leaves the working tree as it found it, so any command failing outside an `if` or
    > `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## Every config the train tests commit whole goes through _config

    Only an edit that writes a site's config by hand again, dropping the light listing, could fail it.

    ```sh
    grep -E '"\.sdlc/config\.toml": ' tests/test_train.py | grep -vcF '_config(' | grep -qx 0
    ```
    EOF
    sh -ec "$(sed -n '/^```sh$/,/^```$/p' $d/checks.md | sed '1d;$d')" && echo check-pass; git status --short
Exit: 0
Output:
    check-pass
     M tests/test_train.py
    ?? .sdlc/work/668-train-tests-keep-light-listing/

### Call 25

Command:
    sh -ec "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/668-train-tests-keep-light-listing/checks.md | sed '1d;$d')"; echo "exit=$?"
Exit: 0
Output:
    exit=1

### Call 26

Command:
    sh -ec "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/668-train-tests-keep-light-listing/checks.md | sed '1d;$d')" && echo check-pass && uv run --group dev ruff format --check tests/test_train.py && uv run --group dev ruff check tests/test_train.py && uv run --group dev pytest -q tests/test_train.py -k "test_reusable_gate_refuses or test_a_config_written_whole_keeps_the_light_listing" 2>&1 | tail -1; git grep -n '_config(\|LIGHT_LISTED' -- README.md docs/ | head
Exit: 0
Output:
    check-pass
    1 file already formatted
    All checks passed!
    9 passed, 493 deselected in 9.99s
    docs/REFERENCE.md:2788:(`load_config()` included, so `git.base` and `git.push` are read by every command that loads the

