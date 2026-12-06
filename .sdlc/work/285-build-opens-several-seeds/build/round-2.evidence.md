# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1e0fc20e-9039-4a97-9471-efebdb21bd94
Task: rework

### Call 1

Command:
    grep -n "def change_root" -A25 plugins/factory/scripts/factory.py; grep -n "change_root(root, args" -B5 -A5 plugins/factory/scripts/factory.py | head -30; grep -n "def test.*main\|factory.main(" tests/test_factory_seed.py tests/factory_helpers.py | head
Exit: 0
Output:
    618-        path = Path(where) if where else None
    619-        if path is not None and not path.is_absolute():
    620-            path = root / path
    621-        if path is not None and path.is_file():
    622-            return path.read_text(encoding="utf-8").strip().removeprefix("refs/heads/")
    623-    return ""
    624-
    625-
    9905-    take_markers()
    9906-    ap = _parser("The sdlc-factory layer's mechanism.", True)
    9907-    args = ap.parse_args()
    9908-    root = repo_root()
    9909-    if getattr(args, "id", None):
    9910:        root = change_root(root, args.id)
    9911-    try:
    9912-        return COMMANDS[args.cmd].run(root, args)
    9913-    except UsageError as e:
    9914-        ap.error(str(e))
    9915-
    tests/test_factory_seed.py:378:def test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder(

### Call 2

Command:
    grep -n "FACTORY\b\|scripts\" / \"factory.py\"\|\"--script\"" tests/factory_helpers.py tests/test_factory_*.py | head -8
Exit: 0
Output:
    tests/factory_helpers.py:26:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    tests/factory_helpers.py:285:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/test_factory_depth.py:411:FACTORY = ROOT / "plugins" / "factory"
    tests/test_factory_depth.py:421:    prompts = sorted((FACTORY / "agents").glob("*.md")) + [FACTORY / "prompts" / "mend.md"]
    tests/test_factory_depth.py:431:    behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    tests/test_factory_depth.py:433:    mend = (FACTORY / "prompts" / "mend.md").read_text(encoding="utf-8")

### Call 3

Command:
    sed -n 280,310p tests/factory_helpers.py; grep -rn "FACTORY_PY" tests/*.py | head -5
Exit: 0
Output:
        "Upgrade to Tier 2: keep 30 days\n"
    )


    def _tier1_run(
        tmp_path: Path, ledger: str | None = UPGRADE_LINE, config: str | None = None
    ) -> tuple[Path, Path]:
        """A Tier 1 run at `stage: build` whose builder raised an upgrade in round 1, unreviewed, and
        the person's answer in the ledger: (root, folder). No spec.md or plan.md, as `new` left it."""
        root = _change(tmp_path, 1, "build", config=config)
        folder = root / ".sdlc" / "work" / NAME
        for name in ("spec.md", "plan.md"):
            (folder / name).unlink()
        _build_report(root, 1, f"- DECISION: [blocking] {UPGRADE_Q}\n")
        if ledger is not None:
    tests/factory_helpers.py:285:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/test_factory_agent.py:19:    FACTORY_PY,
    tests/test_factory_agent.py:1131:        [sys.executable, str(FACTORY_PY), "agent", "008", *argv],
    tests/test_factory_gate.py:21:    FACTORY_PY,
    tests/test_factory_gate.py:684:        subprocess.Popen([sys.executable, str(FACTORY_PY), "gate", ident], cwd=tree,

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    t=t.replace("from factory_helpers import ROOT, _git, _run, factory, needs_uv, sdlc\n",
    "from factory_helpers import FACTORY_PY, ROOT, _git, _run, factory, needs_uv, sdlc\n")
    t=t.replace("import hashlib\nimport json\n","import hashlib\nimport json\nimport subprocess\nimport sys\n")
    anchor='''@needs_uv
    def test_seed_with_worktree_setup_runs_nothing('''
    add='''@needs_uv
    def test_seed_runs_through_the_cli_for_one_id_or_several(tmp_path) -> None:
        """285 R1, R12: `factory.py seed` as the skill runs it, through `main()`, takes one id or a
        group, and `--discard` the lead: `id` is a list there, never read as one change's id."""
        root = _host(tmp_path)

        def cli(*argv: str) -> tuple[int, dict]:
            done = subprocess.run(
                [sys.executable, str(FACTORY_PY), "seed", *argv], cwd=root, capture_output=True,
                encoding="utf-8", errors="replace",
            )  # fmt: skip
            assert done.stdout, done.stderr
            return done.returncode, json.loads(done.stdout)

        code, out = cli(IDEA, FILED)
        assert code == 0 and out["ids"] == [IDEA, FILED], out
        code, out = cli(IDEA, "--discard")
        assert code == 0 and out["discarded"] is True, out
        code, out = cli(BUG)
        assert code == 0 and out["ids"] == [BUG], out


    '''
    assert anchor in t; t=t.replace(anchor, add+anchor,1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several 2>&1 | grep -E "Error|passed|failed" | head -5
Exit: 0
Output:
    1 passed in 1.09s

### Call 5

Command:
    grep -n "def names_change" -A10 plugins/factory/scripts/factory.py
Exit: 0
Output:
    575:def names_change(name: str, ident: str) -> bool:
    576-    """Whether `ident`, as a person types it (`8`, `008`, `008-slug`), names `name`. Copied from
    577-    `sdlc.py`: never a string prefix, since ids run past three digits."""
    578-    m = DIR_RE.match(name)
    579-    if not m:
    580-        return False
    581-    if ident.isdigit():
    582-        return int(m.group(1)) == int(ident)
    583-    return name == ident or name.startswith(f"{ident}-")
    584-
    585-

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    old='''    group, and `--discard` the lead: `id` is a list there, never read as one change's id."""
        root = _host(tmp_path)
    '''
    new='''    group, and `--discard` the lead: `id` is a list there, never read as one change's id, even
        with an open change's worktree to look through."""
        root = _host(tmp_path)
        _taken(root, BUG)
    '''
    assert old in t; t=t.replace(old,new)
    old='''    code, out = cli(BUG)
        assert code == 0 and out["ids"] == [BUG], out
    '''
    new='''    code, out = cli(FILED)
        assert code == 0 and out["ids"] == [FILED], out
    '''
    assert old in t; t=t.replace(old,new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several 2>&1 | grep -E "AttributeError|passed|failed" | head -5
Exit: 0
Output:
    E         AttributeError: 'list' object has no attribute 'isdigit'
    E        +  where '' = CompletedProcess(args=['<path-to-clone>/.claude/worktrees/285-build-opens-several-seeds/.venv/...change\n    if ident.isdigit():\n       ^^^^^^^^^^^^^\nAttributeError: \'list\' object has no at
    1 failed in 0.42s

### Call 7

Command:
    sed -n 645,660p docs/REFERENCE.md; grep -n "the only places it runs a host's command" plugins/factory/README.md
Exit: 0
Output:
    `.sdlc/work/inbox.md` feed it: `[bug]` in place of `[idea]` marks something already broken, and an
    `After: <id>, <id>` line in a seed's body makes it wait while any seed it names is still in the
    register and not being built. An idea or a bug may also carry a `Theme:` line, as every nit
    does, a `Priority: high|med|low` line (`check` reports any other word, and a `Priority:` on a
    nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the
    plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`. Each line's command is `/sdlc:intent <id>`. A seed
    being built is never listed: one an open change names on its `idea:` or `fixes:` line, which is
    all intent writes for it (the register is never edited on the change's branch, so an inbox commit
    on the base branch never conflicts with it), or one carrying the `[building]` tag older versions
    wrote. `status` counts them, `status --all` lists each with its change (or `tagged [building]`),
    and `sdlc.py bugs` and `sdlc.py nits` give each entry a `building` key, the open change's folder
    name or null.
    Candidates come in this order, each once, under the first rule it meets:

    1. ideas and bugs marked `Priority: high`, bugs most severe first, then oldest (`priority high`);
    2. `[bug]` entries, most severe first, then oldest;
    834:through one function (`_run_check()`), the only places it runs a host's command, each holding one of `gate_jobs` slots,

### Call 8

Command:
    sed -n 830,840p plugins/factory/README.md
Exit: 0
Output:
    or cleared past its deadline (`park --clear`); a Tier 1 change upgraded to Tier 2 on your answer (`upgrade`, through `sdlc`'s own
    `upgrade`); the gate itself, the base branch's check run on each build and recorded attempt by
    attempt (`gate`), its `[commands] build` once at a landing train's tip (`gate --land --build`, into
    `build/land-<n>.build.md`), and an agent's full run of the check that records nothing (`check`),
    through one function (`_run_check()`), the only places it runs a host's command, each holding one of `gate_jobs` slots,
    an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees however the gate
    ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned copies; the change
    brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); a seed's private draft
    folder before its yes (`seed`, and `seed --discard`), and the change opened from it after
    (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p=Path(path); t=p.read_text(); assert t.count(old)==1, old; p.write_text(t.replace(old,new))
    edit("plugins/factory/README.md",
    "through one function (`_run_check()`), the only places it runs a host's command, each holding one of `gate_jobs` slots,",
    "through one function (`_run_check()`), the only places it runs a host's command (but for `open-seed`, which runs\n`[commands] worktree_setup` once after build's yes, the question naming it, and never under autopilot,\n`_run_setup()`), each gate holding one of `gate_jobs` slots,")
    edit("docs/REFERENCE.md",
    "and `sdlc.py bugs` and `sdlc.py nits` give each entry a `building` key, the open change's folder\nname or null.\n",
    "and `sdlc.py bugs` and `sdlc.py nits` give each entry a `building` key, the open change's folder\nname or null. `nits` also gives each a `taken_by` key, the open change that takes it on a\n`Nits taken in:` line or a held `Retire` line, else null.\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py tests/test_nits.py tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 96%]
    ...                                                                      [100%]
    75 passed in 32.02s

### Call 10

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_gate.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 33%]
    ........................................................................ [ 67%]
    ......................................................................   [100%]
    214 passed in 7.66s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    375 files already formatted

## Run 2

Session: 1e0fc20e-9039-4a97-9471-efebdb21bd94
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py tests/test_nits.py tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 96%]
    ...                                                                      [100%]
    75 passed in 31.02s

### Call 2

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_gate.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 33%]
    ........................................................................ [ 67%]
    ......................................................................   [100%]
    214 passed in 7.67s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    378 files already formatted

