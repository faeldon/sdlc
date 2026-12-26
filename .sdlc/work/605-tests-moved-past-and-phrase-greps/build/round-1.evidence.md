# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 26700264-5d86-4e2a-8566-83ed954a7d71
Task: build

### Call 1

Command:
    ls .sdlc/work/605-tests-moved-past-and-phrase-greps && cat .sdlc/work/605-tests-moved-past-and-phrase-greps/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      `plugins/factory/scripts/landing.py` already carries warnings to the landing. A false positive
      costs a line shown, never a refusal.
    - **Tests for it** in `tests/test_sdlc.py` (or the file holding the `merge-base` warning's tests):
      a phrase grepped against a `.md` file warns; the same grep after `tr -s '[:space:]' ' '` doesn't;
      a one-word grep doesn't; a phrase grepped against a non-`.md` file doesn't.
    - **The ten tests.** Read each against the code its names point at, as it is now. Merge a test that
      repeats another, rewrite one whose path moved, delete one that tests nothing left, and keep one
      that still holds. `tests/in_process.py` is a helper, so check its list of in-process tests still
      names tests that exist.
    - **The nit.** Add `why` to the no-path check at `tests/test_factory_spike.py:561`.
    - Nits taken in: 2026-12-26-22.

    ## Open questions

    - A warning or a refusal? Recommended: a warning, as `merge-base`'s is. A refusal would block a
      landing on a false positive, and the reviewer still reads the check.
    ?? .sdlc/work/605-tests-moved-past-and-phrase-greps/
    93f99fda Close 592-offer-hold-and-build
    b4ef2290 Offer both the hold and an immediate build when a change overlaps open ones
    3166bee0 File 2026-12-26-28, 2026-12-26-29

### Call 2

Command:
    grep -n "MERGE_BASE" -r scripts plugins tests docs README.md | head -30; ls .sdlc/work/605-tests-moved-past-and-phrase-greps/runs
Exit: 0
Output:
    scripts/sdlc.py:2028:MERGE_BASE_RE = re.compile(r"(?<![\w-])merge-base(?![\w-])")
    scripts/sdlc.py:2029:MERGE_BASE_WARNING = (
    scripts/sdlc.py:2038:    `warnings`, one for each check naming `merge-base` (`MERGE_BASE_RE`), which never refuse.
    scripts/sdlc.py:2098:        if MERGE_BASE_RE.search(blocks[0]):
    scripts/sdlc.py:2099:            out["warnings"].append(f"{CHECKS}: ## {name}: {MERGE_BASE_WARNING}")
    tests/test_prompts.py:241:MERGE_BASE_WARNING = (
    tests/test_prompts.py:248:def _approve_checks_base(c: Case, code: int = 0, warnings: tuple[str, ...] = (MERGE_BASE_WARNING,),
    tests/test_prompts.py:1002:    assert MERGE_BASE_WARNING in warned and '"$SDLC_BASE"' in warned, warned
    tests/test_acceptance.py:408:MERGE_BASE_CHECK = 'git diff --quiet "$(git merge-base HEAD main)" HEAD -- README.md'
    tests/test_acceptance.py:417:    _write(repo, _checks(_check("Plain", "true"), _check("Unchanged", MERGE_BASE_CHECK),
    builder.sessions
    machine-use.jsonl
    session-start.jsonl

### Call 3

Command:
    sed -n 2015,2120p scripts/sdlc.py; sed -n 395,470p tests/test_acceptance.py
Exit: 0
Output:
    @pytest.mark.parametrize(
        ("base", "own", "sleep", "passes"), [(1, 5, 3, False), (5, 1, 2, True)], ids=["low", "high"]
    )
    def test_the_default_limit_is_the_base_branchs(
        repo: Path, capsys, base: int, own: int, sleep: int, passes: bool
    ) -> None:
        """529 R2: the limit is read from the base branch's committed config, so a change that sets
        another on its own branch runs under the base's, whichever is higher."""
        _limit(repo, base)
        _git(repo, "checkout", "-q", "-b", NAME)
        _limit(repo, own)
        _write(repo, _checks(_check("Sleeps", f"sleep {sleep}")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert out["passed"] is passes and code == (0 if passes else 1), out
        assert out["checks"][0]["timed_out"] is not passes and out["checks"][0]["timeout"] == base


    @pytest.mark.parametrize("how", ["no key", "no base", "unparsed", "uncommitted"])

### Call 4

Command:
    sed -n 1,80p tests/test_acceptance.py; grep -rn "merge-base\|SDLC_BASE\|warnings" docs/REFERENCE.md plugins/factory/README.md README.md docs/CONTRIBUTING.md | head -30
Exit: 0
Output:
    def _checks(*sections: str) -> str:
        return "# Checks\n\n> The change's checks.\n\n" + "\n".join(sections)


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
        )
        return out.stdout.strip()


    @pytest.fixture
    def repo(tmp_path: Path) -> Path:
        root = tmp_path / "repo"
    plugins/factory/README.md:260:  one your yes covered (told the commit below the change's own as `SDLC_BASE`), runs the base
    plugins/factory/README.md:332:  and command, with a warning under one that names `git merge-base` (a signal too), each one not
    plugins/factory/README.md:583:  `warnings` and `status`, under `■ Machine`, each say so in one line, and `agent`'s `note` says it
    docs/REFERENCE.md:1914:raise the limit. Every check `accept` runs is told `SDLC_BASE`, the
    docs/REFERENCE.md:1918:variable is unset. A check that compares with where the change began names `"$SDLC_BASE"`; one
    docs/REFERENCE.md:1919:whose command names `merge-base` is warned about (the `warnings` of `checks`, `accept` and the

### Call 5

Command:
    sed -n 1900,1930p docs/REFERENCE.md; sed -n 325,340p plugins/factory/README.md; grep -rn "merge-base" agents/*.md plugins/factory/agents/*.md guide/*.md skills/*/*.md plugins/factory/skills/*/*.md 2>/dev/null | head
Exit: 0
Output:
    Ship's review writes what it found to `.sdlc/work/NNN-slug/findings.md`, after every run, one
      behind the base branch, skills' cases in
      scope (and any that failed, hit the sandbox, were inconclusive or skipped, or a host scope
      that didn't read), your `[land] probe` refusing it or not reading, the base branch's deploy, a
      config of its own that sets what a close runs, undone notes, nits to file, a
      hold autopilot recorded in its `runs/autopilot.md`),
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name
      and command, with a warning under one that names `git merge-base` (a signal too), each one not
      already passed (shown as passed otherwise) run then through
      `factory.py accept` behind the harness's own prompt (a failure stops that change and those after
      it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
      for the commands your yes showed, or, for one changed since, when every added or edited command
      passes the read-only list and the approver judges it harmless, its
      judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one; a check
      stopped at its time limit, the repo's `[checks] timeout` or its own `Timeout:` line, shown beside
      it, is no failure: the loop stops, ejecting nothing, and its way on is `factory.py accept <NNN>`
    plugins/factory/agents/builder.md:142:changed) names `"$SDLC_BASE"`, quoted, and never `git merge-base`. `sdlc.py accept` sets it for
    plugins/factory/agents/builder.md:144:commit below it once a landing train stacks the change, where `git merge-base` lies below the
    plugins/factory/agents/builder.md:147:`SDLC_BASE=$(git merge-base HEAD <base>) sh -c '…'`. Keep the quotes: unset and unquoted,

### Call 6

Command:
    grep -n "warnings_by_check\|merge-base\|merge_base\|\"warnings\"\|\['warnings'\]" plugins/factory/scripts/*.py scripts/*.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:13674:    out["warnings"] += problems
    plugins/factory/scripts/factory.py:13743:    out["warnings"] += warned
    plugins/factory/scripts/holding.py:612:                fork = factory._git(t["tree"], "merge-base", base, "HEAD")
    plugins/factory/scripts/landing.py:624:def warnings_by_check(checks: list[dict], warnings: list[str]) -> dict[str, str]:
    plugins/factory/scripts/landing.py:651:    line `sdlc.py` wrote of it, else None (`warnings_by_check()`, 511 R7), and its `timeout` when
    plugins/factory/scripts/landing.py:714:    warned = warnings_by_check(checks, (pre.get("checks") or {}).get("warnings") or [])
    plugins/factory/scripts/landing.py:1208:    fork = factory._git(root, "merge-base", base, "HEAD") if paths else None
    plugins/factory/scripts/landing.py:1357:    from the fork's (`merge-base`) and from the tip's, so a key only the base moved is never the
    plugins/factory/scripts/landing.py:1372:    fork = factory._git(worktree, "merge-base", base, "HEAD")
    plugins/factory/scripts/landing.py:1542:    fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD") if base else None
    plugins/factory/scripts/landing.py:1742:    # A check comparing against `git merge-base` can fail as stacked (511 R7): a line of the same
    plugins/factory/scripts/landing.py:1983:    fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD")
    plugins/factory/scripts/landing.py:2095:        "warnings": warnings + ([said] if said else []),
    plugins/factory/scripts/landing.py:3932:        and factory._git(root, "merge-base", "--is-ancestor", older, newer) is not None
    plugins/factory/scripts/run_state.py:177:    fork = factory._git(root, "merge-base", base, "HEAD") if base else None
    plugins/factory/scripts/train.py:820:            mine["on"] = factory._git(tree, "merge-base", f"refs/heads/{base}", head)
    plugins/factory/scripts/train.py:2346:        upstream = factory._git(root, "merge-base", "HEAD", tip) or ""
    scripts/closing.py:1471:    c.landed = landed = sdlc._git(main, "merge-base", "--is-ancestor", branch, trunk) is not None
    scripts/closing.py:1858:    if c.tidy and sdlc._git(main, "merge-base", "--is-ancestor", branch, c.trunk) is None:
    scripts/closing.py:2158:    landed = sdlc._git(main, "merge-base", "--is-ancestor", branch, trunk) is not None

### Call 7

Command:
    sed -n 620,660p plugins/factory/scripts/landing.py; sed -n 1735,1760p plugins/factory/scripts/landing.py; sed -n 12185,12200p plugins/factory/scripts/factory.py
Exit: 0
Output:
            state, said = got
            add("probe", f"the host's probe refuses it: {said}" if state == "refused"
                else f"the host's probe didn't read: {said}")  # fmt: skip
        # Every change's deploy, which `sdlc.py close` runs after its close (448 R12): a signal, so a
        return machine_pool.machine_share(weight, machine["slots"])


    def check_warnings(root: Path, folder: Path) -> list[str]:
        """The warnings `sdlc.py checks` of this factory's own version gives change `folder`'s
        acceptance checks (511 R8), one for each check naming `merge-base`: never parsed here. None
        with no `checks.md`, or when the call fails, which is never a refusal."""
        if not (folder / "checks.md").is_file():
            return []
        code, found, _ = _sdlc(["checks", folder.name], root)
        if code or found is None:
            return []
        return [str(w) for w in found.get("warnings") or []]


    def accept_base(root: Path, folder: Path) -> str | None:

### Call 8

Command:
    wc -l tests/test_factory_sweep.py tests/test_factory_depth.py tests/test_prompts.py tests/test_deploy.py tests/test_factory_seed.py tests/test_lifecycles.py tests/test_patch_lifecycle.py tests/test_metrics.py tests/test_patch_round.py tests/in_process.py; for f in tests/test_factory_sweep.py tests/test_factory_depth.py tests/test_prompts.py tests/test_deploy.py tests/test_factory_seed.py tests/test_lifecycles.py tests/test_patch_lifecycle.py tests/test_metrics.py tests/test_patch_round.py tests/in_process.py; do echo "== $f"; git log -3 --format='%h %s' -- $f; grep -c "^def test_\|^    def test_" $f; done; grep -rn "tr -s" agents plugins/factory/agents | head
Exit: 0
Output:
    == tests/test_patch_lifecycle.py
    6234b975 The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests
    de5a1210 A patch round's states are declared once, and every reader of them, the landing first, handles each
    6
    == tests/test_metrics.py
    ec708205 A spike on a seed, run just before its spec
    d4dea6ff A major release is the person's decision, never added up from changes
    e9b09bf6 A ready change's wait before its landing starts gets a timed cause of its own
    156
    == tests/test_patch_round.py
    d07b046e A landing gate that runs on GitHub
    80149866 A builder's green whole check counts as its round's gate
    de5a1210 A patch round's states are declared once, and every reader of them, the landing first, handles each
    17
    == tests/in_process.py
    5b4e7227 A register on GitHub issues, for repos on the GitHub tracker
    300709fc Closing keywords before a list marker are defused, and the board links issues through an SSH alias
    de14a80d The board and status show each pull request as GitHub has it, and teammates' open ones
    0
    plugins/factory/agents/builder.md:137:<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap c

### Call 9

Command:
    sed -n 530,575p tests/test_factory_spike.py
Exit: 0
Output:
        root, _, code, out = _ended(tmp_path, capsys)
        assert code == 0, out
        [row] = _rows(root)
        assert set(row) == {"seed", "started", "ended", "kept", "base", "figures", "why"}
        assert row["figures"] is None and "sdlc-spike" in row["why"], row
        assert "/" not in json.dumps({k: v for k, v in row.items() if k != "why"})
        _no_path(row["why"], tmp_path)
        figures = {"sessions": 1, "elapsed": 12, "agent": 8, "in": 3, "cache_create": 35,
                   "cache_read": 3500, "out": 35}  # fmt: skip
        real = factory._sdlc

        def sdlc_figures(args, cwd, **kw):
            if args[0] == "branch-figures":
                assert args[1:] == [BRANCH, "--since", row2_started[0]], args
                return 0, {"figures": figures, "why": None}, ""
            return real(args, cwd, **kw)

        row2_started: list = []
        monkeypatch.setattr(factory, "_sdlc", sdlc_figures)
        # A later spike on the same seed: never in the same second as the first, which a row is by.

### Call 10

Command:
    grep -n "def _no_path" -A12 tests/test_factory_spike.py; sed -n 575,600p tests/test_factory_spike.py; grep -rn "2026-12-26-22" .sdlc/work/inbox.md | head -3
Exit: 0
Output:
        row = _rows(root)[-1]
        assert set(row) == {"seed", "started", "ended", "kept", "base", "figures"}
        assert row["figures"] == figures and factory.run_records.spike_rows(json.dumps(row)) == [row]


    def _no_path(why: str, tmp_path: Path) -> None:
        """A row's `why` names no path on the machine: no absolute path, the home folder or the user."""
        for word in (str(tmp_path), str(Path.home()), Path.home().name, "Traceback"):
            assert word not in why, (word, why)
        assert not re.search(r"(?:^|[\s'\"(])(?:/|[A-Za-z]:\\)", why), why


    @needs_uv
    @pytest.mark.parametrize(
        "said",
        [
            (2, None, 'Traceback (most recent call last):\n  File "{home}/x/sdlc.py", line 9\n'),
            (0, {"figures": None, "why": "can't read {home}/.claude/projects/x.jsonl"}, ""),
        ],
    .sdlc/work/inbox.md:285:## [2026-12-26-22] [nit] the no-path check leaves out `why`, the one free-text field in the row

### Call 11

Command:
    sed -n 280,300p .sdlc/work/inbox.md; sed -n 600,640p tests/test_factory_spike.py
Exit: 0
Output:
        [row] = _rows(root)
        assert row["figures"] is None
        assert row["why"] == f"sdlc.py branch-figures failed (exit {code_said})", row
        _no_path(row["why"], tmp_path)


    def test_the_spike_writes_only_its_findings_unasked() -> None:
        """D1: the one grant that edits is a path rule on the findings file the brief names, which
        Claude Code applies to `Write` too; a file the experiment writes anywhere else asks first, so a
        session reading untrusted text can't write a hook or a test and run it through `--check`."""
        tools = frontmatter.load(SKILL)["allowed-tools"]
        assert not {"Write", "Edit", "NotebookEdit"} & set(tools), tools
        edits = [t for t in tools if re.match(r"(?:Write|Edit|NotebookEdit)\(", t)]
        findings = (factory.run_records.SPIKES / "*" / factory.SPIKE_FINDINGS).as_posix()
        assert edits == [f"Edit({findings})"], edits
        text = " ".join(frontmatter.load(SKILL).content.split())
        assert "asks the person first" in text


    # ---------------------------------------------------------------- R2: no session, no other process

### Call 12

Command:
    grep -n '"why"' plugins/factory/scripts/factory.py | grep -i "spike\|figures" | head; grep -n "def cmd_branch_figures\|def branch_figures" -A40 scripts/sdlc.py | grep -n "why" | head
Exit: 0
Output:
    14391:        row["why"] = why if why in known else f"sdlc.py branch-figures failed (exit {code})"
    3:11500-    from `since` on (`metrics.branch_figures()`, 584 R13), as JSON: `figures`, or null with `why`
    7:11504-    out = {"branch": branch, "since": since, "figures": None, "why": None}
    11:11508-        out["why"] = f"--since {since!r} isn't an ISO time, as 2026-12-26T01:48:00Z"
    15:11512-        out["why"] = "metrics.transcripts is off"
    19:11516-            out["why"] = f"no transcript entry is on {branch} since {since}"

### Call 13

Command:
    git log --format='%h %s' -- tests/test_factory_spike.py; grep -n "BRANCH =" tests/test_factory_spike.py; git log -1 --format=%h --grep "584" ; git show $(git log -1 --format=%h --grep "spike on a seed") --stat | head -5
Exit: 0
Output:
    ec708205 A spike on a seed, run just before its spec
    44:BRANCH = f"sdlc-spike/{IDEA}"
    57059100
    commit ec70820590c0859a1c1527a31e4e68c0131ecf25
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Sat Dec 26 12:00:52 2026 +0800

        A spike on a seed, run just before its spec

### Call 14

Command:
    sed -n 80,140p tests/test_acceptance.py; grep -n "^def _read\|^def _write\|^def _cmd" -A8 tests/test_acceptance.py; grep -n "^import shlex\|^import" scripts/sdlc.py | head -30
Exit: 0
Output:
    49:import hashlib
    50:import importlib.util
    51:import itertools
    52:import json
    53:import math
    54:import ntpath
    55:import os
    56:import posixpath
    57:import re
    58:import shlex
    59:import shutil
    60:import subprocess
    61:import sys
    62:import tempfile
    63:import threading
    64:import time
    65:import tomllib
    66:import unicodedata
    74:import frontmatter
    75:import yaml

### Call 15

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -k "phrase or both_shapes" -p no:randomly 2>&1 | tail -8
Exit: 0
Output:
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[! grep -q 'reopen a draft' README.md-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[grep -c -e 'reopen a draft' -- README.md-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[grep -q 'reopen a draft' < README.md-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[sed -n '/Drafts/,/^## /p' README.md | grep -qF 'reopen a draft'-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[git grep -q 'reopen a draft' -- README.md-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[test -f README.md && grep -qF 'reopen a draft' README.md-True]
    FAILED tests/test_acceptance.py::test_a_check_with_both_shapes_gets_one_warning_naming_both
    9 failed, 7 passed, 50 deselected in 1.18s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -p no:randomly 2>&1 | tail -8
Exit: 0
Output:
    E
    E             Left contains one more item: "checks.md: ## Phrase: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…
    E             Use -v to get more diff

    tests/test_acceptance.py:469: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[echo README.md | grep -qF 'reopen a draft'-False]
    1 failed, 65 passed in 16.52s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -p no:randomly 2>&1 | tail -3; uv run --group dev python -c "
    import importlib.util,sys
    s=importlib.util.spec_from_file_location('s','scripts/sdlc.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    for c in ['grep -qF \"a b\" README.md > /dev/null','cat docs/A.md | tr -s \"[:space:]\" \" \" | grep -qF \"a b\"','cat docs/A.md | grep -q \"a b\"','grep -q \"a b\" README.md \\\\\n  && true','( grep -q \"a b\" README.md )','grep -rq \"a b\" docs','grep -qF -- \"-x y\" A.md','grep -qE \"a|b c\" A.md','f=README.md; grep -q \"a b\" \"\$f\"']:
      print(repr(c), m._greps_a_phrase(c))
    "
Exit: 0
Output:
    ..................................................................       [100%]
    66 passed in 16.28s
    'grep -qF "a b" README.md > /dev/null' True
    'cat docs/A.md | tr -s "[:space:]" " " | grep -qF "a b"' False
    'cat docs/A.md | grep -q "a b"' True
    'grep -q "a b" README.md \\\n  && true' True
    '( grep -q "a b" README.md )' True
    'grep -rq "a b" docs' False
    'grep -qF -- "-x y" A.md' True
    'grep -qE "a|b c" A.md' True
    'f=README.md; grep -q "a b" "$f"' False

### Call 18

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -k "phrase or both_shapes" -p no:randomly 2>&1 | grep -E "Error|passed|failed" | tail -4
Exit: 0
Output:
    tests/test_acceptance.py:471: ValueError
    E       AssertionError: checks.md: ## Both: names git merge-base, which takes in the changes below it once a landing train stacks the change, so it can fail as stacked: compare against "$SDLC_BASE", the commit the change's own work sits on
    tests/test_acceptance.py:485: AssertionError
    9 failed, 7 passed, 50 deselected in 1.02s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -k "phrase or both_shapes or merge_base" -p no:randomly 2>&1 | tail -1; grep -rn "naming \`merge-base\`\|names \`git merge-base\`\|names \`merge-base\`" plugins/factory/scripts/*.py scripts/*.py docs README.md plugins/factory/README.md | head
Exit: 0
Output:
    18 passed, 48 deselected in 1.31s
    plugins/factory/scripts/factory.py:12190:    acceptance checks (511 R8), one for each check naming `merge-base`: never parsed here. None
    scripts/sdlc.py:2026:# A check naming `merge-base` as a word compares against the merge base, which takes in the
    scripts/sdlc.py:2138:    `warnings`, one for each check naming `merge-base` (`MERGE_BASE_RE`) or grepping a phrase in a
    docs/REFERENCE.md:1919:whose command names `merge-base` is warned about (the `warnings` of `checks`, `accept` and the
    plugins/factory/README.md:332:  and command, with a warning under one that names `git merge-base` (a signal too), each one not

### Call 20

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("docs/REFERENCE.md"); t=p.read_text()
    old="""whose command names `merge-base` is warned about (the `warnings` of `checks`, `accept` and the
    landing's question) and runs as before."""
    new="""whose command names `merge-base` is warned about (the `warnings` of `checks`, `accept` and the
    landing's question) and runs as before, as is one that greps a phrase of two or more words in a
    `.md` file line by line, which a rewrap fails or, negated, can't fail: join the file's whitespace
    first, `tr -s '[:space:]' ' ' < <file> | grep -qF '…'`."""
    assert old in t; p.write_text(t.replace(old,new))
    p=pathlib.Path("plugins/factory/README.md"); t=p.read_text()
    old="with a warning under one that names `git merge-base` (a signal too), each one not"
    new="with a warning under one that names `git merge-base` or greps a phrase in a doc line by\n  line (a signal too), each one not"
    assert old in t; p.write_text(t.replace(old,new))
    p=pathlib.Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    old="acceptance checks (511 R8), one for each check naming `merge-base`: never parsed here. None"
    new="acceptance checks (511 R8), one for each check naming `merge-base` or grepping a phrase in a\n    doc line by line (605): never parsed here. None"
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    sed -n 1738,1745p plugins/factory/scripts/landing.py; sed -n 326,336p plugins/factory/README.md
Exit: 0
Output:
        # Checks that passed on the build as it stands are no signal (308 D3): the train still runs
        # them again as stacked.
        if n := sum(not c["passed"] for c in parts["checks"]):
            add("checks", f"acceptance checks to run: {n}")
        # A check comparing against `git merge-base` can fail as stacked (511 R7): a line of the same
        # kind, never an exclusion.
        add("checks", *(c["warning"] for c in parts["checks"] if c.get("warning")))
        if n := len(parts["person"]):
      scope (and any that failed, hit the sandbox, were inconclusive or skipped, or a host scope
      that didn't read), your `[land] probe` refusing it or not reading, the base branch's deploy, a
      config of its own that sets what a close runs, undone notes, nits to file, a
      hold autopilot recorded in its `runs/autopilot.md`),
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name
      and command, with a warning under one that names `git merge-base` or greps a phrase in a doc line by
      line (a signal too), each one not
      already passed (shown as passed otherwise) run then through
      `factory.py accept` behind the harness's own prompt (a failure stops that change and those after
      it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only

### Call 21

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/README.md"); t=p.read_text()
    old="""  and command, with a warning under one that names `git merge-base` or greps a phrase in a doc line by
      line (a signal too), each one not
      already passed"""
    new="""  and command, with a warning under one that names `git merge-base` or greps a phrase in a doc
      line by line (a signal too), each one not already passed"""
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    sed -n 310,326p plugins/factory/README.md; grep -n "sensitive" -A6 .sdlc/config.toml | head -20
Exit: 0
Output:
      `yes, with a change` and name a change and one of `breaking`, `minor`, `patch` or `none`, and it
      ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
      commit saying whose it is (`Sdlc-Landed: by=person impact=<yours> proposed=<theirs>`); an
      approver's `impact: breaking` is still a signal, whatever you give. A path changed after
      the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
      One approval covers the batch, and it **passes itself when no change in it carries a risk
      signal** (a sensitive or irreversible path, `impact: breaking`, an ESCALATE, an open or assumed
      decision, a finding no person has read, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
      has seen, a path no review read, what the build doesn't follow yet (an answer, changes the last
      landing review kept, a carried fix, a running or a stopped patch round), acceptance checks not already
      passed on the build as it stands, a person's step, a change at least `[land] behind` commits
      behind the base branch, skills' cases in
      scope (and any that failed, hit the sandbox, were inconclusive or skipped, or a host scope
    55:sensitive = [
    56-  ".claude-plugin/",
    57-  ".claude/settings.json",
    58-  "scripts/trackers/",
    59-  "check.sh",
    60-  ".github/workflows/",
    61-  "tests/remote_gate.py",

### Call 22

Command:
    sed -n 55,80p .sdlc/config.toml
Exit: 0
Output:
      "tests/remote_gate.py",
      "scripts/closing.py",
      "scripts/register_file.py",
      "scripts/register_github.py",
      "plugins/factory/scripts/landing.py",
      "plugins/factory/scripts/autopilot.py",
      "plugins/factory/scripts/train.py",
    ]
    # What setup copies into a host: a revert here never reaches a host that already ran setup.
    irreversible = ["defaults/", "templates/"]

    [release]
    # The plugins' version lives in their manifests and in pyproject.toml, bumped together: sdlc and
    # the optional sdlc-factory always release as one version.
    version_files = [
      ".claude-plugin/plugin.json",
      "plugins/factory/.claude-plugin/plugin.json",
      "pyproject.toml",
    ]
    # uv.lock records pyproject.toml's version, so it's regenerated in the release commit; otherwise

### Call 23

Command:
    sed -n 14375,14395p plugins/factory/scripts/factory.py
Exit: 0
Output:
        rows = run_records.spike_rows(path.read_text(encoding="utf-8")) if path.is_file() else []
        if any((r["seed"], r.get("started")) == (seed, state["started"]) for r in rows):
            return None
        ending = state["ending"]
        branch, started = state["branch"], state["started"]
        code, said, _ = _sdlc(["branch-figures", branch, "--since", started], main)
        row = {"seed": seed, "started": started, "ended": ending["at"],
               "kept": ending["section"] is not None, "base": state["base"]}  # fmt: skip
        figures = (said or {}).get("figures")
        row["figures"] = figures if isinstance(figures, dict) else None
        if row["figures"] is None:
            known = (
                "metrics.transcripts is off",
                f"no transcript entry is on {branch} since {started}",
            )
            why = (said or {}).get("why")
            row["why"] = why if why in known else f"sdlc.py branch-figures failed (exit {code})"
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row) + "\n")
        return row

### Call 24

Command:
    uv run --group dev pytest -q "tests/test_factory_spike.py::test_a_spike_row_holds_only_names_and_numbers" -p no:randomly 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       assert '/' not in '{"seed": "2...ures": null}'
    E
    E         '/' is contained here:
    E           85fdd229a <tmp>/pytest-of-<user>/pytest-689/test_a_spike_row_holds_only_na0/host", "figures": null}

### Call 25

Command:
    uv run --group dev pytest -q "tests/test_factory_spike.py::test_a_spike_row_holds_only_names_and_numbers" -p no:randomly 2>&1 | grep -E "^E |test_factory_spike.py:[0-9]+|passed|failed" | head -4
Exit: 0
Output:
    tests/test_factory_spike.py:564:
    E           AssertionError: ('<tmp>/pytest-of-<user>/pytest-690/test_a_spike_row_holds_only_...var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-690/test_a_spike
    E           assert '/private/va...lds_only_na0' not in '{"seed": "2...y_na0/host"}'
    E

### Call 26

Command:
    git diff --stat; sed -n 690,730p tests/test_prompts.py; grep -n "Arbitrate landing round" plugins/factory/prompts/*.md
Exit: 0
Output:
    )


    @needs_files
    def test_no_prompt_prose_in_the_script() -> None:
        """164 R1: no sentence a prompt sends is left in `factory.py`."""
        source = SCRIPT.read_text(encoding="utf-8")
        assert [p for p in PROSE if p in source] == []


    @needs_files
    def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
        """164 R4: every part of every file is sent by some golden case, and every file and part on
        disk is one the script declares: an agent's (`PROMPT_PARTS`), or one a session reads and the
        script never sends (`SESSION_PROMPTS`, 485 R14), never both."""
        seen = set()
        real = factory.prompt_part

        def spy(name: str, key: str, /, **values) -> str:
    plugins/factory/prompts/land-arbitrate.md:10:Arbitrate landing round ${round} against its diff: ${diff}

### Call 27

Command:
    grep -n "^PROSE\|^PROMPTS\|PROMPTS_DIR\|prompts\" /\|/ \"prompts\"" tests/test_prompts.py | head
Exit: 0
Output:
    31:RECORDED = Path(__file__).resolve().parent / "prompts"
    32:PROMPTS = ROOT / "plugins" / "factory" / "prompts"
    659:    path = tmp_path / "prompts" / "case.txt"
    678:PROSE = (
    750:    copy = tmp_path / "prompts"
    756:    monkeypatch.setattr(factory, "PROMPTS_DIR", copy)
    831:    monkeypatch.setattr(factory, "PROMPTS_DIR", tmp_path / "nowhere")
    855:    copy = tmp_path / "prompts"
    859:    monkeypatch.setattr(factory, "PROMPTS_DIR", copy)
    876:    assert factory.PROMPTS_DIR == factory.FACTORY_ROOT / "prompts"

### Call 28

Command:
    uv run --group dev pytest -q tests/test_prompts.py::test_no_prompt_prose_in_the_script -p no:randomly 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert ['Verify landing round'] == []
    E
    E         Left contains one more item: 'Verify landing round'

### Call 29

Command:
    uv run --group dev pytest -q tests/test_prompts.py::test_no_prompt_prose_in_the_script -p no:randomly 2>&1 | tail -1; grep -n "Arbitrate landing round" plugins/factory/scripts/factory.py | head -2
Exit: 0
Output:
    1 passed in 0.05s

### Call 30

Command:
    sed -n 225,300p tests/test_factory_sweep.py; grep -n "def owed" -A8 scripts/run_records.py; grep -n "run_records.owed\|\.owed(" -r scripts plugins/factory/scripts
Exit: 0
Output:
    def _stamp(minutes_ago: float) -> str:
        when = datetime.now(UTC) - timedelta(minutes=minutes_ago)
        return when.strftime("%Y-%m-%dT%H:%M:%SZ")


    def _age(root: Path, minutes: float) -> str:
        """The owed record's `AT:` set `minutes` back, as if its writer ended then."""
    657:def owed(folder: Path) -> dict | None:
    658-    """The owed record in `folder`, read by `read_owed()`; None without one that reads. Never
    659-    raises."""
    660-    try:
    661-        return read_owed((folder / OWED).read_text(encoding="utf-8", errors="replace"))
    662-    except OSError:
    663-        return None
    664-
    665-
    scripts/sdlc.py:5086:    fields `stalled_of()` reads, `owed` (`run_records.owed()`, only for a factory run at
    scripts/sdlc.py:5099:        out["owed"] = run_records.owed(folder)
    scripts/sdlc.py:9058:    already read: `stage`, `mode`, `id`, `owed` (`run_records.owed()`), `live`

### Call 31

Command:
    grep -n "^ROOT\|^SCRIPTS" tests/test_factory_sweep.py; grep -n "def loop_state" -A3 plugins/factory/scripts/*.py | head
Exit: 0
Output:
    35:SCRIPTS = Path(FACTORY_PY).parent
    plugins/factory/scripts/run_state.py:193:def loop_state(
    plugins/factory/scripts/run_state.py-194-    root: Path, ident: str, head: str | None, now: datetime | None = None
    plugins/factory/scripts/run_state.py-195-) -> tuple[dict, str | None]:
    plugins/factory/scripts/run_state.py-196-    """What `verdicts` prints, or why not: one reading of the loop, so the step `verdicts` names

### Call 32

Command:
    sed -n 193,215p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        """What `verdicts` prints, or why not: one reading of the loop, so the step `verdicts` names
        and the prompt `agent` sends for it are made from the same state. `now` is the clock a park
        is read against (`factory._clock()` when not given)."""
        now = now or factory._clock()
        cfg, warnings = factory.load_config(root)
        folder, refusal = factory.find_change(root, ident)
        if refusal:
            return {}, refusal
        rounds, problems, run = factory._rounds_at_depth(root, folder, cfg)
        last = rounds[-1] if rounds else None
        changes = last and any(v["verdict"] == "CHANGES" for v in last["reviews"].values())
        kept = bool(last and last["verified"] and last["verified"]["kept"])
        # A restarted or upgraded run's rounds count from its restart or its upgrade, the newer: round
        # R or P is its first.
        restart, upgrade = run["restart"], run["upgrade"]
        first = max(restart["round"] if restart else 1, upgrade["round"] if upgrade else 1)
        exhausted = bool(last and last["complete"] and changes and kept)
        exhausted = exhausted and last["round"] - first + 1 >= run["rounds"]
        # A light run's docs round (271): due once its last light round keeps doc changes alone,
        # which then don't exhaust it; counted in its limit from then on.

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_the_loop_never_reads_owed -p no:randomly 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 3.59s

### Call 34

Command:
    sed -n 20,40p tests/test_factory_sweep.py
Exit: 0
Output:
    import pytest
    from conftest import FAKE_CLAUDE
    from factory_helpers import (
        FACTORY_PY,
        NAME,
        _build_report,
        _change,
        _gate_config,
        _git,
        _round,
        _run,
        factory,
        sdlc,
    )

    SCRIPTS = Path(FACTORY_PY).parent


    def _folder(root: Path) -> Path:
        return root / ".sdlc" / "work" / NAME

### Call 35

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_sweep.py"); t=p.read_text()
    old='''    """435 R4: no loop step reads the owed record: `run_state.py` never names it, nor does any
        function `cmd_verdicts` or `cmd_agent` reaches."""
        run_state = (SCRIPTS / "run_state.py").read_text(encoding="utf-8")
        assert "OWED" not in run_state and "owed.md" not in run_state
        graph, source = _calls(sorted(SCRIPTS.glob("*.py")))'''
    new='''    """435 R4: no loop step reads the owed record: `run_state.py` never names it, nor does any
        function `cmd_verdicts` or `cmd_agent` reaches, `run_records.py`'s included, which both
        scripts load and which holds its reader, `owed()` (605)."""
        run_state = (SCRIPTS / "run_state.py").read_text(encoding="utf-8")
        assert "OWED" not in run_state and "owed.md" not in run_state
        records = SCRIPTS.parents[2] / "scripts" / "run_records.py"
        graph, source = _calls([*sorted(SCRIPTS.glob("*.py")), records])'''
    assert old in t; t=t.replace(old,new)
    old='''    assert "_record_owed" in graph, "the graph is read"'''
    new='''    assert "_record_owed" in graph and "owed" in graph, "the graph is read"'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_the_loop_never_reads_owed -p no:randomly 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    1 passed in 3.83s

### Call 36

Command:
    grep -n "owed" plugins/factory/scripts/run_state.py | head
Exit: 0
Output:
    205:    factory.run_records.owed(folder)
    368:    # line): `owed` is every reply problem, `left` the roles with a mend left, `spent` those whose
    376:    owed = {role: found for role, found in mendable.items() if found}
    382:    left = [r for r in owed if key(r) not in mends]
    383:    spent = [r for r in owed if key(r) in mends and key(r) not in reasks]
    384:    replies = {p for found in owed.values() for p in found}
    463:        # The approver reads a build that followed every direction (273 R4).

### Call 37

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_sweep.py"); t=p.read_text()
    old='''                for sub in ast.walk(node):
                        if isinstance(sub, ast.Call):
                            fn = sub.func
                            called.add(fn.id if isinstance(fn, ast.Name) else getattr(fn, "attr", ""))
                        # A function passed by name, as `map(fn, …)` takes one.
                        elif isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load):
                            called.add(sub.id)
                    graph.setdefault(node.name, set()).update(called - local)'''
    new='''                # An attribute called, `run_records.owed()`, is never a local, whatever it shares
                    # a name with (605).
                    attrs = set()
                    for sub in ast.walk(node):
                        if isinstance(sub, ast.Call):
                            fn = sub.func
                            if isinstance(fn, ast.Name):
                                called.add(fn.id)
                            else:
                                attrs.add(getattr(fn, "attr", ""))
                        # A function passed by name, as `map(fn, …)` takes one.
                        elif isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load):
                            called.add(sub.id)
                    graph.setdefault(node.name, set()).update((called - local) | attrs)'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_the_loop_never_reads_owed -p no:randomly 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: the loop reaches what names the owed record: ['owed', 'read_owed']
    E       assert not ['owed', 'read_owed']
    1 failed in 3.83s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_the_loop_never_reads_owed -p no:randomly 2>&1 | tail -1; git diff --stat plugins/factory/scripts/run_state.py
Exit: 0
Output:
    1 passed in 3.76s

### Call 39

Command:
    sed -n 1,110p tests/in_process.py; grep -n "def _bound" -A15 tests/in_process.py; grep -n "landing._run\|_run_env" tests/in_process.py
Exit: 0
Output:
    116:def _bound(factory, sdlc, name: str):
    117-    if name == "factory":
    118-        return factory
    119-    return sdlc if name == "sdlc" else getattr(sdlc, name, None)
    120-
    121-
    122-@contextmanager
    123-def _as_a_child(factory, sdlc, argv: list[str], cwd: Path, env: dict[str, str], step: bool):
    124-    """The process state a child would start with, for the `with` block: `sys.argv`, the working
    125-    directory, `os.environ` (cleared and refilled from `env`), an empty stdin, stdout and stderr
    126-    captured into the two `io.StringIO`s it yields, `factory.LOOP_MARKERS` empty, the caches a
    127-    fresh process starts empty (`RESET`) emptied. Refused while `_main_lock()` is held: a child
    128-    would not share it. A `factory.py` step starts with no memo, so its own `main()` opens a
    129-    fresh one, and leaves the parent's memo, the same object, emptied, as the process boundary
    130-    leaves it (385 R6). All put back in a `finally`, an exception included, which propagates."""
    131-    depth = sdlc.closing._lock_depth()
    2:`sdlc.py` call and the train loop's steps (`landing._run_one()`, `landing._run_group()`), each
    232:    env = factory.train._run_env(main)
    240:    """`landing._run_one()` and `landing._run_group()` run in-process, through `factory.main()`
    241:    under `landing._run_env(main)`, in the loop's own shapes (R3). A group's members run one

### Call 40

Command:
    grep -n "^board\b\|^    board =\|global board\|sdlc.board\|^retro\b\|^retro =" scripts/sdlc.py | head; grep -n "_load_board" scripts/sdlc.py | head; grep -n "def test_every_module_cache_is_reset_or_named" -A30 tests/test_land.py
Exit: 0
Output:
    240-    # 385 R7, R9: each script's per-process constants.
    241-    seeded = [(sdlc, "_COMMON_DIRS"), (factory, "_COMMON_DIRS"), (factory, "_MAIN_CHECKOUTS")]
    242-    for module, name in seeded:
    243-        getattr(module, name)[Path("/nowhere")] = Path("/elsewhere")
    244-    # 388 R6: the base branch's `factory.toml`, kept by commit.
    245-    factory._BASE_FILES[(Path("/nowhere"), "0" * 40, "f")] = "mode = 'auto'"
    246-    seeded.append((factory, "_BASE_FILES"))
    247-    in_process.sdlc_stand_in(factory, sdlc)(["config"], ROOT)
    248-    assert sdlc._TRUNKS.get(Path("/nowhere")) is None and ("x",) not in sdlc.retro._READERS
    249-    kept = [
    250-        name
    251-        for module, name in seeded
    252-        if any(
    253-            Path("/nowhere") in (k if isinstance(k, tuple) else (k,)) for k in getattr(module, name)
    254-        )
    255-    ]
    256-    assert kept == [], f"an in-process call kept {kept}"
    257-
    258-
    259-def test_an_in_process_step_answers_in_the_loops_shapes(tmp_path, monkeypatch) -> None:

### Call 41

Command:
    uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named -p no:randomly 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
            # 605: a module `sdlc` doesn't bind is passed over by every call, so its reset does nothing.
    E       AssertionError: RESET names a module sdlc never binds: ['board']
    E       assert ['board'] == []

### Call 42

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/in_process.py"); t=p.read_text()
    reps=[
    ('''# The module-level caches a fresh process starts empty, emptied before each call: `(module,
    # name)`, where the module is `sdlc`, `factory`, or one `sdlc` binds by that attribute (`retro`,
    # `board`).''','''# The module-level caches a fresh process starts empty, emptied before each call: `(module,
    # name)`, where the module is `sdlc`, `factory`, or one `sdlc` binds by that attribute (`retro`).'''),
    ('''    ("board", "_HISTORY"),
        ("board", "_PULLS"),
        ("board", "_PULLS_READING"),
        ("board", "_ISSUES"),
    ''',''),
    ('''    "sdlc": "a binding, set to `sdlc.py`'s globals as the module loads",
    }''','''    "sdlc": "a binding, set to `sdlc.py`'s globals as the module loads",
        # `board.py`'s caches: `sdlc.py` binds no `board`, and loads it afresh for each `board` call
        # (`_load_board()`), so each call starts them empty (605).
        "_HISTORY": "board.py's, loaded afresh by each `board` call",
        "_PULLS": "board.py's, loaded afresh by each `board` call",
        "_PULLS_READING": "board.py's, loaded afresh by each `board` call",
        "_ISSUES": "board.py's, loaded afresh by each `board` call",
    }'''),
    ('''`sdlc.py` call and the train loop's steps (`landing._run_one()`, `landing._run_group()`), each''',
     '''`sdlc.py` call and the train loop's steps (`train._run_one()`, `train._run_group()`), each'''),
    ('''    """`landing._run_one()` and `landing._run_group()` run in-process, through `factory.main()`
        under `landing._run_env(main)`,''','''    """`train._run_one()` and `train._run_group()` run in-process, through `factory.main()`
        under `train._run_env(main)`,'''),
    ]
    for a,b in reps:
        assert a in t,a; t=t.replace(a,b)
    p.write_text(t)
    EOF
    grep -rn "_HISTORY\b\|_PULLS\b\|_PULLS_READING\|_ISSUES\b" scripts/*.py | grep -v "^scripts/board.py" | grep "= \(\[\]\|{}\|set()\)" | head; uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named -p no:randomly 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.94s

### Call 43

Command:
    grep -n "def _module_empties" -A20 tests/test_land.py | head -25; grep -rnE "^(_HISTORY|_PULLS|_PULLS_READING|_ISSUES)\b" scripts plugins/factory/scripts
Exit: 0
Output:
    215-    paths = [*(ROOT / "scripts").glob("*.py"), *(ROOT / "plugins/factory/scripts").glob("*.py")]
    216-    for path in sorted(paths):
    217-        for node in ast.parse(path.read_text(encoding="utf-8")).body:
    218-            if isinstance(node, ast.Assign):
    219-                targets, value = node.targets, node.value
    220-            elif isinstance(node, ast.AnnAssign) and node.value is not None:
    221-                targets, value = [node.target], node.value
    222-            else:
    223-                continue
    224-            if ast.unparse(value) in empty:
    225-                found += [(path.name, ast.unparse(t)) for t in targets]
    226-    return found
    227-
    228-
    229-def test_every_module_cache_is_reset_or_named() -> None:
    230-    """349 R5: every module-level cache a fresh process starts empty is emptied before each
    scripts/board.py:157:_HISTORY: dict[tuple[str, str], tuple[str, dict]] = {}
    scripts/board.py:163:_PULLS: dict[str, dict] = {}
    scripts/board.py:164:_PULLS_READING: set[str] = set()
    scripts/board.py:169:_ISSUES: dict[str, str | None] = {}

### Call 44

Command:
    sed -n 2495,2570p tests/test_factory_seed.py
Exit: 0
Output:
        files += [p for p in agents.glob("*.md") if p.name != "spec-writer.md"]
        assert agents / "builder.md" in files
        files += [p for p in (ROOT / "scripts").rglob("*.py") if p not in NOTES_CODE]
        files += [p for p in FACTORY_PY.parent.glob("*.py") if p not in NOTES_CODE]
        assert FACTORY_PY.parent / "landing.py" in files and FACTORY_PY.parent / "autopilot.py" in files
        assert ROOT / "scripts" / "board.py" in files and ROOT / "scripts" / "retro.py" in files
        assert ROOT / "scripts" / "trackers" / "github.py" in files
        named = [p.name for p in files if NOTES_RE.search(p.read_text(encoding="utf-8"))]
        assert named == []
        for path, allowed in NOTES_CODE.items():
            users = _names_notes(path)
            assert users and users <= allowed, (path.name, users - allowed)


    # ---------------------------------------------------------------- 558 R18: through `sdlc`

    ON_ISSUES = f"""\
    # Register

    ## [{IDEA}] [idea] Keep reopened drafts on GitHub

### Call 45

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_seed.py"); t=p.read_text()
    old='''    them only in the code listed."""'''
    new='''    them only in the code listed, and the code listed is all that does (605), so an entry whose
        code stopped naming them can't let it start again unseen."""'''
    assert old in t; t=t.replace(old,new)
    old='''        assert users and users <= allowed, (path.name, users - allowed)'''
    new='''        assert users == allowed, (path.name, users - allowed, allowed - users)'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py::test_nothing_else_names_the_notes -p no:randomly 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: ('factory.py', set(), {'_notes', '_task'})
    E           assert {'SEED_NOTES'..._prompt', ...} == {'SEED_NOTES'...uestion', ...}
    E

### Call 46

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_seed.py"); t=p.read_text()
    reps=[('''        "seed_spec_prompt", "cmd_seed_spec", "_task", "_task_prompt", "cmd_agent", "cmd_seed",''',
    '''        "seed_spec_prompt", "cmd_seed_spec", "_task_prompt", "cmd_agent", "cmd_seed",'''),
    ('''        "SEED_NOTES", "_notes", "notes_part",''','''        "SEED_NOTES", "notes_part",'''),
    ('''        "cmd_config", "filed_notes", "read_notes", "write_notes", "notes_unignored", "notes_paths",
            "remove_filed_notes", "seeds_named", "cmd_inbox_commit", "cli_inbox_commit",
            "_inbox_commit", "cmd_take_notes", "cli_take_notes", "notes_to_return", "return_notes",
            "cmd_drop", "notes_beside", "move_notes", "seed_notes", "cmd_entries", "cli_entries",
            "_inbox_issues",''','''        "cmd_config", "filed_notes", "notes_paths", "remove_filed_notes", "cmd_inbox_commit",
            "cli_inbox_commit", "_inbox_commit", "cmd_take_notes", "cli_take_notes", "notes_to_return",
            "return_notes", "cmd_drop", "move_notes", "seed_notes", "cmd_entries", "cli_entries",'''),
    ]
    for a,b in reps:
        assert a in t,a; t=t.replace(a,b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py::test_nothing_else_names_the_notes -p no:randomly 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    1 passed in 0.52s

### Call 47

Command:
    sed -n 118,124p tests/test_deploy.py; echo ---; sed -n 228,238p tests/test_patch_round.py; echo ---; sed -n 553,560p tests/test_factory_depth.py; echo ---; sed -n 940,955p tests/test_prompts.py; echo ---; sed -n 658,674p tests/test_factory_seed.py; echo ---; sed -n 1304,1312p tests/test_factory_seed.py
Exit: 0
Output:
        assert code == 0, out
        assert (out["fable"]["chosen"], out["fable"]["round"]) == (True, 1)
        assert out["models_at"]["full"]["builder"] == "fable"
        assert out["efforts_at"]["light"]["builder"] == "high"
        assert f"the builder on Fable ({factory.FABLE_SPEND})" in out["question"]
        assert f"Fable: builder; {factory.FABLE_SPEND}" in out["preview"].splitlines()
        assert out["fable"]["preview"] == out["preview"]
        assert not (folder / factory.FABLE_RECORD).exists()
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build", "fable")
    ---

    @needs_uv
    def test_a_held_seed_opens_with_depends_on_and_no_builder_run(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """291 R8: a seed whose draft waits on an open change is asked with the hold first; the
        hold's steps (`open-seed`, `write-spec`, `stage design`, `hold`) open the change at
        `stage: design` with `depends_on:` naming the hold, `runs/held.md` written and no builder."""
        root, folder = _seeded(tmp_path, capsys)

### Call 48

Command:
    sed -n 560,585p tests/test_factory_depth.py; sed -n 1312,1345p tests/test_factory_seed.py
Exit: 0
Output:
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["hold"]["on"] == ["007"], out
        assert [(w["change"], w["why"]) for w in out["waits_on"]] == [
            ("007-other-drafts", "depends_on")
        ], out["waits_on"]
        assert out["details"].startswith("NNN-keep-drafts waits on 007-other-drafts (depends_on)")
        assert "\n⚠ Waits on 007-other-drafts (depends_on), not yet closed.\n" in out["question"]
        assert out["preview"].startswith("Waits on: 007-other-drafts (depends_on)\n")

        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0, out
        name = out["change"]
        number = name.split("-")[0]
        tree, change = _change_of(root, name)
        opened = factory.run_records.frontmatter((change / "intent.md").read_text(encoding="utf-8"))
        assert opened["depends_on"] == "[007]", "open-seed writes the hold's line itself (502 R18)"
        for step in (
            (factory.cmd_write_spec, tree, number),
            (factory.cmd_stage, tree, number, "design"),
            (factory.holding.cmd_hold, tree, number, "007"),

### Call 49

Command:
    sed -n 1345,1362p tests/test_factory_seed.py; grep -n "^class Session" -A25 tests/test_factory_seed.py | head -30; grep -n "def test_seed_start_writes_only_shown" -A25 tests/test_factory_seed.py | head -30
Exit: 0
Output:
    700-    assert code == 1 and "--task spec" in out["refusals"][0], "a Tier 2 needs its spec draft"
    701-    assert not (folder / "shown").exists()
    702-    (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8", newline="\n")
    703-    git, files = _git_state(root), _tree(root)
    704-    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    705-    assert code == 0 and out["refusals"] == [], out
    706-    after = _tree(root)
    707-    assert {k for k in after if files.get(k) != after[k]} == {f"{SEEDS}/{IDEA}/shown"}
    708-    assert set(files) <= set(after) and _git_state(root) == git
    709-    shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
    710-    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
    711-    assert shown == {
    712-        "intent": sha(folder / "intent.md"),
    713-        "spec": sha(folder / "runs" / "spec-draft.md"),
    714-        "ids": [IDEA],
    715-        "setup": None,
    716-        "hold_only": False,
    717-        "notes": None,
    718-    }
    719-    assert (out["seed"], out["tier"], out["slug"], out["spec"]) == (IDEA, 2, "keep-drafts", True)

### Call 50

Command:
    grep -n "kept line" tests/test_prompts.py | head -3; sed -n 2349,2375p tests/test_metrics.py; echo ----; sed -n 3093,3125p tests/test_metrics.py
Exit: 0
Output:
        for para, prefix, split, key in ((ready, "wait_", retro.READY_SPLIT, "ready_causes"),
                                         (idle, "idle_", retro.IDLE_SPLIT, "idle_causes")):  # fmt: skip
            share = para.split("over the changes whose line carries", 1)[1]
            share = share.split(f"(`process.lead.{key}`)", 1)[0]
            assert _fields(share, prefix) == list(split), share


    def test_reference_lists_the_use_steps_gate_kinds_and_lead_parts() -> None:
        """507 R8: REFERENCE.md names `Sdlc-Use`'s steps (`metrics.USE_STEPS`), `Sdlc-Landed`'s
        `gate=` kinds (`metrics.LANDED_GATES`) and `Sdlc-Lead`'s parts between `lead=` and `source=`
        (`metrics.LEAD_PARTS`), each in the constant's order."""
        use = _reference_paragraph("What each kind of heavy step used goes on lines of their own")
        steps = use.split("one line a step (", 1)[1].split(", then any other)", 1)[0]
        assert re.findall(r"`([a-z]+)`", steps) == list(metrics.USE_STEPS), steps
        landed = _reference_paragraph("says how the landing was gated, `gate=<kind>`")
        kinds = landed.split("`gate=<kind>`", 1)[1].split("a line without it", 1)[0]
        assert re.findall(r"`([a-z]+)` \(", kinds) == list(metrics.LANDED_GATES), kinds
        lead = _reference_paragraph("Close also records the change's lead time")
        parts = lead.split("`Sdlc-Lead: lead=<m> ", 1)[1].split(" source=", 1)[0]
        assert re.findall(r"([a-z_]+)=<m>", parts) == list(metrics.LEAD_PARTS), parts

### Call 51

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_metrics.py"); t=p.read_text()
    old='''    """343 R11: REFERENCE.md's *Metrics* and the module's contract name every `idle_<cause>` and
        `wait_<cause>` field, and the coverage word a failed idle split leaves."""
        reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        fields = [f"idle_{c}" for c in metrics.IDLE_CAUSES] + [
            f"wait_{c}" for c in metrics.READY_CAUSES
        ]
        for name, text in (("REFERENCE.md", reference), ("metrics.py", metrics.__doc__)):
            missing = [f for f in [*fields, "idle_split=failed"] if f"`{f}`" not in text]
            assert not missing, f"{name} doesn't name {missing}"'''
    new='''    """343 R11: the module's contract names every `idle_<cause>` and `wait_<cause>` field, and it
        and REFERENCE.md's *Metrics* the coverage word a failed idle split leaves. REFERENCE.md's
        naming of each field is `test_reference_names_every_wait_and_idle_cause`'s (605)."""
        reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        fields = [f"idle_{c}" for c in metrics.IDLE_CAUSES] + [
            f"wait_{c}" for c in metrics.READY_CAUSES
        ]
        missing = [f for f in [*fields, "idle_split=failed"] if f"`{f}`" not in metrics.__doc__]
        assert not missing, f"metrics.py doesn't name {missing}"
        assert "`idle_split=failed`" in reference'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    sed -n 2218,2230p tests/test_metrics.py; sed -n 2296,2316p tests/test_metrics.py
Exit: 0
Output:
            "memory": 0,
            "gate": 0,
            "slot": 0,
            "rest": 600,
        }
        # Idle of 0: five zeros that add up to it.
        full = [(_t(0), _t(100))]
        got = metrics.idle_split(first, ready, full, both, 600, 600)
        assert got == dict.fromkeys(metrics.IDLE_CAUSES, 0)


    @pytest.mark.portable
    def test_lead_trailer_writes_the_idle_split_after_idle() -> None:
        """343 R2: the five `idle_*` fields right after `idle=`, whole minutes rounded cumulatively,
        `idle_rest` the minutes the other four leave, so they read back adding up to `idle`; without
        `idle` the line is today's text."""
        parts = {"lead": 9000, "queued": 600, "agents": 3600, "idle": 1800,
                 "ready_wait": 1800, "landing": 1200}  # fmt: skip
        split = {"checks": 290, "asked": 310, "train": 600, "gate": 120, "slot": 0, "rest": 480}
        idle = {"decide": 600, "asked": 300, "gate": 240, "slot": 60, "rest": 600}

### Call 52

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_metrics.py"); t=p.read_text()
    reps=[('''    """308 R2, 343 R7: the six `wait_*` fields right after `ready_wait=`, `wait_gate` between
        `wait_train` and `wait_slot`, whole minutes, `wait_rest` the minutes left so the six add up to
        `ready_wait`;''','''    """308 R2, 343 R7: the split's `wait_*` fields right after `ready_wait=`, in its order (here a
        six-cause split of `metrics.READY_CAUSES`), `wait_gate` between `wait_train` and `wait_slot`,
        whole minutes, `wait_rest` the minutes left so they add up to `ready_wait`;'''),
    ('''    # Idle of 0: five zeros that add up to it.''','''    # Idle of 0: a zero for each cause, adding up to it.'''),
    ('''    """343 R2: the five `idle_*` fields right after `idle=`, whole minutes rounded cumulatively,
        `idle_rest` the minutes the other four leave,''','''    """343 R2: the split's `idle_*` fields right after `idle=` (here five of
        `metrics.IDLE_CAUSES`), whole minutes rounded cumulatively, `idle_rest` the minutes the others
        leave,'''),
    ]
    for a,b in reps:
        assert a in t,a; t=t.replace(a,b)
    p.write_text(t)

    p=pathlib.Path("tests/test_deploy.py"); t=p.read_text()
    a='''the cleanup; the record is `pending` while it runs'''
    assert a in t; p.write_text(t.replace(a,'''the cleanup; the record is `deploying` while it runs'''))

    p=pathlib.Path("tests/test_patch_round.py"); t=p.read_text()
    a='''    naming each answer with its words, the kept lines and the direction's words, and asking for a
        `BUILT` line; their purposes are the existing ones. That each is refused under autopilot is
        `test_autopilot.py::test_autopilot_never_runs_a_patch_round`'s (502 R18)."""'''
    b='''    naming each answer with its words and the direction's words, and asking for a `BUILT` line;
        their purposes are the existing ones. A kept line in the prompt is the `patch` case's in
        `test_prompts.py`, and that each is refused under autopilot
        `test_autopilot.py::test_autopilot_never_runs_a_patch_round`'s (502 R18)."""'''
    assert a in t; p.write_text(t.replace(a,b))

    p=pathlib.Path("tests/test_factory_depth.py"); t=p.read_text()
    a='''    """454 R9: each `Models, <level>:` line names every role's model and effort; the builder on
        Fable, by `--model fable` or by the base branch's `[models]`, adds a `Fable:` line naming it
        and what Fable spends; with no role on Fable there is none."""'''
    b='''    """454 R9: each `Models, <level>:` line names every role's model and effort; a role on Fable,
        the builder by `--model fable` or another role by the base branch's `[models]`, adds a
        `Fable:` line naming it and what Fable spends; with no role on Fable there is none."""'''
    assert a in t; p.write_text(t.replace(a,b))

    p=pathlib.Path("tests/test_prompts.py"); t=p.read_text()
    a='''    """274 R5: a ledger whose decided lines carry no version sends each builder prompt as the
        recorded copy has it."""'''
    b='''    """274 R5: a ledger whose decided lines carry no version sends the build, upgraded, fix and
        rework prompts as their recorded copies have them, and the restart and decided ones naming no
        version."""'''
    assert a in t; p.write_text(t.replace(a,b))

    p=pathlib.Path("tests/test_factory_seed.py"); t=p.read_text()
    a='''its question and preview, writing only `shown`; refused under autopilot."""'''
    b='''its question and preview, writing no Fable record; refused under autopilot."""'''
    assert a in t; t=t.replace(a,b)
    a='''    monkeypatch.setattr(factory, "_claude", Session())
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0, out
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["hold"]["on"] == ["007"], out'''
    b='''    session = Session()
        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0, out
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["hold"]["on"] == ["007"], out'''
    assert t.count(a)==1, t.count(a); t=t.replace(a,b)
    a='''    assert factory.run_records.held(change) == ["007"]


    def test_a_held_seeds_run_carries_the_round_check'''
    b='''    assert factory.run_records.held(change) == ["007"]
        assert len(session.calls) == 1, "the spec-writer's session alone: no builder (605)"


    def test_a_held_seeds_run_carries_the_round_check'''
    assert a in t; p.write_text(t.replace(a,b))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    uv run --group dev ruff format scripts/sdlc.py tests/ plugins/factory/scripts/factory.py >/dev/null; uv run --group dev ruff check scripts tests plugins && uv run --group dev ruff format --check . | tail -2; git diff --stat
Exit: 0
Output:
         |

    Found 3 errors.
     docs/REFERENCE.md                  |   4 +-
     plugins/factory/README.md          |   4 +-
     plugins/factory/scripts/factory.py |   3 +-
     scripts/sdlc.py                    | 109 ++++++++++++++++++++++++++++++++++++-
     tests/in_process.py                |  19 ++++---
     tests/test_acceptance.py           |  51 +++++++++++++++++
     tests/test_deploy.py               |   2 +-
     tests/test_factory_depth.py        |   6 +-
     tests/test_factory_seed.py         |  23 ++++----
     tests/test_factory_spike.py        |   4 +-
     tests/test_factory_sweep.py        |  18 ++++--
     tests/test_land.py                 |   5 ++
     tests/test_metrics.py              |  24 ++++----
     tests/test_patch_round.py          |   5 +-
     tests/test_prompts.py              |  12 ++--
     15 files changed, 235 insertions(+), 54 deletions(-)
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 54

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("scripts/sdlc.py"); t=p.read_text()
    reps=[('''GREP_VALUE_OPTIONS = {"-e", "-f", "-m", "-A", "-B", "-C", "-d", "-D", "--regexp", "--file",
                          "--max-count", "--context", "--before-context", "--after-context"}  # fmt: skip''',
    '''GREP_VALUE_OPTIONS = {"-e", "-f", "-m", "-A", "-B", "-C", "-d", "-D", "--regexp", "--file",
                          "--max-count", "--context", "--before-context",
                          "--after-context"}  # fmt: skip'''),
    ('''        said = [w for w, hit in ((MERGE_BASE_WARNING, MERGE_BASE_RE.search(blocks[0])),
                                     (PHRASE_GREP_WARNING, _greps_a_phrase(blocks[0]))) if hit]  # fmt: skip''',
    '''        shapes = ((MERGE_BASE_WARNING, MERGE_BASE_RE.search(blocks[0])),
                      (PHRASE_GREP_WARNING, _greps_a_phrase(blocks[0])))  # fmt: skip
            said = [w for w, hit in shapes if hit]''')]
    for a,b in reps:
        assert a in t,a; t=t.replace(a,b)
    p.write_text(t)
    p=pathlib.Path("tests/test_metrics.py"); t=p.read_text()
    a='''    whole minutes, `wait_rest` the minutes left so they add up to `ready_wait`; read back under `lead`. Without a split the line is as it was, and `LEAD_PARTS`
        is unchanged."""'''
    b='''    whole minutes, `wait_rest` the minutes left so they add up to `ready_wait`; read back under
        `lead`. Without a split the line is as it was, and `LEAD_PARTS` is unchanged."""'''
    assert a in t; p.write_text(t.replace(a,b))
    EOF
    uv run --group dev ruff format scripts/sdlc.py tests/ >/dev/null; uv run --group dev ruff check scripts tests plugins; uv run --group dev ruff format --check . | tail -1; git diff tests/test_land.py | head -30
Exit: 0
Output:
    All checks passed!
    491 files already formatted
    diff --git a/tests/test_land.py b/tests/test_land.py
    index 6d623651..e8ccb073 100644
    --- a/tests/test_land.py
    +++ b/tests/test_land.py
    @@ -235,6 +235,11 @@ def test_every_module_cache_is_reset_or_named() -> None:
         unnamed = [(f, n) for f, n in _module_empties() if n not in named]
         assert unnamed == [], "reset it in in_process.RESET, or name why not in EXEMPT"
         assert reset <= {n for _, n in _module_empties()}, "a reset name no script binds any more"
    +    # 605: a module `sdlc` doesn't bind is passed over by every call, so its reset does nothing.
    +    unbound = sorted(
    +        {m for m, _ in in_process.RESET if in_process._bound(factory, sdlc, m) is None}
    +    )
    +    assert unbound == [], f"RESET names a module sdlc never binds: {unbound}"
         sdlc._TRUNKS[Path("/nowhere")] = "main"
         sdlc.retro._READERS[("x",)] = ({}, {})
         # 385 R7, R9: each script's per-process constants.
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 55

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_acceptance.py tests/test_factory_spike.py tests/test_prompts.py tests/test_factory_sweep.py tests/test_land.py tests/test_factory_seed.py tests/test_metrics.py tests/test_deploy.py tests/test_patch_round.py tests/test_factory_depth.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 94%]
    .........................................................                [100%]
    1137 passed in 359.05s (0:05:59)

### Call 56

Command:
    git grep -n "merge-base" -- README.md docs skills plugins/factory/skills plugins/factory/README.md agents plugins/factory/agents guide | grep -iv "git merge-base HEAD\|is-ancestor" | head
Exit: 0
Output:
    docs/REFERENCE.md:1919:whose command names `merge-base` is warned about (the `warnings` of `checks`, `accept` and the
    plugins/factory/README.md:332:  and command, with a warning under one that names `git merge-base` or greps a phrase in a doc
    plugins/factory/agents/builder.md:142:changed) names `"$SDLC_BASE"`, quoted, and never `git merge-base`. `sdlc.py accept` sets it for
    plugins/factory/agents/builder.md:144:commit below it once a landing train stacks the change, where `git merge-base` lies below the

### Call 57

Command:
    ls templates; cat templates/notes.md 2>/dev/null | head -20; uv run --quiet --script scripts/sdlc.py vet 605 2>&1 | tail -5
Exit: 0
Output:
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.
    usage: sdlc.py [-h]
                   {status,new,checkout,vet,ship,next,undone,bugs,entries,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,p
                   ...
    sdlc.py: error: unrecognized arguments: 605

### Call 58

Command:
    cat templates/plan.md | head -12; uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -i 605 | head
Exit: 0
Output:
    ---
    id: NNN
    slug: SLUG
    kind: plan
    created: YYYY-MM-DD
    updated: YYYY-MM-DD
    ---

    # NNN — TITLE · plan

    > Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
    > this — the value is that Claude read the codebase first. Copy the approved plan

### Call 59

Command:
    sed -n 12,60p templates/plan.md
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

### Call 60

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path(".sdlc/work/605-tests-moved-past-and-phrase-greps/plan.md"); t=p.read_text()
    old='''# Plan

    > How the Tier 1 Approach is built: the files, the order, the tests, and what a revert wouldn't
    > undo.
    '''
    new='''---
    id: 605
    slug: tests-moved-past-and-phrase-greps
    kind: plan
    created: 2026-12-26
    updated: 2026-12-26
    ---

    # 605 — Look again at ten tests their code moved past, and warn on a check that greps a phrase as one line · plan

    > The builder's plan for the intent's Approach, written after reading the code.
    '''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    uv run --quiet --script scripts/sdlc.py vet 2>&1 | tail -5
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 61

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 605
Exit: 1
Output:
    remote-gate-time 0.136 tests/test_lifecycles.py
    remote-gate-time 62.045 tests/test_machine.py
    remote-gate-time 75.685 tests/test_modules.py
    remote-gate-time 3.632 tests/test_next_up.py
    remote-gate-time 3.997 tests/test_patch_lifecycle.py
    remote-gate-time 4.428 tests/test_register_edits.py
    remote-gate-time 10.879 tests/test_release.py
    remote-gate-time 105.949 tests/test_release_pull_request.py
    remote-gate-time 4.460 tests/test_release_units.py
    remote-gate-time 0.034 tests/test_run_records.py
    remote-gate-time 22.959 tests/test_sdlc.py
    remote-gate-time 3.081 tests/test_ship_rounds.py
    remote-gate-time 0.344 tests/test_spawn_git.py
    remote-gate-time 5.593 tests/test_supervisor.py
    remote-gate-time 16.337 tests/test_train_lifecycle.py
    remote-gate-time 29.513 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_modules.py::test_every_git_call_gets_git_env - AssertionError: a git argv not run where it is written: ['sdlc.py:2079']
    Remote gate red (red at gate (2): pytest): run 51904805545

### Call 62

Command:
    sed -n 2077,2081p scripts/sdlc.py
Exit: 0
Output:
        for stage in stages:
            words = [w for w in stage if w != "!" and not re.match(r"^\w+=", w)]
            if words[:1] == ["git"]:
                words = words[1:]
            if not words:

### Call 63

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_every_git_call_gets_git_env tests/test_acceptance.py -p no:randomly 2>&1 | tail -1
Exit: 0
Output:
    67 passed in 17.55s

### Call 64

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 605 2>&1 | grep -vE "^\.+ *\[|remote-gate-time" | tail -15
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/605-tests-moved-past-and-phrase-greps/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 65

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 605 > /tmp/605-check.log 2>&1; echo "exit $?"; grep -E "passed|failed|Remote gate|Validation" /tmp/605-check.log | tail -6
Exit: 0
Output:
    exit 0
    Remote gate run 51906911990 dispatched
    Remote gate passed: run 51906911990
    ✔ Validation passed
    ✔ Validation passed

### Call 66

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 605 > /tmp/605-check.log 2>&1
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: 26700264-5d86-4e2a-8566-83ed954a7d71
Task: mend
Replaced: 0dfd82d1072f6253

### Call 1

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 605
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/605-tests-moved-past-and-phrase-greps/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

