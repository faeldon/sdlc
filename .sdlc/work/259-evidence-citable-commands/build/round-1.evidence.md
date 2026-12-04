# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 82d1bc5e-3490-4ff8-8fc3-ddb697fcecd3
Task: build

### Call 1

Command:
    ls .sdlc/work/259-evidence-citable-commands && cat .sdlc/work/259-evidence-citable-commands/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - In `evidence_problems()`, change the chained-part refusal's wording to name the `&&` way. Its
      logic is unchanged.
    - Tests: one reading both briefs (beside the factory's existing agent-brief tests), and one in
      `tests/test_evidence_record.py` asserting the refusal's words.

    ## Constraints

    - Evidence is judged only against the session's own record (244); this change edits no rule of
      what passes.
    - 255's edits to the same briefs and function land first (`depends_on: [255]`).

    ## Open questions

    - Should the behaviour reviewer's brief get the same line? It cited a `cat` of the gate record it
      never ran on 253, 254, 255 and 256 (read with Read instead). That's not filed yet; it could be
      taken in here as a third brief, or filed as its own bug.
    ?? .sdlc/work/259-evidence-citable-commands/
    ef41fe4 Close 255-expected-exit-evidence
    511f882 The evidence check accepts an absence check's expected exit
    b34d2ff File 2026-12-04-34

### Call 2

Command:
    ls plugins/factory/agents; grep -n -i "evidence\|&&\|;" plugins/factory/agents/resolver.md | head -40; grep -n "doesn't tell for it\|_part_exit" plugins/factory/scripts/*.py scripts/*.py; grep -rn "doesn't tell for it\|run it on its own" tests | head
Exit: 0
Output:
    reviewer-code.md
    reviewer-docs.md
    reviewer-security.md
    reviewer-test.md
    reviewer-ui.md
    reviewer-ux.md
    spec-writer.md
    11:names. Each change in the train was built, reviewed and approved on its own; stacking one on the
    16:and continues the rebase; the supervisor checks `HEAD` after your run, and a commit stops it.
    44:  whole suite at the train's tip; for a full run, the `check` command your prompt names, which
    53:For each file: what you took from each side and why; where both sides changed the same code, how
    54:you combined them; and anything you couldn't keep, with which spec it leaves short. Then anything
    57:**End it with `## Evidence`:** every command a claim above rests on, each on a `$ ` line, written
    63:## Evidence
    plugins/factory/scripts/factory.py:2146:def _part_exit(parts: list[tuple[str, str]], i: int, exit: int) -> int | None:
    plugins/factory/scripts/factory.py:2168:    call tells it (`_part_exit()`), None when it doesn't or the call has none; None when no call
    plugins/factory/scripts/factory.py:2177:                known = None if call["exit"] is None else _part_exit(parts, i, call["exit"])
    plugins/factory/scripts/factory.py:2223:    resolver only where that call's exit tells the part's (`_part_exit()`). A citation led by `! `
    plugins/factory/scripts/factory.py:2256:                                "exit doesn't tell for it: run it on its own")  # fmt: skip
    tests/test_evidence_record.py:688:        "exit doesn't tell for it: run it on its own"

### Call 3

Command:
    sed -n 2140,2270p plugins/factory/scripts/factory.py; sed -n 650,700p tests/test_evidence_record.py; sed -n 50,75p plugins/factory/agents/resolver.md; grep -n "Evidence" -A14 plugins/factory/agents/builder.md | head -40
Exit: 0
Output:
    213-copied output. The script reads each command's exit and output from your session itself, and
    214-keeps its output's tail beside your report, so run a cited command unpiped: a pipe's exit is its
    215-last stage's.
    216-
    217-```
    218:## Evidence
    219-
    220-$ uv run pytest -q tests/test_drafts.py
    221-$ uv run ruff check src/drafts.py
    222-```
    223-
    224-Claim no result this section doesn't cite: "the suite passes" with no `$` line for it is a claim,
    225-not a result. The script checks each cited command against your session's last run of it, and
    226-stops the run on one you never ran, one whose last run has no exit (run in the background, or
    227-refused) and one whose last run failed; so cite what your claims rest on, and say a failure you
    228-meant to see (a test red before its fix) in the report above. A check whose success is a non-zero
    229-exit, as a check that something is gone, you run and cite negated,
    230-`! git grep -n "<old name>" -- docs`: it passes when nothing matches and fails while a match
    231-remains. A command a hook refused never ran, so it is no `$ ` line: say so in the report above,
    232-with the hook's message. A report without this section stops the run too.

### Call 4

Command:
    grep -rn "resolver.md\|agents/builder.md\|\"builder.md\"" tests | head -20; grep -rln "doesn't tell" . --include=*.md --include=*.py | grep -v work/
Exit: 0
Output:
    tests/test_evidence_record.py:609:    for name in ("builder.md", "resolver.md", "reviewer-behaviour.md"):
    tests/test_factory_depth.py:429:    assert owing == ["builder.md", "resolver.md", "reviewer-behaviour.md"], owing
    tests/test_autopilot.py:2420:    assert "sdlc/scripts/sdlc.py" in code and "factory/agents/builder.md" in code, sorted(code)
    tests/test_skills.py:1618:    builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_skills.py:1661:    builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_skills.py:1697:    resolver = (FACTORY / "agents" / "resolver.md").read_text(encoding="utf-8")
    tests/test_skills.py:1710:    builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_skills.py:1935:    builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_skills.py:2101:    builder = " ".join((FACTORY / "agents" / "builder.md").read_text(encoding="utf-8").split())
    tests/test_land.py:2010:             "agents/builder.md", "a.md", "b.md", "skills/ship/SKILL.md"]  # fmt: skip
    tests/test_defaults.py:295:    builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
    (eval):1: no matches found: --include=*.md

### Call 5

Command:
    sed -n 595,630p tests/test_evidence_record.py; grep -rn "doesn't tell" --include="*.md" --include="*.py" . | grep -v "\.sdlc/work"; grep -n "Evidence" -B2 -A12 plugins/factory/agents/reviewer-behaviour.md | head -40
Exit: 0
Output:
        `|`, `;`, `&&`, `||` or newline, each with the separator before it; a quoted or escaped
        separator, or a call the script can't split safely, is no split."""
    plugins/factory/scripts/factory.py:2256:                                "exit doesn't tell for it: run it on its own")  # fmt: skip
    tests/test_evidence_record.py:688:        "exit doesn't tell for it: run it on its own"
    tests/test_evidence_record.py:696:    assert "doesn't tell" in _parted(tmp_path, "ruff check a.py", [red_chain])[0]
    tests/test_evidence_record.py:701:    assert "doesn't tell" in _parted(tmp_path, "cd wt", [after])[0], "only the last speaks"
    tests/test_evidence_record.py:704:    assert "doesn't tell" in _parted(tmp_path, "make", [tail])[0]
    tests/test_evidence_record.py:706:    assert "doesn't tell" in _parted(tmp_path, "./check.sh", [mixed])[0]
    tests/test_evidence_record.py:773:    assert "doesn't tell" in _parted(tmp_path, cited, [piped])[0]
    tests/test_evidence_record.py:776:    assert "doesn't tell" in _parted(tmp_path, cited, [{**negated, "exit": 1}])[0]
    93-
    94-Then `## Notes`: each check in `checks.md` and what you expect of it, and anything you couldn't
    95:run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`,
    96-written exactly as you ran it, with no `exit:` line and no copied output: the script reads each
    97-one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    98-its last stage's). A cited command that failed is your evidence for a CHANGE, never a stop; one
    99-you never ran, or whose last run has no exit, is. A command a hook refused never ran, so it is no
    100-`$ ` line: list it under `## Notes`, as one you couldn't run, with the hook's message. A result
    101-without its `$` line is a claim, and the skill's script stops the run on a reply without this
    102-section.

### Call 6

Command:
    cat > .sdlc/work/259-evidence-citable-commands/plan.md <<'EOF'
    # 259 — Plan

    > Written after reading `evidence_problems()`, `_part_exit()`, the two briefs' `## Evidence`
    > paragraphs and `tests/test_evidence_record.py`'s R12 and 249 tests.

    ## Files to change

    - `plugins/factory/agents/builder.md`, `plugins/factory/agents/resolver.md`: one sentence in the
      `## Evidence` paragraph, after "a pipe's exit is its last stage's": run each command you'll
      cite as its own call, or join them with `&&`, never `;`, and cite it exactly as it ran.
    - `plugins/factory/scripts/factory.py`, `evidence_problems()`: the chained-part refusal ends
      "run it on its own, or join it with `&&`". No logic changes; `_part_exit()` already passes a
      part of an `&&` run that exited 0.
    - `tests/test_evidence_record.py`: the R12 brief test asserts the new sentence for the builder
      and the resolver; the 249 test's exact refusal text gains the `&&` way.

    ## Work order

    One slice: tests first (red on the missing sentence and the old wording), then the three edits.

    ## Tests

    - `test_the_evidence_prompts_ask_for_citations`: both briefs say `&&`, never `;` (Outcome 1).
    - `test_a_cited_part_has_no_better_exit_than_the_call_s`: the refusal's full text names
      "or join it with `&&`" (Outcome 2).

    ## Rollback

    Nothing outside git: a revert undoes it.
    EOF
    python3 - <<'EOF'
    import re
    p='tests/test_evidence_record.py'
    s=open(p).read()
    s=s.replace('''            assert '`! git grep -n "<old name>" -- docs`' in text, name
    ''','''            assert '`! git grep -n "<old name>" -- docs`' in text, name
                for said in ("as its own call", "join them with `&&`, never `;`"):  # 259
                    assert said in text, (name, said)
    ''',1)
    s=s.replace('''        "exit doesn't tell for it: run it on its own"
        ], found''','''        "exit doesn't tell for it: run it on its own, or join it with `&&`"
        ], found''',1)
    open(p,'w').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     tests/test_evidence_record.py | 4 +++-
     1 file changed, 3 insertions(+), 1 deletion(-)

### Call 7

Command:
    python3 - <<'EOF'
    p='tests/test_evidence_record.py'
    s=open(p).read()
    s=s.replace('''    to run a cited command unpiped; none asks for an echoed exit."""''','''    to run a cited command unpiped; none asks for an echoed exit. The builder and the resolver
        run each cited command as its own call, or join them with `&&`, never `;` (259)."""''',1)
    s=s.replace('''    pytest behind `| tail` is refused, never passed."""''','''    pytest behind `| tail` is refused, never passed, and the refusal names the `&&` way (259)."""''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s
Exit: 1
Output:
            any command in an `&&` run after the last `;` or `||` when the call exited 0. A failing
            pytest behind `| tail` is refused, never passed, and the refusal names the `&&` way (259)."""
            hidden = "uv run pytest -q t.py"
            piped = _call(f"{hidden} 2>&1 | tail -4", 0, "1 failed")
            found = _parted(tmp_path, hidden, [piped])
    >       assert found == [
                f"build/round-1.md: `{hidden}`: it ran only as part of `{hidden} 2>&1 | tail -4`, whose "
                "exit doesn't tell for it: run it on its own, or join it with `&&`"
            ], found
    E       AssertionError: ["build/round-1.md: `uv run pytest -q t.py`: it ran only as part of `uv run pytest -q t.py 2>&1 | tail -4`, whose exit doesn't tell for it: run it on its own"]
    E       assert ['build/round...t on its own'] == ['build/round...it with `&&`']
    E
    E         At index 0 diff: "build/round-1.md: `uv run pytest -q t.py`: it ran only as part of `uv run pytest -q t.py 2>&1 | tail -4`, whose exit doesn't tell for it: run it on its own" != "build/round-1.md: `uv run pytest -q t.py`: it ran o
    E         Use -v to get more diff

    tests/test_evidence_record.py:689: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
    FAILED tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s
    2 failed in 0.55s

### Call 8

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''                problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
                                    "exit doesn't tell for it: run it on its own")  # fmt: skip'''
    new='''                problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
                                    "exit doesn't tell for it: run it on its own, or join it with "
                                    "`&&`")  # fmt: skip'''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    p='plugins/factory/agents/builder.md'
    s=open(p).read()
    old='''keeps its output's tail beside your report, so run a cited command unpiped: a pipe's exit is its
    last stage's.
    '''
    new='''keeps its output's tail beside your report, so run a cited command unpiped: a pipe's exit is its
    last stage's. Run each command you'll cite as its own call, or join them with `&&`, never `;`
    (a `;` chain's exit is its last command's alone), and cite each exactly as it ran.
    '''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    p='plugins/factory/agents/resolver.md'
    s=open(p).read()
    old='''exit and output from your session itself, so run a cited command unpiped: a pipe's exit is its
    last stage's.
    '''
    new='''exit and output from your session itself, so run a cited command unpiped: a pipe's exit is its
    last stage's. Run each command you'll cite as its own call, or join them with `&&`, never `;`
    (a `;` chain's exit is its last command's alone), and cite each exactly as it ran.
    '''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.38s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 79%]
    ...................                                                      [100%]
    91 passed in 13.43s

### Call 10

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 11

Command:
    uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_defaults.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 34%]
    ........................................................................ [ 45%]
    ........................................................................ [ 56%]
    ........................................................................ [ 68%]
    ........................................................................ [ 79%]
    ........................................................................ [ 90%]
    .........................................................                [100%]
    633 passed in 1.16s

### Call 12

Command:
    printf '# Notes\n\n- [ ] The behaviour reviewer cited a `cat` of the gate record it never ran (read with Read instead) on 253–256: its brief could say to cite only a command it ran in a shell, never a file it read with Read. Left out of 259 (D: default); file as its own bug.\n' > .sdlc/work/259-evidence-citable-commands/notes.md && git status --short
Exit: 0
Output:
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/resolver.md
     M plugins/factory/scripts/factory.py
     M tests/test_evidence_record.py
    ?? .sdlc/work/259-evidence-citable-commands/

## Run 2

Session: 82d1bc5e-3490-4ff8-8fc3-ddb697fcecd3
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.40s

