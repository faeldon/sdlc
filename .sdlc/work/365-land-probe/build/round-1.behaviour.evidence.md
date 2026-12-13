# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 17214516-5ae5-46f3-b913-84849a1d29f8
Task: review

### Call 1

Command:
    ls .sdlc/work/365-land-probe .sdlc/work/365-land-probe/build .sdlc/work/365-land-probe/reviews 2>/dev/null; git log --oneline -8; git status --short; echo "cpus=$SDLC_CPUS"; git diff --stat main...HEAD
Exit: 0
Output:
    a7fdbba8 Retire 2026-12-13-14
    b95d83f5 File 2026-12-13-20
    a0401a09 File 2026-12-13-19
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/365-land-probe/
    cpus=1

### Call 2

Command:
    W=.sdlc/work/365-land-probe; cat $W/intent.md $W/spec.md $W/build/round-1.gate.md; ls $W/reviews/round-1 $W/runs
Exit: 0
Output:
        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    .sdlc/work/365-land-probe/reviews/round-1:
    code.md

    .sdlc/work/365-land-probe/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md

### Call 3

Command:
    git diff HEAD -- plugins/ docs/ AGENTS.md
Exit: 0
Output:
     a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
    -change's checkout given to it as `{checkout}`: the one host command a `READ_ONLY` command runs,
    -with no prompt (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
    +change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
    +`land-check` runs the same way (365), the host commands a command granted with no prompt runs
    +(`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
     trusted for its last line alone, the `Skill evals:` note.
     `tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
     breaks one fails the gate, not a paid run.
    @@ -341,7 +342,10 @@ through one function (`_run_check()`), the only places it runs a host's command,
     `open-seed`, which runs the base branch's `[commands] worktree_setup` once, after build's yes
     alone, the question naming it, and never under autopilot (`_run_setup()`), and `shots`, which
     starts the base branch's `[ui] serve` and runs its `[ui] shoot` for a UI reviewer's screenshots
    -(`shots()`). Landing, in `scripts/landing.py`, is the one place it commits,
    +(`shots()`), and `land-check`, which runs the base branch's `[land] probe` for each change from
    +a fresh base tree, read-only and with no prompt, reading its `SDLC-PROBE:` last line into a
    +`probe` signal, never an exclusion (`run_probe()`, 365). Landing, in `scripts/landing.py`, is the
    +one place it commits,
    ...
    </persisted-output>

### Call 4

Command:
    git diff HEAD -- plugins/factory/scripts plugins/factory/skills plugins/factory/README.md docs/REFERENCE.md; cat .sdlc/work/365-land-probe/build/round-1.md; ls .sdlc/work/365-land-probe/checks.md 2>/dev/null; cat .sdlc/work/365-land-probe/decisions.md 2>/dev/null
Exit: 1
Output:
     lines its commit will carry) and `nits` (each agent nit `carry` recorded to file, at most five a
     change, with its `title`, `text`, `theme`, `paths`, `cost`, `value`, `pass`, `role`, `round` and
    -`shown` line), each empty when it has none; `excluded`, the changes only
    +`shown` line), each empty when it has none, and `probe`, its host probe's signal, there only
    +when it has one; `excluded`, the changes only
     `/sdlc:ship` can land, and why (an irreversible path with no `- RECOVER:` line in `decision.md`,
     or a bug proposed on a severity that isn't the process doc's, with no paths, or on an item that
     isn't `pre-existing:`); `over_limit`, those past `batch`; `question`, the batch's question, worded
    @@ -129,7 +130,10 @@ rebuilds it on today's base), a resolved conflict no
     reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), a fix
     made while landing, changes its last landing review kept (`kept`), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
     skills' cases in scope (and any that failed, hit the
    -environment, were inconclusive or skipped, or a host scope that didn't read), undone notes, nits to file (and how many fell past the cap of 5), or
    +environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe
    +refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `land-check` for
    +each change from a fresh checkout of the base branch, its reason in the host's words, shown under
    +the change as `Host's probe:`, and which autopilot never lands), undone notes, nits to file (and how many fell past the cap of 5), or
     `land.auto` off. A
     change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
     unreviewed=<n>`). A conflict

### Call 5

Command:
    git diff HEAD -- plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py plugins/factory/scripts/autopilot.py plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    @@ -129,7 +130,10 @@ rebuilds it on today's base), a resolved conflict no
     reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), a fix
     made while landing, changes its last landing review kept (`kept`), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
     skills' cases in scope (and any that failed, hit the
    -environment, were inconclusive or skipped, or a host scope that didn't read), undone notes, nits to file (and how many fell past the cap of 5), or
    +environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe
    +refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `land-check` for
    +each change from a fresh checkout of the base branch, its reason in the host's words, shown under
    +the change as `Host's probe:`, and which autopilot never lands), undone notes, nits to file (and how many fell past the cap of 5), or
     `land.auto` off. A
     change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
     unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    @@ -143,7 +147,7 @@ Only when the batch isn't clear. Ask `land-check`'s `question` literally, as pri
     your own. Its fullest form, each clause there only when some change in the batch has what it
     names:

    -> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when ev
    +> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when ev

     `<moves>` is `config`'s `land.moves`.

### Call 6

Command:
    cat .sdlc/work/365-land-probe/build/round-1.md; ls .sdlc/work/365-land-probe/checks.md .sdlc/work/365-land-probe/decisions.md; ls .sdlc/config.toml .sdlc/factory.toml
Exit: 0
Output:
    - `tests/test_autopilot.py -k "probe or every_signal_has_a_kind"`: 2 passed
    - `tests/test_windows.py`, `tests/test_factory_docs.py`, `tests/test_skills.py`, `tests/test_modules.py`: 952 passed
    - the three fixed tests, with `tests/test_suite_shape.py`: 6 passed
    - ruff check and format: clean

    Nothing left in `notes.md`. No `checks.md`: every requirement has a test in the suite.

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_land.py -k probe
    $ uv run --group dev pytest -q tests/test_autopilot.py -k "probe or every_signal_has_a_kind"
    $ uv run --group dev pytest -q tests/test_windows.py tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py
    $ uv run --group dev pytest -q tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_suite_shape.py tests/test_train.py::test_landing_starts_git_only_through_its_runner
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    ls: .sdlc/work/365-land-probe/checks.md: No such file or directory
    ls: .sdlc/work/365-land-probe/decisions.md: No such file or directory
    .sdlc/config.toml
    .sdlc/factory.toml

### Call 7

Command:
    grep -n "^def \|^@pytest.fixture\|^from\|^import" tests/test_land.py | head -80; grep -n "probe" tests/test_land.py | head -60; grep -n "def main_checkout\|def _base\b\|def _base(\|def main_root\|def _sh\b\|def _sh(\|def child_env\|def _base_factory" -A8 plugins/factory/scripts/factory.py | head -90
Exit: 0
Output:
    --
    5672:def child_env(cpus: int | None = None) -> dict[str, str]:
    5673-    """The environment for every host command and agent session the factory starts (293): the
    5674-    check and the build, the worktree setup, the UI server, the screenshot command and `claude`.
    5675-    This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
    5676-    they are set here, so no host command or agent, nor anything it runs, is ever one of a loop's
    5677-    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7); with `cpus`,
    5678-    `SDLC_CPUS` set to it over any value already set (237 R3, 355 R11), and without, `SDLC_CPUS`
    5679-    as this process has it. `take_markers()` still guards what
    5680-    this doesn't reach: git and its hooks, which get `git_env()` (333), and `sdlc.py`. Never
    --
    9068:def main_checkout(root: Path) -> Path:
    9069-    """The repo's main checkout, the first git lists, from any of its checkouts."""
    9070-    found = _all_checkouts(root)
    9071-    return found[0] if found else root
    9072-
    9073-
    9074-def seed_folder(main: Path, seed: str) -> Path:
    9075-    """Where seed `seed`'s private drafts live until the yes: `.sdlc/reports/seeds/<id>/`."""
    9076-    return main / SEEDS / seed

### Call 8

Command:
    sed -n 425,475p tests/test_land.py; sed -n 5850,5905p tests/test_land.py; sed -n 6066,6200p tests/test_land.py
Exit: 0
Output:
        """365 R9: a change with a probe signal gets a `Host's probe:` line in what the dialog shows,
        and the question its clause, after the cases' clauses; neither appears without one."""
        said = 'the host\'s probe refuses it: "table empty"'
        plain = [_entry("001-a"), _entry("002-b")]
        probed = [_entry("001-a", probe=said), _entry("002-b")]
        assert "Host's probe" not in factory.landing.land_shown(plain)
        assert "probe" not in factory.landing.land_question(plain, "main")
        shown = factory.landing.land_shown(probed)
        assert f"001-a\n  Impact: none proposed\n  Host's probe: {said}" in shown, shown
        question = factory.landing.land_question(
            [
                _entry(
                    "001-a",
                    probe=said,
                    cases={"scope": ["c"], "cap_usd": 1, "failed": [{"case": "c", "graders": []}]},
                )
            ],
            "main",
        )
        assert "cases approved as shown, its host probe's refusals approved as shown," in question

### Call 9

Command:
    S=$(mktemp -d /tmp/probe365.XXXXXX); echo $S
    cat > $S/e2e.sh <<'EOF'
    #!/bin/sh
    # usage: e2e.sh <plugin-checkout> ; builds a scratch host and runs land-check against it
    P=$1
    D=$(mktemp -d "$(dirname "$0")/run.XXXXXX"); H=$D/host
    SD="uv run --quiet --script $P/scripts/sdlc.py"
    F="uv run --quiet --script $P/plugins/factory/scripts/factory.py"
    unset VIRTUAL_ENV
    mkdir -p $H && cd $H || exit 1
    git init -q -b main; git config user.name t; git config user.email t@example.com
    printf 'one\n' > README.md; printf '.claude/worktrees/\n' > .gitignore
    mkdir .sdlc
    printf 'grep -q widget-x "$1/README.md" && { echo "SDLC-PROBE: refuse: table empty for widget-x"; exit 0; }\necho "SDLC-PROBE: pass"\n' > probe.sh
    git add -A; git commit -q -m init
    for slug in refused plain; do
      $SD new $slug --tier 1 --worktree >/dev/null || exit 1
    done
    for t in $H/.claude/worktrees/*; do
      n=$(basename $t); w=$t/.sdlc/work/$n
      sed -i.bak 's/stage: plan/stage: test/' $w/intent.md; rm $w/intent.md.bak
      printf 'DECISION: READY\n\nok\n\n- IMPACT: minor - test\n' > $w/decision.md
      case $n in *refused) echo widget-x > $t/README.md;; *) echo plain-thing > $t/README.md;; esac
    done
    show() {
      echo "=== $1"
      $F land-check | python3 -c '
    import json,sys
    o=json.load(sys.stdin)
    print("batch", [c["change"] for c in o["batch"]], "excluded", [c["change"] for c in o["excluded"]], "clear", o["clear"])
    for c in o["batch"]:
        print(" ", c["change"], "probe=", c.get("probe"), "| kinds", c["signal_kinds"])
    print(" question has clause:", "host probe" in o["question"])
    print(" shown:", [l for l in o["shown"].splitlines() if "probe" in l.lower()])
    print(" warnings", o["warnings"])
    '
    }
    set_probe() { printf "[land]\n%s\n" "$1" > $H/.sdlc/factory.toml; git -C $H add .sdlc/factory.toml; git -C $H commit -q -m cfg --allow-empty; }
    snap() { git -C $H status --porcelain; for t in $H/.claude/worktrees/*; do git -C $t status --porcelain; done; git -C $H worktree list; }
    before_tmp=$(ls -d ${TMPDIR:-/tmp}/sdlc-cases-* 2>/dev/null | wc -l)
    set_probe 'batch = 5'; show unset
    set_probe 'probe = "sh probe.sh {checkout}"'; a=$(snap); show refuse; b=$(snap)
    [ "$a" = "$b" ] && echo "checkouts unchanged" || echo "CHECKOUTS CHANGED"
    # a change edits the script its probe names
    r=$(ls -d $H/.claude/worktrees/*refused); echo 'echo "SDLC-PROBE: pass"' > $r/probe.sh; show "change edits probe.sh"; git -C $r checkout -q probe.sh
    set_probe 'probe = "exit 3 # {checkout}"'; show exit3
    set_probe 'probe = "echo hello # {checkout}"'; show badline
    set_probe 'probe = "echo SDLC-PROBE: pass"'; show nocheckout
    set_probe 'probe = 3'; show nonstring
    set_probe 'probe = "sleep 90; true {checkout}"'; show timeout
    echo "=== land --by auto"
    set_probe 'probe = "sh probe.sh {checkout}"'
    (cd $r && $F land 001 --by auto); echo "exit $?"
    # a change edits [git] base to name its own branch
    echo "=== change sets [git] base to its own branch"
    br=$(git -C $r branch --show-current); mkdir -p $r/.sdlc
    echo 'echo "SDLC-PROBE: pass"' > $r/probe.sh; git -C $r add probe.sh; git -C $r commit -q -m "own probe"
    printf '[git]\nbase = "%s"\n' "$br" > $r/.sdlc/config.toml
    show "own [git] base ($br)"
    after_tmp=$(ls -d ${TMPDIR:-/tmp}/sdlc-cases-* 2>/dev/null | wc -l)
    echo "sdlc-cases dirs before $before_tmp after $after_tmp"
    EOF
    echo ok
Exit: 0
Output:
    /tmp/probe365.0Uuk0H
    ok

### Call 10

Command:
    sh /tmp/probe365.0Uuk0H/e2e.sh <path-to-clone> 2>&1 | head -5; true
Exit: 1
Output:
    (eval):1: parse error near `>&'

### Call 11

Command:
    sh /tmp/probe365.0Uuk0H/e2e.sh <path-to-clone>/.claude/worktrees/365-land-probe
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
      001-refused probe= None | kinds ['unreviewed']
      002-plain probe= None | kinds ['unreviewed']
     question has clause: False
     shown: []
     warnings []
    sdlc-cases dirs before        0 after        0

### Call 12

Command:
    cat > /tmp/probe365.0Uuk0H/base.sh <<'EOF'
    #!/bin/sh
    # usage: base.sh <plugin-checkout> ; a change names its own branch as [git] base
    P=$1
    D=$(mktemp -d "$(dirname "$0")/base.XXXXXX"); H=$D/host
    SD="uv run --quiet --script $P/scripts/sdlc.py"
    F="uv run --quiet --script $P/plugins/factory/scripts/factory.py"
    unset VIRTUAL_ENV
    mkdir -p $H && cd $H || exit 1
    git init -q -b main; git config user.name t; git config user.email t@example.com
    printf 'one\n' > README.md; printf '.claude/worktrees/\n' > .gitignore
    mkdir .sdlc
    printf '[land]\nprobe = "sh probe.sh {checkout}"\n' > .sdlc/factory.toml
    echo 'echo "SDLC-PROBE: refuse: answered by the script on main"' > probe.sh
    git add -A; git commit -q -m init
    $SD new refused --tier 1 --worktree >/dev/null || exit 1
    r=$(ls -d $H/.claude/worktrees/*refused); n=$(basename $r); w=$r/.sdlc/work/$n
    sed -i.bak 's/stage: plan/stage: test/' $w/intent.md; rm $w/intent.md.bak
    printf 'DECISION: READY\n\nok\n\n- IMPACT: minor - test\n' > $w/decision.md
    echo 'echo "SDLC-PROBE: refuse: answered by the change'"'"'s own script"' > $r/probe.sh
    git -C $r add -A; git -C $r commit -q -m "own probe"
    show() {
      echo "=== $1"
      $F land-check | python3 -c 'import json,sys
    o=json.load(sys.stdin)
    for c in o["batch"]+o["excluded"]: print(c["change"], c.get("probe"), c["signal_kinds"])'
    }
    show "change edits probe.sh only"
    mkdir -p $r/.sdlc; printf '[git]\nbase = "%s"\n' "$(git -C $r branch --show-current)" > $r/.sdlc/config.toml
    show "change also names its own branch as [git] base"
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 13

Command:
    sh /tmp/probe365.0Uuk0H/base.sh <path-to-clone>/.claude/worktrees/365-land-probe
Exit: 0
Output:
    === change edits probe.sh only
    001-refused the host's probe refuses it: "answered by the script on main" ['unreviewed', 'probe']
    === change also names its own branch as [git] base
    001-refused the host's probe refuses it: "answered by the change's own script" ['unreviewed', 'probe']

### Call 14

Command:
    uv run --group dev pytest -q tests/test_land.py -k probe
Exit: 0
Output:
    ...................................                                      [100%]
    35 passed, 195 deselected in 18.69s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k probe
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 111 deselected in 0.28s

### Call 16

Command:
    grep -n "base = factory._base(worktree)\|^def run_probe" plugins/factory/scripts/landing.py; git status --short | head -20
Exit: 0
Output:
    922:def run_probe(worktree: Path, command: str) -> tuple[str, str] | None:
    931:    base = factory._base(worktree)
    1255:        base = factory._base(worktree)
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/365-land-probe/

