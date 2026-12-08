# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 154f6d34-e416-477f-b833-5be3c6b8a276
Task: rework

### Call 1

Command:
    grep -n "def _case_failures" -A16 plugins/factory/scripts/landing.py; grep -n "def _cases_part" -A24 plugins/factory/scripts/landing.py; grep -n "def _cases_signals" -A16 plugins/factory/scripts/landing.py; grep -n 'failed or skipped' -B2 -A2 plugins/factory/scripts/landing.py
Exit: 0
Output:
    902-        out.append(f"skills' cases failed: {', '.join(each)}{where}")
    903-    if cases.get("environment"):
    904-        out.append(f"skills' cases hit the environment: {', '.join(cases['environment'])}")
    905-    if cases.get("skipped"):
    906-        out.append(f"skills' cases skipped: {cases['skipped']}")
    907-    return out
    908-
    909-
    910-def land_question(
    916-    308 R11; else run as shown, and again as stacked), the person's steps (run or confirmed by
    917-    the person), the cases, the base branch's build at the tip (a change
    918:    whose `build` is true, `build_due()`), for failed or skipped cases approved as shown, for the
    919-    dispositions and confirmations, for the agents' nits to file, and for `How to recover:`, each
    920-    only when some change in the batch has one, and the cases' total ceiling, the sum of each
    --
    946-        parts.append("its slow gate run once at the tip")
    947-    if any((c["cases"] or {}).get("failed") or (c["cases"] or {}).get("skipped") for c in batch):
    948:        parts.append("its failed or skipped skills' cases approved as shown")
    949-    undone = any(c["undone"] for c in batch)
    950-    assumed = any(c["assumed"] for c in batch)

### Call 2

Command:
    grep -n "def _all_checkouts" -A12 plugins/factory/scripts/factory.py; grep -n "def land_shown" plugins/factory/scripts/landing.py
Exit: 0
Output:
    622:def _all_checkouts(root: Path) -> list[Path]:
    623-    """Every checkout of this repo, a detached one (a rebase under way) included."""
    624-    out = _git(root, "worktree", "list", "--porcelain") or ""
    625-    return [
    626-        Path(line[len("worktree ") :]) for line in out.splitlines() if line.startswith("worktree ")
    627-    ]
    628-
    629-
    630-def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    631-    """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
    632-    never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
    633-    that is the file's text, read in place of this checkout's (`_run_fields()`)."""
    634-    light = DEFAULTS["light"]
    645:def land_shown(batch: list[dict]) -> str:

### Call 3

Command:
    cat >> tests/test_land.py <<'EOF'


    def test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown(tmp_path: Path) -> None:
        """313: a host's run that exited 1 with no case failed is `inconclusive` in its `scope.json`;
        the note alone (`ran, 1 of 2`) reads as a pass, so the landing reads the record: the change's
        cases show it with the run, its signals name it, and the question approves it as shown."""
        root = tmp_path / "host"
        root.mkdir()
        _git(root, "init", "-q", "-b", "main")
        rel = ".sdlc/reports/cases-2026-12-08-1"
        (root / rel).mkdir(parents=True)
        record = {"scope": "change", "source": "host", "cases": ["a", "b"], "inconclusive": True}
        (root / rel / "scope.json").write_text(json.dumps(record), encoding="utf-8")
        folder = root / ".sdlc" / "work" / "001-a"
        folder.mkdir(parents=True)
        factory._note_line(folder, factory.CASES_RE, f"Skill evals: ran, 1 of 2; run: {rel}")
        part = factory.landing._cases_part(root, folder, {"scope": ["a", "b"], "cap_usd": 2})
        assert part["inconclusive"] is True and part["failed"] == []
        assert f"skills' cases inconclusive: no case failed, run in {rel}" in (
            factory.landing._cases_signals(part)
        )
        shown = factory.landing.land_shown([_entry("001-a", cases=part)])
        assert f"  - inconclusive: no case failed, run in {rel}" in shown
        asked = factory.landing.land_question([_entry("001-a", cases=part)], "main")
        assert "its failed or skipped skills' cases approved as shown" in asked
        plain = factory.landing._cases_part(root, folder, {"scope": ["a"], "cap_usd": 2})
        (root / rel / "scope.json").write_text(json.dumps({"scope": "change"}), encoding="utf-8")
        plain = factory.landing._cases_part(root, folder, {"scope": ["a"], "cap_usd": 2})
        assert plain["inconclusive"] is False
        assert "approved as shown" not in factory.landing.land_question(
            [_entry("001-a", cases=plain)], "main"
        )


    def test_an_unread_scope_is_shown_before_the_yes() -> None:
        """313: the person reads why a host's scope didn't read under the change's cases."""
        cases = {"scope": [], "cap_usd": 5, "unread": "exit 1", "failed": [], "environment": [],
                 "skipped": None, "run": None}  # fmt: skip
        shown = factory.landing.land_shown([_entry("001-a", cases=cases)])
        assert "  Skills' cases (at most $5): \n" in shown + "\n" or "Skills' cases" in shown
        assert "  - scope unread: exit 1" in shown
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "inconclusive_host or unread_scope_is_shown" 2>&1 | grep -E "^(FAILED|E  |[0-9]+ )" | head
Exit: 0
Output:
    E       KeyError: 'inconclusive'
    FAILED tests/test_land.py::test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown
    1 failed, 1 passed, 169 deselected in 1.83s

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    o1 = '''    plain = factory.landing._cases_part(root, folder, {"scope": ["a"], "cap_usd": 2})
        (root / rel'''
    n1 = '''    (root / rel'''
    o2 = '''    assert "  Skills' cases (at most $5): \\n" in shown + "\\n" or "Skills' cases" in shown
    '''
    n2 = '''    assert "Skills' cases (at most $5)" in shown
    '''
    for o, n in ((o1, n1), (o2, n2)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s)

    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    reps = [
    ('''def _case_failures(root: Path, note: dict) -> list[dict]:
        """The note's failed cases, each with the graders that failed in its runs, read from the run's
        `scope.json` in the main checkout; with no readable record, the cases alone."""
        record = None
        if note.get("run"):
            checkouts = factory._all_checkouts(root)
            home = checkouts[0] if checkouts else root
            try:
                record = json.loads((home / note["run"] / "scope.json").read_text(encoding="utf-8"))
            except (OSError, ValueError):
                record = None
        graders = cases_failures(record if isinstance(record, dict) else None)
        return [{"case": c, "graders": graders.get(c, [])} for c in note["failed"]]''',
    '''def _case_record(root: Path, note: dict) -> dict | None:
        """The `scope.json` of the run the note names, in the main checkout; None without one."""
        if not note.get("run"):
            return None
        checkouts = factory._all_checkouts(root)
        home = checkouts[0] if checkouts else root
        try:
            record = json.loads((home / note["run"] / "scope.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        return record if isinstance(record, dict) else None


    def _case_failures(root: Path, note: dict) -> list[dict]:
        """The note's failed cases, each with the graders that failed in its runs, read from the run's
        `scope.json` in the main checkout; with no readable record, the cases alone."""
        graders = cases_failures(_case_record(root, note))
        return [{"case": c, "graders": graders.get(c, [])} for c in note["failed"]]


    def _case_inconclusive(root: Path, note: dict) -> bool:
        """Whether the note's run was a host's `inconclusive` one (its `run` exited 1 with no case
        failed, 313), which only its `scope.json` says: its note reads like a pass."""
        return (_case_record(root, note) or {}).get("inconclusive") is True'''),
    ('''    `skipped`, and the `run`."""
        note = factory.read_cases_note(folder)''',
    '''    `skipped`, whether a host's run was `inconclusive` (from its record), and the `run`."""
        note = factory.read_cases_note(folder)'''),
    ('''        "environment": note["environment"] if note else [],
            "skipped": note["skipped"] if note else None, "run": note["run"] if note else None,
        }  # fmt: skip


    def _usd(''',
    '''        "environment": note["environment"] if note else [],
            "inconclusive": bool(note) and note["ran"] and _case_inconclusive(root, note),
            "skipped": note["skipped"] if note else None, "run": note["run"] if note else None,
        }  # fmt: skip


    def _usd('''),
    ('''    if cases.get("environment"):
            out.append(f"skills' cases hit the environment: {', '.join(cases['environment'])}")''',
    '''    if cases.get("environment"):
            out.append(f"skills' cases hit the environment: {', '.join(cases['environment'])}")
        if cases.get("inconclusive"):
            out.append(f"skills' cases inconclusive: no case failed{_run_in(cases)}")'''),
    ('''    """What a change's note says its skills' cases did that only the person accepts: cases that
        failed (with their graders, and the run), hit the environment, or were skipped."""''',
    '''    """What a change's note says its skills' cases did that only the person accepts: cases that
        failed (with their graders, and the run), hit the environment, a host's run that was
        inconclusive, or were skipped."""'''),
    ('''    if cases.get("environment"):
            lines.append(f"  - hit the environment: {', '.join(cases['environment'])}")''',
    '''    if cases.get("environment"):
            lines.append(f"  - hit the environment: {', '.join(cases['environment'])}")
        if cases.get("inconclusive"):
            lines.append(f"  - inconclusive: no case failed{_run_in(cases)}")'''),
    ('''def _cases_signals(cases: dict) -> list[str]:''',
    '''def _run_in(cases: dict) -> str:
        """`, run in <folder>` for a change's cases with a run, else nothing."""
        return f", run in {cases['run']}" if cases.get("run") else ""


    def _cases_signals(cases: dict) -> list[str]:'''),
    ('''    if any((c["cases"] or {}).get("failed") or (c["cases"] or {}).get("skipped") for c in batch):''',
    '''    if any((c["cases"] or {}).get(k) for c in batch for k in ("failed", "inconclusive", "skipped")):'''),
    ('''whose `build` is true, `build_due()`), for failed or skipped cases approved as shown, for the''',
    '''whose `build` is true, `build_due()`), for failed, inconclusive or skipped cases approved as
        shown, for the'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:70]
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    grep -n "graders and where its traces are, the cases the sandbox spoiled" plugins/factory/scripts/landing.py
Exit: 0
Output:
    719:    graders and where its traces are, the cases the sandbox spoiled, and a skip with why."""

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    o = "graders and where its traces are, the cases the sandbox spoiled, and a skip with why.\"\"\""
    n = ("graders and where its traces are, the cases the sandbox spoiled, a host's run that was\n"
         "    inconclusive, a host's scope that didn't read, and a skip with why.\"\"\"")
    assert s.count(o) == 1; s = s.replace(o, n); p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land.py >/dev/null 2>&1; uv run --group dev pytest -q -n 8 tests/test_land.py 2>&1 | grep -E "^(FAILED|E  |[0-9]+ )" | head -20
Exit: 0
Output:
    E       AssertionError: assert {'scope': ['s...led': [], ...} == {'scope': ['s...led': [], ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'inconclusive': False}
    E         Use -v to get more diff
    E       AssertionError: assert {'scope': ['s...ites']}], ...} == {'scope': ['s...ites']}], ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'inconclusive': False}
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_land_check_shows_each_changes_checks_cases_notes_decisions_and_recovery
    FAILED tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal - Ass...
    2 failed, 169 passed in 132.48s (0:02:12)

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    reps = [
    ('''"failed": [], "environment": [], "skipped": None,
                                          "run": None}''',
    '''"failed": [], "environment": [], "skipped": None,
                                          "run": None, "inconclusive": False}'''),
    ('''"environment": ["ship-risky"], "skipped": None, "run": run}''',
    '''"environment": ["ship-risky"], "skipped": None, "run": run,
                        "inconclusive": False}'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_land.py >/dev/null 2>&1; uv run --group dev pytest -q tests/test_land.py -k "land_check_shows_each or failed_case_is_a_signal" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 169 deselected in 21.66s

### Call 7

Command:
    f=plugins/factory/skills/land/SKILL.md; sed -n 64,74p $f; echo ---; sed -n 98,106p $f; echo ---; sed -n 172,178p $f; echo ---; sed -n 104,116p skills/ship/SKILL.md
Exit: 0
Output:
      run here: the train runs them again as stacked), its acceptance checks, through `sdlc.py
      accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
    - for a change with skills' cases in scope whose `cases` still isn't `noted` (Step 1 runs them;
      this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the
      `Skill evals:` line ship reads (a skipped run says why, and is no stop):
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`
    ---
      `review.irreversible` name, and `deep`, true when a sensitive one is touched. A deep diff gets
      the slow gate whatever `build_when` says (Step 2) and the fresh-context reviewer (Step 3); an
      irreversible one gets `How to recover:` in its commit (Step 4). Risk never changes the tier: it
      deepens the review, nothing else. The script reads `[review]` from the base branch's checkout,
      so a change can't lighten its own review by editing it.
    - **`context`**: the docs the context pass weighs in Step 3.
    - **`cases`**: in this plugin's own repo, the skills' cases this diff calls for (`scope`), which
      Step 1 runs; `available: false` everywhere else, and then nothing below mentions them.
    - **`branches`**: the files beside this skill this change calls for: `factory.md` (a change built
      by agents, with a `decision.md`), `assumed.md` (an open line in `decisions`), `undone.md`,
      `closes.md`, `recover.md`, `fresh.md`, then `security.md`, `behaviour.md`, `ui.md` and `docs.md`
      as `passes` applies, `cases.md`, `conflict.md`.

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md")
    s = p.read_text()
    reps = [
    ('''`cases` (the skills' cases in `scope`, with `cap_usd`,
    the ceiling of its own run,''',
    '''`cases` (the skills' cases in `scope`, with `cap_usd`,
    the ceiling of its own run, `unread`, why a host's `[cases]` scope didn't read, when it didn't,'''),
    ('''they were `skipped`, and the `run`),''',
    '''they were `skipped`, whether a host's run was `inconclusive`, and the `run`),'''),
    ('''For each change in the batch whose `cases` has a `scope` and isn't
    `noted`''',
    '''For each change in the batch whose `cases` has a `scope` or an `unread`
    and isn't `noted`'''),
    ('''- for a change with skills' cases in scope whose `cases` still isn't `noted`''',
    '''- for a change with skills' cases in scope, or a host's scope `unread`, whose `cases` still
      isn't `noted`'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s)
    p = Path("skills/ship/SKILL.md")
    s = p.read_text()
    o = '''- **`cases`**: in this plugin's own repo, the skills' cases this diff calls for (`scope`), which
      Step 1 runs; `available: false` everywhere else, and then nothing below mentions them.'''
    n = '''- **`cases`**: the skills' cases this diff calls for (`scope`), from this plugin's own `evals/`
      or a host's `[cases]` (`unread` when its scope didn't read, with why), which Step 1 runs when
      `branches` names `cases.md`; `available: false` when the repo has neither, and then nothing
      below mentions them.'''
    assert s.count(o) == 1; s = s.replace(o, n); p.write_text(s)
    EOF
    grep -n "capped (at most" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    104:capped (at most $<cap_usd>), then run it, named here and in no rule, so the harness asks first:

### Call 9

Command:
    grep -n "def _cases_table" -A8 tests/test_host_cases.py; grep -n "def test_a_half_set_table_runs_nothing" -B1 -A6 tests/test_host_cases.py
Exit: 0
Output:
    74:def _cases_table(fake: Path, kind: str = "scope") -> str:
    75-    call = f"{shlex.quote(Path(sys.executable).as_posix())} {shlex.quote(fake.as_posix())}"
    76-    return (f'[cases]\nscope = "{call} {kind} {{base}}"\n'
    77-            f'run = "{call} run {{base}} {{out}}"\n')  # fmt: skip
    78-
    79-
    80-class Host(types.SimpleNamespace):
    81-    root: Path  # the main checkout
    82-    tree: Path  # the change's worktree
    202-
    203:def test_a_half_set_table_runs_nothing(tmp_path, monkeypatch) -> None:
    204-    """R2: `scope` without `run` reads as no `[cases]`."""
    205-    h = _host(tmp_path, monkeypatch, config=_cases_table(tmp_path / "fake-cases").split("run")[0])
    206-    assert _report(h) == {"available": False}
    207-    assert h.calls() == [] and sdlc.has_cases(h.root) is False
    208-
    209-

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_host_cases.py")
    s = p.read_text()
    o = '''def test_a_half_set_table_runs_nothing(tmp_path, monkeypatch) -> None:
        """R2: `scope` without `run` reads as no `[cases]`."""
        h = _host(tmp_path, monkeypatch, config=_cases_table(tmp_path / "fake-cases").split("run")[0])
        assert _report(h) == {"available": False}
        assert h.calls() == [] and sdlc.has_cases(h.root) is False
    '''
    n = '''@pytest.mark.parametrize("dropped", ["run = ", "scope = "])
    def test_a_half_set_table_runs_nothing(tmp_path, monkeypatch, dropped) -> None:
        """R2: `scope` without `run`, or `run` without `scope`, reads as no `[cases]`: a table that
        parses, so it is unset for being half-set, never for failing to parse."""
        whole = _cases_table(tmp_path / "fake-cases").splitlines(keepends=True)
        half = "".join(line for line in whole if not line.startswith(dropped))
        assert tomllib.loads(half)["cases"].keys() == {"scope", "run"} - {dropped.split()[0]}
        h = _host(tmp_path, monkeypatch, config=half)
        assert _report(h) == {"available": False}
        assert h.calls() == [] and sdlc.has_cases(h.root) is False
        assert sdlc.CASES_HALF in sdlc.load_config(h.root)[1]
    '''
    assert s.count(o) == 1; s = s.replace(o, n)
    s = s.replace("import sys\nimport types\n", "import sys\nimport tomllib\nimport types\n", 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_host_cases.py -k half_set 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 39 deselected in 0.49s

### Call 11

Command:
    cp scripts/sdlc.py /tmp/sdlc313.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    o = '    if not (table.get("scope") and table.get("run")):\n        return None\n    return {"scope"'
    assert s.count(o) == 1
    p.write_text(s.replace(o, '    if not (table.get("scope") or table.get("run")):\n        return None\n    return {"scope"'))
    EOF
    uv run --group dev pytest -q tests/test_host_cases.py -k half_set 2>&1 | tail -1; cp /tmp/sdlc313.bak scripts/sdlc.py && git diff --stat scripts/sdlc.py
Exit: 0
Output:
    2 failed, 39 deselected in 1.33s
     scripts/sdlc.py | 257 ++++++++++++++++++++++++++++++++++++++++++++++++++++----
     1 file changed, 241 insertions(+), 16 deletions(-)

### Call 12

Command:
    grep -n "cases.scope\` and \`cases.run\`: \`{base}\`\|### Your own skills' cases\|^The commands \`sdlc.py\` runs itself\|^A \`\[docs\]\` path under\|^### Risky paths" docs/REFERENCE.md
Exit: 0
Output:
    107:- `cases.scope` and `cases.run`: `{base}` is the merge base of the change's branch with the base
    111:### Your own skills' cases: `[cases]`
    136:The commands `sdlc.py` runs itself (`release.after_bump`, `release.prepare`, `release.publish`,
    157:A `[docs]` path under `.sdlc/work/` is read like any other, from the checkout `config` runs in.
    159:### Risky paths: `[review]`

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    lines = p.read_text().splitlines(keepends=True)
    # subsection: line 111 .. 135 (1-based), i.e. indices 110..134
    sub = lines[110:135]
    assert sub[0].startswith("### Your own skills' cases")
    rest = lines[:110] + lines[135:]
    s = "".join(rest)
    anchor = "### Risky paths: `[review]`"
    assert s.count(anchor) == 1
    body = "".join(sub)
    if not body.endswith("\n\n"):
        body += "\n"
    s = s.replace(anchor, body + anchor)
    o = '''  branch, the commit its diff is taken from, and `{out}` the absolute path of a fresh, empty
      folder under `.sdlc/reports/` that `run` writes into.'''
    n = '''  branch, the commit its diff is taken from, and `{out}` the absolute path of a fresh folder
      under `.sdlc/reports/` that `run` writes into. It already holds `run-cases`' own `scope.json`
      and nothing else, which `run` leaves in place and never counts as an earlier run.'''
    assert s.count(o) == 1
    s = s.replace(o, n)
    p.write_text(s)
    EOF
    sed -n 100,175p docs/REFERENCE.md
Exit: 0
Output:
      `Skill evals: skipped, <why>` line is a skip with that why. It exits 0 when every case passed, 1
      on a failed case (or, with none failed, an inconclusive run), and 2 when `{out}` already held a
      run; any other exit, or a last line that isn't the note, is a skip, never a pass.

    ### Risky paths: `[review]`

    `sensitive` and `irreversible` each list repo-relative paths: an entry ending in `/` names every
    path under it, any other is an fnmatch glob (`*` crosses `/`), and a renamed file counts by both its
    names. `sdlc.py preflight NNN` reports what the change's diff touches of each as its `risk` part,
    read from the base branch's checkout, so a change can't lighten its own review by editing them. A
    diff touching a `sensitive` path is `deep`: `/sdlc:ship` runs `commands.build` whatever
    `build_when` says, has the plugin's `sdlc:reviewer` agent review the diff in a fresh context (its
    findings marked `By: fresh` in `findings.md`) and its `sdlc:security` agent review it for
    security beside it (`By: ship-security`), and its question names the paths. One touching an
    `irreversible` path carries a `How to recover:` paragraph in its commit: for each, the command that
    reverses it, or the fix forward. Risk never changes a change's tier. With neither set, every change
    ships alike.

    `preflight`'s `passes` part says which of ship's further passes apply, each with `applies` and
    `why`, and none applies to a factory run (a change with a `decision.md`), whose own reviewers ran:

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); s = p.read_text()
    reps = [
    ('''  under `.sdlc/reports/` that `run` writes into. It already holds `run-cases`' own `scope.json`
      and nothing else, which `run` leaves in place and never counts as an earlier run. Both are filled in quoted for `sh`.''',
    '''  under `.sdlc/reports/` that `run` writes into. It already holds `run-cases`' own `scope.json`
      and nothing else, which `run` leaves in place and never counts as an earlier run. Both are
      filled in quoted for `sh`.'''),
    ('''`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, each acceptance check, and
    `cases.scope` and `cases.run`, from the change's checkout) run as `sh -c "<command>"` from the repo
    root on every platform: `/bin/sh` on macOS and
    Linux, and on Windows the `sh` on `PATH`, Git for Windows', never `cmd.exe`. So one config means''',
    '''`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, each acceptance check, and
    `cases.scope` and `cases.run`, from the change's checkout) run as `sh -c "<command>"` from the repo
    root on every platform: `/bin/sh` on macOS and Linux, and on Windows the `sh` on `PATH`, Git for
    Windows', never `cmd.exe`. So one config means'''),
    ('''on a failed case (or, with none failed, an inconclusive run), and 2 when `{out}` already held a
      run;''',
    '''on a failed case (or, with none failed, an inconclusive run, which ship and the landing show as
      its own finding and signal), and 2 when `{out}` already held an earlier run;'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:60]
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    awk 'NR>=95 && NR<=160 && length>100 {print NR": "length}' docs/REFERENCE.md
Exit: 0
Output:
    159: 155

### Call 15

Command:
    sed -n 157,161p docs/REFERENCE.md; git diff -U0 docs/REFERENCE.md | grep -n "^+" | awk 'length>102'
Exit: 0
Output:
      `Skill evals: skipped, <why>` line is a skip with that why. It exits 0 when every case passed, 1
      on a failed case (or, with none failed, an inconclusive run, which ship and the landing show as
      its own finding and signal), and 2 when `{out}` already held an earlier run; any other exit, or a last line that isn't the note, is a skip, never a pass.

    ### Risky paths: `[review]`
    8:+scope = "./cases scope {base}"              # optional, with run: offline and free, the cases a change's diff calls for, as JSON
    9:+run = "./cases run {base} {out}"            # optional, with scope: paid, behind run-cases' prompt; ends with its Skill evals note
    21:+`cases.scope` and `cases.run`, from the change's checkout) run as `sh -c "<command>"` from the repo
    38:+  times out or prints anything else is shown as unread, with why, and ship still asks for the note.
    48:+  its own finding and signal), and 2 when `{out}` already held an earlier run; any other exit, or a last line that isn't the note, is a skip, never a pass.

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); s = p.read_text()
    o = '''  its own finding and signal), and 2 when `{out}` already held an earlier run; any other exit, or a last line that isn't the note, is a skip, never a pass.'''
    n = '''  its own finding and signal), and 2 when `{out}` already held an earlier run; any other exit,
      or a last line that isn't the note, is a skip, never a pass.'''
    assert s.count(o) == 1; p.write_text(s.replace(o, n))
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 17

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    394 files already formatted

### Call 18

Command:
    uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_host_cases.py tests/test_skills.py tests/test_feature_map.py tests/test_evals.py tests/test_registry.py tests/test_nothing_local.py tests/test_factory_skills.py
Exit: 5
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...


    no tests ran in 143.02s (0:02:23)

### Call 19

Command:
    ls tests | grep -i "factory.*skill\|skills"
Exit: 0
Output:
    test_skills.py

### Call 20

Command:
    uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_host_cases.py tests/test_skills.py tests/test_feature_map.py tests/test_evals.py tests/test_registry.py tests/test_nothing_local.py
Exit: 1
Output:
    ........................................................................ [ 96%]
    .........................                                                [100%]
    =================================== FAILURES ===================================
    ___________________ test_ship_s_skill_stays_under_its_budget ___________________
    [gw7] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/313-host-skill-cases/.venv/bin/python

        def test_ship_s_skill_stays_under_its_budget() -> None:
            """Every ship run reads `SKILL.md` whole: what only some runs need goes in a branch file.
            210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
            245's `--shipping` marks every run's steps for the board, so it stays too: by 3 more. 254's
            pointers to `assumed.md` and `--confirmed` sit in the steps that read every branch: by 5."""
            lines = len(BY_ID["sdlc:ship"].read_text(encoding="utf-8").splitlines())
    >       assert lines <= 488, f"ship's SKILL.md is {lines} lines"
    E       AssertionError: ship's SKILL.md is 490 lines
    E       assert 490 <= 488

    tests/test_skills.py:1343: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_ship_s_skill_stays_under_its_budget - Asser...
    1 failed, 816 passed in 534.07s (0:08:54)

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/ship/SKILL.md"); s = p.read_text()
    o = '''- **`cases`**: the skills' cases this diff calls for (`scope`), from this plugin's own `evals/`
      or a host's `[cases]` (`unread` when its scope didn't read, with why), which Step 1 runs when
      `branches` names `cases.md`; `available: false` when the repo has neither, and then nothing
      below mentions them.'''
    n = '''- **`cases`**: the cases this diff calls for (`scope`, or a host's `unread`), from `evals/` or a
      host's `[cases]`, run when `branches` names `cases.md`; `available: false` when there's neither.'''
    assert s.count(o) == 1; p.write_text(s.replace(o, n))
    EOF
    awk 'length>100' skills/ship/SKILL.md | head -3; uv run --group dev pytest -q tests/test_skills.py
Exit: 0
Output:
    description: Close out a change — run the repo's gate and any slow gate it configures, review the diff against the repo's review passes, including the change's own folder, then commit the code and the folder together (Stage 5 of the repo's
    like the CI cache, never in a checkout, and not one of those writes. `current` needs no mention. `fast-forwarded` or `rebased`: say so, with `behind` (the
    `.sdlc/work/NNN-slug/`, is part of the diff and of the commit: the review reads the artifacts alongside
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 98%]
    ..........                                                               [100%]
    514 passed in 16.31s

## Run 2

Session: 154f6d34-e416-477f-b833-5be3c6b8a276
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 98%]
    ..........                                                               [100%]
    514 passed in 14.85s

### Call 2

Command:
    uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_host_cases.py tests/test_skills.py tests/test_feature_map.py tests/test_evals.py tests/test_registry.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 35%]
    ........................................................................ [ 44%]
    ........................................................................ [ 52%]
    ........................................................................ [ 61%]
    ........................................................................ [ 70%]
    ........................................................................ [ 79%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    .........................                                                [100%]
    817 passed in 293.43s (0:04:53)

### Call 3

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    397 files already formatted

