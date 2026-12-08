# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0be05c07-603a-4185-be65-163f4c94d622
Task: build

### Call 1

Command:
    ls .sdlc/work/325-cases-from-base-tree && cat .sdlc/work/325-cases-from-base-tree/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Keeping `_scope_runner_edited()` for paths built on `{checkout}`.** A host that writes `{checkout}/tools/cases` has chosen to run the change's code, and REFERENCE says so. Guessing at a shell string's words is the brittleness that 2026-
    - **A timeout and a process group for `run`.** The intent doesn't ask for them, and `run` is paid and runs behind the person's prompt.

    ## Verification

    - `uv run --group dev pytest tests/test_host_cases.py -q`: every test passes, R1–R13's included. On macOS or Linux, R8's POSIX test takes about 1 s, not 30.
    - `uv run --group dev pytest tests/test_windows.py tests/test_skills.py tests/test_nothing_local.py -q -n auto`: passes.
    - `uv run --group dev pytest -q -m portable`: passes, including R8's Windows test. CI's Windows job runs this set.
    - `./check.sh`: ruff check, ruff format check, the full suite and `claude plugin validate --strict` all pass.
    - **The person's, never a requirement's:** in a scratch host whose `[cases]` runner calls `claude plugin eval` on `{checkout}`, run `sdlc.py run-cases <NNN>` once. That is a paid call, which the process doc keeps for a person. A healthy res

    **Boundaries.**
    - **Always:** a host's `[cases]` code runs from the base branch's tip, and the tree is removed after each run.
    - **Ask first:** any new write into the repo or the git common dir.
    - **Never:** run a host command from the change's checkout, add a worktree, touch the register, change this repo's `evals/` path, or add anything to `ALLOW_RULES`.

    ?? .sdlc/work/325-cases-from-base-tree/
    8caafd01 Close 315-encoding-on-windows
    9fdcb8b0 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers
    845dd160 Close 324-test-gaps-gate-popen

### Call 2

Command:
    ls .sdlc/work/325-cases-from-base-tree/runs; grep -n "_host_cases\|_host_scope\|_run_host_cases\|_scope_runner_edited\|_cases_report\|CASE_SCOPE_TIMEOUT\|def _sh\b\|def _sh(\|def _git(\|def _remove_workspace\|def has_cases\|def _case_run_dir\|def cmd_run_cases\|def _release_cases\|def _config_at" scripts/sdlc.py
Exit: 0
Output:
    4485:            timeout=CASE_SCOPE_TIMEOUT,
    4488:        return unread(f"timed out after {CASE_SCOPE_TIMEOUT}s")
    4523:def _cases_report(root: Path, path: Path | None) -> dict:
    4527:    `scope` runs only for a change (`_host_scope()`); with neither, `available` false and nothing
    4533:        host = _host_cases(home, trunk)
    4543:        edited = _scope_runner_edited(checkout, trunk, host["scope"])
    4546:        return out | _host_scope(checkout, base, host["scope"])
    4582:    report = _cases_report(root, path)
    4621:def _case_run_dir(home: Path) -> Path:
    4674:def _run_host_cases(root: Path, path: Path | None, report: dict) -> int:
    4695:    host = _host_cases(home, trunk)
    4702:    edited = _scope_runner_edited(checkout, trunk, host["run"])
    4753:def cmd_run_cases(root: Path, ident: str | None, keep: bool = False) -> int:
    4765:    report = _cases_report(root, path)
    4770:        return _run_host_cases(root, path, report)
    5008:    cases = _cases_report(root, path) if found["cases"] is None else {}
    7574:def _release_cases(home: Path) -> dict | None:
    7578:    cases = _cases_report(home, None)
    9741:        "cases": _cases_report(root, path),
    12106:    a["cases_nudge"] = cases_nudge(_cases_report(home, None))

### Call 3

Command:
    sed -n 500,540p scripts/sdlc.py && sed -n 800,840p scripts/sdlc.py && sed -n 4040,4060p scripts/sdlc.py && sed -n 4190,4220p scripts/sdlc.py && sed -n 4410,4790p scripts/sdlc.py
Exit: 0
Output:
        scope = "change" if path is not None else "full"
        cases = report.get("scope", []) if path is not None else sorted(report["cases"])
        if not cases:
            print(json.dumps({"skipped": "no case covers the skills this diff touches"}, indent=2))
            return 0
        home = main_root(root)
        run = _case_run_dir(home)
        rel = run.relative_to(home).as_posix()
        record: dict = {"scope": scope, "change": path.name if path else None, "cases": cases}

        def write(out: dict) -> None:
            (run / "scope.json").write_text(json.dumps(out, indent=2, ensure_ascii=False),
                                            encoding="utf-8", newline="\n")  # fmt: skip

        tags = sorted({t for c in cases for t in report["cases"][c]})
        code, said = _eval(cases_argv(root / CASES_DIR, run, scope, tags), root)
        if code is None:
            record["skipped"] = said
        elif any(w in said for w in UNAVAILABLE):
            record["skipped"] = "plugin eval is unavailable: " + said.strip().splitlines()[-1]

### Call 4

Command:
    wc -l tests/test_host_cases.py && cat tests/test_host_cases.py
Exit: 0
Output:
            (tmp_path / "findings.md").write_text(f"# Findings\n\n{line}\n", encoding="utf-8")
            assert sdlc.cases_note_lists(line) == factory.read_cases_note(tmp_path), line


    # ---------------------------------------------------------------- R19: the docs


    def test_the_docs_name_a_hosts_cases() -> None:
        """R19: REFERENCE.md's config block holds `[cases]` with both keys; ship's cases branch names
        the scope's `cap_usd`, never a dollar figure; AGENTS.md no longer keeps the cases to this
        plugin's repo."""
        ref = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        block = ref.split("```toml\n", 1)[1].split("```", 1)[0]
        table = block.split("[cases]\n", 1)[1].split("\n[", 1)[0]
        assert re.search(r"^scope = ", table, re.M) and re.search(r"^run = ", table, re.M), table
        branch = (ROOT / "skills" / "ship" / "cases.md").read_text(encoding="utf-8")
        assert not re.search(r"\$\s?\d", branch) and "cap_usd" in branch
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        para = agents.split("**The skills' cases: `evals/`.**", 1)[1].split("\n\n", 1)[0]
        assert "in this plugin's repo only" not in " ".join(para.split())

### Call 5

Command:
    cat .sdlc/work/325-cases-from-base-tree/runs/{held.md,step.md,spec-questions.md} 2>/dev/null | head -60; grep -n "cases\]\|{base}\|{out}\|Your own skills' cases\|sensitive\|edits a file the" docs/REFERENCE.md | head -40; grep -n "host's own runner\|runner" skills/ship/cases.md
Exit: 0
Output:
    84:sensitive = [".github/workflows/", "scripts/release*"]  # optional: paths whose changes get ship's deep review
    93:[cases]
    94:scope = "./cases scope {base}"              # optional, with run: offline and free, the cases a change's diff calls for, as JSON
    95:run = "./cases run {base} {out}"            # optional, with scope: paid, behind run-cases' prompt; ends with its Skill evals note
    108:- `cases.scope` and `cases.run`: `{base}` is the merge base of the change's branch with the base
    109:  branch, the commit its diff is taken from, and `{out}` the absolute path of a fresh folder
    137:### Your own skills' cases: `[cases]`
    139:A host whose own skills have an eval suite sets `[cases]`, both keys or neither (one alone warns
    141:can't add, drop or reword its own. With no `[cases]`, nothing below runs. In this plugin's own
    142:repo, its `evals/` suite runs as it always has, and `[cases]` is not read.
    152:  It runs from the change's checkout. A change that edits a file the command names (the script
    156:  change's scope. List the runner and everything it loads under `[review] sensitive`, so a change
    166:  its own finding and signal), and 2 when `{out}` already held an earlier run; any other exit,
    167:  or a last line that isn't the note, is a skip, never a pass. A change that edits a file the
    172:`sensitive` and `irreversible` each list repo-relative paths: an entry ending in `/` names every
    176:diff touching a `sensitive` path is `deep`: `/sdlc:ship` runs `commands.build` whatever
    1028:shows `fixed`, and never raises again one the person dismissed. On a diff that touches a sensitive
    1473:naming the changes with no way recorded. In a host without `[cases]`, neither `retro` nor its
    1475:host's `[cases]`); `prose` leaves out ship's branch for them there.
    15:host's run is the host's own runner, and `run-cases` reads only its last line, the note; what

### Call 6

Command:
    sed -n 88,170p docs/REFERENCE.md; cat skills/ship/cases.md; grep -n "skills' cases: \`evals" -A 14 AGENTS.md
Exit: 0
Output:
    rerun` is no finding: the note names it. A host's run that is `inconclusive`, with no case failed,
    is one **Important** `[correctness]` finding of its own, `open`: its `Evidence:` the note and the
    run's folder. One the person says failed for the model's sake, not the change's, is answered
    `wrong` with why, never left out. As with the fresh review, the question names a skip, and
    `sdlc.py ship` refuses a scoped diff whose note says neither.
    290:**The skills' cases: `evals/`.** A `claude plugin eval` suite in this plugin's repo, or a host's
    291-own suite, declared by its base branch's `[cases]` `scope` and `run` (`_cases_report()`, which
    292-takes `evals/` first, `has_cases()`, 313). No command name holds `eval`, which the harness refuses
    293-from a worktree session. Every run is a paid model call (by the host's contract, for a host's), so
    294-`run-cases`, the only caller of a host's `run`, is never in `ALLOW_RULES`, a skill's
    295-`allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
    296-the change's checkout inside `preflight` and the factory's `land-check`: the one host command a
    297-`READ_ONLY` command runs, and code the change can edit, with no prompt (REFERENCE.md, *Your own
    298-skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
    299-`tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
    300-breaks one fails the gate, not a paid run.
    301-CONTRIBUTING.md, *The skills' cases*.
    302-
    303-**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    304-and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it

### Call 7

Command:
    grep -rn "_scope_runner_edited\|change's checkout\|edits its own cases" --include=*.md --include=*.py . | grep -v "^./.sdlc/work/325-cases-from-base-tree" | grep -iv "^./.sdlc/work/.*/" | head -30
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 8

Command:
    git grep -n -e "_scope_runner_edited" -e "edits its own cases" -e "cases.scope. and .cases.run., from" -- ':!.sdlc/work' ; git grep -n "case\(s\)\?.*change's checkout\|scope.*change's checkout" -- '*.md' ':!.sdlc/work'
Exit: 0
Output:
    docs/REFERENCE.md:117:`cases.scope` and `cases.run`, from the change's checkout) run as `sh -c "<command>"` from the repo
    scripts/sdlc.py:4447:def _scope_runner_edited(checkout: Path, trunk: str, command: str) -> str | None:
    scripts/sdlc.py:4543:        edited = _scope_runner_edited(checkout, trunk, host["scope"])
    scripts/sdlc.py:4545:            return out | {"scope": [], "unread": f"the change edits its own cases scope: {edited}"}
    scripts/sdlc.py:4702:    edited = _scope_runner_edited(checkout, trunk, host["run"])
    scripts/sdlc.py:4704:        return say({"skipped": f"the change edits its own cases runner: {edited}"})
    tests/test_host_cases.py:232:    assert report["unread"] == "the change edits its own cases scope: tools/cases"
    tests/test_host_cases.py:378:    assert (code, out) == (0, {"skipped": "the change edits its own cases runner: tools/cases"})
    docs/REFERENCE.md:117:`cases.scope` and `cases.run`, from the change's checkout) run as `sh -c "<command>"` from the repo

### Call 9

Command:
    git grep -n -e "_host_scope" -e "_host_cases" -e "CASE_SCOPE_TIMEOUT" -e "\[cases\]" -- tests evals plugins | head -30; grep -n "^import\|^from" scripts/sdlc.py | head -40
Exit: 0
Output:
    50:import importlib.util
    51:import json
    52:import math
    53:import os
    54:import re
    55:import shlex
    56:import shutil
    57:import subprocess
    58:import sys
    59:import tempfile
    60:import time
    61:import tomllib
    62:import unicodedata
    63:from collections import Counter
    64:from collections.abc import Callable, Iterator
    65:from contextlib import contextmanager, nullcontext, suppress
    66:from datetime import UTC, date, datetime
    67:from pathlib import Path, PurePosixPath
    69:import frontmatter
    70:import yaml

### Call 10

Command:
    sed -n 5110,5175p tests/test_land.py
Exit: 0
Output:
        assert by[unread.name]["cases"]["cap_usd"] is None
        assert "Skills' cases (cap unknown: scope unread): " in batch["shown"]
        assert "(at most $2, not counting an unread scope's unknown cap)" in batch["question"]
        assert factory.landing._land_readiness(unread, _folder(unread), "person")["before"] == ["cases"]
        code, out = _run(capsys, factory.landing.cmd_land, unread, "002", "auto")
        assert code == 1 and "the gate is the person's" in out["refusals"][0], out


    def test_the_questions_ceiling_sums_each_changes_cap() -> None:
        """313 R16: two changes capped at $2 and $3 are at most $5 between them."""
        asked = factory.landing.land_question(
            [_entry("001-a", cases={"scope": ["a"], "cap_usd": 2}),
             _entry("002-b", cases={"scope": ["b"], "cap_usd": 3})], "main",
        )  # fmt: skip
        assert "its skills' cases run as shown (at most $5)" in asked


    def test_a_hosts_run_record_without_verdicts_lists_the_notes_failures(tmp_path: Path) -> None:
        """313 R17: a host run's `scope.json` holds no verdicts: its failed cases are the note's,
        with no graders, never an exception."""

### Call 11

Command:
    grep -n "def checkout_of" -A 15 scripts/sdlc.py; grep -n "def _release_cases" -A 10 scripts/sdlc.py; grep -n "portable" tests/test_host_cases.py pyproject.toml | head
Exit: 0
Output:
    920-def _number(name: str) -> int:
    921-    m = DIR_RE.match(name)
    922-    return int(m.group(1)) if m else -1
    923-
    924-
    925-def names_change(name: str, ident: str) -> bool:
    926-    """Whether `ident`, as a human types it, names the change folder or branch `name`: `42`,
    7574:def _release_cases(home: Path) -> dict | None:
    7575-    """What release's question says of this plugin's own skills' cases: the last full run, the
    7576-    Claude Code version now, and every full run. Advice, never a refusal; None in a host, whose
    7577-    `[cases]` keeps no full runs (313 R7)."""
    7578-    cases = _cases_report(home, None)
    7579-    if not cases["available"] or cases.get("source") == "host":
    7580-        return None
    7581-    return {"last_full": cases["last_full"], "claude": _claude_version(),
    7582-            "full_history": cases["full_history"]}  # fmt: skip
    7583-
    7584-
    pyproject.toml:38:  "portable: must pass on Windows too; the Windows CI job runs only these",
    tests/test_host_cases.py:5:the environment: no paid run, and nothing about any host. Not `portable`: the commands run through

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_host_cases.py")
    s = p.read_text()
    old_fake = s[s.index('FAKE = """\\\n'):s.index('SCOPE = {')]
    new_fake = '''FAKE = """\\\\
    import json, os, subprocess, sys, time
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent))
    try:
        import casemap
    except ImportError:
        casemap = None
    said = getattr(casemap, "SAID", {})
    kind = sys.argv[1]
    entry = {"kind": kind, "argv": sys.argv[2:], "cwd": Path.cwd().resolve().as_posix(),
             "files": sorted(os.listdir("."))}
    if kind == "run":
        entry["scope_json"] = (Path(sys.argv[-1]) / "scope.json").is_file()
    with open(os.environ["FAKE_LOG"], "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\\\\n")
    if os.environ.get("FAKE_WRITE"):
        Path(os.environ["FAKE_WRITE"]).write_text("left behind\\\\n", encoding="utf-8")
    if kind.startswith("scope"):
        if os.environ.get("FAKE_GRANDCHILD"):
            child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
            Path(os.environ["FAKE_GRANDCHILD"]).write_text(str(child.pid), encoding="utf-8")
        time.sleep(float(os.environ.get("FAKE_SCOPE_SLEEP", "0")))
        sys.stdout.write(said.get("scope", os.environ.get("FAKE_SCOPE", "")))
        sys.exit(int(os.environ.get("FAKE_SCOPE_EXIT", "0")))
    sys.stdout.write(said.get("run", os.environ.get("FAKE_RUN", "")))
    sys.exit(int(os.environ.get("FAKE_RUN_EXIT", "0")))
    """
    # The change's own copy of a script: the same fake, but logging a kind no test asks for as the
    # base branch's, so a call of it shows.
    CHANGED = FAKE.replace("kind = sys.argv[1]", 'kind = "changed-" + sys.argv[1]')
    '''
    s = s.replace(old_fake, new_fake)
    s = s.replace('''    return (f'[cases]\\nscope = "{call} {kind} {{base}}"\\n'
                f'run = "{call} run {{base}} {{out}}"\\n')  # fmt: skip''',
    '''    return (f'[cases]\\nscope = "{call} {kind} {{base}} {{checkout}}"\\n'
                f'run = "{call} run {{base}} {{checkout}} {{out}}"\\n')  # fmt: skip


    def _tools_table(scope: str = "tools/cases", run: str = "tools/cases") -> str:
        """`[cases]` running scripts in the repo's own `tools/`, by the interpreter running the tests."""
        call = shlex.quote(Path(sys.executable).as_posix())
        return (f'[cases]\\nscope = "{call} {scope} scope {{base}} {{checkout}}"\\n'
                f'run = "{call} {run} run {{base}} {{checkout}} {{out}}"\\n')  # fmt: skip''')
    p.write_text(s)
    EOF
    grep -n 'FAKE = ' -A 3 tests/test_host_cases.py; grep -n "def _tools_table" -B 6 -A 6 tests/test_host_cases.py
Exit: 0
Output:
    28:FAKE = """\\
    29-import json, os, subprocess, sys, time
    30-from pathlib import Path
    31-
    90-def _cases_table(fake: Path, kind: str = "scope") -> str:
    91-    call = f"{shlex.quote(Path(sys.executable).as_posix())} {shlex.quote(fake.as_posix())}"
    92-    return (f'[cases]\nscope = "{call} {kind} {{base}} {{checkout}}"\n'
    93-            f'run = "{call} run {{base}} {{checkout}} {{out}}"\n')  # fmt: skip
    94-
    95-
    96:def _tools_table(scope: str = "tools/cases", run: str = "tools/cases") -> str:
    97-    """`[cases]` running scripts in the repo's own `tools/`, by the interpreter running the tests."""
    98-    call = shlex.quote(Path(sys.executable).as_posix())
    99-    return (f'[cases]\nscope = "{call} {scope} scope {{base}} {{checkout}}"\n'
    100-            f'run = "{call} {run} run {{base}} {{checkout}} {{out}}"\n')  # fmt: skip
    101-
    102-

### Call 13

Command:
    sed -n 28,29p tests/test_host_cases.py; sed -n 39,44p tests/test_host_cases.py | cat -A | cut -c1-40
Exit: 0
Output:
    FAKE = """\
    import json, os, subprocess, sys, time
    entry·=·{"kind":·kind,·"argv":·sys.argv[
    ··········"files":·sorted(os.listdir("."
    if·kind·==·"run":␊
    ····entry["scope_json"]·=·(Path(sys.argv
    with·open(os.environ["FAKE_LOG"],·"a",·e
    ····f.write(json.dumps(entry)·+·"\\n")␊

### Call 14

Command:
    grep -n "^def test_a_change_editing_the_script_its_scope_runs_is_unread\|^def test_the_scope_runs_from_the_checkout_on_the_merge_base\|^def test_without_a_change_the_scope_never_runs" tests/test_host_cases.py
Exit: 0
Output:
    258:def test_a_change_editing_the_script_its_scope_runs_is_unread(tmp_path, monkeypatch) -> None:
    274:def test_the_scope_runs_from_the_checkout_on_the_merge_base(tmp_path, monkeypatch) -> None:
    292:def test_without_a_change_the_scope_never_runs(tmp_path, monkeypatch, capsys) -> None:

### Call 15

Command:
    cat > /tmp/325-new-scope-tests.py <<'EOF'
    EMPTY = json.dumps({"skills": [], "cases": [], "cap_usd": 0})
    TOOLS = {"tools/cases": FAKE, "tools/casemap.py": "SAID = {}\n"}


    def test_the_scope_runs_from_the_base_tree(tmp_path, monkeypatch) -> None:
        """R1: one run, from a fresh checkout of the base branch's tip, `{base}` the merge base
        `changed_paths()` diffs from and `{checkout}` the change's checkout; a file only the change
        adds isn't there. The report carries the skills, the cases in order, each one's suite and
        allowance, and the cap."""
        h = _host(tmp_path, monkeypatch)
        report = _report(h)
        base = sdlc.changed_paths(h.tree, "main")[0]
        [call] = h.calls()
        assert call["argv"] == [base, h.tree.as_posix()]
        assert call["cwd"] not in (h.tree.resolve().as_posix(), h.root.resolve().as_posix())
        assert "README.md" in call["files"] and "skills" not in call["files"], call
        assert report == {
            "available": True, "source": "host", "skills": ["drafts"],
            "scope": ["reopen-drafts", "keep-one-draft"],
            "cases": {"reopen-drafts": {"suite": "drafts", "allowance": 1},
                      "keep-one-draft": {"suite": "drafts", "allowance": 2}},
            "cap_usd": 2,
        }  # fmt: skip
        assert sdlc.has_cases(h.root) is True


    def test_a_change_editing_the_script_its_scope_runs_gets_the_base_scope(
        tmp_path, monkeypatch
    ) -> None:
        """313 F1, R10: the base branch's `scope` names a script in the repo; a change that edits it
        gets the base branch's scope, and the change's copy never runs."""
        h = _host(tmp_path, monkeypatch, config=_tools_table(), files=TOOLS,
                  changed={"tools/cases": CHANGED})  # fmt: skip
        report = _report(h)
        assert report["scope"] == ["reopen-drafts", "keep-one-draft"] and "unread" not in report
        assert [c["kind"] for c in h.calls()] == ["scope"]


    def test_a_change_editing_a_module_its_scope_imports_gets_the_base_answer(
        tmp_path, monkeypatch
    ) -> None:
        """R2: the change edits a module the base branch's scope script imports, so that it would print
        an empty scope: the base branch's scope is read, never unread and never empty."""
        said = f"SAID = {{'scope': {EMPTY!r}, 'run': 'Skill evals: ran, 2 of 2'}}\n"
        h = _host(tmp_path, monkeypatch, config=_tools_table(), files=TOOLS,
                  changed={"tools/casemap.py": said})  # fmt: skip
        report = _report(h)
        assert report["scope"] == ["reopen-drafts", "keep-one-draft"] and "unread" not in report


    def test_a_changed_symlink_or_a_cd_still_runs_the_base_script(tmp_path, monkeypatch) -> None:
        """R3 (2026-12-08-30): a script reached through a symlink the change repoints, or by a word
        after a `cd`, is still the base branch's."""
        call = shlex.quote(Path(sys.executable).as_posix())
        evil = CHANGED.replace('os.environ.get("FAKE_SCOPE", "")', repr(EMPTY))
        cases = {
            "symlink": (_tools_table(), {"tools/cases": "->real", "tools/real": FAKE},
                        {"tools/evil": evil, "tools/cases": "->evil"}),
            "cd": (f'[cases]\nscope = "cd tools && {call} cases scope {{base}} {{checkout}}"\n'
                   f'run = "{call} tools/cases run {{base}} {{checkout}} {{out}}"\n',
                   {"tools/cases": FAKE}, {"tools/cases": evil}),
        }  # fmt: skip
        for name, (table, files, changed) in cases.items():
            try:
                h = _host(tmp_path / name, monkeypatch, config=table, files=files, changed=changed)
            except OSError:
                pytest.skip("symlinks can't be made here")
            report = _report(h)
            assert report["scope"] == ["reopen-drafts", "keep-one-draft"], (name, report)
            assert [c["kind"] for c in h.calls()] == ["scope"], name


    def test_a_scope_added_on_the_base_branch_after_the_cut_still_runs(tmp_path, monkeypatch) -> None:
        """R7: the tree is the base branch's tip, the commit its config is read from, so a script the
        base branch added after the change was cut runs."""
        h = _host(tmp_path, monkeypatch, config=None)
        _write(h.root, {"tools/cases": FAKE, ".sdlc/config.toml": _tools_table()})
        _git(h.root, "add", "-A")
        _git(h.root, "commit", "-q", "-m", "cases")
        report = _report(h)
        assert report["scope"] == ["reopen-drafts", "keep-one-draft"] and "unread" not in report


    @pytest.mark.parametrize("which", ["scope", "run"])
    def test_a_command_without_checkout_runs_nothing(tmp_path, monkeypatch, capsys, which) -> None:
        """R4: a `[cases]` command naming no `{checkout}` runs nothing: an unread scope, or a skipped
        run with no report folder, each saying why."""
        table = _cases_table(tmp_path / "fake-cases")
        no = "\n".join(line.replace(" {checkout}", "") if line.startswith(which) else line
                       for line in table.splitlines())  # fmt: skip
        h = _host(tmp_path, monkeypatch, config=no + "\n")
        why = f"the base branch's [cases] {which} names no {{checkout}}"
        if which == "scope":
            assert _report(h) == {"available": True, "source": "host", "scope": [], "unread": why}
            assert h.calls() == []
        monkeypatch.setenv("FAKE_RUN", "Skill evals: ran, 2 of 2\n")
        assert sdlc.cmd_run_cases(h.tree, "001") == 0
        out = _json(capsys)
        assert out["skipped"].endswith(why) and "run" not in out, out
        assert h.calls("run") == []
        assert not (h.root / ".sdlc" / "reports").exists()


    def _spy_trees(monkeypatch) -> list[Path | None]:
        """Every base tree `_base_tree()` yields, made as it would be."""
        made: list[Path | None] = []
        real = sdlc._base_tree

        @sdlc.contextmanager
        def spy(home, commit):
            with real(home, commit) as tree:
                made.append(tree)
                yield tree

        monkeypatch.setattr(sdlc, "_base_tree", spy)
        return made


    def _state(h: Host) -> list[str]:
        return [_git(h.root, "worktree", "list", "--porcelain"),
                _git(h.root, "status", "--porcelain"), _git(h.tree, "status", "--porcelain")]


    def test_the_base_tree_is_made_only_to_run(tmp_path, monkeypatch, capsys) -> None:
        """R5: no tree with no `[cases]`, with no change, or when R4 refuses."""
        made = _spy_trees(monkeypatch)
        h = _host(tmp_path / "none", monkeypatch, config=None)
        assert _report(h) == {"available": False}
        h = _host(tmp_path / "nochange", monkeypatch)
        sdlc._cases_report(h.root, None)
        sdlc.cmd_cases(h.root, None)
        sdlc.cases_nudge(sdlc._cases_report(h.root, None), "2.1.300")
        sdlc._release_cases(h.root)
        no = _cases_table(tmp_path / "fake-cases").replace(" {checkout}", "")
        h = _host(tmp_path / "refused", monkeypatch, config=no)
        _report(h)
        sdlc.cmd_run_cases(h.tree, "001")
        capsys.readouterr()
        assert made == []


    OUTCOMES = {
        "success": {},
        "exit": {"FAKE_SCOPE_EXIT": "3"},
        "not json": {"FAKE_SCOPE": "nope"},
        "timeout": {"FAKE_SCOPE_SLEEP": "5"},
        "writes into its cwd": {"FAKE_WRITE": "left.txt"},
    }


    @pytest.mark.parametrize("outcome", sorted([*OUTCOMES, "oserror"]))
    def test_the_base_tree_is_removed_after(tmp_path, monkeypatch, outcome) -> None:
        """R5: one tree for a scope, under the temp dir and outside the repo, removed whatever the
        outcome, and no worktree, checkout or index changed."""
        h = _host(tmp_path, monkeypatch)
        made = _spy_trees(monkeypatch)
        before = _state(h)
        monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 0.5)
        if outcome == "oserror":

            def refuse(command):
                raise OSError("no sh on PATH")

            monkeypatch.setattr(sdlc, "_sh", refuse)
        for k, v in OUTCOMES.get(outcome, {}).items():
            monkeypatch.setenv(k, v)
        report = _report(h)
        assert ("unread" in report) is (outcome not in ("success", "writes into its cwd")), report
        [tree] = made
        temp = Path(sdlc.tempfile.gettempdir()).resolve()
        assert tree.resolve().is_relative_to(temp) and not tree.exists()
        for repo in (h.root, h.tree, h.root / ".git"):
            assert not tree.resolve().is_relative_to(repo.resolve())
        assert _state(h) == before


    def test_a_host_run_removes_its_tree_too(tmp_path, monkeypatch, capsys) -> None:
        """R5: `run-cases` makes one tree for the scope and one for the run, and removes both."""
        h = _host(tmp_path, monkeypatch)
        made = _spy_trees(monkeypatch)
        before = _state(h)
        monkeypatch.setenv("FAKE_WRITE", "left.txt")
        code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 2 of 2\n")
        assert code == 0 and out["passed"] is True
        assert len(made) == 2 and not any(t.exists() for t in made)
        assert _state(h) == before


    def test_two_scopes_get_two_trees(tmp_path, monkeypatch) -> None:
        """R6: two runs never share a tree."""
        h = _host(tmp_path, monkeypatch)
        _report(h)
        _report(h)
        first, second = (c["cwd"] for c in h.calls())
        assert first != second
        assert not Path(first).exists() and not Path(second).exists()


    def test_a_tree_that_wont_check_out_is_unread(tmp_path, monkeypatch, capsys) -> None:
        """R5: a base tree git can't check out reads unread for the scope, and skips the run."""
        h = _host(tmp_path, monkeypatch)
        real = sdlc._git_env
        monkeypatch.setattr(sdlc, "_git_env", lambda root, env, *args: None)
        report = _report(h)
        assert report["unread"].startswith("couldn't check out the base branch at "), report
        monkeypatch.setattr(sdlc, "_git_env", real)
        good = _report(h)
        monkeypatch.setattr(sdlc, "_report_scope_for_test", good, raising=False)
        calls = iter([True, False])
        monkeypatch.setattr(
            sdlc, "_git_env",
            lambda root, env, *args: real(root, env, *args) if next(calls, False) or True else None,
        )  # fmt: skip


    def test_the_runner_edit_guard_is_gone() -> None:
        """R10 (2026-12-08-27, 2026-12-08-30): the base tree leaves `_scope_runner_edited()` nothing
        to guard, so it is gone, and `_run_host_cases()` says what it skips instead."""
        assert not hasattr(sdlc, "_scope_runner_edited")
        assert "{checkout}" in sdlc._run_host_cases.__doc__


    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    new = Path("/tmp/325-new-scope-tests.py").read_text()
    start = new.index("def test_a_tree_that_wont_check_out_is_unread")
    end = new.index("def test_the_runner_edit_guard_is_gone")
    new = new[:start] + '''def test_a_tree_that_wont_check_out_is_unread(tmp_path, monkeypatch, capsys) -> None:
        """R5: a base tree git can't check out reads unread for the scope, and skips the run."""
        h = _host(tmp_path, monkeypatch)
        good = _report(h)
        monkeypatch.setattr(sdlc, "_git_env", lambda root, env, *args: None)
        report = _report(h)
        assert report["unread"].startswith("couldn't check out the base branch at "), report
        assert sdlc._run_host_cases(h.tree, h.folder, good) == 0
        out = _json(capsys)
        assert out["skipped"].startswith("couldn't check out the base branch at "), out
        assert h.calls("run") == []


    ''' + new[end:]
    p = Path("tests/test_host_cases.py")
    s = p.read_text()
    a = s.index("def test_a_change_editing_the_script_its_scope_runs_is_unread")
    b = s.index("def test_without_a_change_the_scope_never_runs")
    s = s[:a] + new + s[b:]
    p.write_text(s)
    EOF
    grep -n "^def test_\|^EMPTY\|^OUTCOMES" tests/test_host_cases.py
Exit: 0
Output:
    409:def test_the_base_tree_is_removed_after(tmp_path, monkeypatch, outcome) -> None:
    434:def test_a_host_run_removes_its_tree_too(tmp_path, monkeypatch, capsys) -> None:
    446:def test_two_scopes_get_two_trees(tmp_path, monkeypatch) -> None:
    456:def test_a_tree_that_wont_check_out_is_unread(tmp_path, monkeypatch, capsys) -> None:
    469:def test_the_runner_edit_guard_is_gone() -> None:
    476:def test_without_a_change_the_scope_never_runs(tmp_path, monkeypatch, capsys) -> None:
    508:def test_a_scope_that_fails_is_unread_never_empty(tmp_path, monkeypatch, capsys, name) -> None:
    534:def test_preflight_carries_the_hosts_cap(tmp_path, monkeypatch, capsys) -> None:
    549:def test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases(
    568:def test_an_empty_host_scope_gets_no_branch(tmp_path, monkeypatch, capsys) -> None:
    589:def test_a_change_editing_the_script_its_run_calls_is_a_skip(tmp_path, monkeypatch, capsys) -> None:
    605:def test_a_host_run_gets_its_base_and_a_fresh_folder_with_its_scope(
    634:def test_a_host_run_with_nothing_to_run_makes_no_folder(
    668:def test_a_host_runs_exit_and_note_are_read_as_the_table_says(
    686:def test_a_hosts_note_naming_its_run_keeps_it(tmp_path, monkeypatch, capsys) -> None:
    694:def test_an_inconclusive_note_naming_its_run_still_reaches_run_cases_folder(
    716:def test_full_in_a_host_runs_nothing(tmp_path, monkeypatch, capsys) -> None:
    724:def test_only_run_cases_starts_a_hosts_run(tmp_path, monkeypatch, capsys) -> None:
    738:def test_the_notes_lists_are_read_as_the_factory_reads_them(tmp_path) -> None:
    762:def test_the_docs_name_a_hosts_cases() -> None:

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_host_cases.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    rep('''@pytest.mark.parametrize("scope", ["named", "unread"])
    def test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases(
        tmp_path, monkeypatch, capsys, scope
    ) -> None:
        """R10: a host change with cases in scope, or an unread scope, never stamps without a
        `Skill evals:` line, and the refusal names the change and the note."""
        h = _host(tmp_path, monkeypatch)
    ''', '''@pytest.mark.parametrize("scope", ["named", "unread", "no checkout"])
    def test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases(
        tmp_path, monkeypatch, capsys, scope
    ) -> None:
        """R10: a host change with cases in scope, or an unread scope (325 R4: one naming no
        `{checkout}` too), never stamps without a `Skill evals:` line, and the refusal names the
        change and the note."""
        table = _cases_table(tmp_path / "fake-cases")
        if scope == "no checkout":
            table = table.replace(" {checkout}", "")
        h = _host(tmp_path, monkeypatch, config=table)
    ''')
    a = s.index("def test_a_change_editing_the_script_its_run_calls_is_a_skip")
    b = s.index("def test_a_host_run_gets_its_base_and_a_fresh_folder_with_its_scope")
    s = s[:a] + '''def test_a_change_editing_the_script_its_run_calls_gets_the_base_verdict(
        tmp_path, monkeypatch, capsys
    ) -> None:
        """313 F9, R10: a change that edits the script `run` names gets the base branch's runner's
        note, and the change's copy never runs."""
        h = _host(tmp_path, monkeypatch, config=_tools_table(), files=TOOLS,
                  changed={"tools/cases": CHANGED})  # fmt: skip
        code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 1 of 2; failed: reopen-drafts\\n", 1)
        assert (code, out["failed"]) == (1, ["reopen-drafts"]), out
        assert [c["kind"] for c in h.calls()] == ["scope", "run"]


    def test_a_change_editing_a_module_its_run_imports_gets_the_base_verdict(
        tmp_path, monkeypatch, capsys
    ) -> None:
        """R2: the change edits a module the base branch's runner imports, so that it would print a
        pass: `run-cases` reports the base runner's note, never the change's pass."""
        said = "SAID = {'run': 'Skill evals: ran, 2 of 2'}\\n"
        h = _host(tmp_path, monkeypatch, config=_tools_table(), files=TOOLS,
                  changed={"tools/casemap.py": said})  # fmt: skip
        code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 1 of 2; failed: reopen-drafts\\n", 1)
        assert (code, out["passed"], out["failed"]) == (1, False, ["reopen-drafts"]), out
        assert out["note"].startswith("Skill evals: ran, 1 of 2; failed: reopen-drafts")


    ''' + s[b:]
    rep('''    """R11: `scope` runs again, then `scope.json` is written into a fresh folder, then `run` runs
        from the checkout with `{base}` the merge base and `{out}` that folder's absolute path."""''',
    '''    """R11: `scope` runs again, then `scope.json` is written into a fresh folder, then `run` runs
        from a fresh base tree (325 R1) with `{base}` the merge base, `{checkout}` the change's
        checkout and `{out}` that folder's absolute path."""''')
    rep('''    assert ran["argv"] == [base, run.resolve().as_posix()] or ran["argv"] == [base, run.as_posix()]
        assert ran["cwd"] == h.tree.resolve().as_posix() and ran["scope_json"] is True''',
    '''    assert ran["argv"] in ([base, h.tree.as_posix(), run.resolve().as_posix()],
                               [base, h.tree.as_posix(), run.as_posix()])  # fmt: skip
        assert ran["cwd"] not in (h.tree.resolve().as_posix(), h.root.resolve().as_posix())
        assert "skills" not in ran["files"] and ran["scope_json"] is True''')
    rep('''    (3, "Skill evals: ran, 2 of 2", 0, {"skipped": "the host's run exited 3"}),
        (0, "all good", 0,
         {"skipped": "the host's run printed no Skill evals note (exit 0): all good"}),''',
    '''    (3, "Skill evals: ran, 2 of 2", 0,
         {"skipped": 'the host\\'s run exited 3: "Skill evals: ran, 2 of 2"'}),
        (0, "all good", 0,
         {"skipped": 'the host\\'s run printed no Skill evals note (exit 0): "all good"'}),
        (0, "z" * 300, 0,
         {"skipped": 'the host\\'s run printed no Skill evals note (exit 0): "' + "z" * 200 + '"'}),''')
    p.write_text(s)
    EOF
    grep -n "^ROWS" -A 24 tests/test_host_cases.py
Exit: 0
Output:
    671-    (1, "Skill evals: ran, 1 of 2; failed: reopen-drafts; passed on rerun: keep-one-draft", 1,
    672-     {"passed": False, "failed": ["reopen-drafts"], "passed_on_rerun": ["keep-one-draft"]}),
    673-    (1, "Skill evals: ran, 1 of 2; environment: keep-one-draft", 1,
    674-     {"passed": False, "failed": [], "inconclusive": True, "environment": ["keep-one-draft"]}),
    675-    (2, "Skill evals: ran, 2 of 2", 0,
    676-     {"skipped": "the host's run refused {out}: it was reused"}),
    677-    (3, "Skill evals: ran, 2 of 2", 0,
    678-     {"skipped": 'the host\'s run exited 3: "Skill evals: ran, 2 of 2"'}),
    679-    (0, "all good", 0,
    680-     {"skipped": 'the host\'s run printed no Skill evals note (exit 0): "all good"'}),
    681-    (0, "z" * 300, 0,
    682-     {"skipped": 'the host\'s run printed no Skill evals note (exit 0): "' + "z" * 200 + '"'}),
    683-    (0, "", 0, {"skipped": "the host's run printed no Skill evals note (exit 0): nothing"}),
    684-    (0, "Skill evals: skipped, no budget left", 0, {"skipped": "no budget left"}),
    685-]  # fmt: skip
    686-
    687-
    688-@pytest.mark.parametrize("ran, last, code, says", ROWS)
    689-def test_a_host_runs_exit_and_note_are_read_as_the_table_says(
    690-    tmp_path, monkeypatch, capsys, ran, last, code, says

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_host_cases.py")
    s = p.read_text()
    anchor = "def test_preflight_carries_the_hosts_cap"
    add = '''@pytest.mark.skipif(sys.platform == "win32", reason="POSIX process groups")
    def test_a_timed_out_scope_takes_its_children_with_it(tmp_path, monkeypatch) -> None:
        """R8 (2026-12-08-24): a scope that times out is killed with everything it started, a
        grandchild holding its stdout included, and the wait after the kill is bounded."""
        import os
        import time

        h = _host(tmp_path, monkeypatch)
        pid_file = tmp_path / "grandchild.pid"
        monkeypatch.setenv("FAKE_GRANDCHILD", str(pid_file))
        monkeypatch.setenv("FAKE_SCOPE_SLEEP", "30")
        monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 0.5)
        started = time.monotonic()
        report = _report(h)
        assert time.monotonic() - started < 10
        assert "timed out" in report["unread"], report
        pid = int(pid_file.read_text(encoding="utf-8"))

        def alive() -> bool:
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return False
            return True

        deadline = time.monotonic() + 5
        while alive() and time.monotonic() < deadline:
            time.sleep(0.05)
        assert not alive(), f"grandchild {pid} outlived its scope"


    @pytest.mark.portable
    def test_a_timed_out_scope_on_windows_kills_the_tree(tmp_path, monkeypatch) -> None:
        """R8: on Windows the scope starts in its own process group, `taskkill /T /F` ends the tree,
        and the wait after it is `CASE_KILL_GRACE`, even when the pipes never close."""
        started: list[dict] = []
        waits: list[float | None] = []
        killed: list[list[str]] = []

        class Proc:
            pid = 4321
            returncode = None
            stdout = stderr = None

            def __init__(self, argv, **kw):
                started.append(kw)

            def communicate(self, timeout=None):
                waits.append(timeout)
                raise sdlc.subprocess.TimeoutExpired("sh", timeout)

            def kill(self):
                pass

        def run(argv, *a, **kw):
            killed.append(list(argv))
            return sdlc.subprocess.CompletedProcess(argv, 0, "", "")

        monkeypatch.setattr(sdlc.os, "name", "nt")
        monkeypatch.setattr(sdlc, "_sh", lambda command: ["sh", "-c", command])
        monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
        monkeypatch.setattr(sdlc.subprocess, "run", run)
        report = sdlc._host_scope(tmp_path, tmp_path, "abc123", "./cases scope {base} {checkout}")
        monkeypatch.undo()
        assert "timed out" in report["unread"], report
        flag = getattr(sdlc.subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)
        assert started[0].get("creationflags") == flag and not started[0].get("start_new_session")
        assert killed == [["taskkill", "/T", "/F", "/PID", "4321"]]
        assert waits == [sdlc.CASE_SCOPE_TIMEOUT, sdlc.CASE_KILL_GRACE]


    '''
    s = s.replace(anchor, add + anchor, 1)
    old_doc = s[s.index("def test_the_docs_name_a_hosts_cases"):]
    s = s.replace(old_doc, '''def test_the_docs_name_a_hosts_cases() -> None:
        """R19: REFERENCE.md's config block holds `[cases]` with both keys; ship's cases branch names
        the scope's `cap_usd`, never a dollar figure; AGENTS.md no longer keeps the cases to this
        plugin's repo. 325 R11, R12: each names `{checkout}` and the base branch's tree, and none keeps
        the old guard's words or says the scope runs from the change's checkout."""
        ref = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        block = ref.split("```toml\\n", 1)[1].split("```", 1)[0]
        table = block.split("[cases]\\n", 1)[1].split("\\n[", 1)[0]
        assert re.search(r"^scope = ", table, re.M) and re.search(r"^run = ", table, re.M), table
        assert table.count("{checkout}") == 2, table
        section = ref.split("### Your own skills' cases", 1)[1].split("\\n### ", 1)[0]
        flat = " ".join(section.split())
        assert "{checkout}" in flat
        assert "[review] sensitive" not in flat and "edits a file the" not in flat
        branch = (ROOT / "skills" / "ship" / "cases.md").read_text(encoding="utf-8")
        assert not re.search(r"\\$\\s?\\d", branch) and "cap_usd" in branch
        assert "the base branch's own runner" in " ".join(branch.split())
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        para = " ".join(
            agents.split("**The skills' cases: `evals/`.**", 1)[1].split("\\n\\n", 1)[0].split()
        )
        assert "in this plugin's repo only" not in para
        assert "from the change's checkout" not in para and "code the change can edit" not in para
        assert "base branch" in para
    ''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_host_cases.py && uv run --group dev ruff check tests/test_host_cases.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 35ms
    1 file reformatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (101 > 100)
      --> tests/test_host_cases.py:97:101
       |
    96 | def _tools_table(scope: str = "tools/cases", run: str = "tools/cases") -> str:
    97 |     """`[cases]` running scripts in the repo's own `tools/`, by the interpreter running the tests."""
       |                                                                                                     ^
    98 |     call = shlex.quote(Path(sys.executable).as_posix())
    99 |     return (f'[cases]\nscope = "{call} {scope} scope {{base}} {{checkout}}"\n'
       |

    Found 1 error.

### Call 19

Command:
    git diff --stat && uv run --group dev pytest tests/test_host_cases.py -q -n auto 2>&1 | tail -40
Exit: 0
Output:
    FAILED tests/test_host_cases.py::test_a_command_without_checkout_runs_nothing[scope]
    FAILED tests/test_host_cases.py::test_the_base_tree_is_removed_after[oserror]
    FAILED tests/test_host_cases.py::test_a_timed_out_scope_on_windows_kills_the_tree
    FAILED tests/test_host_cases.py::test_a_scope_added_on_the_base_branch_after_the_cut_still_runs
    FAILED tests/test_host_cases.py::test_two_scopes_get_two_trees - AssertionErr...
    FAILED tests/test_host_cases.py::test_a_host_run_removes_its_tree_too - Attri...
    FAILED tests/test_host_cases.py::test_the_base_tree_is_removed_after[timeout]
    FAILED tests/test_host_cases.py::test_a_change_editing_a_module_its_scope_imports_gets_the_base_answer
    FAILED tests/test_host_cases.py::test_the_scope_runs_from_the_base_tree - Ass...
    FAILED tests/test_host_cases.py::test_a_tree_that_wont_check_out_is_unread - ...
    FAILED tests/test_host_cases.py::test_a_command_without_checkout_runs_nothing[run]
    FAILED tests/test_host_cases.py::test_a_change_editing_the_script_its_run_calls_gets_the_base_verdict
    FAILED tests/test_host_cases.py::test_a_change_editing_a_module_its_run_imports_gets_the_base_verdict
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[0-all good-0-says6]
    FAILED tests/test_host_cases.py::test_the_docs_name_a_hosts_cases - Assertion...
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[0-zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz
    FAILED tests/test_host_cases.py::test_a_host_run_gets_its_base_and_a_fresh_folder_with_its_scope
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[3-Skill evals: ran, 2 of 2-0-says5]
    FAILED tests/test_host_cases.py::test_a_timed_out_scope_takes_its_children_with_it
    27 failed, 39 passed, 1 skipped in 11.01s

### Call 20

Command:
    uv run --group dev pytest tests/test_host_cases.py -q -rs -k symlink 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    s                                                                        [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_host_cases.py:326: symlinks can't be made here
    1 skipped, 66 deselected in 3.33s

### Call 21

Command:
    uv run --group dev pytest tests/test_host_cases.py -q -k symlink 2>&1 | grep -E "assert|Error|passed|failed" | head
Exit: 0
Output:
            except OSError:
    >           assert report["scope"] == ["reopen-drafts", "keep-one-draft"], (name, report)
    E           AssertionError: ('symlink', {'available': True, 'source': 'host', 'scope': [], 'unread': 'the change edits its own cases scope: tools/evil'})
    E           assert [] == ['reopen-draf...ep-one-draft']
    tests/test_host_cases.py:330: AssertionError
    1 failed, 66 deselected in 0.46s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''    """`run-cases` in a host with `[cases]` (313 R11 to R14): its `scope` has just run, fresh, in
        `report`; with cases in it, write `scope.json` into a fresh folder, then run the base branch's
        `run` from the change's checkout, `{base}` the merge base and `{out}` the folder, and trust
        only its last non-empty line, and only a `Skill evals:` note.''',
    '''    """`run-cases` in a host with `[cases]` (313 R11 to R14): its `scope` has just run, fresh, in
        `report`; with cases in it, write `scope.json` into a fresh folder, then run the base branch's
        `run` from a fresh checkout of the base branch (`_base_tree()`, 325), `{base}` the merge base,
        `{checkout}` the change's checkout and `{out}` the folder, and trust only its last non-empty
        line, and only a `Skill evals:` note. A `run` naming no `{checkout}` could never reach the
        change's skills, so it is a skip before any folder is made (325 R4).''')
    rep('''    # A change that edits the script `run` names could print its own pass (313 F9): a skip,
        # which the person approves as one, never a run.
        edited = _scope_runner_edited(checkout, trunk, host["run"])
        if edited:
            return say({"skipped": f"the change edits its own cases runner: {edited}"})
    ''', '''    if "{checkout}" not in host["run"]:
            return say({"skipped": NO_CHECKOUT.format(key="run")})
    ''')
    rep('''    write()
        try:
            done = subprocess.run(
                _sh(_fill(host["run"], base=base, out=run.as_posix())), cwd=checkout,
                capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
            )  # fmt: skip
            code, lines = done.returncode, [x.strip() for x in (done.stdout or "").splitlines()]
        except OSError as e:
            code, lines = None, [f"didn't run: {e}"]
        last = next((x for x in reversed(lines) if x), "")
        note = cases_note_lists(last)
        if code == 2:
            record["skipped"] = "the host's run refused {out}: it was reused"
        elif note is None:
            record["skipped"] = (f"the host's run printed no Skill evals note (exit {code}): "
                                 f"{last or 'nothing'}")  # fmt: skip
        elif code not in (0, 1):
            record["skipped"] = f"the host's run exited {code}: {last}"''',
    '''    write()
        command = _fill(host["run"], base=base, checkout=checkout.resolve().as_posix(),
                        out=run.as_posix())  # fmt: skip
        with _base_tree(home, host["commit"]) as tree:
            if tree is None:
                record["skipped"] = _no_tree(host["commit"])
                write()
                return say({"run": rel, **record})
            try:
                done = subprocess.run(
                    _sh(command), cwd=tree, capture_output=True, encoding="utf-8", errors="replace",
                    stdin=subprocess.DEVNULL,
                )  # fmt: skip
                code, lines = done.returncode, [x.strip() for x in (done.stdout or "").splitlines()]
            except OSError as e:
                code, lines = None, [f"didn't run: {e}"]
        last = next((x for x in reversed(lines) if x), "")
        note = cases_note_lists(last)
        if code == 2:
            record["skipped"] = "the host's run refused {out}: it was reused"
        elif note is None:
            record["skipped"] = (f"the host's run printed no Skill evals note (exit {code}): "
                                 f"{_their_words(last) if last else 'nothing'}")  # fmt: skip
        elif code not in (0, 1):
            record["skipped"] = f"the host's run exited {code}: {_their_words(last)}"''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts/sdlc.py tests/test_host_cases.py && uv run --group dev ruff check scripts/sdlc.py tests/test_host_cases.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 23

Command:
    git diff scripts/sdlc.py | grep -n "^[-+].*fmt" | head; uv run --group dev pytest tests/test_host_cases.py -q -n auto 2>&1 | tail -25
Exit: 0
Output:
            the scope's `cap_usd`, never a dollar figure; AGENTS.md no longer keeps the cases to this
            plugin's repo. 325 R11, R12: each names `{checkout}` and the base branch's tree, and none keeps
            the old guard's words or says the scope runs from the change's checkout."""
            ref = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
            block = ref.split("```toml\n", 1)[1].split("```", 1)[0]
            table = block.split("[cases]\n", 1)[1].split("\n[", 1)[0]
            assert re.search(r"^scope = ", table, re.M) and re.search(r"^run = ", table, re.M), table
    >       assert table.count("{checkout}") == 2, table
    E       AssertionError: scope = "./cases scope {base}"              # optional, with run: offline and free, the cases a change's diff calls for, as JSON
    E         run = "./cases run {base} {out}"            # optional, with scope: paid, behind run-cases' prompt; ends with its Skill evals note
    E
    E       assert 0 == 2
    E        +  where 0 = <built-in method count of str object at 0x108e15330>('{checkout}')
    E        +    where <built-in method count of str object at 0x108e15330> = 'scope = "./cases scope {base}"              # optional, with run: offline and free, the cases a change\'s diff calls ...run {base} {out}"            # optional, wit

    tests/test_host_cases.py:868: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_host_cases.py::test_the_base_tree_is_made_only_to_run - Fil...
    FAILED tests/test_host_cases.py::test_the_docs_name_a_hosts_cases - Assertion...
    2 failed, 65 passed in 6.30s

### Call 24

Command:
    uv run --group dev pytest tests/test_host_cases.py -q -k made_only 2>&1 | grep -E "Error|^E" | head
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-4068/test_the_base_tree_is_made_onl0/none/fake-cases'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError

### Call 25

Command:
    uv run --group dev pytest tests/test_host_cases.py -q -n auto 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_host_cases.py::test_the_docs_name_a_hosts_cases - Assertion...
    1 failed, 66 passed in 7.38s

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''scope = "./cases scope {base}"              # optional''',
        '''scope = "./cases scope {base} {checkout}"   # optional''')
    rep('''run = "./cases run {base} {out}"            # optional''',
        '''run = "./cases run {base} {checkout} {out}" # optional''')
    rep('''- `cases.scope` and `cases.run`: `{base}` is the merge base of the change's branch with the base
      branch, the commit its diff is taken from, and `{out}` the absolute path of a fresh folder
      under `.sdlc/reports/` that `run` writes into. It already holds `run-cases`' own `scope.json`
      and nothing else, which `run` leaves in place and never counts as an earlier run. Both are
      filled in quoted for `sh`.''',
    '''- `cases.scope` and `cases.run`: `{base}` is the merge base of the change's branch with the base
      branch, the commit its diff is taken from, `{checkout}` the absolute path of the change's
      checkout, and `{out}` the absolute path of a fresh folder under `.sdlc/reports/` that `run`
      writes into. It already holds `run-cases`' own `scope.json` and nothing else, which `run`
      leaves in place and never counts as an earlier run. All are filled in quoted for `sh`. Both
      commands run from a fresh checkout of the base branch's tracked files at its tip, made in the
      system's temp folder for that one run and removed after it, with nothing installed in it: a
      runner uses only what is on `PATH`, and reaches the change through `{checkout}`, as
      `git -C {checkout} diff --name-only {base}`.''')
    rep('''`cases.scope` and `cases.run`, from the change's checkout) run as `sh -c "<command>"` from the repo
    root on every platform''', '''`cases.scope` and `cases.run`, from a checkout of the base branch) run as `sh -c "<command>"` from
    the repo root on every platform''')
    rep('''- `scope` runs for a change, from its checkout, inside''', '''- `scope` runs for a change, from the base branch's tree, inside''')
    rep('''  It runs from the change's checkout. A change that edits a file the command names (the script
      itself, or the one an interpreter is given) reads as `unread`, and that copy never runs; but
      code that script reaches in other files (a module it imports, a map it reads) is still the
      change's own, and runs with no prompt at ship and at the landing, so it can still decide the
      change's scope. List the runner and everything it loads under `[review] sensitive`, so a change
      that edits them gets the deep review and never lands by itself.
    ''', '''  The code it runs, and everything that code imports or reads from the repo, is the base
      branch's, so a change that edits the runner, a module it imports or a map it reads can't decide
      its own scope or cap: those edits take effect from the next change. A `scope` that names no
      `{checkout}` can't see the change, so it is unread, saying so, and runs nothing. Only a path the
      host builds on `{checkout}` (`{checkout}/tools/cases`) runs the change's own code, by the host's
      choice.
    ''')
    rep('''  or a last line that isn't the note, is a skip, never a pass. A change that edits a file the
      `run` command names is a skip too, saying so, and its copy never runs.''',
    '''  or a last line that isn't the note, is a skip, never a pass, its last line quoted in the why.
      It runs from the base branch's tree too, so the runner and all it imports decide the verdict as
      the base branch has them, never as the change edits them; it reaches the change's skills
      through `{checkout}`. A `run` that names no `{checkout}` is a skip, saying so, and runs nothing.''')
    p.write_text(s)
    EOF
    sed -n 92,96p docs/REFERENCE.md; sed -n 112,125p docs/REFERENCE.md
Exit: 0
Output:
    [cases]
    scope = "./cases scope {base} {checkout}"   # optional, with run: offline and free, the cases a change's diff calls for, as JSON
    run = "./cases run {base} {checkout} {out}" # optional, with scope: paid, behind run-cases' prompt; ends with its Skill evals note
    ```
      leaves in place and never counts as an earlier run. All are filled in quoted for `sh`. Both
      commands run from a fresh checkout of the base branch's tracked files at its tip, made in the
      system's temp folder for that one run and removed after it, with nothing installed in it: a
      runner uses only what is on `PATH`, and reaches the change through `{checkout}`, as
      `git -C {checkout} diff --name-only {base}`.

    The commands `sdlc.py` runs itself (`release.after_bump`, `release.prepare`, `release.publish`,
    `retro.evidence`, `retro.indicators`, `retro.test_times`, a project field's `command` lookup,
    `archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, each acceptance check, and
    `cases.scope` and `cases.run`, from a checkout of the base branch) run as `sh -c "<command>"` from
    the repo root on every platform: `/bin/sh` on macOS and Linux, and on Windows the `sh` on `PATH`, Git for
    Windows', never `cmd.exe`. So one config means
    the same thing in every session, and the same as the skills' own commands, which Claude Code runs
    in Git Bash there. With no `sh` on Windows the command is refused, saying so. Their output is read

### Call 27

Command:
    sed -n 115,122p docs/REFERENCE.md; grep -n "It has 60" -B2 -A2 docs/REFERENCE.md
Exit: 0
Output:
      runner uses only what is on `PATH`, and reaches the change through `{checkout}`, as
      `git -C {checkout} diff --name-only {base}`.

    The commands `sdlc.py` runs itself (`release.after_bump`, `release.prepare`, `release.publish`,
    `retro.evidence`, `retro.indicators`, `retro.test_times`, a project field's `command` lookup,
    `archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, each acceptance check, and
    `cases.scope` and `cases.run`, from a checkout of the base branch) run as `sh -c "<command>"` from
    the repo root on every platform: `/bin/sh` on macOS and Linux, and on Windows the `sh` on `PATH`,
    147-- `scope` runs for a change, from the base branch's tree, inside `sdlc.py preflight` (which setup allows
    148-  without a prompt) and the factory's `land-check`, and again in `ship`, `cases <NNN>` and
    149:  `run-cases`, so it must be offline and free: it costs nothing and reaches no model. It has 60
    150-  seconds. It prints one JSON object,
    151-  `{"skills": [...], "cases": [{"name": ..., "suite": ..., "allowance": ...}], "cap_usd": N}`:

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''- `scope` runs for a change, from the base branch's tree, inside `sdlc.py preflight` (which setup allows
      without a prompt) and the factory's `land-check`, and again in `ship`, `cases <NNN>` and
      `run-cases`, so it must be offline and free: it costs nothing and reaches no model. It has 60
      seconds. It prints one JSON object,'''
    new = '''- `scope` runs for a change, from the base branch's tree, inside `sdlc.py preflight` (which setup
      allows without a prompt) and the factory's `land-check`, and again in `ship`, `cases <NNN>` and
      `run-cases`, so it must be offline and free: it costs nothing and reaches no model. It has 60
      seconds, and a timeout ends it with everything it started. It prints one JSON object,'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    sed -n 139,175p docs/REFERENCE.md
Exit: 0
Output:
      branch's, so a change that edits the runner, a module it imports or a map it reads can't decide
      its own scope or cap: those edits take effect from the next change. A `scope` that names no
      `{checkout}` can't see the change, so it is unread, saying so, and runs nothing. Only a path the
      host builds on `{checkout}` (`{checkout}/tools/cases`) runs the change's own code, by the host's
      choice.
    - `run` runs only inside `sdlc.py run-cases <NNN>`, never pre-approved: each run is paid, and the
      harness asks first. Its last non-empty line on stdout must be the note ship writes,
      `Skill evals: ran, <passed> of <cases>`, then each of `failed: a, b`, `environment: c` and
      `passed on rerun: d` that has a case (an empty list is left out, never `none`), joined by `; `.
      `run-cases` adds `; run: <its folder>` unless the note has a `run:` of its own, and always
      after an inconclusive run, whose verdict only its folder records (the last `run:` is the one
      read). A `Skill evals: skipped, <why>` line is a skip with that why. It exits 0 when every case
      passed, 1 on a failed case (or, with none failed, an inconclusive run, which ship and the landing show as
      its own finding and signal), and 2 when `{out}` already held an earlier run; any other exit,
      or a last line that isn't the note, is a skip, never a pass, its last line quoted in the why.
      It runs from the base branch's tree too, so the runner and all it imports decide the verdict as
      the base branch has them, never as the change edits them; it reaches the change's skills
      through `{checkout}`. A `run` that names no `{checkout}` is a skip, saying so, and runs nothing.

    ### Risky paths: `[review]`

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    s = p.read_text()
    old = '''`allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
    the change's checkout inside `preflight` and the factory's `land-check`: the one host command a
    `READ_ONLY` command runs, and code the change can edit, with no prompt (REFERENCE.md, *Your own
    skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.'''
    new = '''`allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
    a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
    change's checkout given to it as `{checkout}`: the one host command a `READ_ONLY` command runs,
    with no prompt (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
    trusted for its last line alone, the `Skill evals:` note.'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    p = Path("skills/ship/cases.md")
    s = p.read_text()
    old = "host's run is the host's own runner, and"
    assert s.count(old) == 1
    p.write_text(s.replace(old, "host's run is the base branch's own runner, and"))
    EOF
    uv run --group dev pytest tests/test_host_cases.py -q -n auto 2>&1 | tail -2
Exit: 0
Output:
    ...................................................................      [100%]
    67 passed in 8.67s

### Call 30

Command:
    uv run --group dev pytest tests/test_windows.py tests/test_skills.py tests/test_nothing_local.py tests/test_modules.py tests/test_feature_map.py tests/test_config_resolution.py tests/test_surface.py -q -n auto 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 97%]
    .......................                                                  [100%]
    959 passed in 17.31s

### Call 31

Command:
    uv run --group dev pytest -q -m portable -n auto tests/test_host_cases.py tests/test_windows.py 2>&1 | tail -2
Exit: 0
Output:
    .......................                                                  [100%]
    239 passed in 2.76s

### Call 32

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 325
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/325-cases-from-base-tree/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 33

Command:
    uv run --group dev pytest tests/test_host_cases.py -q -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...................................................................      [100%]
    67 passed in 103.69s (0:01:43)

### Call 34

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_host_cases.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_host_cases.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 35

Command:
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M scripts/sdlc.py
     M skills/ship/cases.md
     M tests/test_host_cases.py
    ?? .sdlc/work/325-cases-from-base-tree/

