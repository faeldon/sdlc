# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ac7ac242-555d-4387-858b-401a65704017
Task: build

### Call 1

Command:
    cd .sdlc/work/544-failed-scratch-move-stays-home && ls -R . && cat *.md; git status --short; git log --oneline -3; git grep -n -i "scratch" -- ../../../plugins ../../../scripts ../../../docs | cut -c1-220 | head -120
Exit: 0
Output:
    ../../../docs/CONTRIBUTING.md:160:### A scratch folder for the suite
    ../../../docs/CONTRIBUTING.md:162:One run of the suite writes about 350,000 temp files, most of them the scratch git repos its
    ../../../docs/CONTRIBUTING.md:169:`SDLC_SCRATCH` moves it. Set it to an existing folder in the environment the gate runs in, and
    ../../../docs/CONTRIBUTING.md:177:  <container> APFS Scratch`, the container `diskutil list` shows), with its file events and
    ../../../docs/CONTRIBUTING.md:178:  Spotlight off: an empty `.fseventsd/no_log` at its root (`mkdir /Volumes/Scratch/.fseventsd &&
    ../../../docs/CONTRIBUTING.md:179:  touch /Volumes/Scratch/.fseventsd/no_log`, then unmount and mount it again) and
    ../../../docs/CONTRIBUTING.md:180:  `sudo mdutil -i off /Volumes/Scratch`. Then `export SDLC_SCRATCH=/Volumes/Scratch`.
    ../../../docs/CONTRIBUTING.md:182:  `mkdir -p <path> && export SDLC_SCRATCH=<path>`.
    ../../../docs/CONTRIBUTING.md:184:  in its performance mode, and `SDLC_SCRATCH` set to a folder on it.
    ../../../docs/REFERENCE.md:2623:empty scratch directory, with a timeout) and fills `session` from its init event: `probed`,
    ../../../plugins/factory/README.md:481:  behave as before and nothing is refused. Rechecking is a person's step: in an empty scratch
    ../../../plugins/factory/agents/reviewer-behaviour.md:15:you run nothing that writes outside a scratch directory of your own.
    ../../../plugins/factory/scripts/landing.py:3515:        with tempfile.TemporaryDirectory() as scratch:
    ../../../plugins/factory/scripts/landing.py:3516:            where = Path(scratch)
    ../../../plugins/factory/scripts/landing.py:3523:            # The repository's own git dir, read and never written, with the scratch directory as
    ../../../scripts/metrics.py:869:SCRATCH = ("/dev/", "/tmp/", "/private/tmp/", "/var/folders/", "$TMPDIR", "${TMPDIR}")
    ../../../scripts/metrics.py:912:    file (a redirect outside `SCRATCH`, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, an
    ../../../scripts/metrics.py:957:        if target and not target.startswith(SCRATCH):
    ../../../scripts/retro.py:6618:    with tempfile.TemporaryDirectory(prefix="sdlc-harness-") as scratch:
    ../../../scripts/retro.py:6620:            claude, ["-p", HARNESS_PROMPT, *HARNESS_PROBE_ARGS], Path(scratch),

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home && grep -n "_home_walk\|_home_cd\|_inside\|def _home\|<tmp>\|337\|^def \|_left_out" plugins/factory/scripts/evidence.py; sed -n 1,200p plugins/factory/scripts/evidence.py; grep -n "<tmp>\|337\|reset to\|^def " tests/test_evidence.py; grep -n "<tmp>\|337" tests/test_evidence_record.py plugins/factory/scripts/*.py plugins/factory/README.md plugins/factory/agents/*.md | cut -c1-220
Exit: 0
Output:
    tests/test_evidence_record.py:2025:    """337 R9: being copied excuses nothing. A copied reply mixing a command no run holds, one run
    tests/test_evidence_record.py:2044:# ---------------------------------------------------------- 337 D1: a failed call moves nothing
    tests/test_evidence_record.py:2048:    """337 R1, R2 (D1): a call that moved into a folder inside the session's own checkout and
    tests/test_evidence_record.py:2078:    """337 R3 (D1): a failed call's move that isn't plainly inside the checkout still takes the
    tests/test_evidence_record.py:2108:    """337 R4: 327's committed behaviour record and reply, read again: every citation whose
    plugins/factory/scripts/evidence.py:60:A move inside the checkout (337, D1). A call that exited non-zero, made at home, whose every move
    plugins/factory/scripts/evidence.py:71:A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    plugins/factory/scripts/evidence.py:307:    `replaced` is the digest of the reply this run wrote over (`citations_digest()`, 337 R6)."""
    plugins/factory/scripts/evidence.py:413:    it wrote over when it has one (`Replaced:`, 337 R6), and each call's command, its exit
    plugins/factory/scripts/evidence.py:464:# A run's header line naming the reply it wrote over by its citations' digest (337 R6): written
    plugins/factory/scripts/evidence.py:473:    "replaced"}`, a run with no call included: its header read back (337 R6), `replaced` None
    plugins/factory/scripts/evidence.py:489:    """The digest a reply's citations are known by (337 R6): the first 16 hex characters of a
    plugins/factory/scripts/evidence.py:703:    folder inside the session's own checkout `own` (337 R1, R3): one word, either a path under
    plugins/factory/scripts/evidence.py:742:    or inside the checkout (`_inside()`, 337 D1: the committed records show a failed call's move
    plugins/factory/scripts/evidence.py:1168:# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.
    plugins/factory/scripts/evidence.py:1313:    (337 R7, R8): the record's latest run names, by `Replaced:`, the digest of these very
    plugins/factory/scripts/evidence.py:1315:    A record with no such line, from before 337 included, is never copied."""
    plugins/factory/scripts/evidence.py:1557:    written, with `replaced`'s line when given (337 R6). Raises OSError when it can't: no
    plugins/factory/scripts/factory.py:9868:    which a mending session is about to write over (337 R6); None when it has no `## Evidence`
    plugins/factory/scripts/factory.py:10273:    # tell a reply that repeats it (337 R6).

### Call 3

Command:
    sed -n 655,800p plugins/factory/scripts/evidence.py; grep -n "CD_MOVES_RE\|CWD_RESET\|BARE_CLONE" plugins/factory/scripts/evidence.py; sed -n 2040,2160p tests/test_evidence_record.py; grep -n "def _placeholders" -A75 plugins/factory/scripts/factory.py; grep -n "tmp>" -r plugins/factory/scripts scripts | head -20
Exit: 0
Output:
    6063-    written as `evidence.REDACTED`, as the evidence record writes it (414): a filed reply and its
    6064-    record never disagree. Autopilot's planner and intent-writer replies
    6065-    (`cmd_autopilot_agent()`) and a seed's spec draft (`cmd_seed_spec()`, which `open-seed` and
    6066-    `write-spec` commit with the change) are filed through it too, though they owe no record
    6067-    (440). `text` as it is when none matches or none is set."""
    6068-    for shape in evidence_redact(root):
    6069-        text = shape.sub(evidence.REDACTED, text)
    6070-    return text
    6071-
    6072-
    6073-def forbidden_lines(folder: Path, root: Path | None = None) -> list[str]:
    6074-    """Each line of a file in the change's folder that a shape in `DEFUSE` matches, or, given
    6075-    `root`, one of its terms (`_main_terms()`), or, in a reply that has an evidence record
    6076-    (`evidence.evidence_record()`), a match of the base branch's `[evidence] redact` (414), as
    6077-    `<path>:<line>`, the text never quoted: what the repo's scan, or the host's own content check,
    6078-    would refuse once it is committed."""
    6079-    shapes = [shape for shape, _ in run_records.DEFUSE] + _main_terms(root)
    6080-    pattern = re.compile("|".join(shapes), re.IGNORECASE)
    6081-    hosted = evidence_redact(root) if root is not None else ()
    scripts/run_records.py:2919:TMP_MARK = "<tmp>"

### Call 4

Command:
    git show 8dade6a3^:.sdlc/work/540-fenced-prompts-arent-a-scaffold/build/round-1.behaviour.evidence.md > /dev/null && git show 8dade6a3^:.sdlc/work/540-fenced-prompts-arent-a-scaffold/build/round-1.behaviour.evidence.md | grep -n "tmp>\|Exit\|^\$\|reset\|^#\|cd " | cut -c1-420 | head -150
Exit: 0
Output:
    674:Exit: 75
    678:### Call 2
    682:Exit: 0
    705:### Call 3
    709:Exit: 0
    711:    <tmp>/tmp.oeIegz9wyM
    713:### Call 4
    716:    S=<tmp>/tmp.oeIegz9wyM; W=<path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; mkdir "$S/host" && cd "$S/host" && git init -q -b main && git commit -q --allow-empty -m init && uv run --quiet --script "$W/scripts/sd
    717:Exit: 0
    719:      created  <tmp>/tmp.oeIegz9wyM/host/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)
    720:      created  <tmp>/tmp.oeIegz9wyM/host/.sdlc/work/001-reopen-drafts/spec.md  (plugin template)
    721:      created  <tmp>/tmp.oeIegz9wyM/host/.sdlc/work/001-reopen-drafts/plan.md  (plugin template)
    724:        next: fill in <tmp>/tmp.oeIegz9wyM/host/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome, then /sdlc:spec)
    725:    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold
    727:### Call 5
    730:    cd <tmp>/tmp.oeIegz9wyM/host && printf -- '---\nid: 001\nslug: reopen-drafts\ntier: 2\nimpact: patch\nstage: plan\ncreated: 2026-12-23\nupdated: 2026-12-23\norigin: self\n---\n\n# 001 — Reopen drafts\n\n## Problem\n\nA closed draft
    731:Exit: 0
    733:    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold
    735:### Call 6
    738:    cd <tmp>/tmp.oeIegz9wyM/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py status && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-are

### Call 5

Command:
    grep -n "def _tree_runs" -B2 -A28 tests/test_evidence_record.py; grep -n "^PYTEST\|^ABSENT\|^import\|^from\|def _call\b" -A1 tests/test_evidence_record.py | head -40; grep -n "run_records\|factory\.\(_\|[a-z]\)" plugins/factory/scripts/evidence.py | head -40; sed -n 636,650p plugins/factory/scripts/evidence.py; grep -n "BARE_CLONE\|TMP_MARK\|CLONE_MARK" -r tests plugins/factory/scripts scripts | head -20; git grep -n -i "cwd\|no reset\|failed call\|home walk\|moved inside" -- plugins/factory/README.md plugins/factory/agents plugins/factory/prompts docs AGENTS.md | cut -c1-240; grep -n "_inside\|failed call" -r plugins/factory/scripts tests scripts| cut -c1-160
Exit: 0
Output:
    tests/test_evidence_record.py:2314:def test_the_evidence_prompts_say_never_inside_a_substitution() -> None:
    tests/test_evidence_record.py:2429:def test_a_line_break_inside_a_call_stays_in_its_line() -> None:
    tests/test_metrics.py:3025:def test_a_step_run_inside_its_skill_names_the_skill(tmp_path: Path) -> None:
    tests/test_factory_agent.py:2606:def test_an_agent_session_is_marked_and_tell_refuses_inside_one(tmp_path, capsys, monkeypatch):
    plugins/factory/scripts/factory.py:1306:        if key in ("serve", "url", "shoot") and text or key == "fixture" and _inside(value):
    plugins/factory/scripts/factory.py:1330:def _inside(value: object) -> bool:
    tests/test_gate_queue.py:108:def test_urgent_after_is_inside_the_slot_wait() -> None:
    tests/test_board.py:472:def test_a_long_next_step_wraps_inside_its_card() -> None:
    tests/test_board.py:1469:def test_the_open_drawer_keeps_tab_inside_it() -> None:
    tests/test_sdlc.py:910:def test_new_worktree_from_inside_a_worktree_lands_under_the_main_checkout(tmp_path: Path) -> None:
    tests/test_sdlc.py:1781:def test_close_from_inside_the_worktree_merges_then_keeps_it(
    tests/test_machine.py:836:def test_a_check_inside_an_agent_counts_the_agents_hold(tmp_path, capfd, monkeypatch) -> None:
    tests/test_machine.py:857:def test_a_check_inside_an_agent_starts_past_a_gate_that_cannot(tmp_path, capfd, monkeypatch):
    tests/test_machine.py:1494:def test_a_check_inside_an_agent_names_what_its_caller_held(tmp_path, monkeypatch) -> None:
    tests/test_machine.py:2094:def test_a_check_inside_a_held_command_counts_its_hold(tmp_path, capfd, monkeypatch) -> None:
    tests/test_machine.py:3688:def test_a_check_inside_an_agent_never_waits_on_cpu(tmp_path, monkeypatch, capsys, others):
    tests/test_machine.py:3884:def test_a_check_inside_an_agent_keeps_its_turn(tmp_path, monkeypatch) -> None:
    tests/test_skills.py:688:def test_ship_checks_the_context_docs_inside_its_one_gate() -> None:
    tests/test_ship_rounds.py:239:def test_a_fix_inside_read_paths_gets_the_fix_diff_and_the_findings_it_answers(
    tests/test_autopilot.py:3654:def test_own_paths_are_the_running_plugins_dirs_inside_main() -> None:

### Call 6

Command:
    sed -n 716,736p plugins/factory/README.md; sed -n 285,335p tests/test_modules.py; sed -n 2740,2760p tests/test_modules.py; sed -n 1100,1127p tests/test_evidence_record.py; grep -n "def _judged" -A25 tests/test_evidence_record.py | head -50; grep -n "def _in_tree" -A22 tests/test_evidence_record.py; cat .sdlc/work/<540>* 2>/dev/null | head -1; sed -n 4,30p CHANGELOG.md; git log -3 --stat --format=%s -- plugins/factory/scripts/evidence.py | head -40
Exit: 0
Output:
    1404-
    1405-
    1406-def test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied(tmp_path) -> None:
    1407-    """305: in a change's own worktree, a `cd` into it, spelled out, raw or as the bare
    1408-    `<path-to-clone>` (300's one-way rule), is satisfied; one into another change's worktree
    1409-    still has to have run."""
    (eval):1: no matches found: .sdlc/work/<540>*
    sed: CHANGELOG.md: No such file or directory
    Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record

     plugins/factory/scripts/evidence.py | 14 ++++++++------
     1 file changed, 8 insertions(+), 6 deletions(-)
    Find why the behaviour check and the builder stop as "never ran", and cut the commonest cause

     plugins/factory/scripts/evidence.py | 277 +++++++++++++++++++++++++++---------
     1 file changed, 210 insertions(+), 67 deletions(-)
    A `$'…'` word splits and records as the shell reads it, and the slot functions drop `gate_jobs`

     plugins/factory/scripts/evidence.py | 51 +++++++++++++++++++++++++++++--------
     1 file changed, 40 insertions(+), 11 deletions(-)

### Call 7

Command:
    cat > /tmp/ins544.py <<'EOF'
    p="tests/test_evidence_record.py"
    s=open(p,encoding="utf-8").read()
    new='''def test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing(tmp_path) -> None:
        """544: 540's shape. A scratch-repo step that moved under `<tmp>` and exited non-zero, with no
        reset line, leaves the session at home, so the command run bare after it, cited led by a `cd`
        home, is judged by that run's own exit. The step itself still didn't run at home."""
        step = "perl -ni -e 'print unless /^```/' spec.md && uv run sdlc.py vet --strict"
        home = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"
        for into in ("<tmp>/tmp.a1/host", '"<tmp>/tmp.a1/a host/"'):
            moving = _call(f"cd {into} && {step}", 1, "001: spec.md is unfilled")
            assert _tree_runs(tmp_path, home, [moving, _call(PYTEST, 0, "4 passed")]) == [], into
            found = _tree_runs(tmp_path, home, [moving, _call(PYTEST, 1)])
            assert len(found) == 1 and "its last run exited 1" in found[0], (into, found)
            found = _tree_runs(tmp_path, f"cd <path-to-clone> && {step}", [moving])
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (into, found)


    def test_a_scratch_move_that_may_have_carried_still_leaves(tmp_path) -> None:
        """544: with no reset line, a move under `<tmp>` still takes the session away when its call
        exited 0, gave no exit or only echoed a non-zero one, when it isn't plainly under `<tmp>`, and
        when the call moved elsewhere too; a failed one made while away brings nothing home; and a
        failed move into another change's worktree or the main checkout reads as before."""
        main = tmp_path / "repo"
        home = f"cd <path-to-clone> && {PYTEST}"
        scratch = "cd <tmp>/tmp.a1/host"
        for before in (
            [_call(f"{scratch} && true", 0)],
            [_call(f"{scratch} && {ABSENT}", None, why="it ran in the background")],
            [_call(f'{scratch} && false; echo "exit: $?"', 1, "exit: 1")],
            [_call("cd <tmp>/../x && false", 1)],
            [_call("cd <tmp>/$X && false", 1)],
            [_call("cd <tmp>/`pwd` && false", 1)],
            [_call("cd <tmp>/a\\\\b && false", 1)],
            [_call("cd <tmp>x/y && false", 1)],
            [_call(f"{scratch} && cd /opt/x && false", 1)],
            [_call("cd /opt/x", 0), _call(f"{scratch} && false", 1)],
            [_call(f"cd {main}/.claude/worktrees/002-other && false", 1)],
            [_call(f"cd {main} && false", 1)],
        ):
            found = _tree_runs(tmp_path, home, [*before, _call(PYTEST, 0)])
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (before, found)


    '''
    a='REAL = "327-round-selector-runs-script"\n'
    assert s.count(a)==1
    open(p,"w",encoding="utf-8",newline="\n").write(s.replace(a,new+a))
    p="tests/test_modules.py"
    s=open(p,encoding="utf-8").read()
    s=s.replace('''def test_the_evidence_clone_mark_is_the_factorys() -> None:
        """305: the bare mark the evidence check reads a session's own checkout by is the one
        `_placeholders()` writes."""
    ''','''def test_the_evidence_marks_are_the_factorys() -> None:
        """305, 544: the marks the evidence check reads a session's own checkout and a scratch
        directory by are the ones `_placeholders()` writes."""
    ''').replace('''BARE_CLONE == factory.run_records.CLONE_MARK
    ''','''BARE_CLONE == factory.run_records.CLONE_MARK
        assert factory.evidence.BARE_TMP == factory.run_records.TMP_MARK
    ''').replace('''"_home", "_own_checkout", "_home_cd",''','''"BARE_TMP", "_scratch", "_home", "_own_checkout", "_home_cd",''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 /tmp/ins544.py; rm /tmp/ins544.py; git diff --stat; git grep -n "evidence_clone_mark"
    uv run --group dev pytest -q tests/test_evidence_record.py -k scratch 2>&1 | tail -30
Exit: 0
Output:
        def test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing(tmp_path) -> None:
            """544: 540's shape. A scratch-repo step that moved under `<tmp>` and exited non-zero, with no
            reset line, leaves the session at home, so the command run bare after it, cited led by a `cd`
            home, is judged by that run's own exit. The step itself still didn't run at home."""
            step = "perl -ni -e 'print unless /^```/' spec.md && uv run sdlc.py vet --strict"
            home = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"
            for into in ("<tmp>/tmp.a1/host", '"<tmp>/tmp.a1/a host/"'):
                moving = _call(f"cd {into} && {step}", 1, "001: spec.md is unfilled")
    >           assert _tree_runs(tmp_path, home, [moving, _call(PYTEST, 0, "4 passed")]) == [], into
    E           AssertionError: <tmp>/tmp.a1/host
    E           assert ['build/round...et --strict`'] == []
    E
    E             Left contains one more item: "build/round-1.md: `cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && uv run pytest -q t.py`: the session never ran it; it ran `cd <tmp>/tmp.a1/host && perl -ni -e 'print unless /^```/' spe
    E             Use -v to get more diff

    tests/test_evidence_record.py:2112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
    1 failed, 1 passed, 120 deselected in 2.38s

### Call 8

Command:
    cat > /tmp/ed544.py <<'EOF'
    def sub(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a)
            s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    sub("plugins/factory/scripts/evidence.py",
    ('''the records show it carrying as often as not, and a failed move outside the checkout is read as
    before too.
    ''','''the records show it carrying as often as not, and a failed move outside the checkout is read as
    before too, but for one into a scratch directory.

    A move into a scratch directory (544). A failed call's move plainly under the system temp folder,
    `<tmp>/…` as the record writes it (`_scratch()`), leaves the session at home as one inside the
    checkout does: 540's behaviour record holds, in each of its three runs, a
    `cd <tmp>/…/host && … vet --strict` that exited 1 with no reset line, then a bare pytest naming the
    worktree's own `tests/…`, which passed. The harness resets a failed call's directory without saying
    so. That record shows `<tmp>` alone, so a failed move into any other folder outside the checkout,
    another change's worktree and the main checkout included, still takes the session away.
    '''),
    ('''BARE_CLONE_RE = re.compile(''','''# The system temp folder as `_placeholders()` writes it (544): `run_records.py`'s `TMP_MARK`, pinned
    # by the same test.
    BARE_TMP = "<tmp>"
    BARE_CLONE_RE = re.compile('''),
    ('''def _home_calls(calls''','''def _scratch(arg: str) -> bool:
        """Whether `arg`, the text after a `cd`, `pushd` or `popd`, plainly names a folder under the
        system temp folder as the record writes it, `<tmp>/…` (544): one word with no `..` part and no
        `$`, backtick or backslash. The checkouts are marked before it, so one kept there is never
        written so."""
        try:
            words = shlex.split(arg)
        except ValueError:
            return False
        if len(words) != 1 or not words[0].startswith(f"{BARE_TMP}/"):
            return False
        return ".." not in words[0].split("/") and not any(c in arg for c in "$`\\\\")


    def _home_calls(calls'''),
    ('''    only home; it stays home when it was there and the call exited non-zero with every move home
        or inside the checkout (`_inside()`, 337 D1: the committed records show a failed call's move
        never carrying); else a move elsewhere leaves it away.''','''    only home; it stays home when it was there and the call exited non-zero with every move home,
        inside the checkout (`_inside()`, 337 D1: the committed records show a failed call's move
        never carrying) or into a scratch directory under `<tmp>` (`_scratch()`, 544: 540's record
        shows the same there, with no reset line); else a move elsewhere leaves it away.'''),
    ('''            and all(h or _inside(a, own) for h, a in zip(moves, args, strict=True))
    ''','''            and all(
                    h or _inside(a, own) or _scratch(a) for h, a in zip(moves, args, strict=True)
                )
    '''))
    sub("plugins/factory/README.md",
    ('''a failed call's move inside the checkout, a copied reply, a record never
      written)''','''a failed call's move inside the checkout or into a scratch
      directory, a copied reply, a record never written)'''))
    EOF
    python3 /tmp/ed544.py; rm /tmp/ed544.py
    sed -n 40,72p plugins/factory/scripts/evidence.py; grep -n "def _scratch" -A16 plugins/factory/scripts/evidence.py
    uv run --group dev ruff format plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py; uv run --group dev ruff check plugins tests
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py 2>&1 | tail -15; git diff --stat; sed -n 636,655p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    def _shown(text: str) -> str:
        """`text` as a refusal quotes it (477): runs of ASCII whitespace one space, as ever, and each
        other space shown as its `\\uHHHH` escape, so the reader sees what the session ran."""
        spaced = ASCII_SPACE_RE.sub(" ", text).strip(ASCII_SPACE)
        return "".join(f"\\u{ord(c):04x}" if c.isspace() and c != " " else c for c in spaced)


    def _undoubled(key: str) -> str:
        """Citation `key` with one level of doubled backslashes undone, each `\\\\` read as `\\`
        (402): the text Markdown's escaping makes of a command that held a `\\`. Read only when `key`
        as written matches no run, and never the other way."""
        return key.replace("\\\\", "\\")


    # The main checkout's root as `factory._placeholders()` writes it, where no worktree's place under
    # it follows: the one mark a citation may write for this change's own worktree too (300).
    # `factory.py`'s `CLONE_MARK`, pinned by `tests/test_modules.py`.
    BARE_CLONE = "<path-to-clone>"
    # The system temp folder as `_placeholders()` writes it (544): `run_records.py`'s `TMP_MARK`, pinned

### Call 9

Command:
    cat > /tmp/ed544.py <<'EOF'
    def sub(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a)
            s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    T='''# The system temp folder as `_placeholders()` writes it (544): `run_records.py`'s `TMP_MARK`, pinned
    # by the same test.
    BARE_TMP = "<tmp>"
    '''
    R='''BARE_CLONE_RE = re.compile(rf"{re.escape(BARE_CLONE)}(?!/\\.claude/worktrees/)")
    '''
    sub("plugins/factory/scripts/evidence.py",(T+R,R+T),
    ('''shows the same there, with no reset line); else a move elsewhere leaves it away. Conservative: a `cd` elsewhere in a
        subshell or a brace group counts as a move too, a call with no exit is read as one that moved,
        and a move with no reset line keeps the session away, the harness's rule not guessed."""''',
    '''shows the same there, with no reset line); else a move elsewhere leaves it away.
        Conservative: a `cd` elsewhere in a subshell or a brace group counts as a move too, a call
        with no exit is read as one that moved, and any other move with no reset line keeps the
        session away, the harness's rule not guessed."""'''),
    ('''`$`, backtick or backslash. The checkouts are marked before it, so one kept there is never
        written so."""''','''`$`, backtick or backslash. The main checkout and the session's own are marked first, so
        neither, nor a worktree under the main one, is ever written so."""'''))
    sub("tests/test_modules.py",('''"BARE_TMP", "_scratch", "_home", "_own_checkout", "_home_cd",''','''"BARE_TMP", "_scratch",
        "_home", "_own_checkout", "_home_cd",'''))
    EOF
    python3 /tmp/ed544.py; rm /tmp/ed544.py
    uv run --group dev ruff format --check . ; uv run --group dev ruff check .; git diff plugins
Exit: 0
Output:
    -    and a move with no reset line keeps the session away, the harness's rule not guessed."""
    +    only home; it stays home when it was there and the call exited non-zero with every move home,
    +    inside the checkout (`_inside()`, 337 D1: the committed records show a failed call's move
    +    never carrying) or into a scratch directory under `<tmp>` (`_scratch()`, 544: 540's record
    +    shows the same there, with no reset line); else a move elsewhere leaves it away.
    +    Conservative: a `cd` elsewhere in a subshell or a brace group counts as a move too, a call
    +    with no exit is read as one that moved, and any other move with no reset line keeps the
    +    session away, the harness's rule not guessed."""
         started, home, run, at_home = [], [], None, True
         for call in calls:
             if call["run"] != run:
    @@ -761,7 +788,7 @@ def _home_walk(calls: list[dict], own: str) -> tuple[list[dict], list[dict]]:
             elif (
                 at_home
                 and failed
    -            and all(h or _inside(a, own) for h, a in zip(moves, args, strict=True))
    +            and all(h or _inside(a, own) or _scratch(a) for h, a in zip(moves, args, strict=True))
             ):
                 pass
             elif moves:

### Call 10

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k scratch 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250; git show 8dade6a3^:.sdlc/work/540-fenced-prompts-arent-a-scaffold/build/round-1.behaviour.evidence.md | sed -n '735,$p' | cut -c1-300 | grep -v '^ *$' | tail -45
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 11

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k scratch 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250
Exit: 0
Output:
            when the call moved elsewhere too; a failed one made while away brings nothing home; and a
            failed move into another change's worktree or the main checkout reads as before."""
    E           AssertionError: ([{'command': 'cd <tmp>/tmp.a1/host && true', 'exit': 0, 'why': None, 'output': ''}], [])
    E           assert (0 == 1)
    E            +  where 0 = len([])
    1 failed, 1 passed, 120 deselected in 42.46s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k scratch 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250
Exit: 0
Output:
            when the call moved elsewhere too; a failed one made while away brings nothing home; and a
            failed move into another change's worktree or the main checkout reads as before."""
    E           AssertionError: ([{'command': 'cd <tmp>/pytest-of-<user>/pytest-5062/test_a_scratch_move_that_may_h0/repo/.claude/worktrees/002-other && false', 'exit': 1, 'why': None, 'outp
    E           assert (0 == 1)
    E            +  where 0 = len([])
    1 failed, 1 passed, 120 deselected in 1.93s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k scratch 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250
Exit: 0
Output:
            when the call moved elsewhere too; a failed one made while away brings nothing home; and a
            failed move into another change's worktree or the main checkout reads as before."""
    E           AssertionError: ([{'command': 'cd <tmp>/pytest-of-<user>/pytest-5065/test_a_scratch_move_that_may_h0/repo && false', 'exit': 1, 'why': None, 'output': ''}], [])
    E           assert (0 == 1)
    E            +  where 0 = len([])
    1 failed, 1 passed, 120 deselected in 2.06s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k scratch 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 15

Command:
    cat > /tmp/replay544.py <<'EOF'
    import subprocess, sys
    sys.path.insert(0, "tests")
    from factory_helpers import factory
    e = factory.evidence
    n = "540-fenced-prompts-arent-a-scaffold"
    t = subprocess.run(["git","show",f"8dade6a3^:.sdlc/work/{n}/build/round-1.behaviour.evidence.md"],capture_output=True,encoding="utf-8",check=True).stdout
    own = f"<path-to-clone>/.claude/worktrees/{n}"
    calls = e.read_evidence_record(t)
    home = {id(c) for c in e._home_calls([c for c in calls if not e._refused(c)], own)}
    prev = None
    for c in calls:
        if "pytest -q" in c["command"][:60]:
            print(c["run"], c["exit"], id(c) in home, "| after exit", prev["exit"], prev["command"][:70])
        prev = c
    EOF
    uv run --group dev python /tmp/replay544.py
Exit: 0
Output:
    1 0 True | after exit 1 cd <tmp>/tmp.mkgbK9w8Hn/host && perl -ni -e 'print unless /^```/' .sdl
    2 0 True | after exit 1 cd <tmp>/tmp.DZIf5ewRDe/host && perl -ni -e 'print unless /^```/' .sdl
    3 0 True | after exit 1 cd <tmp>/tmp.oeIegz9wyM/host && perl -ni -e 'print unless /^```/' .sdl

### Call 16

Command:
    git grep -n -i "failed call's move\|move inside the checkout" -- plugins/factory docs README.md AGENTS.md scripts
Exit: 0
Output:
    plugins/factory/README.md:728:  after a trip elsewhere, a failed call's move inside the checkout or into a scratch
    plugins/factory/scripts/evidence.py:60:A move inside the checkout (337, D1). A call that exited non-zero, made at home, whose every move
    plugins/factory/scripts/evidence.py:71:A move into a scratch directory (544). A failed call's move plainly under the system temp folder,
    plugins/factory/scripts/evidence.py:767:    inside the checkout (`_inside()`, 337 D1: the committed records show a failed call's move

### Call 17

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 70%]
    ........................................................................ [ 93%]
    ....................                                                     [100%]
    308 passed in 56.20s

### Call 18

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 19

Command:
    rm -f /tmp/replay544.py; git status --short; git diff --stat; git diff plugins/factory/scripts/evidence.py | tail -12
Exit: 0
Output:
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/544-failed-scratch-move-stays-home/
     plugins/factory/README.md           |  4 ++--
     plugins/factory/scripts/evidence.py | 41 ++++++++++++++++++++++++++++++-------
     tests/test_evidence_record.py       | 41 +++++++++++++++++++++++++++++++++++++
     tests/test_modules.py               |  8 +++++---
     4 files changed, 82 insertions(+), 12 deletions(-)
         started, home, run, at_home = [], [], None, True
         for call in calls:
             if call["run"] != run:
    @@ -761,7 +788,7 @@ def _home_walk(calls: list[dict], own: str) -> tuple[list[dict], list[dict]]:
             elif (
                 at_home
                 and failed
    -            and all(h or _inside(a, own) for h, a in zip(moves, args, strict=True))
    +            and all(h or _inside(a, own) or _scratch(a) for h, a in zip(moves, args, strict=True))
             ):
                 pass
             elif moves:

### Call 20

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k scratch 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 21

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k scratch 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 22

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 70%]
    ........................................................................ [ 93%]
    ....................                                                     [100%]
    308 passed in 55.00s

### Call 23

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    455 files already formatted

