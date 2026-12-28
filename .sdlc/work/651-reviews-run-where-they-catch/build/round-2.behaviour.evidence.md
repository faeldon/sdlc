# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1846cf70-6b2c-4906-928f-cd345da4261c
Task: review

### Call 1

Command:
    ls .sdlc/work/651-reviews-run-where-they-catch .sdlc/work/651-reviews-run-where-they-catch/build; cat .sdlc/work/651-reviews-run-where-they-catch/build/round-2.gate.md | head -30; cat .sdlc/work/651-reviews-run-where-they-catch/checks.md; git status --short | head
Exit: 0
Stages: 0 0
Output:
    reads a file as one record, and the space class between words matches across a rewrap; a gone
    phrase found runs `false`, the last command of its `&&` list, which fails the check.

    ```sh
    grep -Ezq "a[[:space:]]+Tier[[:space:]]+2's[[:space:]]+add[[:space:]]+the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+too" plugins/factory/README.md plugins/factory/scripts/tuning.py && false
    grep -Ezq 'and[[:space:]]+"test"[[:space:]]+for[[:space:]]+a[[:space:]]+Tier[[:space:]]+2' plugins/factory/README.md plugins/factory/scripts/tuning.py && false
    grep -Ezq "the[[:space:]]+run's[[:space:]]+full-depth[[:space:]]+reviewers[[:space:]]+read[[:space:]]+its[[:space:]]+diff" plugins/factory/README.md plugins/factory/scripts/tuning.py && false
    grep -Ezq "the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+at[[:space:]]+Tier[[:space:]]+2" plugins/factory/README.md plugins/factory/scripts/tuning.py && false
    grep -Ezq "screenshots[[:space:]]+match[[:space:]]+the[[:space:]]+base's" plugins/factory/README.md
    ```
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/build.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/scripts/train.py
     M plugins/factory/scripts/tuning.py
     M plugins/factory/skills/build/SKILL.md

### Call 2

Command:
    sed -n '/^```sh/,/^```$/p' .sdlc/work/651-reviews-run-where-they-catch/checks.md | grep -v '^```' > /tmp/chk651.sh; for i in 1 2 3 4 5; do :; done
    # evaluate expectations without running the file: just the greps
    for p in "a[[:space:]]+Tier[[:space:]]+2's[[:space:]]+add[[:space:]]+the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+too" 'and[[:space:]]+"test"[[:space:]]+for[[:space:]]+a[[:space:]]+Tier[[:space:]]+2' "the[[:space:]]+run's[[:space:]]+full-depth[[:space:]]+reviewers[[:space:]]+read[[:space:]]+its[[:space:]]+diff" "the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+at[[:space:]]+Tier[[:space:]]+2"; do grep -Ezq "$p" plugins/factory/README.md plugins/factory/scripts/tuning.py && echo FOUND "$p" || echo absent; done
    grep -Ezq "screenshots[[:space:]]+match[[:space:]]+the[[:space:]]+base's" plugins/factory/README.md && echo last-found || echo last-missing
    grep -n "left-out\|base-shots\|stays out of a Tier 1" plugins/factory/README.md | head -30
    grep -n "def record_ui_left_out\|def shots_left_out\|def left_out_of\|base-shots\|base_shots" plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    last-found
    1349:stop), each PNG's hash vouched in the change folder's `build/base-shots.md`; a build round's ui or
    1352:vouched `build/round-<N>.left-out.md` instead, which `verdicts`, the board's review step and the
    1413:  build/round-<N>.left-out.md   LEFT-OUT: <reviewer>: <why> lines, the ui or ux review a build
    1417:  build/base-shots.md           SHOT: <png> <sha256> lines, the base set's hashes, written by the
    plugins/factory/scripts/factory.py:12197:        if task == "build" and base_shots_due(root, folder, cfg):
    plugins/factory/scripts/factory.py:12214:                take_base_shots(root, folder, cfg)
    plugins/factory/scripts/factory.py:15960:    `base_shots_dir()`, 651), with `shots.json` saying what ran and how it
    plugins/factory/scripts/factory.py:16020:def base_shots_dir(root: Path, folder: Path) -> Path:
    plugins/factory/scripts/factory.py:16039:def base_shots_due(root: Path, folder: Path, cfg: dict) -> bool:
    plugins/factory/scripts/factory.py:16047:    if (base_shots_dir(root, folder) / "shots.json").exists():
    plugins/factory/scripts/factory.py:16055:def take_base_shots(root: Path, folder: Path, cfg: dict) -> dict | None:
    plugins/factory/scripts/factory.py:16057:    stands, while `base_shots_due()`: the set's record, its `problem` saying why a shot failed, or
    plugins/factory/scripts/factory.py:16059:    if not base_shots_due(root, folder, cfg):
    plugins/factory/scripts/factory.py:16062:    where = base_shots_dir(root, folder)
    plugins/factory/scripts/factory.py:16070:# The base set's PNGs, each `SHOT: <name> <sha256>`, as `take_base_shots()` shot them: vouched in
    plugins/factory/scripts/factory.py:16072:BASE_SHOTS_RECORD = Path("build") / "base-shots.md"
    plugins/factory/scripts/factory.py:16104:def shots_left_out(
    plugins/factory/scripts/factory.py:16133:def record_ui_left_out(root: Path, folder: Path, n: int, role: str, why: str) -> str | None:
    plugins/factory/scripts/factory.py:16153:def left_out_of(root: Path, folder: Path, n: int | None) -> list[dict]:

### Call 3

Command:
    sed -n 16060,16200p plugins/factory/scripts/factory.py; sed -n 1405,1425p plugins/factory/README.md; grep -n "Tier 1's light" plugins/factory/README.md
Exit: 0
Output:
      build/round-<N>.files         what each round's build left, hashed by path
      build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
                                    answers wrote; read only while the records ledger vouches for it
      build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
                                    skips a run's first report laid out, written beside it by agent
                                    --task build alone; read at the light depth, only while the
                                    records ledger vouches for it
      build/round-<N>.left-out.md   LEFT-OUT: <reviewer>: <why> lines, the ui or ux review a build
                                    round left out and why, written by agent when that session's
                                    screenshots match the base set's; read for ui and ux alone, only
                                    while the records ledger vouches for it
      build/base-shots.md           SHOT: <png> <sha256> lines, the base set's hashes, written by the
                                    first build session that shot it; read only while the records
                                    ledger vouches for it
      build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again
                                    (D<k>) sent to the builder in round N; read only while the
                                    records ledger vouches for it
      build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;
                                    read only while the records ledger vouches for it, as every
                                    landing gate, build and accept record is

### Call 4

Command:
    grep -n "forg\|left_out\|base_shots\|base-shots" tests/test_factory_ui.py | head -40
Exit: 0
Stages: 0 0
Output:
    706:def test_a_landing_round_s_ui_review_is_never_left_out(tmp_path, capsys, claude) -> None:
    709:    assert factory.shots_left_out(root, folder, "land-review", "ui", [], {"taken": True}) is None
    712:    assert factory.shots_left_out(root, folder, "review", "ui", paths, record) == MATCHED
    714:        assert factory.shots_left_out(root, folder, task, "ui", paths, record) is None, task
    717:def test_a_forged_line_for_another_role_is_never_vouched(tmp_path, capsys, claude) -> None:
    721:    root, folder = _shot_base_then_built(tmp_path / "forged", capsys)
    722:    forged = folder / "build" / "round-1.left-out.md"
    723:    forged.write_text("LEFT-OUT: code: x\nLEFT-OUT: security: x\n", encoding="utf-8")
    725:    assert code == 0 and "left_out" not in out and len(claude()) == 1, out
    726:    assert not factory.vouched(root, folder, forged), "the forged lines stay unvouched"
    727:    assert factory.left_out_of(root, folder, 1) == []
    737:    assert factory.left_out_of(root, folder, 1) == [{"role": "ui", "why": MATCHED}]
    743:def test_forged_shots_never_leave_a_review_out(tmp_path, capsys, claude, monkeypatch) -> None:
    750:    base = factory.base_shots_dir(root, folder)
    757:    assert code == 0 and "left_out" not in out and len(claude()) == 1, out
    764:    base = factory.base_shots_dir(root, folder)
    767:    assert factory.shots_left_out(root, folder, "review", "ui", paths, record) is None
    773:    assert factory.shots_left_out(root, folder, "review", "ui", paths, record) is None
    776:def test_a_forged_left_out_record_reads_as_none(tmp_path, capsys) -> None:
    783:    assert "ui" in out["missing"] and out["panel"]["left_out"] == [], out

### Call 5

Command:
    uv run --group dev pytest tests/test_factory_ui.py -q -n 2 -k "left_out or forged or match or base" 2>&1 | tail -8; grep -n "Tier 1" plugins/factory/README.md | sed -n 1,40p | grep -i "light\|test reviewer"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 5.58s

