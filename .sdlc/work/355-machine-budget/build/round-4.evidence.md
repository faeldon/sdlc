# Evidence: build/round-4.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b8fcc219-ebfb-40e8-a503-c6ff236bb3f5
Task: build

### Call 1

Command:
    ls .sdlc/work/355-machine-budget .sdlc/work/355-machine-budget/* && cat .sdlc/work/355-machine-budget/decision-1.md && git status --short && git log --oneline -3
Exit: 0
Output:
     M scripts/sdlc.py
     M tests/conftest.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_round_tests.py
     M tests/test_train.py
    ?? .sdlc/work/355-machine-budget/
    ?? tests/test_machine.py
    d9f37a6a Close 354-evidence-redact-host-patterns
    cc6ad9c5 A host can name what evidence records redact, so its own content check never ejects a change for a command the builder ran
    c02ef28b Close 352-evidence-heredoc-parts

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget/.sdlc/work/355-machine-budget && cat build/round-4.restart.md && echo ---- && cat decisions.md && echo ---- && cat notes.md && cat runs/held.md runs/step.md
Exit: 0
Output:
      - OPTION: claim its other slots anyway — the gate starts sooner after the turn frees; agents behind it stall for a whole gate run
      - WHY: R5's "one that couldn't start claims nothing"
    ----
    # Notes

    - [ ] `tests/test_modules.py`'s comment above `SHARED_CHILDREN` still says the check, the build and `claude` take "the share of `gate_jobs`"; it is now a step's share of `[machine] slots`. A comment only: the test it describes is unchanged
    - [ ] Agent sessions hold their slot for the whole session, so the default agents' room is small (4 on a 10-core machine): a landing round's five reviewers no longer all start at once there. Worth measuring after a few runs whether sessions

    - [ ] pre-existing: [context] plugins/factory/README.md:759: `mode = "auto"` sits under the `[light]` header in the config block, so a host that copies the block gets `light.mode`, an unknown key, and the mode it set is ignored. Move `mode`
    HELD: 354
    SINCE: 2026-12-13T01:46:01Z
    APPROVES: build
    RUN: 2c5383c100c3f7d19b2c416d0a73279239115fd583e263e2297c1dd2c4c91a51
    RELEASED: 2026-12-13T06:50:01Z
    STEP: build
    ROUND: 4
    LIMIT: 6
    REVIEWERS: code, security, test, behaviour, ui, ux, docs
    SINCE: 2026-12-13T09:40:28Z
    DEPTH: full

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget && git diff .sdlc/deprecations.toml && head -60 .sdlc/deprecations.toml && grep -n version .claude-plugin/plugin.json plugins/factory/.claude-plugin/plugin.json && grep -rn "2\.0\.0\|remove_in" --include=*.py --include=*.md --include=*.toml . | grep -v "^./.sdlc/work/3[0-4]" | grep -v node_modules | head -40
Exit: 0
Output:
    docs/REFERENCE.md:1380:refuses to cut any version at or past a shim's `remove_in`, a `--version` included, until the shim
    .sdlc/deprecations.toml:9:# remove_in = "2.0.0"                     # quoted X.Y.Z: the release that no longer carries it
    .sdlc/deprecations.toml:15:remove_in = "2.0.0"
    .sdlc/work/355-machine-budget/decisions.md:16:- [x] D4 (builder round 1, default): The `gate-jobs` shim's `remove_in` is 2.0.0. Going ahead unless told otherwise. → decided: a later minor
    .sdlc/work/355-machine-budget/decisions.md:17:  - OPTION: 2.0.0 — the next major, where a config key may go
    .sdlc/work/355-machine-budget/build/round-1.md:40:- DECISION: [default] The `gate-jobs` shim's `remove_in` is 2.0.0. Going ahead unless told otherwise.
    .sdlc/work/355-machine-budget/build/round-1.md:41:  - OPTION: 2.0.0 — the next major, where a config key may go
    .sdlc/work/355-machine-budget/decision-1.md:13:- ESCALATED: D4: the version that removes a config key hosts set (`remove_in = "2.0.0"`) is release policy for a published interface.
    .sdlc/work/355-machine-budget/spec.md:29:R2. `gate_jobs` keeps working, with the same meaning: the most gates at once. A gate's weight becomes `max(1, (slots * 3 // 4) // gate_jobs)`, so `gate_jobs = N` gates still fit side by side. When `g
    .sdlc/work/355-machine-budget/spec.md:150:- `uv run --quiet --script scripts/sdlc.py vet --strict` reports no problem, and `sdlc.py release`'s dry reading lists the `gate-jobs` shim as due only at its `remove_in`.
    .sdlc/work/355-machine-budget/runs/spec-draft.md:29:R2. `gate_jobs` keeps working, with the same meaning: the most gates at once. A gate's weight becomes `max(1, (slots * 3 // 4) // gate_jobs)`, so `gate_jobs = N` gates still fit side by si
    .sdlc/work/355-machine-budget/runs/spec-draft.md:150:- `uv run --quiet --script scripts/sdlc.py vet --strict` reports no problem, and `sdlc.py release`'s dry reading lists the `gate-jobs` shim as due only at its `remove_in`.
    .sdlc/work/355-machine-budget/reviews/round-1/behaviour.md:27:- `sdlc.py release --check` refuses from a change's worktree. From reading `.sdlc/deprecations.toml`, `gate-jobs` has `remove_in = "2.0.0"`, and the current version is 1.14.1.
    scripts/sdlc.py:7444:SHIM_KEYS = ("name", "remove_in", "where", "test")
    scripts/sdlc.py:7452:    a problem naming it, and is left out of `shims`. `remove_in` must be a quoted X.Y.Z, so TOML
    scripts/sdlc.py:7479:                wrong.append(f"{k} must be a " + ("quoted X.Y.Z" if k == "remove_in" else "string"))
    scripts/sdlc.py:7480:        if isinstance(entry.get("remove_in"), str) and not SEMVER_RE.match(entry["remove_in"]):
    scripts/sdlc.py:7481:            wrong.append(f"remove_in {entry['remove_in']!r} isn't X.Y.Z")
    scripts/sdlc.py:7493:    """(overdue, due): the shims a version already released still carries, `remove_in` at or
    scripts/sdlc.py:7495:    overdue = [s for s in shims if current and not _older(current, s["remove_in"])]

### Call 4

Command:
    sed -n 85,110p tests/test_machine.py && grep -rn -i "deprecat" docs/REFERENCE.md plugins/factory/README.md plugins/factory/scripts/factory.py scripts/sdlc.py | grep -i "gate.jobs\|machine" ; grep -n "2.0\|remove\|1.1[56]" .sdlc/work/355-machine-budget/plan.md .sdlc/work/355-machine-budget/checks.md | head
Exit: 0
Output:
    def test_gate_jobs_has_a_deprecation_entry() -> None:
        """R2: the alias is a shim, listed with the release that removes it."""
        shims = tomllib.loads((ROOT / ".sdlc" / "deprecations.toml").read_text(encoding="utf-8"))
        entry = next(s for s in shims.get("shim", []) if s["name"] == "gate-jobs")
        assert entry["remove_in"] and "_machine" in entry["where"] and entry["test"]
        path, _, name = entry["test"].partition("::")
        assert f"def {name}(" in (ROOT / path).read_text(encoding="utf-8")


    # ---------------------------------------------------------------- R3: the weights

    # Each pool size, with `gate_jobs` 1 and 2: the gate (and accept), agent and UI agent weights.
    WEIGHTS = [
    plugins/factory/README.md:762:# gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
    plugins/factory/scripts/factory.py:275:    # favour of `[machine] slots` (`.sdlc/deprecations.toml`'s `gate-jobs`), still read.
    plugins/factory/scripts/factory.py:953:    default; a `gate_jobs` the base branch sets is warned of as deprecated."""
    plugins/factory/scripts/factory.py:971:            "gate_jobs is deprecated: [machine] slots sets the machine's budget, and a gate's "
    .sdlc/work/355-machine-budget/plan.md:129:older reader. A host that removed `gate_jobs` on this change's advice gets the old default of one

### Call 5

Command:
    sed -n 1,40p tests/test_machine.py | grep -n "import\|ROOT" && sed -n 960,980p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if "slots" in table:
            value = table["slots"]
            if isinstance(value, int) and not isinstance(value, bool) and value >= 1:
                slots = value
            else:
                warnings.append(
                    "machine.slots must be a whole number of 1 or more, so the usable cores run"
                )
        if "gate_jobs" in base:
            warnings.append(
                "gate_jobs is deprecated: [machine] slots sets the machine's budget, and a gate's "
                "weight in it is the plugin's; gate_jobs still bounds the gates at once"
            )
        return machine_of(slots or usable_cores(), gate_jobs), warnings


    def machine_of(slots: int, gate_jobs: int = 1) -> dict:
        """The machine's budget a step reads: `slots`, `gate_jobs` and a gate's weight in the pool."""
        slots = max(1, slots)
        return {"slots": slots, "gate_jobs": gate_jobs,

### Call 6

Command:
    uv run --group dev pytest tests/test_machine.py::test_gate_jobs_has_a_deprecation_entry -q
Exit: 1
Output:
    ____________________ test_gate_jobs_has_a_deprecation_entry ____________________

        def test_gate_jobs_has_a_deprecation_entry() -> None:
            """R2: the alias is a shim, listed with the release that removes it."""
            shims = tomllib.loads((ROOT / ".sdlc" / "deprecations.toml").read_text(encoding="utf-8"))
            entry = next(s for s in shims.get("shim", []) if s["name"] == "gate-jobs")
            assert entry["remove_in"] and "_machine" in entry["where"] and entry["test"]
            # D4, the person's answer: a later minor, never a major. Removing it in the very next
            # release would give hosts no release that warns, so it is past the current version, in
            # the same major, at a minor boundary.
            manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
            current = tuple(int(n) for n in manifest["version"].split("."))
            remove_in = tuple(int(n) for n in entry["remove_in"].split("."))
    >       assert remove_in[0] == current[0] and remove_in[2] == 0 and remove_in > current
    E       assert (2 == 1)

    tests/test_machine.py:109: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_gate_jobs_has_a_deprecation_entry - assert...
    1 failed in 1.03s

### Call 7

Command:
    grep -n -i "remove_in\|deprecat\|D4\|2\.0" .sdlc/work/355-machine-budget/plan.md .sdlc/work/355-machine-budget/checks.md
Exit: 0
Output:
    .sdlc/work/355-machine-budget/plan.md:36:- `.sdlc/factory.toml`: drop `gate_jobs = 1`, comment updated. `.sdlc/deprecations.toml`: the
    .sdlc/work/355-machine-budget/plan.md:48:   `cfg["gate_jobs"]`; the deprecation warning and shim entry.
    .sdlc/work/355-machine-budget/plan.md:109:- R2: `test_gate_jobs_still_bounds_the_gates_at_once`, `test_gate_jobs_has_a_deprecation_entry`.

### Call 8

Command:
    sed -n 34,40p .sdlc/work/355-machine-budget/plan.md && sed -n 105,112p .sdlc/work/355-machine-budget/plan.md && grep -n "^## " .sdlc/work/355-machine-budget/plan.md
Exit: 0
Output:
    - `plugins/factory/agents/*.md` with `Bash`: one plain-words line on `SDLC_CPUS` and `check`.
    - `plugins/factory/README.md`, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `AGENTS.md`: the docs.
    - `.sdlc/factory.toml`: drop `gate_jobs = 1`, comment updated. `.sdlc/deprecations.toml`: the
      `gate-jobs` shim.
    - Tests: `tests/test_machine.py` (new) for R1–R11 and R13's new behaviour;
      `tests/test_gate_queue.py`, `tests/test_hand_gate.py`, `tests/test_factory_gate.py`,
      `tests/test_factory_park.py`, `tests/test_factory_agent.py`, `tests/test_autopilot.py`,

    ## Tests

    - R1: `test_machine_slots_default_to_the_usable_cores`, `test_machine_slots_are_read_from_the_base_branch`, `test_a_bad_machine_slots_warns_and_keeps_the_default` (test_machine.py).
    - R2: `test_gate_jobs_still_bounds_the_gates_at_once`, `test_gate_jobs_has_a_deprecation_entry`.
    - R3: `test_step_weights_are_the_plugins`.
    - R4: `test_each_kind_of_step_waits_for_its_weight` (parametrized: gate, check, accept, precheck, agent).
    - R5: `test_a_heavy_step_is_not_starved_by_light_ones`, `test_a_step_does_not_wait_behind_one_that_cannot_start`; `test_a_freed_slot_goes_to_the_landing_first` still passes.
    14:## Files to change
    44:## Work order
    106:## Tests
    125:## Rollback

### Call 9

Command:
    python3 - <<'EOF'
    p='.sdlc/work/355-machine-budget/plan.md'
    s=open(p).read()
    s=s.replace("""`.sdlc/deprecations.toml`: the
      `gate-jobs` shim.""","""`.sdlc/deprecations.toml`: the
      `gate-jobs` shim, `remove_in = "1.16.0"` (round 4, D4's answer "a later minor": this change
      ships in 1.15.0, so 1.16.0 is the first minor after a release that warns).""")
    s=s.replace("""- R2: `test_gate_jobs_still_bounds_the_gates_at_once`, `test_gate_jobs_has_a_deprecation_entry`.""","""- R2: `test_gate_jobs_still_bounds_the_gates_at_once`, `test_gate_jobs_has_a_deprecation_entry` (which also pins D4: `remove_in` a minor of the current major, past the current version).""")
    open(p,'w',newline="\n").write(s)
    EOF
    git diff --stat; grep -n "1.16.0\|pins D4" .sdlc/work/355-machine-budget/plan.md
Exit: 0
Output:
     scripts/factory_records.py                   |  74 ++-
     scripts/sdlc.py                              | 204 ++++----
     tests/conftest.py                            |   8 +
     tests/in_process.py                          |   4 +-
     tests/test_autopilot.py                      |  24 +-
     tests/test_board.py                          |  22 +
     tests/test_factory_agent.py                  |   2 +-
     tests/test_factory_gate.py                   |  47 +-
     tests/test_factory_loop.py                   |   4 +-
     tests/test_factory_park.py                   |  29 +-
     tests/test_gate_queue.py                     |  80 ++--
     tests/test_hand_gate.py                      | 155 +++++--
     tests/test_land.py                           |   2 +-
     tests/test_modules.py                        |   2 +-
     tests/test_round_tests.py                    |   6 +-
     tests/test_train.py                          |  16 +-
     34 files changed, 1129 insertions(+), 517 deletions(-)
    37:  `gate-jobs` shim, `remove_in = "1.16.0"` (round 4, D4's answer "a later minor": this change
    38:  ships in 1.15.0, so 1.16.0 is the first minor after a release that warns).
    110:- R2: `test_gate_jobs_still_bounds_the_gates_at_once`, `test_gate_jobs_has_a_deprecation_entry` (which also pins D4: `remove_in` a minor of the current major, past the current version).

### Call 10

Command:
    uv run --group dev pytest tests/test_machine.py::test_gate_jobs_has_a_deprecation_entry tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read tests/test_deprecations.py -q
Exit: 0
Output:
    .............................                                            [100%]
    29 passed in 4.70s

### Call 11

Command:
    uv run --group dev ruff check tests/test_machine.py && uv run --group dev ruff format --check tests/test_machine.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 12

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

