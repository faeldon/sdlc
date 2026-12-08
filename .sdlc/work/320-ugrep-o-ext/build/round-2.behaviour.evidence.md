# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4a3c74d8-db1f-4552-aae0-9e89fb6d4359
Task: review

### Call 1

Command:
    ls .sdlc/work/320-ugrep-o-ext .sdlc/work/320-ugrep-o-ext/build .sdlc/work/320-ugrep-o-ext/reviews/round-1; git log --oneline -5; git status --short
Exit: 0
Output:
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/320-ugrep-o-ext/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md
    dd9537a6 Retire 2026-11-22-47
    d7c9a45a Retire 2026-11-20-37
    5dde159b Retire 2026-11-18-99
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
     M plugins/factory/scripts/landing.py
     M tests/test_train.py
    ?? .sdlc/work/320-ugrep-o-ext/

### Call 2

Command:
    git diff
Exit: 0
Output:
    +    ("ugrep --filter='txt:touch ran' -q keep README.md", "--filter"),
    +    ("ugrep ---my.cfg keep README.md", "---my.cfg"),
    +    ("ugrep -r -O md keep /etc", "/etc"),
    +    ("ug -r -O md keep src", "`ug`"),
    +    # 320 round 1: ugrep's `--from` reads the names of the files to search from a file or stdin.
    +    ("ugrep --from=names.txt keep", "--from=names.txt"),
    +    ("cat names.txt | ugrep --from=- keep", "--from=-"),
    +    ("ugrep --from names.txt keep", "--from"),
    +    ("/usr/local/bin/ugrep -r -O md keep src", "/usr/local/bin/ugrep"),
         ("cat 'unclosed", "quote"),
         ("cat README.md &&", "empty"),
     ]
    @@ -3392,7 +3416,8 @@ def test_read_only_command(tmp_path, command, named) -> None:
         assert why is not None and named in why, (command, why)
         if named == "--config":  # 298 R13 (2026-11-21-26): said of grep, as ugrep, never "makes ugrep"
             assert why == (
    -            "`--config` makes grep (ugrep) run a program, write a file or read options from one"
    +            "`--config` makes grep (ugrep) run a program, write a file, or read options or file "
    +            "names from one"
             ), why

### Call 3

Command:
    uv run --quiet --with python-frontmatter python - plugins/factory/scripts/factory.py "$PWD" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("factory", sys.argv[1])
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)
    root = Path(sys.argv[2])
    for cmd in [
        "ugrep -r -O md keep docs",
        "ugrep -rnOmd keep docs",
        "ugrep -O md keep docs | wc -l",
        "grep -r -O md keep docs",
        "grep -rOmd keep docs",
        "ug -r -O md keep docs",
        "/usr/bin/ugrep -O md keep docs",
        "ugrep -R keep docs",
        "ugrep -S keep docs",
        "grep -S keep docs",
        "ugrep --dereference keep docs",
        "ugrep --pager=sh keep docs",
        "ugrep --save-config keep docs",
        "ugrep -O md keep ../x",
        "ugrep --from=names.txt keep",
        "cat names.txt | ugrep --from=- keep",
        "ugrep --from names.txt keep",
        "grep --from=names.txt keep",
        "ugrep '--from=names.txt' keep",
    ]:
        print(repr(cmd), "->", factory.landing.read_only_command(cmd, root) or "PASSES")
    EOF
Exit: 0
Output:
    'ugrep -r -O md keep docs' -> PASSES
    'ugrep -rnOmd keep docs' -> PASSES
    'ugrep -O md keep docs | wc -l' -> PASSES
    'grep -r -O md keep docs' -> `-O` makes grep follow symlinks, which can lead out of the checkout
    'grep -rOmd keep docs' -> `-rOmd` makes grep follow symlinks, which can lead out of the checkout
    'ug -r -O md keep docs' -> `ug` isn't a read-only program the list names
    '/usr/bin/ugrep -O md keep docs' -> `/usr/bin/ugrep` isn't a read-only program the list names
    'ugrep -R keep docs' -> `-R` makes grep follow symlinks, which can lead out of the checkout
    'ugrep -S keep docs' -> `-S` makes grep follow symlinks, which can lead out of the checkout
    'grep -S keep docs' -> `-S` makes grep follow symlinks, which can lead out of the checkout
    'ugrep --dereference keep docs' -> `--dereference` makes grep follow symlinks, which can lead out of the checkout
    'ugrep --pager=sh keep docs' -> `--pager=sh` makes grep (ugrep) run a program, write a file, or read options or file names from one
    'ugrep --save-config keep docs' -> `--save-config` makes grep (ugrep) run a program, write a file, or read options or file names from one
    'ugrep -O md keep ../x' -> `../x` has a `..` component
    'ugrep --from=names.txt keep' -> `--from=names.txt` makes grep (ugrep) run a program, write a file, or read options or file names from one
    'cat names.txt | ugrep --from=- keep' -> `--from=-` makes grep (ugrep) run a program, write a file, or read options or file names from one
    'ugrep --from names.txt keep' -> `--from` makes grep (ugrep) run a program, write a file, or read options or file names from one
    'grep --from=names.txt keep' -> `--from=names.txt` makes grep (ugrep) run a program, write a file, or read options or file names from one
    "ugrep '--from=names.txt' keep" -> `--from=names.txt` makes grep (ugrep) run a program, write a file, or read options or file names from one

### Call 4

Command:
    uv run --group dev pytest tests/test_train.py -q -p no:cacheprovider -k read_only
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 76%]
    ......................                                                   [100%]
    94 passed, 152 deselected in 70.63s (0:01:10)

### Call 5

Command:
    command -v ugrep ug
Exit: 1
Output:

