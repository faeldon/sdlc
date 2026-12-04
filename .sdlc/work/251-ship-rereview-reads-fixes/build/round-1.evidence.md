# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c4922e76-532d-4b26-a8b1-2c0c1a3b117b
Task: build

### Call 1

Command:
    ls .sdlc/work/251-ship-rereview-reads-fixes && cat .sdlc/work/251-ship-rereview-reads-fixes/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Winding down from round 1, on a first review that raised only Nits.** That would overturn the nit rubric's "fix the cheap ones now", and today's `one-nit` case, for every change. The loop is the problem, not the first round.
    - **A `fix …, then commit` option beside the wound-down yes.** It would let an answer other than `yes` approve a commit.
    - **A new `sdlc.py` command for the scope.** A new thing ship needs belongs in `preflight`, which already holds the `--question` and `--preview` print modes.

    ## Verification

    - `./check.sh` exits 0: ruff, the format check, the full pytest run, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q -n auto tests/test_preflight.py tests/test_findings.py tests/test_skills.py tests/test_modules.py tests/test_board.py` passes, with each test R1–R17 names present and passing.
    - `uv run --quiet --script scripts/sdlc.py drift` reports nothing: neither `defaults/` nor `guide/` is edited.
    - **The person's:** one `/sdlc:ship` by hand on a deep diff with at least two fix rounds. Check three things:
      - The second fresh review's prompt holds only the fix diff and the findings it answers, and the note reads `Fresh review: ran, on the fixes since round 1`.
      - A fix that adds a file outside the diff brings back a full review.
      - After a round that raised only Nits, the question opens `Commit this after review round 2, filing … as nits` and still offers `fix … first` and `edit the message`.

      This is a paid, interactive pass, so it is never a requirement's check.

    ?? .sdlc/work/251-ship-rereview-reads-fixes/
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17
    496f0eb Close 246-own-files-and-readable-escalations
    2cadb44 Ship stages only the change's own files, and an escalation always shows its reasons

### Call 2

Command:
    wc -l scripts/sdlc.py && grep -n "_write_ship_marker\|def shipping_of\|def cli_findings\|def cli_preflight\|def _question_head\|def ship_question\|def cmd_ship_question\|def findings_entries\|def findings_fresh\|FRESH_RE\|def changed_paths\|def _risk_report\|SHIP_STALE\|SHIP_MARKER\|def cmd_preflight\|def cmd_findings" scripts/sdlc.py
Exit: 0
Output:
    1420:    return _note_says(text, FRESH_RE)
    2711:def _risk_report(root: Path, path: Path) -> dict | None:
    2976:# runs, which writes the change's marker in the git common dir (`SHIP_MARKER`), state like the CI
    2979:# interrupted ship left stops counting after `SHIP_STALE` seconds (`shipping_of()`). The factory
    2981:SHIP_MARKER = "sdlc-ship.{change}.json"
    2983:SHIP_STALE = 3 * 3600
    2987:def cmd_findings(root: Path, ident: str) -> int:
    3005:def cli_findings(root: Path, home: Path, args) -> int:
    5443:    return where / SHIP_MARKER.format(change=change) if where else None
    5446:def _write_ship_marker(root: Path, change: str, step: str) -> None:
    5475:        _write_ship_marker(root, found[0], step)
    5478:def shipping_of(home: Path, change: str, stage: str | None, now: float) -> dict | None:
    5481:    the change is already shipped or dropped, or it is `SHIP_STALE` old or more, or dated ahead
    5494:    if not 0 <= now - at < SHIP_STALE:
    8614:def cmd_preflight(root: Path, ident: str) -> int:
    8668:def _question_head(findings: list[dict]) -> tuple[str, list[str], bool]:
    8717:def ship_question(
    8803:def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
    8897:def cli_preflight(root: Path, home: Path, args) -> int:
    11179:def changed_paths(root: Path, base: str) -> tuple[str, list[tuple[str, str, str | None]]] | None:

### Call 3

Command:
    sed -n 1290,1440p scripts/sdlc.py && echo ------ && sed -n 2700,2780p scripts/sdlc.py && echo ----- && sed -n 2965,3030p scripts/sdlc.py && echo ---- && sed -n 5420,5510p scripts/sdlc.py
Exit: 0
Output:
            at = datetime.strptime(since, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp()
        except (OSError, ValueError, TypeError, KeyError):
            return None
        if not isinstance(named, str) or not names_change(change, named) or step not in SHIP_STEPS:
            return None
        if not 0 <= now - at < SHIP_STALE:
            return None
        return {"step": step, "since": since}


    def mend_running(rec: dict) -> dict | None:
        """The mend a stopped run is under (233): the record's `mending`
        (`factory_records.mending()`) while its stop's way is `mend` and `now` is before the mend's
        deadline, else None. Only files and their times decide: a `mend` the step record names was
        written after the stop beside it, since every reading writes that record over."""
        stop, mend, now = rec.get("stopped") or {}, rec.get("mending"), rec.get("now")
        if stop.get("way") != "mend" or not mend or not now:
            return None
        # Stamps in one fixed UTC form compare as text.
        return mend if now < mend["deadline"] else None

### Call 4

Command:
    sed -n 8600,8960p scripts/sdlc.py && echo ---- && sed -n 11170,11240p scripts/sdlc.py
Exit: 0
Output:
    @command(
        "context",
        "the context docs this checkout's diff could have made wrong, as JSON",
        arg("--base", help="what the diff is taken against (git.base)"),
    )
    def cli_context(root: Path, home: Path, args) -> int:
        return cmd_context(root, args.base)


    def _context_report(root: Path, base: str | None) -> dict | None:
        """`context`'s report for checkout `root` against `base`, for `context` and `preflight`.
        None when there is no merge base."""
        cfg, _, _ = load_config(root)
        found = changed_paths(root, base) if base else None
        if found is None:
            return None
        mb, rows = found
        docs: dict[str, str] = {}

### Call 5

Command:
    cat skills/ship/fresh.md && echo ------ && wc -l skills/ship/SKILL.md && grep -n "^#\|fresh\|fix all\|commit without fixing\|Step 6\|then commit this" skills/ship/SKILL.md
Exit: 0
Output:
    126:that `ship` refuses until named. Step 6 passes `--add <path>` for each one the human keeps with
    129:## Step 1 — Run the gate
    161:## Step 2 — If the diff calls for it, run the slow gate
    187:## Step 3 — Review the diff — all four passes
    231:**On a deep diff, a fresh-context review too,** in `fresh.md`, which `branches` names then, and the
    256:## Step 4 — Present findings and the draft commit
    297:every `fix` finding is a Nit, the question also offers to commit without fixing them, so show the
    339:## Step 5 — WAIT for explicit approval
    343:`How to recover:`, whether the fresh review ran and which findings you recommend fixing, so none is
    356:> `Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, without the fresh review (<why>), with how to recover it shown, with the context update shown, the nits shown recorded in .sdlc/work/inbox.md, the bugs shown file
    359:commit: `Fix F1 and F2, then review again? (yes / fix all 3 first / edit the findings)`. `fix all N
    368:- **`yes` to `Fix …, then commit this`:** Step 6 makes each `Fix:` change, reruns the gate and this
    370:- **`yes` to `Fix …, then review again`, or `fix all N first`:** make the fixes (every finding the
    373:- **`commit without fixing`:** each `fix` finding becomes `recorded`, its `[nit]` entry as shown,
    374:  and Step 6 lands it as it stands.
    392:## Step 6 — Land it
    394:**After a yes to `Fix …, then commit this`, fix first.** Make each `Fix:` change exactly as its line
    462:## Step 7 — Report and stop
    465:name and its result (or that the change has none), whether the slow gate ran and what it said, how many findings there were by rank and pass and what became of each, the fixes made inside the yes and what the rerun said of them, whether
    479:## Out of scope

### Call 6

Command:
    sed -n 1,32p skills/ship/SKILL.md && sed -n 187,420p skills/ship/SKILL.md
Exit: 0
Output:
    (its body, `How to recover:`, an entry) is a stop: show what happened and ask Step 5's question
    again. The yes approved the fixes described, not whatever they turned into.

    **The change's branch never edits the register** (`config`'s `work.register`,
    `.sdlc/work/inbox.md`), and `sdlc.py ship` refuses an uncommitted edit to it. Every entry this ship
    files goes, whole, into the change's `.sdlc/work/NNN-slug/entries.md`, committed with it, which
    `/sdlc:close` files in its `Close` commit: a `# NNN-slug — entries` title, then a `Retire <id>:
    <reason>` line per retired nit, then each `## [<id>] [<tag>] <title>` entry as the register will
    hold it. The seed `idea:` names and the bugs `fixes:` names are never listed: close reads them.

    First the undone items (`undone.md`), then the issues it closes (`closes.md`), each exactly as
    approved, when `branches` names its file.

    Then the nits and the pre-existing bugs, exactly as approved, into `entries.md` (`Write` it first
    with its title when missing). `findings.md` is already as approved: nothing here edits it.

    Then make the approved context edits, exactly as shown, in this checkout: they land in the same
    commit as the code they describe.

    Then set the approved impact on the `impact:` line of `intent.md`'s frontmatter. `sdlc.py ship` refuses without one.

### Call 7

Command:
    ls tests | head -80 && grep -rn "def test_question_leads_with_what_ship_recommends\|def test_agents_md_names_every_state_write\|_write_ship_marker\|def test_ship_asks_the_question_the_script_words\|three writes made" tests | head -30
Exit: 0
Output:
    test_retro.py
    test_risk.py
    test_sdlc.py
    test_setup_lifecycle.py
    test_ship_marker.py
    test_skills.py
    test_suite_shape.py
    test_surface.py
    test_train.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py
    tests/test_preflight.py:353:def test_question_leads_with_what_ship_recommends(findings, lead, options) -> None:
    tests/test_skills.py:2242:def test_ship_asks_the_question_the_script_words() -> None:
    tests/test_sdlc.py:2668:    sdlc._write_ship_marker(root, d.name, "commit")
    tests/test_modules.py:979:def test_agents_md_names_every_state_write_and_factory_read() -> None:
    tests/test_modules.py:989:    assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates

### Call 8

Command:
    cat tests/test_ship_marker.py && sed -n 300,420p tests/test_preflight.py && sed -n 970,1000p tests/test_modules.py && sed -n 1,80p tests/test_preflight.py
Exit: 0
Output:
    # 001 — Reopen drafts
    """

    CHECKS = """\
    # Acceptance checks

    > The note.

    ## The list reopens a draft

    ```sh
    true
    ```
    """

    FULL = (
        "Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, "
        "without the fresh review (<why>), with how to recover it shown, "
        "with the context update shown, the nits shown recorded in .sdlc/work/inbox.md, "

### Call 9

Command:
    grep -n "^def _git\b\|^def _git(\|^def _one_change\|^def checkout_of\|^def _ledger_dir\|^import\|^from" scripts/sdlc.py | head -40; sed -n "$(grep -n '^def _git(' scripts/sdlc.py | cut -d: -f1),+25p" scripts/sdlc.py; grep -rn "commit without fixing\|Fresh review: ran" docs README.md evals 2>/dev/null | head
Exit: 0
Output:
    def _utf8_streams() -> None:
        """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
        `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
        for stream in (sys.stdout, sys.stderr):
            with suppress(AttributeError, ValueError, OSError):
                stream.reconfigure(encoding="utf-8")


    def _sh(command: str) -> list[str]:
        """The argv that runs a host's command, or a check's, through `sh -c` on every platform:
        `/bin/sh`, as `shell=True` uses, and on Windows the `sh` on PATH, Git for Windows', never
        `cmd.exe`, so one config means one thing everywhere. Raises OSError when Windows has none.
        `trackers/command.py` keeps a copy, pinned to this one by a test."""
        if os.name != "nt":
            return ["/bin/sh", "-c", command]
    docs/REFERENCE.md:907:path, the file's note says `Fresh review: ran` or `Fresh review: skipped, <why>`. Each of ship's
    docs/REFERENCE.md:929:proposed; `Fix F2 and F4, then commit this, …? (yes / fix all 5 first / commit without fixing,
    docs/REFERENCE.md:934:could be fixed than ship recommends, and fixes them all, then asks again; `commit without fixing`

### Call 10

Command:
    sed -n 895,945p docs/REFERENCE.md; sed -n 2548,2575p scripts/sdlc.py; sed -n 889,900p scripts/sdlc.py; grep -n "fixes\|--question\|preflight" docs/FEATURES.md | head; grep -n "def test_ship\|fresh.md" tests/test_skills.py | head -30
Exit: 0
Output:
    610:def test_ship_checks_the_context_docs_inside_its_one_gate() -> None:
    901:def test_ship_records_its_findings_and_close_and_retro_name_the_numbers() -> None:
    948:def test_ship_files_the_agents_recorded_nits() -> None:
    1324:def test_ship_branches_are_the_files_beside_ship() -> None:
    1336:def test_ship_s_skill_stays_under_its_budget() -> None:
    1344:def test_ship_skill_names_untracked_and_add() -> None:
    1505:    fresh = (ROOT / "skills" / "ship" / "fresh.md").read_text(encoding="utf-8")
    1507:    assert "fresh-context review too,** in `fresh.md`" in ship.content
    1532:def test_ship_s_agents_read_and_nothing_more(name: str, by: str) -> None:
    1546:def test_ship_s_pass_files_spawn_their_agents(file: str, agents: list[str]) -> None:
    1784:def test_ship_reads_the_agents_verdicts() -> None:
    1797:def test_ship_lists_then_runs_the_changes_checks_under_a_prompt() -> None:
    1840:def test_ship_cases_names_the_note_environment_and_rerun() -> None:
    2060:def test_ship_shows_settled_defaults_apart() -> None:
    2069:def test_ship_shows_carried_defaults() -> None:
    2229:def test_ship_asks_about_each_issue_it_would_close_and_splits_off_the_rest() -> None:
    2242:def test_ship_asks_the_question_the_script_words() -> None:
    2510:def test_ship_s_context_pass_leaves_false_docs_to_the_docs_review() -> None:
    2531:def test_ship_conflict_says_edits_outside_the_list_are_named() -> None:
    2546:def test_ship_marks_every_step() -> None:

### Call 11

Command:
    sed -n 1336,1345p tests/test_skills.py; sed -n 1495,1530p tests/test_skills.py; sed -n 2242,2265p tests/test_skills.py; sed -n 2546,2580p tests/test_skills.py; wc -c skills/ship/SKILL.md
Exit: 0
Output:
            *(FACTORY / "agents").glob("*.md"),
            ROOT / "README.md",
            ROOT / "docs" / "REFERENCE.md",
    def test_ship_marks_every_step() -> None:
        """245 R10: every call ship makes to `base`, `resolve`, `preflight`, `accept` and `findings`
        passes `--shipping`, so the board sees each step; a fix answer marks the gate again before
        anything is edited."""
        found = []
        for path in sorted((ROOT / "skills" / "ship").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            for m in SHIP_STEP_RE.finditer(text):
                found.append((path.name, m.group(1)))
                assert "--shipping" in m.group(0), f"{path.name}: {m.group(0)}"
        named = {cmd for _, cmd in found}
        assert named == {"base", "resolve", "preflight", "accept", "findings"}, named
        assert ("conflict.md", "resolve") in found
        skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
        plain = [m.group(0) for m in SHIP_STEP_RE.finditer(skill) if m.group(1) == "preflight"]
        assert sum(c.split("--shipping")[0].strip().endswith("<NNN>") for c in plain) >= 2, plain
       31990 skills/ship/SKILL.md

### Call 12

Command:
    grep -n "sensitive" tests/test_risk.py | head -10; grep -n "def change\b\|def change(" -A30 tests/test_preflight.py | head -50; grep -n "^def _finding\|^def _ask" -A12 tests/test_preflight.py
Exit: 0
Output:
    96-    _finding(1, "important", "fixed"),
    97-    _finding(2, "nit", "fix"),
    98-    _finding(3, "nit", "recorded"),
    99-    _finding(4, "nit", "fix"),
    100-    _finding(5, "nit", "minor"),
    101-    _finding(6, "nit", "wrong"),
    --
    258:def _ask(**kw) -> tuple[str | None, str | None]:
    259-    args = {"folder": ".sdlc/work/001-reopen-drafts", "closes": [], "target": "github",
    260-            "context": False, "nits": False, "closing": [], "split": [],
    261-            "register": ".sdlc/work/inbox.md"}  # fmt: skip
    262-    return sdlc.ship_question(**(args | kw))
    263-
    264-
    265-def test_question_with_every_clause_matches_ship_s_example() -> None:
    266-    """The skill's example sentence, every clause in, is what the script renders: N, M and K
    267-    stand in for the numbers, and the folder for the change's."""
    268-    question, why = _ask(folder=".sdlc/work/NNN-<slug>", closes=[1, 2, 3], context=True,
    269-                         nits=True, bugs=True, closing=[1, 2], split=[3],
    270-                         sensitive=["<a>", "<b>"], irreversible=True,

### Call 13

Command:
    sed -n "$(grep -n '^def _findings_from_text' scripts/sdlc.py | cut -d: -f1),+70p" scripts/sdlc.py
Exit: 0
Output:
            elif disposition == "fix" and not fields.get("Fix"):
                wrong.append("`fix` with no `Fix:` line saying the change")
            elif disposition == "fix" and rank == "pre-existing":
                wrong.append("a pre-existing finding is filed as a bug, never `fix`")
            if "By" in fields and fields["By"] not in FINDING_BY:
                wrong.append(f"By must be one of {'|'.join(FINDING_BY)}, got {fields['By']!r}")
            if wrong:
                problems += [f"{FINDINGS}: {ident}: {w}" for w in wrong]
                continue
            entries.append(
                {"id": ident, "rank": FINDING_RANKS[rank], "pass": pass_, "title": title.strip(),
                 "evidence": fields["Evidence"], "class": fields["Class"],
                 "disposition": disposition, "reason": fields.get("Reason"),
                 "by": fields.get("By"), "fix": fields.get("Fix")}
            )  # fmt: skip
        return entries, problems


    def findings_trailer(entries: list[dict]) -> str:
        """The `Sdlc-Findings` line for a change's findings: the count by rank and by pass, as ship

### Call 14

Command:
    sed -n "$(grep -n '^def _passes_report' scripts/sdlc.py | cut -d: -f1),+40p" scripts/sdlc.py
Exit: 0
Output:
        if load_change(path, home)["tier"] != 2:
            out["behaviour"] = no("not a Tier 2 change")
        elif not spec.is_file() or is_unfilled(spec):
            out["behaviour"] = no("no filled spec.md")
        else:
            out["behaviour"] = dict(yes)
        ui = _ui_at(home, trunk)
        found = changed_paths(checkout_of(path), trunk) if trunk else None
        changed = list(
            dict.fromkeys(p for _, p_, to in (found or (None, []))[1] for p in (p_, to) if p)
        )
        if not ui["complete"]:
            out["ui"] = no(f"the base branch's {FACTORY_CONFIG.as_posix()} has no complete [ui]")
        elif not risk_paths(changed, ui["paths"]):
            out["ui"] = no("the diff touches no [ui] path")
        else:
            shots, why = _current_shots(checkout_of(path), path.name, ui, changed)
            # Only a pointer: ship never starts a server or takes a screenshot itself.
            if why == NO_SHOTS and not factory_enabled(home)[0]:
                why = f"{why}: sdlc-factory isn't enabled, so none can be taken"

### Call 15

Command:
    uv run --group dev pytest -q tests/test_ship_rounds.py 2>&1 | tail -30
Exit: 0
Output:
    FAILED tests/test_ship_rounds.py::test_preflight_fixes_is_refused_with_question_or_preview[--question]
    FAILED tests/test_ship_rounds.py::test_preflight_fixes_is_refused_with_question_or_preview[--preview]
    FAILED tests/test_ship_rounds.py::test_preflight_fixes_is_refused_with_question_or_preview[--nits]
    FAILED tests/test_ship_rounds.py::test_a_round_raising_only_nits_recommends_filing_them
    FAILED tests/test_ship_rounds.py::test_the_round_limit_recommends_filing_the_nits
    FAILED tests/test_ship_rounds.py::test_question_never_winds_down_past_an_important_or_without_rounds[open]
    FAILED tests/test_ship_rounds.py::test_question_never_winds_down_past_an_important_or_without_rounds[important-fix]
    FAILED tests/test_ship_rounds.py::test_question_never_winds_down_past_an_important_or_without_rounds[round-one]
    FAILED tests/test_ship_rounds.py::test_question_never_winds_down_past_an_important_or_without_rounds[no-rounds]
    FAILED tests/test_ship_rounds.py::test_question_never_winds_down_past_an_important_or_without_rounds[nothing-to-fix]
    FAILED tests/test_ship_rounds.py::test_every_question_head_offers_two_to_four_options_yes_first[commit]
    FAILED tests/test_ship_rounds.py::test_every_question_head_offers_two_to_four_options_yes_first[fix-all]
    FAILED tests/test_ship_rounds.py::test_every_question_head_offers_two_to_four_options_yes_first[fix-then-commit]
    FAILED tests/test_ship_rounds.py::test_every_question_head_offers_two_to_four_options_yes_first[review-again]
    FAILED tests/test_ship_rounds.py::test_every_question_head_offers_two_to_four_options_yes_first[wound-down]
    FAILED tests/test_ship_rounds.py::test_every_question_head_offers_two_to_four_options_yes_first[wound-down-all]
    FAILED tests/test_ship_rounds.py::test_the_question_command_reads_the_review_rounds_from_the_marker
    FAILED tests/test_ship_rounds.py::test_a_fixes_round_note_counts_as_the_fresh_review_ran
    ERROR tests/test_ship_rounds.py::test_only_a_deep_diff_snapshots_its_paths - ...
    29 failed, 1 passed, 1 error in 12.07s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_ship_rounds.py -k "snapshots or note_counts" 2>&1 | grep -E "Error|error|assert" | head -20
Exit: 0
Output:
            CalledProcessError. The CalledProcessError object will have the return code
            triggered by setting any of text, encoding, errors or universal_newlines.
                    raise ValueError('stdin and input arguments may not both be used.')
                    raise ValueError('stdout and stderr arguments may not be used '
    >               raise CalledProcessError(retcode, process.args,
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-1195/test_only_a_deep_diff_snapshot0/repo', 'worktree', 'add', '-q', '-b', '001-reope
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
            assert sdlc.findings_fresh(f"# Findings\n\n{line}") == {
    >       assert code == 0, err
    E       AssertionError: ⚠  001-reopen-drafts's findings.md doesn't say whether Docs review ran, and it applies: add `Docs review: ran`, or `Docs review: skipped, <why>`, to its note and re-run. Not stamping.
    E       assert 1 == 0
    <path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes/tests/test_ship_rounds.py:447: AssertionError
    1 failed, 29 deselected, 1 error in 1.12s

### Call 17

Command:
    python3 - <<'EOF'
    p='tests/test_ship_rounds.py'
    s=open(p).read()
    s=s.replace('NOTE = "# Findings\\n\\n> The note.\\n> Security review: skipped, a test\\n"','NOTE = (\n    "# Findings\\n\\n> The note.\\n> Security review: skipped, a test\\n"\n    "> Docs review: skipped, a test\\n"\n)')
    s=s.replace('    root = tmp_path / "repo"\n    _write(root / "README.md"','    root = tmp_path / sensitive.strip("/") / "repo"\n    _write(root / "README.md"')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_ship_rounds.py 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_ship_rounds.py::test_every_question_head_offers_two_to_four_options_yes_first[wound-down-all]
    FAILED tests/test_ship_rounds.py::test_the_question_command_reads_the_review_rounds_from_the_marker
    29 failed, 2 passed in 12.66s

### Call 18

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''def _write_ship_marker(root: Path, change: str, step: str) -> None:
        """Write change `change`'s ship marker at `step`, whole, through a temporary file. Never a
        failure: a marker that can't be written leaves the card to its own rules."""
        path = _ship_marker_path(root, change)
        if path is None:
            return
        since = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        with suppress(OSError):
            tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
            data = {"change": change, "step": step, "since": since}
    '''
    new='''def _read_ship_marker(root: Path, change: str) -> dict:
        """Change `change`'s ship marker as it stands, or `{}` when there is none or it won't read."""
        path = _ship_marker_path(root, change)
        try:
            data = json.loads(path.read_text(encoding="utf-8")) if path else {}
        except (OSError, ValueError):
            return {}
        return data if isinstance(data, dict) else {}


    def _write_ship_marker(
        root: Path, change: str, step: str, reviews: list[dict] | None = None
    ) -> None:
        """Write change `change`'s ship marker at `step`, whole, through a temporary file, with its
        review rounds (`reviews`, 251), the ones it already holds when none are given, so every step
        but `findings --shipping` keeps them. Never a failure: a marker that can't be written leaves
        the card to its own rules."""
        path = _ship_marker_path(root, change)
        if path is None:
            return
        since = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        if reviews is None:
            kept = _read_ship_marker(root, change).get("reviews")
            reviews = kept if isinstance(kept, list) else None
        with suppress(OSError):
            tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
            data: dict = {"change": change, "step": step, "since": since}
            if reviews:
                data["reviews"] = reviews
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    grep -n "^def work_rel\|^def change_dirs\|difflib" scripts/sdlc.py | head; grep -n "^    return {\"step\": step, \"since\": since}" scripts/sdlc.py
Exit: 0
Output:
    879:def work_rel(root: Path) -> str:
    924:def change_dirs(root: Path) -> list[Path]:
    5515:    return {"step": step, "since": since}

### Call 20

Command:
    cat > /tmp/rounds_251.py <<'EOF'


    # Ship's review rounds (251): each `findings --shipping`, the step that follows a review, records
    # the round in the change's ship marker (`reviews`), so a fix round's fresh review reads only what
    # changed since the last one (`fix_scope()`), and ship's question stops recommending another fix
    # round once one raises only Nits, or at `SHIP_ROUNDS` (`_question_head()`). On a deep diff a round
    # keeps each path's content as an unreferenced blob in the object store (`hash-object -w`), never a
    # stash or a commit: `git gc` prunes them in its own time, and a scope then falls back to full.
    SHIP_ROUNDS = 3
    SHIP_STAMP = "%Y-%m-%dT%H:%M:%SZ"


    def _git_input(root: Path, text: str, *args: str) -> str | None:
        """stdout of a git command run in `root` with `text` on its stdin, or None when it fails."""
        try:
            out = subprocess.run(
                ["git", "-C", str(root), *args], input=text, capture_output=True,
                encoding="utf-8", check=True,
            )  # fmt: skip
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None
        return out.stdout


    def _round_paths(root: Path, path: Path) -> list[str] | None:
        """Every path change `path`'s diff against the base branch touches, both sides of a rename,
        its own findings.md left out: what a review round reads. None with no merge base."""
        rows = _diff_rows(root, path)
        if rows is None:
            return None
        own = (path / FINDINGS).relative_to(checkout_of(path)).as_posix()
        paths = dict.fromkeys(p for _, p_, to in rows for p in (p_, to) if p and p != own)
        return sorted(paths)


    def _content_keys(checkout: Path, paths: list[str], write: bool = False) -> dict | None:
        """Each path's blob id as its content stands in `checkout`, None for one that is no file;
        written to the object store only with `write`. None when git fails."""
        keys: dict = dict.fromkeys(paths)
        files = [p for p in paths if (checkout / p).is_file()]
        if not files:
            return keys
        args = ["hash-object", *(["-w"] if write else []), "--stdin-paths"]
        out = _git_input(checkout, "".join(f"{p}\n" for p in files), *args)
        ids = (out or "").split()
        if len(ids) != len(files):
            return None
        keys.update(zip(files, ids, strict=True))
        return keys


    def review_rounds_of(root: Path, change: str, now: float | None = None) -> list[dict]:
        """Change `change`'s review rounds from its ship marker, in order; none when there are none,
        they won't read, or the last is `SHIP_STALE` old or more, or dated ahead of `now` (R4)."""
        rounds = _read_ship_marker(root, change).get("reviews")
        if not isinstance(rounds, list) or not rounds:
            return []
        rounds = [r for r in rounds if isinstance(r, dict)]
        try:
            at = datetime.strptime(rounds[-1]["at"], SHIP_STAMP).replace(tzinfo=UTC).timestamp()
        except (IndexError, KeyError, TypeError, ValueError):
            return []
        if not 0 <= (time.time() if now is None else now) - at < SHIP_STALE:
            return []
        return rounds


    def _blobs_gone(checkout: Path, blobs: dict) -> bool:
        """Whether any blob id in `blobs` is missing from the object store, read-only."""
        ids = [b for b in blobs.values() if b]
        if not ids:
            return False
        out = _git_input(checkout, "".join(f"{b}\n" for b in ids), "cat-file", "--batch-check")
        return out is None or any(line.endswith(" missing") for line in out.splitlines())


    def _texts(old: bytes, new: bytes) -> tuple[str, str] | None:
        """Both sides as text, or None when either holds a NUL or isn't UTF-8."""
        try:
            if b"\0" in old or b"\0" in new:
                return None
            return old.decode("utf-8"), new.decode("utf-8")
        except UnicodeDecodeError:
            return None


    def _fix_diff(checkout: Path, paths: list[str], blobs: dict) -> str:
        """A unified diff from each path's blob in `blobs` to its file now, read-only: `Binary <path>
        changed` for a side that isn't text."""
        parts = []
        for p in paths:
            old = b""
            if blobs.get(p):
                with suppress(subprocess.CalledProcessError, FileNotFoundError):
                    old = subprocess.run(
                        ["git", "-C", str(checkout), "cat-file", "blob", blobs[p]],
                        capture_output=True, check=True,
                    ).stdout  # fmt: skip
            file = checkout / p
            new = file.read_bytes() if file.is_file() else b""
            texts = _texts(old, new)
            if texts is None:
                parts.append(f"Binary {p} changed\n")
                continue
            lines = difflib.unified_diff(
                texts[0].splitlines(keepends=True), texts[1].splitlines(keepends=True),
                f"a/{p}" if blobs.get(p) else "/dev/null", f"b/{p}" if file.is_file() else "/dev/null",
            )  # fmt: skip
            parts.append("".join(line if line.endswith("\n") else f"{line}\n" for line in lines))
        return "".join(parts)


    def fix_scope(root: Path, path: Path) -> dict:
        """What change `path`'s next fresh review reads (251 R5–R7), for `preflight --fixes`: `fixes`,
        with the diff since the last round and the findings it answers, when that round kept its
        content and the fixes touch only paths an earlier round read; else `full`, `why` saying which
        case. Writes nothing: `hash-object` without `-w`, `cat-file` to read."""
        checkout = checkout_of(path)
        rounds = review_rounds_of(root, path.name)
        last = rounds[-1] if rounds else {}
        n = len(rounds)
        out: dict = {"round": n + 1, "scope": "full", "why": None, "since": n or None, "paths": [],
                     "new_paths": [], "answers": list(last.get("answered") or []), "diff": ""}  # fmt: skip
        blobs = last.get("blobs")
        candidates = _round_paths(root, path)
        if not rounds:
            out["why"] = "no review round is recorded (round 1, a stale one, or no --shipping)"
        elif not isinstance(blobs, dict):
            out["why"] = f"round {n}'s diff wasn't deep, so its content wasn't kept"
        elif (_git(checkout, "rev-parse", "HEAD") or "") != last.get("head"):
            out["why"] = f"HEAD moved since round {n}: a rebase or a commit"
        elif _blobs_gone(checkout, blobs):
            out["why"] = f"a blob round {n} kept is gone from the object store"
        elif candidates is None:
            out["why"] = "no merge base with the base branch"
        else:
            union = sorted(set(blobs) | set(candidates))
            keys = _content_keys(checkout, union)
            if keys is None:
                out["why"] = "git couldn't hash the diff's paths"
                return out
            changed = [p for p in union if keys[p] != blobs.get(p)]
            read = {p for r in rounds for p in (r.get("read") or [])}
            new = [p for p in changed if p not in read]
            out["paths"] = changed
            if new:
                out["new_paths"] = new
                out["why"] = f"the fixes touch {_and(new)}, which no earlier round read"
            else:
                out["scope"] = "fixes"
                out["why"] = f"the fixes since round {n} touch only paths an earlier round read"
                out["diff"] = _fix_diff(checkout, changed, blobs)
        return out


    def record_review_round(root: Path, path: Path) -> None:
        """Record change `path`'s review round in its ship marker (251 R1, R2, R6), for `findings
        --shipping`: a tree that differs only in findings.md is the same round read again, its
        `through` and `answered` brought up to date; any other is the next round, which reads every
        path of the diff, or only its fixes' paths when `fix_scope()` scopes it to them. On a deep diff
        it keeps each path's content as a blob. Never a failure."""
        checkout = checkout_of(path)
        candidates = _round_paths(root, path)
        keys = _content_keys(checkout, candidates) if candidates is not None else None
        if keys is None:
            return
        key = hashlib.sha1(json.dumps(keys, sort_keys=True).encode("utf-8")).hexdigest()
        entries = findings_entries(path)["entries"]
        through = max((_finding_number(e["id"]) or 0 for e in entries), default=0)
        answered = [e["id"] for e in entries if e["disposition"] in ("open", "fix")]
        rounds = review_rounds_of(root, path.name)
        if rounds and rounds[-1].get("key") == key:
            rounds[-1].update(through=through, answered=answered)
        else:
            scope = fix_scope(root, path)
            read = scope["paths"] if scope["scope"] == "fixes" else candidates
            entry = {"round": len(rounds) + 1, "at": datetime.now(UTC).strftime(SHIP_STAMP),
                     "head": _git(checkout, "rev-parse", "HEAD"), "key": key, "through": through,
                     "answered": answered, "read": sorted(read)}  # fmt: skip
            if (_risk_report(root, path) or {}).get("deep"):
                blobs = _content_keys(checkout, candidates, write=True)
                if blobs is not None:
                    entry["blobs"] = blobs
            rounds.append(entry)
        _write_ship_marker(root, path.name, "review", rounds)


    def _record_round(root: Path, ident: str) -> None:
        """`record_review_round()` for the change `ident` names, once it names exactly one; prints
        nothing, so `findings`' output is the same with `--shipping` or without."""
        with suppress(OSError):
            found = [p for p in change_dirs(root) if names_change(p.name, ident)]
            if len(found) == 1:
                record_review_round(root, found[0])


    def question_rounds(rounds: list[dict], entries: list[dict]) -> dict | None:
        """What ship's question needs of the review rounds (R10): the last round's number, and
        whether no finding numbered above the round before's `through` is Important. None with no
        rounds."""
        if not rounds:
            return None
        before = rounds[-2].get("through") or 0 if len(rounds) > 1 else 0
        raised = [e for e in entries if (_finding_number(e["id"]) or 0) > before]
        return {"round": len(rounds), "no_important": all(e["rank"] != "important" for e in raised)}
    EOF
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    anchor='    return {"step": step, "since": since}\n'
    assert s.count(anchor)==1
    s=s.replace(anchor, anchor+open('/tmp/rounds_251.py').read())
    s=s.replace("import argparse\nimport fnmatch\n","import argparse\nimport difflib\nimport fnmatch\n")
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 21

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('before = rounds[-2].get("through") or 0 if len(rounds) > 1 else 0','before = (rounds[-2].get("through") or 0) if len(rounds) > 1 else 0')
    rep('''def _question_head(findings: list[dict]) -> tuple[str, list[str], bool]:
        """How ship's question opens, its options, and whether a yes commits, from the change's
        findings: ship's recommendation leads, and `yes` takes it. Findings still `open` are fixed and
        reviewed again before any commit; ones proposed `fix` are fixed inside the yes, then committed.
        `fix all N first` is offered when more could be fixed than ship recommends: every finding not
        already `fixed`, dismissed `wrong` or `intentional`, or pre-existing."""''','''def _question_head(
        findings: list[dict], rounds: dict | None = None
    ) -> tuple[str, list[str], bool]:
        """How ship's question opens, its options, and whether a yes commits, from the change's
        findings: ship's recommendation leads, and `yes` takes it. Findings still `open` are fixed and
        reviewed again before any commit; ones proposed `fix` are fixed inside the yes, then committed.
        `fix all N first` is offered when more could be fixed than ship recommends: every finding not
        already `fixed`, dismissed `wrong` or `intentional`, or pre-existing. From review round 2
        (`rounds`, `question_rounds()`), when every `fix` finding is a Nit and the round raised no
        Important or is `SHIP_ROUNDS` or later, it winds down (251 R10): `yes` commits, filing them as
        nits, and `fix <ids> first` fixes them and asks again."""''')
    rep('''        ids = _and([e["id"] for e in fix])
            unfixed = (''','''        ids = _and([e["id"] for e in fix])
            nits = "a nit" if len(fix) == 1 else "nits"
            if (
                all(e["rank"] == "nit" for e in fix)
                and rounds
                and rounds["round"] >= 2
                and (rounds["no_important"] or rounds["round"] >= SHIP_ROUNDS)
            ):
                return (
                    f"Commit this after review round {rounds['round']}, filing {ids} as {nits}",
                    ["yes", f"fix {ids} first", *fix_all, "edit the message"],
                    True,
                )
            unfixed = (''')
    rep('''            [f"commit without fixing, recording {ids} as {'a nit' if len(fix) == 1 else 'nits'}"]''','''            [f"commit without fixing, recording {ids} as {nits}"]''')
    rep('''    ci: dict | None = None,
    ) -> tuple[str | None, str | None]:''','''    ci: dict | None = None,
        rounds: dict | None = None,
    ) -> tuple[str | None, str | None]:''')
    rep('''    `findings` (`_question_head()`). A question''','''    `findings` and the review `rounds` (`_question_head()`). A question''')
    rep('''    lead, options, commits = _question_head(findings or [])''','''    lead, options, commits = _question_head(findings or [], rounds)''')
    rep('''    what its diff touches and CI on the base's tip (`base_ci()`), which the script reads itself so
        the skill can't leave a sensitive path, a red base or a recommended fix out. Writes no
        artifact, only the CI cache."""''','''    what its diff touches, CI on the base's tip (`base_ci()`) and the review rounds in its ship
        marker (`review_rounds_of()`), which the script reads itself so the skill can't leave a
        sensitive path, a red base, a recommended fix or a round out. Writes no artifact, only the CI
        cache."""''')
    rep('''        found["cases"], conflicts_resolved(path), passes, base_ci(home, cfg, CI_FRESH),
        )  # fmt: skip''','''        found["cases"], conflicts_resolved(path), passes, base_ci(home, cfg, CI_FRESH),
            question_rounds(review_rounds_of(root, path.name), found["entries"]),
        )  # fmt: skip''')
    rep('''    if args.shipping:
            _mark_shipping(root, args.id, "review")
        return cmd_findings(root, args.id)''','''    if args.shipping:
            _mark_shipping(root, args.id, "review")
            _record_round(root, args.id)
        return cmd_findings(root, args.id)''')
    rep('''    arg("--question", action="store_true", help="print ship's WAIT question instead, from:"),''','''    arg("--fixes", action="store_true", help="print what the next fresh review reads instead"),
        arg("--question", action="store_true", help="print ship's WAIT question instead, from:"),''')
    rep('''def cli_preflight(root: Path, home: Path, args) -> int:
        if args.question and args.preview:
            print(
                "⚠  preflight: --question and --preview are two outputs: run each on its own.",
                file=sys.stderr,
            )
            return 1''','''def cli_preflight(root: Path, home: Path, args) -> int:
        outputs = [f"--{name}" for name in ("fixes", "question", "preview") if getattr(args, name)]
        if len(outputs) > 1:
            print(
                f"⚠  preflight: {' and '.join(outputs)} are separate outputs: run each on its own.",
                file=sys.stderr,
            )
            return 1''')
    rep('''        _mark_shipping(root, args.id, "asking" if args.question or args.preview else "gate")''','''        step = "review" if args.fixes else "gate"
            _mark_shipping(root, args.id, "asking" if args.question or args.preview else step)''')
    rep('''            f"⚠  preflight: {', '.join(given)} only word ship's question; add --question.",
                file=sys.stderr,
            )
            return 1
        return cmd_preflight(root, args.id)''','''            f"⚠  preflight: {', '.join(given)} only word ship's question; add --question.",
                file=sys.stderr,
            )
            return 1
        if args.fixes:
            return cmd_fixes(root, args.id)
        return cmd_preflight(root, args.id)


    def cmd_fixes(root: Path, ident: str) -> int:
        """Print what a change's next fresh review reads (`fix_scope()`), as JSON, for ship's
        `fresh.md`. Writes nothing."""
        path = _one_change(root, ident)
        if path is None:
            return 1
        print(json.dumps(fix_scope(root, path), indent=2, ensure_ascii=False))
        return 0''')
    open(p,'w').write(s)
    EOF
    grep -rn "are two outputs" tests | head
Exit: 0
Output:
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 22

Command:
    grep -rn "two outputs" --include=*.md --include=*.py . | grep -v "^./.claude" | head; uv run --group dev pytest -q tests/test_ship_rounds.py 2>&1 | tail -15
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................                                          [100%]
    31 passed in 17.35s

### Call 23

Command:
    grep -rn "two outputs" scripts skills docs tests; python3 - <<'EOF'
    p='tests/test_ship_marker.py'
    s=open(p).read()
    old='''    assert set(data) == {"change", "step", "since"}
    '''
    new='''    # `findings --shipping` also records the review round (251 R1).
        rounds = {"reviews"} if argv[0] == "findings" else set()
        assert set(data) == {"change", "step", "since"} | rounds
    '''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''    (["preflight", "001", "--preview"], "asking"),
    ]''','''    (["preflight", "001", "--preview"], "asking"),
        (["preflight", "001", "--fixes"], "review"),
    ]''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_ship_marker.py tests/test_preflight.py tests/test_findings.py tests/test_board.py 2>&1 | tail -5
Exit: 0
Output:
    Command did not complete within its 120s timeout and was moved to the background (ID: bw8nd2r4p). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-251-ship-rereview-reads-fixes/c4

### Call 24

Command:
    python3 - <<'EOF'
    p='skills/ship/fresh.md'
    s=open(p).read()
    old='''**A fresh-context review too,** after your own passes. Spawn the plugin's reviewer with the `Agent`
    tool, `subagent_type: "sdlc:reviewer"`, and a prompt holding only the diff (`git diff HEAD`, the
    untracked files' paths with it), the change's folder, and the paths of `docs.review.guide` and
    `docs.review`: nothing of this session's reasoning, which is what it is there to be free of. It'''
    new='''**A fresh-context review too,** after your own passes. First ask the script what it reads:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py preflight <NNN> --fixes --shipping
    ```

    On `scope: full` (round 1, or `why` says why not), spawn the plugin's reviewer with the `Agent`
    tool, `subagent_type: "sdlc:reviewer"`, and a prompt holding only the diff (`git diff HEAD`, the
    untracked files' paths with it), the change's folder, and the paths of `docs.review.guide` and
    `docs.review`. On `scope: fixes`, a fix round whose fixes touch only paths an earlier round read,
    its prompt holds instead the printed `diff`, the `findings.md` section of each id in `answers`,
    the change's folder and the review docs' paths, and asks whether those findings are fixed and what
    the fix itself broke: a fault only in lines that diff adds or changes, or newly reaches. Either
    way, nothing of this session's reasoning, which is what it is there to be free of. It'''
    assert old in s
    s=s.replace(old,new)
    old2='''fresh finding. On a deep diff the file's note always says which happened: `Fresh review: ran`, or,'''
    new2='''fresh finding. On a deep diff the file's note always says which happened: `Fresh review: ran`
    (`Fresh review: ran, on the fixes since round <since>` on a `fixes` round), or,'''
    assert old2 in s
    s=s.replace(old2,new2)
    open(p,'w').write(s)
    EOF
    cat skills/ship/fresh.md | tail -12
Exit: 0
Output:
    the fix itself broke: a fault only in lines that diff adds or changes, or newly reaches. Either
    way, nothing of this session's reasoning, which is what it is there to be free of. It
    reads and returns text; it writes nothing. Each finding it returns joins the file below with a
    `By: fresh` line. One your own passes confirm, or that you confirm now by reading its evidence,
    takes the disposition you'd propose for any finding; one you can't confirm is proposed `wrong`,
    with a `Reason:` saying why, for the person to overturn. Never drop one: the person sees every
    fresh finding. On a deep diff the file's note always says which happened: `Fresh review: ran`
    (`Fresh review: ran, on the fixes since round <since>` on a `fixes` round), or,
    **when the reviewer can't run** (no `Agent` tool here, or the run fails), `Fresh review: skipped,
    <why>`, said in Step 4 too. The script reads that line: the question names a skip, and `sdlc.py
    ship` refuses a deep diff whose note says neither, so it never lands with its fresh review
    silently missing.

### Call 25

Command:
    python3 - <<'EOF'
    p='skills/ship/SKILL.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''With nothing proposed `fix`, it opens `Commit this, …`. With a finding still `open`, it offers no
    commit: `Fix F1 and F2, then review again? (yes / fix all 3 first / edit the findings)`. `fix all N
    first` appears only when more findings could be fixed than you recommend, and `commit without
    fixing` only when every `fix` finding is a Nit. A refusal names an issue left out, given twice, or''','''With nothing proposed `fix`, it opens `Commit this, …`. With a finding still `open`, it offers no
    commit: `Fix F1 and F2, then review again? (yes / fix all 3 first / edit the findings)`. `fix all N
    first` appears only when more findings could be fixed than you recommend, and `commit without
    fixing` only when every `fix` finding is a Nit. From review round 2 (the script counts rounds), when every `fix` finding is a Nit and the round raised no Important, or at round 3, it winds down: `Commit this after review round 2, filing F5 as a nit, …? (yes / fix F5 first / edit the message)`. A refusal names an issue left out, given twice, or''')
    rep('''- **`yes` to `Fix …, then review again`, or `fix all N first`:** make the fixes (every finding the''','''- **`yes` to `Fix …, then review again`, `fix <ids> first` or `fix all N first`:** make the fixes (every finding the''')
    rep('''- **`commit without fixing`:** each `fix` finding becomes `recorded`, its `[nit]` entry as shown,''','''- **`commit without fixing`, or `yes` to `Commit this after review round …`:** each `fix` finding becomes `recorded`, its `[nit]` entry as shown,''')
    rep('''**After a yes to `Fix …, then commit this`, fix first.** Make each `Fix:` change exactly as its line''','''**After a yes to `Fix …, then commit this`, fix first** (`fix <ids> first` fixes and asks again, Step 5). Make each `Fix:` change exactly as its line''')
    open(p,'w').write(s)
    EOF
    wc -l skills/ship/SKILL.md
Exit: 0
Output:
         483 skills/ship/SKILL.md

### Call 26

Command:
    python3 - <<'EOF'
    p='skills/ship/SKILL.md'
    s=open(p).read()
    old='''A `problems` entry is a section Step 3 wrote wrong: fix the file and run it again. Open with its
    `counts`'''
    new='''A `problems` entry is a section Step 3 wrote wrong: fix the file and run it again. Open with which review round this is, from round 2, then its
    `counts`'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    wc -l skills/ship/SKILL.md; cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-251-ship-rereview-reads-fixes/c4922e76-532d-4b26-a8b1-2c0c1a3b117b/tasks/bw8nd2r4p.output | tail -5
Exit: 0
Output:
         483 skills/ship/SKILL.md

### Call 27

Command:
    python3 - <<'EOF'
    p='skills/ship/SKILL.md'
    s=open(p).read()
    new='''A `problems` entry is a section Step 3 wrote wrong: fix the file and run it again. Open with its
    `counts`'''
    old='''A `problems` entry is a section Step 3 wrote wrong: fix the file and run it again. Open with which review round this is, from round 2, then its
    `counts`'''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     scripts/sdlc.py           | 291 +++++++++++++++++++++++++++++++++++++++++++---
     skills/ship/SKILL.md      |   8 +-
     skills/ship/fresh.md      |  17 ++-
     tests/test_ship_marker.py |   5 +-
     4 files changed, 298 insertions(+), 23 deletions(-)

### Call 28

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p).read()
    anchor='''def test_intent_carries_an_entry_s_issues_onto_closes() -> None:'''
    new='''def test_ship_s_fresh_review_reads_the_fix_diff_the_script_scopes() -> None:
        """251 R15: the fresh review asks `preflight --fixes` what it reads, a `fixes` round's prompt
        holds the fix diff and the findings it answers, and its note line says so; Step 5 shows the
        wound-down lead, and Steps 5 and 6 say `fix <ids> first` fixes and asks again."""
        fresh = " ".join((ROOT / "skills" / "ship" / "fresh.md").read_text(encoding="utf-8").split())
        assert "sdlc.py preflight <NNN> --fixes --shipping" in fresh
        assert fresh.index("--fixes --shipping") < fresh.index('"sdlc:reviewer"')
        assert "On `scope: fixes`" in fresh and "the printed `diff`" in fresh
        assert "each id in `answers`" in fresh
        assert "`Fresh review: ran, on the fixes since round <since>`" in fresh
        steps = {k: " ".join(v.split()) for k, v in _steps("ship").items()}
        assert "Commit this after review round 2, filing F5 as a nit" in steps["5"]
        assert "(yes / fix F5 first / edit the message)" in steps["5"]
        assert "`fix <ids> first` or `fix all N first`:** make the fixes" in steps["5"]
        assert "`fix <ids> first` fixes and asks again" in steps["6"]


    ''' + anchor
    assert s.count(anchor)==1
    s=s.replace(anchor,new)
    open(p,'w').write(s)
    p='tests/test_modules.py'
    s=open(p).read()
    old='''    assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates
    '''
    new='''    assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates
        # 251 R17: the marker also holds ship's review rounds, and a deep diff's blobs are said.
        assert "review rounds" in updates and "hash-object -w" in updates
    '''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''    """245 R19: AGENTS.md names the ship marker among the writes made with no WAIT, and''','''    """245 R19: AGENTS.md names the ship marker among the writes made with no WAIT (251 R17: with
        its review rounds), and''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read tests/test_skills.py::test_ship_s_fresh_review_reads_the_fix_diff_the_script_scopes 2>&1 | tail -4
Exit: 0
Output:
    tests/test_modules.py:992: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read
    1 failed, 1 passed in 0.83s
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 29

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    old='''by `ship`, read by `shipping_of()` for the board and `status`), are the three writes made with no
    WAIT outside the six above, since each is state like the main lock, not an artifact, and dirties
    no checkout.'''
    new='''by `ship`, read by `shipping_of()` for the board and `status`, and holding ship's review rounds,
    which `findings --shipping` records and `preflight --fixes` and the question read,
    `review_rounds_of()`), are the three writes made with no WAIT outside the six above, since each is
    state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes.'''
    assert s.count(old)==1, "nomatch"
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.03s

### Call 30

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''could be fixed than ship recommends, and fixes them all, then asks again; `commit without fixing`
    only when every `fix` finding is a nit.'''
    new='''could be fixed than ship recommends, and fixes them all, then asks again; `commit without fixing`
    only when every `fix` finding is a nit. Each `sdlc.py findings NNN --shipping` records the review
    round in ship's marker, so the loop ends: from round 2, when every `fix` finding is a nit and the
    round raised no important one, or from round 3 whatever it raised, the question winds down to
    `Commit this after review round 2, filing F5 as a nit, …? (yes / fix F5 first / edit the
    message)`. On a deep diff, a fix round's fresh review reads only the fixes since the last round and
    the findings they answer (`sdlc.py preflight NNN --fixes` prints them), and reads the whole diff
    again when a fix touches a path no earlier round read, when `HEAD` has moved, or when the last
    round's content is gone; its note line then reads `Fresh review: ran, on the fixes since round 1`.'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "preflight" docs/FEATURES.md docs/PROCESS.md | head
Exit: 0
Output:
    docs/PROCESS.md:43:  test --> ship["/sdlc:ship, stage: ship<br/>calls: config, preflight, vet, findings, base, resolve, ship, next-entry, sync<br/>checks: the gate, acceptance checks, review passes"]

### Call 31

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_ship_rounds.py tests/test_skills.py tests/test_modules.py tests/test_ship_marker.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_ship_rounds.py tests/test_skills.py tests/test_modules.py tests/test_ship_marker.py
Exit: 1
Output:
    5638 |     n = len(rounds)
    5639 |     out: dict = {"round": n + 1, "scope": "full", "why": None, "since": n or None, "paths": [],
    5640 |                  "new_paths": [], "answers": list(last.get("answered") or []), "diff": ""}  # fmt: skip
         |                                                                                                     ^^^
    5641 |     blobs = last.get("blobs")
    5642 |     candidates = _round_paths(root, path)
         |

    E501 Line too long (119 > 100)
        --> scripts/sdlc.py:8983:101
         |
    8981 |     (None, why) when the issues named don't partition its `closes:` line: ship asks about every
    8982 |     one, so the question never leaves one out. It opens with ship's recommendation from
    8983 |     `findings` and the review `rounds` (`_question_head()`). A question that commits has each clause only when its fact
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    8984 |     is: the sensitive paths the diff touches, a red CI on the base's tip (`ci`, `base_ci()`'s
    8985 |     reading), the files a conflict with the base was resolved in
         |

    Found 2 errors.

### Call 32

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    out: dict = {"round": n + 1, "scope": "full", "why": None, "since": n or None, "paths": [],
                     "new_paths": [], "answers": list(last.get("answered") or []), "diff": ""}  # fmt: skip''','''    answers = list(last.get("answered") or [])
        out: dict = {"round": n + 1, "scope": "full", "why": None, "since": n or None, "paths": [],
                     "new_paths": [], "answers": answers, "diff": ""}  # fmt: skip''')
    rep('''    `findings` and the review `rounds` (`_question_head()`). A question that commits has each clause only when its fact
        is: the sensitive''','''    `findings` and the review `rounds` (`_question_head()`). A question that commits has each
        clause only when its fact is: the sensitive''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts/sdlc.py tests/test_ship_rounds.py tests/test_skills.py tests/test_modules.py tests/test_ship_marker.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_ship_rounds.py tests/test_skills.py tests/test_modules.py tests/test_ship_marker.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (119 > 100)
        --> scripts/sdlc.py:8985:101
         |
    8983 |     one, so the question never leaves one out. It opens with ship's recommendation from
    8984 |     `findings` and the review `rounds` (`_question_head()`). A question that commits has each
    8985 |     clause only when its fact is: the sensitive paths the diff touches, a red CI on the base's tip (`ci`, `base_ci()`'s
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    8986 |     reading), the files a conflict with the base was resolved in
    8987 |     (`conflicts`, from the change's conflicts.md), a fresh review that didn't run (`fresh`, from
         |

    Found 1 error.

### Call 33

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    clause only when its fact is: the sensitive paths the diff touches, a red CI on the base's tip (`ci`, `base_ci()`'s
        reading), the files'''
    new='''    clause only when its fact is: the sensitive paths the diff touches, a red CI on the base's
        tip (`ci`, `base_ci()`'s reading), the files'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts/sdlc.py tests/test_ship_rounds.py tests/test_skills.py tests/test_modules.py tests/test_ship_marker.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_ship_rounds.py tests/test_skills.py tests/test_modules.py tests/test_ship_marker.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unformatted: File would be reformatted
        --> scripts/sdlc.py:8895:20
         |
    8894 |
         - def _question_head(
         -     findings: list[dict], rounds: dict | None = None
         - ) -> tuple[str, list[str], bool]:
    8895 + def _question_head(findings: list[dict], rounds: dict | None = None) -> tuple[str, list[str], bool]:
    8896 |     """How ship's question opens, its options, and whether a yes commits, from the change's
         |

    1 file would be reformatted, 4 files already formatted

### Call 34

Command:
    uv run --group dev ruff format scripts/sdlc.py && git diff --stat && uv run --group dev ruff check scripts/sdlc.py tests/test_ship_rounds.py tests/test_skills.py tests/test_modules.py tests/test_ship_marker.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_ship_rounds.py tests/test_skills.py tests/test_modules.py tests/test_ship_marker.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted
     AGENTS.md                 |   8 +-
     docs/REFERENCE.md         |   9 +-
     scripts/sdlc.py           | 294 +++++++++++++++++++++++++++++++++++++++++++---
     skills/ship/SKILL.md      |   8 +-
     skills/ship/fresh.md      |  17 ++-
     tests/test_modules.py     |   5 +-
     tests/test_ship_marker.py |   5 +-
     tests/test_skills.py      |  17 +++
     8 files changed, 333 insertions(+), 30 deletions(-)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    5 files already formatted
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 35

Command:
    uv run --group dev pytest -q -n 4 tests/test_ship_rounds.py tests/test_ship_marker.py tests/test_preflight.py tests/test_findings.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -5
Exit: 0
Output:
    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [2...
    1 failed, 878 passed in 51.46s

### Call 36

Command:
    awk 'length > 100 {print NR": "length}' AGENTS.md
Exit: 0
Output:
    12: 103
    252: 149

### Call 37

Command:
    git show HEAD:AGENTS.md | awk 'length > 100 {print NR": "length}'; sed -n 12p AGENTS.md; sed -n 252p AGENTS.md; sed -n 330,340p tests/test_feature_map.py
Exit: 0
Output:
    12: 103
    stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. `status` reads only the update cache (`update_nudge()`),
            "the note the exemption names is gone: drop the exemption"
        )


    def test_agents_md_fits_100_columns() -> None:
        """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
        lines = _text(ROOT / "AGENTS.md").splitlines()
        assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []

### Call 38

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    old="keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. `status` reads only the update cache (`update_nudge()`),\n"
    assert s.count(old)==1
    s=s.replace(old,"keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes.\n`status` reads only the update cache (`update_nudge()`),\n")
    open(p,'w').write(s)
    EOF
    sed -n 244,256p AGENTS.md; uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read 2>&1 | tail -2
Exit: 0
Output:
    `sdlc-update.json` in the git common dir (`UPDATE_CACHE`). That cache and the base branch's CI
    reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), and
    ship's marker of the step a ship by hand is at, `sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`,
    written by `base`, `resolve`, `preflight`, `accept` and `findings` only with `--shipping`, removed
    by `ship`, read by `shipping_of()` for the board and `status`, and holding ship's review rounds,
    which `findings --shipping` records and `preflight --fixes` and the question read,
    `review_rounds_of()`), are the three writes made with no WAIT outside the six above, since each is
    state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes.
    `status` reads only the update cache (`update_nudge()`),
    and reaches the tracker for CI at most once in `CI_EVERY` per tip; a copy read in place
    (`in_place()`, its root has `.git`) is never checked or told. `update` writes and reaches the
    network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script
    ...........                                                              [100%]
    11 passed in 0.59s

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 251 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 40

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 251
Exit: 0
Output:
    251-ship-rereview-reads-fixes: waiting for a gate slot (1 of 1 in use)
    Command did not complete within its 600s timeout and was moved to the background (ID: bqbyatbdg). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-251-ship-rereview-reads-fixes/c4

### Call 41

Command:
    cat check.sh | head -30
Exit: 0
Output:
    #!/usr/bin/env bash
    # Everything that says whether this plugin is correct. Fail-fast: a step that fails stops the rest,
    # so a green finish means every step ran and passed.
    set -euo pipefail
    cd "$(dirname "$0")"

    uv run --quiet --group dev ruff check .
    uv run --quiet --group dev ruff format --check .
    # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
    # tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
    # the share of the machine a gate gives in `SDLC_CPUS`, else one per core. The summary's `skipped`
    # count is expected: the pairs of board states that can't overlap, and the `browser` tests on a
    # machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}"
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory

### Call 42

Command:
    uv run --group dev pytest -q -n 4 tests/test_ship_rounds.py tests/test_ship_marker.py tests/test_preflight.py tests/test_findings.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_board.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 16%]
    ........................................................................ [ 22%]
    ........................................................................ [ 28%]
    ........................................................................ [ 33%]
    ........................................................................ [ 39%]
    ........................................................................ [ 45%]
    ........................................................................ [ 50%]
    ........................................................................ [ 56%]
    ........................................................................ [ 62%]
    ........................................................................ [ 67%]
    ...s.sssssss...................s............................s........... [ 73%]
    ..............sssssss.............sssss........s......s.....s....s...s.. [ 79%]
    ..............................................................ss........ [ 84%]
    ........................................................................ [ 90%]
    ........................................................................ [ 96%]
    ..................................................                       [100%]
    1245 passed, 29 skipped in 57.65s

### Call 43

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    356 files already formatted

### Call 44

Command:
    cat >> .sdlc/work/251-ship-rereview-reads-fixes/plan.md <<'EOF'

    ## As built

    - Each round also holds `key`, a SHA-1 of its paths' content ids (hashed without `-w`), so a
      reread is told from a new round on a diff that isn't deep too, where no `blobs` are kept.
    - `--fixes`, `--question` and `--preview` refuse each other in one message
      (`… are separate outputs: run each on its own`), the old two-way one widened.
    - Step 4 doesn't name the round: no command Step 4 runs prints it, and `findings`' output must
      stay the same with `--shipping` or without. The round shows in the wound-down question and in
      `preflight --fixes`' `round`.
    EOF
Exit: 0
Output:
    [This command modified 1 file you've previously read: .sdlc/work/251-ship-rereview-reads-fixes/plan.md. Call Read before editing.]

## Run 2

Session: c4922e76-532d-4b26-a8b1-2c0c1a3b117b
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed in 7.01s

