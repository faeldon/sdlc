# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: afded9da-634c-4322-8cf7-932d39a1fdf3
Task: build

### Call 1

Command:
    cd .sdlc/work/540-fenced-prompts-arent-a-scaffold && ls -R . && cat intent.md spec.md plan.md; cat decisions.md; git log --oneline -3; git status --short
Exit: 0
Output:
    - Should an unclosed fence (an opening ``` with no closing one) hide the rest of the file? The
      Approach follows `open_items()`, which treats everything after it as fenced; a stray fence in a
      scaffold is unlikely, since the templates hold none.

    ## Approach

    In `scripts/sdlc.py`, give `is_unfilled()` a count of `PROMPT_RE` lines outside fences, toggled
    by `FENCE_RE` line by line as `open_items()` does, and say so in its docstring. In
    `plugins/factory/scripts/factory.py`, copy the same reading into `_scaffold()`, with its own fence
    pattern beside `PROMPT_RE`, and extend the comment above them. Extend
    `tests/test_factory_agent.py`'s pin to check the fence pattern too, and add the two
    `tests/test_sdlc.py` cases above, plus one for `_scaffold()`. Reword the AGENTS.md sentence in
    place, keeping its line count.
    cat: spec.md: No such file or directory
    cat: plan.md: No such file or directory
    cat: decisions.md: No such file or directory
    5620207e File 2026-12-23-15
    3458f14b File 2026-12-23-14
    3e73b7b4 Update 2026-12-23-9
    ?? ./

### Call 2

Command:
    git grep -nE "startswith\(\"<\"\)|startswith\('<'\)|scaffold|\^<" -- '*.py' | cut -c1-220 | head -150
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold && git grep -nE "PROMPT_RE|UNFILLED_THRESHOLD|FENCE_RE|_scaffold\(|is_unfilled|unfilled scaffold|starting with .<" -- . ':!.sdlc/work' | cut -c1-230; cat templates/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold && grep -n -A28 "^def is_unfilled\|^def open_items\|^FENCE_RE\|^PROMPT_RE\|^UNFILLED" scripts/sdlc.py; grep -n -B8 -A22 "PROMPT_RE\|def _scaffold" plugins/factory/scripts/factory.py; grep -n -B12 -A12 "PROMPT_RE\|_scaffold" tests/test_factory_agent.py
Exit: 0
Output:
    1413-
    1414-@pytest.mark.portable
    1415:def test_the_scaffold_rule_is_sdlc_s_own() -> None:
    1416-    """`write-spec` never writes over a person's text: its copy of `is_unfilled()`'s rule."""
    1417:    assert factory.PROMPT_RE.pattern == sdlc.PROMPT_RE.pattern
    1418-    assert factory.UNFILLED_THRESHOLD == sdlc.UNFILLED_THRESHOLD
    1419-    for text in (SCAFFOLD, "<one>\n", "plain\n", "<a>\n<b>\n<c>\n"):
    1420:        assert factory._scaffold(text) == (len(sdlc.PROMPT_RE.findall(text)) >= 2), text
    1421-
    1422-
    1423-def test_a_revision_reaches_the_same_spec_writer_through_the_ledger(tmp_path, capsys, claude):
    1424-    """A person's words never go in a command line: a revision is a ticked `R<n>` line in
    1425-    `decisions.md`, read by `agent`, and the spec-writer that drafted is resumed with them; a
    1426-    recheck resumes it with fixed text. Neither is a decision the loop waits on."""
    1427-    root = _change(tmp_path, tier=2, stage="plan")
    1428-    folder = root / ".sdlc" / "work" / NAME
    1429-    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, "R1")
    1430-    assert code == 1 and "R1" in out["refusals"][0], "no spec-writer yet, and no R1 line"
    1431-    _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    1432-    session = (folder / "runs" / "spec-writer.sessions").read_text().split()

### Call 5

Command:
    sed -n 1948,2010p scripts/sdlc.py; echo ------; sed -n 2095,2215p scripts/sdlc.py; echo; sed -n 2725,2775p scripts/sdlc.py; ls templates defaults; cat templates/checks.md; grep -n "FENCE_RE" tests/test_factory*.py; sed -n 11570,11582p plugins/factory/scripts/factory.py
Exit: 0
Output:
    ## <What the check proves, as its name>

    <Why only a revert could fail it, in a sentence.>

    ```sh
    <the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    ```
    # code no change touches. Both read what `sdlc.py` writes (the register's `[bug]` entries, the
    # `Close` commits' `Sdlc-Fixes` and `Sdlc-Base` lines) with copies of its parsing, pinned to it by
    # tests, since this plugin's cached copy has no `sdlc.py`. Neither writes the register: a review's
    # bugs reach it only through `/sdlc:bug`.

    INBOX = Path(".sdlc") / "work" / "inbox.md"
    BUG_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[bug\]\s*(.+)$")
    NIT_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[nit\]")
    FIELD_RE = re.compile(r"^(Severity|Paths|Introduced by):\s*(.+)$")
    FENCE_RE = re.compile(r"^\s*(```|~~~)")
    TRAILER_RE = re.compile(r"^Sdlc-(Fixes|Base):\s*(.*)$")
    CLOSE_PREFIX = "Close "
    # The two kinds of run that write under `run_records.REPORTS`, uncommitted: the eval and the

### Call 6

Command:
    cat > /tmp/count540.py <<'E'
    import re,sys,glob
    P=re.compile(r"^<[^>]",re.M);F=re.compile(r"^\s*(```|~~~)")
    for f in glob.glob("templates/*.md")+glob.glob("defaults/*.md"):
        t=open(f).read();n=0;x=False
        for l in t.splitlines():
            if F.match(l): x=not x
            elif not x and P.match(l): n+=1
        print(f,len(P.findall(t)),n)
    E
    python3 /tmp/count540.py; sed -n 95,108p AGENTS.md; sed -n 160,200p tests/test_sdlc.py; sed -n 110,150p tests/test_acceptance.py; grep -rn "is still the template\|still the template" scripts plugins/factory/scripts docs skills plugins/factory/*.md | cut -c1-200; git grep -nE '(lines|line) (that )?(start|open)(s|ing)? (with|a) `<' -- docs README.md plugins skills | cut -c1-200
Exit: 0
Output:
        )
        _write(repo, text)
        found = _read(repo)
        assert found["problems"] == []
        assert found["checks"] == [
            {"name": "The flag reads", "command": "grep -q flag README.md"},
            {"name": "The page shows it", "command": "test -f README.md"},
        ], "a non-sh fence is prose, not a second command"
    scripts/sdlc.py:1799:            gaps.append(_gap("spec.md", "spec", "spec.md is still the template"))
    scripts/sdlc.py:1812:            gaps.append(_gap("plan.md", "plan", "plan.md is still the template"))
    scripts/sdlc.py:1974:        out["problems"].append(f"{CHECKS} is still the template: fill it or delete it")
    scripts/sdlc.py:2114:        out["problems"].append(f"{FINDINGS} is still the template: fill it or delete it")
    scripts/sdlc.py:2752:                        "detail": f"{name} is still the template at stage: {stage}",
    scripts/sdlc.py:2763:                    "detail": f"intent.md is still the template at stage: {stage}",
    scripts/sdlc.py:2770:                if g["detail"] in (f"no {g['file']}", f"{g['file']} is still the template"):
    scripts/sdlc.py:12911:            item(f"docs.{key}", "warn", f"{rel} is still the template: fill in its `<` prompts")
    scripts/sdlc.py:12967:        item("docs.health", "warn", f"{rel} is still the template: fill in its `<` prompts")
    plugins/factory/scripts/factory.py:7100:# a file with this many lines opening a `<…>` prompt is still the template it was scaffolded from.
    plugins/factory/scripts/factory.py:7100:# a file with this many lines opening a `<…>` prompt is still the template it was scaffolded from.
    skills/setup/drafts.md:152:  Fill in every line that starts with `<`. Those are where this repo differs: the failure it most

### Call 7

Command:
    grep -n "^ARTIFACTS\|ARTIFACTS =\|\"artifacts\"\]\|\"artifacts\":" scripts/*.py | head -20; grep -n -A8 "^ARTIFACTS\|^TIER_ARTIFACTS" scripts/*.py; sed -n 200,208p scripts/sdlc.py; sed -n 498,510p scripts/board.py; grep -n "^SCAFFOLD" -A8 tests/test_factory_agent.py; git grep -n "FENCE_RE.pattern" tests; git grep -nE "unfilled|scaffold" -- docs README.md plugins/factory/README.md skills guide | cut -c1-200 | head -40; echo $SDLC_CPUS; sed -n 525,545p plugins/factory/scripts/holding.py
Exit: 0
Output:
    def _tracked(root: Path, base: str) -> list[str]:
        return factory._git_z(root, "ls-tree", "-r", "-z", "--name-only", base) or []


    def change_texts(folder: Path) -> list[str]:
        """What a change says it touches: its `intent.md`, and its `spec.md`, or the spec-writer's
        draft while `spec.md` is the scaffold."""
        texts = [(folder / "intent.md").read_text(encoding="utf-8")]
        spec = folder / "spec.md"
        text = spec.read_text(encoding="utf-8") if spec.is_file() else ""
        if (not text or factory._scaffold(text)) and (
            folder / factory.run_records.SPEC_DRAFT
        ).is_file():
            text = (folder / factory.run_records.SPEC_DRAFT).read_text(encoding="utf-8")
        return [*texts, text] if text else texts


    def waits_on(
        root: Path, base: str, deps: list[str], me: str | None, texts: list[str]
    ) -> tuple[list[dict], list[str]]:

### Call 8

Command:
    sed -n 742,770p docs/REFERENCE.md; sed -n 108,120p skills/status/SKILL.md; date -u +%Y-%m-%d
    cat > .sdlc/work/540-fenced-prompts-arent-a-scaffold/plan.md <<'E'
    ---
    id: 540
    slug: fenced-prompts-arent-a-scaffold
    kind: plan
    created: 2026-12-23
    updated: 2026-12-23
    ---

    # 540 — A written spec whose fenced example holds `<…>` lines reads as written · plan

    > A Tier 1 change, planned because its Approach touches more than a couple of files.

    ## Files to change

    - `scripts/sdlc.py`: `is_unfilled()` counts `PROMPT_RE` lines outside fences, toggled by the
      existing `FENCE_RE` as `open_items()` does. `checks.md` is the exception: all its lines count.
    - `plugins/factory/scripts/factory.py`: `_scaffold()` reads fences the same way, with the
      module's existing `FENCE_RE`, and the comment above it says so.
    - `tests/test_sdlc.py`: fenced prompts, prompts on both sides, and `checks.md`.
    - `tests/test_factory_agent.py`: the pin covers `FENCE_RE` and fenced texts.
    - `AGENTS.md`: the scaffold sentence, reworded with no added line.
    - `docs/REFERENCE.md`: *Templates* states the same rule for hosts.

    Two departures from the intent's Approach:

    - `templates/checks.md` holds two prompts, one of them inside its `sh` fence. Counting only
      outside fences would read the untouched template as written, against the intent's constraint and
      `tests/test_acceptance.py`. There the fence is the check itself, not an example, so
      `is_unfilled()` keeps counting it, for `acceptance()`, `status` and the board alike.
    - `factory.py` already has a `FENCE_RE`, the same pattern, so `_scaffold()` uses it rather than
      a second one beside `PROMPT_RE`.

    ## Work order

    1. `is_unfilled()`: its tests red, then the code, then the existing template tests.
    2. `_scaffold()`: the pin extended and red, then the code.
    3. `AGENTS.md` and `docs/REFERENCE.md`.

    ## Tests

    - A fenced example reads as written, and two prompts outside a fence still read as a scaffold:
      `tests/test_sdlc.py`.
    - Every template and default still reads as it did: `tests/test_defaults.py`,
      `tests/test_acceptance.py`, `tests/test_retro.py`, unchanged; `checks.md` by name in
      `tests/test_sdlc.py`.
    - The factory's copy agrees with `sdlc.py`'s: `tests/test_factory_agent.py`.

    ## Rollback

    `git revert` covers it all: no data is written and nothing is published.
    E
    python3 - <<'E'
    p='tests/test_sdlc.py'; s=open(p,encoding='utf-8').read()
    a='''    p.write_text("# 001 — x\\n\\nThe payload arrives as <record> elements, which we flatten.\\n")
        assert not sdlc.is_unfilled(p)
    '''
    assert s.count(a)==1
    s=s.replace(a,a+'''

    def test_is_unfilled_skips_a_fenced_example(tmp_path: Path) -> None:
        """A written spec that shows a layout with placeholder lines is written: ship refused one."""
        p = tmp_path / "spec.md"
        p.write_text(
            "# 001 — x · spec\\n\\nThe report's layout:\\n\\n```markdown\\n<what the review says>\\n"
            "<each finding>\\n```\\n\\n1. R1. It works.\\n",
            encoding="utf-8",
        )
        assert not sdlc.is_unfilled(p)


    def test_is_unfilled_counts_the_prompts_around_a_fence(tmp_path: Path) -> None:
        p = tmp_path / "spec.md"
        p.write_text(
            "# 001 — x · spec\\n\\n<what it is>\\n\\n```\\n<an example>\\n```\\n\\n<the requirements>\\n",
            encoding="utf-8",
        )
        assert sdlc.is_unfilled(p)


    def test_is_unfilled_reads_the_checks_template_s_fenced_prompt(tmp_path: Path) -> None:
        """In `checks.md` the fence holds the check itself, so its prompt there counts."""
        p = tmp_path / "checks.md"
        p.write_text((REPO / "templates" / "checks.md").read_text(encoding="utf-8"), encoding="utf-8")
        assert sdlc.is_unfilled(p)
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    p='tests/test_factory_agent.py'; s=open(p,encoding='utf-8').read()
    a='''    for text in (SCAFFOLD, "<one>\\n", "plain\\n", "<a>\\n<b>\\n<c>\\n"):
            assert factory._scaffold(text) == (len(sdlc.PROMPT_RE.findall(text)) >= 2), text
    '''
    assert s.count(a)==1
    s=s.replace(a,'''    assert factory.FENCE_RE.pattern == sdlc.FENCE_RE.pattern
        fenced = "```\\n<a>\\n<b>\\n```\\n"
        spec = tmp_path / "spec.md"
        for text, scaffold in (
            (SCAFFOLD, True), ("<one>\\n", False), ("plain\\n", False), ("<a>\\n<b>\\n<c>\\n", True),
            (fenced, False), (f"<c>\\n{fenced}", False), (f"<c>\\n{fenced}<d>\\n", True),
        ):  # fmt: skip
            spec.write_text(text, encoding="utf-8", newline="\\n")
            assert factory._scaffold(text) == sdlc.is_unfilled(spec) == scaffold, text
    ''').replace("def test_the_scaffold_rule_is_sdlc_s_own() -> None:","def test_the_scaffold_rule_is_sdlc_s_own(tmp_path: Path) -> None:")
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    uv run --group dev pytest -q tests/test_sdlc.py tests/test_factory_agent.py -k "is_unfilled or scaffold_rule" 2>&1 | grep -E "^E  |passed|failed|^FAILED"
Exit: 0
Output:
    its own check would teach you to ignore the check), so `status` is the only place they surface —
    don't re-derive them by grepping for template placeholders, which invites a second threshold that
    disagrees with the tool's.

    The open-questions count keys on this repo's convention for closing one: strike the bullet and say
    2026-12-23
    E       AssertionError: assert not True
    E        +  where True = <function is_unfilled at 0x10aee8f60>(PosixPath('<tmp>/pytest-of-<user>/pytest-4963/test_is_unfilled_skips_a_fence0/spec.md'))
    E        +    where <function is_unfilled at 0x10aee8f60> = sdlc.is_unfilled
    E           AssertionError: ```
    E             <a>
    E             <b>
    E             ```
    E
    E           assert True == False
    E            +  where True = <function is_unfilled at 0x10a14cb40>(PosixPath('<tmp>/pytest-of-<user>/pytest-4963/test_the_scaffold_rule_is_sdlc0/spec.md'))
    E            +    where <function is_unfilled at 0x10a14cb40> = sdlc.is_unfilled
    FAILED tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example - Assertio...
    FAILED tests/test_factory_agent.py::test_the_scaffold_rule_is_sdlc_s_own - As...
    2 failed, 5 passed, 528 deselected in 1.68s

### Call 9

Command:
    python3 - <<'E'
    def sub(p,*prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(p,a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    sub('scripts/sdlc.py',('''    """True if this artifact is still mostly the scaffold it was created from."""
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            return False
        return len(PROMPT_RE.findall(text)) >= UNFILLED_THRESHOLD
    ''','''    """True if this artifact is still mostly the scaffold it was created from. A prompt line inside
        a fenced code block is an example, not a prompt, so fences are skipped, as `open_items()` skips
        them; but not in `checks.md`, whose fence is the check itself and holds a prompt until it's
        written."""
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            return False
        prompts, fenced = 0, False
        for line in text.splitlines():
            if FENCE_RE.match(line):
                fenced = not fenced
            elif PROMPT_RE.match(line) and (not fenced or path.name == CHECKS):
                prompts += 1
        return prompts >= UNFILLED_THRESHOLD
    '''))
    sub('AGENTS.md',("more lines starting with `<` is an unfilled scaffold.","more lines starting with `<` outside a code fence is an unfilled scaffold."))
    sub('docs/REFERENCE.md',('''start with `<`: two or more left in a file is how `sdlc.py status` tells a scaffold nobody has
    written from a real artifact.
    ''','''start with `<`: two or more left in a file, outside any code fence, is how `sdlc.py status` tells a
    scaffold nobody has written from a real artifact. In `checks.md` a prompt inside the fence counts
    too, since the fence is the check itself.
    '''))
    E
    uv run --group dev pytest -q tests/test_sdlc.py tests/test_factory_agent.py -k "is_unfilled or scaffold_rule" 2>&1 | grep -E "^E  |passed|failed|^FAILED"
Exit: 0
Output:
    E           AssertionError: ```
    E             <a>
    E             <b>
    E             ```
    E
    E           assert True == False
    E            +  where True = <function _scaffold at 0x1076e5640>('```\n<a>\n<b>\n```\n')
    E            +    where <function _scaffold at 0x1076e5640> = factory._scaffold
    E            +  and   False = <function is_unfilled at 0x107d054e0>(PosixPath('<tmp>/pytest-of-<user>/pytest-4965/test_the_scaffold_rule_is_sdlc0/spec.md'))
    E            +    where <function is_unfilled at 0x107d054e0> = sdlc.is_unfilled
    FAILED tests/test_factory_agent.py::test_the_scaffold_rule_is_sdlc_s_own - As...
    1 failed, 6 passed, 528 deselected in 3.32s

### Call 10

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/factory.py'
    s=open(p,encoding='utf-8').read()
    for a,b in [('''# a file with this many lines opening a `<…>` prompt is still the template it was scaffolded from.
    ''','''# a file with this many lines opening a `<…>` prompt outside a fence (`FENCE_RE`) is still the
    # template it was scaffolded from. Its exception for `checks.md` isn't copied: only a spec is read.
    '''),('''    return len(PROMPT_RE.findall(text)) >= UNFILLED_THRESHOLD
    ''','''    prompts, fenced = 0, False
        for line in text.splitlines():
            if FENCE_RE.match(line):
                fenced = not fenced
            elif PROMPT_RE.match(line) and not fenced:
                prompts += 1
        return prompts >= UNFILLED_THRESHOLD
    ''')]:
        assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    sed -n 2322,2336p plugins/factory/scripts/factory.py; sed -n 410,418p plugins/factory/scripts/run_state.py
    uv run --group dev pytest -q tests/test_sdlc.py tests/test_factory_agent.py -k "is_unfilled or scaffold_rule" 2>&1 | tail -3
Exit: 0
Output:
        """The spec.md an upgraded run's `upgrade` wrote, for the build gate's preview: its
        Requirements, or, while it is still the scaffold, that the spec-writer's draft holds them."""
        path = folder / "spec.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        if _scaffold(text):
            return (
                f"{path.relative_to(root).as_posix()} is still the scaffold upgrade wrote: the "
                "spec-writer's draft holds the requirements"
            )
        elif tier == 1 and not decision and (upgrade or factory.upgrade_answer(ledger)):
            # A record with the tier still 1 is an upgrade cut short: the same one, finished.
            out["next"] = "upgrade"
            out["upgrading"] = upgrade["decision"] if upgrade else factory.upgrade_answer(ledger)["id"]
        elif upgrade and upgrade["round"] > built and stage != "build" and not decision:
            out["next"], out["round"] = "spec", upgrade["round"]
            spec = folder / "spec.md"
            out["written"] = spec.is_file() and not factory._scaffold(spec.read_text(encoding="utf-8"))
        elif decision and stage == "build" and not prechecked(root, folder):
    .......                                                                  [100%]
    7 passed, 528 deselected in 0.28s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_sdlc.py tests/test_factory_agent.py tests/test_acceptance.py -k "is_unfilled or scaffold_rule or template_itself" 2>&1 | grep -E "^E   +(Ass|ass)|passed|failed|^FAILED"
Exit: 0
Output:
    E       AssertionError: assert False
    E           AssertionError: ```
    E           assert True == False
    E       assert [{'name': '<W...'t fail it>"}] == []
    FAILED tests/test_sdlc.py::test_is_unfilled_reads_the_checks_template_s_fenced_prompt
    FAILED tests/test_factory_agent.py::test_the_scaffold_rule_is_sdlc_s_own - As...
    FAILED tests/test_acceptance.py::test_the_template_itself_is_unfilled - asser...
    3 failed, 5 passed, 577 deselected in 2.37s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k "is_unfilled" 2>&1 | grep -E "^E   +(Ass|ass)|passed|failed|^FAILED"
Exit: 0
Output:
    E       AssertionError: assert False
    E       AssertionError: assert not True
    E       AssertionError: assert False
    FAILED tests/test_sdlc.py::test_is_unfilled_detects_an_untouched_template - A...
    FAILED tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example - Assertio...
    FAILED tests/test_sdlc.py::test_is_unfilled_counts_the_prompts_around_a_fence
    3 failed, 3 passed, 353 deselected in 0.37s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_sdlc.py tests/test_factory_agent.py tests/test_acceptance.py tests/test_defaults.py tests/test_retro.py tests/test_output_checks.py
Exit: 0
Output:
    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 24%]
    ........................................................................ [ 30%]
    ........................................................................ [ 36%]
    ........................................................................ [ 43%]
    ........................................................................ [ 49%]
    ........................................................................ [ 55%]
    ........................................................................ [ 61%]
    ........................................................................ [ 67%]
    ........................................................................ [ 73%]
    ........................................................................ [ 80%]
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 98%]
    ................                                                         [100%]
    1168 passed in 326.75s (0:05:26)

### Call 14

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git grep -nE "with .<.|more left in a file" -- docs README.md AGENTS.md
Exit: 75
Output:
    540-fenced-prompts-arent-a-scaffold: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 15

Command:
    git status --short; git diff --stat; git diff AGENTS.md docs scripts plugins; uv run --quiet --script scripts/sdlc.py drift | head -20; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l; awk 'length>100' AGENTS.md docs/REFERENCE.md | head -3; rm /tmp/count540.py
Exit: 75
Output:
    540-fenced-prompts-arent-a-scaffold: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 16

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    540-fenced-prompts-arent-a-scaffold: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 17

Command:
    git status --short; git diff --stat; git diff AGENTS.md docs scripts plugins
Exit: 75
Output:
    540-fenced-prompts-arent-a-scaffold: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 18

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    452 files already formatted

### Call 19

Command:
    git grep -nE "with .<.|more left in a file" -- docs README.md AGENTS.md
Exit: 0
Output:
    AGENTS.md:104:more lines starting with `<` outside a code fence is an unfilled scaffold.
    docs/REFERENCE.md:750:start with `<`: two or more left in a file, outside any code fence, is how `sdlc.py status` tells a
    docs/REFERENCE.md:1063:An issue that opens with `<!-- sdlc:host-bug:` was filed by `/sdlc:bug` in another repo (see

### Call 20

Command:
    git status --short; git diff --stat; git diff AGENTS.md docs scripts plugins; uv run --quiet --script scripts/sdlc.py drift | head -20; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l; rm -f /tmp/count540.py; git rev-parse --short HEAD
Exit: 0
Output:
      "version": {
        "manifest": "2.1.0",
        "plugin": "2.1.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/guide/review.md"
        },
         400
    5620207e

