"""445: what a factory build round's gate leaves out, and what brings it back.

`./check.sh --round`, the round gate this repo's `[commands] round_check` runs (`--round
--remote`, on GitHub Actions or, falling back, here), runs every step `./check.sh` runs,
passing pytest `--round` (`conftest.py`). Under it the `tmp_path` tests of each file in `TRIGGERS`
are left out unless the round's changed paths, one a line in `SDLC_CHANGED`, hold one of that
file's triggers. They build scratch repos and run real trains and retrospectives: about 160 s of a
404 s gate, for code most rounds never touch. The landing gate runs `./check.sh` plainly, which
leaves nothing out, so a fault they find is found later, never missed. `./check.sh --rest` (484)
runs exactly the tests the round left out for the same `SDLC_CHANGED`, a landing's `[commands]
land_rest`, which this repo no longer sets (565). On GitHub Actions, `tests/remote_gate.py`
leaves out the same files.

657: with a current impact map (`impact-map.json` in the git common dir, rebuilt by hand within
two days, from a checkout whose base branch is current: `uv run --group dev --with coverage python
tests/impact_map.py build`), `conftest.py` then leaves out every test none of whose reads
`SDLC_CHANGED` holds (`tests/impact_gate.py`), here and on the runners. `--rest` stays the
complement of this file's leave-out alone, so it no longer runs all a narrowed round left out.
"""

from __future__ import annotations

from pathlib import Path

_LANDING = (
    "plugins/factory/scripts/landing.py",
    "plugins/factory/scripts/train.py",
    "plugins/factory/scripts/round_edits.py",
    "tests/in_process.py",
    "tests/train_driver.py",
)
# Each file whose `tmp_path` tests a round leaves out, and the paths that bring them back: the
# file itself, the helper module its family shares, and the code its slow tests cover.
TRIGGERS: dict[str, tuple[str, ...]] = {
    # Close's lock comes back on close's own code as well as the landing's.
    "tests/test_close_lock.py": (
        "tests/test_close_lock.py",
        "tests/train_helpers.py",
        "scripts/closing.py",
        *_LANDING,
    ),
    **{
        f"tests/{name}.py": (f"tests/{name}.py", "tests/train_helpers.py", *_LANDING)
        for name in (
            "test_train",
            "test_train_gate",
            "test_train_loop",
            "test_train_marshal",
            "test_train_patch",
            "test_train_resolve",
        )
    },
    # A train's landings through close (817 R5) build their changes with the train's helpers.
    "tests/test_land.py": (
        "tests/test_land.py",
        "tests/land_helpers.py",
        "tests/train_helpers.py",
        *_LANDING,
    ),
    **{
        f"tests/{name}.py": (f"tests/{name}.py", "tests/land_helpers.py", *_LANDING)
        for name in ("test_land_question", "test_land_checks", "test_land_base")
    },
    "tests/test_retro.py": (
        "tests/test_retro.py",
        "scripts/retro.py",
        "scripts/register_file.py",
        "scripts/register_github.py",
        "tests/issue_history.py",
    ),  # fmt: skip
}
# What those files import or load that brings none of their tests back, and why. Each is shared
# with test files that always run, which catch most of a change to it there, and the landing's
# full gate catches the rest. `test_round_gate.py` fails on a load named in neither list.
UNTRIGGERED: dict[str, str] = {
    "scripts/sdlc.py": "loaded by nearly every test file",
    "plugins/factory/scripts/factory.py": "loaded by every factory test file",
    "tests/factory_helpers.py": "the factory tests' shared helpers",
    "tests/intents.py": "intent text shared by the factory tests",
    "tests/uv_run.py": "the `uv run --script` helper shared by the suite",
    "scripts/closing.py": "close's own: test_close_lock.py's trigger, tested by the close tests",
    "scripts/run_records.py": "the one reader of a run's records, loaded by both scripts",
    "scripts/metrics.py": "tested by test_metrics.py",
    "scripts/retro.py": "test_retro.py's trigger; test_land.py only empties a cache of it",
    "plugins/factory/scripts/evidence.py": "tested by test_evidence.py",
    "plugins/factory/scripts/holding.py": "tested by test_holding.py",
    "plugins/factory/scripts/parking.py": "tested by test_factory_park.py",
    "plugins/factory/scripts/machine_pool.py": "tested by test_machine.py and test_gate_queue.py",
    "plugins/factory/scripts/patch_round.py": (
        "tested by test_patch_round.py; the landing's full gate runs the rest"
    ),
    "tests/test_nothing_local.py": "test_land_base.py borrows its scan; it runs every round itself",
}


def left_out(changed: str | None) -> list[str]:
    """The files in `TRIGGERS` none of whose triggers is a line of `changed`, sorted: every one
    when nothing changed, and none when `changed` is None, no `SDLC_CHANGED` at all."""
    if changed is None:
        return []
    paths = set(changed.splitlines())
    return sorted(path for path, triggers in TRIGGERS.items() if paths.isdisjoint(triggers))


def deselect(items: list, changed: str | None, root: Path) -> tuple[list, list]:
    """`items` split into those a round keeps and those it leaves out, each in its order: a test
    is left out when it takes `tmp_path` and its file, relative to `root`, is `left_out()`."""
    out = set(left_out(changed))
    kept, dropped = [], []
    for item in items:
        path = Path(item.path)
        rel = path.relative_to(root).as_posix() if path.is_relative_to(root) else None
        gone = rel in out and "tmp_path" in item.fixturenames
        (dropped if gone else kept).append(item)
    return kept, dropped
