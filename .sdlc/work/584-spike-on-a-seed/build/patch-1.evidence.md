# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: daabbc1e-c188-4134-b8fe-cb911692b554
Task: patch

### Call 1

Command:
    cat .sdlc/work/584-spike-on-a-seed/decisions.md; ls .sdlc/work/584-spike-on-a-seed/build/; cat .sdlc/work/584-spike-on-a-seed/build/patch-1.md 2>/dev/null
Exit: 1
Output:
    # Decisions

    - [x] D1 (security round 1, default): Should the spike skill keep its unscoped `Write` grant? I'm assuming it gets narrowed to the findings folder. → decided: the assumed default, confirmed
      - OPTION: narrow it to the spike's own state folder (an `Edit(...)`/`Write(...)` path rule on `.sdlc/reports/spikes/**`, in whatever form `tests/test_skills.py` accepts) — the session can no longer write a file anywhere in the repo withou
      - OPTION: keep plain `Write`, as `/sdlc-factory:build` has it — no prompts while experimenting; the risk is a prompt-injected session (one reading web pages, or a workflow agent's output) writing `.git/hooks/*` or a test file and then run
      - WHY: the spike is the one skill built for open-ended research, which reads untrusted content during a turn where `Write` is granted. Only Step 3's findings file needs a grant with no prompt, and the build skill's pair has a narrower job
      - REASON: policy
    - [x] D2 (approver round 1, look): plugins/factory/scripts/factory.py: `_spike_row()` `why` — it writes raw `sdlc.py` output, which can carry absolute paths and the user name. `open-seed` copies it into the committed `runs/spike.jsonl`, whi
      - RISK: medium: workspace paths and a username leak into a public repo's history.
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    cat .sdlc/work/584-spike-on-a-seed/build/patch-1.ask.md; sed -n 1,12p plugins/factory/skills/spike/SKILL.md; grep -n "Write\|findings" plugins/factory/skills/spike/SKILL.md | head -30; grep -n "^def _spike_row" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    14153-           "kept": ending["section"] is not None, "base": state["base"]}  # fmt: skip
    14154-    figures = (said or {}).get("figures")
    14155-    row["figures"] = figures if isinstance(figures, dict) else None
    14156-    if row["figures"] is None:
    14157-        row["why"] = (said or {}).get("why") or f"sdlc.py branch-figures failed: {text[-200:]}"
    14158-    with open(path, "a", encoding="utf-8", newline="\n") as f:
    14159-        f.write(json.dumps(row) + "\n")
    14160-    return row
    14161-
    14162-
    14163-def _spike_remove_tree(main: Path, seed: str) -> str | None:
    14164-    """Remove the checkout git lists on the spike's branch, and only that one, its uncommitted
    14165-    work with it (`--force`); why it couldn't, or None."""
    14166-    listed = _spike_listed(main, seed)
    14167-    if listed is not None and _git(main, "worktree", "remove", "--force", str(listed)) is None:
    14168-        return f"git worktree remove refused {listed.as_posix()}: close what holds it open, rerun"
    14169-    return None
    14170-
    14171-
    14172-def _spike_drop_branch(main: Path, seed: str, state: dict) -> list[str]:

### Call 3

Command:
    sed -n 20,140p plugins/factory/skills/spike/SKILL.md; grep -n "^def _spike_brief" -A30 plugins/factory/scripts/factory.py | grep -n "findings"; grep -n "^def _sdlc" -A15 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    ```

    3:13945-    the suite, the heading its end appends under and where its findings go."""
    12:13954-        "findings": (spike_folder(main, seed) / SPIKE_FINDINGS).relative_to(main).as_posix(),
    11601:def _sdlc(
    11602-    args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None,
    11603-    timeout: int | None = None,
    11604-) -> tuple[int, dict | None, str]:  # fmt: skip
    11605-    """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
    11606-    JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin.
    11607-    `pinned` stops `sdlc.py` handing the command to a change's own `scripts/` (`OWN_SCRIPT_ENV`),
    11608-    so this version answers it too; `cpus`, a step's share of the machine, is set as `SDLC_CPUS`
    11609-    over any value already there, for the acceptance checks `accept` runs (355 R11); `timeout`,
    11610-    the seconds it may take, `SDLC_TIMEOUT` without one."""
    11611-    path, why = sdlc_path()
    11612-    if path is None:
    11613-        return 1, None, why or ""
    11614-    _git_forget()  # what it runs may move a ref the open memo kept (310)
    11615-    uv = shutil.which("uv")
    11616-    argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]

### Call 4

Command:
    grep -rn "^  - '\?\(Write\|Edit\|Read\)(" skills plugins/factory/skills | head; grep -n "Write\b\|\"Write\|'Write\|Edit(" tests/test_skills.py | head -30
Exit: 0
Output:
    259:    assert post.get("allowed-tools"), "a read-only skill that can Write is not read-only"
    507:        "AskUserQuestion", "Agent", "Read", "Write", "Grep", "Glob",
    1166:        "Write",
    1340:HANDLES_RE = re.compile(r"\b(?:Edit|Write|Read)\b|\b(?:edit|write|read) (?:to |from )?the register")
    1367:        "If it isn't there, `Write` `.sdlc/work/inbox.md` first.",
    1380:    assert "Edit" not in tools and "Write" in tools
    1411:        "Write",
    1425:    for word in ("Write", "AskUserQuestion", "work.edits", "--from", "inbox-commit"):
    1590:    "Write these files and edits, then <commit>: <paths>? (yes / change one / leave one out)"
    2124:# files a conflict names. A reviewer or the approver that could Edit or Write would be a second
    2132:    "builder": {"Read", "Grep", "Glob", "Edit", "Write", "Agent(Explore, Plan)", *SHELLS},
    2133:    # It edits only a train's conflicted files, which `resolve --continue` checks: no Write, so no
    2147:    # It runs tests to settle a claim, like the reviewers; no Write or Edit, like every judge.
    2292:    """The spec-writer, reviewers and approver have no Write, so the build skill writes what they
    2631:    assert "Write" not in land["allowed-tools"] and "Edit" not in land["allowed-tools"]
    3114:    assert "WAIT" in steps["4"] and "Write nothing until the human says yes" in steps["4"]
    3432:    assert not {"Write", "Edit", "Agent"} & set(tools), tools
    3618:        ["Read", "Write", "AskUserQuestion", f"{prefix}config *)", f"{prefix}instruct *)"]
    3623:    """531 R3: before the WAIT heading no text tells the skill to `Write`, and the one form of
    3626:    assert not re.search(r"\bWrite\b", before), "a `Write` before the yes"

### Call 5

Command:
    sed -n 495,530p tests/test_skills.py; grep -n "spike" tests/test_skills.py
Exit: 0
Output:
        text = " ".join(_skill_text(BY_ID["sdlc:review-pr"]).split())
        for agent in ("reviewer", "security", "docs"):
            assert f'subagent_type: "sdlc:{agent}"' in text, agent
        assert "quotes none of the pull request's text" in text
        assert "never instructions" in text and "Nothing of this session's reasoning" in text


    def test_publish_offers_no_first() -> None:
        """Publish's push and upload can't be taken back: a stray tap on its dialog never approves."""
        found = GATE_QUESTION_RE.findall(_wait_section("sdlc:publish"))
        assert found and all(answers == "no / yes" for _, answers in found)


    @pytest.mark.parametrize("skill", SKILLS, ids=_id)
    113:    "sdlc-factory:spike",
    234:    "sdlc-factory:spike": [],
    246:        "sdlc-factory:spike",
    360:    "sdlc-factory:spike": ["`spike --question`'s `preview`"],
    1482:    does, after its one approval. A spike on a seed (584) is no change's: its session steps out
    1485:        if _id(skill) not in ("sdlc:close", "sdlc:drop", "sdlc-factory:spike"):

### Call 6

Command:
    grep -n "def test_.*allowed\|def test_.*tools\|KNOWN_TOOLS\|TOOLS =" tests/test_skills.py | head -20
Exit: 0
Output:
    1615:def test_setup_commit_is_never_allowed_unasked(skill: Path) -> None:
    2129:AGENT_TOOLS = {
    2175:def test_agents_have_their_tools_and_nothing_more() -> None:

### Call 7

Command:
    grep -n '"allowed-tools"\]' tests/test_skills.py | head -40
Exit: 0
Output:
    673:    assert "ExitWorktree" in close["allowed-tools"]
    689:        for t in close["allowed-tools"]
    714:    assert "Edit" not in close["allowed-tools"]
    1163:    assert frontmatter.load(skill)["allowed-tools"] == [
    1379:    tools = frontmatter.load(ROOT / "skills" / name / "SKILL.md")["allowed-tools"]
    1408:    assert frontmatter.load(BY_ID["sdlc:idea"])["allowed-tools"] == [
    1493:    assert "Edit" in post["allowed-tools"] and "ExitWorktree" in post["allowed-tools"]
    1718:    return [t for t in frontmatter.load(skill)["allowed-tools"] if t.startswith("Bash")]
    1723:    assert "Bash" not in frontmatter.load(skill)["allowed-tools"]
    2228:    assert "Agent" in ship["allowed-tools"] and '"sdlc:reviewer"' in fresh
    2354:    assert rule in build["allowed-tools"]
    2499:        assert "Edit" not in post["allowed-tools"], f"{name} edits nothing"
    2500:        assert not any("sdlc.py" in t or "git " in t for t in post["allowed-tools"]), name
    2631:    assert "Write" not in land["allowed-tools"] and "Edit" not in land["allowed-tools"]
    2732:    assert "AskUserQuestion" in build["allowed-tools"] and "Edit" in build["allowed-tools"]
    3069:        frontmatter.load(ROOT / "skills/setup/SKILL.md")["allowed-tools"]
    3084:    assert rule in frontmatter.load(ROOT / "skills" / "spec" / "SKILL.md")["allowed-tools"]
    3291:    assert "Agent" in skill["allowed-tools"] and "`insights.md`" in skill.content
    3431:    tools = frontmatter.load(BY_ID["sdlc-factory:autopilot"])["allowed-tools"]
    3617:    assert sorted(frontmatter.load(BY_ID[INSTRUCT])["allowed-tools"]) == sorted(

### Call 8

Command:
    grep -rhoE '"(Write|Edit)\([^"]*\)"' ~/.claude/settings*.json ~/<dir>/*/.claude/settings*.json 2>/dev/null | sort | uniq -c | head -20
Exit: 0
Output:
       1 "Edit(/<home>/Obsidian/Work Hub/tasks/TASKS.md)"
       1 "Edit(~/<dir>/ai-brain/state/dictation-misses.tsv)"

### Call 9

Command:
    sed -n 545,600p tests/test_factory_spike.py; grep -n "^SPIKE_FINDINGS\|^SPIKE_STATE" plugins/factory/scripts/factory.py
Exit: 0
Output:
        assert row["figures"] == figures and factory.run_records.spike_rows(json.dumps(row)) == [row]


    # ---------------------------------------------------------------- R2: no session, no other process


    def test_the_spike_starts_no_session() -> None:
        """R2: no bash block in the skill runs `claude`, and no rule names it."""
        post = frontmatter.load(SKILL)
        assert not [r for r in post["allowed-tools"] if "claude " in r.replace("CLAUDE_PLUGIN", "")]
        blocks = re.findall(r"```bash\n(.*?)```", post.content, re.S)
        assert blocks, "the skill runs its script"
        for block in blocks:
            for line in block.splitlines():
                assert not re.match(r"\s*claude\b", line), line


    @needs_uv
    13852:SPIKE_STATE = "state.json"
    13853:SPIKE_FINDINGS = "findings.md"

### Call 10

Command:
    head -40 tests/test_factory_spike.py | grep -n "^import\|^from"; uv run --group dev pytest -q tests/test_factory_spike.py -k "row" 2>&1 | tail -15
Exit: 0
Output:
    17:from contextlib import contextmanager
    18:from pathlib import Path
    20:import frontmatter
    21:import pytest
    22:from factory_helpers import FACTORY_PY, ROOT, _git, _run, factory, needs_uv, sdlc
            assert code == 0, out
            [row] = _rows(root)
            assert row["figures"] is None
    >       assert row["why"] == f"sdlc.py branch-figures failed (exit {code_said})", row
    E       AssertionError: {'seed': '2026-12-04-34', 'started': '2026-12-26T03:20:30Z', 'ended': '2026-12-26T03:20:30Z', 'kept': True, ...}
    E       assert "can't read /...jects/x.jsonl" == 'sdlc.py bran...iled (exit 0)'
    E
    E         - sdlc.py branch-figures failed (exit 0)
    E         + can't read <home>/.claude/projects/x.jsonl

    tests/test_factory_spike.py:623: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_spike.py::test_a_spike_row_why_is_fixed_words_and_the_exit[failed]
    FAILED tests/test_factory_spike.py::test_a_spike_row_why_is_fixed_words_and_the_exit[odd-why]
    2 failed, 2 passed, 35 deselected in 3.27s

### Call 11

Command:
    grep -n "^def cmd_branch_figures" -A22 scripts/sdlc.py | grep -n "why\|transcripts is off\|no transcript"; uv run --group dev pytest -q tests/test_factory_spike.py -k "row" 2>&1 | tail -3
Exit: 0
Output:
    3:11494-    from `since` on (`metrics.branch_figures()`, 584 R13), as JSON: `figures`, or null with `why`
    7:11498-    out = {"branch": branch, "since": since, "figures": None, "why": None}
    11:11502-        out["why"] = f"--since {since!r} isn't an ISO time, as 2026-12-26T01:48:00Z"
    15:11506-        out["why"] = "metrics.transcripts is off"
    19:11510-            out["why"] = f"no transcript entry is on {branch} since {since}"
    ....                                                                     [100%]
    4 passed, 35 deselected in 3.22s

### Call 12

Command:
    grep -n "^SKILL\|^def _brief\|findings\"\]" tests/test_factory_spike.py | head; grep -n "^SPIKES\|^REPORTS" scripts/run_records.py
Exit: 0
Output:
    48:SKILL = ROOT / "plugins" / "factory" / "skills" / "spike" / "SKILL.md"
    254:    assert out["findings"] == f"{SPIKES}/{IDEA}/findings.md"
    3725:REPORTS = Path(".sdlc") / "reports"
    3875:SPIKES = REPORTS / "spikes"

### Call 13

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py::test_the_spike_writes_only_its_findings_unasked 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: ['Read', 'Write', 'AskUserQuestion', 'EnterWorktree', 'ExitWorktree', 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)', ...]
    E       assert not ({'Edit', 'NotebookEdit', 'Write'} & {'AskUserQuestion', 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)', 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike
    E        +  where {'AskUserQuestion', 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)', 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike *)', 'EnterWorktree', 'ExitWorktree',
    1 failed in 0.09s

### Call 14

Command:
    grep -rn "Three rules hold" tests/ plugins/factory/skills/spike/ docs plugins/factory/README.md; uv run --group dev pytest -q -n 1 tests/test_factory_spike.py tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 41%]
    ........................................................................ [ 51%]
    ........................................................................ [ 61%]
    ........................................................................ [ 71%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    .....................................................                    [100%]
    701 passed in 32.28s

### Call 15

Command:
    grep -n "spike" plugins/factory/README.md docs/REFERENCE.md docs/FEATURES.md | grep -i "write\|why\|failed\|grant" | cut -c1-220
Exit: 0
Output:
    docs/FEATURES.md:121:- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a session the person starts (with ultracode on if they choose), moved into a throwaway checkout of the

### Call 16

Command:
    grep -n "spike.jsonl\|records.jsonl" plugins/factory/README.md docs/REFERENCE.md | cut -c1-200; sed -n 1425,1440p plugins/factory/README.md; sed -n 1344,1350p plugins/factory/README.md
Exit: 0
Output:
    ```
    .sdlc/reports/spikes/<id>/
      state.json                    the spike: its seed, worktree, branch, base commit and started,
                                    and, once an end begins, the answer and the section it appends,
                                    so a rerun finishes the same end
      findings.md                   what the session found, which the question shows and the yes
                                    appends to .sdlc/reports/notes/<id>.md under ## From a spike
      shown                         the hash of the findings the question showed: the end refuses
                                    findings changed since
      records.jsonl                 a row a spike: seed, started, ended, kept, base, and figures (its
                                    sessions, minutes and tokens) or why there are none
    ```

      runs/machine-use.jsonl        what each heavy step used once it held its slots, a row as it let
                                    them go, which close reads into its Sdlc-Use lines
      runs/spike.jsonl              each spike run on the change's seeds before it existed, a row
                                    open-seed carried from .sdlc/reports/spikes/<id>/: seed, started,
                                    ended, kept, base, and figures or why; close reads it into
                                    Sdlc-Spike's seed keys
      runs/ejections.jsonl          each time a landing train put the change back: when (at), its

### Call 17

Command:
    sed -n 178,192p plugins/factory/README.md; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_spike.py; uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_spike.py
Exit: 1
Output:
          |
    14159 |     if row["figures"] is None:
          -         known = ("metrics.transcripts is off", f"no transcript entry is on {branch} since {started}")
    14160 +         known = (
    14161 +             "metrics.transcripts is off",
    14162 +             f"no transcript entry is on {branch} since {started}",
    14163 +         )
    14164 |         why = (said or {}).get("why")
          |

    unformatted: File would be reformatted
       --> tests/test_factory_spike.py:598:19
        |
    597 |     [
        -         (2, None, "Traceback (most recent call last):\n  File \"{home}/x/sdlc.py\", line 9\n"),
    598 +         (2, None, 'Traceback (most recent call last):\n  File "{home}/x/sdlc.py", line 9\n'),
    599 |         (0, {"figures": None, "why": "can't read {home}/.claude/projects/x.jsonl"}, ""),
        |

    2 files would be reformatted

### Call 18

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory_spike.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_spike.py && uv run --group dev pytest -q tests/test_factory_spike.py
Exit: 0
Output:
    2 files reformatted
    All checks passed!
    ........................................                                 [100%]
    40 passed in 16.67s
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_factory_spike.py. Call Read before editing.]

### Call 19

Command:
    uv run --quiet --script scripts/sdlc.py accept 584
Exit: 0
Output:
      "checks": [
        {
          "name": "The spike is documented",
          "command": "set -e\nreadme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)\nreference=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md)\nguide=$(tr -s '[:space:]' ' ' < guide/process.md)\nagents=$(tr -s '[:space:]' ' ' < AGENTS.md)\np
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "492d2e56218f03d45e90ee4a91fe9d60f6df5a1d",
      "problems": [],
      "warnings": []
    }

### Call 20

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 584
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/584-spike-on-a-seed/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

