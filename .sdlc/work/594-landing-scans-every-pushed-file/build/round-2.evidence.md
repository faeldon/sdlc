# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5fb7eed8-5a89-4713-9d47-5dfbfdb45c10
Task: rework

### Call 1

Command:
    cat .sdlc/work/594-landing-scans-every-pushed-file/reviews/round-1/verified.md | head -40; sed -n 810,820p docs/REFERENCE.md; sed -n 1408,1432p plugins/factory/scripts/train.py
Exit: 0
Output:
        shapes a remote runner reads already, in the repo's own scan. Never an untracked file, and
        nothing read when the main checkout names no term. A file that is gone, or isn't UTF-8
        text, is skipped, as `factory.forbidden_lines()` skips one."""
        base, terms = factory._base(root), factory._main_terms(root)
        if not base or not terms:
            return []
        fork = factory._git(root, "merge-base", base, "HEAD")
        listed = factory._git_z(root, "diff", "--name-only", "-z", "--no-renames", "--diff-filter=d",
                                fork) if fork else None  # fmt: skip
        folders = Path(factory.work_rel(root)).parts
        paths = [
            p for p in listed or []
            if not (Path(p).parts[: len(folders)] == folders and len(Path(p).parts) > len(folders) + 1)
        ]  # fmt: skip
        pattern = re.compile("|".join(terms), re.IGNORECASE)
        found = []
        for rel in sorted(paths):
            try:
                lines = (root / rel).read_text(encoding="utf-8").splitlines()
            except (OSError, UnicodeDecodeError):

### Call 2

Command:
    sed -n 808,822p docs/REFERENCE.md | awk '{print length": "$0}'
Exit: 0
Output:
    99: your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
    95: and paths; without it a round check's gate is never reused. So nothing lands unless `check`, or
    92: `round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
    96: reused one included, first scans the change folders it covers for a home path, a change cited by
    93: its bare number and a term in the main checkout's `.sdlc/terms.local`, and every tracked file
    92: the landing adds or changes outside them for a term, so a gate run where the terms aren't (a
    81: remote one) can't push one, and is red on a hit, with nothing run (`Exit: leak`).
    90: `commands.bisect_check`, when you set it beside `check`, narrows a factory landing train's
    98: bisect: when the tip's `check` is red, each prefix below it that the reuse rules don't settle runs
    74: it in `check`'s place, told the absolute path of the tip's red gate record
    89: in `SDLC_RED_GATE` and the red attempt's number in `SDLC_RED_ATTEMPT`, its attempt marked
    94: `Scope: bisect`. It is your contract to run what failed there, or all of `check` when it can't
    96: tell. Read from the base branch alone, a bisect's pass settles only which change is at fault and
    94: never lands one: the tip, and the new tip after an ejection, is gated by `check` (or the reuse
    94: above). `commands.land_remote` and `commands.bisect_remote` are `check` and `bisect_check` run

### Call 3

Command:
    uv run --group dev pytest -q tests/test_train.py -k test_a_pushed_file_list 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Output:
    E       AttributeError: module 'factory_train' has no attribute 'UNLISTED'
    1 failed, 386 deselected in 0.49s

### Call 4

Command:
    uv run --group dev ruff format plugins/factory/scripts/train.py tests/test_train.py && uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py && uv run --group dev pytest -q tests/test_train.py -k "test_a_pushed_file_list or test_a_term_in_a_pushed_file or leak" 2>&1 | tail -2
Exit: 0
Output:
    2 files left unchanged
    All checks passed!
    .......                                                                  [100%]
    7 passed, 380 deselected in 9.50s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_train.py -k test_a_pushed_file_list 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Output:
    E       assert [] == ["(git couldn...uld be read)"]
    E
    E         Right contains one more item: "(git couldn't list the files the landing pushes, so none could be read)"

### Call 6

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_pushed_file_list or test_a_term_in_a_pushed_file or leak"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 380 deselected in 9.62s

### Call 7

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/594-landing-scans-every-pushed-file/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

