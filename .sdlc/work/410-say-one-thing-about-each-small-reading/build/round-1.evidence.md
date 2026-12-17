# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d722a6a6-a168-4ce3-bc78-b7a111ffc6bc
Task: build

### Call 1

Command:
    ls .sdlc/work/410-say-one-thing-about-each-small-reading && cat .sdlc/work/410-say-one-thing-about-each-small-reading/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Read a missing line as `none` everywhere, `retro` included.** This would make `_none_themes()` group every change from before the product doc as a deliberate "serves nothing" choice, and would empty `unlinked`. It rewrites how a host's
    - **Store `["none"]` in `load_change()`'s record for a missing line.** `status --json`, the board and the open-change half of `retro` (`stale`, `outcomes[o]["open"]`) would then report a value the file doesn't hold.
    - **Make `needs_of()` skip format problems** (the bug's "if it recurs" fallback). That changes what every problem means for the board and `status`. It is broader than this bug, and it is the person's call if it comes back.
    - **Bring back an `[archive] ids` key so the old advice works.** Numbering follows the tracker on purpose, and two schemes in one repo hand out a number twice (AGENTS.md, *Numbering*).
    - **Replace `guard.py`'s `MESSAGE_RE` with the wider `COMMAND_RE`.** `guard.py` still needs the strip for its anchored matches, so this would be churn on a guard with no gain.

    ## Verification

    - `./check.sh` passes: ruff, the format check, the full pytest run and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_sdlc.py -k "serves or product_doc"`: every row passes. The missing-line row expects no error, and the empty, mixed, unknown and no-doc rows still expect theirs.
    - `uv run --group dev pytest -q tests/test_factory_seed.py -k serving tests/test_retro.py -k product`: passes. `serving_clause("")` equals the `none` wording, and `unlinked` and `none` stay apart.
    - `uv run --group dev pytest -q tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused`: passes, with stderr naming `` `[archive] target` ``.
    - `uv run --group dev pytest -q tests/test_metrics.py tests/test_guard.py`: passes. The message-first command counts as a command and not a stop, and the guard suite is unchanged.
    - `checks.md`, section *Docs read a missing serves: line as no problem*: each grep for a retired sentence finds nothing, and the grep for REFERENCE.md's new sentence finds it.
    - For the person, optional and unpaid: in a host with a product doc, an open change with no `serves:` line no longer shows `serves: missing` under `sdlc.py status`'s Problems or the board's Needs you. No check here needs `run-cases`.

    ?? .sdlc/work/410-say-one-thing-about-each-small-reading/
    cf42efcb Retire 2026-12-17-1
    97585f37 Close 406-no-build-after-the-decision-goes-unreviewed
    943341b3 A build made after the approver's decision is never handed back unreviewed

### Call 2

Command:
    grep -n "serves_errors\|owes no .serves\|def load_change" scripts/sdlc.py | head; sed -n 1230,1330p scripts/sdlc.py; grep -n "ids = \"local\"\|ids =" scripts/trackers/github.py; sed -n 265,290p scripts/trackers/github.py; grep -n "COMMAND_RE" scripts/metrics.py scripts/guard.py; grep -n "def serving_clause" -A20 plugins/factory/scripts/factory.py
Exit: 0
Output:
    11058-    """`/sdlc:intent`'s serving clause for a draft's `serves:` value: each outcome with its name,
    11059-    `serving no outcome` for none, and None, no clause, without a product doc (`outcomes`)."""
    11060-    if outcomes is None:
    11061-        return None
    11062-    names = {o.get("id"): o.get("name") for o in outcomes}
    11063-    ids = list(dict.fromkeys(OUTCOME_ID_RE.findall(serves or "")))
    11064-    if not ids:
    11065-        return "serving no outcome"
    11066-    return "serving " + _listed([f"{i} ({names[i]})" if names.get(i) else i for i in ids])
    11067-
    11068-
    11069-def seed_question(
    11070-    start: dict, check: str | None, sensitive: list[str], serving: str | None, origin: str,
    11071-    ids_from: str | None, *, setup: str | None = None,
    11072-) -> str:  # fmt: skip
    11073-    """The build gate's question for a seed group, worded here so the skill never words its own:
    11074-    open every id (`start`'s `ids`, else its `seed`) as a change of its tier (`NNN` until `new`
    11075-    claims the number), each nit its drafts take in beyond the group (`nits_beyond`, 371 R13),
    11076-    what it serves and where it came from as `/sdlc:intent` asks them, the
    11077-    GitHub issue a yes opens, the worktree and the `setup` command that runs on it, as

### Call 3

Command:
    sed -n 2055,2080p scripts/sdlc.py; sed -n 450,475p scripts/guard.py; sed -n 285,295p scripts/metrics.py; grep -rn "serves_errors\|serves: missing\|owes_serves_only_once\|every_open_change_says_what_it_serves" tests scripts plugins | grep -v "^scripts/sdlc.py:12"
Exit: 0
Output:
        return None


    def _out(decision: str, reason: str) -> dict:
        return {
    FIX_RE = re.compile(r"^\s*fix\s+(all\b|F\d)", re.I)
    EDIT_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
    # The shell tools a session may be given (330): `Bash`, or `PowerShell` where it is the primary
    # shell on Windows. Each is read by the same rules, and named by its own tool.
    SHELL_TOOLS = ("Bash", "PowerShell")
    # Why an extra stop happened, read from its shape alone (`summarize()`).
    EXTRA_KINDS = ("after_gate", "revise", "asked", "unprompted", "interrupt", "fix")
    COMMAND_RE = re.compile(r"^\s*<command-name>/")
    INTERRUPT_RE = re.compile(r"^\s*\[Request interrupted by user")

    STAGES = ("intent", "spike", "design", "build", "test", "ship", "close")
    tests/test_sdlc.py:2368:        (None, "plan", "serves: missing"),
    tests/test_sdlc.py:2378:def test_with_a_product_doc_every_open_change_says_what_it_serves(
    tests/test_sdlc.py:2390:def test_a_change_owes_serves_only_once_its_own_branch_has_the_product_doc(tmp_path: Path) -> None:
    tests/test_sdlc.py:2401:    assert any(d.startswith("serves: missing") for d in details), details

### Call 4

Command:
    sed -n 2330,2420p tests/test_sdlc.py; grep -n "def test_serves_with_no_product_doc_is_an_error" -A15 tests/test_sdlc.py
Exit: 0
Output:
    IDEAS = (
        "# Ideas\n\n> Seeds, not a backlog.\n\n"
        "## [2026-10-01-1] [seed] Keep drafts\n\nThe first.\n\n"
    2405:def test_serves_with_no_product_doc_is_an_error(tmp_path: Path) -> None:
    2406-    _change(tmp_path, "001-x", _fm(serves="[O1]"))
    2407-    assert "serves: set, but there is no product doc" in _details(tmp_path)
    2408-
    2409-
    2410-def test_serves_is_read_as_text(tmp_path: Path) -> None:
    2411-    _product(tmp_path)
    2412-    folder = _change(tmp_path, "001-x", _fm(serves="[O01, none]"))
    2413-    assert sdlc.load_change(folder, tmp_path)["serves"] == ["O01", "none"]
    2414-
    2415-
    2416-# ---------------------------------------------------------------- what close does to the register
    2417-
    2418-IDEAS = (
    2419-    "# Ideas\n\n> Seeds, not a backlog.\n\n"
    2420-    "## [2026-10-01-1] [seed] Keep drafts\n\nThe first.\n\n"

### Call 5

Command:
    grep -n "^def needs_of\|^def column\|^def _fm\|^def _product\|^def _change\b\|^def _change(\|^def _details\|^def _repo" scripts/sdlc.py tests/test_sdlc.py; grep -n "needs_of(\|column(" tests/test_sdlc.py | head -20
Exit: 0
Output:
    2896:    """A record as `needs_of()` reads it: an open change with nothing to say, then `fields`."""
    2924:        got = (sdlc.needs_of(rec), sdlc.answered(rec))
    2939:        assert sdlc.needs_of(_rec(stopped={"way": way, "next": "x"})) == [need]
    2940:    assert sdlc.needs_of(_rec(stopped={"way": None, "next": "x"})) == [
    2944:        assert sdlc.needs_of(_rec(stage=stage, stopped={"way": "rerun"})) == [], stage
    2953:    assert sdlc.needs_of(_rec(parked=park, now="2026-11-21T15:30:00Z")) == []
    2954:    assert sdlc.needs_of(_rec(parked=park, now="2026-11-21T16:00:00Z")) == [
    2958:    assert sdlc.needs_of(stopped) == ["stopped: free what it waits on and rerun"]
    2959:    assert sdlc.needs_of(_rec(stage="test", parked=park, now="2026-11-21T17:00:00Z")) == []
    2971:    assert sdlc.needs_of(under_way) == [] and sdlc.mend_running(under_way) == mend
    2972:    assert sdlc.column(under_way | {"needs": [], "mode": "factory"}) == "building"
    2974:    [need] = sdlc.needs_of(left)
    2981:    assert sdlc.needs_of(used_up) == ["stopped: fix its cause and rerun"]
    2983:    assert sdlc.needs_of(under_way | {"mending": None}) == ["stopped: rerun to ask an agent again"]
    2984:    assert sdlc.needs_of(under_way | {"now": None}) == ["stopped: rerun to ask an agent again"]
    2987:    assert sdlc.needs_of(reasking) == [] and sdlc.mend_running(reasking) == mend
    2988:    assert sdlc.needs_of(reasking | {"now": "2026-11-22T17:02:00Z"}) == [need]
    2989:    assert sdlc.needs_of(reasking | {"mending": None}) == ["stopped: rerun to ask an agent afresh"]
    2997:        [need] = sdlc.needs_of(_rec(stopped={"way": way, "next": "x"}))
    3006:    assert sdlc.needs_of(rec) == ["stopped: fix its cause and rerun", "decide D3", "decide D1"]

### Call 6

Command:
    sed -n 6839,6880p scripts/sdlc.py; sed -n 6976,7010p scripts/sdlc.py; sed -n 2885,2930p tests/test_sdlc.py; sed -n 195,215p tests/test_sdlc.py; sed -n 2280,2300p tests/test_sdlc.py
Exit: 0
Output:
    PRODUCT = """\
    # Product

    ## Outcomes

    - O1. **Unaided setup.** A new user finishes setup unaided
    - ~~O2. Drafts sync across devices~~ Dropped: nobody asked for it
    """


    def _product(root: Path, text: str = PRODUCT) -> None:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "PRODUCT.md").write_text(text, encoding="utf-8")


    def _details(root: Path) -> list[str]:
        return [p["detail"] for p in sdlc.analyze(root, today=date(2026, 10, 17))["problems"]]


    def test_with_no_product_doc_check_and_config_are_unchanged(tmp_path: Path, capsys) -> None:

### Call 7

Command:
    grep -n "serving_clause" tests/test_factory_seed.py; sed -n 525,545p tests/test_factory_seed.py; grep -n "def test_an_issue_number_a_local_folder_holds_is_refused" -A30 tests/test_archive.py; grep -n "def test_another_slash_command_is_not_a_stop" -A30 tests/test_metrics.py; sed -n 1615,1625p tests/test_retro.py
Exit: 0
Output:
    375-    ])  # fmt: skip
    376-    s = _summary(events)
    377-    kinds = s["stages"]["design"]["kinds"]
    378-    assert kinds == {"after_gate": 1, "revise": 1, "asked": 1, "unprompted": 0, "interrupt": 1,
    379-                     "fix": 0}  # fmt: skip
    380-    assert s["stages"]["intent"]["kinds"]["unprompted"] == 1
    381-    assert s["stages"]["design"]["extra"] == sum(kinds.values())
    382-
    383-
    384-@pytest.mark.parametrize(
    385-    "text, asked",
        assert a["moves"] == [{"ids": ["O1", "O3"], "text": "setups up"}]
        product = out["product"]
        assert product["outcomes"]["O1"] == {
            "closed": [{"change": "001-a", "release": None, "moves": ["setups up"]}], "open": [],
        }  # fmt: skip
        assert "O2" not in product["outcomes"], "only open outcomes are scored"
        assert product["unlinked"] == ["002-b"] and product["none"] == ["003-c"]
        assert product["unserved"] == []
        assert product["next_ids"] == {"O": "O4"}

### Call 8

Command:
    grep -n "^def cmd\b\|^def cmd(\|^def user(\|^def turn(\|^def _events\|^def _summary\|^def _spec_session" -A12 tests/test_metrics.py | head -90; grep -n "words\b\|\"words\"" tests/test_metrics.py | head; sed -n 1055,1080p scripts/metrics.py; grep -n "def _words" -A15 scripts/metrics.py
Exit: 75
Output:
    410-say-one-thing-about-each-small-reading: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 9

Command:
    grep -n "^def cmd(\|^def user(\|^def turn(\|^def _events\|^def _summary\|^def _spec_session" -A12 tests/test_metrics.py | head -90
Exit: 75
Output:
    410-say-one-thing-about-each-small-reading: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 10

Command:
    grep -n "def _words" -A14 scripts/metrics.py && grep -n "def _spec_session" -A10 tests/test_metrics.py && grep -n "MESSAGE_RE =" scripts/guard.py && grep -n "def typed" -A8 tests/test_guard.py
Exit: 75
Output:
    410-say-one-thing-about-each-small-reading: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 11

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k "serves or product_doc"
Exit: 1
Output:
    ________________ test_a_missing_serves_line_is_no_need_at_build ________________

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-1426/test_a_missing_serves_line_is_0')

        def test_a_missing_serves_line_is_no_need_at_build(tmp_path: Path) -> None:
            """410 R3: a running change with no `serves:` line, under a product doc, isn't moved to Needs
            you for it: the build question's yes already said `serving no outcome`."""
            _product(tmp_path)
            folder = _change(tmp_path, "001-x", _fm(stage="build"))
            rec = sdlc.load_change(folder, tmp_path)
            needs = sdlc.needs_of(_rec(problems=rec["errors"]))
    >       assert not [n for n in needs if "serves" in n], needs
    E       AssertionError: ['fix: serves: missing; name the outcomes this serves from the product doc, or none']
    E       assert not ['fix: serves: missing; name the outcomes this serves from the product doc, or none']

    tests/test_sdlc.py:2413: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_with_a_product_doc_every_open_change_says_what_it_serves[None-plan-None]
    FAILED tests/test_sdlc.py::test_a_missing_serves_line_is_no_need_at_build - A...
    2 failed, 14 passed, 318 deselected in 1.81s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_a_slash_command_written_message_first_is_a_command tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused
Exit: 1
Output:
    capsys = <_pytest.capture.CaptureFixture object at 0x10b1a95e0>

        def test_an_issue_number_a_local_folder_holds_is_refused(tmp_path, gh, capsys) -> None:
            root = _repo(tmp_path)
            _config(root, '[archive]\ntarget = "github"\n')
            (root / ".sdlc" / "work" / "001-old").mkdir(parents=True)
            assert sdlc.cmd_new(root, "fresh", 1, None) == 1
            err = capsys.readouterr().err
            assert "already holds, so closed it" in err
            # 410 R8: the advice names the setting numbering follows today, never the retired key.
    >       assert "`[archive] target`" in err and "ids =" not in err, err
    E       AssertionError: ⚠  issue #1 has a number a locally numbered open change already holds, so closed it. Keep `ids = "local"` until those are archived
    E
    E       assert ('`[archive] target`' in '⚠  issue #1 has a number a locally numbered open change already holds, so closed it. Keep `ids = "local"` until those are archived\n')

    tests/test_archive.py:225: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_a_slash_command_written_message_first_is_a_command
    FAILED tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused
    2 failed in 1.32s

### Call 13

Command:
    grep -n "MESSAGE_RE = " scripts/guard.py && grep -n "def _words" -A14 scripts/metrics.py
Exit: 0
Output:
    69:MESSAGE_RE = re.compile(r"^\s*<command-message>[^<]*</command-message>\s*")
    944:def _words(text: str, command: bool) -> int:
    945-    """How many words the person typed: a slash command's name and its arguments, else the text
    946-    without the harness's tagged blocks around it. A count, never the words."""
    947-    if command:
    948-        args = ARGS_RE.search(text)
    949-        return 1 + (len(args.group(1).split()) if args else 0)
    950-    return len(re.sub(r"<[^>]+>.*?</[^>]+>", " ", text, flags=re.S).split())
    951-
    952-
    953-def _call(ts: datetime, tool: str, inp: dict, role: str | None = None) -> dict:
    954-    """One tool call as a `tool` event: its name as a prompt's is, its error unknown until its
    955-    result is read."""
    956-    call = {"ts": ts, "kind": "tool", "name": _prompt_name(tool, inp), "error": None}
    957-    if role:
    958-        call["role"] = role

### Call 14

Command:
    uv run --group dev pytest -q tests/test_metrics.py tests/test_guard.py tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused tests/test_factory_seed.py tests/test_retro.py tests/test_sdlc.py -n 4
Exit: 1
Output:
                        exc.stdout, exc.stderr = process.communicate()
                    else:
                        # POSIX _communicate already populated the output so
                        # far into the TimeoutExpired exception.
                        process.wait()
                    raise
                except:  # Including KeyboardInterrupt, communicate handled that.
                    process.kill()
                    # We don't call process.wait() as .__exit__ does that for us.
                    raise
                retcode = process.poll()
                if check and retcode:
    >               raise CalledProcessError(retcode, process.args,
                                             output=stdout, stderr=stderr)
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-1429/popen-gw3/test_the_architecture_block_st0/repo', 'commit', '-q', '-m', 'ship 006

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
    1 failed, 1105 passed in 125.01s (0:02:05)

### Call 15

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 3.76s

### Call 16

Command:
    grep -n "serves" docs/REFERENCE.md skills/setup/SKILL.md skills/setup/drafts.md && grep -n "unlinked\|before the doc" scripts/retro.py | head
Exit: 0
Output:
    docs/REFERENCE.md:51:product = ".sdlc/PRODUCT.md"                # the default: users and outcomes every intent serves; off while absent
    docs/REFERENCE.md:937:**The board.** `/sdlc:dashboard` runs `sdlc.py board [--port N]` (5170 unless named), which serves
    docs/REFERENCE.md:1074:a port the OS picks, and prints it. A running board serves `board.py` and `sdlc.py` as they are
    docs/REFERENCE.md:1365:With a product doc, every open change's intent says what it serves: `serves: [O1]`, or
    docs/REFERENCE.md:1366:`serves: none` for a change that serves no outcome on purpose (a refactor, process work).
    skills/setup/SKILL.md:116:each open change `check` reported for a missing `serves:` line: its intent is in its own worktree,
    skills/setup/drafts.md:72:  code serves.
    skills/setup/drafts.md:185:  Say that from then on every open change needs a `serves:` line, and add the `retro.evidence`
    316:    (`unlinked`, from before the doc) or say `none`, and those by their seeds' themes; the open
    343:        "unlinked": [c["name"] for c in changes if c["serves"] is None],

### Call 17

Command:
    sed -n 1360,1375p docs/REFERENCE.md && echo ---- && sed -n 108,122p skills/setup/SKILL.md && echo ---- && sed -n 180,190p skills/setup/drafts.md && echo ---- && sed -n 310,320p scripts/retro.py
Exit: 0
Output:
        human to correct.

      Say that from then on every open change needs a `serves:` line, and add the `retro.evidence`
      commands to `.sdlc/config.toml`.
    - **Lightweight**: no product or project doc. Everything else above and below is drafted as it
      would be for a product, and every gate stays.
    - **`AGENTS.md` and `CLAUDE.md`**: when the repo has neither, write the guide as `AGENTS.md`, which
      other coding agents read too, by `/init`'s rules: the commands to build, lint and test,
    ----
        open_recs: list[dict],
        direction: dict,
        bases: dict[str, str | None],
    ) -> dict:
        """What the product pass counts: for each open outcome, the changes closed since the last
        retrospective that serve it and the open ones that do; the closed changes that name no outcome
        (`unlinked`, from before the doc) or say `none`, and those by their seeds' themes; the open
        outcomes nothing serves; the open changes still naming one a retrospective has struck
        (`stale`); and the direction doc's open goals and milestones that reach no open outcome
        (`uncited`). Then the evidence."""
        open_ids = [i["id"] for i in doc["items"] if i["status"] == "open"]

### Call 18

Command:
    awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/410-say-one-thing-about-each-small-reading/checks.md > /tmp/410-check.sh && sh /tmp/410-check.sh; echo "exit=$?"
Exit: 0
Output:
    exit=1

### Call 19

Command:
    git grep -n "serves: missing\|missing .serves\|needs a .serves\|owe the line\|ids = \"local\"" -- . ':!.sdlc/work' ':!CHANGELOG*'
Exit: 0
Output:
    (Bash completed with no output)

### Call 20

Command:
    sh /tmp/410-check.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 21

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 410
Exit: 1
Output:
    E501 Line too long (130 > 100)
       --> scripts/retro.py:316:101
        |
    314 |     """What the product pass counts: for each open outcome, the changes closed since the last
    315 |     retrospective that serve it and the open ones that do; the closed changes that name no outcome
    316 |     (`unlinked`, no `serves:` line, kept apart from a deliberate `none`) or say `none`, and those by their seeds' themes; the open
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    317 |     outcomes nothing serves; the open changes still naming one a retrospective has struck
    318 |     (`stale`); and the direction doc's open goals and milestones that reach no open outcome
        |

    Found 1 error.

### Call 22

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 410
Exit: 75
Output:
    410-say-one-thing-about-each-small-reading: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 23

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 410
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/410-say-one-thing-about-each-small-reading/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 24

Command:
    sh /tmp/410-check.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k "serves or product_doc or missing_serves" tests/test_metrics.py tests/test_guard.py tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused tests/test_factory_seed.py -n 4
Exit: 75
Output:
    410-say-one-thing-about-each-small-reading: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 26

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k "serves or product_doc or missing_serves" tests/test_metrics.py tests/test_guard.py tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused tests/test_factory_seed.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 1.02s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_metrics.py tests/test_guard.py tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused tests/test_factory_seed.py tests/test_retro.py -k "not architecture_block" -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 56%]
    ........................................................................ [ 65%]
    ........................................................................ [ 74%]
    ........................................................................ [ 84%]
    ........................................................................ [ 93%]
    ..................................................                       [100%]
    770 passed in 106.11s (0:01:46)

