# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d7ecc5ca-d3c3-44d0-9be5-a9df5e1dd27a
Task: review

### Call 1

Command:
    cd .sdlc/work/649-echoed-defaults-open-no-patch && ls; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) HEAD | tail -20
Exit: 0
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: f161d0f929ceb6eb2b28abed8a6ee0859006e789
    Changed: 5f3291200f767f45cce5d147d41d6124a9fedd06bcbde6176e0fd8ac0a7c9d15
    Build: 28672c7268181a81
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 493.5s, ended 2026-12-28T02:51:56Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    bea70d33 File 2026-12-28-8, 2026-12-28-9, 2026-12-28-10, 2026-12-28-11, 2026-12-28-12, 2026-12-28-13, 2026-12-28-14
    566c0d79 Close 644-gate-fresh-while-code-unchanged
    3f3f6114 A round gate stays fresh while the code it passed is unchanged

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/649-echoed-defaults-open-no-patch && git status --short | head; git diff HEAD --stat | tail; grep -n "def unbuilt_answers" -A80 plugins/factory/scripts/factory.py | head -160; cat .sdlc/work/649-echoed-defaults-open-no-patch/decisions.md
Exit: 0
Output:
    4734-    for path in sorted((folder / "build").glob("round-*.md")):
    4735-        m = re.fullmatch(r"round-(\d+)\.md", path.name)
    4736-        if not m or int(m.group(1)) > rnd:
    4737-            continue
    4738-        r = int(m.group(1))
    4739-        for line in run_records.unfenced_lines(path.read_text(encoding="utf-8")):
    4740-            # Files sort as text (`round-10` before `round-2`): the higher round wins.
    4741-            v = VERSION_LINE_RE.match(line)
    # Decisions

    - [ ] D1 (builder round 1, default): A reviewer default naming a builder line whose answer changed reads unbuilt, even after that changed answer was built. Going ahead with this unless told otherwise.
      - OPTION: unbuilt — follows the Outcome ("names one whose answer changed what was built, reads as today"). Confirming the reviewer's restatement of the old default conflicts with the new answer, so a builder should look.
      - OPTION: built once the builder line is built — follows the Approach's "or one built after its raise"; fewer patch rounds, but it can hide a reviewer line that contradicts the person's answer.
      - WHY: the Outcome and the Approach disagree here, and the Outcome is the safer reading.
      - REASON: spec
    - [ ] D2 (builder round 1, default): A reviewer default naming a builder line that is still open reads `kept`, as today. Going ahead with this unless told otherwise.
      - OPTION: kept — only kept, confirmed or settled builder lines count, as the Outcome lists; `ask` says `decide` while any line is open anyway.
      - OPTION: built — the code already is the open default; but the person's later answer could change it.
      - WHY: the Outcome names only decided or settled builder lines.
      - REASON: spec

### Call 3

Command:
    git diff HEAD -- plugins/factory/scripts/factory.py scripts/run_records.py; uv run --group dev pytest tests/test_factory_decisions.py -q -k "echo or builder or unbuilt" -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    +            lines[m.group(2)] = (m.group(3), m.group(4), by, followed)
    +    named = []
    +    for n in re.findall(r"\bD(\d+)\b", question):
    +        seen, ident = set(), f"D{n}"
    +        while ident in lines and lines[ident][2] and ident not in seen:
    +            seen.add(ident)
    +            ident = lines[ident][2]
    +        if ident in lines and ident != did and lines[ident][0].startswith("builder"):
    +            named.append(lines[ident])
    +    return bool(named) and all(kind == "default" and followed for _, kind, _, followed in named)
    +
    +
     def _built_after_raise(folder: Path, did: str, source: str, kind: str, question: str) -> bool:
         """Whether line `did`, one the builder raised, is built in its own round's report, after the
         line that raised it: a copy of `factory.py`'s `built_after_raise()` (456 R28), pinned."""
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 1.09s

### Call 4

Command:
    git log --all --oneline -1 --grep="Close 594" ; grep -n "LEDGER_RE =" -A3 scripts/run_records.py | head; grep -n "def test.*echo" tests/test_factory_decisions.py
Exit: 0
Output:
    13d6dfd6 Close 594-landing-scans-every-pushed-file
    110:LEDGER_RE = re.compile(
    111-    r"^- \[( |x)\] (D\d+) \(([^,)]+), (blocking|default|look|finding)\): (.+?)\s*$"
    112-)
    113-# The reasons a question can give (442 R2): a gap in the spec, a policy call, the change's scope,
    1442:def test_a_reviewer_default_echoing_a_followed_builder_line_is_built(
    1473:def test_only_an_echo_of_a_followed_builder_default_reads_built(tmp_path) -> None:

### Call 5

Command:
    git show 13d6dfd6^:.sdlc/work/594-landing-scans-every-pushed-file/decisions.md | head -20; mkdir -p /tmp/e2e/594 && git show 13d6dfd6^:.sdlc/work/594-landing-scans-every-pushed-file/decisions.md > /tmp/e2e/594/decisions.md; python3 -I -c "
    import importlib.util as u
    s=u.spec_from_file_location('rr','scripts/run_records.py');m=u.module_from_spec(s);s.loader.exec_module(m)
    import pathlib
    print(m.unbuilt(pathlib.Path('/tmp/e2e/594')))
    print(m.unbuilt(pathlib.Path('/tmp/e2e/594'), None))
    "
Exit: 0
Output:
    # Decisions

    - [x] D1 (builder round 1, default): Outside the change folders, should the landing scan look only for the main checkout's `.sdlc/terms.local` terms, not the leak patterns (the `DEFUSE` shapes)? The Outcome asks for both, and the open quest
      - OPTION: terms only — this closes the bug's gap, because the terms are what a remote runner never sees. The repo's own scan already applies the patterns there. It leaves `tests/test_nothing_local.py` alone; that file plants home paths on
      - OPTION: patterns and terms, as the Outcome says — every landing that edits `tests/test_nothing_local.py` would fail, and a host's own legitimate home-path text in any file a change touches would block its landing. It would need a skip l
      - WHY: the bug is the terms file missing on the runner, and the patterns already run there. Switching back is a one-line change in `pushed_leaks()`.
      - REASON: spec
    - [x] D2 (code round 1, default): (builder's D1, still open) Outside the change folders, scan only for the main checkout's `.sdlc/terms.local` terms, not the `DEFUSE` shapes. I'd keep it. → decided: the assumed default, confirmed
      - OPTION: terms only — this closes the bug. The remote runner is missing the terms file but already runs the shape scan. `tests/test_nothing_local.py` plants home paths on purpose, so scanning shapes would fail any landing that edits it.
      - OPTION: terms and shapes, as the intent's Outcome says — this also catches shapes in code. It needs a skip list or config key, which is new scope.
      - WHY: the intent's open question and its Approach both lean toward shapes, so the person should confirm this narrowing. The code is correct either way.
    - [x] D3 (behaviour round 1, finding): The build scans only the terms in `.sdlc/terms.local` outside the change folders. The intent's Outcome says the same shapes as well (`DEFUSE`). The builder filed this as `decisions.md` D1 (default: spe
    - [x] D4 (approver round 2, look): `plugins/factory/scripts/train.py: pushed_leaks()` — the build departs from the intent's Outcome (terms only, no `DEFUSE` shapes outside change folders), and the plan only partly explains it. The person pi
      - RISK: medium: with terms only, a leak-shaped string such as a home path or change number in code or docs passes the landing gate. The remote gate may not catch it either if its own scan differs.
    []
    []

### Call 6

Command:
    c=$(git log --all --format=%h -1 --grep="Close 588"); mkdir -p /tmp/e2e/588 && git show $c^:.sdlc/work/$(git show $c --stat --format= | head -0; git ls-tree --name-only $c^ .sdlc/work/ | grep 588 | xargs -n1 basename)/decisions.md > /tmp/e2e/588/decisions.md; python3 -I -c "
    import importlib.util as u,pathlib
    s=u.spec_from_file_location('rr','scripts/run_records.py');m=u.module_from_spec(s);s.loader.exec_module(m)
    print(m.unbuilt(pathlib.Path('/tmp/e2e/588')))"; git stash list >/dev/null; git show HEAD:scripts/run_records.py > /tmp/e2e/old_rr.py; python3 -I -c "
    import importlib.util as u,pathlib
    for f in ('/tmp/e2e/old_rr.py',):
      s=u.spec_from_file_location('rr',f);m=u.module_from_spec(s);s.loader.exec_module(m)
      print([d['id'] for d in m.unbuilt(pathlib.Path('/tmp/e2e/588'))],[d['id'] for d in m.unbuilt(pathlib.Path('/tmp/e2e/594'))])"
Exit: 0
Output:
    head: illegal line count -- 0
    []
    ['D3'] ['D2']

