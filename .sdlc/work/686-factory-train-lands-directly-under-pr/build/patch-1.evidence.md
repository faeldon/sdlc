# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1a25e510-2c7e-404f-a615-d43b4d86800e
Task: patch

### Call 1

Command:
    grep -n "def way_refusal" -A12 plugins/factory/scripts/train.py; grep -n "def test_way_direct_refuses_at_begin" -B2 -A26 tests/test_land_direct_train.py
Exit: 0
Output:
    330-        fake.set(role="READ")
    331-    root = _asked(tmp_path, capsys, config)
    332-    fake.set(role="ADMIN")
    333-    if case == "autopilot":
    334-        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    335-    if case == "unoffered":
    336-        fake.set(role="READ")
    337-    names = ("001", "002", "003") if case == "later" else ("001", "002")
    338-    if case == "later":
    339-        lp._ready(root, "cc")
    340-    calls = lp._spy(monkeypatch)
    341-    code, out = _begin(root, capsys, by, names=names)
    342-    assert code == 1 and out["refusals"], out
    343-    assert factory.read_train(root) is None and not factory.train.train_path(root).exists()
    344-    assert (["pull-base"] in calls) is (case == "unoffered"), calls
    345-    said = " ".join(out["refusals"])
    346-    assert "--way direct" in said, said
    347-
    348-
    349-def test_only_a_direct_train_records_its_way(tmp_path, fake, remote, capsys) -> None:

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1,old
        s=s.replace(old,new)
    rep('''@pytest.mark.parametrize("case", ["auto", "autopilot", "local", "unasked", "unoffered", "later"])
    def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
        """R6: `--way direct` is refused for `--by auto` or `autopilot`, a base landing here, and a
        question that didn't offer it for every change named, each before the base is pulled or the
        state written; and, after begin's pull, when pr-check no longer offers it."""''','''@pytest.mark.parametrize(
        "case", ["auto", "autopilot", "agent", "local", "unasked", "unoffered", "later"]
    )
    def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
        """R6: `--way direct` is refused for `--by auto` or `autopilot`, in an agent's session (D6),
        whatever `LAND_SHOWN` says, a base landing here, and a question that didn't offer it for every
        change named, each before the base is pulled or the state written; and, after begin's pull,
        when pr-check no longer offers it."""''')
    rep('''    if case == "autopilot":
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        if case == "unoffered":''','''    if case == "autopilot":
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        if case == "agent":
            monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        if case == "unoffered":''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "refuses_at_begin" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[agent]
    1 failed, 6 passed, 26 deselected in 16.10s

### Call 3

Command:
    grep -n "^import os\|^import" plugins/factory/scripts/train.py | head; grep -n "AGENT_SESSION_ENV" plugins/factory/scripts/train.py | head -3
Exit: 0
Stages: 1 0
Output:
    66:import hashlib
    67:import json
    68:import os
    69:import re
    70:import shlex
    71:import subprocess
    72:import sys
    73:import tempfile
    74:import time

### Call 4

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''    written (686 R6), or None: only on a person's `yes, land directly`, so never `--by auto` or
        `autopilot`, only where the base lands through pull requests, and only for changes the
        question `land-check --asking` recorded (`LAND_SHOWN`) offered it for. pr-check's offer is
        read again after the pull."""
        if by != "person":
            return (f"--way direct lands on a person's `{factory.landing.DIRECT_LAND_ANSWER}`: a "
                    f"batch begun --by {by} is proposed")  # fmt: skip
    '''
    new='''    written (686 R6), or None: only on a person's `yes, land directly`, so never `--by auto` or
        `autopilot`, never in an agent's session (D6), whatever `LAND_SHOWN` holds, as
        `landing.asking_refusal()` refuses one, only where the base lands through pull requests, and
        only for changes the question `land-check --asking` recorded (`LAND_SHOWN`) offered it for.
        pr-check's offer is read again after the pull."""
        if by != "person":
            return (f"--way direct lands on a person's `{factory.landing.DIRECT_LAND_ANSWER}`: a "
                    f"batch begun --by {by} is proposed")  # fmt: skip
        if os.environ.get(factory.AGENT_SESSION_ENV):
            return ("--way direct lands on a person's answer, never in an agent's session: "
                    f"{factory.AGENT_SESSION_ENV} is set")  # fmt: skip
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "refuses_at_begin or records_its_way" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))"
Exit: 0
Stages: 0 0
Output:
    8 passed, 25 deselected in 7.48s

### Call 5

Command:
    git grep -n -e "refuses \`--by auto\` or \`autopilot\`" -e "way_refusal" -e "begin refuses unless" -- docs plugins AGENTS.md README.md | grep -v "\.py:"
Exit: 0
Stages: 0 0
Output:
    AGENTS.md:375:`train.way_refusal()`) or runs a check the read-only list refuses. It holds what touches
    docs/REFERENCE.md:564:way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, a base landing
    plugins/factory/skills/land/pr.md:33:--way direct`, which begin refuses unless this question offered it for every change named and

### Call 6

Command:
    sed -n 558,572p docs/REFERENCE.md
Exit: 0
Output:
    **A direct train** (686). Where `[git] direct` names a role your account holds, the landing's
    question also offers `yes, land directly`, never on a clear batch, nor to autopilot. On it the train
    records `way: direct` and closes each change, but one the marshal adds, through `sdlc.py close NNN
    --way direct` with the key close's `--check` printed: each `Close` pushed to the remote's base
    before anything here moves, with no pull request and no `wait` between changes, and `Sdlc-LandedVia:
    way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, a base landing
    here, a question that didn't offer it for every change named, and an offer pr-check no longer
    makes. It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
    the train for `/sdlc:close NNN`. A push refused, or a race lost for the base, stops it with nothing
    landed and `git pull --ff-only` as the way on; the next run counts the move and gates again. A
    close stopped past its push is finished by the next run, and `train --stop` and `--eject` leave it
    for `/sdlc:close NNN`.

    Each change closes the way close decides, so the change that sets `land = "pr"` lands locally and

### Call 7

Command:
    uv run --group dev ruff check plugins tests/test_land_direct_train.py && uv run --group dev ruff format --check plugins tests/test_land_direct_train.py | tail -1 && python3 - <<'EOF'
    import re,subprocess
    s=open('.sdlc/work/686-factory-train-lands-directly-under-pr/checks.md').read()
    for name,block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S|re.M):
        r=subprocess.run(["sh","-ec",block],capture_output=True,text=True)
        print(name, "->", r.returncode)
    EOF
    uv run --group dev pytest tests/test_feature_map.py tests/test_modules.py tests/test_land_direct_train.py -q 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    71 files already formatted
    The land skill offers the direct answer -> 0
    The docs name the direct train -> 0
    261 passed in 74.89s (0:01:14)

