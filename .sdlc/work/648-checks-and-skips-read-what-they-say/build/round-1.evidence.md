# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 96d05398-5f57-4bde-bd39-5c086caae852
Task: build

### Call 1

Command:
    ls .sdlc/work/648-checks-and-skips-read-what-they-say/ && cat .sdlc/work/648-checks-and-skips-read-what-they-say/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Windows' `sh` (Git for Windows) takes `-e` the same way; the portable tests stay portable.

    ## Open questions

    - Is errexit a host-visible change that needs an `impact:` above `patch`? Recommended, not
      decided: `patch`, since it makes a check fail where it already should have, and say so in the
      reference doc; the approver proposes it.

    ## Approach

    Run a check as `sh -e -c <command>` (a flag `_sh()` takes, or a sibling used only by `accept`),
    test-first with a two-line `false`/`true` check, and checks that errexit must leave passing (`if
    ! grep …; then exit 1; fi`, `grep -q x f || exit 1`, `! grep -q y f`). Update the template's and
    builder.md's line on how a check runs, and the reference doc. In `skipped_reviews()`, read a reason
    whose first word (lower-cased, `.`/`(` stripped) is `none`, `n/a` or `na` as no skip, with 627's
    line as the test, and a real skip beside it.
    ?? .sdlc/work/648-checks-and-skips-read-what-they-say/
    bea70d33 File 2026-12-28-8, 2026-12-28-9, 2026-12-28-10, 2026-12-28-11, 2026-12-28-12, 2026-12-28-13, 2026-12-28-14
    566c0d79 Close 644-gate-fresh-while-code-unchanged
    3f3f6114 A round gate stays fresh while the code it passed is unchanged

### Call 2

Command:
    grep -n "def _sh\b\|def _sh(" -A25 scripts/sdlc.py | head -50; grep -n "def cmd_accept" -A80 scripts/sdlc.py | grep -n "_sh" ; grep -n "def skipped_reviews" -A40 scripts/run_records.py
Exit: 0
Output:
    1365-            return [], f"{said}: {name!r} is no reviewer, one of {', '.join(REVIEWERS)}"
    1366-        if rest.strip() and not sep:
    1367-            return [], f"{said}: no `:` between the reviewer and its reason"
    1368-        if not why:
    1369-            return [], f"{said}: no reason, which every skip owes"
    1370-        if any(name == n for n, _ in pairs):
    1371-            return [], f"{said}: names {name} twice"
    1372-        pairs.append((name, why))
    1373-    return pairs, None
    1374-
    1375-
    1376-# The panel record (569 R2), `build/round-<N>.panel.md`, which `factory.py agent --task build`
    1377-# writes beside the run's first report, vouched: a `SKIP: <reviewer>: <why>` line for each skip as
    1378-# `skipped_reviews()` read it, else `SKIP: none`, or `UNREAD: <why>` for a list that didn't read.
    1379-PANEL_RECORD_RE = re.compile(r"^round-(\d+)\.panel\.md$")
    1380-PANEL_SKIP_RE = re.compile(r"^SKIP: ([a-z]+): (.+?)\s*$")
    1381-PANEL_NONE = "SKIP: none"
    1382-PANEL_UNREAD_RE = re.compile(r"^UNREAD: (.+?)\s*$")
    1383-
    1384-

### Call 3

Command:
    sed -n 4600,4700p scripts/sdlc.py; grep -n "SKIP_WHO_RE\|SKIP_SEP_RE\|SKIP_REVIEW_RE" scripts/run_records.py | head; grep -rn "_sh(" scripts/trackers/command.py tests/*.py | grep -i "pin\|copy" | head
Exit: 0
Stages: 0 0 0
Output:
        report = {"change": path.name, "checks": results, "passed": passed, "timed_out": slow,
                  "base": sha}  # fmt: skip
        print(json.dumps({**report, "problems": found["problems"], "warnings": found["warnings"]},
                         indent=2, ensure_ascii=False))  # fmt: skip
        return 0 if passed else 1


    @command(
        "accept",
        "run a change's acceptance checks from its checkout; never pre-approved",
        arg("id", help="the 3-digit id, e.g. 025"),
        arg("--shipping", action="store_true", help=SHIPPING_HELP),
        arg(
    1339:SKIP_REVIEW_RE = re.compile(r"^\s*[-*]\s+SKIP REVIEW:\s*(.*?)\s*$", re.I)
    1340:SKIP_WHO_RE = re.compile(r"`?([A-Za-z]+)`?")
    1341:SKIP_SEP_RE = re.compile(r"\s*(?::|—|–|-(?=\s|$))\s*")
    1352:        m = SKIP_REVIEW_RE.match(line)
    1359:        who = SKIP_WHO_RE.match(body)
    1362:        sep = SKIP_SEP_RE.match(rest)
    scripts/trackers/command.py:22:    """A copy of `sdlc.py`'s `_sh()`, since a tracker never imports it, pinned to it by a test:

### Call 4

Command:
    grep -rn "_sh\b" tests/*.py | grep -v "def \|_sh_" | head -30; grep -n "def test.*accept" tests/*.py | head -40; grep -n "def test.*skip" tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_comment_health.py:211:def test_a_file_that_does_not_parse_is_skipped_not_raised(repo: Path):
    tests/test_evals.py:288:def test_a_run_that_writes_no_result_is_skipped(tmp_path: Path, monkeypatch, capsys) -> None:
    tests/test_factory_agent.py:2582:def test_the_build_task_records_its_report_s_skips_vouched(tmp_path, capsys, monkeypatch):
    tests/test_factory_agent.py:2609:def test_a_rework_s_skip_lines_write_no_panel_record(tmp_path, capsys, monkeypatch):
    tests/test_factory_depth.py:976:def test_a_first_report_s_skips_narrow_a_light_run_s_panel(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:990:def test_a_skip_of_the_floor_or_a_joining_reviewer_is_refused(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:1051:def test_a_change_that_drops_the_base_floor_can_skip_no_reviewer(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:1124:def test_a_later_report_s_skips_are_never_read(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:1153:def test_a_skipped_panel_judges_beyond_against_the_panel_before_skips(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:1176:def test_an_answered_round_narrows_from_the_skipped_panel(tmp_path, capsys, monkeypatch):
    tests/test_factory_depth.py:1199:def test_a_resolved_conflict_s_landing_runs_the_panel_before_skips(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:1213:def test_the_build_question_names_what_the_builder_may_skip(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:1230:def test_the_run_digest_holds_what_the_builder_may_skip(tmp_path) -> None:
    tests/test_factory_depth.py:1256:def test_the_first_build_prompt_names_what_may_be_skipped(tmp_path, capsys, monkeypatch):
    tests/test_findings.py:719:def test_the_question_says_a_skipped_docs_review() -> None:
    tests/test_findings.py:747:def test_a_skipped_ui_review_still_ships(change, monkeypatch) -> None:
    tests/test_folder_ignores.py:91:def test_folder_ignores_skips_negated_and_tracked(tmp_path: Path) -> None:
    tests/test_git_template.py:63:def test_the_hook_test_skips_on_windows_and_asserts_plainly() -> None:
    tests/test_groups.py:205:def test_a_rerun_skips_what_it_created_without_refusing_its_ids(tmp_path: Path, capsys) -> None:
    tests/test_indicators.py:88:def test_size_by_tier_takes_medians_and_skips_the_unsized() -> None:

### Call 5

Command:
    sed -n 1650,1740p tests/test_modules.py; sed -n 1,60p tests/test_acceptance.py; sed -n 226,260p tests/test_acceptance.py; sed -n 755,775p tests/test_checkout.py
Exit: 0
Output:
        command = "echo no network >&2; exit 3"
        if how == "times out":
            command = "echo still-going; sleep 30"
        _pushed(pr._repo(tmp_path, _with_setup(command)))
        second = _second(tmp_path)
        if how == "times out":
            monkeypatch.setattr(sdlc, "SETUP_TIMEOUT", 2)
        if how == "can't start":
            monkeypatch.setattr(sdlc, "_sh", lambda c: [str(tmp_path / "no-sh"), c])
        code, out, _ = _checkout(second, "001", capsys)
        assert code == 0 and _tree(second).is_dir()
        warned = [ln for ln in out.splitlines() if "⚠" in ln]
        ended = {"fails": ["exit 3", "no network"], "times out": ["timed out after 2s: still-going"],
                 "can't start": ["couldn't run", "no-sh"]}[how]  # fmt: skip
        assert len(warned) == 1 and not [w for w in (command, *ended) if w not in warned[0]], out


    def test_setup_runs_with_the_lock_let_go(tmp_path, capsys, monkeypatch) -> None:
        """R16: a setup can take minutes, which no other session's close waits out."""
        _pushed(pr._repo(tmp_path, _with_setup("true")))

### Call 6

Command:
    grep -n "^def _check\|^def _checks\|^def _write\|^def _cmd" -A8 tests/test_acceptance.py; grep -rn "skipped_reviews" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    96-
    97-def _limit(repo: Path, seconds: int) -> None:
    98-    """`[checks] timeout` committed on the branch checked out."""
    99-    path = repo / ".sdlc" / "config.toml"
    --
    109:def _cmd(capsys, fn, repo: Path) -> tuple[int, dict]:
    110-    code = fn(repo, "001")
    111-    return code, json.loads(capsys.readouterr().out)
    112-
    113-
    114-# ---------------------------------------------------------------- R1: the template
    115-
    116-
    117-def test_config_lists_the_checks_template(repo: Path, capsys) -> None:
    tests/test_factory_agent.py:2584:    vouched, holding the skips as `skipped_reviews()` read them; a report with none records
    tests/test_run_records.py:28:    assert run_records.skipped_reviews(text) == (
    tests/test_run_records.py:35:    assert run_records.skipped_reviews("Built it.\n") == ([], None)
    tests/test_run_records.py:71:    assert run_records.skipped_reviews(text) == (read, None)
    tests/test_run_records.py:78:    assert run_records.skipped_reviews(text) == ([], None)
    tests/test_run_records.py:96:    pairs, problem = run_records.skipped_reviews(text)

### Call 7

Command:
    sed -n 1,110p tests/test_run_records.py
Exit: 0
Output:
    )
    def test_a_bad_skip_line_leaves_the_whole_list_unread(line: str, said: str) -> None:
        """R1: a line with no reason, naming no reviewer `REVIEWERS` holds, or naming one twice
        makes the result unreadable: no pair is kept, and the problem quotes the first bad line."""
        text = f"- SKIP REVIEW: code: fine\n{line}\n"
        pairs, problem = run_records.skipped_reviews(text)
        assert pairs == [] and problem is not None, problem
        assert said in problem and "SKIP REVIEW" in problem, problem


    def test_no_factory_script_keeps_its_own_skip_parser() -> None:
        """R1: the skip line is parsed in `run_records.py` alone (AGENTS.md, *Modules loaded by
        path*): no script under `plugins/factory/scripts/` holds the line's pattern."""
        for path in sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")):
            text = path.read_text(encoding="utf-8")
            assert "SKIP REVIEW" not in text, path.relative_to(ROOT).as_posix()
        assert "SKIP REVIEW" in Path(run_records.__file__).read_text(encoding="utf-8")


    @pytest.mark.portable

### Call 8

Command:
    python3 - <<'EOF'
    p='tests/test_run_records.py'
    s=open(p).read()
    anchor='''@pytest.mark.portable
    def test_a_fenced_skip_line_is_an_example_never_read() -> None:'''
    new='''@pytest.mark.portable
    @pytest.mark.parametrize(
        "line",
        [
            # 627's `build/round-1.md`, copied as its builder wrote it to keep behaviour review.
            "- SKIP REVIEW: behaviour: none (left out on purpose: the diff changes what sweep"
            " outputs, so behaviour review stays)",
            "- SKIP REVIEW: behaviour: None.",
            "- SKIP REVIEW: ui: n/a, no page changed",
            "- SKIP REVIEW: none (the diff touches a sensitive path)",
        ],
        ids=["627-kept-review", "none-stop", "n/a-comma", "bare-none-with-words"],
    )
    def test_a_skip_whose_reason_is_none_keeps_the_reviewer(line: str) -> None:
        """648: a reason that is, or starts with, `none` or `n/a` is no skip, whatever follows it,
        while a real skip beside it still reads."""
        text = f"Built it.\\n\\n{line}\\n- SKIP REVIEW: ux: no page changed\\n"
        assert run_records.skipped_reviews(text) == ([("ux", "no page changed")], None)


    ''' + anchor
    assert anchor in s
    s=s.replace(anchor,new,1)
    open(p,'w').write(s)

    p='tests/test_acceptance.py'
    s=open(p).read()
    anchor='''def test_accept_times_out(repo: Path, capsys) -> None:'''
    new='''def test_accept_fails_a_check_any_of_whose_commands_fails(repo: Path, capsys) -> None:
        """648: a check runs under errexit, so a failing line fails it though its last passes."""
        _write(repo, _checks(_check("Hollow", "false\\ntrue")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 1 and out["checks"][0]["exit"] != 0, out
        assert out["checks"][0]["command"] == "false\\ntrue"


    def test_accept_keeps_the_forms_errexit_leaves_alone(repo: Path, capsys) -> None:
        """648: a failure in an `if` test, before `||`, after `!` or early in a pipeline still
        passes under errexit."""
        (repo / "kept.txt").write_text("x\\n", encoding="utf-8", newline="\\n")
        forms = [
            "if ! grep -q x kept.txt; then exit 1; fi",
            "grep -q x kept.txt || exit 1",
            "! grep -q y kept.txt",
            "false | true",
            "for f in kept.txt; do\\n  test -f \\"$f\\"\\ndone",
        ]
        _write(repo, _checks(*(_check(f"Form {n}", f) for n, f in enumerate(forms))))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 0 and out["passed"], out


    ''' + anchor
    assert anchor in s
    s=s.replace(anchor,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_acceptance.py -k "errexit or any_of_whose" tests/test_run_records.py -k "errexit or any_of_whose or none_keeps" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            text = f"Built it.\n\n{line}\n- SKIP REVIEW: ux: no page changed\n"
    >       assert run_records.skipped_reviews(text) == ([("ux", "no page changed")], None)
    E       AssertionError: assert ([], '`- SKIP...ui, ux, docs') == ([('ux', 'no ...nged')], None)
    E
    E         At index 0 diff: [] != [('ux', 'no page changed')]
    E         Use -v to get more diff

    tests/test_run_records.py:91: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_acceptance.py::test_accept_fails_a_check_any_of_whose_commands_fails
    FAILED tests/test_run_records.py::test_a_skip_whose_reason_is_none_keeps_the_reviewer[627-kept-review]
    FAILED tests/test_run_records.py::test_a_skip_whose_reason_is_none_keeps_the_reviewer[none-stop]
    FAILED tests/test_run_records.py::test_a_skip_whose_reason_is_none_keeps_the_reviewer[n/a-comma]
    FAILED tests/test_run_records.py::test_a_skip_whose_reason_is_none_keeps_the_reviewer[bare-none-with-words]
    5 failed, 1 passed, 77 deselected in 1.17s

### Call 9

Command:
    python3 - <<'EOF'
    p='scripts/run_records.py'
    s=open(p).read()
    old='''        body = m.group(1)
            if body.lower().rstrip(".") in ("none", "n/a", "na"):
                continue
            said = f"`{line.strip()}`"
            who = SKIP_WHO_RE.match(body)
            name = who.group(1).lower() if who else body
            rest = body[who.end() :] if who else ""
            sep = SKIP_SEP_RE.match(rest)
            why = rest[sep.end() :].strip() if sep else rest.strip()
    '''
    new='''        body = m.group(1)
            if _says_none(body):
                continue
            said = f"`{line.strip()}`"
            who = SKIP_WHO_RE.match(body)
            name = who.group(1).lower() if who else body
            rest = body[who.end() :] if who else ""
            sep = SKIP_SEP_RE.match(rest)
            why = rest[sep.end() :].strip() if sep else rest.strip()
            if sep and _says_none(why):
                continue
    '''
    assert old in s
    s=s.replace(old,new,1)
    old='''def skipped_reviews(text: str)'''
    new='''def _says_none(text: str) -> bool:
        """Whether `text`'s first word, lower-cased and bare of brackets and stops, is `none`,
        `n/a` or `na`, whatever words follow it (648)."""
        words = text.split()
        return bool(words) and words[0].lower().strip("().,;:") in ("none", "n/a", "na")


    def skipped_reviews(text: str)'''
    s=s.replace(old,new,1)
    s=s.replace('''no reason, naming no reviewer `REVIEWERS` holds, or naming one twice. A `none` or `n/a` line
        is no skip, as `- UNTESTABLE: none` is no requirement.''','''no reason, naming no reviewer `REVIEWERS` holds, or naming one twice. A line, or a reason,
        that starts with `none` or `n/a` is no skip, as `- UNTESTABLE: none` is no requirement.''')
    open(p,'w').write(s)

    p='scripts/sdlc.py'
    s=open(p).read()
    old='''                _sh(check["command"]),'''
    new='''                _sh(ERREXIT + check["command"]),'''
    assert old in s
    s=s.replace(old,new,1)
    old='''def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
        """Run a change's acceptance checks from its checkout root, each through `sh -c`, and say
        which pass.'''
    new='''# An acceptance check runs under errexit (648), on its own line's front so the shell's line
    # numbers stay the check's; `_sh()` stays as it is, for a host's other commands.
    ERREXIT = "set -e; "


    def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
        """Run a change's acceptance checks from its checkout root, each through `sh -c` under
        errexit (`ERREXIT`), so any command failing outside a test, a `||` or `&&` list or a `!`
        fails the check, and say which pass.'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    grep -n "^ERREXIT\|^[A-Z_]* = " scripts/sdlc.py | head -3
    uv run --group dev pytest -q tests/test_acceptance.py tests/test_run_records.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    139:HELP_ORDER = (
    154:PLUGIN_DIR = Path(__file__).resolve().parent.parent
    178:STAGES = list(run_records.STAGE_LIFECYCLE["states"])
    ........................................................................ [ 86%]
    ...........                                                              [100%]
    83 passed in 44.42s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_acceptance.py::test_accept_fails_a_check_any_of_whose_commands_fails "tests/test_run_records.py::test_a_skip_whose_reason_is_none_keeps_the_reviewer" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-reopen-drafts', 'checks': [{'name': 'Hollow', 'command': 'false
    E         true', 'exit': 0, 'passed': True, ...}], 'passed': True, 'timed_out': False, ...}
    E       assert (0 == 1)
    E       AssertionError: assert ([('behaviour...nged')], None) == ([('ux', 'no ...nged')], None)
    E
    E         At index 0 diff: [('behaviour', 'none (left out on purpose: the diff changes what sweep outputs, so behaviour review stays)'), ('ux', 'no page changed')] != [('ux', 'no page changed')]
    E         Use -v to get more diff
    E       AssertionError: assert ([('behaviour...nged')], None) == ([('ux', 'no ...nged')], None)
    E
    E         At index 0 diff: [('behaviour', 'None.'), ('ux', 'no page changed')] != [('ux', 'no page changed')]
    E         Use -v to get more diff
    E       AssertionError: assert ([('ui', 'n/a...nged')], None) == ([('ux', 'no ...nged')], None)

### Call 11

Command:
    cat templates/checks.md; grep -n "exits 0\|sh -c\|errexit" plugins/factory/agents/builder.md docs/REFERENCE.md README.md docs/*.md plugins/factory/README.md skills/*/SKILL.md skills/*/*.md | grep -iv "^.*SDLC_BASE" | head -30
Exit: 0
Stages: 0 0 0
Output:
    ```sh
    <the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    ```
    plugins/factory/agents/builder.md:116:`.sdlc/work/NNN-slug/checks.md`, one `sh` block that exits 0 while the outcome holds and leaves the
    plugins/factory/agents/builder.md:128:> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    docs/REFERENCE.md:145:`cases.scope` and `cases.run`, from a checkout of the base branch) run as `sh -c "<command>"` from
    docs/REFERENCE.md:206:landed and close exits 0. A deploy past thirty minutes is killed with its whole process group,
    docs/REFERENCE.md:266:  read). A `Skill evals: skipped, <why>` line is a skip with that why. It exits 0 when every case
    docs/REFERENCE.md:1000:never blocks a session and exits 0 every time; it prints nothing offline (a failed check is cached
    docs/REFERENCE.md:1965:it stale. It prints a JSON summary and exits 0 on PASS, 1 otherwise, and refuses a
    docs/REFERENCE.md:2037:check holding one `sh` block, which passes when it exits 0 within its time limit and leaves the
    docs/CONTRIBUTING.md:154:`--round` left out for the same `SDLC_CHANGED` (an empty set exits 0).
    docs/CONTRIBUTING.md:159:those ids (none here exits 0); otherwise every step runs, as a plain run. The factory runs it
    docs/REFERENCE.md:145:`cases.scope` and `cases.run`, from a checkout of the base branch) run as `sh -c "<command>"` from
    docs/REFERENCE.md:206:landed and close exits 0. A deploy past thirty minutes is killed with its whole process group,
    docs/REFERENCE.md:266:  read). A `Skill evals: skipped, <why>` line is a skip with that why. It exits 0 when every case
    docs/REFERENCE.md:1000:never blocks a session and exits 0 every time; it prints nothing offline (a failed check is cached
    docs/REFERENCE.md:1965:it stale. It prints a JSON summary and exits 0 on PASS, 1 otherwise, and refuses a
    docs/REFERENCE.md:2037:check holding one `sh` block, which passes when it exits 0 within its time limit and leaves the
    plugins/factory/README.md:833:  with the base branch's `[park]` retry and deadline, prints `parked` and exits 0, and the run

### Call 12

Command:
    sed -n 112,140p plugins/factory/agents/builder.md; sed -n 2030,2050p docs/REFERENCE.md; ls .sdlc/templates 2>/dev/null; grep -rln "checks.md" tests/ | head; grep -rn "templates/checks" scripts/sdlc.py | head -3
Exit: 0
Stages: 1 0
Output:
    default it is judged under. A check sets its own, longer or shorter, with one line of its section
    outside any fence, `Timeout: 600`, in the same range; any other value, or a second such line, is a
    problem in the file, and the limit is never off. `checks`, `accept` and `preflight` give each
    check's `timeout` and whether its own line set it (`timeout_set`). A check past its limit is
    stopped with everything it started and is never a pass, but it isn't a failure either: `accept`
    marks it `timed_out`, and the whole run too when nothing but timeouts kept it from passing. The
    factory's record, `build/land-accept.md`, where each check's line ends with its seconds
    (`- <name>: exit 0, passed, 0.7s`), then says `Verdict: FAIL` with a `Timed out: <name>
    (<n>s)` line under it, and a train that meets one as stacked stops, asking you to run it again or
    raise the limit. Every check `accept` runs is told `SDLC_BASE`, the
    tests/test_train.py
    tests/test_prompts.py
    tests/test_preflight.py
    tests/test_factory_sweep.py
    tests/train_driver.py
    tests/test_acceptance.py
    tests/test_sdlc.py
    tests/test_machine.py
    tests/test_skills.py
    tests/test_board.py

### Call 13

Command:
    python3 - <<'EOF'
    old_t = """> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit"""
    new_t = """> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
    > limit and leaves the working tree as it found it, so any command failing outside an `if` or
    > `while` test, a `||` or `&&` list or a `!` fails it. The limit"""
    for p in ['templates/checks.md','plugins/factory/agents/builder.md']:
        s=open(p).read(); assert old_t in s, p; s=s.replace(old_t,new_t,1)
        if 'builder' in p:
            o="""`.sdlc/work/NNN-slug/checks.md`, one `sh` block that exits 0 while the outcome holds and leaves the
    tree unchanged; the landing reruns it."""
            n="""`.sdlc/work/NNN-slug/checks.md`, one `sh` block that exits 0 while the outcome holds and leaves the
    tree unchanged; the landing reruns it, under `set -e`, so every command in it must pass."""
            assert o in s; s=s.replace(o,n,1)
        open(p,'w').write(s)
    p='docs/REFERENCE.md'
    s=open(p).read()
    o="""working tree as it found it. `sdlc.py checks NNN` lists them and runs nothing; `sdlc.py accept NNN`
    runs each from the change's checkout root."""
    n="""working tree as it found it. `sdlc.py checks NNN` lists them and runs nothing; `sdlc.py accept NNN`
    runs each from the change's checkout root, under errexit (`set -e`): a check fails when any command
    in it fails, not only its last, while a command in an `if` or `while` test, before `||` or `&&`,
    after `!`, or in a pipeline's earlier stages fails nothing, as POSIX `sh` has it. Only checks run
    this way; a host's other commands run as written."""
    assert o in s; s=s.replace(o,n,1); open(p,'w').write(s)
    EOF
    git diff --stat; uv run --group dev pytest -q tests/test_skills.py tests/test_prompts.py tests/test_defaults.py tests/test_acceptance.py tests/test_run_records.py tests/test_modules.py tests/test_windows.py -n 4 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
     docs/REFERENCE.md                 |  5 ++++-
     plugins/factory/agents/builder.md |  7 ++++---
     scripts/run_records.py            | 15 ++++++++++++---
     scripts/sdlc.py                   | 12 +++++++++---
     templates/checks.md               |  5 +++--
     tests/test_acceptance.py          | 24 ++++++++++++++++++++++++
     tests/test_run_records.py         | 20 ++++++++++++++++++++
     7 files changed, 76 insertions(+), 12 deletions(-)
    ........................................................................ [ 92%]
    ........................................................................ [ 97%]
    ............................................                             [100%]
    1628 passed in 24.27s

### Call 14

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -5; git grep -n "SKIP REVIEW" -- docs plugins/factory/README.md README.md | head; git grep -n "set -e\|errexit" -- docs README.md plugins/factory/README.md skills | head
Exit: 0
Stages: 0 0
Output:
            ]
          }
        }
      }
    }
    plugins/factory/README.md:975:  reviewers added to `code`, one `- SKIP REVIEW: <reviewer>: <why>` line each, and the run's
    docs/REFERENCE.md:2039:runs each from the change's checkout root, under errexit (`set -e`): a check fails when any command

### Call 15

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | python3 -c "import json,sys;d=json.load(sys.stdin);print(json.dumps(d,indent=1)[:1500])"; git stash list | head -0; sed -n 970,985p plugins/factory/README.md
Exit: 0
Output:
      }
     }
    }
    head: illegal line count -- 0
      either tier, the check every landing runs first, and a Tier 2's add the test reviewer too, which
      reads the tests against the spec's numbered requirements, each only when the full depth runs it:
      a Tier 1's light rounds run the code and behaviour reviewers. The tier picks the reviewers,
      never the depth. **The builder lays out the panel.** With `[light] reviewers` unset, the run's
      first builder report (a restart's or an upgrade's first round, for its run) may leave out the
      reviewers added to `code`, one `- SKIP REVIEW: <reviewer>: <why>` line each, and the run's
      light rounds then run without them. The script writes the lines into a vouched
      `build/round-<N>.panel.md` and reads that record alone, once a run, at the light depth alone:
      a later report's lines, a run at the full depth, and a skip of `code`, of any reviewer a set
      `[light] reviewers` lists, or of `docs`, `ui` and `ux`, which join by their own rules, change
      nothing, and a list that won't read leaves the whole panel. The build question names what can be
      skipped, the board's review step and the landing's question name each skip with its reason,
      and a resolved conflict's landing round runs the panel before skips. A light run whose last
      light round keeps changes only to docs (files the docs
      reviewer reads, from the base branch's `[docs]`) gets one docs-only round, when
      `[light] rounds` is below `rounds`. That round is one more rework, gated as usual and reviewed

### Call 16

Command:
    grep -n "A line with no reason, or naming no reviewer, leaves the" -A1 plugins/factory/agents/builder.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 17

Command:
    grep -n "leaves the whole panel\|whole panel" plugins/factory/agents/builder.md
Exit: 0
Output:
    340:the whole panel. Leaving a reviewer in costs a review; leaving one out wrongly costs an escape, so

### Call 18

Command:
    sed -n 336,342p plugins/factory/agents/builder.md
Exit: 0
Output:
    script reads these lines from the run's first report alone, and only at the light depth: a later
    round's lines are never read, a diff that touches a sensitive path runs every reviewer, and a skip
    of a floor reviewer (`code`, or any the host's `[light] reviewers` lists) or of one that joins by
    its own rule (`docs`, `ui`, `ux`) is refused. A line with no reason, or naming no reviewer, leaves
    the whole panel. Leaving a reviewer in costs a review; leaving one out wrongly costs an escape, so
    when unsure write no line. Each skip is shown to the person, with its reason.

### Call 19

Command:
    uv run --group dev ruff format --check scripts tests >/dev/null && echo fmt-ok; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 648 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    scripts/sdlc.py:4620:101: E501 Line too long (118 > 100)
    Found 2 errors.
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    scripts/run_records.py:1355:101: E501 Line too long (126 > 100)
    scripts/sdlc.py:4620:101: E501 Line too long (118 > 100)
    Remote gate red (red at gate (1): ruff check): run 52210770652
    648-checks-and-skips-read-what-they-say: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $149 would carry it there

### Call 20

Command:
    sed -n 4618,4622p scripts/sdlc.py; sed -n 1353,1357p scripts/run_records.py
Exit: 0
Output:
        """Run a change's acceptance checks from its checkout root, each through `sh -c` under
        errexit (`ERREXIT`), so any command failing outside a test, a `||` or `&&` list or a `!`
        fails the check, and say which pass. A check passes when it exits 0 within its limit (`_limited()`) and leaves the
        working tree as it found it: ship commits that tree. One stopped at its limit is `timed_out`,
        and so is a run that only timeouts kept from passing (529). Each is told `SDLC_BASE`
        the report's order, and None; or no pairs and the problem with the first bad line: one with
        no reason, naming no reviewer `REVIEWERS` holds, or naming one twice. A line, or a reason,
        that starts with `none` or `n/a` is no skip, as `- UNTESTABLE: none` is no requirement. Which skips stand is the factory's
        (`panel_reading()`), never this reader's."""
        pairs: list[tuple[str, str]] = []

### Call 21

Command:
    sed -n 4617,4628p scripts/sdlc.py
Exit: 0
Output:
    def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
        """Run a change's acceptance checks from its checkout root, each through `sh -c` under
        errexit (`ERREXIT`), so any command failing outside a test, a `||` or `&&` list or a `!`
        fails the check, and say which pass. A check passes when it exits 0 within its limit
        (`_limited()`) and leaves the working tree as it found it: ship commits that tree. One stopped
        at its limit is `timed_out`, and so is a run that only timeouts kept from passing (529). Each is told `SDLC_BASE`
        (`_accept_base()`, over any value inherited), or has it taken out when no base is found; a
        `base` that names no ancestor of `HEAD` is refused before any check runs. Never in ALLOW_RULES
        or a skill's allowed-tools, since an agent may have written the commands: a person sees them
        listed and answers a prompt first."""
        path = _one_change(root, ident)
        if path is None:

### Call 22

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 648 2>&1 | tail -6
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    1 file would be reformatted, 515 files already formatted

    1 file would be reformatted, 515 files already formatted
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    Remote gate red (red at gate (1): ruff format --check): run 52211806159
    648-checks-and-skips-read-what-they-say: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $149 would carry it there

### Call 23

Command:
    uv run --group dev ruff format --diff . 2>&1 | head -30
Exit: 0
Stages: 1 0
Output:
    --- tests/test_acceptance.py
    +++ tests/test_acceptance.py
    @@ -260,7 +260,7 @@
             "grep -q x kept.txt || exit 1",
             "! grep -q y kept.txt",
             "false | true",
    -        "for f in kept.txt; do\n  test -f \"$f\"\ndone",
    +        'for f in kept.txt; do\n  test -f "$f"\ndone',
         ]
         _write(repo, _checks(*(_check(f"Form {n}", f) for n, f in enumerate(forms))))
         code, out = _cmd(capsys, sdlc.cmd_accept, repo)

    1 file would be reformatted, 515 files already formatted

### Call 24

Command:
    git diff --stat && uv run --group dev ruff format --check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 648 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
     docs/REFERENCE.md                 |  5 ++++-
     plugins/factory/README.md         |  3 ++-
     plugins/factory/agents/builder.md |  9 +++++----
     scripts/run_records.py            | 17 +++++++++++++----
     scripts/sdlc.py                   | 24 +++++++++++++++---------
     templates/checks.md               |  5 +++--
     tests/test_acceptance.py          | 24 ++++++++++++++++++++++++
     tests/test_run_records.py         | 20 ++++++++++++++++++++
     8 files changed, 86 insertions(+), 21 deletions(-)
    516 files already formatted
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    648-checks-and-skips-read-what-they-say: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $149 would carry it there

