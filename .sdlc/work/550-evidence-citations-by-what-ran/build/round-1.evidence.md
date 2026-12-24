# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0a43b202-013f-4b33-acc9-156cd84d46a8
Task: build

### Call 1

Command:
    cd .sdlc/work/550-evidence-citations-by-what-ran && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; git log --oneline -3; git status --short
Exit: 75
Output:
    550-evidence-citations-by-what-ran: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py && grep -n "^def \|^class \|^[A-Z_]* = " plugins/factory/scripts/evidence.py; git grep -ln "evidence" -- plugins tests docs README.md
Exit: 0
Output:
    tests/test_findings.py
    tests/test_function_heat.py
    tests/test_holding.py
    tests/test_land.py
    tests/test_machine.py
    tests/test_modules.py
    tests/test_patch_lifecycle.py
    tests/test_patch_round.py
    tests/test_prompts.py
    tests/test_pull_review.py
    tests/test_readiness.py
    tests/test_records_ledger.py
    tests/test_retro.py
    tests/test_sdlc.py
    tests/test_short_questions.py
    tests/test_skills.py
    tests/test_train.py
    tests/test_unrun.py
    tests/test_windows.py
    tests/train_driver.py

### Call 3

Command:
    ls -R .sdlc/work/550-evidence-citations-by-what-ran
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md

    .sdlc/work/550-evidence-citations-by-what-ran/runs:
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 4

Command:
    wc -l tests/test_evidence_record.py tests/test_evidence.py; grep -n "^def \|^@pytest\|^class " tests/test_evidence_record.py
Exit: 0
Output:
    2473:@pytest.mark.portable
    2474:def test_a_quoted_non_ascii_space_is_part_of_its_word() -> None:
    2489:def test_a_citation_with_an_ansi_c_escape_matches_its_call(tmp_path) -> None:
    2521:@pytest.mark.portable
    2522:def test_an_ansi_c_word_splits_where_the_shell_does() -> None:
    2547:@pytest.mark.portable
    2548:def test_a_line_break_inside_a_call_stays_in_its_line() -> None:
    2571:def test_a_citation_of_a_line_separator_matches_its_call(tmp_path) -> None:
    2589:def _found(tmp_path, rel: str, reply: str, calls: list[dict], role: str = "builder"):
    2599:def _cites(*cited: str) -> str:
    2603:def test_a_never_ran_finding_agrees_with_its_problem(tmp_path) -> None:
    2645:@pytest.mark.parametrize(
    2664:def test_a_never_ran_citation_has_its_shape(tmp_path, shape, cited, ran) -> None:
    2675:@pytest.mark.portable
    2676:def test_the_shapes_are_the_factory_s() -> None:
    2699:def _chained(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    2703:def test_an_and_chain_is_read_as_its_commands(tmp_path) -> None:
    2760:@pytest.mark.parametrize(
    2772:def test_other_chains_still_never_ran(tmp_path, cited) -> None:
    2782:def test_a_copied_reply_s_chain_counts_as_run(tmp_path) -> None:

### Call 5

Command:
    git grep -nE "_home_walk|_home_run|_home_cd|_home_calls|_inside\(|_scratch\(|_undoubled|_copied\(|CITED_COPIED|CWD_RESET|record_runs|BARE_TMP|_own_checkout|_ran_in|_and_chain|_ran_as_cited|CD_MOVES_RE|LEADING_CD_RE|\bMOVES\b|_unsplit_run|_refused_why|_part_run|_expected_run|copied" -- plugins scripts tests docs AGENTS.md README.md ':!plugins/factory/scripts/evidence.py' ':!tests/test_evidence_record.py' | cut -c1-220
Exit: 0
Output:
    tests/test_retro.py:1056:    """The example is fenced: a scaffold copied as it is has nothing open to carry."""
    tests/test_retro.py:1717:    """Its example is quoted and fenced: copied as it is, it has nothing open to carry."""
    tests/test_round_gate.py:203:    """`check.sh`, copied into `tmp_path`, run with `args`, with stand-in `uv` and `claude` on
    tests/test_round_gate.py:290:def test_check_puts_the_suite_temp_files_under_sdlc_scratch(tmp_path: Path) -> None:
    tests/test_round_gate.py:300:def test_check_leaves_the_temp_folder_alone_without_sdlc_scratch(tmp_path: Path) -> None:
    tests/test_setup_lifecycle.py:3:A host owns the docs setup copied, so a newer plugin proposes rather than overwrites: `drift`
    tests/test_setup_lifecycle.py:5:default as copied, the host's text) to tell what the plugin changed from what the host did.
    tests/test_setup_lifecycle.py:83:    """A host set up with a health doc copied from the fake plugin's default, committed."""
    tests/test_setup_lifecycle.py:908:def test_a_current_record_runs_no_drift(repo: Path, plugin: Path, monkeypatch) -> None:
    tests/test_skills.py:2206:    assert "copied as `run-cases` printed it" in text
    tests/test_suite_shape.py:60:def _commit_in_scratch(root: Path) -> subprocess.CompletedProcess[str]:
    tests/test_suite_shape.py:90:    done = _commit_in_scratch(tmp_path / "isolated")
    tests/test_suite_shape.py:94:    signed = _commit_in_scratch(tmp_path / "global")
    tests/test_suite_shape.py:98:    signed = _commit_in_scratch(tmp_path / "system")
    tests/test_train.py:2998:    commit is never copied into the train's state: `train --run` stops, naming it, and closes
    tests/test_train.py:4975:def _ran_in_full(bb: Path, readings: list[dict]) -> None:
    tests/test_train.py:4988:    _ran_in_full(bb, readings)
    tests/test_train.py:5024:    _ran_in_full(bb, readings)
    tests/test_train_lifecycle.py:403:    record a reader asked below looks in. `_stands()` puts it in a train; copied for each reader."""
    tests/test_windows.py:441:    `—` copied that way is the byte 0x97, which the script's UTF-8 read then refuses."""

### Call 6

Command:
    cat plugins/factory/agents/builder.md | grep -n "" | sed -n '40,130p;330,420p'; grep -n "" plugins/factory/agents/resolver.md; cat plugins/factory/prompts/mend.md
Exit: 0
Output:
    ## no-decision

    Your reply holds no DECISION: line, so the script can't read your decision: it reads only a line that starts with DECISION: READY or DECISION: ESCALATE, never one run on after a sentence. Reply again, the whole reply, with one DECISION: lin

    ## confirm

    Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE, or give each default named a line i

    ## reason

    Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and neve

    ## risk

    Your decision escalates a look with no risk the script reads: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, each `- ESCALATED: look:` line followed straight away by its risk, ind

    ## arbitrate

    The script couldn't read your answers: ${problems}. Reply again, the whole reply, answering each change exactly once as plain text with no emphasis, `- KEPT: <role>: C<n>: <why>` or `- DROPPED: <role>: C<n>: <the change> — <why>`.

### Call 7

Command:
    grep -n "" plugins/factory/agents/reviewer-behaviour.md; git grep -ln "Your shell" -- plugins; wc -w plugins/factory/agents/*.md
Exit: 0
Output:
    plugins/factory/agents/reviewer-behaviour.md
    plugins/factory/agents/reviewer-code.md
    plugins/factory/agents/reviewer-docs.md
    plugins/factory/agents/reviewer-security.md
    plugins/factory/agents/reviewer-test.md
        2556 plugins/factory/agents/approver.md
        1006 plugins/factory/agents/arbiter.md
         749 plugins/factory/agents/autopilot-planner.md
        4306 plugins/factory/agents/builder.md
         404 plugins/factory/agents/intent-writer.md
        1176 plugins/factory/agents/resolver.md
        1844 plugins/factory/agents/reviewer-behaviour.md
        1967 plugins/factory/agents/reviewer-code.md
        1338 plugins/factory/agents/reviewer-docs.md
        1580 plugins/factory/agents/reviewer-security.md
        1851 plugins/factory/agents/reviewer-test.md
        1224 plugins/factory/agents/reviewer-ui.md
        1202 plugins/factory/agents/reviewer-ux.md
        1101 plugins/factory/agents/spec-writer.md
       22304 total

### Call 8

Command:
    grep -n "evidence\.\(CITED\|EVIDENCE\|READ\|record_runs\|citations_digest\|cited_commands\|_\)" plugins/factory/scripts/*.py; sed -n 9885,9960p plugins/factory/scripts/factory.py; sed -n 70,95p scripts/run_records.py; sed -n 285,345p tests/test_modules.py; sed -n 2765,2795p tests/test_modules.py
Exit: 0
Output:
        assert cut == forty + "\n… 1 more line in a/b.md"
        cut = mod._preview_cut(forty + "\nline 41\nline 42", None)
        assert cut == forty + "\n… 2 more lines, shown above"


    def test_the_evidence_marks_are_the_factorys() -> None:
        """305, 544: the marks the evidence check reads a session's own checkout and a scratch
        directory by are the ones `_placeholders()` writes."""
        factory = _load("factory_clone_mark", FACTORY_PY)
        assert factory.evidence.BARE_CLONE == factory.run_records.CLONE_MARK
        assert factory.evidence.BARE_TMP == factory.run_records.TMP_MARK


    def test_the_bands_figures_are_autopilots(tmp_path) -> None:
        """245 R13: the board's dollars are autopilot's own: `cost()` summed over the run's folder
        and its changes' is `run_usd()`."""
        records = _load("run_records_band", RECORDS_PY)
        factory = _load("factory_band_theirs", FACTORY_PY)
        main = tmp_path / "main"
        run = {"id": "20261204T010000Z", "changes": {

### Call 9

Command:
    sed -n 2120,2280p tests/test_factory_agent.py; echo ------; sed -n 2345,2560p tests/test_factory_agent.py; echo; echo -----; sed -n 5060,5110p tests/test_land.py
Exit: 0
Output:
        ]  # fmt: skip
        assert mended.read_text(encoding="utf-8") == "behaviour land-1\nbehaviour land-1 reask\n"


    @needs_uv
    def test_a_landing_mend_is_once_a_role_a_round(tmp_path, capsys, monkeypatch) -> None:
        """109 R3, R10: each role is mended once a landing round; a build round's mend and a
        landing's never use up each other's. An arbiter whose answers can't be read is resumed."""
        root, tree = _landing(tmp_path, capsys)
        folder = _folder(tree)
        reviews = folder / "reviews" / "land-1"
        (reviews / "behaviour.md").write_text("Ran it.\nVERDICT: CHANGES\n" + PASSED, "utf-8")
        _recorded(reviews / "behaviour.md")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "mended").write_text("behaviour 1\n", encoding="utf-8")
        (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
        calls = _replies(monkeypatch, "Ran it again.\nVERDICT: CHANGES\n" + PASSED)
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
        assert code == 0, "a build round's mend leaves the landing's"
        assert calls[0][-2:] == ["--resume", "s-b"], "the reviewer resumed to put its verdict first"

### Call 10

Command:
    git grep -nE "Your shell|unpiped|own call|response of its own|substitution|as you ran it|copied output|fenced block|cite" -- tests ':!tests/test_evidence_record.py' | cut -c1-230; ls tests/prompts | head -80; git grep -n "Run each command named again" | cut -c1-200
Exit: 0
Output:
    review-versions.txt
    review.txt
    rework-docs.txt
    rework-handed.txt
    rework-versions.txt
    rework.txt
    spec-autopilot.txt
    spec-nits.txt
    spec-notes.txt
    spec-recheck.txt
    spec-revise.txt
    spec-seed.txt
    spec-upgraded.txt
    plugins/factory/prompts/mend.md:10:The script can't accept your evidence: ${problems}. Run each command named again, unpiped and never inside a substitution, a subshell or a background job, and reply
    tests/prompts/land-mend-evidence.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the change was rebased onto main, with no conflict. Review its whole diff:
    tests/prompts/land-reask-evidence.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the change was rebased onto main, with no conflict. Review its whole diff
    tests/prompts/mend-behaviour.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review round 1. The script can't accept your evidence: reviews/round-1/behaviour.md: `npm test` has no
    tests/prompts/mend-builder.txt:1:The script can't accept your evidence: build/round-1.md: no evidence. Run each command named again, unpiped and never inside a substitution, a subshell or a background
    tests/prompts/patch-mend-builder.txt:1:The script can't accept your evidence: build/patch-1.md: `npm test` has no `exit:` line. Run each command named again, unpiped and never inside a substitution, a
    tests/prompts/reask-builder.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Your report for round 1, .sdlc/work/008-reopen-drafts/build/round-1.md, won't read even after you were

### Call 11

Command:
    sed -n 690,745p plugins/factory/README.md; git grep -nE "evidence\.py|cited|citation" -- plugins/factory/README.md plugins/factory/MACHINE.md plugins/factory/skills docs AGENTS.md .sdlc/*.md .sdlc/*.toml | cut -c1-260; sed -n 2425,2450p docs/REFERENCE.md
Exit: 0
Output:
    autopilot landed it while the person was away), or `shipped` (no line: shipped by hand), with
    `share`, auto over `n`; a ledger line autopilot answered (`→ decided by autopilot:`) is counted
    apart as `autopilot` in each of the ledger's counts, never as asked, kept or changed.
    `spurious_stops`: the mends, the one stop a run clears
    without the person, a build's (`build`) apart from a landing's (`landing`), the changes with any,
    and `per_change`; then `by_cause`, the mends by the cause the factory recorded for each in
    `runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    whose session ran none of what it repeats from the reply it replaced, a file read with Read cited
    as run, verdict or decision lines, an arbiter's unread answers and the rest), a mend with two causes
    counted under each and a mend recorded before causes were (no line) as `unknown`, and `by_role`,
    the same mends by the role mended; each commonest first. Then `never_ran`, the mends a citation
    never run stopped: `mends`, `by_role` (from `runs/mend-causes`, so a change from before counts
    too), `by_shape`, their refused citations by the shape the factory recorded for each in
    `runs/never-ran.jsonl` (`inside` a call the script kept whole, `pipe`, `chain`, `cd`, `alike` a
    command it ran with other arguments, `unseen` none of these, `other` a name it doesn't know),
    each commonest first, and `unshaped`, the never-run mends with no line there, as every mend from
    before the file was kept has. `looks`: `seen` (answered `seen`,
    the answer before 465), `checked` (words of the person's own), `accepted` (`accepted as built`),
    `filed` (`file as …`), `fixed` (`fix: …`), `open` and `autopilot` (a look autopilot answered
    before it stopped answering any), with `seen_share`, over every answer but `open` and

### Call 12

Command:
    git log --format=%H --diff-filter=D --name-only -- '*.evidence.md' | grep -c 'evidence.md$'; git log --format='%h %s' --diff-filter=D --name-only -- '*.evidence.md' | head -20; git log --format= --diff-filter=D --name-only -- '*runs/never-ran.jsonl' | sort -u | grep -c .; git merge-base HEAD main; git rev-parse HEAD; git ls-files '*.evidence.md'; cat .sdlc/factory.toml | head -60; which python3; python3 --version
Exit: 0
Output:
    enabled = true

    [ui]
    # The board over a scratch repo built from the fixture's copy, with a change in every state a card
    # can show, served by this checkout's own scripts/sdlc.py (tests/fixtures/board/serve.sh).
    serve = "sh tests/fixtures/board/serve.sh {fixture} {port}"
    fixture = "tests/fixtures/board/changes"
    paths = ["scripts/board.html", "scripts/board.py", "tests/fixtures/board/"]
    # The board fills in from /state.json after it loads: wait for its columns before the shot.
    shoot = "uvx --from playwright playwright screenshot --wait-for-selector '.col' --viewport-size '{width}, {height}' {url} {out}"

    [models]
    # A one-window trial, from the retrospective of 2026-11-20: the approver reads and decides without
    # editing, and on opus it cost $16.07 over 43 runs. One `approver` entry covers both depths. The
    # next retrospective judges it by the READY changes that escaped (a bug filed against a change the
    # approver passed) and the ESCALATEs the person found empty (answered with no change asked for):
    # no worse than this window's, and it stays; worse, and this table goes.
    approver = "sonnet"
    /opt/homebrew/anaconda3/bin/python3
    Python 3.9.18

### Call 13

Command:
    grep -n "def _own_folder\|def _placeholders\|def evidence_redact" -A32 plugins/factory/scripts/factory.py | head -130; cat .sdlc/work/550-evidence-citations-by-what-ran/runs/held.md | head -40; sed -n 300,335p tests/test_factory_depth.py; sed -n 1795,1850p tests/test_skills.py; sed -n 2045,2066p tests/test_skills.py
Exit: 0
Output:
    def test_what_runs_the_change_shows_its_evidence_and_never_runs_checks() -> None:
        """The builder and the behaviour check end every reply with `## Evidence`, `$` lines the
        script checks against the session (244 R12); the behaviour check reads checks.md and never
        runs it, since an agent may have written those commands and `accept` runs them only under a
        person's prompt."""
        builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
        assert "**End it with `## Evidence`:**" in builder and "no `exit:` line" in builder
        behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
        assert "## checks.md: read, never run" in behaviour
        assert "**Never run\nthem yourself**" in behaviour or "**Never run them yourself**" in behaviour
        assert "End with `## Evidence`" in behaviour and "[commands] check" in behaviour
        for prompt in (builder, behaviour):
            assert "exactly as you ran it" in " ".join(prompt.split()), "244 R12"
        assert "- PREEXISTING:" in behaviour and "never raise a settled point again" in behaviour
        build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
        stop = " ".join(build.split("**`stop`**")[1].split("## Step 4")[0].split())
        assert "is the one kind this run can mend itself,** once" in stop
        assert "a missing `## Evidence`" in stop and "a reviewer's verdict lines that disagree" in stop

### Call 14

Command:
    cat > .sdlc/work/550-evidence-citations-by-what-ran/plan.md <<'EOF'
    ---
    id: 550
    slug: evidence-citations-by-what-ran
    kind: plan
    created: 2026-12-24
    updated: 2026-12-24
    ---

    # 550 — The evidence check matches a citation by what ran, not by how it is worded · plan

    > Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
    > this — the value is that Claude read the codebase first. Copy the approved plan
    > from ~/.claude/plans/ and trim it to the sections below.

    ## Files to change

    - `plugins/factory/scripts/evidence.py`: the judge. Kept and reused as they are: `_split()`,
      `_still_open()`, `_heredoc_end()`, `_part_exit()`, `_piped()`, `_pipefail()`, `_flipped()`,
      `_cloned()`, `_refused()`, `_hook_refused()`, `_reads_a_file()`, the record's writer and reader.
      Rewritten: `_expected_run()` (one walk, latest call first, with `_part_run()`'s part match
      widened to several parts in a row), `_and_chain()` (as `_chain()`, the units of a `&&`, `;` or
      newline chain), `_unsplit_run()` (a command at a command's place inside a call kept whole),
      `_judged()` and `_never_ran_shape()` over them. Gone: the home, inside, scratch, undoubled,
      copied and lines-after-a-heredoc rules, `record_runs()`, and the docstring's paragraphs on them.
    - `plugins/factory/scripts/factory.py`: `CITED_COPIED`'s line out of `MEND_MARKERS`; docstring
      words that name a removed rule.
    - `plugins/factory/agents/builder.md`, `resolver.md`, `reviewer-behaviour.md`: `## Evidence` in the
      spec's words. The *Your shell* paragraph in all eight agents that carry it.
    - `plugins/factory/prompts/mend.md`: the `evidence` part.
    - `plugins/factory/README.md`, `docs/REFERENCE.md`: the rules' list, and `copied` as a cause only
      earlier changes have.
    - `tests/test_evidence_record.py`: new tests for R1 to R6 and R9; the tests that pinned only a
      removed rule go; the rest keep their results.
    - `tests/test_factory_agent.py`, `tests/test_land.py`: no stop is `copied` any more.
    - `tests/test_modules.py`: `EVIDENCE_NAMES`, and the `<tmp>` half of the marks test.
    - `tests/test_factory_depth.py`, `tests/test_skills.py`, `tests/prompts/*evidence*`,
      `mend-behaviour`, `mend-builder`, `patch-mend-builder`, `reask-builder`: the prompts' new words.
    - `.sdlc/work/550-…/replay.py`, `checks.md` (new): history replayed through both judges, and the
      four checks.

    ## Work order

    1. The judge: R1 to R6 and R9, a test each, red first; then the removed rules and their tests, and
       `copied` out of `factory.py`. The named suites pass before anything rests on it.
    2. `replay.py` over history, base's judge beside this one. What it shows of a false stop is fixed in
       the judge, with a test of that shape, before the prompts lose their instructions.
    3. The prompts and `mend.md`, with the tests that pin their words.
    4. The README and `REFERENCE.md`, then `checks.md`, each block run by hand.

    ## Tests

    - R1 `test_a_citation_within_a_call_counts_as_run`; R2 `test_a_leading_cd_is_dropped`; R3
      `test_a_run_as_written_is_judged_first`; R4 `test_a_cited_chain_is_read_as_its_commands`; R5
      `test_a_command_inside_an_unsplit_call`; R6 `test_backslashes_match_however_escaped`; R9
      `test_a_printed_line_hides_no_run`.
    - R7, R8: the present tests of each stop, in `tests/test_evidence_record.py`.
    - R10: `test_a_never_ran_finding_agrees_with_its_problem`, `test_the_shapes_are_the_factory_s`,
      `tests/test_retro.py`. R11: `test_the_record_round_trips`,
      `test_a_mending_session_records_what_it_replaced`. R14: `tests/test_retro.py`,
      `test_each_mend_cause_comes_from_its_own_stop`.
    - R12, R13, R15, R16: `checks.md`, since only a revert could break them.

    ## Rollback

    `git revert` of the change's commit restores the rules, the prompts and the tests. Nothing it leaves
    needs undoing: the evidence record's text is the same, and a `runs/mend-causes` written meanwhile
    only lacks `copied`.
    EOF
    sed -n 2283,2345p tests/test_factory_agent.py; grep -n "copied" tests/test_retro.py; sed -n 4035,4075p tests/test_retro.py
Exit: 0
Output:
        assert fr.MEND_CAUSES.as_posix() == "runs/mend-causes" and "unknown" not in fr.MEND_CAUSE_NAMES


    def _never_ran_rows(*rows: tuple[str, str]) -> str:
        return "".join(
            json.dumps({"mend": m, "reply": "build/round-1.md", "cited": "x", "shape": s, "named": []})
            + "\n"
            for m, s in rows
        )


    def test_autonomy_counts_split_never_ran() -> None:
        """490 R12: `never_ran` counts the never-run mends by role from `runs/mend-causes` (`RENAMED`
        applied, a record from before this change's file included), the refused citations of
        `runs/never-ran.jsonl` by shape (a name not in `NEVER_RAN_SHAPES` as `other`, a line that
        isn't JSON skipped), and the never-run mends with no line there; a reask counts in none, as
        in `causes`."""
        fr = sdlc.run_records
        files = {
            "decision.md": READY,

### Call 15

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ------------------------------------------------------- 550: a citation matches by what ran

    ELSEWHERE = ("<path-to-clone>", "/opt/elsewhere", "<tmp>/tmp.a1/host", "..", '"$D/a b"/c')


    def _never_ran(found: list[str]) -> bool:
        return len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0]


    def test_a_citation_within_a_call_counts_as_run(tmp_path) -> None:
        """550 R1: a citation is run by a call that is it, holds it as one of its commands or holds it
        as several in a row with the same separators between; never by one that only holds its words."""
        piped = "pytest -q | tail -3"
        call = _call(f"cd /opt/x && {piped}", 0)
        for role in ("builder", "behaviour"):
            assert _parted(tmp_path, piped, [call], role) == [], role
            assert _parted(tmp_path, "pytest -q|tail  -3", [call], role) == [], "its spacing aside"
        longer = _call("cd wt\nruff check . && pytest -q 2>&1 | tail -3 && git status; ls", 0)
        for cited in ("ruff check . && pytest -q | tail -3", "tail -3 && git status; ls",
                      "cd wt; ruff check .", "git status\nls"):  # fmt: skip
            assert _parted(tmp_path, cited, [longer], "behaviour") == [], cited
        for cited in ("ruff check . ; pytest -q 2>&1 | tail -4", "ruff check . && git status",
                      "pytest -q && git status", "ruff check . || pytest -q"):  # fmt: skip
            assert _never_ran(_parted(tmp_path, cited, [longer], "behaviour")), cited
        for ran in ("echo pytest", "pytest -q", "echo 'a; pytest; b'", "ls pytest | wc"):
            assert _never_ran(_parted(tmp_path, "pytest", [_call(ran, 0)], "behaviour")), ran
        # Several in a row take the last one's exit, as the call tells it.
        row = "ruff check . && pytest -q"
        told = {f"cd wt; {row}": 0, f"{row} && ls": 0, f"{row}; ls": None, f"{row} | tail": None}
        for ran, exit in told.items():
            found = _parted(tmp_path, row, [_call(ran, 0)])
            assert (found == []) == (exit == 0), (ran, found)
            assert exit == 0 or factory.evidence.CITED_PART_RUN in found[0], (ran, found)
        red = _parted(tmp_path, row, [_call(row, 2)])
        assert red == [f"build/round-1.md: `{row}`: its last run exited 2"], "the call is it"


    def test_a_leading_cd_is_dropped(tmp_path) -> None:
        """550 R2: a citation led by `cd <dir>`, whatever the directory, that no call ran as written is
        judged as the rest of it, and no call made before that run, moving or not, changes the answer:
        where the session was is never read."""
        before = [
            [],
            [_call("cd /opt/away", 0)],
            [_call("cd <tmp>/x && false", 1)],
            [_call("cd plugins && ls", 0, "a\nShell cwd was reset to /opt/away")],
            [_call("pushd /opt/x", None, why="it ran in the background")],
        ]
        for dir in ELSEWHERE:
            for cited in (f"cd {dir} && {PYTEST}", f"cd {dir}; {PYTEST}", f"cd {dir}\n{PYTEST}"):
                for earlier in before:
                    assert _parted(tmp_path, cited, [*earlier, _call(PYTEST, 0)]) == [], (cited, earlier)
                    red = _parted(tmp_path, cited, [*earlier, _call(PYTEST, 1)])
                    assert len(red) == 1 and red[0].endswith("its last run exited 1"), (cited, red)
                    assert _parted(tmp_path, cited, [_call(PYTEST, 1)], "behaviour") == [], cited
                assert _never_ran(_parted(tmp_path, cited, [_call("ls", 0)])), cited
        assert _parted(tmp_path, f"! cd /opt/x && {ABSENT}", [_call(ABSENT, 1)]) == []
        kept = f"S=$(mktemp -d); {PYTEST}"
        assert _parted(tmp_path, f"cd /opt/x && {kept}", [_call(kept, 0)]) == [], "the rest is whole"
        # A `cd` that isn't leading is a command like any other, and `||` drops none.
        inner = f"ruff check . && cd sub && {PYTEST}"
        ran = [_call("ruff check .", 0), _call(PYTEST, 0)]
        assert _never_ran(_parted(tmp_path, inner, ran))
        assert _parted(tmp_path, inner, [*ran, _call("cd sub", 0)]) == []
        assert _never_ran(_parted(tmp_path, f"cd /opt/x || {PYTEST}", ran))


    def test_a_run_as_written_is_judged_first(tmp_path) -> None:
        """550 R3: a run that matches as written is judged before any looser reading: a red `cd <a> &&
        X` stays red whatever a later run of `X` in another folder did, or a run of its commands."""
        cited = f"cd /opt/a && {PYTEST}"
        red = _call(cited, 1)
        for later in (f"cd /opt/b && {PYTEST}", PYTEST):
            assert _parted(tmp_path, cited, [red, _call(later, 0)]) == [
                f"build/round-1.md: `{cited}`: its last run exited 1"
            ], later
        chain = f"ruff check . ; {PYTEST}"
        ran = [_call(chain, 1), _call("ruff check .", 0), _call(PYTEST, 0)]
        assert _parted(tmp_path, chain, ran) == [
            f"build/round-1.md: `{chain}`: its last run exited 1"
        ]


    def test_a_cited_chain_is_read_as_its_commands(tmp_path) -> None:
        """550 R4: a citation joined by `&&`, `;` or newlines that no call ran as written is read as its
        commands, a pipeline one of them: run only when each was, and each judged by its own run and
        named against the chain. One holding `||`, or led by `! `, is never split."""
        ev = factory.evidence
        parts = ("ruff format --check .", "ruff check .", "pytest -q | tail -3")
        green = [_call(c, 0) for c in parts]
        for joined in (" && ", " ; ", "; ", "\n", " &&\n"):
            chain = joined.join(parts)
            for cited in (chain, f"cd /opt/x && {chain}"):
                shown = " ".join(cited.split())
                for role in ("builder", "behaviour"):
                    assert _parted(tmp_path, cited, green, role) == [], (cited, role)
                red = [green[0], _call(parts[1], 1), green[2]]
                assert _parted(tmp_path, cited, red) == [
                    f"build/round-1.md: `{shown}`: `{parts[1]}`: {ev.CITED_RED_RUN} 1"
                ], cited
                assert _parted(tmp_path, cited, red, "behaviour") == [], "its finding, never a stop"
                for role in ("builder", "behaviour"):
                    assert _never_ran(_parted(tmp_path, cited, green[:2], role)), (cited, role)
        # Each command's other problems, in the words a citation of it alone gets.
        chain = "; ".join(parts)
        hook = "PreToolUse:Bash hook error: [guard]: no"
        for words, last in {
            ev.CITED_NO_EXIT: _call(parts[2], None, why="it ran in the background"),
            ev.CITED_PART_RUN: _call(f"{parts[2]}; ls", 0),
            ev.CITED_HOOK_REFUSED: _call(parts[2], None, why=hook),
            ev.CITED_REFUSED: _call(parts[2], None, why=f"{ev.REFUSED_BEFORE_RUN[0]}. Retry."),
        }.items():
            found = _parted(tmp_path, chain, [*green[:2], last])
            assert len(found) == 1, (words, found)
            assert found[0].startswith(f"build/round-1.md: `{chain}`: `{parts[2]}`: {words}"), found
            assert factory.mend_causes("builder", found) != ["never-run"], found
        for cited in ("ruff format --check . || ruff check .", "ruff check . && a || b",
                      "! ruff check . && ruff format --check .", "ruff check . && echo $(ls)"):
            calls = [*green, _call("a", 0), _call("b", 0), _call("ls", 0)]
            assert _never_ran(_parted(tmp_path, cited, calls)), cited
        # A pipeline whose first stage opens a heredoc is one command too.
        fed = "python3 - <<'EOF'{}\nprint(1)\nEOF"
        calls = [_call(fed.format(" | tail -5"), 0), _call("ls", 0)]
        assert _parted(tmp_path, f"{fed.format(' | tail -5')}", calls) == []
        assert _parted(tmp_path, f"ls && {fed.format(' | tail -5')}", calls) == []


    # Each call the script can't split, a `PYTEST` standing at a command's place in it.
    INSIDE = (
        f"n=$({PYTEST} 2>&1 | tail -1); echo $n",
        f'echo "it said $({PYTEST})"',
        f"echo `{PYTEST}`; ls",
        f"(cd wt && {PYTEST}); ls",
        f"diff <({PYTEST}) a.txt",
        f"{PYTEST} & sleep 1; ls",
        f"sleep 1 & {PYTEST}",
        f"{PYTEST} |& tail -3",
        f"{PYTEST}; grep x <<< 'a b'",
        f"{PYTEST}; ; ls",
        f"S=$(mktemp -d)\n# then run it\n{PYTEST}  # here\nls",
        f'git commit -m "$(cat <<\'EOF\'\nit\'s (one) `x`\nEOF\n)" && {PYTEST}',
        f"S=$(date); cat > x <<EOF && {PYTEST}\nbody\nEOF",
    )
    # And each where its words are only an argument, a heredoc's body or an array's, or where the
    # script can't tell a command from text at all.
    NOT_INSIDE = (
        f"echo $(date) {PYTEST}",
        f"echo $(date) '; {PYTEST}; '",
        f'echo $(date) "; {PYTEST}; "',
        f"n=$({PYTEST} --lf)",
        f"S=$(date); cat > x <<EOF\n{PYTEST}\nEOF",
        f"S=$(date); cat > x <<EOF\n$({PYTEST})\nEOF",
        f"a=({PYTEST}); echo $(date)",
        f"echo $(date) # ; {PYTEST}",
        f"{PYTEST}; cat <<EOF\nnever closed",
        f"S=$(date); {PYTEST}; cat <<EOF\nnever closed",
        f"{PYTEST}; echo 'open",
        f"{PYTEST}; echo $(date) 'open",
    )


    def test_a_command_inside_an_unsplit_call(tmp_path) -> None:
        """550 R5: a command standing at a command's place in a call the script can't split ran, its
        exit untold: the behaviour check's citation passes when the call has an exit, and the
        builder's stops as `part-run`, naming the call; an argument, or a heredoc's line, never ran."""
        ev = factory.evidence
        for ran in INSIDE:
            assert ev._split(ran)[1], (ran, "the script splits it")
            for cited in (PYTEST, f"cd /opt/x && {PYTEST}"):
                assert _parted(tmp_path, cited, [_call(ran, 1)], "behaviour") == [], (ran, cited)
                found = _parted(tmp_path, cited, [_call(ran, 0)])
                assert len(found) == 1 and ev.CITED_PART_RUN in found[0], (ran, found)
                assert f"`{ev._shown(ran)}`" in found[0], (ran, found)
                assert factory.mend_causes("builder", found) == ["part-run"], found
            gone = _call(ran, None, why="it ran in the background")
            found = _parted(tmp_path, PYTEST, [gone], "behaviour")
            assert len(found) == 1 and ev.CITED_NO_EXIT in found[0], (ran, found)
        for ran in NOT_INSIDE:
            for role in ("builder", "behaviour"):
                assert _never_ran(_parted(tmp_path, PYTEST, [_call(ran, 0)], role)), (ran, role)
        # Several in a row, and one that holds a substitution of its own.
        kept = _call(f"S=$(mktemp -d); cd $S && {PYTEST} | tail -3; ls", 0)
        for cited in ("S=$(mktemp -d); cd $S", f"cd $S && {PYTEST} | tail -3", "mktemp -d"):
            assert _parted(tmp_path, cited, [kept], "behaviour") == [], cited
        # A run of its own is judged before one inside a call kept whole.
        assert _parted(tmp_path, PYTEST, [_call(PYTEST, 0), _call(INSIDE[0], 0)]) == []


    def test_backslashes_match_however_escaped(tmp_path) -> None:
        """550 R6: a run of backslashes reads as one, cited or run, alone or in a chain, so Markdown's
        escaping never makes a command that ran one that didn't."""
        find = "find . -exec ls {} \\;"
        ran = [_call(find, 0), _call("grep -n 'a\\|b' f", 0), _call("printf 'x\\\\n'", 0)]
        for cited in (find.replace("\\", "\\\\"), find.replace("\\", "\\\\\\\\"),
                      "grep -n 'a\\\\|b' f", "printf 'x\\n'",
                      f"ls && {find.replace(chr(92), chr(92) * 2)}",
                      f"cd /opt/x && {find.replace(chr(92), chr(92) * 2)}"):  # fmt: skip
            assert _parted(tmp_path, cited, [*ran, _call("ls", 0)]) == [], cited
            assert _parted(tmp_path, cited, [_call(f"cd wt && {c['command']}", 0)
                                             for c in ran] + [_call("ls", 0)]) == [], cited
        assert _never_ran(_parted(tmp_path, "find . -exec cat {} \\\\;", ran))
        # Where a doubled one is the shell's own, the citation still splits as it ran.
        quoted = 'echo "a\\\\"'
        assert _parted(tmp_path, f"{quoted} && ls", [_call(quoted, 0), _call("ls", 0)]) == []


    def test_a_printed_line_hides_no_run(tmp_path) -> None:
        """550 R9: a `$ ` line a call printed is copied output only when no reading finds a run: a red
        `X` cited as `cd <dir> && X` is red though a call printed that very line, and so is a chain's
        red command and one inside a call kept whole."""
        ev = factory.evidence
        chain = f"ruff check . ; {PYTEST}"
        red = _call(PYTEST, 1)
        for cited, ran, words in (
            (f"cd /opt/x && {PYTEST}", [red], ev.CITED_RED_RUN),
            (chain, [_call("ruff check .", 0), red], ev.CITED_RED_RUN),
            (PYTEST, [_call(f"n=$({PYTEST})", 0)], ev.CITED_PART_RUN),
        ):
            printed = _call("cat build/round-0.md", 0, f"## Evidence\n$ {cited}\nexit: 0")
            reply = f"Done.\n\n## Evidence\n\n$ {cited}\n$ cat build/round-0.md\n"
            found = _judged(tmp_path, "build/round-1.md", reply, [printed, *ran])
            assert len(found) == 1 and words in found[0], (cited, found)
            assert _judged(tmp_path, "build/round-1.md", reply, [printed]) == [], "copied, no run"
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "within_a_call or leading_cd_is or as_written_is or cited_chain_is or inside_an_unsplit or however_escaped or hides_no_run" 2>&1 | tail -30
Exit: 0
Output:
                (PYTEST, [_call(f"n=$({PYTEST})", 0)], ev.CITED_PART_RUN),
            ):
                printed = _call("cat build/round-0.md", 0, f"## Evidence\n$ {cited}\nexit: 0")
                reply = f"Done.\n\n## Evidence\n\n$ {cited}\n$ cat build/round-0.md\n"
                found = _judged(tmp_path, "build/round-1.md", reply, [printed, *ran])
    >           assert len(found) == 1 and words in found[0], (cited, found)
    E           AssertionError: ('cd /opt/x && uv run pytest -q t.py', [])
    E           assert (0 == 1)
    E            +  where 0 = len([])

    tests/test_evidence_record.py:3019: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_citation_within_a_call_counts_as_run
    FAILED tests/test_evidence_record.py::test_a_leading_cd_is_dropped - Assertio...
    FAILED tests/test_evidence_record.py::test_a_cited_chain_is_read_as_its_commands
    FAILED tests/test_evidence_record.py::test_a_command_inside_an_unsplit_call
    FAILED tests/test_evidence_record.py::test_backslashes_match_however_escaped
    FAILED tests/test_evidence_record.py::test_a_printed_line_hides_no_run - Asse...
    6 failed, 1 passed, 126 deselected in 15.89s
    [This command modified 1 file you've previously read: tests/test_evidence_record.py. Call Read before editing.]

### Call 16

Command:
    cat > "$TMPDIR/rewrite550.py" <<'PYEOF'
    import re, sys
    from pathlib import Path

    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text(encoding="utf-8")

    def cut(start, end, new=""):
        """Replace from `start` up to (not including) `end`."""
        global s
        assert s.count(start) == 1, (s.count(start), start)
        a = s.index(start)
        b = s.index(end, a)
        s = s[:a] + new + s[b:]

    def sub(old, new):
        global s
        assert s.count(old) == 1, (s.count(old), old)
        s = s.replace(old, new)

    # record_runs and its field regex go; the digest keeps its own keys.
    cut("REPLACED = \"Replaced: \"", "def citations_digest(", 'REPLACED = "Replaced: "\n\n\n')
    sub('''    sha256 over its distinct `_command_key()`s, sorted and newline-joined, so order, repeats and
        runs of whitespace aside, the same citations give the same digest."""
        keys = sorted({_command_key(command) for command in cited})
    ''', '''    sha256 over the distinct words of each (`_command_words()`), sorted and newline-joined, so
        order, repeats and runs of whitespace aside, the same citations give the same digest."""
        keys = sorted({" ".join(_command_words(command)) for command in cited})
    ''')
    cut("def _command_key(", "# The whitespace `str.split()` breaks on that is ASCII", '''BACKSLASHES_RE = re.compile(r"\\\\+")


    def _folded(text: str) -> str:
        """`text` with each run of backslashes as one (550 R6): Markdown's escaping doubles them."""
        return BACKSLASHES_RE.sub(r"\\\\", text)


    def _command_key(command: str) -> str:
        """A command as a citation matches it: runs of whitespace collapsed, an echoed exit
        (`ECHO_EXIT_RE`) dropped, so a citation with or without it names the same call (R3, R8), any
        credential redacted as the record redacts it, and each run of backslashes one (`_folded()`).
        Its words are `_command_words()`'s (477)."""
        return _folded(" ".join(_command_words(command)))


    ''')
    cut("def _undoubled(", "# The main checkout's root as `factory._placeholders()` writes it")
    cut("# The system temp folder as `_placeholders()` writes it (544)", "def _cloned(", "\n\n")
    sub("def _cloned(key: str, name: str | None) -> list[str]:", "def _cloned(text: str, name: str) -> list[str]:")
    sub('''    """The keys citation `key` names a run by (300): itself, and, when it writes a bare''',
        '''    """The commands citation `text` names a run by (300): itself, and, when it writes a bare''')
    sub('''    if not name or not BARE_CLONE_RE.search(key):
            return [key]
        return [key, BARE_CLONE_RE.sub(f"<path-to-clone>/.claude/worktrees/{name}", key)]
    ''', '''    own = BARE_CLONE_RE.sub(f"{BARE_CLONE}/.claude/worktrees/{name}", text)
        return list(dict.fromkeys((text, own)))
    ''')
    cut("# A citation's leading `cd <dir> && ` (305), and every", "HEREDOC_RE = re.compile(")

    # cited_commands: one reading, through a heredoc's closing line.
    cut("def cited_commands(", "def _heredoc_end(", '''def cited_commands(text: str) -> list[str] | None:
        """The commands a reply's `## Evidence` cites, in order, each once: every `$ <command>` line
        from the heading to the next `## ` heading outside a fence, or the reply's end, read on
        through the lines after it while it is still open (`_still_open()`: a `\\\\` at its end, a
        quote or a heredoc not yet closed, 263). The lines after that are output, never read. None
        when the reply has no `## Evidence`."""
        lines = _lines(text)
        stripped = [line.strip() for line in lines]
        if EVIDENCE not in stripped:
            return None
        cited: list[str] = []
        fence, going_on = None, False
        for line in lines[stripped.index(EVIDENCE) + 1 :]:
            s = line.strip()
            if going_on:
                cited[-1] += "\\n" + line
                going_on = _still_open(cited[-1])
            elif s.startswith(("```", "~~~")):
                fence = None if fence and s.startswith(fence) else (fence or s[:3])
            elif fence is None and line.startswith("## "):
                break
            elif s.startswith("$ "):
                cited.append(s[2:])
                going_on = _still_open(cited[-1])
        return list(dict.fromkeys(command for command in cited if command.strip()))


    ''')

    # The lookup.
    cut("def _part_run(", "def _flipped(", '''NEGATED = "! "
    # How a citation's run was found: the call; whether the call is the citation, not only a holder of
    # it; the citation's own exit as the call tells it, None when it doesn't; whether a pipe hides it
    # (`_piped()`); and whether the citation expects it non-zero.
    Run = tuple[dict, bool, "int | None", bool, bool]


    def _keys(text: str) -> set[str]:
        """The keys command `text` of a call is matched by: its own, and that without a `2>&1`, which
        only merges its output."""
        words = _command_words(text)
        return {_folded(" ".join(words)), _folded(" ".join(w for w in words if w != "2>&1"))}


    def _rows(parts: list[tuple[str, str]], cited: list[tuple[str, str]]) -> list[int]:
        """Where `cited`, a citation's parts, ends in a call's `parts`, the last place first: the same
        commands in a row, the same separators between them (550 R1)."""
        want = [_command_key(text) for _, text in cited]
        seps = [sep for sep, _ in cited[1:]]
        keys = [_keys(text) for _, text in parts]
        return [
            last
            for last in reversed(range(len(cited) - 1, len(parts)))
            if [sep for sep, _ in parts[last + 2 - len(cited) : last + 1]] == seps
            and all(k in held for k, held in zip(reversed(want), reversed(keys[: last + 1])))
        ]


    def _run_in(call: dict, text: str, flip: bool) -> Run | None:
        """How `call` ran citation `text` as written (550 R1): it is that command, or, split into its
        parts (`command_parts()`, an echoed exit dropped first), holds it as one or several in a row.
        Several take the exit of the last (`_part_exit()`, `flip` for a `! ` citation's bare command,
        300); the latest place whose exit is told wins (263). None when it ran no such command."""
        ran, cited = (ECHO_EXIT_RE.sub("", t) for t in (call["command"], text))
        wanted, parts = command_parts(cited), command_parts(ran)
        if _command_key(ran) in (_command_key(cited), *(_command_key(t) for _, t in wanted[1:0])):
            return call, True, call["exit"], False, flip
        if len(parts) == 1 and parts[0][1] == ran.strip():
            return (call, True, call["exit"], False, flip) if _rows([("", ran)], wanted) else None
        untold = None
        for last in _rows(parts, wanted):
            if len(wanted) == len(parts):
                return call, True, call["exit"], False, flip
            exit = call["exit"]
            known = None if exit is None else _part_exit(parts, last, exit, flip)
            if known is not None:
                return call, False, known, False, flip
            untold = untold or (call, False, None, _piped(parts, last), flip)
        return untold


    def _named(text: str, name: str) -> list[tuple[str, bool]]:
        """The commands citation `text` names a run by, each with whether its run is expected non-zero:
        itself, and, led by `NEGATED`, the command after it (255), a bare `<path-to-clone>` in either
        standing for change `name`'s own worktree too (`_cloned()`, 300)."""
        text = text.strip()
        bare = _cloned(text.removeprefix(NEGATED).strip(), name) if text.startswith(NEGATED) else []
        return [(t, False) for t in _cloned(text, name)] + [(t, True) for t in bare]


    def _expected_run(calls: list[dict], text: str, name: str) -> Run | None:
        """The latest of `calls` that ran citation `text` as written (255, 263, 550 R1), whole or as
        commands in a row whose exit the call tells; else the latest that holds it untold, which never
        outranks one that tells. None when none did."""
        named, untold = _named(text, name), None
        for call in reversed(calls):
            for form, flip in named:
                run = _run_in(call, form, flip)
                if run and (run[1] or run[2] is not None):
                    return run
                untold = untold or run
        return untold


    # A citation's leading `cd <dir>` (550 R2), `<dir>` one word however it is quoted.
    LEADING_CD_RE = re.compile(
        r"""(! )?\\s*cd\\s+(?:"[^"]*"|'[^']*'|\\\\.|[^\\s;&|"'\\\\])+[ \\t]*(?:&&|;|\\n)\\s*(?=[^\\s;&|])"""
    )


    def _chain(text: str) -> list[str]:
        """Citation `text`'s commands when it joins two or more by `&&`, `;` or a newline (550 R4), a
        pipeline one of them; empty for any other: one holding `||`, whose commands may not all have
        been meant to run, one led by `! `, which negates its first alone, and one kept whole."""
        parts, reason = _split(text)
        if reason or text.startswith(NEGATED) or any(sep == "||" for sep, _ in parts):
            return []
        units: list[str] = []
        for sep, part in parts:
            if sep != "|":
                units.append(part)
                continue
            # A heredoc's body follows the whole line that opens it, never the stage alone.
            line, newline, body = units[-1].partition("\\n")
            opens = bool(HEREDOC_RE.search(line))
            units[-1] = f"{line} | {part}{newline}{body}" if opens else f"{units[-1]} | {part}"
        return units if len(units) > 1 else []


    def _found(calls: list[dict], refused: list[dict], text: str, name: str) -> list[tuple[str, Run]]:
        """The runs citation `text` is judged by, each `(command, run)`, by the first reading that
        finds one: as written (550 R1, R3); without its leading `cd <dir>` (R2); as the commands of its
        chain, each of which ran (R4). `command` is `""` but for a chain's. A call of `refused` is a
        run only where none of `calls` is. A citation whose backslashes are doubled is read so again
        with each run of them one (`_folded()`, R6), where it splits as its command did."""

        def run(command: str) -> Run | None:
            return _expected_run(calls, command, name) or _expected_run(refused, command, name)

        texts = list(dict.fromkeys((text.strip(), _folded(text.strip()))))
        rests = [LEADING_CD_RE.sub(r"\\1", t, count=1) if LEADING_CD_RE.match(t) else t for t in texts]
        for form in dict.fromkeys((*texts, *rests)):
            if one := run(form):
                return [("", one)]
        for rest in dict.fromkeys(rests):
            commands = _chain(rest)
            runs = [run(command) for command in commands]
            if commands and all(runs):
                return list(zip(commands, runs, strict=True))
        return []


    ''')
    sub('def _flipped(exit: int, flip: bool)', 'def _flipped(exit: int, flip: bool)')
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    echo written
Exit: 0
Output:
    written

### Call 17

Command:
    python3 - <<'PYEOF'
    import os
    from pathlib import Path
    p = Path(os.environ["TMPDIR"]) / "rewrite550.py"
    s = p.read_text()
    a = s.index("def _run_in(")
    b = s.index("def _named(")
    s = s[:a] + '''def _run_in(call: dict, text: str, flip: bool) -> Run | None:
        """How `call` ran citation `text` as written (550 R1): it is that command, or, split into its
        parts (`command_parts()`, an echoed exit dropped first), holds it as one or several in a row.
        Several take the exit of the last (`_part_exit()`, `flip` for a `! ` citation's bare command,
        300); the latest place whose exit is told wins (263). None when it ran no such command."""
        ran, cited = (ECHO_EXIT_RE.sub("", t) for t in (call["command"], text))
        if _command_key(ran) == _command_key(cited):
            return call, True, call["exit"], False, flip
        parts, wanted = command_parts(ran), command_parts(cited)
        untold = None
        for last in _rows(parts, wanted):
            if len(wanted) == len(parts):
                return call, True, call["exit"], False, flip
            exit = call["exit"]
            known = None if exit is None else _part_exit(parts, last, exit, flip)
            if known is not None:
                return call, False, known, False, flip
            untold = untold or (call, False, None, _piped(parts, last), flip)
        return untold


    ''' + s[b:]
    tail = r'''
    cut("def _refused_why(", "def evidence_problems(", """SEPARATOR_RE = re.compile(r"&&|\\|\\||\\|&|[|&;\\n]")


    def _nested(command: str) -> list[list[tuple[str, str]]] | None:
        \"\"\"The commands of a call `_split()` kept whole, as `command_parts()` gives a call's (550 R5): a
        list of parts for the call itself and one for each `$(…)`, backtick, `( … )` and `<( … )` in it,
        each command standing where the shell runs one. Quoted text, a comment, a heredoc's body and a
        parenthesis inside a word (an array's, a function's) hold none. None when the script can't tell
        a command from text: a quote or a bracket left open, or a heredoc it can't read.\"\"\"
        levels: list[list[tuple[str, str]]] = []
        pending: list[tuple[str, bool, bool]] = []
        opener = None

        def level(start: int, closer: str, runs: bool = True) -> dict:
            return {"start": start, "closer": closer, "runs": runs, "quote": "", "sep": "", "parts": []}

        def cut(end: int, sep: str = "") -> None:
            # An empty command (a blank line, one a comment took) leaves the separator before it.
            if text := command[top["start"] : end].strip():
                top["parts"].append((top["sep"], text))
                top["sep"] = sep
            top["start"] = end + len(sep)

        def close(end: int) -> None:
            cut(end)
            levels.extend([top["parts"]] if top["runs"] else [])
            stack.pop()

        stack, i, n = [level(0, "")], 0, len(command)
        while i < n:
            top, ch = stack[-1], command[i]
            quote, before = top["quote"], command[i - 1 : i]
            if quote == "'" or (quote == "$" and ch != "\\\\"):
                top["quote"] = "" if ch == "'" else quote
            elif ch == "\\\\":
                i += 1
            elif ch == "`" and top["closer"] == "`" and not quote:
                close(i)
            elif ch == "`" or command.startswith("$(", i):
                i += ch == "$"
                stack.append(level(i + 1, "`" if ch == "`" else ")", command[i : i + 2] != "(("))
            elif quote:
                top["quote"] = "" if ch == quote else quote
            elif ch in "'\\"" or command.startswith(ANSI_C_OPEN, i):
                top["quote"] = ch
                i += ch == "$"
            elif ch == "(":
                starts = top["runs"] and not command[top["start"] : i].strip()
                stack.append(level(i + 1, ")", starts or before in ("<", ">")))
            elif ch == ")":
                if top["closer"] != ")":
                    return None
                close(i)
            elif command.startswith("<<<", i):
                i += 2
            elif command.startswith("<<", i):
                if not (m := HEREDOC_RE.match(command, i)) or "\\n" in m.group(0):
                    return None
                pending.append((m.group(3), m.group(1) == "-", bool(m.group(2))))
                opener, i = (len(stack), len(top["parts"])), m.end()
                continue
            elif ch == "\\n" and pending:
                end = _heredoc_end(command, i + 1, pending)
                if end is None:
                    return None
                pending.clear()
                # The body is the text of the command that opens it, or, past that one, of none.
                if opener != (len(stack), len(top["parts"])):
                    cut(i, ";")
                    top["start"] = end
                i = end
                continue
            elif ch == "#" and (i == top["start"] or before.isspace()):
                cut(i, ";")
                i = command.find("\\n", i) if "\\n" in command[i:] else n
                top["start"] = i
                continue
            elif m := SEPARATOR_RE.match(command, i):
                if not (ch == "&" and (command[i + 1 : i + 2] == ">" or before in ("<", ">"))):
                    cut(i, m.group(0).replace("\\n", ";"))
                    i = m.end() - 1
            i += 1
        top = stack[-1]
        if len(stack) > 1 or top["quote"] or pending:
            return None
        close(n)
        return levels


    def _inside(calls: list[dict], text: str, name: str) -> Run | None:
        \"\"\"The latest of `calls` that `_split()` kept whole and that holds citation `text` at a
        command's place (`_nested()`, 550 R5), its exit untold, or None: read for a citation no other
        reading finds, with its leading `cd <dir>` or without.\"\"\"
        forms = dict.fromkeys(f for t in _bare_cd(text) for f in _named(t, name))
        wanted = [((_nested(form) or [command_parts(form)])[-1], flip) for form, flip in forms]
        for call in reversed(calls):
            ran = ECHO_EXIT_RE.sub("", call["command"])
            if _split(ran)[1]:
                for level in _nested(ran) or ():
                    for cited, flip in wanted:
                        if _rows(level, cited):
                            return call, False, None, False, flip
        return None


    # A citation's whole-word edges inside a call's text (473): its start or end, whitespace, or a
    # character that ends a word in the shell (a separator, a parenthesis, a backtick, a quote).
    WORD_EDGE = r"\\s;&|()`'\\"<>"


    def _unread_run(calls: list[dict], text: str, name: str) -> tuple[dict, str] | None:
        \"\"\"The latest of `calls` the script can't read the commands of (`_nested()`) whose text holds
        citation `text`, a `! ` citation's bare command, as a whole-word run (473): `(call, reason)`.
        Read only for a citation no call ran, to say why: it never makes one pass.\"\"\"
        found = [
            re.compile(rf"(?<![^{WORD_EDGE}]){re.escape(_command_key(t))}(?![^{WORD_EDGE}])")
            for t in _cloned(text.removeprefix(NEGATED).strip(), name)
        ]
        for call in reversed(calls):
            ran = ECHO_EXIT_RE.sub("", call["command"])
            reason = _split(ran)[1]
            if reason and _nested(ran) is None and any(f.search(_command_key(ran)) for f in found):
                return call, reason
        return None


    """)
    sub("""quotes them, and its shape (`_never_ran_shape()`). None for a file read cited (`read-cited`)
        or a copied reply's refusal (`copied`), whose refusals say other words.""", """quotes them, and its shape (`_never_ran_shape()`). None for a file read cited (`read-cited`),
        whose refusal says other words.""")
    cut("def _ran_as_cited(", "def _problem(", """def _never_ran_shape(calls: list[dict], text: str, name: str, inside: bool) -> str:
        \"\"\"The shape of citation `text`, which `calls` never ran (490 R6), the first that holds:
        `inside` (`inside`, a call the script can't read held it), `pipe` (it holds a `|` stage and its
        text before the first `|` ran), `chain` (two or more commands, no `|`, each of which ran), `cd`
        (it starts with `cd`), `alike` (a call starts with its first word, as the refusal's `it ran …`
        names them), else `unseen`. A `2>&1`, which only merges output, is left out of either. Pure.\"\"\"

        def ran(command: str) -> bool:
            merged = " ".join(w for w in _command_words(command) if w != "2>&1")
            return any(_found(calls, [], c, name) for c in (command, merged))

        if inside:
            return SHAPE_INSIDE
        bare = text.removeprefix(NEGATED)
        parts, reason = _split(bare)
        seps = [sep for sep, _ in parts]
        if reason is None and "|" in seps:
            before = parts[0][1] + "".join(f" {s} {t}" for s, t in parts[1 : seps.index("|")])
            if ran(before):
                return SHAPE_PIPE
        elif reason is None and len(parts) > 1:
            if all(ran(part) for _, part in parts):
                return SHAPE_CHAIN
        first = bare.split()[:1]
        if first == ["cd"]:
            return SHAPE_CD
        if any(_command_key(c["command"]).removeprefix(NEGATED).split()[:1] == first for c in calls):
            return SHAPE_ALIKE
        return SHAPE_UNSEEN


    def _wrong(text: str, run: Run, role: str) -> str | None:
        \"\"\"What's wrong with `run`, the run citation `text` of `role`'s reply is judged by, in the words
        after its `` `<citation>`: ``; None when it did what was expected.\"\"\"
        call, whole, known, piped, flip = run
        why, shown = call["why"], _shown(call["command"])
        if _refused(call):
            return (f"{CITED_REFUSED} ({why}): run it again in a response of its own, with no other "
                    "call beside it")  # fmt: skip
        if _hook_refused(call):
            # Only a call refused whole is a refusal of the citation, and the run of a `! ` one, which
            # claims it doesn't run (402).
            if not whole:
                return f"{CITED_HOOK_REFUSED} ({why}), as part of `{shown}`: run it on its own"
            if text.startswith(NEGATED):
                return None
            return (f"{CITED_HOOK_REFUSED} ({why}): cite it led by `! ` if your claim is that it "
                    "doesn't run, else cite a run that started")  # fmt: skip
        if call["exit"] is None:
            return f"{CITED_NO_EXIT} ({why})"
        if role in RUNS_THE_CHANGE:
            return None
        if known is not None:
            return _flipped(known, flip)
        if piped:
            return (f"{CITED_PART_RUN} `{shown}`, whose exit is its pipe's last stage's: run it "
                    "unpiped, or after `set -o pipefail`")  # fmt: skip
        # `&&` tells a part's exit only when it is 0, which `!` refuses (300).
        join = "" if text.startswith(NEGATED) else ", or join it with `&&`"
        return (f"{CITED_PART_RUN} `{shown}`, whose exit doesn't tell for it: run it on its "
                f"own{join}")  # fmt: skip


    def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
        \"\"\"What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge,
        one `{"text", "never_ran"}` a problem, `never_ran` None but for a citation refused as never
        ran, then `{"cited", "shape", "named"}` (490 R5). With no record it can trust, or with its
        latest run's write failed (`unrecorded()`), the reply is one problem naming the record, its own
        lines never read (280). Each problem starts with the reply's path. The module's docstring says
        how a citation is judged.\"\"\"
        where = reply.relative_to(folder).as_posix()
        text = reply.read_text(encoding="utf-8")
        record = evidence_record(folder, reply)
        unchecked = "no command it cites can be checked"
        if (why := unrecorded(root, folder, reply)) is not None:
            return [_problem(f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): "
                             f"{unchecked}")]  # fmt: skip
        named = f", {record.relative_to(folder).as_posix()}" if record else ""
        if record is None or not record.is_file():
            return [_problem(f"{where}: it has no {EVIDENCE_NO_RECORD}{named}: {unchecked}")]
        if not factory.vouched(root, folder, record):
            return [_problem(f"{where}: its {EVIDENCE_NO_RECORD}{named}, isn't one the script wrote: "
                             f"{unchecked}")]  # fmt: skip
        # The host's own shapes (354), on the record's calls and on each citation alike: a citation of
        # the command as it ran still names its call, and a record written before a pattern was set,
        # which holds the command raw, still matches the citation it matched then.
        shapes = factory.evidence_redact(root)
        recorded = redacted_calls(read_evidence_record(record.read_text(encoding="utf-8")), shapes)
        calls = [call for call in recorded if not _refused(call)]
        refusals = [call for call in recorded if _refused(call)]
        cited = cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))
        if cited is None:
            return [_problem(f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                             "`$ <command>`")]  # fmt: skip
        printed = {_command_key(line) for call in recorded for line in _lines(call["output"])}
        ran = dict.fromkeys(_command_key(call["command"]) for call in reversed(calls))
        problems: list[dict] = []
        citing = 0
        for command in dict.fromkeys(_redacted(command, shapes) for command in cited):
            shown = _shown(command)
            runs = _found(calls, [], command, folder.name)
            if not runs and (inside := _inside(calls, command, folder.name)):
                runs = [("", inside)]
            runs = runs or _found(calls, refusals, command, folder.name)
            if not runs and _command_key(f"$ {command}") in printed:
                continue
            citing += 1
            for part, run in runs:
                if wrong := _wrong(part or command, run, role):
                    at = f"`{shown}`: `{_shown(part)}`" if part else f"`{shown}`"
                    problems.append(_problem(f"{where}: {at}: {wrong}"))
            if runs:
                continue
            unread = _unread_run(calls, command, folder.name)
            if unread:
                named_calls = [_shown(unread[0]["command"])]
                words = (f"{CITED_NEVER_RAN} on its own: it ran inside `{named_calls[0]}`, "
                         f"{CITED_UNSPLIT} ({unread[1]}): run it on its own and cite that run")  # fmt: skip
            else:
                first = command.removeprefix(NEGATED).split()[:1]
                alike = [k for k in ran if k.removeprefix(NEGATED).split()[:1] == first]
                named_calls = [_shown(k) for k in alike[:3]]
                words = CITED_NEVER_RAN
                words += f"; it ran {', '.join(f'`{k}`' for k in named_calls)}" if alike else ""
            if not unread and _reads_a_file(command):
                # A file read cited (278) is the `read-cited` stop, never a never-ran record (490 R2).
                problems.append(_problem(f"{where}: `{shown}`: {words}; {READ_NOT_RUN}"))
                continue
            shape = _never_ran_shape(calls, command, folder.name, bool(unread))
            finding = {"cited": shown, "shape": shape, "named": named_calls}
            problems.append(_problem(f"{where}: `{shown}`: {words}", finding))
        if not citing:
            problems.append(_problem(f"{where}'s {EVIDENCE_CITES_NOTHING} (`$ <command>`)"))
        return problems


    """)
    cut("# A never-ran citation of a copied reply (337 R7", "# The harness's words for a Bash call it refused", "\n\n")
    '''
    s = s.replace("sub('def _flipped(exit: int, flip: bool)', 'def _flipped(exit: int, flip: bool)')\n", tail)
    # _bare_cd shared by _found and _inside
    s = s.replace('''def _chain(text: str) -> list[str]:''', '''def _bare_cd(text: str) -> list[str]:
        """Citation `text`, and it without its leading `cd <dir>` (550 R2), a `! ` before it kept: each
        as it is written, then with each run of backslashes one (`_folded()`, R6), since a doubled
        `\\\\\\\\;` splits where its command didn't."""
        texts = (text.strip(), _folded(text.strip()))
        return list(dict.fromkeys([*texts, *(LEADING_CD_RE.sub(r"\\1", t, count=1) for t in texts)]))


    def _chain(text: str) -> list[str]:''')
    a = s.index("def _found("); b = s.index("''')", a)
    s = s[:a] + '''def _found(calls: list[dict], refused: list[dict], text: str, name: str) -> list[tuple[str, Run]]:
        """The runs citation `text` is judged by, each `(command, run)`, by the first reading that
        finds one: as written (550 R1, R3); without its leading `cd <dir>` (R2); as the commands of its
        chain, each of which ran (R4). `command` is `""` but for a chain's. A call of `refused` is a
        run only where none of `calls` is."""

        def run(command: str) -> Run | None:
            return _expected_run(calls, command, name) or _expected_run(refused, command, name)

        forms = _bare_cd(text)
        for form in forms:
            if one := run(form):
                return [("", one)]
        for form in forms:
            commands = [] if LEADING_CD_RE.match(form) else _chain(form)
            runs = [run(command) for command in commands]
            if commands and all(runs):
                return list(zip(commands, runs, strict=True))
        return []


    ''' + s[b:]
    p.write_text(s)
    PYEOF
    python3 "$TMPDIR/rewrite550.py" && git diff --stat && uv run --group dev ruff check plugins/factory/scripts/evidence.py; uv run --group dev ruff format --diff plugins/factory/scripts/evidence.py | head -60
Exit: 0
Output:
    Traceback (most recent call last):
      File "<tmp>//rewrite550.py", line 486, in <module>
        p.write_text(s, encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'
    1 file already formatted

### Call 18

Command:
    sed -i '' 's/    r"""(! )?/    r"""\\\\A(! )?/' "$TMPDIR/rewrite550.py"; uv run --group dev python "$TMPDIR/rewrite550.py" && git diff --stat -- plugins && uv run --group dev ruff check plugins/factory/scripts/evidence.py; uv run --group dev ruff format plugins/factory/scripts/evidence.py; grep -n "LEADING_CD_RE = " -A3 plugins/factory/scripts/evidence.py; grep -n "BACKSLASHES_RE\|return BACKS" plugins/factory/scripts/evidence.py; wc -l plugins/factory/scripts/evidence.py
Exit: 0
Output:
         |
    1421 |             named_calls = [_shown(unread[0]["command"])]
    1422 |             words = (f"{CITED_NEVER_RAN} on its own: it ran inside `{named_calls[0]}`, "
    1423 |                      f"{CITED_UNSPLIT} ({unread[1]}): run it on its own and cite that run")  # fmt: skip
         |                                                                                                     ^^^^
    1424 |         else:
    1425 |             first = command.removeprefix(NEGATED).split()[:1]
         |

    Found 3 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.
    1 file left unchanged
    1020:LEADING_CD_RE = re.compile(
    1021-    r"""\A(! )?\s*cd\s+(?:"[^"]*"|'[^']*'|\\.|[^\s;&|"'\\])+[ \t]*(?:&&|;|\n)\s*(?=[^\s;&|])"""
    1022-)
    1023-
    493:BACKSLASHES_RE = re.compile(r"\\+")
    498:    return BACKSLASHES_RE.sub(r"\\", text)
        1600 plugins/factory/scripts/evidence.py
    [This command modified 1 file you've previously read: plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 19

Command:
    cat > "$TMPDIR/fix1.py" <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); s = p.read_text(encoding="utf-8")
    def sub(o, n):
        global s
        assert s.count(o) == 1, (s.count(o), o); s = s.replace(o, n)
    a = s.index("def _rows("); b = s.index("def _run_in(")
    s = s[:a] + '''def _rows(parts: list[tuple[str, str]], cited: list[tuple[str, str]]) -> list[int]:
        """Where `cited`, a citation's parts, ends in a call's `parts`, the last place first: the same
        commands in a row, the same separators between them (550 R1)."""
        want = [(sep if i else "", _command_key(text)) for i, (sep, text) in enumerate(cited)]
        held = [(sep, _keys(text)) for sep, text in parts]
        return [
            first + len(want) - 1
            for first in reversed(range(len(held) - len(want) + 1))
            if want
            and all(
                key in keys and (not i or sep == before)
                for i, ((sep, key), (before, keys)) in enumerate(
                    zip(want, held[first : first + len(want)], strict=True)
                )
            )
        ]


    ''' + s[b:]
    sub('''        elif m := SEPARATOR_RE.match(command, i):
                if not (ch == "&" and (command[i + 1 : i + 2] == ">" or before in ("<", ">"))):
                    cut(i, m.group(0).replace("\\n", ";"))
                    i = m.end() - 1
    ''', '''        elif ch == "&" and (command[i + 1 : i + 2] == ">" or before in ("<", ">")):
                pass
            elif m := SEPARATOR_RE.match(command, i):
                cut(i, m.group(0).replace("\\n", ";"))
                i = m.end() - 1
    ''')
    sub('''            named_calls = [_shown(unread[0]["command"])]
                words = (f"{CITED_NEVER_RAN} on its own: it ran inside `{named_calls[0]}`, "
                         f"{CITED_UNSPLIT} ({unread[1]}): run it on its own and cite that run")  # fmt: skip
    ''', '''            whole = _shown(unread[0]["command"])
                named_calls = [whole]
                words = (f"{CITED_NEVER_RAN} on its own: it ran inside `{whole}`, {CITED_UNSPLIT} "
                         f"({unread[1]}): run it on its own and cite that run")  # fmt: skip
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    t = Path("tests/test_evidence_record.py"); x = t.read_text(encoding="utf-8")
    o = '''    for cited in ("ruff check . ; pytest -q 2>&1 | tail -4", "ruff check . && git status",
                      "pytest -q && git status", "ruff check . || pytest -q"):  # fmt: skip
    '''
    assert x.count(o) == 1
    x = x.replace(o, '''    for cited in ("ruff check . ; pytest -q 2>&1 | tail -4", "ruff check . | git status",
                      "tail -3 | git status", "ruff check . || pytest -q"):  # fmt: skip
    ''')
    t.write_text(x, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/fix1.py" && uv run --group dev ruff check plugins/factory/scripts/evidence.py && uv run --group dev ruff format plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev pytest -q tests/test_evidence_record.py -n "${SDLC_CPUS:-2}" 2>&1 | tail -60
Exit: 0
Output:
    bringing up nodes...


    ==================================== ERRORS ====================================
    ________________ ERROR collecting tests/test_evidence_record.py ________________
    tests/test_evidence_record.py:17: in <module>
        from factory_helpers import NAME, _build_report, _change, _git, _run, factory, sdlc
    tests/factory_helpers.py:28: in <module>
        factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    tests/factory_helpers.py:24: in _load
        spec.loader.exec_module(mod)
    plugins/factory/scripts/factory.py:9916: in <module>
        (evidence.CITED_COPIED, "copied"), (evidence.CITED_NEVER_RAN, "never-run"),
         ^^^^^^^^^^^^^^^^^^^^^
    E   AttributeError: module 'factory_evidence' has no attribute 'CITED_COPIED'
    =========================== short test summary info ============================
    ERROR tests/test_evidence_record.py - AttributeError: module 'factory_evidenc...
    1 error in 0.71s
    [This command modified 2 files you've previously read: tests/test_evidence_record.py, plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 20

Command:
    cat > "$TMPDIR/fix2.py" <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text(encoding="utf-8")
    o = '''    (evidence.CITED_COPIED, "copied"), (evidence.CITED_NEVER_RAN, "never-run"),
        (evidence.CITED_NO_EXIT, "no-exit"), (evidence.CITED_PART_RUN, "part-run"),
        (evidence.CITED_RED_RUN, "red-run"),
    '''
    assert s.count(o) == 1
    s = s.replace(o, '''    (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"),
        (evidence.CITED_PART_RUN, "part-run"), (evidence.CITED_RED_RUN, "red-run"),
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    p = Path("plugins/factory/scripts/evidence.py"); s = p.read_text(encoding="utf-8")
    a = s.index("def _rows("); b = s.index("def _run_in(")
    s = s[:a] + '''def _rows(parts: list[tuple[str, str]], cited: list[tuple[str, str]]) -> list[int]:
        """Where `cited`, a citation's parts, ends in a call's `parts`, the last place first: the same
        commands in a row, the same separators between them (550 R1)."""
        want, seps = [_command_key(text) for _, text in cited], [sep for sep, _ in cited[1:]]
        held = [_keys(text) for _, text in parts]
        n = len(cited)
        return [
            first + n - 1
            for first in reversed(range(len(parts) - n + 1))
            if n
            and [sep for sep, _ in parts[first + 1 : first + n]] == seps
            and all(key in keys for key, keys in zip(want, held[first:], strict=False))
        ]


    ''' + s[b:]
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/fix2.py" && uv run --group dev ruff check plugins/factory/scripts/ && uv run --group dev ruff format plugins/factory/scripts/evidence.py && uv run --group dev pytest -q tests/test_evidence_record.py -n "${SDLC_CPUS:-2}" 2>&1 | tail -60
Exit: 0
Output:
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing[own-temp]
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing[linux-temp]
    FAILED tests/test_evidence_record.py::test_327_s_behaviour_check_reads_as_run
    FAILED tests/test_evidence_record.py::test_a_citation_inside_a_call_kept_whole_says_so
    FAILED tests/test_evidence_record.py::test_an_ansi_c_word_keys_by_its_value
    FAILED tests/test_evidence_record.py::test_a_citation_with_an_ansi_c_escape_matches_its_call
    FAILED tests/test_evidence_record.py::test_a_line_break_inside_a_call_stays_in_its_line
    FAILED tests/test_evidence_record.py::test_a_never_ran_finding_agrees_with_its_problem
    FAILED tests/test_evidence_record.py::test_a_never_ran_citation_has_its_shape[inside-uv run pytest -q-ran0]
    FAILED tests/test_evidence_record.py::test_a_never_ran_citation_has_its_shape[chain-ruff format . ; ruff check . ; pytest -q-ran3]
    FAILED tests/test_evidence_record.py::test_an_and_chain_is_read_as_its_commands
    FAILED tests/test_evidence_record.py::test_other_chains_still_never_ran[ruff format --check . ; ruff check . ; pytest -q]
    FAILED tests/test_evidence_record.py::test_a_copied_reply_s_chain_counts_as_run
    FAILED tests/test_evidence_record.py::test_a_leading_cd_is_dropped - Assertio...
    FAILED tests/test_evidence_record.py::test_a_cited_chain_is_read_as_its_commands
    FAILED tests/test_evidence_record.py::test_a_command_inside_an_unsplit_call
    FAILED tests/test_evidence_record.py::test_backslashes_match_however_escaped
    FAILED tests/test_evidence_record.py::test_a_printed_line_hides_no_run - Asse...
    30 failed, 103 passed in 23.36s
    [This command modified 1 file you've previously read: plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 21

Command:
    cat > "$TMPDIR/dbg.py" <<'PYEOF'
    import sys; sys.path.insert(0, "tests")
    from factory_helpers import factory
    ev = factory.evidence
    print(ev.LEADING_CD_RE.match("cd /opt/x && ls"), ev._bare_cd("cd /opt/x && ls"), repr(ev.LEADING_CD_RE.pattern))
    PYEOF
    uv run --group dev python "$TMPDIR/dbg.py"; grep -n "def _bare_cd" -A8 plugins/factory/scripts/evidence.py
Exit: 0
Output:
    <re.Match object; span=(0, 13), match='cd /opt/x && '> ['cd /opt/x && ls', '\x01ls'] '\\A(! )?\\s*cd\\s+(?:"[^"]*"|\'[^\']*\'|\\\\.|[^\\s;&|"\'\\\\])+[ \\t]*(?:&&|;|\\n)\\s*(?=[^\\s;&|])'
    1026:def _bare_cd(text: str) -> list[str]:
    1027-    """Citation `text`, and it without its leading `cd <dir>` (550 R2), a `! ` before it kept: each
    1028-    as it is written, then with each run of backslashes one (`_folded()`, R6), since a doubled
    1029-    `\\;` splits where its command didn't."""
    1030-    texts = (text.strip(), _folded(text.strip()))
    1031-    return list(dict.fromkeys([*texts, *(LEADING_CD_RE.sub(r"", t, count=1) for t in texts)]))
    1032-
    1033-
    1034-def _chain(text: str) -> list[str]:

### Call 22

Command:
    cat > "$TMPDIR/fix3.py" <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); s = p.read_text(encoding="utf-8")
    assert s.count("\x01") == 1
    s = s.replace("\x01", "\\1")
    print([hex(ord(c)) for c in s if ord(c) < 32 and c != "\n"])
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/fix3.py"; sed -n 485,512p plugins/factory/scripts/evidence.py; uv run --group dev pytest -q tests/test_evidence_record.py -n "${SDLC_CPUS:-2}" 2>&1 | grep -E "^E  |^FAILED|passed" | cut -c1-260
Exit: 0
Output:
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_inside_the_checkout_moves_nothing
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing[own-temp]
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing[linux-temp]
    FAILED tests/test_evidence_record.py::test_a_scratch_move_that_may_have_carried_still_leaves
    FAILED tests/test_evidence_record.py::test_a_citation_inside_a_call_kept_whole_says_so
    FAILED tests/test_evidence_record.py::test_an_ansi_c_word_keys_by_its_value
    FAILED tests/test_evidence_record.py::test_a_citation_with_an_ansi_c_escape_matches_its_call
    FAILED tests/test_evidence_record.py::test_a_line_break_inside_a_call_stays_in_its_line
    FAILED tests/test_evidence_record.py::test_a_never_ran_finding_agrees_with_its_problem
    FAILED tests/test_evidence_record.py::test_a_never_ran_citation_has_its_shape[inside-uv run pytest -q-ran0]
    FAILED tests/test_evidence_record.py::test_a_never_ran_citation_has_its_shape[chain-ruff format . ; ruff check . ; pytest -q-ran3]
    FAILED tests/test_evidence_record.py::test_a_never_ran_citation_has_its_shape[cd-cd /opt/elsewhere && pytest -q-ran5]
    FAILED tests/test_evidence_record.py::test_a_never_ran_citation_has_its_shape[cd-cd <path-to-clone>/sub && make-ran6]
    FAILED tests/test_evidence_record.py::test_an_and_chain_is_read_as_its_commands
    FAILED tests/test_evidence_record.py::test_other_chains_still_never_ran[ruff format --check . ; ruff check . ; pytest -q]
    FAILED tests/test_evidence_record.py::test_a_copied_reply_s_chain_counts_as_run
    FAILED tests/test_evidence_record.py::test_a_leading_cd_is_dropped - Assertio...
    FAILED tests/test_evidence_record.py::test_a_cited_chain_is_read_as_its_commands
    29 failed, 104 passed in 26.26s

### Call 23

Command:
    cat > .sdlc/work/550-evidence-citations-by-what-ran/replay.py <<'PYEOF'
    # /// script
    # requires-python = ">=3.11"
    # ///
    """550 R12: every committed evidence record and its reply, judged by the base's judge and this one.

    `SDLC_BASE=<commit> uv run --quiet --script replay.py` from the checkout's root. Each record is read
    from the parent of the commit that removed its folder, and filed with its reply in a scratch folder;
    the tree is left as it was. It exits 1 on a citation the base's judge took and this one refuses, or
    one refused as never ran whose command, leading `cd` dropped, starts a recorded call or follows a
    separator in one. It prints every citation only this judge takes, and for each line of a committed
    `runs/never-ran.jsonl` whether its citation, judged on the runs before its mend, would now pass.
    """

    from __future__ import annotations

    import json
    import os
    import re
    import subprocess
    import sys
    import tempfile
    import types
    from pathlib import Path

    JUDGE = "plugins/factory/scripts/evidence.py"
    RECORD = re.compile(r"^(?P<folder>.*/(?P<name>\d{3,}-[^/]+))/build/(?P<stem>[a-z]+-\d+)"
                        r"(?:\.(?P<role>[a-z-]+))?\.evidence\.md$")  # fmt: skip


    def git(*args: str) -> str:
        done = subprocess.run(["git", *args], capture_output=True, check=True)
        return done.stdout.decode("utf-8", "replace")


    def judge(source: str, name: str) -> types.ModuleType:
        """An `evidence.py` of its own, its `factory` the few names it reaches: a committed record is
        vouched for here, and its text already holds the placeholders."""
        module = types.ModuleType(name)
        exec(compile(source, name, "exec"), module.__dict__)

        def placeholders(text: str, root: Path) -> str:
            return text.replace(root.as_posix(), f"<path-to-clone>/.claude/worktrees/{root.name}")

        def own_folder(text: str, slug: str) -> str:
            number = slug.split("-", 1)[0]
            return re.sub(rf"\bwork/{number}\*?+(?![\w-])", f"work/{slug}", text)

        module.factory = types.SimpleNamespace(
            vouched=lambda *a: True, _vouch=lambda *a: None, _placeholders=placeholders,
            _own_folder=own_folder, evidence_redact=lambda root: (),
        )  # fmt: skip
        return module


    def removed(pathspec: str) -> list[tuple[str, str]]:
        """Each `(commit before, path)` of the files matching `pathspec` a commit removed."""
        out, commit = [], ""
        log = git("log", "--no-renames", "--diff-filter=D", "--name-only", "--format=@%H", "--",
                  pathspec)  # fmt: skip
        for line in log.splitlines():
            if line.startswith("@"):
                commit = line[1:]
            elif line:
                out.append((f"{commit}^", line))
        return out


    def blobs(wanted: list[tuple[str, str]]) -> dict[tuple[str, str], str]:
        """The text of each `(commit, path)` that is there, by one `git cat-file --batch`."""
        asked = "".join(f"{commit}:{path}\n" for commit, path in wanted).encode()
        out = subprocess.run(["git", "cat-file", "--batch"], input=asked, capture_output=True,
                             check=True).stdout  # fmt: skip
        texts, at = {}, 0
        for key in wanted:
            end = out.index(b"\n", at)
            head = out[at:end].split()
            at = end + 1
            if head[-1] == b"missing":
                continue
            size = int(head[-1])
            texts[key] = out[at : at + size].decode("utf-8", "replace")
            at += size + 1
        return texts


    def refused(module, root: Path, rel: str, record: str, reply: str, text: str, role: str):
        """Each problem `module` finds in reply `text`, filed at `rel` with `record` beside it."""
        for path, held in ((root / record, text[0]), (root / rel, text[1])):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(held, encoding="utf-8", newline="\n")
        return module.evidence_problems(root, root, root / rel, role)


    def starts(command: str, calls: list[dict], key) -> str | None:
        """The call that `command` starts or follows a separator in, ending where a command does."""
        held = re.sub(r"^\s*(?:! )?\s*cd\s+[^&;|\n]+?\s*(?:&&|;|\n)\s*", "", command.removeprefix("! "))
        words = r"\s+".join(re.escape(w) for w in key(held).split())
        if not words:
            return None
        found = re.compile(rf"(?:^|[;&|\n(`])[ \t]*{words}\s*(?:2>&1\s*)?(?=$|[;&|\n)`]|#)")
        return next((c["command"] for c in calls if found.search(re.sub(r"\\+", r"\\", c["command"]))),
                    None)  # fmt: skip


    def before_mend(text: str, mend: str) -> str:
        """A record's `text` with only the runs before the mend, or the reask, `mend` names."""
        task = "reask" if mend.endswith(" reask") else "mend"
        runs = re.split(r"(?m)^(?=## Run )", text)
        for i, run in enumerate(runs):
            if (m := re.search(r"(?m)^Task: (.*)$", run)) and m.group(1).endswith(task):
                return "".join(runs[:i])
        return text


    def main() -> int:
        base = judge(git("show", f"{os.environ['SDLC_BASE']}:{JUDGE}"), "base_evidence")
        new = judge(Path(JUDGE).read_text(encoding="utf-8"), "new_evidence")
        pairs = []
        for commit, path in removed("*.evidence.md"):
            if m := RECORD.match(path):
                role = m["role"]
                rel = f"reviews/{m['stem']}/{role}.md" if role else f"build/{m['stem']}.md"
                pairs.append((commit, path, m["folder"], m["name"], rel, role or "builder"))
        texts = blobs([(c, p) for c, path, f, _, rel, _ in pairs for p in (path, f"{f}/{rel}")])
        counts = {"records": 0, "no reply": 0, "citations": 0, "both take": 0, "both refuse": 0}
        worse, false, better = [], [], []

        def shown(command: str) -> str:
            return new._shown(new._redacted(command))

        with tempfile.TemporaryDirectory() as scratch:
            for k, (commit, path, folder, name, rel, role) in enumerate(pairs):
                reply = texts.get((commit, f"{folder}/{rel}"))
                if reply is None:
                    counts["no reply"] += 1
                    continue
                counts["records"] += 1
                root = Path(scratch) / str(k) / name
                record = path.removeprefix(f"{folder}/")
                held = (texts[commit, path], reply)
                old, now = (refused(m, root, rel, record, reply, held, role) for m in (base, new))
                place = new.factory
                read = place._placeholders(place._own_folder(reply, name), root)
                calls = new.read_evidence_record(texts[commit, path])
                longer = {shown(c): [shown(c), shown(more)] for c, more in base._cited(read) or []}
                for command in new.cited_commands(read) or []:
                    counts["citations"] += 1
                    at, text = f"{name} {rel}", shown(command)
                    then = [p for p in old if any(p.startswith(f"{rel}: `{t}`: ")
                                                  for t in longer.get(text, [text]))]  # fmt: skip
                    here = [p for p in now if p.startswith(f"{rel}: `{text}`: ")]
                    if here and not then:
                        worse.append(f"{at}: {here[0]}")
                    elif then and not here:
                        better.append(f"{at}: `{text}`\n    was: {then[0].partition(f'`{text}`')[2][:300]}")
                    else:
                        counts["both refuse" if here else "both take"] += 1
                    if any(new.CITED_NEVER_RAN in p for p in here):
                        if ran := starts(command, calls, new._command_key):
                            false.append(f"{at}: `{text}` ran in `{shown(ran)}`")
            print(f"# Taken only by this judge: {len(better)}")
            print("\n".join(better))
            lines = removed("*/runs/never-ran.jsonl")
            told = blobs(lines)
            print("\n# Each recorded never-ran citation, on the runs before its mend")
            for k, (commit, path) in enumerate(lines):
                folder, name = path.rsplit("/", 2)[0], path.split("/")[-3]
                for line in told[commit, path].splitlines():
                    row = json.loads(line)
                    stem = re.sub(r"^reviews/([^/]+)/(.*)\.md$", r"build/\1.\2", row["reply"])
                    record = f"{stem.removesuffix('.md')}.evidence.md"
                    text = blobs([(commit, f"{folder}/{record}")]).get((commit, f"{folder}/{record}"))
                    role = "behaviour" if row["reply"].endswith("behaviour.md") else "builder"
                    root = Path(scratch) / f"never-{k}" / name
                    held = (before_mend(text or "", row["mend"]), f"## Evidence\n\n$ {row['cited']}\n")
                    found = refused(new, root, row["reply"], record, "", held, role)
                    verdict = "still refused" if found else "passes"
                    print(f"{verdict}: {name} {row['mend']} ({row['shape']}): `{row['cited']}`")
        print(f"\n# Taken by the base's judge and refused by this one: {len(worse)}")
        print("\n".join(worse))
        print(f"\n# Refused as never ran, though a call ran it: {len(false)}")
        print("\n".join(false))
        print("\n" + ", ".join(f"{v} {k}" for k, v in counts.items()))
        return 1 if worse or false or not counts["records"] else 0


    if __name__ == "__main__":
        sys.exit(main())
    PYEOF
    time SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script .sdlc/work/550-evidence-citations-by-what-ran/replay.py > "$TMPDIR/replay.txt" 2>&1; tail -c 9000 "$TMPDIR/replay.txt"
Exit: 0
Output:
    passes: 517-retire-factory-spec behaviour 1 (pipe): `uv run --quiet --script plugins/factory/scripts/factory.py start --help | head -8`
    passes: 514-tests-502-left behaviour 1 (inside): `git diff $(git merge-base HEAD main) --stat -- scripts/board.html`
    passes: 514-tests-502-left behaviour 1 (inside): `git diff $(git merge-base HEAD main) --stat`
    passes: 513-autopilot-takes-scoped-seeds behaviour 1 (pipe): `uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview --seeds 2026-12-21-8 2>&1 | head -30`
    passes: 511-checks-know-their-base behaviour 1 (pipe): `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_acceptance.py tests/test_train.py tests/test_land.py -k "base or SDLC or merge_base or warning or stack" 2>&1 | tail -15`
    passes: 511-checks-know-their-base behaviour 1 (chain): `grep -cF 'names `"$SDLC_BASE"`, quoted, and never `git merge' plugins/factory/agents/builder.md; grep -cF '`git diff --quiet "$SDLC_BASE" -- <file>`' plugins/factory/agents/builder.md
    passes: 508-supervisor-reads-less behaviour land-2 (pipe): `uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook | head -20; echo EXIT $?`
    passes: 507-docs-point-at-the-code behaviour 1 (pipe): `uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/tes
    passes: 507-docs-point-at-the-code behaviour land-1 (pipe): `uv run --group dev pytest -q -n 2 tests/test_feature_map.py tests/test_metrics.py tests/test_factory_docs.py -k "agents_md or every_factory_module or reference or run_record or co
    passes: 507-docs-point-at-the-code behaviour land-1 (pipe): `uv run --group dev pytest -q tests/test_modules.py -k every_factory_module 2>&1 | tail -3`
    passes: 505-tests-nits-from-502 behaviour 1 (pipe): `uv run --group dev pytest -q tests/test_train.py -k "landing_reask_with_no_mend or takes_every_step" -rs 2>&1 | tail -5`
    passes: 503-remove-older-deploy-shim behaviour 1 (unseen): `grep -rn "older_deploy" scripts tests docs AGENTS.md; grep -nE 'older-deploy-record' .sdlc/deprecations.toml; grep -n "test_a_deploy_record_from_before" tests/test_deploy.py; tr -s

    # Taken by the base's judge and refused by this one: 0


    # Refused as never ran, though a call ran it: 0


    1107 records, 0 no reply, 3837 citations, 3790 both take, 46 both refuse

### Call 24

Command:
    grep -n "^# \|^still refused" "$TMPDIR/replay.txt" | cut -c1-220; sed -n '1,45p' "$TMPDIR/replay.txt" | cut -c1-420; c=$(git log --diff-filter=D --format=%H -1 -- '*507-docs-point-at-the-code/runs/never-ran.jsonl'); echo "== 507"; git show "$c^:.sdlc/work/507-docs-point-at-the-code/build/round-1.behaviour.evidence.md" | grep -nE "^## Run|^Task|^Session|tests/test_feature_map" | cut -c1-260
Exit: 0
Output:
    # Taken by the base's judge and refused by this one: 0


    # Refused as never ran, though a call ran it: 0


    1107 records, 0 no reply, 3837 citations, 3790 both take, 46 both refuse
    == 507
    5:## Run 1
    7:Session: e989ae9a-8946-4579-95b0-bbff99233843
    8:Task: review
    28:     tests/test_feature_map.py       |  64 +++++++++++
    40:    cd <path-to-clone>/.claude/worktrees/507-docs-point-at-the-code && uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_c
    102:## Run 2
    104:Session: 3b8c4688-e7c4-4514-bd8a-92bdf5aaec6b
    105:Task: mend
    111:    uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_modules.py::test_the_docs_name_every_factory_m
    135:    tests/test_feature_map.py:370:def test_agents_md_architecture_stays_a_map() -> None:
    136:    tests/test_feature_map.py:408:def test_docs_spell_each_constant_as_the_code_does() -> None:
    146:    uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_modules.py::test_the_docs_name_every_factory_m

### Call 25

Command:
    cat > "$TMPDIR/multi.py" <<'PYEOF'
    import importlib.util, json, os, re, subprocess, sys
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("replay", ".sdlc/work/550-evidence-citations-by-what-ran/replay.py")
    r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
    new = r.judge(Path(r.JUDGE).read_text(), "new")
    for commit, path in r.removed("*/runs/never-ran.jsonl"):
        folder = path.rsplit("/", 2)[0]; name = path.split("/")[-3]
        for line in r.git("show", f"{commit}:{path}").splitlines():
            row = json.loads(line)
            if "<<" not in row["cited"]: continue
            stem = re.sub(r"^reviews/([^/]+)/(.*)\.md$", r"build/\1.\2", row["reply"])
            rec = r.before_mend(r.git("show", f"{commit}:{folder}/{stem}.evidence.md"), row["mend"])
            calls = new.read_evidence_record(rec)
            key = new._command_key(row["cited"])
            hits = [c for c in calls if new._command_key(c["command"]).startswith(key[:120]) or key[:80] in new._command_key(c["command"])]
            print(name, row["mend"], row["shape"], "calls alike:", len(hits), "exact start:", [new._command_key(c["command"]).startswith(key) for c in hits])
            for c in hits:
                print("   split reason:", new._split(c["command"])[1], "nested:", new._nested(c["command"]) is not None)
                # the citation as a reply holds it: through the heredoc's closing line
                text = "## Evidence\n\n$ " + c["command"] + "\n"
                [first, *rest] = new.cited_commands(text)
                print("   through its EOF:", bool(new._found(calls, [], first, name) or new._inside(calls, first, name)), len(first), len(c["command"]))
    PYEOF
    uv run --group dev python "$TMPDIR/multi.py"
Exit: 0
Output:
    542-github-remote-through-ssh-alias behaviour land-1 inside calls alike: 1 exact start: [True]
       split reason: it holds a `$(…)` or backtick substitution nested: True
       through its EOF: True 1323 1385
    542-github-remote-through-ssh-alias behaviour land-1 reask alike calls alike: 1 exact start: [True]
       split reason: None nested: True
       through its EOF: True 1348 1413
    526-ranking-cut-says-judged behaviour land-1 inside calls alike: 1 exact start: [True]
       split reason: it holds a `$(…)` or backtick substitution nested: True
       through its EOF: True 1559 1588

### Call 26

Command:
    sed -n 612,640p plugins/factory/scripts/evidence.py; echo ...; sed -n 930,1330p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        text before the first `|` ran), `chain` (two or more commands, no `|`, each of which ran), `cd`
        (it starts with `cd`), `alike` (a call starts with its first word, as the refusal's `it ran …`
        names them), else `unseen`. A `2>&1`, which only merges output, is left out of either. Pure."""

        def ran(command: str) -> bool:
            merged = " ".join(w for w in _command_words(command) if w != "2>&1")
            return any(_found(calls, [], c, name) for c in (command, merged))

        if inside:
            return SHAPE_INSIDE
        bare = text.removeprefix(NEGATED)
        parts, reason = _split(bare)
        seps = [sep for sep, _ in parts]
        if reason is None and "|" in seps:
            before = parts[0][1] + "".join(f" {s} {t}" for s, t in parts[1 : seps.index("|")])
            if ran(before):
                return SHAPE_PIPE
        elif reason is None and len(parts) > 1:
            if all(ran(part) for _, part in parts):
                return SHAPE_CHAIN

### Call 27

Command:
    cat > "$TMPDIR/fix4.py" <<'PYEOF'
    from pathlib import Path
    t = Path("tests/test_evidence_record.py"); x = t.read_text(encoding="utf-8")
    def sub(o, n, c=1):
        global x
        assert x.count(o) == c, (x.count(o), o); x = x.replace(o, n)
    sub('''        for cited in (f"cd {dir} && {PYTEST}", f"cd {dir}; {PYTEST}", f"cd {dir}\\n{PYTEST}"):
    ''', '''        for cited in (f"cd {dir} && {PYTEST}", f"cd {dir}; {PYTEST}"):
    ''')
    sub('''    for joined in (" && ", " ; ", "; ", "\\n", " &&\\n"):
    ''', '''    for joined in (" && ", " ; ", "; "):
    ''')
    sub('''    # A pipeline whose first stage opens a heredoc is one command too.
    ''', '''    # A newline joins as a `;` does, and an echoed exit is dropped, as from a citation of one.
        lines = "\\n".join(parts)
        assert [c for c, _ in ev._found(green, [], lines, NAME)] == list(parts)
        assert _parted(tmp_path, f'{chain}; echo "exit: $?"', green) == []
        # A command holding a substitution is one of the chain's, run as it is written.
        diff = "git diff $(git merge-base HEAD main) --stat"
        assert _parted(tmp_path, f"{diff} && {chain}", [_call(diff, 0), *green]) == []
        # A pipeline whose first stage opens a heredoc is one command too.
    ''')
    sub('''    row = "ruff check . && pytest -q"
    ''', '''    assert _parted(tmp_path, "pytest -q", [_call("pytest -q 2>&1", 0)]) == [], "only merged"
        row = "ruff check . && pytest -q"
    ''')
    t.write_text(x, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/fix4.py"; uv run --group dev pytest -q tests/test_evidence_record.py -k "within_a_call or leading_cd_is or as_written_is or cited_chain_is or inside_an_unsplit or however_escaped or hides_no_run" 2>&1 | grep -E "^E  |^FAILED|passed" | cut -c1-240
Exit: 0
Output:
    E       assert ['build/round...t --check .`'] == []
    E
    E         Left contains one more item: 'build/round-1.md: `ruff format --check .; ruff check .; pytest -q | tail -3; echo "exit: $?"`: the session never ran it; it ran `ruff check .`, `ruff format --check .`'
    E         Use -v to get more diff
    FAILED tests/test_evidence_record.py::test_a_cited_chain_is_read_as_its_commands
    1 failed, 6 passed, 126 deselected in 10.98s

### Call 28

Command:
    cat > "$TMPDIR/fix5.py" <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); s = p.read_text(encoding="utf-8")
    def sub(o, n):
        global s
        assert s.count(o) == 1, (s.count(o), o); s = s.replace(o, n)
    sub('''    """Citation `text`'s commands when it joins two or more by `&&`, `;` or a newline (550 R4), a
        pipeline one of them; empty for any other: one holding `||`, whose commands may not all have
        been meant to run, one led by `! `, which negates its first alone, and one kept whole."""
        parts, reason = _split(text)
        if reason or text.startswith(NEGATED) or any(sep == "||" for sep, _ in parts):
            return []
    ''', '''    """Citation `text`'s commands when it joins two or more by `&&`, `;` or a newline (550 R4), a
        pipeline one of them, an echoed exit dropped; empty for any other, one led by `! `, which
        negates its first alone, included."""
        parts = (_nested(ECHO_EXIT_RE.sub("", text)) or [[]])[-1]
        if text.startswith(NEGATED) or not {sep for sep, _ in parts} <= {"", "&&", ";", "|"}:
            return []
    ''')
    sub('''    """The commands of a call `_split()` kept whole, as `command_parts()` gives a call's (550 R5): a
        list of parts for the call itself and one for each `$(…)`, backtick, `( … )` and `<( … )` in it,
        each command standing where the shell runs one.''', '''    """Every command in a call, one `_split()` keeps whole included, as `command_parts()` gives a
        call's (550 R5): a list of parts for each `$(…)`, backtick, `( … )` and `<( … )` in it, then,
        last, the call's own, each command standing where the shell runs one.''')
    sub('''    opener = None

    ''', '''    opener: tuple[dict, int] | None = None

    ''')
    sub('''            pending.append((m.group(3), m.group(1) == "-", bool(m.group(2))))
                opener, i = (len(stack), len(top["parts"])), m.end()
                continue
    ''', '''            if pending and opener != (top, len(top["parts"])):
                    return None
                pending.append((m.group(3), m.group(1) == "-", bool(m.group(2))))
                opener, i = (top, len(top["parts"])), m.end()
                continue
    ''')
    sub('''            end = _heredoc_end(command, i + 1, pending)
                if end is None:
                    return None
                pending.clear()
                # The body is the text of the command that opens it, or, past that one, of none.
                if opener != (len(stack), len(top["parts"])):
                    cut(i, ";")
                    top["start"] = end
                i = end
                continue
    ''', '''            end = _heredoc_end(command, i + 1, pending)
                if end is None or opener[0] is not top:
                    return None
                pending.clear()
                # The body is the text of the command that opens it, never of one after it on its line.
                if (k := opener[1]) < len(top["parts"]):
                    cut(i, ";")
                    top["parts"][k] = (top["parts"][k][0], top["parts"][k][1] + command[i:end])
                    top["start"] = end
                i = end
                continue
    ''')
    sub('''# A never-ran citation inside a call `command_parts()` kept whole (473, `_unsplit_run()`): said
    # after''', '''# A never-ran citation inside a call the script can't read (473, `_unread_run()`): said after''')
    sub(''' `CITED_NEVER_RAN`'s words, so its mend's cause stays `never-run`, with the reason.
    CITED_UNSPLIT''', '''
    # `CITED_NEVER_RAN`'s words, so its mend's cause stays `never-run`, with the reason.
    CITED_UNSPLIT''')
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/fix5.py"; grep -n "said after" -A3 plugins/factory/scripts/evidence.py; uv run --group dev ruff check plugins/factory/scripts/evidence.py; uv run --group dev ruff format plugins/factory/scripts/evidence.py; uv run --group dev pytest -q tests/test_evidence_record.py -k "within_a_call or leading_cd_is or as_written_is or cited_chain_is or inside_an_unsplit or however_escaped or hides_no_run" 2>&1 | grep -E "^E  |^FAILED|passed" | cut -c1-240
Exit: 0
Output:
    1094:# A never-ran citation inside a call the script can't read (473, `_unread_run()`): said after
    1095-# `CITED_NEVER_RAN`'s words, so its mend's cause stays `never-run`, with the reason.
    1096-CITED_UNSPLIT = "which the script can't split into its commands"
    1097-
    E501 Line too long (120 > 100)
        --> plugins/factory/scripts/evidence.py:1163:101
         |
    1161 |     """Every command in a call, one `_split()` keeps whole included, as `command_parts()` gives a
    1162 |     call's (550 R5): a list of parts for each `$(…)`, backtick, `( … )` and `<( … )` in it, then,
    1163 |     last, the call's own, each command standing where the shell runs one. Quoted text, a comment, a heredoc's body and a
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^
    1164 |     parenthesis inside a word (an array's, a function's) hold none. None when the script can't tell
    1165 |     a command from text: a quote or a bracket left open, or a heredoc it can't read."""
         |

    Found 1 error.
    1 file left unchanged
    7 passed, 126 deselected in 11.38s
    [This command modified 1 file you've previously read: plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 29

Command:
    cat > "$TMPDIR/fix6.py" <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); s = p.read_text(encoding="utf-8")
    def sub(o, n):
        global s
        assert s.count(o) == 1, (s.count(o), o); s = s.replace(o, n)
    def cut(start, end, new):
        global s
        assert s.count(start) == 1, (s.count(start), start)
        a = s.index(start); b = s.index(end, a); s = s[:a] + new + s[b:]

    sub('''run the change being `RUNS_THE_CHANGE`) ends with `## Evidence`: each command its claims rest on,
    cited as `$ <command>`, exactly as it ran it (`cited_commands()`).''', '''run the change being `RUNS_THE_CHANGE`) ends with `## Evidence`: each command its claims rest on,
    cited as `$ <command>` (`cited_commands()`).''')
    cut("The judgement (`_judged()`, the one judge", "Refused runs (322).", '''The judgement (`_judged()`, the one judge, whose problems' words `evidence_problems()` gives and
    whose never-ran findings `never_ran_findings()` gives, 490). A citation is matched by what ran, not
    by how it is worded (550): the first of these readings that finds a run judges it.

    1. As written (`_expected_run()`): a call that is that command, or holds it as one of its commands
       or several in a row with the same separators between (`command_parts()`), never one that only
       holds its words. Its latest run is judged, whole or as a part whose exit the call tells, so a
       green `fix && X` clears an earlier red `X`.
    2. Without its leading `cd <dir>`, whatever the directory, as in 1 (`_bare_cd()`): where the
       session was is never read. Then as the commands of its `&&`, `;` or newline chain, a pipeline one
       of them (`_chain()`): run only when each was, each judged by its own latest run and named against
       the chain. A chain holding `||` or led by `! ` is never split.
    3. Inside a call the script can't split, at a command's place (`_inside()`, `_nested()`): a
       `$(…)`'s, a subshell's, a background job's. Its exit is never told. Words that are an argument,
       or a line of a heredoc's body, are no run.
    4. As a call the harness refused (below); else, when a call printed that `$ ` line, as copied
       output, no citation; else never run.

    A run with no exit is a problem, and, for the builder and the resolver, so are one that exited
    non-zero and one whose exit its call doesn't tell (`_part_exit()`); each names the command, and its
    mend names each. For a role in `RUNS_THE_CHANGE` the behaviour check's failing command is its
    finding, never a stop. Set aside in every match: runs of whitespace, an echoed exit
    (`; echo "exit: $?"`), a `2>&1` the call's command has and the citation's hasn't, and how many
    backslashes stand together (`_folded()`), which Markdown's escaping doubles. A credential, and a
    host's `[evidence] redact` match, is redacted in both as the record redacts it, so a record written
    before a pattern was set still matches. A file read never run (one `cat`, `head`, `tail` or
    `sed -n`) is refused in words saying a file read with the Read tool is no command (278).

    Paths (300). A reply is read through `_own_folder()` then `_placeholders()`, as the record was
    written (498), so a path cited raw or as `<path-to-clone>` names the same run, and so does the
    change's own folder cited by its bare number, `work/NNN`, `work/NNN/…` or `work/NNN*`. One way
    only (`_cloned()`): a bare `<path-to-clone>` in a citation may stand for the main checkout or this
    change's own worktree under `.claude/worktrees/`, while a citation that spells out a worktree
    names only that worktree's runs, so it never borrows a run in the main checkout or another
    change's worktree.

    ''')
    cut("Doubled backslashes (402).", "Never-ran shapes (490 R1, R6).", '''A part's exit (249, 263). A call is split at its `|`, `;`, `&&`, `||` and newlines
    (`command_parts()`, quotes respected; a heredoc split around, its body kept with the command that
    opens it, 352; a `#` comment ending at its newline, its text no part, 356; a line holding only
    whitespace adding none, 414). The call's exit is a part's own only for the last stage of the last
    command, or of any command in a trailing `&&` run when the call exited 0, so `pytest … | tail` never
    passes a failed pytest, and its refusal says to run it unpiped or after `set -o pipefail`, under
    which every stage is read as the last, but for a `! ` citation's earlier stage a non-zero exit,
    which a later stage may have given (300). Several commands in a row take the last one's.

    A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its reply over the one it
    answers, so its run's header keeps that reply's citations as a digest (`citations_digest()`),
    `Replaced: <digest>` after `Task:` (337), which every reader of calls skips.

    ''')
    sub('''(`never_ran_findings()`): the citation and the calls its refusal names, as it quotes them, and its
    shape (`_never_ran_shape()`), the first that holds of `inside` (it ran inside a call kept whole),
    `pipe` (it holds a `|` and its text before the first `|` ran, whole, as a part or as the rest of a
    `cd` home), `chain` (two or more commands with no `|`, each of which ran), `cd` (it starts with
    `cd`), `alike` (a call starts with its first word, the refusal's `it ran …`) and `unseen`, in
    `factory.py`'s `NEVER_RAN_SHAPES` order. A file read cited and a copied reply's refusal are none.
    ''', '''(`never_ran_findings()`): the citation and the calls its refusal names, as it quotes them, and its
    shape (`_never_ran_shape()`), the first that holds of `inside` (a call whose commands the script
    can't read holds its words, for an open quote or a heredoc it can't read, `_unread_run()`), `pipe`
    (it holds a `|` and its text before the first `|` ran), `chain` (two or more commands with no `|`,
    each of which ran, joined by `||` or led by `! `), `cd` (it starts with `cd`), `alike` (a call starts
    with its first word, the refusal's `it ran …`) and `unseen`, in `factory.py`'s `NEVER_RAN_SHAPES`
    order. A file read cited is none.
    ''')
    cut("Multi-line citations (263).", "Negation (255).", '''Multi-line citations (263). A citation whose quote or heredoc is still open at a line's end, or
    whose line ends in `\\\\`, reads on through the lines after it, as the shell would. The lines after a
    heredoc's closing one are output: a citation read that far is the first commands of the call that
    ran it.

    ''')
    sub('''    """Every command in a call, one `_split()` keeps whole included, as `command_parts()` gives a
        call's (550 R5): a list of parts for each `$(…)`, backtick, `( … )` and `<( … )` in it, then,
        last, the call's own, each command standing where the shell runs one. Quoted text, a comment, a heredoc's body and a
        parenthesis inside a word (an array's, a function's) hold none. None when the script can't tell
        a command from text: a quote or a bracket left open, or a heredoc it can't read."""''', '''    """Every command in a call, one `_split()` keeps whole included, as `command_parts()` gives a
        call's (550 R5): a list of parts for each `$(…)`, backtick, `( … )` and `<( … )` in it, then,
        last, the call's own. Quoted text, a comment, a heredoc's body and a parenthesis inside a word
        (an array's, a function's) hold none. None when the script can't tell a command from text: a
        quote or a bracket left open, or a heredoc it can't read."""''')
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/fix6.py" && uv run --group dev ruff check plugins/factory/scripts && uv run --group dev ruff format --check plugins/factory/scripts; wc -l plugins/factory/scripts/evidence.py; sed -n 28,135p plugins/factory/scripts/evidence.py; grep -nE "home|_home|scratch|undoubl|copied|_part_run|_and_chain|_unsplit_run|_ran_in|CWD|<tmp>" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    Negation (255). A citation led by `! ` expects the command after it to exit non-zero, run bare or
    negated, so a check that something is gone passes when nothing matches and fails while a match
    remains; one never run still fails.

    No record, no judgement (280). A reply with no record the script can trust (none there, one it
    didn't write, or one whose latest run couldn't be written, which `agent` notes in
    `runs/unrecorded`, `UNRECORDED`, vouched in the records ledger, and a note it doesn't vouch for a
    stop for every reply, 298) is never judged on its own lines: its evidence is one problem naming
    the record.

    The refusals' words (`EVIDENCE_NO_SECTION`, `CITED_NEVER_RAN` and their kin) live here once;
    `factory.py`'s `mend_causes()` reads them back as each mend's cause (290).

    The line with `factory.py`. This module is loaded by path and bound to a live view of `factory.py`'s
    names as `factory`, reading none while it loads. It runs no process: of `factory.py` it reaches the
    records ledger (`vouched()`, `_vouch()`), `_placeholders()` and `_own_folder()` alone, so each stays
    6:or output, and the reply's own `exit:` lines and copied output are never read (244).
    43:4. As a call the harness refused (below); else, when a call printed that `$ ` line, as copied
    [This command modified 1 file you've previously read: plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 30

Command:
    cat > "$TMPDIR/prune.py" <<'PYEOF'
    import re
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); s = p.read_text(encoding="utf-8")
    o = '''each of which ran, joined by `||` or led by `! `), `cd` (it starts with `cd`), `alike` (a call starts
    with its first word, the refusal's `it ran …`) and `unseen`, in `factory.py`'s `NEVER_RAN_SHAPES`
    order. A file read cited is none.
    `agent` writes'''
    assert s.count(o) == 1
    s = s.replace(o, '''each of which ran, joined by `||` or led by `! `), `cd` (it starts with `cd`), `alike` (a call
    starts with its first word, the refusal's `it ran …`) and `unseen`, in `factory.py`'s
    `NEVER_RAN_SHAPES` order. A file read cited is none. `agent` writes''')
    p.write_text(s, encoding="utf-8", newline="\n")

    t = Path("tests/test_evidence_record.py"); x = t.read_text(encoding="utf-8")
    def sub(o, n, c=1):
        global x
        assert x.count(o) == c, (x.count(o), o); x = x.replace(o, n)
    def drop(name):
        """The top-level test or helper `name`, its decorators with it."""
        global x
        m = re.search(rf"(?m)^(?:@.*\n(?:[ )\]].*\n)*)*def {name}\(", x); assert m, name
        end = re.search(r"(?m)^(?:def |@|[A-Z_0-9]+ = |# -|# [A-Z0-9]|class )", x[x.index("\n", m.end()):])
        stop = x.index("\n", m.end()) + end.start()
        x = x[: m.start()] + x[stop:]

    for name in (
        "test_a_cd_into_the_session_s_own_checkout_is_satisfied", "_in_tree",
        "test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied",
        "test_a_cd_elsewhere_still_has_to_have_run", "_tree_runs",
        "test_a_cd_home_after_a_trip_elsewhere",
        "test_a_cd_home_matches_a_whole_call_that_moves_later",
        "test_a_cd_home_still_refuses_a_part_after_a_move_or_a_call_made_away",
        "_replied", "test_a_copied_reply_is_named_copied",
        "test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing",
        "test_a_reply_is_copied_only_when_its_session_ran_none_of_it",
        "test_a_copied_reply_keeps_every_problem",
        "test_a_failed_call_s_move_inside_the_checkout_moves_nothing",
        "test_a_failed_call_s_move_away_still_leaves",
        "test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing",
        "test_a_scratch_move_that_may_have_carried_still_leaves",
        "_chained", "test_an_and_chain_is_read_as_its_commands",
        "test_a_copied_reply_s_chain_counts_as_run",
    ):
        drop(name)
    sub('''# ---------------------------------------------------------------- 322: a `cd` home after a trip


    ''', "")
    sub('''# 436's shape: a scratch-repo check that starts at home and moves away inside itself.
    SCRATCH_TAIL = "uv run --script $S setup-commit"
    SCRATCH = f"S=$PWD/scripts/sdlc.py; D=$(mktemp -d); cd $D && git init -q && {SCRATCH_TAIL}"


    ''', "")
    sub('''# ---------------------------------------------------------------- 337: a copied reply

    DIFF = "git diff"
    READ = f"cd <path-to-clone>/.sdlc/work/{NAME} && cat intent.md; ls spec.md"


    ''', "")
    sub('''# ---------------------------------------------------------- 337 D1: a failed call moves nothing


    ''', "")
    sub('''are, and `record_runs()` reads each run's session, task and digest, a run with no call
        included; the digest is of the distinct citations as `_command_key()` reads them, in any
        order."""''', '''are; the digest is of the distinct citations, whitespace aside, in any order."""''')
    sub('''    assert factory.evidence.record_runs(marked) == [
            {"run": 1, "session": "s-1", "task": "review", "replaced": None},
            {"run": 2, "session": "s-2", "task": "reask", "replaced": "0123456789abcdef"},
        ]
    ''', "")
    sub('''    assert ev.record_runs(text) == [{"run": 1, "session": "s-1", "task": "build", "replaced": None}]
    ''', "")
    a = x.index("def test_a_citation_going_on_after_its_heredoc_names_its_call("); b = x.index("def test_output_pasted_under_a_heredoc_citation_breaks_nothing(")
    x = x[:a] + '''def test_a_citation_through_its_heredoc_is_its_call_s_first_commands(tmp_path) -> None:
        """542's shape (544 R1, 550 R1): a citation whose lines go on after its heredoc's `EOF` is read
        through that line, so the call that ran all of it holds it as its first commands: the behaviour
        check's passes, and the builder's exit is untold; one no call began with never ran."""
        ev = factory.evidence
        whole = f"{E2E}\\n{E2E_RUN}"
        ran = [_call(whole, 0, "a url"), _call("git status", 0)]
        for cited in (whole, f"cd <path-to-clone> && {whole}"):
            reply = f"Done.\\n\\n## Evidence\\n\\n```\\n$ {cited}\\n$ git status\\n```\\n\\nThat is all.\\n"
            rel = "reviews/round-1/behaviour.md"
            assert _judged(tmp_path, rel, reply, ran, role="behaviour") == [], cited
            found = _judged(tmp_path, "build/round-1.md", reply, ran)
            assert len(found) == 1 and ev.CITED_PART_RUN in found[0], found
        assert _parted(tmp_path, whole, [_call(E2E, 0)]) == [], "its exit told by a call of its own"
        for why, words in (("it ran in the background", ev.CITED_NO_EXIT),
                           (f"{ev.REFUSED_BEFORE_RUN[0]} x", ev.CITED_REFUSED)):  # fmt: skip
            found = _parted(tmp_path, whole, [_call(whole, None, why=why)], "behaviour")
            assert len(found) == 1 and words in found[0], found
        for calls in ([_call(whole.replace("print(url)", "print(1)"), 0)], [_call(E2E_RUN, 0)], []):
            for role in ("builder", "behaviour"):
                found = _parted(tmp_path, whole, calls, role)
                assert len(found) == 1 and ev.CITED_NEVER_RAN in found[0], (calls, found)


    ''' + x[b:]
    sub('''    """544 R1: lines after a cited heredoc that no call ran are pasted output, as ever: the
        citation is read through its `EOF`,''', '''    """544 R1: lines after a cited heredoc are output, never read: the citation is read through its
        `EOF`,''')
    a = x.index("def test_a_doubled_backslash_citation_is_judged_against_its_run("); b = x.index("REAL = \"327-round-selector-runs-script\"")
    x = x[:a] + '''def test_a_doubled_backslash_citation_is_judged_against_its_run(tmp_path) -> None:
        """402: a citation whose backslashes Markdown doubled is judged against the run it names, a
        refused one included; one naming no run that way never ran."""
        doubled = FIND.replace("\\\\", "\\\\\\\\")
        assert doubled != FIND
        assert _hooked(tmp_path, doubled) == []
        assert _hooked(tmp_path, f"! {RM}", doubled, role="behaviour") == []
        found = _hooked(tmp_path, doubled.replace("ls", "cat"))
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
        refused = [_call("printf 'a\\\\b'", None, why=DENIED)]
        found = _parted(tmp_path, "printf 'a\\\\\\\\b'", refused)
        assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found


    ''' + x[b:]
    # 473: only a call the script can't read
    a = x.index("def test_a_citation_inside_a_call_kept_whole_says_so("); b = x.index("def test_other_citations_read_as_before(")
    x = x[:a] + '''def test_a_citation_inside_a_call_kept_whole_says_so(tmp_path) -> None:
        """473: a citation no call ran, but whose words a call the script can't read holds (a quote left
        open, a heredoc it can't read), is refused as never run on its own, naming the call, the reason
        it stayed whole and to run the command on its own, for the builder and the behaviour check
        alike; its mend's cause stays `never-run`."""
        ev = factory.evidence
        unread = [u for u in UNSPLIT if u[1] in ("UNSPLIT_HEREDOC", "UNSPLIT_QUOTE")]
        assert len(unread) == 2
        for whole, reason in unread:
            for cited in (PYTEST, f"! {PYTEST}"):
                for role in ("builder", "behaviour"):
                    found = _parted(tmp_path, cited, [_call(whole, 0)], role)
                    assert len(found) == 1, (whole, role, found)
                    shown = " ".join(whole.split())
                    assert ev.CITED_NEVER_RAN in found[0] and ev.CITED_UNSPLIT in found[0], found
                    assert f"`{shown}`" in found[0] and getattr(ev, reason) in found[0], found
                    assert found[0].endswith("run it on its own and cite that run"), found
                    assert factory.mend_causes(role, found) == ["never-run"], found


    ''' + x[b:]
    sub('''    kept = _call(UNSPLIT[0][0], 0)
        assert _parted(tmp_path, "cat other.md"''', '''    kept = _call(f"{PYTEST}; echo 'open", 0)
        assert _parted(tmp_path, "cat other.md"''')
    sub('''    differ = [("\\\\u00a0", "\\\\u00a1"), ("\\\\u00a0", " "), ("\\\\\\\\", "\\\\x5c\\\\x5c"), ("\\\\x41", "B")]
    ''', '''    differ = [("\\\\u00a0", "\\\\u00a1"), ("\\\\u00a0", " "), ("\\\\x41", "B")]
    ''')
    sub('''    assert len(found) == 1 and ev.CITED_UNSPLIT in found[0], found
        assert found[0].startswith("build/round-1.md: `grep -c 'a''', '''    assert len(found) == 1 and ev.CITED_PART_RUN in found[0], found
        assert found[0].startswith("build/round-1.md: `grep -c 'a''')
    # 490
    sub('''        _call("echo $(uv run pytest -q tests/test_a.py)", 0),
    ''', '''        _call("uv run pytest -q tests/test_a.py; echo it's", 0),
    ''')
    sub('''["echo $(uv run pytest -q tests/test_a.py)"], finding''', '''["uv run pytest -q tests/test_a.py; echo it's"], finding''')
    sub('''        "uv run pytest -q tests/test_b.py",
            "uv run ruff format --check .",
        ], "the three''', '''        "uv run pytest -q tests/test_b.py",
            "uv run ruff format --check .",
        ], "the three''')
    sub('''        ("inside", "uv run pytest -q", ["echo $(uv run pytest -q)"]),
    ''', '''        ("inside", "uv run pytest -q", ["uv run pytest -q; echo it's"]),
    ''')
    sub('''        # 487's builder: the chain it ran as three calls.
            ("chain", "ruff format . ; ruff check . ; pytest -q",
             ["ruff format .", "ruff check .", "pytest -q"]),
            ("chain", "ruff check . || pytest -q", ["ruff check .", "pytest -q"]),
            ("cd", "cd /opt/elsewhere && pytest -q", ["pytest -q"]),
            ("cd", "cd <path-to-clone>/sub && make", ["make"]),
    ''', '''        ("chain", "ruff check . || pytest -q 2>&1", ["ruff check .", "pytest -q"]),
            ("chain", "! ruff check . && pytest -q", ["ruff check .", "pytest -q"]),
            ("cd", "cd /opt/elsewhere && pytest -q", ["make"]),
            ("alike", "uv run pytest -q", ["echo $(date) uv run pytest -q", "uv run ruff check ."]),
    ''')
    sub('''    `inside` a call kept whole, `pipe`''', '''    `inside` a call the script can't read, `pipe`''')
    sub('''CHAIN = "ruff format --check . && ruff check . && pytest -q"
    CHAIN_PARTS''', '''CHAIN_PARTS''')
    sub('''        "ruff format --check . ; ruff check . ; pytest -q",
            "ruff format --check . || pytest -q",''', '''        "ruff format --check . || pytest -q",''')
    sub('''    """490 R9: only a chain joined by `&&` alone, not led by `! `, each of whose commands ran, is
        read as its commands: one joined by `;` or `||`, one holding `|`, one led by `! ` and one with
        a command no call ran are still refused as never ran, though each other command ran alone."""''', '''    """490 R9, 550 R4: a chain holding `||`, one led by `! ` and one with a command, or a pipeline,
        no call ran are refused as never ran, though each other command ran alone."""''')
    sub('''    found = _chained(tmp_path, cited, calls)
    ''', '''    found = _parted(tmp_path, cited, calls)
    ''')
    sub('''# ------------------------------------------------------- 490 R8-R10: a cited `&&` chain's parts''', '''# ------------------------------------------------------- 490 R9: a chain never read as its parts''')
    # folded into the new tests
    sub('''    assert _parted(tmp_path, f"! cd /opt/x && {ABSENT}", [_call(ABSENT, 1)]) == []
        kept =''', '''    assert _parted(tmp_path, f"! cd /opt/x && {ABSENT}", [_call(ABSENT, 1)]) == []
        tailed = f"{PYTEST} | tail -3"
        assert _parted(tmp_path, f"cd /opt/x && {tailed}", [_call(tailed, 0)]) == [], "a pipeline"
        found = _parted(tmp_path, f"cd /opt/x && {PYTEST}", [_call(PYTEST, None, why=NO_VERDICT)])
        assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
        kept =''')
    sub('''            for role in ("builder", "behaviour"):
                    assert _never_ran(_parted(tmp_path, cited, green[:2], role)), (cited, role)
    ''', '''            again = _call(parts[1], 0)
                assert _parted(tmp_path, cited, [*red, again]) == [], "its latest run"
                for role in ("builder", "behaviour"):
                    assert _never_ran(_parted(tmp_path, cited, green[:2], role)), (cited, role)
    ''')
    t.write_text(x, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/prune.py" && uv run --group dev ruff format tests/test_evidence_record.py; uv run --group dev ruff check tests/test_evidence_record.py plugins/factory/scripts | tail -20; uv run --group dev pytest -q tests/test_evidence_record.py -n "${SDLC_CPUS:-2}" 2>&1 | grep -E "^E  |^FAILED|passed|rror" | cut -c1-300; git diff --stat; grep -n "^# ---" tests/test_evidence_record.py
Exit: 0
Output:
    58:# ---------------------------------------------------------------- R2, R3: the session's calls
    205:# ---------------------------------------------------------------- R4, R5, R6: the record
    600:# ---------------------------------------------------------------- R10: no reader is confused
    656:# ---------------------------------------------------------------- R7, R8, R9: one judge
    818:# ---------------------------------------------------------------- R12: the agents cite
    849:# ---------------------------------------------------------------- 249: a cited part of a call
    1121:# ---------------------------------------------------------------- 255: an expected non-zero exit
    1192:# ---------------------------------------------------------------- 263: what actually ran
    1327:# ---------------------------------------------------------------- 300: the path placeholder
    1430:# ---------------------------------------------------------------- 278: a file read, cited as run
    1501:# ---------------------------------------------------------------- 322: a run refused before it ran
    1690:# ---------------------------------------------------------------- 402: a hook's refusal, a `\\`
    1801:# ---------------------------------------------------------------- 354: a host's own redactions
    1907:# ---------------------------------------------------------------- 473: a call kept whole says why
    1990:# ---------------------------------------------------------------- 477: an ANSI-C escape's citation
    2065:# ---------------------------------------------------------------- 481: `$'…'` split, and its record
    2132:# ------------------------------------------------- 490: a never-ran refusal's record and shapes
    2237:# ------------------------------------------------------- 490 R9: a chain never read as its parts
    2262:# ------------------------------------------------------- 550: a citation matches by what ran
    [This command modified 2 files you've previously read: tests/test_evidence_record.py, plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 31

Command:
    cat > "$TMPDIR/others.py" <<'PYEOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for o, n in pairs:
            assert s.count(o) == 1, (path, s.count(o), o); s = s.replace(o, n)
        p.write_text(s, encoding="utf-8", newline="\n")

    edit("tests/test_evidence_record.py",
    ('''    `inside` a call the script can't read, `pipe` (its text before the first `|` ran), `chain` (each of its
        commands ran), `cd`, `alike` (a call starts with its first word), else `unseen`."""''',
    '''    `inside` a call the script can't read, `pipe` (its text before the first `|` ran), `chain`
        (each of its commands ran), `cd`, `alike` (a call starts with its first word), else
        `unseen`."""'''))
    edit("tests/test_factory_agent.py",
    ('''    if cause == "copied":
            # 337 R7: a fresh reask that ran one read and repeated the reply it replaced.
            cited = "uv run pytest -q tests/test_a.py"
            reply = _cited(folder, check, cited, [_call("git diff")])
            digest = factory.replaced_digest(reply)
            factory.evidence.write_evidence_record(
                root, folder, reply, "s-reask", "reask", [_call("cat intent.md", 1)], digest
            )
            return "behaviour", judged(check, "behaviour")
    ''', ""),
    ('''@pytest.mark.parametrize("cause", [c for c in factory.run_records.MEND_CAUSE_NAMES if c != "other"])
    ''', '''# 550 R14: `copied` is a cause only an earlier change's record holds.
    @pytest.mark.parametrize(
        "cause", [c for c in factory.run_records.MEND_CAUSE_NAMES if c not in ("copied", "other")]
    )
    '''),
    ('''    runs = factory.evidence.record_runs(record.read_text(encoding="utf-8"))
        assert [(r["task"], r["replaced"]) for r in runs] == [
            ("build", None), ("mend", None), ("reask", digest)
        ]  # fmt: skip
    ''', '''    assert [h[1:] for h in _run_headers(record)] == [
            ["Task: build"], ["Task: mend"], ["Task: reask", f"Replaced: {digest}"]
        ]  # fmt: skip
    '''),
    ('''    never-ran ones get one: never a file read cited (`read-cited`) nor a copied reply's."""''',
    '''    never-ran ones get one: never a file read cited (`read-cited`). A reply that repeats the one
        it replaced, its session having run none of it, is never ran like any other (550 R14)."""'''),
    ('''    # A copied reply's refusals are `copied`, never never ran.
    ''', '''    # A reply that repeats the one it replaced.
    '''),
    ('''    assert ev.CITED_COPIED in ev.evidence_problems(root, folder, target, "builder")[0]
        assert ev.never_ran_findings(root, folder, target, "builder") == []
    ''', '''    found = ev.never_ran_findings(root, folder, target, "builder")
        assert [f["cited"] for f in found] == ["make"], found
        problems = ev.evidence_problems(root, folder, target, "builder")
        assert factory.mend_causes("builder", problems) == ["never-run"], problems
    '''))
    edit("tests/test_land.py",
    ('''    # 337 R7: the mend's fresh session ran nothing and repeated the reply it replaced: copied.
    ''', '''    # The mend's fresh session ran nothing and repeated the reply it replaced.
    '''),
    ('''"behaviour land-1 no-record", "behaviour land-1 reask copied"''',
    '''"behaviour land-1 no-record", "behaviour land-1 reask never-run"'''))
    edit("tests/test_modules.py",
    ('''"REPLACED", "RUN_FIELD_RE", "record_runs", "citations_digest",
        "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
        "BARE_TMP", "_scratch",
        "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "_home_walk",
        "_home_run", "HEREDOC_RE", "_still_open",
        "cited_commands", "_cited",
    ''', '''"REPLACED", "citations_digest",
        "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "HEREDOC_RE", "_still_open",
        "cited_commands",
    '''),
    ('''"_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
    ''', '''"_part_exit", "NEGATED", "_expected_run", "_flipped",
    '''),
    ('''"CITED_REFUSED", "CITED_COPIED", "REFUSED''', '''"CITED_REFUSED", "REFUSED'''),
    ('''    "_refused_why", "_not_executed",
        "_ran_in", "_copied",
    ''', '''    "_not_executed",
    '''),
    ('''    # 490: one judgement, its never-ran findings and their shapes, and the `&&` chain's reading.
    ''', '''    # 490: one judgement, its never-ran findings and their shapes.
    '''),
    ('''"SHAPE_UNSEEN", "_ran_as_cited", "_never_ran_shape", "MOVES",
        "_and_chain",
    ''', '''"SHAPE_UNSEEN", "_never_ran_shape",
        # 550: the readings a citation's run is looked up by.
        "BACKSLASHES_RE", "_folded", "Run", "_keys", "_rows", "_run_in", "_named", "LEADING_CD_RE",
        "_bare_cd", "_chain", "_found", "SEPARATOR_RE", "_nested", "_inside", "WORD_EDGE",
        "_unread_run", "_wrong",
    '''),
    ('''    """305, 544: the marks the evidence check reads a session's own checkout and a scratch
        directory by are the ones `_placeholders()` writes."""''',
    '''    """305: the mark the evidence check reads a checkout by is the one `_placeholders()`
        writes."""'''),
    ('''    assert factory.evidence.BARE_TMP == factory.run_records.TMP_MARK
    ''', ""))
    edit("tests/test_retro.py",
    ('''        "behaviour land-1 read-cited\\ncode 3 no-record\\napprover 2 made-up,also-made-up\\n",
    ''', '''        "behaviour land-1 read-cited,copied\\ncode 3 no-record\\napprover 2 made-up,also-made-up\\n",
    '''),
    ('''    assert counts["causes"] == {"never-run": 1, "no-exit": 1, "read-cited": 1, "other": 1}
    ''', '''    # `copied` is no stop's cause since 550, and an earlier change's still counts as itself.
        assert counts["causes"] == {
            "never-run": 1, "no-exit": 1, "read-cited": 1, "copied": 1, "other": 1
        }  # fmt: skip
    '''))
    PYEOF
    uv run --group dev python "$TMPDIR/others.py" && uv run --group dev ruff check --fix tests plugins | tail -5; uv run --group dev ruff format tests plugins; uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py tests/test_evidence.py -n "${SDLC_CPUS:-2}" 2>&1 | tail -12; uv run --group dev pytest -q tests/test_land.py -k "records_its_cause or mend" -n "${SDLC_CPUS:-2}" 2>&1 | tail -4; git grep -n "test_every_name\|EVIDENCE_NAMES" -- tests | head
Exit: 0
Output:
                named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
    >           assert not named, f"{path.name} names {named}: leave them to evidence.py's docstring"
    E           AssertionError: AGENTS.md names ['_folded']: leave them to evidence.py's docstring
    E           assert not ['_folded']

    tests/test_modules.py:965: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_named_code_lives_in_its_module[evidence]
    FAILED tests/test_modules.py::test_the_evidence_lives_in_evidence - Assertion...
    FAILED tests/test_modules.py::test_the_docs_point_to_the_evidence_module - As...
    3 failed, 897 passed in 283.30s (0:04:43)
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 12.42s
    tests/test_modules.py:310:EVIDENCE_NAMES = {
    tests/test_modules.py:416:    "evidence": EVIDENCE_NAMES,
    tests/test_modules.py:555:        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
    tests/test_modules.py:920:    test_the_named_code_lives_in_its_module(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES)
    [This command modified 3 files you've previously read: tests/test_land.py, tests/test_evidence_record.py, tests/test_factory_agent.py. Call Read before editing.]

### Call 32

Command:
    uv run --group dev pytest -q "tests/test_modules.py::test_the_named_code_lives_in_its_module" tests/test_modules.py::test_the_evidence_lives_in_evidence 2>&1 | grep -E "^E|^>" ; uv run --group dev ruff check tests plugins | head -20; for n in _folded Run _keys _rows _run_in _named _bare_cd _chain _found _nested _inside _wrong _unread_run; do printf "%s: " $n; git grep -nE "^\s*(def|class) $n\b|^$n =|\b$n\(\)" -- scripts plugins AGENTS.md docs README.md ':!plugins/factory/scripts/evidence.py' | cut -d: -f1 | sort | uniq -c | tr '\n' ' '; echo; done
Exit: 0
Output:
    102 | …unseen`, in `factory.py`'s
    103 | …` writes each finding of a never-run mend to `runs/never-ran.jsonl`, for the retrospective;
        |                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    104 | …
        |

    Found 1 error.
    _folded:
    Run:
    _keys:
    _rows:
    _run_in:
    _named:
    _bare_cd:
    _chain:
    _found:
    _nested:
    _inside:
    _wrong:
    _unread_run:

### Call 33

Command:
    git grep -n "_unescaped\|_inside_run" -- . | head -3; cat > "$TMPDIR/ren.py" <<'PYEOF'
    import re
    from pathlib import Path
    for f in ("plugins/factory/scripts/evidence.py", "tests/test_modules.py", "tests/test_evidence_record.py"):
        p = Path(f); s = p.read_text(encoding="utf-8")
        s = re.sub(r"\b_folded\b", "_unescaped", s)
        s = re.sub(r"(?<!UNSPLIT)\b_inside\b(?!_)", "_inside_run", s)
        if f.endswith("evidence.py"):
            o = "`NEVER_RAN_SHAPES` order. A file read cited is none. `agent` writes each finding of a never-run mend to `runs/never-ran.jsonl`, for the retrospective;\nnothing in a run reads it.\n"
            assert s.count(o) == 1
            s = s.replace(o, "`NEVER_RAN_SHAPES` order. A file read cited is none. `agent` writes each finding of a never-run\nmend to `runs/never-ran.jsonl`, for the retrospective; nothing in a run reads it.\n")
        p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/ren.py"; git diff -U0 -- tests/test_modules.py | grep "^+"; uv run --group dev ruff check tests plugins; uv run --group dev ruff format tests plugins; uv run --group dev pytest -q tests/test_modules.py tests/test_evidence_record.py -n "${SDLC_CPUS:-2}" 2>&1 | tail -5; wc -l plugins/factory/scripts/evidence.py
Exit: 0
Output:
    +    "_not_executed",
    +    # 490: one judgement, its never-ran findings and their shapes.
    +    "SHAPE_CD", "SHAPE_ALIKE", "SHAPE_UNSEEN", "_never_ran_shape",
    +    # 550: the readings a citation's run is looked up by.
    +    "BACKSLASHES_RE", "_unescaped", "Run", "_keys", "_rows", "_run_in", "_named", "LEADING_CD_RE",
    +    "_bare_cd", "_chain", "_found", "SEPARATOR_RE", "_nested", "_inside_run", "WORD_EDGE",
    +    "_unread_run", "_wrong",
    +    ("closing.py", "_unescaped"): [
    +    ("closing.py", "_unescaped"): [("_git_bytes", "authored")],
    +    """305: the mark the evidence check reads a checkout by is the one `_placeholders()`
    +    writes."""
    All checks passed!
    255 files left unchanged
    tests/test_modules.py:1869: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_each_git_call_keeps_its_overrides - Assert...
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    2 failed, 303 passed in 58.26s
        1549 plugins/factory/scripts/evidence.py
    [This command modified 2 files you've previously read: tests/test_evidence_record.py, plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 34

Command:
    cat > "$TMPDIR/ren2.py" <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); s = p.read_text(encoding="utf-8")
    assert s.count('("closing.py", "_unescaped")') == 2
    p.write_text(s.replace('("closing.py", "_unescaped")', '("closing.py", "_folded")'), encoding="utf-8", newline="\n")
    p = Path(".sdlc/work/550-evidence-citations-by-what-ran/replay.py"); s = p.read_text(encoding="utf-8")
    def sub(o, n):
        global s
        assert s.count(o) == 1, (s.count(o), o); s = s.replace(o, n)
    sub('''def refused(module, root: Path, rel: str, record: str, reply: str, text: str, role: str):
        """Each problem `module` finds in reply `text`, filed at `rel` with `record` beside it."""
        for path, held in ((root / record, text[0]), (root / rel, text[1])):
    ''', '''def refused(module, root: Path, rel: str, record: str, texts: tuple[str, str], role: str):
        """Each problem `module` finds in the reply at `rel`, filed with the record at `record`,
        `texts` the record's and the reply's."""
        for path, held in ((root / record, texts[0]), (root / rel, texts[1])):
    ''')
    sub('''            old, now = (refused(m, root, rel, record, reply, held, role) for m in (base, new))
    ''', '''            old, now = (refused(m, root, rel, record, held, role) for m in (base, new))
    ''')
    sub('''def before_mend(''', '''def as_cited(module, cited: str, calls: list[dict]) -> str:
        """Citation `cited` as its reply held it: the file joins its lines, so one that opens a heredoc
        is read again from the call that starts with its words, whose lines the record kept."""
        key = module._command_key(cited)
        held = (c["command"] for c in calls if module._command_key(c["command"]).startswith(key))
        return next(held, cited) if "<<" in cited else cited


    def before_mend(''')
    sub('''                held = (before_mend(text or "", row["mend"]), f"## Evidence\\n\\n$ {row['cited']}\\n")
                    found = refused(new, root, row["reply"], record, "", held, role)
    ''', '''                ran = before_mend(text or "", row["mend"])
                    cited = as_cited(new, row["cited"], new.read_evidence_record(ran))
                    held = (ran, f"## Evidence\\n\\n$ {cited}\\n")
                    found = refused(new, root, row["reply"], record, held, role)
    ''')
    sub('''                print(f"{verdict}: {name} {row['mend']} ({row['shape']}): `{row['cited']}`")
    ''', '''                print(f"{verdict}: {name} {row['mend']} ({row['shape']}): `{row['cited'][:300]}`")
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/ren2.py"; uv run --group dev ruff check .sdlc/work/550-evidence-citations-by-what-ran/replay.py; uv run --group dev ruff format .sdlc/work/550-evidence-citations-by-what-ran/replay.py; SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script .sdlc/work/550-evidence-citations-by-what-ran/replay.py > "$TMPDIR/replay.txt" 2>&1; echo "exit $?"; grep -c "^passes" "$TMPDIR/replay.txt"; grep "^still" "$TMPDIR/replay.txt" | cut -c1-200; sed -n 1,4p "$TMPDIR/replay.txt"; tail -9 "$TMPDIR/replay.txt"
Exit: 0
Output:
        |
    help: Combine `if` statements using `and`

    Found 2 errors.
    1 file reformatted
    exit 0
    30
    # Taken only by this judge: 1
    274-decision-records-version build/land-1.md: `grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_factory_decisions.py tests/test_prompts.py; sed -n 1790,1800p tests/test_factory_decisions.py; uv run --group dev ruff format --check tests/te
        was: : the session never ran it; it ran `grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_factory_decisions.py tests/test_prompts.py`

    passes: 503-remove-older-deploy-shim behaviour 1 (unseen): `grep -rn "older_deploy" scripts tests docs AGENTS.md; grep -nE 'older-deploy-record' .sdlc/deprecations.toml; grep -n "test_a_deploy_record_from_before" tests/test_deploy.py; tr -s

    # Taken by the base's judge and refused by this one: 0


    # Refused as never ran, though a call ran it: 0


    1107 records, 0 no reply, 3837 citations, 3790 both take, 46 both refuse

### Call 35

Command:
    git grep -n "evidence" -- plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/scripts/run_state.py | grep -iE "copied|home|scratch|exactly" ; sed -n 9905,9925p plugins/factory/scripts/factory.py; sed -n 300,320p plugins/factory/skills/build/SKILL.md; for f in arbiter reviewer-code reviewer-docs reviewer-security reviewer-test; do grep -n "Your shell" -B1 -A7 plugins/factory/agents/$f.md | head -9 | md5; done; git grep -n "_evidence_commands" -- tests | head; sed -n 2010,2048p tests/test_skills.py
Exit: 0
Output:
            # 321: a round check's record is the picked tests', and the landing runs the whole suite.
            assert "with `Scope: round`, the tests the round check picked" in flat, role
            assert (
                "never run the whole suite another way: not the gate's command, not the test runner "
                "with no test named, not `factory.py check`" in flat
            ), role
            assert "run only the named tests a finding rests on" in flat, role
        behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
        assert "**The end-to-end path** the spec or Approach describes" in behaviour


    def test_the_resolver_runs_the_conflicts_tests_and_check_for_a_full_run() -> None:
        """155 R9: the resolver runs the tests the conflict touched by name, a full run only through
        the `check` its prompt names, and its Evidence example is no bare `./check.sh`."""
        resolver = (FACTORY / "agents" / "resolver.md").read_text(encoding="utf-8")
        flat = " ".join(resolver.split())
        assert "Run the tests the conflict touched, by name" in flat
        assert "for a full run, the `check` command your prompt names" in flat
        commands = _evidence_commands(resolver)
        assert commands and "./check.sh" not in commands, commands

### Call 36

Command:
    git grep -nE "Cite only the green|cited negated|cite the search|exactly as (you|it) ran|as it ran it|Claim no result|unpiped|own call|response of its own|fenced block" -- plugins/factory/agents plugins/factory/prompts plugins/factory/skills plugins/factory/README.md docs tests ':!tests/test_evidence_record.py' ':!tests/fixtures' | cut -c1-200; cat > "$TMPDIR/ptests.py" <<'PYEOF'
    import re
    from pathlib import Path
    t = Path("tests/test_evidence_record.py"); x = t.read_text(encoding="utf-8")
    a = x.index("@pytest.mark.portable\ndef test_the_evidence_prompts_ask_for_citations("); b = x.index("# ---------------------------------------------------------------- 249: a cited part of a call")
    x = x[:a] + '''CITES_GREEN = (
        "**End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and "
        "cite a green run. The script reads each exit from your session; behind a pipe or before a `;` "
        'it can\\'t. A check whose success is a non-zero exit is cited negated: `! git grep -n "<old '
        'name>" -- docs`.'
    )
    CITES_WHAT_RAN = (
        "**End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One "
        "that failed is your evidence for a CHANGE, never a stop; one you never ran is a stop."
    )


    @pytest.mark.portable
    def test_the_evidence_prompts_ask_for_citations() -> None:
        """R12, 550 R15: the builder, the resolver and the behaviour check are asked to cite each
        command their claims rest on, the first two a green run of it, and told no more of how to run
        or word one: the script matches a citation by what ran."""
        for name, said in (("builder.md", CITES_GREEN), ("resolver.md", CITES_GREEN),
                           ("reviewer-behaviour.md", CITES_WHAT_RAN)):  # fmt: skip
            text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
            assert said in text, name


    ''' + x[b:]
    def drop(name, before):
        global x
        a = x.index(f"def {name}("); a = x.rindex("\n\n\n", 0, a) + 3
        b = x.index(before, a); x = x[:a] + x[b:]
    drop("test_the_behaviour_brief_names_the_placeholder_form", "def test_the_mend_markers_are_the_evidence_wordings(")
    drop("test_the_evidence_prompts_ask_for_a_response_of_its_own", "def test_a_failed") if "def test_a_failed" in x else None
    t.write_text(x, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev python "$TMPDIR/ptests.py"; grep -n "def test_the_evidence_prompts\|def test_the_behaviour_brief" -A22 tests/test_evidence_record.py | sed -n 20,120p
Exit: 0
Output:
    1982-    job."""
    1983-    said = "never inside a substitution, a subshell or a background job"
    1984-    for path in (*(AGENTS / n for n in ("builder.md", "reviewer-behaviour.md", "resolver.md")),
    1985-                 AGENTS.parent / "prompts" / "mend.md"):  # fmt: skip
    1986-        assert said in " ".join(path.read_text(encoding="utf-8").split()), path.name
    1987-
    1988-
    1989-# ---------------------------------------------------------------- 477: an ANSI-C escape's citation
    1990-
    1991-NBSP = "\u00a0"
    1992-
    1993-
    1994-@pytest.mark.portable
    1995-def test_an_ansi_c_word_keys_by_its_value() -> None:
    1996-    """477: a `$'…'` word keys by what bash makes of it, so each escape and the character it
    1997-    stands for key alike, either way round; a near miss never does; an open `$'` and a command
    1998-    with no `$'` and no non-ASCII space key as they always did."""
    1999-    key = factory.evidence._command_key
    2000-    same = [
    2001-        ("\\u00a0", NBSP), ("\\u00A0", NBSP), ("\\U000000a0", NBSP), ("\\xc2\\xa0", NBSP),

### Call 37

Command:
    cat >> "$TMPDIR/ptests2.py" <<'PYEOF'
    from pathlib import Path
    src = Path(__file__).with_name("ptests.py").read_text()
    src = src.replace('''drop("test_the_evidence_prompts_ask_for_a_response_of_its_own", "def test_a_failed") if "def test_a_failed" in x else None
    ''', '''drop("test_the_evidence_prompts_say_never_inside_a_substitution", "# ---------------------------------------------------------------- 477")
    a = x.index("def test_the_behaviour_brief_cites_only_what_ran_in_a_shell("); b = x.index("def test_the_mend_markers_are_the_evidence_wordings(")
    x = x[:a] + """def test_the_behaviour_brief_names_the_gate_record_in_prose() -> None:
        \\"\\"\\"278: the behaviour check's brief says, where it names the gate record, that a file read with
        the Read tool is no command: it is named in prose, never cited as a `$ ` line.\\"\\"\\"
        text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
        said = "A file you read with the Read tool is no command: name it in prose, never as a `$ ` line"
        assert text.count("Read tool is no command") == 1 and said in text
        assert text.index(said) < text.index("## What to run")


    """ + x[b:]
    ''')
    exec(src)
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for o, n in pairs:
            assert s.count(o) == 1, (path, s.count(o), o); s = s.replace(o, n)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("tests/test_factory_depth.py",
    ('''    """215, 244 R12: no prompt, the mend's included, says a read may leave its `exit:` off; since
        244 every agent whose reply ends with `## Evidence` cites each command exactly as it ran it,
        the script reading its exit from the session, and the gate record is named in prose (290)."""''',
    '''    """215, 244 R12: no prompt, the mend's included, says a read may leave its `exit:` off; each
        agent whose reply ends with `## Evidence`, and the mend, asks for that section, the script
        reading each exit from the session, and the gate record is named in prose (290)."""'''),
    ('''            assert "exactly as you ran it" in text, path.name
    ''', '''            assert "as `$ <command>`" in text, path.name
    '''),
    ('''    assert "exactly as you ran it" in mend
    ''', '''    assert "Run each command named again, then reply again, the whole reply" in mend
    '''))
    edit("tests/test_skills.py",
    ('''in builder and "no `exit:` line" in builder
    ''', '''in builder
    '''),
    ('''        assert "exactly as you ran it" in " ".join(prompt.split()), "244 R12"
    ''', '''        assert "as `$ <command>`" in " ".join(prompt.split()), "244 R12, 550 R15"
    '''))
    import subprocess
    for f in ("land-mend-evidence", "land-reask-evidence", "mend-behaviour", "mend-builder", "patch-mend-builder", "reask-builder"):
        edit(f"tests/prompts/{f}.txt", ("Run each command named again, unpiped and never inside a substitution, a subshell or a background job, and reply again, the whole reply, ending with ## Evidence: each command your claims rest on as `$ <command>`, exactly as you ran it.", "Run each command named again, then reply again, the whole reply, ending with ## Evidence."))
    PYEOF
    uv run --group dev python "$TMPDIR/ptests2.py" && uv run --group dev ruff check tests; uv run --group dev ruff format tests; diff <(git show HEAD:tests/test_evidence_record.py | grep -oE "^def \w+" | sort) <(grep -oE "^def \w+" tests/test_evidence_record.py | sort); uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py tests/test_prompts.py tests/test_skills.py -k "evidence_prompts or gate_record_in_prose or leave_its_exit or shows_its_evidence or prompt" -n "${SDLC_CPUS:-2}" 2>&1 | tail -16
Exit: 0
Output:
    < def test_the_evidence_prompts_ask_for_a_response_of_its_own
    114d99
    < def test_the_evidence_prompts_say_never_inside_a_substitution
    E            +    and   ['---', 'name:', 'builder', 'description:', 'Plans', 'and', ...] = <built-in method split of str object at 0x786af4000>()
    E            +      where <built-in method split of str object at 0x786af4000> = "---\nname: builder\ndescription: Plans and implements one change in its own worktree, from its approved spec (or a Ti...report above, with\nthe hook's message

    tests/test_skills.py:2061: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
    FAILED tests/test_evidence_record.py::test_the_behaviour_brief_names_the_gate_record_in_prose
    FAILED tests/test_factory_depth.py::test_no_agent_prompt_lets_a_read_leave_its_exit_off
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-mend-evidence]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-reask-evidence]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-behaviour]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-builder]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch-mend-builder]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[reask-builder]
    FAILED tests/test_skills.py::test_what_runs_the_change_shows_its_evidence_and_never_runs_checks
    10 failed, 102 passed in 2.83s
    [This command modified 1 file you've previously read: tests/test_evidence_record.py. Call Read before editing.]

### Call 38

Command:
    cat > "$TMPDIR/prompts.py" <<'PYEOF'
    from pathlib import Path
    A = Path("plugins/factory/agents")
    def load(p): return p.read_text(encoding="utf-8")
    def save(p, s): p.write_text(s, encoding="utf-8", newline="\n")
    def one(s, o, n):
        assert s.count(o) == 1, (s.count(o), o); return s.replace(o, n)
    def span(s, start, end, new):
        assert s.count(start) == 1, start
        a = s.index(start); b = s.index(end, a) if end else len(s)
        return s[:a] + new + s[b:]

    old_shell = '''run each command you'll cite as its own call: Windows PowerShell 5.1 has no `&&`, and a `;`
    chain's exit is its last command's alone. Wait with a bounded loop in PowerShell's own form,
    `for ($i = 0; $i -lt 30 -and -not (Test-Path out.log); $i++) { Start-Sleep 2 }`, and never echo
    `$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    ran, in either shell.
    '''
    new_shell = '''run each command as its own call: Windows PowerShell 5.1 has no `&&`, and a `;` chain's exit is its
    last command's alone. Wait with a bounded loop in PowerShell's own form,
    `for ($i = 0; $i -lt 30 -and -not (Test-Path out.log); $i++) { Start-Sleep 2 }`, and never echo
    `$?`, which PowerShell prints as `True` or `False`, never an exit.
    '''
    n = 0
    for p in sorted(A.glob("*.md")):
        s = load(p)
        if "**Your shell.**" in s:
            save(p, one(s, old_shell, new_shell)); n += 1
    print(n)

    cites = '''**End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a
    green run. The script reads each exit from your session; behind a pipe or before a `;` it can't. A
    check whose success is a non-zero exit is cited negated: `! git grep -n "<old name>" -- docs`.

    '''
    p = A / "builder.md"; s = load(p)
    s = span(s, "**End it with `## Evidence`:** every command", "````\n## Evidence\n", cites)
    s = span(s, "\nClaim no result this section doesn't cite:", None, "")
    s = one(s, '''Cite only the green run in
       `## Evidence`: a cited command whose last run failed is a stop. A requirement''', '''A requirement''')
    save(p, s)
    p = A / "resolver.md"; s = load(p)
    s = span(s, "**End it with `## Evidence`:** every command", "````\n## Evidence\n", cites)
    s = span(s, "\nClaim no result this section doesn't cite.", None, "")
    save(p, s)
    p = A / "reviewer-behaviour.md"; s = load(p)
    s = span(s, "run and why. **End with `## Evidence`:**", None, '''run and why.

    **End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One that
    failed is your evidence for a CHANGE, never a stop; one you never ran is a stop.
    ''')
    save(p, s)
    p = Path("plugins/factory/prompts/mend.md"); s = load(p)
    s = one(s, "Run each command named again, unpiped and never inside a substitution, a subshell or a background job, and reply again, the whole reply, ending with ## Evidence: each command your claims rest on as `$$ <command>`, exactly as you ran it.", "Run each command named again, then reply again, the whole reply, ending with ## Evidence.")
    save(p, s)
    p = Path("tests/test_evidence_record.py"); s = load(p)
    s = one(s, '''    said = "A file you read with the Read tool is no command: name it in prose, never as a `$ ` line"
    ''', '''    said = (
            "A file you read with the Read tool is no command: name it in prose, never as a `$ ` line"
        )
    ''')
    save(p, s)
    PYEOF
    uv run --group dev python "$TMPDIR/prompts.py"; sed -n 55,72p plugins/factory/agents/builder.md; sed -n 255,275p plugins/factory/agents/builder.md; tail -22 plugins/factory/agents/builder.md; tail -20 plugins/factory/agents/resolver.md; tail -9 plugins/factory/agents/reviewer-behaviour.md; for f in builder resolver reviewer-behaviour; do echo "$f $(git show HEAD:plugins/factory/agents/$f.md | wc -w) $(wc -w < plugins/factory/agents/$f.md)"; done; grep -nE "cite|substitution|Markdown|response of its own|unpiped" plugins/factory/agents/{builder,resolver,reviewer-behaviour}.md plugins/factory/prompts/mend.md
Exit: 0
Output:
    ````
    is wrong, a premise in it doesn't hold), is neither a CHANGE nor a decision: write it as one line,
    `- FINDING: <what you found, and why it matters>`. The supervisor tells the person at once, and the
    run goes on.

    Then `## Notes`: each check in `checks.md` and what you expect of it, and anything you couldn't
    run and why.

    **End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One that
    failed is your evidence for a CHANGE, never a stop; one you never ran is a stop.
    builder     4306     3875
    resolver     1176      925
    reviewer-behaviour     1844     1406
    plugins/factory/agents/builder.md:265:that restates it (`git grep -n`), bring each one in line, and cite the search in `## Evidence`.
    plugins/factory/agents/builder.md:267:modules the diff touches. A search that should find nothing left is cited negated:
    plugins/factory/agents/builder.md:325:**End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a
    plugins/factory/agents/builder.md:327:check whose success is a non-zero exit is cited negated: `! git grep -n "<old name>" -- docs`.
    plugins/factory/agents/resolver.md:72:**End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a
    plugins/factory/agents/resolver.md:74:check whose success is a non-zero exit is cited negated: `! git grep -n "<old name>" -- docs`.
    plugins/factory/agents/reviewer-behaviour.md:132:**End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One that

### Call 39

Command:
    git grep -n "find nothing left\|old count" -- tests plugins docs | head; cat > "$TMPDIR/docs.py" <<'PYEOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for o, n in pairs:
            assert s.count(o) == 1, (path, s.count(o), o); s = s.replace(o, n)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("plugins/factory/README.md",
    ('''  `## Evidence`: each command its claims rest on, cited as `$ <command>`, exactly as it ran it.
      The agent''', '''  `## Evidence`: each command its claims rest on, cited as `$ <command>`. The agent'''),
    ('''The rules the check applies (a chain's parts, the lines after a
      cited heredoc, `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a
      `cd` home after a trip elsewhere, a failed call's move inside the checkout or into a scratch
      directory, a copied reply, a record never written) are `scripts/evidence.py`'s docstring.
    ''', '''A
      citation is matched by what ran, not by how it is worded: a call that is that command, or holds
      it as one or more of its commands, whatever folder a `cd` before it names. The rules (whose exit
      a chain tells, `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a
      record never written) are `scripts/evidence.py`'s docstring.
    '''))
    edit("docs/REFERENCE.md",
    ('''`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    whose session ran none of what it repeats from the reply it replaced, a file read with Read cited
    as run,''', '''`runs/mend-causes` (a missing `## Evidence`, a citation never run, a file read with Read cited
    as run,'''),
    ('''an arbiter's unread answers and the rest), a mend with two causes
    ''', '''an arbiter's unread answers and the rest; `copied`, a reply that repeated
    the one it replaced, comes only from earlier changes, such a citation now being never run), a mend with two causes
    '''),
    ('''(`inside` a call the script kept whole, `pipe`,''', '''(`inside` a call the script couldn't read, `pipe`,'''))
    edit("plugins/factory/skills/build/SKILL.md",
    ('''`## Evidence` (each command its claims rest on, cited
    as it ran it, which the script checks against what the session ran), or the change stops: the''',
    '''`## Evidence` (each command its claims rest on,
    which the script checks against what the session ran), or the change stops: the'''))
    PYEOF
    uv run --group dev python "$TMPDIR/docs.py"; sed -n 716,736p plugins/factory/README.md; sed -n 2432,2452p docs/REFERENCE.md; sed -n 278,292p docs/RETRO-SCORECARD.md; uv run --group dev ruff check . | tail -3
Exit: 0
Output:
    `autopilot`. `overturned` has no count: no record holds an approver's settled call the person
    overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is.
    ### Supporting: spurious stops and looks
    - **What:** stops that turned out to need nothing (a misread record, a false stop like
      2026-11-18-95), and looks per change.
    - **Why:** every false stop teaches the person to stop reading stops.
    - **Where:** `runs/stopped.md`, looks in `decisions.md`, `runs/mended`, each mend's cause in
      `runs/mend-causes`, and each citation a never-run mend's stop refused, with its shape, in
      `runs/never-ran.jsonl`.
    - **Status:** captured: `autonomy.spurious_stops`, at build and at landing, per change, by cause
      (`by_cause`, `unknown` for a mend from before the causes were kept) and by role (`by_role`), the
      never-run mends by role and their citations by shape (`never_ran`, `unshaped` for a mend from
      before the shapes were kept), and `autonomy.looks`.

    ### Supporting: the person's experience
    - **What:** one question at each retrospective's approval, "how did this window feel: focused,
      interrupted, overloaded?", as a 1–5 rating and a line.
    help: Combine `if` statements using `and`

    Found 1 error.

### Call 40

Command:
    cat > "$TMPDIR/docs2.py" <<'PYEOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for o, n in pairs:
            assert s.count(o) == 1, (path, s.count(o), o); s = s.replace(o, n)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("plugins/factory/README.md",
    ('''cited as `$ <command>`. The agent never copies an exit or output: after each run, `agent` writes every shell call the
      session ran, from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md`
      and its kin), credentials redacted''', '''cited as `$ <command>`. The agent
      never copies an exit or output: after each run, `agent` writes every shell call the session ran,
      from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md` and its
      kin), credentials redacted'''),
    ('''  command is its finding instead. A
      citation is matched by what ran, not by how it is worded: a call that is that command, or holds
      it as one or more of its commands, whatever folder a `cd` before it names. The rules (whose exit
      a chain tells, `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a
      record never written) are `scripts/evidence.py`'s docstring.
    ''', '''  command is its finding instead. A citation is matched by what ran, not by how it is worded: by a
      call that is that command or holds it as one or more of its commands, whatever folder a `cd`
      before it names. The rules (whose exit a chain tells, `set -o pipefail`, a `! ` citation, a run
      the harness refused before it started, a record never written) are `scripts/evidence.py`'s
      docstring.
    '''))
    edit("docs/REFERENCE.md",
    ('''as run, verdict or decision lines, an arbiter's unread answers and the rest; `copied`, a reply that repeated
    the one it replaced, comes only from earlier changes, such a citation now being never run), a mend with two causes
    counted under each and a mend recorded before causes were (no line) as `unknown`, and `by_role`,
    the same mends by the role mended; each commonest first.''', '''as run, verdict or decision lines, an arbiter's unread answers and the rest; `copied`, a reply
    that repeated the one it replaced, comes only from earlier changes: its citations are now counted
    as never run), a mend with two causes counted under each and a mend recorded before causes were
    (no line) as `unknown`, and `by_role`, the same mends by the role mended; each commonest first.'''),
    ("(`inside` a call the script couldn't read, `pipe`,", "(`inside` a call the script kept whole, `pipe`,"))
    edit("plugins/factory/agents/builder.md",
    ('''modules the diff touches. A search that should find nothing left is cited negated:
    `! git grep -n "<old count>" -- docs`.
    ''', '''modules the diff touches.
    '''))
    edit(".sdlc/work/550-evidence-citations-by-what-ran/replay.py",
    ('''                if any(new.CITED_NEVER_RAN in p for p in here):
                        if ran := starts(command, calls, new._command_key):
                            false.append(f"{at}: `{text}` ran in `{shown(ran)}`")
    ''', '''                never = any(new.CITED_NEVER_RAN in p for p in here)
                    if never and (ran := starts(command, calls, new._command_key)):
                        false.append(f"{at}: `{text}` ran in `{shown(ran)}`")
    '''))
    PYEOF
    uv run --group dev python "$TMPDIR/docs2.py"; uv run --group dev ruff check . ; uv run --group dev ruff format .; sed -n 303,312p plugins/factory/skills/build/SKILL.md; git diff --stat; uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py tests/test_prompts.py tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py -n "${SDLC_CPUS:-2}" 2>&1 | tail -6
Exit: 0
Output:
     tests/prompts/land-mend-evidence.txt         |   2 +-
     tests/prompts/land-reask-evidence.txt        |   2 +-
     tests/prompts/mend-behaviour.txt             |   2 +-
     tests/prompts/mend-builder.txt               |   2 +-
     tests/prompts/patch-mend-builder.txt         |   2 +-
     tests/prompts/reask-builder.txt              |   2 +-
     tests/test_evidence_record.py                | 976 +++++++++-----------------
     tests/test_factory_agent.py                  |  30 +-
     tests/test_factory_depth.py                  |  10 +-
     tests/test_land.py                           |   4 +-
     tests/test_modules.py                        |  30 +-
     tests/test_retro.py                          |   7 +-
     tests/test_skills.py                         |   4 +-
     27 files changed, 816 insertions(+), 1420 deletions(-)
    ........................................................................ [ 74%]
    ........................................................................ [ 82%]
    ........................................................................ [ 89%]
    ........................................................................ [ 97%]
    ............................                                             [100%]
    964 passed in 62.82s (0:01:02)

### Call 41

Command:
    cat > .sdlc/work/550-evidence-citations-by-what-ran/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The committed records replay

    R12: every citation in the repo's history that the judge at the base took, the new one takes, and
    none it calls never run was run. It reads history, so only a change to the judge could fail it.

    Timeout: 900

    ```sh
    uv run --quiet --script .sdlc/work/550-evidence-citations-by-what-ran/replay.py
    ```

    ## The wording rules are gone

    R13: the rules that read a citation's wording are out of `evidence.py`, which is at least 200 lines
    shorter for it. Only putting them back could fail it.

    ```sh
    f=plugins/factory/scripts/evidence.py
    ! grep -nE '^(def )?(_home_walk|_home_run|_home_cd|_inside|_scratch|_undoubled|_copied|CITED_COPIED|CWD_RESET)\b' "$f" || exit 1
    was=$(git show "$SDLC_BASE:$f" | wc -l)
    now=$(wc -l < "$f")
    echo "evidence.py: $was lines, now $now"
    test "$was" -gt 0 && test $((was - now)) -ge 200
    ```

    ## The prompts are shorter

    R15: the three prompts that cite evidence lose 600 words between them, and no longer teach how to
    word a citation. Only writing the lessons back could fail it.

    ```sh
    cd plugins/factory || exit 1
    was=0
    now=0
    for a in builder resolver reviewer-behaviour; do
      was=$((was + $(git show "$SDLC_BASE:plugins/factory/agents/$a.md" | wc -w)))
      now=$((now + $(wc -w < "agents/$a.md")))
    done
    echo "the three prompts: $was words, now $now"
    test $((was - now)) -ge 600 || exit 1
    for f in agents/builder.md agents/resolver.md agents/reviewer-behaviour.md prompts/mend.md; do
      text=$(tr -s '[:space:]' ' ' < "$f")
      for said in substitution Markdown 'response of its own'; do
        case "$text" in *"$said"*) echo "$f says: $said"; exit 1 ;; esac
      done
    done
    ```

    ## The docs match

    R16: the factory README lists none of the removed rules, and `docs/REFERENCE.md` says `copied` is
    counted from earlier changes alone. Only an edit undoing either could fail it.

    ```sh
    readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)
    for said in 'scratch director' 'repeated the reply it replaces' 'cd` home' 'cd` back'; do
      case "$readme" in *"$said"*) echo "the README says: $said"; exit 1 ;; esac
    done
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`copied`, a reply that repeated the one it replaced, comes only from earlier changes'
    ```
    EOF
    grep -n "R12\|R13\|R15\|R16" -A5 .sdlc/work/550-evidence-citations-by-what-ran/spec.md | head -60
    git show "$(git merge-base HEAD main)":plugins/factory/README.md | grep -n "Shown, not said" -A32
    cat > "$TMPDIR/checks.py" <<'EOF'
    import re, subprocess, os, sys, pathlib
    base = subprocess.run(["git","merge-base","HEAD","main"],capture_output=True,text=True).stdout.strip()
    t = pathlib.Path(".sdlc/work/550-evidence-citations-by-what-ran/checks.md").read_text()
    bad = 0
    for name, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", t, re.S|re.M):
        sh = re.search(r"```sh\n(.*?)```", body, re.S)[1]
        p = subprocess.run(["sh","-c",sh],env={**os.environ,"SDLC_BASE":base},capture_output=True,text=True)
        print(name, "->", p.returncode, "\n", (p.stdout+p.stderr)[-500:]); bad |= p.returncode
    sys.exit(bad)
    EOF
    uv run --group dev python "$TMPDIR/checks.py"; git status --short | grep -v '^ M'
Exit: 0
Output:
    The committed records replay -> 0
     our 1 (unseen): `grep -rn "older_deploy" scripts tests docs AGENTS.md; grep -nE 'older-deploy-record' .sdlc/deprecations.toml; grep -n "test_a_deploy_record_from_before" tests/test_deploy.py; tr -s '[:space:]' ' ' < docs/REFERENCE.md | gre

    # Taken by the base's judge and refused by this one: 0


    # Refused as never ran, though a call ran it: 0


    1107 records, 0 no reply, 3837 citations, 3790 both take, 46 both refuse

    The wording rules are gone -> 0
     evidence.py:     1762 lines, now     1549

    The prompts are shorter -> 0
     the three prompts: 7326 words, now 6188

    The docs match -> 0

    ?? .sdlc/work/550-evidence-citations-by-what-ran/

### Call 42

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/550-evidence-citations-by-what-ran/checks.md"); s=p.read_text()
    o="for said in 'scratch director' 'repeated the reply it replaces' 'cd` home' 'cd` back'; do"
    assert s.count(o)==1
    p.write_text(s.replace(o,"for said in 'cd` home' 'scratch directory' 'copied reply'; do"),newline="\n")
    EOF
    b=$(git merge-base HEAD main)
    echo "base README hits:"; git show $b:plugins/factory/README.md | tr -s '[:space:]' ' ' | grep -oE 'cd` home|scratch directory|copied reply'
    echo "base evidence hits:"; git show $b:plugins/factory/scripts/evidence.py | grep -nE '^(def )?(_home_walk|_home_run|_home_cd|_inside|_scratch|_undoubled|_copied|CITED_COPIED|CWD_RESET)\b'
    grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/evidence.py | head -120
    grep -n "^def test" tests/test_evidence_record.py | sed -n '1,140p'
Exit: 0
Output:
    1902:def test_a_call_kept_whole_names_why() -> None:
    1919:def test_a_citation_inside_a_call_kept_whole_says_so(tmp_path) -> None:
    1939:def test_other_citations_read_as_before(tmp_path) -> None:
    1963:def test_an_ansi_c_word_keys_by_its_value() -> None:
    1988:def test_a_quoted_non_ascii_space_is_part_of_its_word() -> None:
    2003:def test_a_citation_with_an_ansi_c_escape_matches_its_call(tmp_path) -> None:
    2036:def test_an_ansi_c_word_splits_where_the_shell_does() -> None:
    2062:def test_a_line_break_inside_a_call_stays_in_its_line() -> None:
    2084:def test_a_citation_of_a_line_separator_matches_its_call(tmp_path) -> None:
    2116:def test_a_never_ran_finding_agrees_with_its_problem(tmp_path) -> None:
    2175:def test_a_never_ran_citation_has_its_shape(tmp_path, shape, cited, ran) -> None:
    2188:def test_the_shapes_are_the_factory_s() -> None:
    2221:def test_other_chains_still_never_ran(tmp_path, cited) -> None:
    2239:def test_a_citation_within_a_call_counts_as_run(tmp_path) -> None:
    2268:def test_a_leading_cd_is_dropped(tmp_path) -> None:
    2305:def test_a_run_as_written_is_judged_first(tmp_path) -> None:
    2319:def test_a_cited_chain_is_read_as_its_commands(tmp_path) -> None:
    2410:def test_a_command_inside_an_unsplit_call(tmp_path) -> None:
    2437:def test_backslashes_match_however_escaped(tmp_path) -> None:
    2461:def test_a_printed_line_hides_no_run(tmp_path) -> None:

### Call 43

Command:
    sed -n 18,75p .sdlc/work/550-evidence-citations-by-what-ran/spec.md
Exit: 0
Output:
    - a citation the base's judge took and this one refuses;
    - a citation refused as never ran whose command, leading `cd` dropped, starts a recorded call or follows a separator in one.

    It prints every citation only the new judge takes. For each line of every committed `runs/never-ran.jsonl`, it prints whether the citation would now pass.

    **What goes**

    R13. The home, inside, scratch, undoubling, copied-reply and lines-after-a-heredoc rules are gone, with the tests that pinned only them. The `checks.md` section *The wording rules are gone* fails while `evidence.py` defines `_home_walk`, `_

    R14. `copied` stays a cause name the retrospective reads from older changes, though no new stop is given it. `tests/test_retro.py` fails if a recorded `copied` is counted as `other`. `test_each_mend_cause_comes_from_its_own_stop` in `tests/

    R15. The builder's, the behaviour reviewer's and the resolver's prompts ask for citations in the words given in Design, and nothing more about how to run or word one. The `checks.md` section *The prompts are shorter* fails unless the three

    R16. The docs say what the check now does. The `checks.md` section *The docs match* fails while the factory README lists a `cd` home, a scratch directory or a copied reply among the rules, or while `docs/REFERENCE.md` doesn't say that `copi

    ## Design

    **One lookup in place of the directory walk.** `_judged()` stays the one judge, and `evidence_problems()` and `never_ran_findings()` stay its two readers, so `verdicts`, the landing and patch rounds need no change. For each citation it trie

    1. *As written* (R1). This is today's `_expected_run()`, with `_part_run()` widened from one part to several in a row. The latest run whose exit is told wins, as now.

### Call 44

Command:
    sed -n 425,466p plugins/factory/scripts/evidence.py; echo ------; sed -n 886,1024p plugins/factory/scripts/evidence.py; echo -----; sed -n 1096,1400p plugins/factory/scripts/evidence.py
Exit: 0
Output:
                problems.append(_problem(f"{where}: `{shown}`: {words}; {READ_NOT_RUN}"))
                continue
            shape = _never_ran_shape(calls, command, folder.name, bool(unread))
            finding = {"cited": shown, "shape": shape, "named": named_calls}
            problems.append(_problem(f"{where}: `{shown}`: {words}", finding))
        if not citing:
            problems.append(_problem(f"{where}'s {EVIDENCE_CITES_NOTHING} (`$ <command>`)"))
        return problems


    def _problem(text: str, never_ran: dict | None = None) -> dict:
        """One of `_judged()`'s problems: its words, and its never-ran finding or None (490 R5)."""
        return {"text": text, "never_ran": never_ran}


    def write_evidence_record(
        root: Path,
        folder: Path,
        target: Path,
        session: str,

### Call 45

Command:
    grep -n "def test_a_mending_session_records_what_it_replaced" -A45 tests/test_factory_agent.py; grep -rn "citations_digest" tests scripts plugins | head; grep -rn '"copied"' scripts plugins tests | head; for f in "no .## Evidence\|EVIDENCE_NO_SECTION\|has no \`## Ev" "CITED_NO_EXIT\|last run has no exit"; do grep -rn "$f" tests/*.py | head -8; done; git status --short scripts
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:265:    `replaced` is the digest of the reply this run wrote over (`citations_digest()`, 337 R6)."""
    plugins/factory/scripts/evidence.py:428:def citations_digest(cited: list[str]) -> str:
    plugins/factory/scripts/factory.py:9922:    """The digest of the citations of the reply at `target` (`evidence.citations_digest()`),
    plugins/factory/scripts/factory.py:9934:    return evidence.citations_digest([evidence._redacted(c, shapes) for c in cited])
    scripts/run_records.py:83:    "refused", "copied", "hook-refused", "change-lines", "unrun", "other",
    tests/test_factory_agent.py:2276:    "cause", [c for c in factory.run_records.MEND_CAUSE_NAMES if c not in ("copied", "other")]
    tests/test_retro.py:4054:        "never-run": 1, "no-exit": 1, "read-cited": 1, "copied": 1, "other": 1
    tests/test_factory_agent.py:2354:    taken before the overwrite; a first reply, and one that replaces a reply with no `## Evidence`,
    tests/test_factory_agent.py:2364:    # A reply with no `## Evidence` replaced: no line.
    tests/test_evidence_record.py:727:    assert found == ["build/round-1.md has no `## Evidence` section: each command your claims "
    tests/test_evidence_record.py:1469:    names = ("EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
    tests/test_modules.py:321:    "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
    tests/test_factory_agent.py:2294:    exit_ = "build/round-1.md: `a`: its last run has no exit (x)"
    tests/test_evidence_record.py:169:        "Start-Sleep 3; Write-Output done": factory.evidence.CITED_NO_EXIT,
    tests/test_evidence_record.py:749:        "reviews/round-1/behaviour.md: `npm run e2e`: its last run has no exit (it ran in the "
    tests/test_evidence_record.py:1061:        "reviews/round-1/behaviour.md: `uv run pytest -q t.py`: its last run has no exit (it ran "
    tests/test_evidence_record.py:1145:        f"build/round-1.md: `{cited}`: its last run has no exit (it ran in the background)"
    tests/test_evidence_record.py:1251:    for why, words in (("it ran in the background", ev.CITED_NO_EXIT),
    tests/test_evidence_record.py:1470:             "READ_NOT_RUN", "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN",
    tests/test_evidence_record.py:1630:        for other in (factory.evidence.CITED_NEVER_RAN, factory.evidence.CITED_NO_EXIT):

### Call 46

Command:
    sed -n 1,30p tests/test_evidence_record.py; sed -n 4030,4062p tests/test_retro.py; sed -n 2116,2220p tests/test_evidence_record.py
Exit: 0
Output:
            "chain",
            "cd",
            "alike",
            "unseen",
        )


    # ------------------------------------------------------- 490 R9: a chain never read as its parts

    CHAIN_PARTS = ("ruff format --check .", "ruff check .", "pytest -q")


    @pytest.mark.parametrize(
        "cited",
        [
            "ruff format --check . || pytest -q",
            "ruff check . && pytest -q || ruff format --check .",
            "ruff check . | pytest -q",
            "! ruff check . && pytest -q",
            "ruff check . && pytest -q && make",

### Call 47

Command:
    uv run --group dev pytest -q --tb=short tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read tests/test_evidence_record.py::test_a_citation_within_a_call_counts_as_run tests/test_evidence_record.py::test_the_shapes_are_the_factory_s tests/test_retro.py::test_autonomy_counts_read_each_mend_cause 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-220
Exit: 0
Output:
    E
    E     Left contains one more item: 'build/round-1.md: `pytest -q | tail -3`: the session never ran it'
    E     Use -v to get more diff
    E   AssertionError: assert ('inside', 'p...ke', 'unseen') == ('inside', 'p...ke', 'unseen')
    E
    E     At index 4 diff: 'like' != 'alike'
    E     Use -v to get more diff
    E   AssertionError: assert {'never-run':...1, 'other': 2} == {'never-run':...pied': 1, ...}
    E
    E     Omitting 3 identical items, use -vv to show
    E     Differing items:
    E     {'other': 2} != {'other': 1}
    E     Right contains 1 more item:
    E     {'copied': 1}
    E     Use -v to get more diff
    FAILED tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read
    FAILED tests/test_evidence_record.py::test_a_citation_within_a_call_counts_as_run
    FAILED tests/test_evidence_record.py::test_the_shapes_are_the_factory_s - Ass...
    FAILED tests/test_retro.py::test_autonomy_counts_read_each_mend_cause - Asser...
    4 failed in 0.95s

### Call 48

Command:
    uv run --group dev pytest -q --tb=short tests/test_evidence_record.py::test_a_leading_cd_is_dropped 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260; git diff --stat -- scripts
Exit: 0
Output:
    E   AssertionError: ('cd <path-to-clone> && uv run pytest -q t.py', [])
    E   assert ['build/round...never ran it'] == []
    E
    E     Left contains one more item: 'build/round-1.md: `cd <path-to-clone> && uv run pytest -q t.py`: the session never ran it'
    E     Use -v to get more diff
    FAILED tests/test_evidence_record.py::test_a_leading_cd_is_dropped - Assertio...
    1 failed in 0.38s

### Call 49

Command:
    uv run --group dev pytest -q --tb=short tests/test_evidence_record.py::test_a_run_as_written_is_judged_first tests/test_evidence_record.py::test_a_cited_chain_is_read_as_its_commands 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
    E   AssertionError: cd /opt/b && uv run pytest -q t.py
    E   assert [] == ['build/round...run exited 1']
    E
    E     Right contains one more item: 'build/round-1.md: `cd /opt/a && uv run pytest -q t.py`: its last run exited 1'
    E     Use -v to get more diff
    E   AssertionError: ('ruff format --check . && ruff check . && pytest -q | tail -3', 'builder')
    E   assert ['build/round...t --check .`'] == []
    E
    E     Left contains one more item: 'build/round-1.md: `ruff format --check . && ruff check . && pytest -q | tail -3`: the session never ran it; it ran `ruff check .`, `ruff format --check .`'
    E     Use -v to get more diff
    FAILED tests/test_evidence_record.py::test_a_run_as_written_is_judged_first
    FAILED tests/test_evidence_record.py::test_a_cited_chain_is_read_as_its_commands
    2 failed in 1.07s

### Call 50

Command:
    uv run --group dev pytest -q --tb=short tests/test_evidence_record.py::test_a_command_inside_an_unsplit_call tests/test_evidence_record.py::test_a_printed_line_hides_no_run 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
    E   AssertionError: ('n=$(uv run pytest -q t.py 2>&1 | tail -1); echo $n', 'uv run pytest -q t.py')
    E   assert ['reviews/rou...never ran it'] == []
    E
    E     Left contains one more item: 'reviews/round-1/behaviour.md: `uv run pytest -q t.py`: the session never ran it'
    E     Use -v to get more diff
    E   AssertionError: ('cd /opt/x && uv run pytest -q t.py', [])
    E   assert (0 == 1)
    E    +  where 0 = len([])
    FAILED tests/test_evidence_record.py::test_a_command_inside_an_unsplit_call
    FAILED tests/test_evidence_record.py::test_a_printed_line_hides_no_run - Asse...
    2 failed in 0.32s

### Call 51

Command:
    sed -n 707,850p tests/test_evidence_record.py; grep -n "CITES_NOTHING\|cites no command" tests/*.py
Exit: 0
Output:
        "**End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One "
        "that failed is your evidence for a CHANGE, never a stop; one you never ran is a stop."
    )


    @pytest.mark.portable
    def test_the_evidence_prompts_ask_for_citations() -> None:
        """R12, 550 R15: the builder, the resolver and the behaviour check are asked to cite each
        command their claims rest on, the first two a green run of it, and told no more of how to run
        or word one: the script matches a citation by what ran."""
        for name, said in (("builder.md", CITES_GREEN), ("resolver.md", CITES_GREEN),
                           ("reviewer-behaviour.md", CITES_WHAT_RAN)):  # fmt: skip
            text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
            assert said in text, name


    # ---------------------------------------------------------------- 249: a cited part of a call
    tests/test_evidence_record.py:734:    assert found == ["build/round-1.md's `## Evidence` cites no command (`$ <command>`)"]
    tests/test_evidence_record.py:1473:    names = ("EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
    tests/test_modules.py:321:    "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",

### Call 52

Command:
    uv run --group dev pytest -q --tb=short tests/test_evidence_record.py::test_backslashes_match_however_escaped tests/test_evidence_record.py::test_an_edited_record_is_not_read tests/test_evidence_record.py::test_a_behaviour_check_s_red_is_not_a_stop tests/test_evidence_record.py::test_a_command_never_run_is_named 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error" | cut -c1-240
Exit: 0
Output:
    E     Use -v to get more diff
    E   AssertionError: []
    E   assert [] == ['build/round...n be checked']
    E
    E     Right contains one more item: "build/round-1.md: its evidence record, build/round-1.evidence.md, isn't one the script wrote: no command it cites can be checked"
    E     Use -v to get more diff
    E   AssertionError: []
    E   assert [] == ['reviews/rou... background)']
    E
    E     Right contains one more item: 'reviews/round-1/behaviour.md: `npm run e2e`: its last run has no exit (it ran in the background)'
    E     Use -v to get more diff
    E   assert [] == ['build/round... <command>`)']
    E
    E     Right contains one more item: "build/round-1.md's `## Evidence` cites no command (`$ <command>`)"
    E     Use -v to get more diff
    FAILED tests/test_evidence_record.py::test_backslashes_match_however_escaped
    FAILED tests/test_evidence_record.py::test_an_edited_record_is_not_read - Ass...
    FAILED tests/test_evidence_record.py::test_a_behaviour_check_s_red_is_not_a_stop
    FAILED tests/test_evidence_record.py::test_a_command_never_run_is_named - ass...
    4 failed in 0.71s

### Call 53

Command:
    uv run --group dev pytest -q --tb=line tests/test_evidence_record.py -k "failed_record_files or without_a_record or typed_exit or no_better_exit or never_run_is_named or unsplit_call or cited_chain" -n 2 2>&1 | grep -E "^E  |^/|^FAILED|passed|failed|Error" | cut -c1-420
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:482: AssertionError: []
    E   AssertionError: ('build/round-1.md', 'Built slice 1.
          12 passed
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:810: AssertionError: ('build/round-1.md', 'Built slice 1.
    E   AssertionError: []
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:1082: AssertionError: []
    E   AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': '81b5922', ...}
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:708: AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': '81b5922', ...}
    E   AssertionError: ('n=$(uv run pytest -q t.py 2>&1 | tail -1); echo $n', [])
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:2424: AssertionError: ('n=$(uv run pytest -q t.py 2>&1 | tail -1); echo $n', [])
    E   AssertionError: ruff format --check . && ruff check . && pytest -q | tail -3
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:2337: AssertionError: ruff format --check . && ruff check . && pytest -q | tail -3
    FAILED tests/test_evidence_record.py::test_a_command_never_run_is_named - Ass...
    FAILED tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named
    FAILED tests/test_evidence_record.py::test_without_a_record_the_reply_is_a_stop
    FAILED tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s
    FAILED tests/test_evidence_record.py::test_a_typed_exit_never_passes - Assert...
    FAILED tests/test_evidence_record.py::test_a_command_inside_an_unsplit_call
    FAILED tests/test_evidence_record.py::test_a_cited_chain_is_read_as_its_commands
    7 failed in 0.84s

### Call 54

Command:
    uv run --group dev pytest -q --tb=line tests/test_evidence_record.py -k "never_run_is_named or negated_citation_expects or only_refused_says or refused_call_cited_plainly" 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error" | cut -c1-300
Exit: 0
Output:
    E   AssertionError: []
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:726: AssertionError: []
    E   AssertionError: ([{'command': 'git grep -n "old-name" -- docs', 'exit': 1, 'why': None, 'output': ''}], 'builder')
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:1134: AssertionError: ([{'command': 'git grep -n "old-name" -- docs', 'exit': 1, 'why': None, 'output': ''}], 'builde
    E   AssertionError: []
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:1629: AssertionError: []
    E   AssertionError: ('builder', [])
    <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py:1718: AssertionError: ('builder', [])
    FAILED tests/test_evidence_record.py::test_a_command_never_run_is_named - Ass...
    FAILED tests/test_evidence_record.py::test_a_negated_citation_expects_a_non_zero_exit
    FAILED tests/test_evidence_record.py::test_a_citation_only_refused_says_to_rerun_it_alone
    FAILED tests/test_evidence_record.py::test_a_hook_refused_call_cited_plainly_says_a_hook_refused_it
    4 failed, 108 deselected in 0.44s

### Call 55

Command:
    ! grep -nE "return \[\] and|return None and|if False|if True|:= None|len\(units\) > 9|reversed\(forms\)|n == 1|\"like\"" plugins/factory/scripts/evidence.py; wc -l plugins/factory/scripts/evidence.py; git diff --stat -- scripts; sed -n 1,150p plugins/factory/scripts/evidence.py; cat .sdlc/work/550-evidence-citations-by-what-ran/plan.md; git grep -nE "copied (repl|output)|scratch|home again|repeated the (reply|one)" -- README.md docs plugins/factory/README.md plugins/factory/scripts plugins/factory/agents plugins/factory/skills plugins/factory/prompts AGENTS.md | cut -c1-200
Exit: 0
Output:
    - R12, R13, R15, R16: `checks.md`, since only a revert could break them.

    ## Rollback

    `git revert` of the change's commit restores the rules, the prompts and the tests. Nothing it leaves
    needs undoing: the evidence record's text is the same, and a `runs/mend-causes` written meanwhile
    only lacks `copied`.
    AGENTS.md:526:  change from `new` to `close` via `uv run --script` in a bare scratch repo (with `VIRTUAL_ENV`
    docs/CONTRIBUTING.md:87:`tests/test_adoption.py` runs a change from `new` to `close` in a bare scratch repo through
    docs/CONTRIBUTING.md:132:build scratch repos and run real trains and retrospectives, about 800 tests and 160 s of a 400 s
    docs/CONTRIBUTING.md:160:### A scratch folder for the suite
    docs/CONTRIBUTING.md:162:One run of the suite writes about 350,000 temp files, most of them the scratch git repos its
    docs/REFERENCE.md:2439:that repeated the one it replaced, comes only from earlier changes: its citations are now counted
    docs/REFERENCE.md:2666:empty scratch directory, with a timeout) and fills `session` from its init event: `probed`,
    plugins/factory/README.md:481:  behave as before and nothing is refused. Rechecking is a person's step: in an empty scratch
    plugins/factory/agents/reviewer-behaviour.md:15:you run nothing that writes outside a scratch directory of your own.
    plugins/factory/scripts/evidence.py:6:or output, and the reply's own `exit:` lines and copied output are never read (244).
    plugins/factory/scripts/landing.py:3516:        with tempfile.TemporaryDirectory() as scratch:
    plugins/factory/scripts/landing.py:3517:            where = Path(scratch)
    plugins/factory/scripts/landing.py:3524:            # The repository's own git dir, read and never written, with the scratch directory as

### Call 56

Command:
    cat > "$TMPDIR/plan2.py" <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/550-evidence-citations-by-what-ran/plan.md"); s=p.read_text()
    for o,n in [
    ("""  Rewritten: `_expected_run()` (one walk, latest call first, with `_part_run()`'s part match
      widened to several parts in a row), `_and_chain()` (as `_chain()`, the units of a `&&`, `;` or
      newline chain), `_unsplit_run()` (a command at a command's place inside a call kept whole),
      `_judged()` and `_never_ran_shape()` over them. Gone: the home, inside, scratch, undoubled,
      copied and lines-after-a-heredoc rules, `record_runs()`, and the docstring's paragraphs on them.
    ""","""  Rewritten: `_expected_run()` (one walk, latest call first, over `_run_in()`, which matches one
      part or several in a row, `_rows()`), `_bare_cd()` (a leading `cd <dir>` dropped), `_chain()`
      (the units of a `&&`, `;` or newline chain), `_found()` (those readings in order),
      `_inside_run()` over `_nested()` (a command at a command's place inside a call kept whole),
      `_unread_run()` (a call even `_nested()` can't read, named in the refusal), `_wrong()` (a run's
      problem, out of `_judged()`), `_judged()` and `_never_ran_shape()` over them. Gone: the home,
      inside, scratch, undoubled, copied and lines-after-a-heredoc rules, `record_runs()`, and the
      docstring's paragraphs on them.
    """),
    ("""- `plugins/factory/README.md`, `docs/REFERENCE.md`: the rules' list, and `copied` as a cause only
      earlier changes have.
    ""","""- `plugins/factory/README.md`, `docs/REFERENCE.md`: the rules' list, and `copied` as a cause only
      earlier changes have. `plugins/factory/skills/build/SKILL.md`: what an `## Evidence` holds.
    """),
    ("""- `tests/test_modules.py`: `EVIDENCE_NAMES`, and the `<tmp>` half of the marks test.
    ""","""- `tests/test_modules.py`: `EVIDENCE_NAMES`, and the `<tmp>` half of the marks test.
    - `tests/test_retro.py`: a recorded `copied` counts as itself (R14).
    """),
    ("""  `test_a_mending_session_records_what_it_replaced`. R14""","""  `test_a_mending_session_records_what_it_replaced`, and `test_a_replaced_line_changes_no_call_read`
      for a digest over a doubled backslash. R14"""),
    ]:
        assert s.count(o)==1,o; s=s.replace(o,n)
    p.write_text(s,newline="\n")
    EOF
    uv run --group dev python "$TMPDIR/plan2.py"
    git grep -nE "_home_walk|_home_run|_home_cd|_scratch\(|_undoubled|_copied\(|CITED_COPIED|CWD_RESET|_own_checkout|_part_run|_and_chain|_unsplit_run|_ran_in\(|_ran_as_cited|_refused_why|record_runs\b" -- . ':!.sdlc' | head
    cat > "$TMPDIR/e2e.py" <<'EOF'
    import sys, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    from test_evidence_record import _call, _cites, _found
    for cited in ("cd <dir> && uv run pytest -q", "cd /opt/x && uv run pytest -q", "uv run mypy ."):
        print(cited, "->", _found(Path(tempfile.mkdtemp()), "build/round-1.md", _cites(cited), [_call("uv run pytest -q", 0)]))
    EOF
    PYTHONPATH=tests uv run --group dev python "$TMPDIR/e2e.py"
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    tests/test_board_browser.py:646:def test_the_next_seeds_copy_says_copied(board_url, chromium) -> None:
    tests/test_land.py:7347:def test_land_check_probes_each_change_once_with_its_own_checkout(
    tests/test_round_gate.py:290:def test_check_puts_the_suite_temp_files_under_sdlc_scratch(tmp_path: Path) -> None:
    tests/test_round_gate.py:300:def test_check_leaves_the_temp_folder_alone_without_sdlc_scratch(tmp_path: Path) -> None:
    tests/test_suite_shape.py:60:def _commit_in_scratch(root: Path) -> subprocess.CompletedProcess[str]:
    tests/test_suite_shape.py:90:    done = _commit_in_scratch(tmp_path / "isolated")
    tests/test_suite_shape.py:94:    signed = _commit_in_scratch(tmp_path / "global")
    tests/test_suite_shape.py:98:    signed = _commit_in_scratch(tmp_path / "system")
    cd <dir> && uv run pytest -q -> ([], [])
    cd /opt/x && uv run pytest -q -> ([], [])
    uv run mypy . -> (['build/round-1.md: `uv run mypy .`: the session never ran it; it ran `uv run pytest -q`'], [{'cited': 'uv run mypy .', 'shape': 'alike', 'named': ['uv run pytest -q']}])
    All checks passed!
    465 files already formatted

### Call 57

Command:
    git diff plugins/factory/agents plugins/factory/prompts plugins/factory/skills plugins/factory/README.md docs
Exit: 0
Output:
    -The script can't accept your evidence: ${problems}. Run each command named again, unpiped and never inside a substitution, a subshell or a background job, and reply again, the whole reply, ending with ## Evidence: each command your claims
    +The script can't accept your evidence: ${problems}. Run each command named again, then reply again, the whole reply, ending with ## Evidence.

     ## verdict

    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index 8bd11e58d..97e66c51e 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -305,8 +305,8 @@ run is stopped, its problems and the way on, for the board and `/sdlc:status`;
     `build/round-<N>.files` by `snapshot`; `decisions.md` for the calls the agents raise; `notes.md` for
     what the rounds don't resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md`
     by `restart`. Say that the run will ask them about any blocking decision, and that every builder
    -report and behaviour check must end with its `## Evidence` (each command its claims rest on, cited
    -as it ran it, which the script checks against what the session ran), or the change stops: the
    +report and behaviour check must end with its `## Evidence` (each command its claims rest on,
    +which the script checks against what the session ran), or the change stops: the
     behaviour check runs the spec's end-to-end path, and reads `checks.md`
     without running it, which `/sdlc:ship` does under a prompt.

### Call 58

Command:
    cat > "$TMPDIR/wrap.py" <<'EOF'
    from pathlib import Path
    def e(path,o,n):
        p=Path(path); s=p.read_text(); assert s.count(o)==1,o; p.write_text(s.replace(o,n),newline="\n")
    e("docs/REFERENCE.md","""as never run), a mend with two causes counted under each and a mend recorded before causes were
    (no line) as `unknown`, and `by_role`, the same mends by the role mended; each commonest first. Then `never_ran`, the mends a citation
    never run stopped: `mends`,""","""as never run), a mend with two causes counted under each and a mend recorded before causes were
    (no line) as `unknown`, and `by_role`, the same mends by the role mended; each commonest first.
    Then `never_ran`, the mends a citation never run stopped: `mends`,""")
    e("plugins/factory/README.md","""cited as `$ <command>`. The agent
      never copies an exit or output: after each run, `agent` writes every shell call the session ran,
      from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md` and its
      kin), credentials redacted and vouched for in the records ledger, and the script checks
      each citation against""","""cited as `$ <command>`. The agent never copies an
      exit or output: after each run, `agent` writes every shell call the session ran, from its own
      stream, into the reply's evidence record (`build/round-<N>.evidence.md` and its kin),
      credentials redacted and vouched for in the records ledger, and the script checks each citation against""")
    e("plugins/factory/README.md","""the script checks each citation against that record (`evidence_problems()`), never the reply's own lines. A
      citation the""","""the script checks each
      citation against that record (`evidence_problems()`), never the reply's own lines. A citation the""")
    e("plugins/factory/skills/build/SKILL.md","""(each command its claims rest on,
    which the script checks against what the session ran), or the change stops: the
    behaviour check runs the spec's end-to-end path, and reads `checks.md`
    without running it,""","""(each command its claims rest on, which
    the script checks against what the session ran), or the change stops: the behaviour check runs the
    spec's end-to-end path, and reads `checks.md` without running it,""")
    e("plugins/factory/scripts/evidence.py","""cited as `$ <command>` (`cited_commands()`). The agent never copies an exit
    or output, and the reply's own `exit:` lines and copied output are never read (244).
    ""","""cited as `$ <command>` (`cited_commands()`). The agent never copies an exit or output, and the
    reply's own `exit:` lines and copied output are never read (244).
    """)
    EOF
    uv run --group dev python "$TMPDIR/wrap.py"; git diff -U0 docs plugins/factory/README.md plugins/factory/skills | grep '^+' | awk 'length>101'; sed -n 719,734p plugins/factory/README.md; sed -n 305,312p plugins/factory/skills/build/SKILL.md; sed -n 2434,2446p docs/REFERENCE.md
Exit: 0
Output:
    what the rounds don't resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md`
    by `restart`. Say that the run will ask them about any blocking decision, and that every builder
    report and behaviour check must end with its `## Evidence` (each command its claims rest on, which
    the script checks against what the session ran), or the change stops: the behaviour check runs the
    spec's end-to-end path, and reads `checks.md` without running it, which `/sdlc:ship` does under a prompt.

    ## Step 2 — WAIT for explicit approval
    `spurious_stops`: the mends, the one stop a run clears
    without the person, a build's (`build`) apart from a landing's (`landing`), the changes with any,
    and `per_change`; then `by_cause`, the mends by the cause the factory recorded for each in
    `runs/mend-causes` (a missing `## Evidence`, a citation never run, a file read with Read cited
    as run, verdict or decision lines, an arbiter's unread answers and the rest; `copied`, a reply
    that repeated the one it replaced, comes only from earlier changes: its citations are now counted
    as never run), a mend with two causes counted under each and a mend recorded before causes were
    (no line) as `unknown`, and `by_role`, the same mends by the role mended; each commonest first.
    Then `never_ran`, the mends a citation never run stopped: `mends`, `by_role` (from `runs/mend-causes`, so a change from before counts
    too), `by_shape`, their refused citations by the shape the factory recorded for each in
    `runs/never-ran.jsonl` (`inside` a call the script kept whole, `pipe`, `chain`, `cd`, `alike` a
    command it ran with other arguments, `unseen` none of these, `other` a name it doesn't know),
    each commonest first, and `unshaped`, the never-run mends with no line there, as every mend from

### Call 59

Command:
    cat > "$TMPDIR/wrap2.py" <<'EOF'
    import textwrap
    from pathlib import Path
    def rewrap(path, first, last, ind=""):
        p=Path(path); L=p.read_text().split("\n")
        a=next(i for i,l in enumerate(L) if l.startswith(first)); b=next(i for i in range(a,len(L)) if L[i].startswith(last))
        t=" ".join(l.strip() for l in L[a:b+1])
        L[a:b+1]=textwrap.wrap(t,100,initial_indent=ind,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False)
        p.write_text("\n".join(L),newline="\n")
    p=Path("docs/REFERENCE.md"); s=p.read_text(); o="(`inside` a call the script kept whole, `pipe`,"; assert s.count(o)==1
    p.write_text(s.replace(o,"(`inside` a call the script couldn't read, `pipe`,"),newline="\n")
    rewrap("docs/REFERENCE.md","Then `never_ran`, the mends a citation","each commonest first, and `unshaped`")
    rewrap("plugins/factory/README.md","  citation against that record (`evidence_problems()`), never","  docstring.","  ")
    rewrap("plugins/factory/skills/build/SKILL.md","spec's end-to-end path, and reads `checks.md` without","spec's end-to-end path")
    EOF
    uv run --group dev python "$TMPDIR/wrap2.py"; git diff -U0 docs plugins/factory/README.md plugins/factory/skills | grep '^[+-]'; git grep -n "kept whole" -- docs plugins tests | cut -c1-140; uv run --group dev python "$TMPDIR/checks.py" | grep -- '->'
Exit: 0
Output:
    +++ b/plugins/factory/skills/build/SKILL.md
    -report and behaviour check must end with its `## Evidence` (each command its claims rest on, cited
    -as it ran it, which the script checks against what the session ran), or the change stops: the
    -behaviour check runs the spec's end-to-end path, and reads `checks.md`
    -without running it, which `/sdlc:ship` does under a prompt.
    +report and behaviour check must end with its `## Evidence` (each command its claims rest on, which
    +the script checks against what the session ran), or the change stops: the behaviour check runs the
    +spec's end-to-end path, and reads `checks.md` without running it, which `/sdlc:ship` does under a
    +prompt.
    plugins/factory/scripts/evidence.py:471:    """`text`'s words, quotes kept whole (477): outside them any whitespace a break, as
    plugins/factory/scripts/evidence.py:1194:    """The latest of `calls` that `_split()` kept whole and that holds citation `text` at a
    tests/test_checkout.py:645:    """R14: kept whole when what it pushed is the remote's tip, and replaced by what the tip says
    tests/test_evidence_record.py:1888:# ---------------------------------------------------------------- 473: a call kept whole says why
    tests/test_evidence_record.py:1945:    kept whole, is refused in the old words."""
    tests/test_evidence_record.py:2437:    # A run of its own is judged before one inside a call kept whole.
    tests/test_evidence_record.py:2468:    red command and one inside a call kept whole."""
    The committed records replay -> 0
    The wording rules are gone -> 0
    The prompts are shorter -> 0
    The docs match -> 0

### Call 60

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 550
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 61

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 56%]
    ........................................................................ [ 64%]
    ........................................................................ [ 72%]
    ........................................................................ [ 80%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    ............................                                             [100%]
    892 passed in 152.21s (0:02:32)

### Call 62

Command:
    uv run --group dev python "$TMPDIR/checks.py"
Exit: 0
Output:
    The committed records replay -> 0
     our 1 (unseen): `grep -rn "older_deploy" scripts tests docs AGENTS.md; grep -nE 'older-deploy-record' .sdlc/deprecations.toml; grep -n "test_a_deploy_record_from_before" tests/test_deploy.py; tr -s '[:space:]' ' ' < docs/REFERENCE.md | gre

    # Taken by the base's judge and refused by this one: 0


    # Refused as never ran, though a call ran it: 0


    1107 records, 0 no reply, 3837 citations, 3790 both take, 46 both refuse

    The wording rules are gone -> 0
     evidence.py:     1762 lines, now     1549

    The prompts are shorter -> 0
     the three prompts: 7326 words, now 6188

    The docs match -> 0

### Call 63

Command:
    PYTHONPATH=tests uv run --group dev python "$TMPDIR/e2e.py"
Exit: 0
Output:
    cd <dir> && uv run pytest -q -> ([], [])
    cd /opt/x && uv run pytest -q -> ([], [])
    uv run mypy . -> (['build/round-1.md: `uv run mypy .`: the session never ran it; it ran `uv run pytest -q`'], [{'cited': 'uv run mypy .', 'shape': 'alike', 'named': ['uv run pytest -q']}])

### Call 64

Command:
    ! git grep -nE "copied reply|cd. home after|into a scratch|exactly as you ran it" -- README.md docs plugins/factory/README.md plugins/factory/agents plugins/factory/prompts plugins/factory/skills plugins/factory/scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 65

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M tests/prompts/land-mend-evidence.txt
     M tests/prompts/land-reask-evidence.txt
     M tests/prompts/mend-behaviour.txt
     M tests/prompts/mend-builder.txt
     M tests/prompts/patch-mend-builder.txt
     M tests/prompts/reask-builder.txt
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/550-evidence-citations-by-what-ran/
    b317af91 Close 549-simple-harness-rule

