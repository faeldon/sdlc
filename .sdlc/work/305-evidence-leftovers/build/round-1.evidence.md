# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5572f82f-0089-42d4-b46a-8672e4ebe818
Task: build

### Call 1

Command:
    ls .sdlc/work/305-evidence-leftovers && cat .sdlc/work/305-evidence-leftovers/intent.md .sdlc/work/305-evidence-leftovers/spec.md && cat .sdlc/work/305-evidence-leftovers/plan.md; cat .sdlc/work/305-evidence-leftovers/decisions.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    - Ship's behaviour brief no longer asks for an echoed `exit:` line, and `EXIT_RE`,
      `EVIDENCE_EXIT_RE` and the readers that only they served are gone, with their pins in
      `tests/test_modules.py` updated, unless something still reads them, in which case the build says
      what and keeps them.
    - Every other evidence refusal reads as it does today, and each change has a test that fails
      without it.

    ## Approach

    - In `plugins/factory/scripts/evidence.py`, strip a leading `cd <own checkout> && ` from a citation
      when the session's commands ran there, before matching; keep 300's one-way placeholder rule.
    - Resolve symlinks in `_placeholders()` before comparing against the main checkout's path.
    - Edit `skills/ship/behaviour.md`, then remove the echoed-exit readers and their pins; grep for any
      other reader first.
    - **Moves O6:** a run stops only for evidence it can't trust.
    [31m[bat error][0m: '.sdlc/work/305-evidence-leftovers/spec.md': No such file or directory (os error 2)
    ?? .sdlc/work/305-evidence-leftovers/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py && cat plugins/factory/scripts/evidence.py; ls .sdlc/work/305-evidence-leftovers/runs
Exit: 0
Output:
    The record. After each run, `agent` reads every Bash call the session ran itself from its own
    `stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
    entries; a sub-agent's calls left out) into the reply's evidence record,
    `build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one
    `## Run <k>` section a run,
    appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.
    Each credential shape it holds (a private key block, a token, an `Authorization:<redacted>
    a `NAME=value` whose name holds a secret's word) is written as `<redacted>` (`SECRET_SHAPES`), in
    the command and in all of the output before the tail is cut; a record is committed, so a secret in
    it would be in history for good. Each version of the record is vouched for in the records ledger
    before it is written (`factory._vouch()`), and a record the script didn't write is never added to.

    The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    record's latest run of that exact command, runs of whitespace aside, an echoed exit
    (`; echo "exit: $?"`) dropped and a credential redacted as the record redacts it: one never run,
    one whose last run has no exit, and, for the builder and the resolver, one that exited non-zero, is
    ...
    </persisted-output>

### Call 3

Command:
    grep -rn "EXIT_RE\|EVIDENCE_EXIT_RE\|exit:" --include=*.py --include=*.md scripts plugins skills tests agents docs | grep -v "^.sdlc" | head -80
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 4

Command:
    grep -rn "EXIT_RE\|ECHO_EXIT" scripts plugins skills tests agents docs evals 2>/dev/null; grep -n "2026-12-05-6\|2026-12-07-29\|2026-12-07-32" -A12 .sdlc/work/inbox.md | head -80
Exit: 0
Output:
    514-
    515-## [2026-12-07-30] [idea] Offer a hold only when an open change's overlap is more than a shared file
    516-
    517-`start`'s `waits_on` proposes a hold (`edits <paths>`) whenever an open change's diff touches any file
    518-the intent or spec names: one shared file is enough, whatever the open change does there and however
    519-the file is named. On 2026-12-07 most holds came from it, and several overlaps were trivial: 299 was
    --
    548:## [2026-12-07-32] [bug] The evidence check refuses a cited cd into the session's own checkout that the session didn't need to run
    549-
    550-A behaviour reviewer cites its commands as `cd <path-to-clone>/.claude/worktrees/<change> && <command>`,
    551-though its session already ran from that worktree and so ran `<command>` alone. The evidence check
    552-reads the whole chain as one cited command the session never ran, and the mend repeats the same
    553-citation, so the reply needs a paid reask. Seen on 2026-12-07 in 301's landing review, after 300 made
    554-a `<path-to-clone>` inside a command match its own checkout's run: 300 matches the placeholder within
    555-a command, not a leading `cd` the session never needed. Treat a cited leading `cd <dir> && `, with
    556-`<dir>` the session's own checkout (written as a path or through `<path-to-clone>`), as satisfied
    557-when the session's commands ran from that directory, and judge the rest of the chain as cited; or
    558-have the behaviour brief cite commands as run, without a `cd` the session didn't run.
    559-Theme: factory
    560-Severity: low

### Call 5

Command:
    sed -n 1300,1440p scripts/sdlc.py; grep -n "exit" skills/ship/behaviour.md; sed -n 100,140p tests/factory_helpers.py
Exit: 0
Output:
                calls.append({"command": line.strip()[2:], "exit": 0, "why": None, "output": ""})
            elif calls and (m := factory.evidence.EXIT_RE.match(line)):
                calls[-1]["exit"] = int(m.group(1))
        return calls


    def _recorded(reply: Path, text: str | None = None) -> None:
        """A vouched evidence record for the reply at `reply`, in a change's folder, written by
        `write_evidence_record()` from the calls the reply says it ran (`said_calls()`), as `agent`
        writes one from a real session: a reply filed by hand is judged on its record, since 280
        judges no reply without one. A reply that owes no record is left as it is."""
        folder = next(p for p in reply.parents if p.parent.name == "work")
        record = factory.evidence.evidence_record(folder, reply)
        if record is None:
            return
        root = folder.parents[2]
        if record.is_file():
            record.unlink()
        text = reply.read_text(encoding="utf-8") if text is None else text
        factory.evidence.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))

### Call 6

Command:
    grep -rn '\["evidence"\]\|findings_evidence\|"evidence"' scripts skills plugins/factory/scripts | grep -v "^plugins/factory/scripts/evidence.py" | head -30; cat skills/ship/behaviour.md
Exit: 0
Output:
    Show each command before it runs. No rule in this skill covers these commands, on purpose: the
    person answers each one's prompt, as they do for the acceptance checks.

    Each failure against a requirement is an **Important** `[correctness]` finding, `open` or `fix` as
    any other, with `By: ship-behaviour`. Its `Evidence:` is the command and what it printed, and its
    `Class:` is what the requirement says should happen.

    The note says `Behaviour check: ran`, and the file ends with an `## Evidence` section. Each command
    there is a `$ ` line, then the tail of what it printed, then `exit: <n>`. `sdlc.py findings` reads
    that section as evidence, never as a finding, and reports a command without its `exit:`.

    When the spec names no path to run, or the person declines a command's prompt, the note says
    `Behaviour check: skipped, <why>`, said in Step 4 too.

    ## Step 4

    **What the path left behind.** Compare the two `git status --short` lists. Name each path the
    second shows that the first didn't, in the evidence and here. Propose removing it, or setting it
    apart: Step 6 passes a path set apart to `sdlc.py ship` as `--leave <path>`, and one the person
    keeps as `--add <path>`. Nothing the check wrote is committed unasked.

### Call 7

Command:
    grep -rln 'exit:' scripts skills plugins agents docs guide templates defaults evals tests README.md | head -40; echo ---; grep -rn 'exit:`\|`exit:\|exit: <n>' scripts skills plugins agents docs guide templates defaults README.md | grep -v "^plugins/factory/scripts/evidence.py"
Exit: 0
Output:
    tests/test_land.py
    tests/test_modules.py
    tests/prompts/land-reask-evidence.txt
    tests/prompts/land-mend-evidence.txt
    tests/fixtures/board/changes/012-draft-publish/build/round-1.md
    ---
    scripts/sdlc.py:1322:# its output, then `exit: <n>`, a note allowed after the code (`exit: 2 (hook refusal)`). Read as
    scripts/sdlc.py:1373:            "section holds no `$ <command>` with its `exit:`"
    scripts/sdlc.py:1380:    "exit"}` in order, and a problem for each `$` line with no `exit:` before the next or the
    scripts/sdlc.py:1389:            problems.append(f"{FINDINGS}: {EVIDENCE_HEADING}: `$ {command}` has no `exit:` line")
    skills/ship/behaviour.md:23:there is a `$ ` line, then the tail of what it printed, then `exit: <n>`. `sdlc.py findings` reads
    skills/ship/behaviour.md:24:that section as evidence, never as a finding, and reports a command without its `exit:`.
    plugins/factory/agents/resolver.md:59:exactly as you ran it, with no `exit:` line and no copied output. The script reads each command's
    plugins/factory/agents/reviewer-behaviour.md:101:source file). Write each with no `exit:` line and no copied output: the script reads each
    plugins/factory/scripts/landing.py:3747:    agent that wrote it can answer again (a behaviour check's missing `## Evidence` or `exit:`,
    plugins/factory/agents/builder.md:238:you say passed), each on a `$ ` line, written exactly as you ran it, with no `exit:` line and no
    plugins/factory/scripts/factory.py:486:> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.
    docs/REFERENCE.md:953:then `exit: <n>`, a note allowed after the code (`exit: 2 (hook refusal)`), the factory's one exit
    docs/REFERENCE.md:955:command without its `exit:`, or `Behaviour check: ran` with no command. A finding's `By:` line names
    templates/findings.md:18:> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

### Call 8

Command:
    sed -n 475,495p plugins/factory/scripts/factory.py; echo ---; sed -n 3735,3760p plugins/factory/scripts/landing.py; echo ---; sed -n 945,960p docs/REFERENCE.md; echo ---; cat templates/findings.md; echo ---; grep -n "exit" tests/test_findings.py | head -40
Exit: 0
Output:
    Class: <the kind of mistake, and whether it appears elsewhere>
    Disposition: <open|fix|fixed|recorded|wrong|intentional|minor>
    Fix: <the exact change, for fix; otherwise delete this line>
    Reason: <why, for wrong, intentional or minor; otherwise delete this line>
    ---
    240:def test_the_command_prints_the_trailer_and_exits_1_while_one_is_open(change, capsys) -> None:
    625:exit: 0
    631:exit: 0
    637:    its exit; `Behaviour check: ran` needs at least one."""
    644:         "exit": 0},
    645:        {"command": "python -m pytest -q", "exit": 0},
    651:    no_exit = EVIDENCE.replace("b\nexit: 0\n", "b\n", 1)
    652:    found = sdlc.findings_entries(_write(tmp_path / "c", ran + no_exit))
    653:    assert any("no `exit:`" in p for p in found["problems"]), found["problems"]
    662:def test_an_exit_with_a_note_is_evidence(tmp_path: Path) -> None:
    663:    """244 R11: ship reads an exit as the factory does: indented, or with a note after the code."""
    665:    noted = "\n## Evidence\n\n$ ./check.sh\nexit: 2 (hook refusal)\n\n$ true\n  exit: 0\n"
    669:        {"command": "./check.sh", "exit": 2},
    670:        {"command": "true", "exit": 0},
    799:        + "\n## Evidence\n\n$ true\nexit: 0\n",

### Call 9

Command:
    grep -rn "evidence\b\|evidence\"\]\|evidence'\]" scripts/*.py | grep -n "\[\"evidence\"\]\|\.get(\"evidence\")" ; sed -n 615,680p tests/test_findings.py; sed -n 1295,1312p tests/test_modules.py; grep -n "findings.md\|templates/" .sdlc/setup.json | head
Exit: 0
Output:
        report["ui"]["shots"] = []
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == name for t in node.targets
            ):
                return ast.literal_eval(node.value.args[0])
        raise AssertionError(f"{name} isn't assigned in {path.name}")


    def test_the_exit_rule_is_one_rule() -> None:
        """244 R11: core's `EVIDENCE_EXIT_RE` and the factory's `EXIT_RE` are one pattern, the code
        a group, a note after it allowed; the factory's lives in `evidence.py` (292 R7)."""
        want = r"^\s*exit:\s*(-?\d+)(?:\s.*)?$"
        assert _pattern(EVIDENCE_PY, "EXIT_RE") == want
        assert _pattern(SDLC_PY, "EVIDENCE_EXIT_RE") == want


    def _band_states() -> list[dict]:
        """Autopilot states the band's budgets read: calls of each kind (one repeated), and landed
    79:    "findings.md": "sha256:c95ac4fbe44e63ba",

### Call 10

Command:
    grep -n "def _placeholders" -A40 plugins/factory/scripts/factory.py; grep -n "def _own_folder" -A20 plugins/factory/scripts/factory.py
Exit: 0
Output:
    4459-    """`text` with each citation of the change's own folder by its bare number, `work/NNN`,
    4460-    `work/NNN/…` or the glob `work/NNN*`, written as its full name `work/NNN-slug`, which the
    4461-    repo's own scan accepts in a committed record. Another change's number, a longer one and a
    4462-    citation already followed by `-` are left as they are, as is `work/NNN*x`: the `*` is taken
    4463-    possessively, never backtracked off for the lookahead to pass on it."""
    4464-    number = name.split("-", 1)[0]
    4465-    return re.sub(rf"\bwork/{re.escape(number)}\*?+(?![\w-])", f"work/{name}", text)
    4466-
    4467-
    4468-# Each of `gate_jobs` slots is a lock on a file of its own in the git common dir, which every
    4469-# worktree shares and no `git status` shows; never `sdlc.py`'s `sdlc.lock`, which `new` claims
    4470-# numbers under. A lock held on an open descriptor, never a file whose existence is the lock, so
    4471-# the OS frees it when its gate ends, however it ends. The files stay. `sdlc.py gate`, the gate
    4472-# run by hand, takes the same slots through copies of these, pinned by `tests/test_hand_gate.py`.
    4473-SLOT_NAME = "sdlc-factory-gate-{}.lock"
    4474-SLOT_POLL = 0.25
    4475-
    4476-
    4477-def _slot_dir(root: Path) -> Path | None:
    4478-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")

### Call 11

Command:
    grep -n "def _all_checkouts" -A25 plugins/factory/scripts/factory.py; git log --all --oneline | grep -i "300-evidence" | head; 
Exit: 0
Output:
    628-
    629-def load_config(root: Path) -> tuple[dict, list[str]]:
    630-    """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
    631-    never quietly ignored: a reviewer spelled `secruity` would otherwise never run."""
    632-    light = DEFAULTS["light"]
    633-    cfg = {
    634-        "reviewers": list(DEFAULTS["reviewers"]),
    635-        "rounds": DEFAULTS["rounds"],
    636-        # `chosen`: whether `[light] reviewers` was set, so a Tier 2's default isn't applied over
    637-        # a host's own list (`light_reviewers()`).
    638-        "light": {
    639-            "reviewers": list(light["reviewers"]),
    640-            "rounds": light["rounds"],
    641-            "chosen": False,
    642-        },
    643-        "models": {},
    644-    }
    645-    cfg["mode"], warnings = _mode(root)
    646-    cfg["land"], land_warnings = _land(root)
    9d94d805 Close 300-evidence-path-placeholder

### Call 12

Command:
    git show 9d94d805 --stat | head; git show 9d94d805^2:.sdlc/work/300-evidence-path-placeholder/findings.md 2>/dev/null | grep -n -i -B3 -A12 symlink | head -50
Exit: 0
Output:
    commit 9d94d8053d5f0a55e5ad2b7eec046de946905435
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Mon Dec 7 20:36:42 2026 +0800

        Close 300-evidence-path-placeholder

        Its artifacts are in c097e4cb, and archived to https://github.com/faeldon/sdlc/issues/300.
        Closes #300

        Sdlc-Mode: factory

### Call 13

Command:
    git show c097e4cb:.sdlc/work/300-evidence-path-placeholder/findings.md | grep -n -i -B3 -A10 "symlink" | head -40
Exit: 0
Output:
    65-Reason: weighed low value: below the factory's filing bar
    66-By: docs
    67-
    68:## F6. [pre-existing] [correctness] `_placeholders()`, given a worktree, doesn't write the main checkout's path as `<path-to-clone>` when that path goes through a symlink.
    69-
    70:plugins/factory/scripts/factory.py:4298: `_placeholders()`, given a worktree, doesn't write the main checkout's path as `<path-to-clone>` when that path goes through a symlink. In a scratch repo the path through the link came out as `<tm
    71-
    72-Evidence: plugins/factory/scripts/factory.py:4298
    73-Class: behaviour review, round 2
    74-Disposition: recorded
    75-By: behaviour
    76-
    77-## F7. [pre-existing] [correctness] `_placeholders()` takes the main checkout's path from git, which gives the resolved form.
    78-
    79:plugins/factory/scripts/factory.py:4322: `_placeholders()` takes the main checkout's path from git, which gives the resolved form. A command that reaches the checkout through a symlink (a scratch repo under `/tmp` on macOS) isn't rewritt
    80-
    81-Evidence: plugins/factory/scripts/factory.py:4322
    82-Class: behaviour review, landing round 1
    83-Disposition: recorded
    84-By: behaviour

### Call 14

Command:
    grep -rn "_placeholders" tests | head -20
Exit: 0
Output:
    tests/test_evidence_record.py:336:    """R4: the record is written through `_own_folder()` and `_placeholders()`, so the repo's
    tests/test_sdlc.py:2057:def test_the_default_issue_template_uses_only_known_placeholders() -> None:
    tests/test_factory_gate.py:183:    filed = factory._placeholders(text, root)
    tests/test_factory_gate.py:198:    filed = factory._placeholders(text, root)
    tests/test_hand_gate.py:283:def test_the_placeholders_are_the_factorys(repo, monkeypatch) -> None:
    tests/test_hand_gate.py:310:    assert ours == factory._placeholders(text, tree)
    tests/test_land.py:4408:    """256: a stop's problems pass through `_placeholders()` before `runs/land-step.md` is
    tests/test_modules.py:375:EVIDENCE_REACHES = {"vouched", "_vouch", "_placeholders", "_own_folder"}
    tests/test_modules.py:800:    "factory_reading", "_gate_attempts", "_hand_placeholders", "_hand_login", "_hand_terms",

### Call 15

Command:
    sed -n 170,215p tests/test_factory_gate.py; sed -n 275,315p tests/test_hand_gate.py; grep -n "def _hand_placeholders" -A30 scripts/*.py
Exit: 0
Output:
        text = (
            f"{repo}/x and {tree}/y and {outside} and {tree.resolve().as_posix()}/z\n"
            f"{repo.resolve()}/w\n"
            f"{temp}/pytest-of-drafter/x, as drafter said, not /var{temp}/q or {temp}foo\n"
            "a fixture's work/"
            "046*, /Users/"
            "someone/x, /home/"
            "someone/x and ~/"
            "code/x\n"
            "built for Stale Widgets\n"
        )
        (repo / ".sdlc").mkdir(exist_ok=True)
        (repo / ".sdlc" / "terms.local").write_text("# kept out\n\\bstale widgets\\b\n")
        ours = sdlc.factory_records.placeholders(text, tree, sdlc._hand_main(tree))
        assert ours == factory._placeholders(text, tree)
        assert str(repo) not in ours and f"{sdlc.factory_records.HOME_MARK}/cache/venv" in ours
        assert "pytest-of-drafter" not in ours and "as drafter said" in ours
        assert "work/<046>*, /Users/<name>/x, /home/<name>/x and ~/<dir>/x" in ours
        assert "built for <term>\n" in ours and sdlc.factory_records.TERM_MARK == factory.TERM_MARK
        assert sdlc.factory_records.TERMS_FILE == factory.TERMS_FILE

### Call 16

Command:
    grep -n "def placeholders" -A30 scripts/factory_records.py; grep -n "def _hand_main" -A15 scripts/sdlc.py
Exit: 0
Output:
    1395-        text = re.sub(term, TERM_MARK, text, flags=re.IGNORECASE)
    1396-    return text
    1397-
    1398-
    3155:def _hand_main(root: Path) -> Path:
    3156-    """The main checkout, the first worktree `git worktree list` names, else `root`: what
    3157-    `factory_records.placeholders()` writes as the clone's root and reads the terms file from."""
    3158-    listed = _git(root, "worktree", "list", "--porcelain") or ""
    3159-    checkouts = [Path(line[len("worktree ") :]) for line in listed.splitlines()
    3160-                 if line.startswith("worktree ")]  # fmt: skip
    3161-    return checkouts[0] if checkouts else root
    3162-
    3163-
    3164-# The factory's gate slots, which a hand gate shares while `sdlc-factory` is enabled, so the two
    3165-# never run more gates at once than the base branch's `gate_jobs`: a lock on each of
    3166-# `sdlc-factory-gate-<k>.lock` in the git common dir, never `sdlc.lock`. Copies of `factory.py`'s
    3167-# (`SLOT_NAME`, `SLOT_POLL`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`, `_gate_jobs()`,
    3168-# `gate_slot()`, and for the machine's share `SDLC_CPUS` and `cpu_share()`), pinned to it by
    3169-# `tests/test_hand_gate.py`, the lock functions by behaviour. The wait's limit is the hand gate's
    3170-# own: the factory waits for as long as it takes.

### Call 17

Command:
    grep -n "cwd=" plugins/factory/scripts/factory.py | head -20; grep -n "evidence_problems(" plugins/factory/scripts/*.py
Exit: 0
Output:
    4793:            _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
    4797:        _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
    5961:            argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
    7232:            [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
    8697:            _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
    9059:                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
    9112:                        _sh(command), cwd=root, capture_output=True, encoding="utf-8",
    plugins/factory/scripts/evidence.py:21:The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    plugins/factory/scripts/evidence.py:79:# (`$ <command>`), checked against the session's own record of it (`evidence_problems()`, 244),
    plugins/factory/scripts/evidence.py:558:# The words each evidence problem is said in (`evidence_problems()`), which `mend_causes()` reads
    plugins/factory/scripts/evidence.py:590:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    plugins/factory/scripts/landing.py:2116:    `evidence_problems()`; empty when the builder says, with its evidence, that the fix was already
    plugins/factory/scripts/landing.py:2128:    if problems := factory.evidence.evidence_problems(root, folder, path, "builder"):
    plugins/factory/scripts/landing.py:3801:            found = factory.evidence.evidence_problems(root, folder, file, role)
    plugins/factory/scripts/run_state.py:217:        mendable["builder"] = factory.evidence.evidence_problems(root, folder, report, "builder")
    plugins/factory/scripts/run_state.py:222:                found = factory.evidence.evidence_problems(root, folder, reply, role)

### Call 18

Command:
    grep -n "def run_claude\|def _claude\|subprocess.Popen\|\[\"claude\"\|\"claude\"," plugins/factory/scripts/factory.py | head; grep -n "def _session\b\|def run_agent\|def _run_agent" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5948:def _claude(
    6901:    argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{agent_name(role)}"]
    7080:    argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{role}", "--model", AUTOPILOT_MODEL]
    8373:    argv = ["claude", "-p", seed_spec_prompt(main, folder, words, recheck)]
    8902:def _stop(proc: subprocess.Popen) -> None:
    9002:def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    9027:) -> tuple[subprocess.Popen | None, int | None]:
    9058:            proc = subprocess.Popen(

### Call 19

Command:
    sed -n 6895,6970p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # A round only answers wrote is recorded, so its review reads what they changed (257).
        if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
        sent = state.get("directing") or []
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
        # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
        if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
            out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)
        if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
            with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:

### Call 20

Command:
    grep -n "exit:" skills/ship/factory.md skills/status/SKILL.md skills/health/SKILL.md plugins/factory/agents/reviewer-behaviour.md; grep -rn "exit:" evals | head; grep -n "def find_change" -A15 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    skills/ship/factory.md:21:exit: what the agents say they ran. `build/round-<N>.gate.md`, where there is one, is the script's
    plugins/factory/agents/reviewer-behaviour.md:101:source file). Write each with no `exit:` line and no copied output: the script reads each
    skills/status/SKILL.md:36:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet --strict; echo "vet exit: $?"
    skills/health/SKILL.md:49:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet; echo "vet exit: $?"
    923:def find_change(root: Path, ident: str) -> tuple[Path | None, str | None]:
    924-    """The change folder this checkout's branch holds, or why not. A factory step works in the
    925-    change's own worktree (`change_root()` finds it from the main checkout), so its agents do."""
    926-    branch = current_branch(root)
    927-    if not names_change(branch, ident):
    928-        return None, (
    929-            f"run it from change {ident}'s own worktree, or from the main checkout once "
    930-            f"/sdlc:intent has made one: this checkout is on {branch or '?'!r}, and no worktree "
    931-            "has that change's NNN-slug branch"
    932-        )
    933-    rel = work_rel(root)
    934-    folder = root / rel / branch
    935-    if not (folder / "intent.md").is_file():
    936-        return None, f"{rel}/{branch}/intent.md doesn't exist on this branch"
    937-    return folder, None
    938-

### Call 21

Command:
    grep -n "^def \|^from\|^import\|path-to-clone" tests/test_evidence_record.py | head -80
Exit: 0
Output:
    954:                  script.format(f"<path-to-clone>/.claude/worktrees/{NAME}"),
    959:    for cited in (script.format("<path-to-clone>"), script.format(root)):
    961:    red = _parted(tmp_path, script.format("<path-to-clone>"), [{**by_tree, "exit": 1}])
    963:        f"build/round-1.md: `{script.format('<path-to-clone>')}`: its last run exited 1"
    966:    cited = "cd <path-to-clone> && uv run --group dev pytest -q tests/test_a.py"
    969:    assert _parted(tmp_path, "ls <path-to-clone>/build", [listed]) == []
    971:        found = _parted(tmp_path, script.format("<path-to-clone>"),
    976:def test_a_worktree_citation_borrows_no_other_checkouts_run(tmp_path) -> None:
    979:    still reads red; only a bare `<path-to-clone>` may also stand for this change's own worktree,
    984:    spelled = script.format(f"<path-to-clone>/.claude/worktrees/{NAME}")
    991:    gate = check.format(f"<path-to-clone>/.claude/worktrees/{NAME}")
    995:    for cited in (spelled, script.format("<path-to-clone>")):
    1000:    theirs = script.format("<path-to-clone>/.claude/worktrees/999-other")
    1004:def test_a_negated_pipefail_red_tells_only_the_last_stage(tmp_path) -> None:
    1029:def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
    1050:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    1068:def test_the_behaviour_brief_names_the_placeholder_form() -> None:
    1069:    """300: where the behaviour check's brief asks for `## Evidence`, it allows `<path-to-clone>`
    1074:    placeholder = "`<path-to-clone>` for the main checkout's path or your worktree's"
    1080:def test_the_mend_markers_are_the_evidence_wordings() -> None:

### Call 22

Command:
    sed -n 480,515p tests/test_evidence_record.py; sed -n 700,712p tests/test_evidence_record.py; sed -n 940,1004p tests/test_evidence_record.py; grep -n "^def _change" -A25 tests/factory_helpers.py
Exit: 0
Output:
    63-) -> Path:
    64-    root = tmp_path / "repo"
    65-    root.mkdir(parents=True)
    66-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    67-    if config is not None:
    68-        (root / ".sdlc").mkdir()
    69-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    70-    _git(root, "init", "-q", "-b", "main")
    71-    _git(root, "add", "-A")
    72-    _git(root, "commit", "-q", "-m", "init")
    73-    _git(root, "checkout", "-q", "-b", branch)
    74-    folder = root / ".sdlc" / "work" / NAME
    75-    folder.mkdir(parents=True)
    76-    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    77-    for artifact in ("spec.md", "plan.md"):
    78-        (folder / artifact).write_text(f"# 008 — {artifact}\n\nWritten.\n", encoding="utf-8")
    79-    return root
    80-
    81-
    82-def _run(capsys, fn, *args) -> tuple[int, dict]:

### Call 23

Command:
    sed -n 1004,1030p tests/test_evidence_record.py; sed -n 1,30p tests/test_evidence_record.py
Exit: 0
Output:
    import json
    from pathlib import Path

    import pytest
    from factory_helpers import NAME, _build_report, _change, _git, _run, factory, sdlc
    from test_prompts import Case, _reviewed
    from test_prompts import factory as prompted

    STREAM = Path(__file__).resolve().parent / "fixtures" / "stream-bash-calls.jsonl"
    SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "scripts"

    # ---------------------------------------------------------------- R1: the mend names its problems

    BUILDER = "build/round-1.md: `./check.sh` has no `exit:` line"
    BEHAVIOUR = "reviews/round-1/behaviour.md's `## Evidence` shows no command run (`$ <command>`)"
    OTHER = "reviews/round-1/verified.md: C2 answered twice"


    def test_the_evidence_mend_names_each_problem(tmp_path, monkeypatch) -> None:
        """R1: a builder mend, a behaviour mend and a behaviour land-mend each name every problem

### Call 24

Command:
    grep -n "^ABSENT" tests/test_evidence_record.py && uv run --group dev pytest -q tests/test_evidence_record.py -k "cd_" 2>&1 | tail -25
Exit: 0
Output:
        def test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied(tmp_path) -> None:
            """305: in a change's own worktree, a `cd` into it, spelled out, raw or as the bare
            `<path-to-clone>` (300's one-way rule), is satisfied; one into another change's worktree
            still has to have run."""
            tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
            for dir in (f"<path-to-clone>/.claude/worktrees/{NAME}", "<path-to-clone>", tree):
                cited = f"cd {dir} && {PYTEST}"
    >           assert _in_tree(tmp_path, cited, [_call(PYTEST, 0)]) == [], cited
    E           AssertionError: cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && uv run --group dev pytest -q tests/test_a.py
    E           assert ['build/round...never ran it'] == []
    E
    E             Left contains one more item: 'build/round-1.md: `cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && uv run --group dev pytest -q tests/test_a.py`: the session never ran it'
    E             Use -v to get more diff

    tests/test_evidence_record.py:1051: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_cd_into_the_session_s_own_checkout_is_satisfied
    FAILED tests/test_evidence_record.py::test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied
    2 failed, 1 passed, 39 deselected in 3.77s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "cd_" 2>&1 | tail -25
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 39 deselected in 3.52s

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py 2>&1 | tail -30
Exit: 0
Output:
                alias.name.split(".")[0]
                for node in ast.walk(tree)
                if isinstance(node, ast.Import | ast.ImportFrom)
                for alias in node.names
            } | {(n.module or "").split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
            assert not imported & {"subprocess", "importlib"}, imported
            assert not {"subprocess", "importlib"} & _named(tree), "the module names no process or loader"
            reached = _reached(tree, "factory")
    >       assert reached == EVIDENCE_REACHES, f"it reaches {sorted(reached - EVIDENCE_REACHES)}"
    E       AssertionError: it reaches ['CLONE_MARK']
    E       assert {'CLONE_MARK'...h', 'vouched'} == {'_own_folder...h', 'vouched'}
    E
    E         Extra items in the left set:
    E         'CLONE_MARK'
    E         Use -v to get more diff

    tests/test_modules.py:392: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_evidence_reaches_only_its_named_factory_names
    1 failed, 135 passed in 27.41s

### Call 27

Command:
    sed -n 150,200p tests/test_modules.py
Exit: 0
Output:
    }  # fmt: skip

    # 171 R7: `verdicts` and the records it writes, which the board's copies follow, stay.
    VERDICTS_NAMES = {
        "cmd_verdicts",
        "cli_verdicts",
        "stop_text",
        "early_lines",
        "step_text",
        "read_step",
        "_record_step",
        "STOPPED",
    }

    # script, module, what the script calls the module, what the module calls the script, R's names,
    # and the other modules bound to the script, whose `<script>.<name>` calls count as the script's.
    PAIRS = [
        pytest.param(
            SDLC_PY,
            CLOSING_PY,

### Call 28

Command:
    grep -n "CLONE_MARK = " plugins/factory/scripts/factory.py
Exit: 0
Output:
    393:CLONE_MARK = "<path-to-clone>"

### Call 29

Command:
    grep -rn "BARE_CLONE" tests plugins scripts | grep -v "^plugins/factory/scripts/evidence.py"
Exit: 0
Output:
    tests/test_modules.py:167:    "_command_key", "BARE_CLONE_RE", "_cloned", "HEREDOC_RE", "_still_open", "cited_commands",

### Call 30

Command:
    grep -n "^factory\b\|^from\|^import\|factory = " tests/test_modules.py | head
Exit: 0
Output:
    7:from __future__ import annotations
    9:import ast
    10:import importlib.util
    11:import json
    12:import re
    13:from pathlib import Path
    15:import pytest
    433:    assert assigned == ["factory = None"], assigned
    440:    factory = _load("factory_park_commands", FACTORY_PY)
    485:    assert assigned == ["factory = None"], assigned

### Call 31

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py 2>&1 | tail -5
Exit: 0
Output:
    tests/test_modules.py:326: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_evidence_lives_in_evidence - Assertion...
    FAILED tests/test_modules.py::test_the_named_code_lives_in_its_module[evidence]
    2 failed, 135 passed in 25.50s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "evidence_lives or named_code_lives_in_its_module and evidence" 2>&1 | grep -E "Error|assert" | head -20
Exit: 0
Output:
            assert module.exists(), f"{module.name} is missing"
    >       assert not in_script, f"{script.name} still defines {sorted(in_script)}"
    E       AssertionError: factory.py still defines ['MOVES_RE']
    E       assert not {'MOVES_RE'}
    tests/test_modules.py:326: AssertionError
            assert module.exists(), f"{module.name} is missing"
    >       assert not in_script, f"{script.name} still defines {sorted(in_script)}"
    E       AssertionError: factory.py still defines ['MOVES_RE']
    E       assert not {'MOVES_RE'}
    tests/test_modules.py:326: AssertionError

### Call 33

Command:
    perl -pi -e 's/\bMOVES_RE\b/CD_MOVES_RE/g' plugins/factory/scripts/evidence.py && perl -pi -e 's/"MOVES_RE"/"CD_MOVES_RE"/' tests/test_modules.py && grep -n "MOVES_RE" plugins/factory/scripts/evidence.py tests/test_modules.py && uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py 2>&1 | tail -2
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:318:CD_MOVES_RE = re.compile(r"(?:^|[;&|(\n])\s*(?:cd|pushd|popd)\b([^;&|)\n]*)")
    plugins/factory/scripts/evidence.py:351:    elsewhere with a `cd`, `pushd` or `popd` (`CD_MOVES_RE`). Conservative: a `cd` in a subshell, or
    plugins/factory/scripts/evidence.py:354:        not _home(m.group(1), own) for call in calls for m in CD_MOVES_RE.finditer(call["command"])
    tests/test_modules.py:167:    "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
    tests/test_modules.py:744:    "UNTESTABLE_RE", "CD_MOVES_RE", "TRAIN_RE", "WAITS_RE", "GATE_FAIL_RE", "ATTEMPT_VERDICT_RE",
    tests/test_modules.py:815:# `MOVES_RE` reads the direction doc's `**Moves O<n>:**`, never a landing's `MOVES:` line.
    tests/test_modules.py:816:UNRELATED = {("sdlc.py", "CD_MOVES_RE")}
    FAILED tests/test_modules.py::test_the_record_readers_live_in_factory_records
    1 failed, 136 passed in 17.85s

### Call 34

Command:
    git diff -U0 tests/test_modules.py | grep -n "MOVES"
Exit: 0
Output:
    7:+    "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
    10:-    "UNTESTABLE_RE", "MOVES_RE", "TRAIN_RE", "WAITS_RE", "GATE_FAIL_RE", "ATTEMPT_VERDICT_RE",
    11:+    "UNTESTABLE_RE", "CD_MOVES_RE", "TRAIN_RE", "WAITS_RE", "GATE_FAIL_RE", "ATTEMPT_VERDICT_RE",
    13:-UNRELATED = {("sdlc.py", "MOVES_RE")}
    14:+UNRELATED = {("sdlc.py", "CD_MOVES_RE")}

### Call 35

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py 2>&1 | tail -2; uv run --group dev ruff format plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    .................................................................        [100%]
    137 passed in 17.23s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 36

Command:
    sed -n 1,60p tests/test_hand_gate.py | grep -n "import\|def repo\|fixture\|^factory\|^sdlc" 
Exit: 0
Output:
    3:The record is the factory's shape (`build/round-<N>.gate.md`), copied rather than imported: each
    7:from __future__ import annotations
    9:import ast
    10:import hashlib
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import subprocess
    16:import sys
    17:import tempfile
    18:import time
    19:from pathlib import Path
    21:import pytest
    22:from factory_helpers import PRESSURE_SAMPLES
    28:    spec = importlib.util.spec_from_file_location(name, path)
    29:    mod = importlib.util.module_from_spec(spec)
    34:sdlc = _load("sdlc_hand_gate", ROOT / "scripts" / "sdlc.py")
    35:factory = _load("factory_hand_gate", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

### Call 37

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py -k "symlink or placeholders" 2>&1 | grep -E "^E|passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: assert '<tmp>/pytest...epo-other/w\n' == '<path-to-clo...epo-other/w\n'
    E
    E         - <path-to-clone>/x and <path-to-clone>/y and <path-to-clone>/.claude/worktrees/009-elsewhere/z, not <tmp>/pytest-of-<user>/pytest-2909/test_a_main_checkout_through_a0/link/rep
    E         + <tmp>/pytest-of-<user>/pytest-2909/test_a_main_checkout_through_a0/link/repo/x and <path-to-clone>/y and <path-to-clone>/z, not <tmp>/pytest-of-<user>/pytest-2909/test_a_main_checkout_through_a0/link/repo-other/w
    1 failed, 1 passed, 69 deselected in 1.18s

### Call 38

Command:
    sed -n 1366,1380p scripts/factory_records.py && uv run --group dev pytest -q tests/test_hand_gate.py -k "symlink or placeholders" 2>&1 | grep -E "^E|passed|failed" | head -12
Exit: 0
Output:
    def placeholders(text: str, root: Path, main: Path) -> str:
        """`text` with the main checkout's root (`main`, which the caller reads from git), then
        `root` when it lies elsewhere, written as `CLONE_MARK`, then the home directory as `HOME_MARK`
        and the temp directory as `TMP_MARK`: in that order, so a checkout under the home directory
        reads `<path-to-clone>/…`, never `<home>/…`, and a home under the temp directory `<home>/…`.
        Each path is matched as given and resolved (macOS prints `/private/var` for `/var`), and in
        its POSIX form too, only as a whole path: never inside a longer one. Then the login name,
        where no letter or digit borders it inside a path a mark begins, is `USER_MARK`, and never in
        prose. Last, each shape the repo's scan refuses is its placeholder (`DEFUSE`), and each local
        term `TERM_MARK`. A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the
        record is committed with the change, and a machine's layout never reaches its history."""
        for path, mark in (
            (main, CLONE_MARK),
    2 passed, 69 deselected in 1.30s

### Call 39

Command:
    uv run --group dev ruff format scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_hand_gate.py && uv run --group dev ruff check scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_hand_gate.py && uv run --group dev pytest -q -n 6 tests/test_modules.py tests/test_hand_gate.py tests/test_factory_gate.py tests/test_evidence_record.py tests/test_windows.py 2>&1 | tail -3
Exit: 1
Output:
    1376 |     prose. Last, each shape the repo's scan refuses is its placeholder (`DEFUSE`), and each local
    1377 |     term `TERM_MARK`. `main` is also matched as `root`'s own path reaches it (`_linked_main()`):
    1378 |     through a symlink, as given (305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the
         |                                                                                                     ^^^^^^^^^^
    1379 |     record is committed with the change, and a machine's layout never reaches its history."""
    1380 |     for path, mark in (
         |

    E501 Line too long (102 > 100)
       --> tests/test_hand_gate.py:285:101
        |
    283 | def test_a_main_checkout_through_a_symlink_is_marked(repo, monkeypatch) -> None:
    284 |     """305: given a worktree reached through a symlink, the main checkout's path through that
    285 |     link is `<path-to-clone>` too, as is its resolved path, in both copies; a path beside it isn't."""
        |                                                                                                     ^^
    286 |     monkeypatch.setenv("HOME", str(repo.parent / "home"))
    287 |     tree = repo / ".claude" / "worktrees" / "009-elsewhere"
        |

    Found 2 errors.

### Call 40

Command:
    uv run --group dev ruff check scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_hand_gate.py && uv run --group dev pytest -q -n 6 tests/test_modules.py tests/test_hand_gate.py tests/test_factory_gate.py tests/test_evidence_record.py tests/test_windows.py 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    ........................................................................ [ 85%]
    .............................................................            [100%]
    421 passed in 41.07s

### Call 41

Command:
    sed -n 785,810p tests/test_findings.py; grep -rn "has no \`exit:\`\|no \`exit:\`\|with its \`exit:\`" tests | grep -v test_evidence_record
Exit: 0
Output:
            + "\n## Evidence\n\n$ true\nexit: 0\n",
        )
        assert sdlc.cmd_ship_question(root, "001", False, False, [], []) == 0
        question = capsys.readouterr().out
        assert (
            "after the security review, without the UI review (no screenshots of this change)"
            in question
        )
        assert "behaviour check" not in question
    tests/test_factory_depth.py:276:EXEMPTIONS = ("owes no `exit:`", "owe no `exit:`", "unless it is a read", "needs no `exit:`")
    tests/test_findings.py:653:    assert any("no `exit:`" in p for p in found["problems"]), found["problems"]
    tests/test_board_browser.py:259:    assert unfolded[0].endswith("src/drafts.py` has no `exit:` line"), unfolded
    tests/test_prompts.py:281:                "reviews/round-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
    tests/test_prompts.py:304:                "reviews/round-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
    tests/test_prompts.py:313:    problems = ["reviews/land-1/behaviour.md: `npm test` has no `exit:` line"]
    tests/test_prompts.py:367:                "reviews/land-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
    tests/test_skills.py:1713:    assert "**End it with `## Evidence`:**" in builder and "no `exit:` line" in builder
    tests/prompts/land-reask-evidence.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the change was rebased onto main, with no conflict. Review its whole diff: `git diff f0f0f0f...HEAD`, from the co
    tests/prompts/land-mend-evidence.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the change was rebased onto main, with no conflict. Review its whole diff: `git diff f0f0f0f...HEAD`, from the com
    tests/prompts/mend-behaviour.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review round 1. The script can't accept your evidence: reviews/round-1/behaviour.md: `npm test` has no `exit:` line. Run each command named ag

### Call 42

Command:
    uv run --group dev pytest -q tests/test_findings.py -k "behaviour_evidence or older_exit" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: ['findings.md: ## Evidence: `$ python -c "import drafts; drafts.save(\'a\', \'b\'); print(drafts.reopen(\'a\'))"` has ...dings.md: its note says `Behaviour check: ran`, and its `## Evidence` section holds no `$ <comm
    E       assert ['findings.md... its `exit:`'] == []
    E
    E         Left contains 3 more items, first extra item: 'findings.md: ## Evidence: `$ python -c "import drafts; drafts.save(\'a\', \'b\'); print(drafts.reopen(\'a\'))"` has no `exit:` line'
    E         Use -v to get more diff
    E       AssertionError: ['findings.md: ## Evidence: `$ true` has no `exit:` line']
    E       assert ['findings.md...`exit:` line'] == []
    E
    E         Left contains one more item: 'findings.md: ## Evidence: `$ true` has no `exit:` line'
    E         Use -v to get more diff

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old_c = '''# The behaviour check's evidence, the file's last section: each `$ <command>` line, the tail of
    # its output, then `exit: <n>`, a note allowed after the code (`exit: 2 (hook refusal)`). Read as
    # evidence, never as a finding. The factory's `EXIT_RE` is the same pattern, pinned by
    # `tests/test_modules.py` (244 R11).
    EVIDENCE_HEADING = "## Evidence"
    EVIDENCE_EXIT_RE = re.compile(r"^\\s*exit:\\s*(-?\\d+)(?:\\s.*)?$")
    '''
    new_c = '''# The behaviour check's evidence, the file's last section: each `$ <command>` line, then the tail
    # of its output. Read as evidence, never as a finding; no `exit:` line is owed or read (305).
    EVIDENCE_HEADING = "## Evidence"
    '''
    assert old_c in s; s = s.replace(old_c, new_c)
    old_p = '''            "section holds no `$ <command>` with its `exit:`"'''
    new_p = '''            "section holds no `$ <command>`"'''
    assert old_p in s; s = s.replace(old_p, new_p)
    start = s.index("def findings_evidence(")
    end = s.index("def _finding_number(")
    s = s[:start] + '''def findings_evidence(text: str) -> tuple[list[dict], list[str]]:
        """The behaviour check's evidence in findings.md's `## Evidence` section, as `{"command"}` in
        order, each `$ ` line's, and no problem: what each printed is output, an `exit:` line an older
        file holds included (305). Fenced output is skipped, as everywhere in the file."""
        evidence: list[dict] = []
        inside = fenced = False
        for line in text.splitlines():
            if FENCE_RE.match(line):
                fenced = not fenced
                continue
            if fenced:
                continue
            if line.startswith("## "):
                inside = line.strip() == EVIDENCE_HEADING
            elif inside and line.startswith("$ "):
                evidence.append({"command": line[2:].strip()})
        return evidence, []


    ''' + s[end:]
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_findings.py 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............................................................            [100%]
    61 passed in 10.72s

### Call 44

Command:
    grep -rn "findings_evidence" scripts plugins tests
Exit: 0
Output:
    scripts/sdlc.py:1365:    out["evidence"], wrong = findings_evidence(text)
    scripts/sdlc.py:1375:def findings_evidence(text: str) -> tuple[list[dict], list[str]]:
    scripts/sdlc.py:1442:        # The behaviour check's evidence is read by `findings_evidence()`, never as a finding.

### Call 45

Command:
    sed -n 1363,1395p scripts/sdlc.py
Exit: 0
Output:
        """The behaviour check's evidence in findings.md's `## Evidence` section, as `{"command"}` in
        order, each `$ ` line's, and no problem: what each printed is output, an `exit:` line an older
        file holds included (305). Fenced output is skipped, as everywhere in the file."""
        evidence: list[dict] = []
        inside = fenced = False
        for line in text.splitlines():
            if FENCE_RE.match(line):
                fenced = not fenced
                continue
            if fenced:
                continue
            if line.startswith("## "):
                inside = line.strip() == EVIDENCE_HEADING
            elif inside and line.startswith("$ "):
                evidence.append({"command": line[2:].strip()})
        return evidence, []


    def _finding_number(ident: str) -> int | None:
        """`F5` → 5; None for anything else."""

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    for a, b in [
     ('    out["evidence"], wrong = findings_evidence(text)\n    out["problems"] += wrong\n', '    out["evidence"] = findings_evidence(text)\n'),
     ('def findings_evidence(text: str) -> tuple[list[dict], list[str]]:', 'def findings_evidence(text: str) -> list[dict]:'),
     ("    order, each `$ ` line's, and no problem: what each printed is output, an `exit:` line an older\n    file holds included (305).", "    order, each `$ ` line's: what each printed is output, an `exit:` line an older file holds\n    included (305)."),
     ('    return evidence, []\n', '    return evidence\n'),
    ]:
        assert s.count(a) == 1, a; s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_findings.py 2>&1 | tail -1
Exit: 0
Output:
    61 passed in 13.89s

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    a = s.index("def test_the_exit_rule_is_one_rule()")
    b = s.index("def _band_states()")
    print(s[a:b])
    s = s[:a] + s[b:]
    p.write_text(s, newline="\n")
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    old = """# An `exit: <n>` line, as an echoed exit prints it (`ECHO_EXIT_RE`): a note may follow the code
    # after a space, and an `exit:` with no code is no exit (232). `sdlc.py`'s `EVIDENCE_EXIT_RE` is
    # the same pattern, pinned by `tests/test_modules.py` (244 R11).
    """
    new = """# An `exit: <n>` line, as an echoed exit prints it (`ECHO_EXIT_RE`): a note may follow the code
    # after a space, and an `exit:` with no code is no exit (232). No prompt asks for one any more, but
    # `session_calls()` still reads a session's own echoed exit by it: without it, `X; echo "exit: $?"`
    # reads exit 0 whatever `X` did (305).
    """
    assert old in s; s = s.replace(old, new)
    p.write_text(s, newline="\n")
    EOF
    grep -n "_pattern(" tests/test_modules.py | head
Exit: 0
Output:
    def test_the_exit_rule_is_one_rule() -> None:
        """244 R11: core's `EVIDENCE_EXIT_RE` and the factory's `EXIT_RE` are one pattern, the code
        a group, a note after it allowed; the factory's lives in `evidence.py` (292 R7)."""
        want = r"^\s*exit:\s*(-?\d+)(?:\s.*)?$"
        assert _pattern(EVIDENCE_PY, "EXIT_RE") == want
        assert _pattern(SDLC_PY, "EVIDENCE_EXIT_RE") == want



    1293:def _pattern(path: Path, name: str) -> str:

### Call 48

Command:
    grep -n "_pattern\b\|_pattern(" tests/test_modules.py; sed -n 1285,1305p tests/test_modules.py
Exit: 0
Output:
        assert mod._preview_cut(forty + "\n", None) == forty + "\n"
        cut = mod._preview_cut(forty + "\nline 41", "a/b.md")
        assert cut == forty + "\n… 1 more line in a/b.md"
        cut = mod._preview_cut(forty + "\nline 41\nline 42", None)
        assert cut == forty + "\n… 2 more lines, shown above"


    def _pattern(path: Path, name: str) -> str:
        """The pattern string `name = re.compile(r"…")` compiles in `path`'s source."""
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == name for t in node.targets
            ):
                return ast.literal_eval(node.value.args[0])
        raise AssertionError(f"{name} isn't assigned in {path.name}")


    def test_the_evidence_clone_mark_is_the_factorys() -> None:
        """305: the bare mark the evidence check reads a session's own checkout by is the one

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    a = s.index("def _pattern(path: Path, name: str) -> str:")
    b = s.index("def test_the_evidence_clone_mark_is_the_factorys()")
    s = s[:a] + s[b:]
    p.write_text(s, newline="\n")
    EOF
    grep -n "SDLC_PY\b" tests/test_modules.py | head -3; uv run --group dev ruff check tests/test_modules.py scripts/sdlc.py plugins/factory/scripts/evidence.py && uv run --group dev ruff format --check tests/ scripts/ plugins/
Exit: 0
Output:
    20:SDLC_PY = ROOT / "scripts" / "sdlc.py"
    200:        SDLC_PY,
    312:        pytest.param(SDLC_PY, CLOSING_PY, CLOSING_NAMES, id="closing"),
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    194 files already formatted
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 50

Command:
    grep -rn "A behaviour check that ran ends the file" tests scripts plugins | head; grep -n "the tail of its output, then" tests/*.py | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:485:> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    edits = {
     "skills/ship/behaviour.md": [(
    """The note says `Behaviour check: ran`, and the file ends with an `## Evidence` section. Each command
    there is a `$ ` line, then the tail of what it printed, then `exit: <n>`. `sdlc.py findings` reads
    that section as evidence, never as a finding, and reports a command without its `exit:`.
    """,
    """The note says `Behaviour check: ran`, and the file ends with an `## Evidence` section. Each command
    there is a `$ ` line, then the tail of what it printed, with no `exit:` line. `sdlc.py findings`
    reads that section as evidence, never as a finding, and reports one with no `$ ` line.
    """)],
     "templates/findings.md": [(
    "> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.\n",
    "> `## Evidence` section: each command on a `$ ` line, then the tail of its output.\n")],
     "plugins/factory/scripts/factory.py": [(
    "> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.\n",
    "> `## Evidence` section: each command on a `$ ` line, then the tail of its output.\n")],
     "docs/REFERENCE.md": [(
    """ends the file with an `## Evidence` section: each command on a `$ ` line, the tail of its output,
    then `exit: <n>`, a note allowed after the code (`exit: 2 (hook refusal)`), the factory's one exit
    rule. `sdlc.py findings` reads it as evidence, never as a finding, and reports a
    command without its `exit:`, or `Behaviour check: ran` with no command.""",
    """ends the file with an `## Evidence` section: each command on a `$ ` line, then the tail of its
    output, with no `exit:` line. `sdlc.py findings` reads it as evidence, never as a finding, and
    reports `Behaviour check: ran` with no command.""")],
     "plugins/factory/scripts/landing.py": [(
    "agent that wrote it can answer again (a behaviour check's missing `## Evidence` or `exit:`,",
    "agent that wrote it can answer again (a behaviour check's evidence the script can't accept,")],
    }
    for f, pairs in edits.items():
        p = Path(f); s = p.read_text()
        for a, b in pairs:
            assert s.count(a) == 1, (f, a); s = s.replace(a, b)
        p.write_text(s, newline="\n")
    EOF
    sed -n 3744,3750p plugins/factory/scripts/landing.py
Exit: 0
Output:
        `review` for the `missing` reviewers (behaviour alone after a clean rebase, every reviewer at
        the run's depth after a resolved conflict or a fix the person asked for, `fixed`), `arbitrate`
        when one asks for changes, `pass` when none is kept, `mend` when every problem is one the
        agent that wrote it can answer again (a behaviour check's evidence the script can't accept,
        a reply with no verdict read, its lines disagreeing or none at all (301), the arbiter's
        unread answers), with the roles in `mend`, each once a landing round (`land_mended()`),
        `reask` once a role's mend is used, with the roles to ask afresh in `reask`, each once a

### Call 52

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -20
Exit: 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "1.13.0",
        "plugin": "1.13.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/305-evidence-leftovers/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/305-evidence-leftovers/guide/review.md"
        },

### Call 53

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | grep -n -i "findings" ; grep -rn "setup.json\|def test.*drift" tests/test_defaults.py | head -5
Exit: 0
Output:
    tests/test_defaults.py:358:    """`.sdlc/setup.json` holds the defaults this repo was last set up from. A change that edits
    tests/test_defaults.py:362:    assert found["base"] == "manifest", f".sdlc/setup.json is missing or won't parse: run {RECORD}"
    tests/test_defaults.py:375:def test_drift_lines_name_each_fix() -> None:

### Call 54

Command:
    sed -n 355,375p tests/test_defaults.py; uv run --group dev pytest -q tests/test_defaults.py 2>&1 | tail -3
Exit: 0
Output:
        `defaults/` and doesn't rerun `record` leaves drift for a later change to trip over at close;
        after a fresh record, `drift` reports nothing at all."""
        found = sdlc.drift(ROOT)
        assert found["base"] == "manifest", f".sdlc/setup.json is missing or won't parse: run {RECORD}"
        lines, needs_record = _drift_lines(found)
        advice = (
            f"; for each `record` line, bring .sdlc/ in step with defaults/, then run {RECORD} from "
            "this checkout"
            if needs_record
            else ""
        )
        assert not lines, (
            "this repo's setup has drifted from defaults/" + advice + "\n  " + "\n  ".join(lines)
        )


    def test_drift_lines_name_each_fix() -> None:
    ........................................................................ [ 55%]
    .........................................................                [100%]
    129 passed in 1.43s

### Call 55

Command:
    uv run --quiet --script scripts/sdlc.py record >/dev/null && git diff --stat .sdlc/setup.json && git diff .sdlc/setup.json
Exit: 0
Output:
     .sdlc/setup.json | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 743e718a..39ea6733 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -76,7 +76,7 @@
         "changelog.md": "sha256:48b581908d580275",
         "checks.md": "sha256:d7b045649f757c81",
         "direction.md": "sha256:c5ad891b8c064f84",
    -    "findings.md": "sha256:c95ac4fbe44e63ba",
    +    "findings.md": "sha256:3184b40a834fcc2f",
         "inbox.md": "sha256:77c328fccf86dfd3",
         "intent.md": "sha256:bfb0464c4b5e5f71",
         "issue.md": "sha256:8244f74828b145b1",

### Call 56

Command:
    uv run --group dev pytest -q -n 6 tests/test_findings.py tests/test_skills.py tests/test_defaults.py tests/test_modules.py tests/test_evidence_record.py tests/test_hand_gate.py tests/test_factory_gate.py tests/test_prompts.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_windows.py tests/test_factory_depth.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 99%]
    ......                                                                   [100%]
    1302 passed in 48.15s

### Call 57

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 305
Exit: 1
Output:
    305-evidence-leftovers: waiting for a gate slot (1 of 1 in use)
    E501 Line too long (101 > 100)
       --> tests/test_findings.py:641:101
        |
    639 |     assert [e["id"] for e in found["entries"]] == ["F1", "F2", "F3", "F4"]
    640 |     assert found["evidence"] == [
    641 |         {"command": "python -c \"import drafts; drafts.save('a', 'b'); print(drafts.reopen('a'))\""},
        |                                                                                                     ^
    642 |         {"command": "python -m pytest -q"},
    643 |     ]  # fmt: skip
        |

    Found 1 error.

### Call 58

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    376 files already formatted

### Call 59

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 305
Exit: 0
Output:
    305-evidence-leftovers: waiting for a gate slot (1 of 1 in use)
    Command did not complete within its 600s timeout and was moved to the background (ID: b3z73rblv). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-305-evidence-leftovers/5572f82f-

### Call 60

Command:
    uv run --group dev pytest -q -n 6 tests/test_findings.py tests/test_skills.py tests/test_defaults.py tests/test_modules.py tests/test_evidence_record.py tests/test_hand_gate.py tests/test_factory_gate.py tests/test_prompts.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_windows.py tests/test_factory_depth.py tests/test_land.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 15%]
    ........................................................................ [ 20%]
    ........................................................................ [ 25%]
    ........................................................................ [ 30%]
    ........................................................................ [ 35%]
    ........................................................................ [ 40%]
    ........................................................................ [ 45%]
    ........................................................................ [ 50%]
    ........................................................................ [ 55%]
    ........................................................................ [ 60%]
    ........................................................................ [ 65%]
    ........................................................................ [ 70%]
    ........................................................................ [ 75%]
    ........................................................................ [ 80%]
    ........................................................................ [ 85%]
    ........................................................................ [ 90%]
    ........................................................................ [ 95%]
    ........................................................................ [100%]
    1440 passed in 246.51s (0:04:06)

### Call 61

Command:
    pgrep -fl "factory.py check 305" ; pkill -f "factory.py check 305"; pgrep -fl "factory.py check 305" || echo stopped
Exit: 0
Output:
    10802 /bin/zsh -c source <home>/.claude/shell-snapshots/snapshot-zsh-1796650090623-ffx6vk.sh 2>/dev/null || true && \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_QUOTES NO_EQUALS 2>/dev
    10804 uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 305
    10806 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python <path-to-clone>/plugins/factory/scripts/factory.py check 305
    stopped

## Run 2

Session: 5572f82f-0089-42d4-b46a-8672e4ebe818
Task: fix

### Call 1

Command:
    grep -v "^\s*$" .sdlc/work/305-evidence-leftovers/build/round-1.gate.md | grep -E "FAILED|Error|assert|^E " | head -30
Exit: 0
Output:
                assert any(c["column"] == "needs-you" for c in long), "a stopped card with long problems"
                assert any(
                assert any(c["column"] == "landing" for c in landing), "a landing under way, tracked"
                assert any(c.get("pending") and c["column"] == "needs-you" for c in factory_cards)
                assert any(
                assert any(
                assert gates == {"PASS", "FAIL"}, "a green and a red gate badge"
                assert any(c["problems"] for c in cards.values()), "a file that won't read"
                assert max(reasons) >= 2, "a run stopped early, with reasons to fold"
        >       assert any(
        E       AssertionError: a card with long problems
        E       assert False
        tests/test_board.py:1794: AssertionError
                assert card.get_attribute("class").split() == ["card", "needs-you"]
                assert card.locator(".flag").count() == 0
        >       assert page.evaluate(RED_LINES, name) == [["needs", "needs you: fix its 2 problems"]]
        E       AssertionError: assert [['needs', 'n...s 1 problem']] == [['needs', 'n... 2 problems']]
        tests/test_board_browser.py:251: AssertionError
        FAILED tests/test_board.py::test_the_board_fixture_shows_every_card_state - A...
        FAILED tests/test_board_browser.py::test_a_cards_problems_fold_under_it - Ass...

### Call 2

Command:
    sed -n 1790,1800p tests/test_board.py; sed -n 235,262p tests/test_board_browser.py; grep -rln "Behaviour check: ran" tests/fixtures/board
Exit: 0
Output:
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        name = "011-draft-preview"
        card = page.locator(f'.card[data-change="{name}"]')
        card.wait_for()
        assert card.get_attribute("class").split() == ["card", "needs-you"]
        assert card.locator(".flag").count() == 0
        assert page.evaluate(RED_LINES, name) == [["needs", "needs you: fix its 2 problems"]]

        fold = page.locator(f'details.fold[data-fold="{name}"]')
        assert fold.get_attribute("open") is None
        assert fold.locator("summary").inner_text().strip() == "2 problems"
        fold.locator("summary").click()
        unfolded = page.evaluate(UNFOLDED, name)
        assert len(unfolded) == 2 and unfolded[0].startswith("findings.md: ## Evidence: `$ uv run")
        assert unfolded[0].endswith("src/drafts.py` has no `exit:` line"), unfolded
        assert unfolded[1].startswith("reviews/round-1/code.md holds no VERDICT"), unfolded
        cut = fold.locator("code[title]").first
        assert cut.inner_text().endswith("…") and len(cut.inner_text()) < 48

### Call 3

Command:
    ls tests/fixtures/board/changes/011-draft-preview/; cat tests/fixtures/board/changes/011-draft-preview/findings.md; grep -rn "011-draft-preview\|has no .exit" tests/test_board.py tests/fixtures/board/*.py 2>/dev/null | head
Exit: 0
Output:
    build
    findings.md
    intent.md
    reviews
    runs
    # Findings

    > The review of the change: each finding, and what was done about it.

    ## Evidence

    $ uv run --group dev pytest -q tests/test_preview.py && git diff --stat -- src/preview.py src/render.py src/drafts.py
    (eval):1: no matches found: tests/fixtures/board/*.py

### Call 4

Command:
    grep -n "problems.append\|problems += \|wrong.append" scripts/sdlc.py | sed -n 1,200p | awk -F: '$1>1395 && $1<1560'
Exit: 0
Output:
    1458:            problems.append(f"{FINDINGS}: {heading!r} isn't `## F<n>. [rank] [pass] title`")
    1464:            wrong.append("its id is used twice")
    1467:            wrong.append(f"rank must be one of {'|'.join(FINDING_RANKS)}, got {rank!r}")
    1469:            wrong.append(f"pass must be one of {'|'.join(FINDING_PASSES)}, got {pass_!r}")
    1472:                wrong.append(f"no `{key}:` line")
    1474:            wrong.append(
    1478:            wrong.append(f"`{disposition}` with no `Reason:` line")
    1480:            wrong.append("`fix` with no `Fix:` line saying the change")
    1482:            wrong.append("a pre-existing finding is filed as a bug, never `fix`")
    1484:            wrong.append(f"By must be one of {'|'.join(FINDING_BY)}, got {fields['By']!r}")
    1486:            problems += [f"{FINDINGS}: {ident}: {w}" for w in wrong]

### Call 5

Command:
    sed -n 1450,1486p scripts/sdlc.py
Exit: 0
Output:
                wrong.append(f"rank must be one of {'|'.join(FINDING_RANKS)}, got {rank!r}")
            if pass_ not in FINDING_PASSES:
                wrong.append(f"pass must be one of {'|'.join(FINDING_PASSES)}, got {pass_!r}")
            for key in ("Evidence", "Class"):
                if not fields.get(key):
                    wrong.append(f"no `{key}:` line")
            if disposition not in DISPOSITIONS:
                wrong.append(
                    f"Disposition must be one of {'|'.join(DISPOSITIONS)}, got {disposition!r}"
                )
            elif disposition in DISMISSALS and not fields.get("Reason"):
                wrong.append(f"`{disposition}` with no `Reason:` line")
            elif disposition == "fix" and not fields.get("Fix"):
                wrong.append("`fix` with no `Fix:` line saying the change")
            elif disposition == "fix" and rank == "pre-existing":
                wrong.append("a pre-existing finding is filed as a bug, never `fix`")
            if "By" in fields and fields["By"] not in FINDING_BY:
                wrong.append(f"By must be one of {'|'.join(FINDING_BY)}, got {fields['By']!r}")
            if wrong:
                problems += [f"{FINDINGS}: {ident}: {w}" for w in wrong]

### Call 6

Command:
    grep -rn "011-draft-preview\|draft-preview" tests --include=*.py | grep -v "^tests/fixtures" | head; grep -rln "has no \`exit:\` line" tests/fixtures docs evals 2>/dev/null
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 7

Command:
    grep -rn "draft-preview" tests/*.py | head; grep -rl 'no `exit:` line' tests/fixtures docs evals
Exit: 0
Output:
    tests/test_board_browser.py:246:    name = "011-draft-preview"
    docs/REFERENCE.md

### Call 8

Command:
    grep -n 'no `exit:` line' docs/REFERENCE.md
Exit: 0
Output:
    953:output, with no `exit:` line. `sdlc.py findings` reads it as evidence, never as a finding, and

### Call 9

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_board_browser.py::test_a_cards_problems_fold_under_it
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 74.91s (0:01:14)

### Call 10

Command:
    uv run --group dev pytest -q -n 6 tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..........s..s..........................s..sss.ss....s.s............s... [ 16%]
    ...........................s...............................ss..........s [ 33%]
    ssssss...........s.s..s..s.s...........s..s.........s................... [ 50%]
    ........................................................................ [ 66%]
    ........................................................................ [ 83%]
    .......................................................................  [100%]
    402 passed, 29 skipped in 75.19s (0:01:15)

### Call 11

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    381 files already formatted

