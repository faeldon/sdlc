# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0660e36b-7c94-4e44-b989-d5a3701c3d13
Task: build

### Call 1

Command:
    ls .sdlc/work/315-encoding-on-windows && cat .sdlc/work/315-encoding-on-windows/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      keeps its pin.

    ## Open questions

    - How far does "a helper a portable test calls" reach: the same file and `conftest.py`, or
      anything imported?

    ## Approach

    Add `encoding="utf-8", errors="replace"` to `_git()` in `tests/test_sdlc.py` and `newline="\n"`
    to line 3256's write. Extend `tests/test_windows.py`: for each portable test, collect the
    module-level functions it calls in its own file and in `tests/conftest.py` (by AST), and apply the
    same unencoded-text check to their bodies; add a test that a planted unencoded helper is caught;
    fix every helper it then finds. In `scripts/factory_records.py`, add one `_read_text(path)` that
    returns the file's text (UTF-8, `errors="replace"`) or `""`, and route each file-or-empty reader
    through it where its handling matches, noting any that stay apart. Run the gate.
    ?? .sdlc/work/315-encoding-on-windows/
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready

### Call 2

Command:
    cat tests/test_windows.py && grep -n "^def _git\b" -A12 tests/test_sdlc.py && sed -n 3240,3270p tests/test_sdlc.py
Exit: 0
Output:
        assert _git(root, "cat-file", "blob", blob) == MARKED_SPEC.strip()
        after = (folder / "intent.md").read_text(encoding="utf-8")
        assert after == before.replace("depends_on: [003]\n", f"depends_on: [003]\nspec_hash: {blob}\n")
        assert "id: 012\n" in after

        (folder / "spec.md").write_text(MARKED_SPEC + "2. **R2.** So does this.\n", encoding="utf-8")
        code, out = _mark(root, capsys)
        again = _git(root, "hash-object", rel)
        assert code == 0 and out["spec_hash"] == again != blob
        text = (folder / "intent.md").read_text(encoding="utf-8")
        assert text == before.replace("depends_on: [003]\n", f"depends_on: [003]\nspec_hash: {again}\n")


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "case", ["base-branch", "another-change", "tier-1", "shipped", "dropped", "no-spec", "scaffold"]
    )
    def test_mark_spec_refuses_and_writes_nothing(tmp_path, capsys, case) -> None:
        """307 R6: each refusal leaves the folder as it was, and says why."""
        tier = 1 if case == "tier-1" else 2

### Call 3

Command:
    grep -n "read_text\|open(\|def reading\|OSError\|UnicodeDecodeError" scripts/factory_records.py
Exit: 0
Output:
    646:    except (OSError, UnicodeDecodeError):
    669:            lines = file.read_text(encoding="utf-8", errors="replace").splitlines()
    679:            lines = (path / VERIFIED).read_text(encoding="utf-8", errors="replace").splitlines()
    692:        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    700:    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    729:    except OSError:
    741:        lines = file.read_text(encoding="utf-8", errors="replace").splitlines()
    824:    for line in path.read_text(encoding="utf-8").splitlines():
    1410:        lines = ledger.read_text(encoding="utf-8").splitlines()
    1411:    except (OSError, UnicodeDecodeError):
    1425:        text = path.read_text(encoding="utf-8", errors="replace")
    1470:    except (OSError, KeyError, ImportError):
    1524:    except (OSError, RuntimeError):
    1530:        except (OSError, RuntimeError, ValueError):
    1544:        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    1545:    except (OSError, UnicodeDecodeError):
    1810:            return path.read_text(encoding="utf-8")
    1811:        except (OSError, UnicodeDecodeError) as e:
    1832:        except OSError:
    1854:    except OSError:

### Call 4

Command:
    grep -n "factory_records\|_function\|PINNED\|pinned" tests/test_modules.py | head -80
Exit: 0
Output:
    1206:    records = _load("factory_records_park_control", RECORDS_PY)
    1216:    records = _load("factory_records_park", RECORDS_PY)
    1223:    records = _load("factory_records_park_back", RECORDS_PY)
    1235:    records = _load("factory_records_cap", RECORDS_PY)
    1252:    records = _load("factory_records_gate", RECORDS_PY)
    1253:    factory = _load("factory_records_gate_theirs", FACTORY_PY)
    1265:    writes, so it is pinned to that function, not to a name the two share."""
    1266:    records = _load("factory_records_ask", RECORDS_PY)
    1267:    factory = _load("factory_records_ask_theirs", FACTORY_PY)
    1276:    session to, so it is pinned to the factory's naming of it, not to a name the two share."""
    1277:    records = _load("factory_records_spec", RECORDS_PY)
    1278:    factory = _load("factory_records_spec_theirs", FACTORY_PY)
    1286:    person acknowledged as it stood, so it is pinned to that skill's words, not to `factory.py`."""
    1287:    records = _load("factory_records_look", RECORDS_PY)
    1304:def test_preview_cut_is_a_pinned_copy() -> None:
    1358:    """245 R13: the board's budgets and dollars are autopilot's own: `factory_records`' copies of
    1361:    records = _load("factory_records_band", RECORDS_PY)
    1390:    """307 R15: `factory_records`' `AUTOPILOT_NOTES` and `AUTOPILOT_NOTE_RE` read the line
    1392:    records = _load("factory_records_notes", RECORDS_PY)
    1444:    records = _load("factory_records_held", RECORDS_PY)

### Call 5

Command:
    sed -n 1085,1108p tests/test_modules.py
Exit: 0
Output:
        return value


    def test_every_shared_name_is_the_factorys() -> None:
        """163 R6: each constant, regex and path the module shares with `factory.py` by name has the
        factory's value, so a copy added later under the factory's name is pinned with no new test."""
        records = _load("factory_records_pins", RECORDS_PY)
        factory = _load("factory_records_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
            if not name.startswith("__") and _comparable(getattr(records, name))
        }
        assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",
                "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES"} <= shared, shared  # fmt: skip
        assert _shape(re.compile("a")) != _shape(re.compile("a", re.I)), "flags count"
        drift = sorted(
            name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))
        )
        assert not drift, f"these differ from factory.py's: {drift}"

### Call 6

Command:
    grep -n "def _read_text\|def read_or_empty\|def _text(" scripts/factory_records.py plugins/factory/scripts/*.py scripts/sdlc.py; sed -n 460,485p scripts/factory_records.py; echo ----; sed -n 520,560p scripts/factory_records.py; echo ----; sed -n 600,710p scripts/factory_records.py; echo -----; sed -n 1400,1430p scripts/factory_records.py; echo ----; sed -n 1536,1550p scripts/factory_records.py
Exit: 0
Output:
            return []
        return read_gate_attempts(text)


    ----


    def _terms(home: Path) -> list[str]:
        """The regexes in the main checkout's `TERMS_FILE`, one a line, blank lines and `#` comments
        skipped, and a line that isn't a regex left out. A copy of `factory.py`'s `_terms()`, pinned
        to it by `tests/test_hand_gate.py`."""
        path = home / TERMS_FILE
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        except (OSError, UnicodeDecodeError):
            return []
        terms = []
        for line in (line.strip() for line in lines):
            try:
                if line and not line.startswith("#") and re.compile(line):

### Call 7

Command:
    sed -n 686,700p scripts/factory_records.py; echo ----; sed -n 720,745p scripts/factory_records.py; echo ----; sed -n 815,828p scripts/factory_records.py; echo ----; sed -n 1800,1815p scripts/factory_records.py; echo; grep -n "def vouched\b" -A22 plugins/factory/scripts/factory.py | grep -n "read_text\|except"; grep -n "confirmed_defaults\|open_ledger" scripts/*.py | grep -v "^scripts/factory_records.py:.*def "
Exit: 0
Output:
            except (OSError, UnicodeDecodeError) as e:
                problems.append(f"{rel} couldn't be read: {e}")
                return None

        entries = seed_entries(read(SEED_ENTRY) or "")

    6:4518-        text = path.read_text(encoding="utf-8")
    7:4519-    except (OSError, UnicodeDecodeError):
    20:4532-        lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
    21:4533-    except (OSError, UnicodeDecodeError, ValueError):
    scripts/factory_records.py:29:card's fields; that is for a change that means to. A third, `open_ledger()`, is ship's: the same
    scripts/sdlc.py:4609:    """Whether ship refuses change `path` over its run's ledger (`open_ledger()`'s `ledger`),
    scripts/sdlc.py:4617:        if d not in open_ids and d not in factory_records.confirmed_defaults(path)
    scripts/sdlc.py:4779:    ledger = factory_records.open_ledger(path)
    scripts/sdlc.py:9407:    `decisions`, a factory run's open ledger lines (`factory_records.open_ledger()`, 254),
    scripts/sdlc.py:9431:        "decisions": factory_records.open_ledger(path),
    scripts/sdlc.py:9635:    (`factory_records.open_ledger()`), which the script reads itself so the skill can't leave a
    scripts/sdlc.py:9656:        [d["id"] for d in factory_records.open_ledger(path)["assumed"]], changed,
    scripts/sdlc.py:9686:    disposition, each open default of a factory run's ledger (`assumed`, `open_ledger()`'s), as
    scripts/sdlc.py:9716:    assumed = factory_records.open_ledger(path)["assumed"]

### Call 8

Command:
    grep -ln "card_reading\|confirmed_defaults" tests/*.py; grep -n "^def _load\|^RECORDS_PY\|^import\|^from" tests/test_modules.py | head; cat tests/conftest.py | head -80; grep -c "" tests/conftest.py
Exit: 0
Output:
        json.dump(st, open(path, "w"))
        if out is not None:
            print(out)
        sys.exit(code)


    def find(ref):
        for i in st["issues"]:
            if ref in (i["url"], str(i["number"])):
                return i
        return None


    def top():
        return max([start] + [i["number"] for i in st["issues"]])


    def every(flag):
        return [args[k + 1] for k, a in enumerate(args) if a == flag]
    306

### Call 9

Command:
    uv run --group dev pytest -q tests/test_windows.py -k "helper" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_work_folder.py]
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[train_driver.py]
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[uv_run.py]
    FAILED tests/test_windows.py::test_an_unencoded_helper_of_a_portable_test_is_caught
    76 failed, 1 passed, 139 deselected in 3.48s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_windows.py -k "helper" 2>&1 | grep -E "^E  +AssertionError|passed|failed"
Exit: 0
Output:
    E       AssertionError: test_adoption.py: a portable test's helper names no encoding at ['_bare:289', '_bare:290', '_land:74', '_land:78', '_probe:476', 'conftest.py:gh:232', 'conftest.py:gh:243']
    E       AssertionError: test_autopilot.py: a portable test's helper names no encoding at ['_on_main:478']
    E       AssertionError: test_bugs.py: a portable test's helper names no encoding at ['_git:49', '_repo:63', '_repo:64', '_tree_inbox:492']
    E       AssertionError: test_evals.py: a portable test's helper names no encoding at ['_run_cases:526']
    E       AssertionError: test_factory_agent.py: a portable test's helper names no encoding at ['_answering:1299', '_answering:1301', '_cited:1785', '_direct:1639', '_spent:1440', '_spent:1442', '_spent:1444', '_spent:1448', '_stop:1807', '_s
    E       AssertionError: test_factory_decisions.py: a portable test's helper names no encoding at ['_approved:1317', '_approved:1319']
    E       AssertionError: test_factory_gate.py: a portable test's helper names no encoding at ['_second_change:663', '_second_change:664']
    E       AssertionError: test_factory_loop.py: a portable test's helper names no encoding at ['_move_run:1671']
    E       AssertionError: test_gate_queue.py: a portable test's helper names no encoding at ['_main_and_tree:504']
    E       AssertionError: test_modules.py: a portable test's helper names no encoding at ['_wait_repo:1488']
    E       AssertionError: test_next_up.py: a portable test's helper names no encoding at ['_draft:876', '_draft:878', '_git:38', '_repo:51', '_repo:52', '_write:62']
    E       AssertionError: test_readiness.py: a portable test's helper names no encoding at ['_git:32', '_repo:44']
    E       AssertionError: test_register_lands.py: a portable test's helper names no encoding at ['_held:77', '_open:69', '_repo:49', '_repo:51', '_ship:85']
    E       AssertionError: test_sdlc.py: a portable test's helper names no encoding at ['_change:194', '_change:196', '_first_build:268', '_first_build:272', '_git:738', '_repo:752', '_repo:753', '_repo:756', '_upgraded_build:334']
    E       AssertionError: test_setup_lifecycle.py: a portable test's helper names no encoding at ['_git:51', '_set_up:436', '_set_up:437', '_set_up:438', '_set_up:439', '_set_up:440', '_setup:413', 'bare:424', 'bare:425', 'bare:427']
    E       AssertionError: test_train.py: a portable test's helper names no encoding at ['_commit:1985', '_judged:3543', '_judging:3531', '_killed_at_its_gate:3061', '_killed_at_its_gate:3085', '_plain_repo:73', '_plain_repo:75', '_ready:344',
    E       AssertionError: test_update.py: a portable test's helper names no encoding at ['_manifest:96']
    E       AssertionError: test_upstream.py: a portable test's helper names no encoding at ['_manifest:63', '_repo:69', '_repo:70', '_sentinel_host:195', '_sentinel_host:198', '_sentinel_host:203', '_sentinel_host:207', 'conftest.py:gh:232', '
    E       AssertionError: test_windows.py: a portable test's helper names no encoding at ['_repo:74']
    20 failed, 57 passed, 139 deselected in 3.68s

### Call 11

Command:
    mkdir -p /tmp/fix315 && cat > /tmp/fix315/fix.py <<'EOF'
    """Add the missing encoding=/newline= to every call _helper_findings flags."""
    import ast, importlib.util, sys
    from pathlib import Path

    REPO = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("tw", REPO / "tests" / "test_windows.py")
    tw = importlib.util.module_from_spec(spec); spec.loader.exec_module(tw)

    def name_of(c):
        return c.func.attr if isinstance(c.func, ast.Attribute) else getattr(c.func, "id", "")

    def edits_for(fn):
        out = []  # (line, col, text)
        for c in (n for n in ast.walk(fn) if isinstance(n, ast.Call)):
            kw = tw._keywords(c); nm = name_of(c); add = []
            if nm == "read_text" and not c.args and "encoding" not in kw:
                add = ['encoding="utf-8"']
            elif nm == "write_text":
                if "encoding" not in kw and len(c.args) < 2: add.append('encoding="utf-8"')
                if "newline" not in kw: add.append('newline="\\n"')
            elif nm == "open" and not tw._is_os_open(c):
                pos = c.args[1:2] if isinstance(c.func, ast.Name) else c.args[:1]
                given = [k.value for k in c.keywords if k.arg == "mode"] or pos
                mode = given[0].value if given and isinstance(given[0], ast.Constant) else "r"
                if isinstance(mode, str) and "b" not in mode:
                    if "encoding" not in kw: add.append('encoding="utf-8"')
                    if set(mode) & set("wax+") and "newline" not in kw: add.append('newline="\\n"')
            elif nm in ("run", "check_output", "Popen") and {"text", "universal_newlines"} & kw and "encoding" not in kw:
                add = ['encoding="utf-8"']
            if not add: continue
            parts = [*c.args, *c.keywords]
            if parts:
                last = max(parts, key=lambda p: (p.end_lineno, p.end_col_offset))
                out.append((last.end_lineno, last.end_col_offset, ", " + ", ".join(add)))
            else:
                out.append((c.end_lineno, c.end_col_offset - 1, ", ".join(add)))
        return out

    def fix(path, shared):
        src = path.read_text(encoding="utf-8")
        tree = ast.parse(src)
        shared_fns = tw._module_functions(ast.parse(shared))
        own = tw._module_functions(tree)
        helpers = {**{k: ("c", v) for k, v in shared_fns.items()}, **{k: ("o", v) for k, v in own.items()}}
        todo = [n for t in tw._portable_tests(tree) for n in tw._names_used(t)]
        reached = set()
        while todo:
            n = todo.pop()
            if n in helpers and n not in reached and not n.startswith("test_"):
                reached.add(n); todo.extend(tw._names_used(helpers[n][1]))
        own_edits, conf = [], set()
        for n in reached:
            (own_edits if helpers[n][0] == "o" else conf.__class__()).extend(edits_for(helpers[n][1])) if helpers[n][0] == "o" else conf.add(n)
        return src, own_edits, conf

    def apply(path, edits):
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        for line, col, text in sorted(set(edits), reverse=True):
            s = lines[line - 1]
            b = s.encode("utf-8"); i = col
            lines[line - 1] = (b[:i] + text.encode() + b[i:]).decode("utf-8")
        path.write_text("".join(lines), encoding="utf-8", newline="\n")

    shared = (REPO / "tests" / "conftest.py").read_text(encoding="utf-8")
    conf_needed = set()
    for p in sorted((REPO / "tests").glob("*.py")):
        src, edits, conf = fix(p, shared)
        conf_needed |= conf
        if edits:
            apply(p, edits); print(p.name, len(edits))
    cfns = tw._module_functions(ast.parse(shared))
    cedits = [e for n in conf_needed for e in edits_for(cfns[n])]
    if cedits:
        apply(REPO / "tests" / "conftest.py", cedits); print("conftest.py", len(cedits))
    EOF
    cd <path-to-clone>/.claude/worktrees/315-encoding-on-windows && uv run --group dev python /tmp/fix315/fix.py "$PWD"
Exit: 0
Output:
    test_adoption.py 5
    test_autopilot.py 1
    test_bugs.py 4
    test_evals.py 1
    test_factory_agent.py 13
    test_factory_decisions.py 2
    test_factory_gate.py 2
    test_factory_loop.py 1
    test_gate_queue.py 1
    test_modules.py 1
    test_next_up.py 6
    test_readiness.py 2
    test_register_lands.py 5
    test_sdlc.py 9
    test_setup_lifecycle.py 10
    test_train.py 21
    test_update.py 1
    test_upstream.py 7
    test_windows.py 1
    conftest.py 2

### Call 12

Command:
    git diff tests/conftest.py tests/test_sdlc.py tests/test_bugs.py | head -150
Exit: 0
Output:
    -        check=True,
    +        check=True, encoding="utf-8",
         )
         return out.stdout.strip()

    @@ -749,11 +749,11 @@ def _repo(tmp_path: Path, trunk: str = "main") -> Path:
         trunk is named in its config, since a repo with no `main` and no remote has no base."""
         root = tmp_path / "repo"
         root.mkdir()
    -    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    -    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    +    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    +    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
         if trunk != "main":
             (root / ".sdlc").mkdir(exist_ok=True)
    -        (root / ".sdlc" / "config.toml").write_text(f'[git]\nbase = "{trunk}"\n', "utf-8")
    +        (root / ".sdlc" / "config.toml").write_text(f'[git]\nbase = "{trunk}"\n', "utf-8", newline="\n")
         _git(root, "init", "-q", "-b", trunk)
         _git(root, "add", "-A")
         _git(root, "commit", "-q", "-m", "init")

### Call 13

Command:
    grep -n 'check=True, encoding="utf-8",' tests/test_sdlc.py; grep -n 'MARKED_SPEC + "2. \*\*R2' tests/test_sdlc.py
Exit: 0
Output:
    742:        check=True, encoding="utf-8",
    3256:    (folder / "spec.md").write_text(MARKED_SPEC + "2. **R2.** So does this.\n", encoding="utf-8")

### Call 14

Command:
    uv run --group dev ruff format tests/ && uv run --group dev ruff check tests/ && git diff --stat
Exit: 0
Output:
     tests/test_autopilot.py         |   2 +-
     tests/test_bugs.py              |  12 ++--
     tests/test_evals.py             |   4 +-
     tests/test_factory_agent.py     |  36 +++++++----
     tests/test_factory_decisions.py |   8 ++-
     tests/test_factory_gate.py      |   8 ++-
     tests/test_factory_loop.py      |   4 +-
     tests/test_gate_queue.py        |   2 +-
     tests/test_modules.py           |   2 +-
     tests/test_next_up.py           |  11 ++--
     tests/test_readiness.py         |   3 +-
     tests/test_register_lands.py    |  12 ++--
     tests/test_sdlc.py              |  25 +++++---
     tests/test_setup_lifecycle.py   |  29 ++++++---
     tests/test_train.py             |  48 ++++++++------
     tests/test_update.py            |   4 +-
     tests/test_upstream.py          |  17 +++--
     tests/test_windows.py           | 137 ++++++++++++++++++++++++++++++++++------
     21 files changed, 278 insertions(+), 109 deletions(-)
    [This command modified 1 file you've previously read: tests/test_sdlc.py. Call Read before editing.]

### Call 15

Command:
    uv run --group dev pytest -q tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 33%]
    ........................................................................ [ 66%]
    ........................................................................ [100%]
    216 passed in 32.94s

### Call 16

Command:
    uv run --group dev pytest -q -m portable -n 4 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 96%]
    ...................................................                      [100%]
    1533 passed, 30 skipped in 235.15s (0:03:55)

### Call 17

Command:
    grep -n "^LEDGER_RE\|^DECIDED\b\|^DECIDED =\|^CONFIRMED\|^LEDGER_FILE\|^OPEN_BOX" -A2 scripts/factory_records.py; grep -n "confirmed_defaults\|card_reading" tests/*.py | head
Exit: 0
Output:
    76-# The approver's reasons beyond the ledger, `- ESCALATED: gate: …` or `look: …` (any other word
    77-# but `D<n>` a look), and the source `decisions` files a look line under; with the factory's
    --
    85:DECIDED = " → decided: "
    86-# A line autopilot answered (216): ticked, never the person's answer, so every count keeps it
    87-# apart, as `autopilot`. A copy of `factory.py`'s, pinned by a test.
    --
    103:CONFIRMED = "the assumed default, confirmed when landing"
    104-LOOK_SEEN = "seen"
    105-KEPT_RE = re.compile(r"^\s*- KEPT:\s*([a-z]+):\s*(.+?)\s*$")
    --
    116:OPEN_BOX = "- [ ]"
    117-GARBLED_LEDGER = "decisions.md: an open line that doesn't read as a decision"
    118-# A reply or a decision with no answer `opening()` reads, worded as `factory.py`'s `_no_verdict()`
    tests/test_board.py:538:    found = sdlc.factory_records.card_reading(folder, problems)
    tests/test_board.py:3034:    sdlc.factory_records.card_reading(folder, problems)
    tests/test_evidence_record.py:521:        card = sdlc.factory_records.card_reading(folder, problems)
    tests/test_factory_decisions.py:1865:            len(matched), fr.reading(folder), fr.open_ledger(folder), fr.confirmed_defaults(folder),
    tests/test_modules.py:762:    "read_land_times", "cost", "card_reading", "reviewed", "builder_started", "run_counts",
    tests/test_modules.py:780:    "OPTION_RE", "WHY_RE", "sub_lines", "open_ledger", "confirmed_defaults",

### Call 18

Command:
    sed -n 712,722p scripts/factory_records.py; tail -5 tests/test_modules.py; sed -n 300,310p tests/test_modules.py
Exit: 0
Output:
            "rounds": rounds, "built": built, "decision": decision, "pending": pending,
            "assumed": assumed, "cost": cost(folder), "reconsider": read["reconsider"],
            "ledger_lines": ledger_lines, "reasons": read["reasons"], "looks": read["looks"],
            "accept": accept_verdict(folder), "specifying": read["specifying"],
        }  # fmt: skip

        open_names = [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
            r["branch"] for r in sdlc.ready_to_close(root) if r["kind"] != "dropped"
        ]
        rec = next(r for r in a["open"] if r["id"] == "008")
        assert sdlc.waiting_on(rec, open_names) == theirs == ["288", "289"]
        return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}


    def _load(name: str, path: Path):
        """The module at `path`, loaded by path under `name`, as the scripts load each other."""
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

### Call 19

Command:
    cat >> tests/test_modules.py <<'EOF'


    def test_a_stray_byte_in_the_ledger_reads_past_it(tmp_path) -> None:
        """315: a ledger holding a byte UTF-8 can't decode (a `—` saved as cp1252's 0x97) reads as
        the rest of its lines, as `reading()` reads it, in the board's card and in ship's rerun of
        `--confirmed`, rather than raising or reading as empty."""
        records = _load("factory_records_stray", RECORDS_PY)
        folder = tmp_path / "001-x"
        folder.mkdir()
        (folder / records.LEDGER_FILE).write_bytes(
            b"# Decisions \x97 a stray byte\n"
            b"- [ ] D1 (builder, default): Page at 50?\n"
            b"- [x] D2 (reviewer, default): Keep drafts 30 days?"
            + (records.DECIDED + records.CONFIRMED).encode("utf-8")
            + b"\n"
        )
        card = records.card_reading(folder, [])
        assert [d["id"] for d in card["assumed"]] == ["D1"] and card["ledger_lines"] == 2
        assert records.confirmed_defaults(folder) == {"D2"}
        assert [d["id"] for d in records.reading(folder)["assumed"]] == ["D1"]


    def test_factory_records_reads_file_or_empty_through_one_helper() -> None:
        """315: each `<path>.read_text(…) if <path>.is_file() else ""` goes through
        `_text_or_empty()`, so every such read is UTF-8 with `errors="replace"` in one place."""
        tree = _tree(RECORDS_PY)
        (helper,) = [
            n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "_text_or_empty"
        ]
        inside = {id(n) for n in ast.walk(helper)}
        found = [
            n.lineno
            for n in ast.walk(tree)
            if isinstance(n, ast.IfExp)
            and id(n) not in inside
            and "read_text" in ast.unparse(n.body)
            and "is_file" in ast.unparse(n.test)
        ]
        assert not found, f"a file-or-empty read outside `_text_or_empty()` at {found}"
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "stray_byte or one_helper" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E   UnicodeDecodeError: 'utf-8' codec can't decode byte 0x97 in position 12: invalid start byte
    E       ValueError: not enough values to unpack (expected 1, got 0)
    2 failed, 104 deselected in 3.03s

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text(encoding="utf-8")
    old = s[s.index("def test_factory_records_reads_file_or_empty_through_one_helper"):]
    new = '''def test_factory_records_reads_file_or_empty_through_one_helper() -> None:
        """315: each `<path>.read_text(…) if <path>.is_file() else …` goes through `_text_or_empty()`,
        so the file-or-empty reads are UTF-8 with `errors="replace"` in one place; only the strict
        readers named here keep their own read, each saying why beside it."""
        kept_apart = {"open_ledger", "_terms"}
        tree = _tree(RECORDS_PY)
        found = [
            (fn.name, n.lineno)
            for fn in tree.body
            if isinstance(fn, ast.FunctionDef) and fn.name not in kept_apart | {"_text_or_empty"}
            for n in ast.walk(fn)
            if isinstance(n, ast.IfExp)
            and "read_text" in ast.unparse(n.body)
            and "is_file" in ast.unparse(n.test)
        ]
        assert not found, f"a file-or-empty read outside `_text_or_empty()`: {found}"
        assert "_text_or_empty" in _named(tree)
    '''
    p.write_text(s.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    grep -n "^def _named" -A3 tests/test_modules.py
Exit: 0
Output:
    298:def _named(tree: ast.AST) -> set[str]:
    299-    """Every bare name `tree` reads or writes, a call's function included."""
    300-    return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}
    301-

### Call 21

Command:
    sed -n 1400,1416p scripts/factory_records.py; sed -n 1536,1546p scripts/factory_records.py
Exit: 0
Output:
        want = json.loads(ledger_line(change, record, text))
        try:
            lines = ledger.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                    return True


    def _terms(home: Path) -> list[str]:
        """The regexes in the main checkout's `TERMS_FILE`, one a line, blank lines and `#` comments
        skipped, and a line that isn't a regex left out. A copy of `factory.py`'s `_terms()`, pinned
        to it by `tests/test_hand_gate.py`."""
        path = home / TERMS_FILE
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        except (OSError, UnicodeDecodeError):
            return []

### Call 22

Command:
    uv run --group dev ruff format scripts/factory_records.py tests/test_modules.py && uv run --group dev ruff check scripts/factory_records.py tests/test_modules.py && uv run --group dev pytest -q tests/test_modules.py -k "stray_byte or one_helper"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 104 deselected in 8.84s

### Call 23

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 315 2>&1 | tail -15
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bxvexf4vx). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-315-encoding-on-windows/0660e36b

### Call 24

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-315-encoding-on-windows/0660e36b-7c94-4e44-b989-d5a3701c3d13/tasks/bxvexf4vx.output; for i in $(seq 110); do test -s "$f" && break; sleep 5; done; cat "$f"
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-315-encoding-on-windows/0660e36b-7c94-4e44-b989-d5a3701c3d13/tasks/bxvexf4vx.output; for i in $(seq 110); do test -s "$f" && break; sleep 5; done; cat "$f"
Exit: 0
Output:
    [killed]

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_board.py tests/test_factory_decisions.py tests/test_evidence_record.py tests/test_hand_gate.py tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ......................................s.s.sssss.s....................... [  7%]
    .s.........................................s............................ [ 14%]
    sssssss...............sssss.........s........s......s.....s....s........ [ 21%]
    ........................................................................ [ 28%]
    ........................................................................ [ 36%]
    ....................................................................ss.. [ 43%]
    ........................................................................ [ 50%]
    ........................................................................ [ 57%]
    ........................................................................ [ 64%]
    ........................................................................ [ 72%]
    ........................................................................ [ 79%]
    ........................................................................ [ 86%]
    ........................................................................ [ 93%]
    .............................................................            [100%]
    968 passed, 29 skipped in 184.45s (0:03:04)

### Call 27

Command:
    uv run --group dev pytest -q -m portable -n 4
Exit: 0
Output:
    ........................................................................ [ 18%]
    ........................................................................ [ 23%]
    .........................ss.....................................s.ssssss [ 27%]
    s....................................................................... [ 32%]
    ........................................................................ [ 36%]
    ........................................................................ [ 41%]
    ........................................................................ [ 46%]
    ........................................................................ [ 50%]
    ........................................................................ [ 55%]
    ........................................................................ [ 59%]
    ........................................................................ [ 64%]
    ........................................................................ [ 69%]
    ........................................................................ [ 73%]
    ........................................................................ [ 78%]
    ............................................s........................... [ 82%]
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    ........................................................................ [ 96%]
    .....................................................                    [100%]
    1535 passed, 30 skipped in 231.52s (0:03:51)

### Call 28

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    379 files already formatted

### Call 29

Command:
    rm -rf /tmp/fix315 && cd <path-to-clone>/.claude/worktrees/315-encoding-on-windows && git status --short | head -30 && git log --oneline -1
Exit: 0
Output:
     M tests/test_autopilot.py
     M tests/test_bugs.py
     M tests/test_evals.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_gate_queue.py
     M tests/test_modules.py
     M tests/test_next_up.py
     M tests/test_readiness.py
     M tests/test_register_lands.py
     M tests/test_sdlc.py
     M tests/test_setup_lifecycle.py
     M tests/test_train.py
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
    ?? .sdlc/work/315-encoding-on-windows/
    c7f40854 File 2026-12-08-12

