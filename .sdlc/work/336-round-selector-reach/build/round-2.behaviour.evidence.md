# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3f8fd54e-c5e9-46aa-b816-936922a752e2
Task: review

### Call 1

Command:
    ls .sdlc/work/336-round-selector-reach .sdlc/work/336-round-selector-reach/build .sdlc/work/336-round-selector-reach/reviews/round-1 && git status --short && git log --oneline -5
Exit: 0
Output:
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/336-round-selector-reach/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/336-round-selector-reach/
    6fb91754 Retrospective 2026-12-11
    b31696f4 Close 335-change-folder-paths-ignored
    33c9facc A host ignore rule can't silently drop part of a change's folder
    df76acfd Close 334-pin-git-call-overrides
    db487956 A git call that drops the value it sets over `git_env()` fails a test

### Call 2

Command:
    ls .sdlc/work/336-round-selector-reach/checks.md; cat .sdlc/work/336-round-selector-reach/build/round-2.md .sdlc/work/336-round-selector-reach/build/round-2.files; git diff --stat
Exit: 0
Output:
    - **C1 and C4 (module-level change, one case):** the entry-point test now writes `"import os\n" + ENTRY` to `entry.py` and expects `tests/test_whole.py` to be picked.
    - **C2 and C3 (`args=`, one case):** `ARGV` gains `tests/test_args_kw.py`, holding the name only as `go(args=["tidy"])`.

    ## Nits
    - **Deleted command:** I added a case to the entry-point test that removes `cli_go` and expects `test_whole.py`. It failed before the fix. `_has_main()` is now `_entry_known()`: the process-starting tests also run when a changed name is no
    - **`callers()`:** deleted. `_reach()` stays for `runners()`.
    - **Hub boundary:** new `test_a_definition_read_by_exactly_hub_readers_is_followed`. A definition with exactly `HUB_READERS` readers isn't a hub, so the test reading its reader is picked.

    `plan.md` now records `_entry_known()` and the removal of `callers()`. Nothing new went into `notes.md`.

    ## Evidence

    $ bash /tmp/mutate336.sh
    $ uv run --group dev pytest -q -n auto tests/test_round_tests.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_windows.py tests/test_suite_shape.py
    $ uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
    81b9145fe3b9eccc9c82be2612aa2a0ef9ef5e4f7a755440a3d06af58e3c70e3  .sdlc/round-tests.py
    c933b6bc47d5479956332d8c4f42a47871fb5d15ef3b507190458e1d4ef9d93f  tests/test_round_tests.py
     .sdlc/round-tests.py      | 152 ++++++++++++++++++++++++-------
     tests/test_round_tests.py | 227 +++++++++++++++++++++++++++++++++++++++++++++-
     2 files changed, 341 insertions(+), 38 deletions(-)

### Call 3

Command:
    git diff .sdlc/round-tests.py
Exit: 0
Output:
             if loose:
                 stem = PurePosixPath(path)
                 picked |= {t for t, text in tests.items()
                            if stem.name in text or _names(text, stem.stem)}  # fmt: skip
    -    if scripts:
    -        helpers = runners(root)
    -        picked |= {t for t, text in tests.items() if starts_script(text, helpers)}
    -    if names:
    -        everything = callers(root, names)
    -        run = {c for d, c in commands(root).items() if d in everything}
    -        quoted = {f'"{c}"' for c in run} | {f"'{c}'" for c in run}
    -        picked |= {
    -            t for t, text in tests.items()
    -            if set(WORD_RE.findall(text)) & names or code_names(text) & everything
    -            or any(q in text for q in quoted)
    -        }  # fmt: skip
    +    picked |= set(select_names(root, names, starters=starters))
         for path in (p for p, k in kinds.items() if k == "text"):
             pure = PurePosixPath(path)
             needles = [path, pure.name, *(part for part in pure.parent.parts if part != ".")]

### Call 4

Command:
    git diff tests/test_round_tests.py; cat .sdlc/work/336-round-selector-reach/notes.md
Exit: 0
Output:
    ## The corpus (R6)

    Every gate record in 321–335 holds one attempt; two have `Verdict: FAIL`, both land gates:
    322's `land-1` (`test_modules.py`, `test_windows.py`) and 324's `land-1` (`test_modules.py`). Three
    cases; 322's `_stayed` is gone and left out; 324's landed diff touched no script definition.
    Every failing file is in `ALWAYS`, so the corpus can't tell a narrow selector from a wide one yet.
    `KNOWN_MISSES` is empty.

    ## Follow-ups

    - [ ] The R5 and R6 tests each run `select_names()` on the whole checkout (about 3–12 s a call,
      ten calls); a per-root cache of the parsed graph and test reads would cut that, but it must
      not go stale on the scratch repos that change between calls.

    - [ ] Rule (e) keeps every process-starting test on any change to a module loaded by path
      (`evidence.py`, `landing.py`, `closing.py`, …), since none defines `main()`: the factory's own
      rounds touch those most. The name graph does reach them from `factory.py`'s `main()`.
    - [ ] No round gate record in the window holds a `Verdict: FAIL`, though rounds did go red; if a
      fixed round's record keeps only its last attempt, R6's corpus can grow only from land gates.

### Call 5

Command:
    cat round-check.sh; sed -n '/^def main/,$p' .sdlc/round-tests.py; grep -rnE "callers\(|_has_main" .sdlc/*.py tests scripts docs AGENTS.md; mktemp -d
Exit: 0
Output:
        changed, fork = os.environ.get("SDLC_CHANGED"), os.environ.get("SDLC_FORK")
        root = Path.cwd()
        if changed is None or not fork or _git(root, "cat-file", "-e", f"{fork}^{{commit}}") is None:
            print(WHOLE)
            return 0
        try:
            picked = select(root, [p for p in changed.split("\n") if p], fork)
        except Exception as e:  # a selector that can't tell runs everything, never less
            print(f"round-tests: {e}; running every test", file=sys.stderr)
            picked = [WHOLE]
        print("\n".join(picked))
        return 0


    if __name__ == "__main__":
        sys.exit(main())
    tests/test_round_tests.py:207:def test_a_changed_hub_still_takes_its_direct_callers(repo) -> None:
    scripts/retro.py:3051:def _callers(factory: bool) -> dict[str, set[str]]:
    scripts/retro.py:3423:    callers, readers = _callers(factory), _key_readers(factory)
    <tmp>/tmp.RCPBlZTspA

### Call 6

Command:
    uv run --group dev pytest -q -n auto tests/test_round_tests.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................................                         [100%]
    48 passed in 70.42s (0:01:10)

### Call 7

Command:
    S=<tmp>/tmp.RCPBlZTspA
    cat > "$S/drive.py" <<'EOF'
    import ast, os, subprocess, sys
    from pathlib import Path

    src, c = Path(sys.argv[1]), Path(sys.argv[2])
    subprocess.run(["git", "clone", "-q", str(src), str(c)], check=True)
    for rel in (".sdlc/round-tests.py", "tests/test_round_tests.py"):
        (c / rel).write_bytes((src / rel).read_bytes())
    fork = subprocess.run(["git", "rev-parse", "HEAD"], cwd=c, capture_output=True, text=True, check=True).stdout.strip()


    def pick(path, label):
        env = {**os.environ, "SDLC_CHANGED": path, "SDLC_FORK": fork}
        env.pop("VIRTUAL_ENV", None)
        r = subprocess.run(["uv", "run", "--quiet", "--script", ".sdlc/round-tests.py"], cwd=c, env=env,
                           capture_output=True, text=True, check=True)
        out = r.stdout.split()
        print(f"{label}: {out if out == ['tests/'] else len(out)} {r.stderr.strip()}", flush=True)


    def edit(path, name, mode):
        file = c / path
        before = file.read_text(encoding="utf-8")
        node = next(n for n in ast.parse(before).body if getattr(n, "name", None) == name)
        lines = before.splitlines(keepends=True)
        if mode == "touch":
            lines.insert(node.body[-1].lineno - 1, " " * node.body[-1].col_offset + "pass\n")
        else:
            start = min([node.lineno] + [d.lineno for d in node.decorator_list])
            del lines[start - 1 : node.end_lineno]
        file.write_text("".join(lines), encoding="utf-8")
        pick(path, f"{mode} {path}:{name}")
        file.write_text(before, encoding="utf-8")


    F = "plugins/factory/scripts/"
    for path, name in [(F + "evidence.py", "evidence_problems"), ("scripts/factory_records.py", "queue_order"),
                       (F + "factory.py", "queue_order"), (F + "parking.py", "cmd_ready"),
                       ("scripts/sdlc.py", "render_issue"), ("scripts/sdlc.py", "folder_ignores"),
                       ("scripts/sdlc.py", "_resolve_trunk")]:
        edit(path, name, "touch")
    edit("scripts/sdlc.py", "render_issue", "delete")
    file = c / "scripts/sdlc.py"
    before = file.read_text(encoding="utf-8")
    file.write_text(before + "\nEXTRA_336 = 1\n", encoding="utf-8")
    pick("scripts/sdlc.py", "new constant in sdlc.py")
    file.write_text(before, encoding="utf-8")
    pick("pyproject.toml", "unmapped")
    EOF
    python3 "$S/drive.py" <path-to-clone>/.claude/worktrees/336-round-selector-reach "$S/c"
Exit: 0
Output:
    touch plugins/factory/scripts/evidence.py:evidence_problems: 32
    touch scripts/factory_records.py:queue_order: 25
    touch plugins/factory/scripts/factory.py:queue_order: 13
    touch plugins/factory/scripts/parking.py:cmd_ready: 25
    touch scripts/sdlc.py:render_issue: 9
    touch scripts/sdlc.py:folder_ignores: 62
    touch scripts/sdlc.py:_resolve_trunk: 39
    delete scripts/sdlc.py:render_issue: 25
    new constant in sdlc.py: 6
    unmapped: ['tests/']

### Call 8

Command:
    S=<tmp>/tmp.RCPBlZTspA
    cat > "$S/mutate.py" <<'EOF'
    import os, subprocess, sys
    from pathlib import Path

    c = Path(sys.argv[1])
    file = c / ".sdlc/round-tests.py"
    orig = file.read_text(encoding="utf-8")
    env = dict(os.environ)
    env.pop("VIRTUAL_ENV", None)
    survived = 0
    for label, old, new, test in [
        ("loose or", "starters or loose or not", "starters or not",
         "test_a_process_starting_test_waits_for_an_entry_point"),
        ("args=", '            held += [k.value for k in node.keywords if k.arg == "args"]\n', "",
         "test_a_quoted_command_counts_only_in_an_argv_position"),
    ]:
        assert orig.count(old) == 1, label
        file.write_text(orig.replace(old, new), encoding="utf-8")
        r = subprocess.run(["uv", "run", "--group", "dev", "pytest", "-q", f"tests/test_round_tests.py::{test}"],
                           cwd=c, env=env, capture_output=True, text=True)
        print(label, "-> pytest exit", r.returncode, r.stdout.strip().splitlines()[-1])
        survived += r.returncode != 1
        file.write_text(orig, encoding="utf-8")
    sys.exit(survived)
    EOF
    python3 "$S/mutate.py" "$S/c"
Exit: 0
Output:
    loose or -> pytest exit 1 1 failed in 0.67s
    args= -> pytest exit 1 1 failed in 0.37s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [ 29%]
    ........................................................................ [ 58%]
    ........................................................................ [ 87%]
    ...............................                                          [100%]
    247 passed in 18.86s

### Call 10

Command:
    git diff --stat "$(git merge-base HEAD "$(git rev-parse --abbrev-ref origin/HEAD)")" -- round-check.sh plugins/factory scripts .sdlc/config.toml
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    python3 <tmp>/tmp.RCPBlZTspA/drive.py <path-to-clone>/.claude/worktrees/336-round-selector-reach <tmp>/tmp.RCPBlZTspA/c2
Exit: 0
Output:
    touch plugins/factory/scripts/evidence.py:evidence_problems: 32
    touch scripts/factory_records.py:queue_order: 25
    touch plugins/factory/scripts/factory.py:queue_order: 13
    touch plugins/factory/scripts/parking.py:cmd_ready: 25
    touch scripts/sdlc.py:render_issue: 9
    touch scripts/sdlc.py:folder_ignores: 62
    touch scripts/sdlc.py:_resolve_trunk: 39
    delete scripts/sdlc.py:render_issue: 25
    new constant in sdlc.py: 6
    unmapped: ['tests/']

### Call 12

Command:
    python3 <tmp>/tmp.RCPBlZTspA/mutate.py <tmp>/tmp.RCPBlZTspA/c2
Exit: 0
Output:
    loose or -> pytest exit 1 1 failed in 0.68s
    args= -> pytest exit 1 1 failed in 0.19s

