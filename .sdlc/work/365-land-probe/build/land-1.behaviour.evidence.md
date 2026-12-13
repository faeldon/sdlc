# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cd1b6026-2b6a-4a95-a151-3bf46572dc9d
Task: land-review

### Call 1

Command:
    ls -R .sdlc/work/365-land-probe && git diff --stat 6cf208069e854ac59c681ce3291140a294506a22...HEAD && echo "CPUS=$SDLC_CPUS" && git log --oneline -3
Exit: 0
Output:
     AGENTS.md                                          |   12 +-
     docs/REFERENCE.md                                  |   11 +-
     plugins/factory/README.md                          |   25 +-
     plugins/factory/scripts/autopilot.py               |   11 +-
     plugins/factory/scripts/factory.py                 |   16 +-
     plugins/factory/scripts/landing.py                 |  215 +-
     plugins/factory/skills/land/SKILL.md               |   10 +-
     tests/test_autopilot.py                            |   30 +-
     tests/test_factory_docs.py                         |   12 +
     tests/test_factory_loop.py                         |    2 +-
     tests/test_land.py                                 |  429 ++++
     tests/test_modules.py                              |   12 +-
     tests/test_skills.py                               |   14 +
     tests/test_train.py                                |   15 +-
     tests/test_windows.py                              |   24 +
     60 files changed, 5431 insertions(+), 42 deletions(-)
    CPUS=1
    efe0ff56 Let a host check a change before the landing's gate
    6cf20806 Make the two Linux-only test failures pass on any machine
    bf17c300 A spec sends a revert-only requirement to checks.md, not a suite test

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/365-land-probe/.sdlc/work/365-land-probe && cat intent.md spec.md decision.md
Exit: 0
Output:
    - **Host command with no prompt:** `land-check` now runs the base branch's `[land] probe` unprompted. You approved this in the spec's *Contracts touched* (⚠, "Where the factory runs a host's command").
    - **A probe that runs files under `{checkout}`:** it runs the change's own code with no prompt. That is the host's contract, but the docs don't spell it out, as the security reviewer noted in round 1.
    - **Other published interfaces, as approved in the spec:**
      - `[land] probe`, read from the base branch only (*Contracts touched*; R1).
      - The `SDLC-PROBE:` lines, `{checkout}`/`{base}` and the 60 s limit (R4–R6).
      - The new question clause and `Host's probe:` line (*Contracts touched*, the land skill's WAIT).
      - The autopilot hold and the `probe` signal kind (*Contracts touched*; R8, R10).
      - `land-check`'s `probe` key, added only on a flagged change. `plan.md` explains this departure from the Design, which keeps R2's unchanged output.
    - **Not run by anyone:** the `/sdlc-factory:land` dialog, the spec's manual landing with no probe set, and the autopilot hold end to end (a named test covers the hold).

    - IMPACT: minor — a host can newly set `[land] probe` to have the landing's question flag a change before any commit or gate; with the key unset nothing changes.

    **Undone items**

    Three of the four describe the same base-branch fault, so I propose filing it once.

    - UNDONE: pre-existing: plugins/factory/scripts/factory.py:884: `_base_factory(root)` finds the base by calling `_base(root)`, which reads `[git] base` from the on-disk `.sdlc/config.toml` of whatever checkout `root` is. `_land_readiness()`
    - UNDONE: pre-existing: [context] plugins/factory/README.md:209: the same risk-signal list already leaves out `behind` and a person's step, both of which are signals (the README says so at its `[land] behind` and person's-step passages). →
    - UNDONE: pre-existing: plugins/factory/scripts/factory.py:1276: `_base()` reads `[git] base` from the `.sdlc/config.toml` on disk in whatever checkout it's given, and `_base_factory()` reads `factory.toml` from that branch. `cmd_land` pass
    - UNDONE: pre-existing: plugins/factory/scripts/factory.py:884: `_base_factory(root)` gets the base from `_base(root)`, which reads `[git] base` from the `.sdlc/config.toml` on disk in `root`. The train's readiness recheck (`landing.py:3181

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/365-land-probe/.sdlc/work/365-land-probe && cat build/land-1.gate.md | head -60; ls checks.md decisions.md; cat notes.md findings.md | head -150; cat reviews/round-2/behaviour.md runs/land-step.md
Exit: 0
Output:
    **Gate:** I didn't run it or the whole suite. The round's record is `.sdlc/work/365-land-probe/build/round-2.gate.md` (`Scope: round`).

    **Not run:**
    - The `/sdlc-factory:land` dialog, which needs a person.
    - The spec's manual check of a landing in this repo with no probe set.
    - The autopilot hold end to end. The rework didn't touch `autopilot.py`.

    The security review already filed the `_base_factory()` issue as pre-existing, so I haven't filed it again.

    ## Evidence

    $ sh /tmp/probe365b.3GMCEr/e2e.sh <path-to-clone>/.claude/worktrees/365-land-probe
    $ sh /tmp/probe365b.3GMCEr/base.sh <path-to-clone>/.claude/worktrees/365-land-probe
    $ cd <path-to-clone>/.claude/worktrees/365-land-probe && uv run --group dev pytest -q -n 1 tests/test_land.py -k probe
    STEP: review
    ROUND: 1
    MOVES: 0
    LIMIT: 3
    SINCE: 2026-12-13T22:03:30Z
    TRAIN: 3 of 3

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/365-land-probe && git diff 6cf208069e854ac59c681ce3291140a294506a22...HEAD -- plugins docs AGENTS.md
Exit: 0
Output:
     a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
    -change's checkout given to it as `{checkout}`: the one host command a `READ_ONLY` command runs,
    -with no prompt (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
    -trusted for its last line alone, the `Skill evals:` note.
    +change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
    +`land-check` runs the same way (365), the only host commands a read-only reading
    +(`preflight`, `land-check`) runs, each with no prompt (`_base_tree()`, 325; REFERENCE.md,
    +*Your own skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
     `tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
     breaks one fails the gate, not a paid run.
     CONTRIBUTING.md, *The skills' cases*.
    @@ -341,7 +342,10 @@ through one function (`_run_check()`), the only places it runs a host's command,
     `open-seed`, which runs the base branch's `[commands] worktree_setup` once, after build's yes
     alone, the question naming it, and never under autopilot (`_run_setup()`), and `shots`, which
     starts the base branch's `[ui] serve` and runs its `[ui] shoot` for a UI reviewer's screenshots
    -(`shots()`). Landing, in `scripts/landing.py`, is the one place it commits,
    +(`shots()`), and `land-check`, which runs the base branch's `[land] probe` for each change from
    +a fresh base tree, read-only and with no prompt, reading its `SDLC-PROBE:` last line into a
    ...
    </persisted-output>

### Call 5

Command:
    ls /tmp/probe365b.3GMCEr/ 2>&1; cat /tmp/probe365b.3GMCEr/e2e.sh /tmp/probe365b.3GMCEr/base.sh 2>&1; grep -n "probe\|^def _batch\|^def _ready\|^def _host\|^def _landable\|^def _probed" tests/test_land.py | head -90
Exit: 0
Output:
    6095:        got = factory.landing.run_probe(
    6110:def test_a_probe_printing_bytes_that_arent_utf8_is_still_read(tmp_path) -> None:
    6111:    """365 R11: the probe's output is read with `errors="replace"`, so a line that isn't UTF-8
    6113:    root, tree = _probed(tmp_path)
    6114:    got = factory.landing.run_probe(
    6118:    got = factory.landing.run_probe(tree, "printf 'x\\377\\n' # {checkout}")
    6122:# A probe that refuses a change whose checkout path names `refused`, and passes the rest, logging
    6131:def test_an_unset_probe_runs_nothing_and_land_check_reads_as_before(
    6134:    """365 R2: with no `[land] probe`, no probe runs and `land-check` carries no `probe` key or
    6135:    kind; a probe that passes leaves its output exactly as it was unset."""
    6138:    _probe_main(root, "[land]\nbatch = 5\n")
    6141:        raise AssertionError("no probe runs with the key unset")
    6144:        m.setattr(factory.landing, "run_probe", never)
    6147:    assert "probe" not in entry and "probe" not in entry["signal_kinds"], entry
    6150:    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    6151:    _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
    6153:    assert (tmp_path / "probe.log").is_file(), "the probe ran"
    6158:def test_land_check_probes_each_change_once_with_its_own_checkout(
    6161:    """365 R7: `land-check` over two changes runs the probe twice, each given its own
    6165:    log = tmp_path / "probe.log"

### Call 6

Command:
    mktemp -d /tmp/probe365land.XXXXXX
Exit: 0
Output:
    /tmp/probe365land.aVwFpQ

### Call 7

Command:
    cp /tmp/probe365b.3GMCEr/e2e.sh /tmp/probe365b.3GMCEr/base.sh /tmp/probe365land.aVwFpQ/
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    sh /tmp/probe365land.aVwFpQ/e2e.sh <path-to-clone>/.claude/worktrees/365-land-probe
Exit: 0
Output:
     warnings []
    === land --by auto
    {
      "change": "001-refused",
      "state": "refused",
      "refusals": [
        "the gate is the person's: no snapshot of its last review; the host's probe refuses it: \"table empty for widget-x\""
      ],
      "filed_nits": []
    }
    exit 1
    === change sets [git] base to its own branch
    === own [git] base (001-refused)
    batch ['001-refused', '002-plain'] excluded [] clear False
      001-refused probe= the host's probe refuses it: "table empty for widget-x" | kinds ['unreviewed', 'probe']
      002-plain probe= None | kinds ['unreviewed']
     question has clause: True
     shown: ['  Host\'s probe: the host\'s probe refuses it: "table empty for widget-x"']
     warnings []
    sdlc-cases dirs before        0 after        0

### Call 9

Command:
    sh /tmp/probe365land.aVwFpQ/base.sh <path-to-clone>/.claude/worktrees/365-land-probe
Exit: 0
Output:
    === change edits probe.sh only
    001-refused the host's probe refuses it: "answered by the script on main" ['unreviewed', 'probe']
    === change also names its own branch as [git] base
    001-refused the host's probe refuses it: "answered by the script on main" ['unreviewed', 'probe']

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_autopilot.py -k probe
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................................                                [100%]
    41 passed in 25.65s

