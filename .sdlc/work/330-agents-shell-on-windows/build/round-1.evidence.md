# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 49b14dee-e408-4b9a-a035-9b54daa68565
Task: build

### Call 1

Command:
    ls .sdlc/work/330-agents-shell-on-windows && cat .sdlc/work/330-agents-shell-on-windows/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Reading the session's `system/init` `tools` list in `agent` and stopping a shell role's session that has neither shell.** It would save the mend after a first wasted run. But it adds a state `verdicts` reads, which AGENTS.md lists by na

    ## Verification

    Unattended, in the change's worktree:

    - `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_metrics.py tests/test_surface.py tests/test_skills.py tests/test_factory_agent.py tests/test_factory_docs.py -n auto`: all pass, including the new tests named in R1, R
    - `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` all pass, with no warning about an agent's `tools:` (R2).
    - `uv run --group dev pytest -q -m portable`: passes. Nothing new is unmarked that the Windows job needs.

    The person's checks (paid or needing a Windows machine; never a requirement's check):

    - On macOS or Linux, `claude -p --agent sdlc-factory:builder "Reply with only the exact names of the tools available to you"` lists `Bash` and gives no error about `PowerShell`. This confirms the constraint that a machine whose sessions get
    - On Windows with PowerShell as the primary shell, the same command lists `PowerShell`. A factory build of a small Tier 1 change runs to the landing with no evidence stop: the builder's record (`build/round-1.evidence.md`) lists its `PowerS
    - From that Windows session's stream, compare one green, one red and one background `PowerShell` call against R3's fixture. Where they differ, the fixture is corrected to the real shape, and any reading the difference breaks is raised as a

    ?? .sdlc/work/330-agents-shell-on-windows/
    ff6a2f40 File 2026-12-10-11
    6e8755e7 Close 327-round-selector-runs-script
    c8015fc5 The round gate runs a script's process tests only when a test really starts one

### Call 2

Command:
    grep -n "^tools:" plugins/factory/agents/*.md agents/*.md; grep -n "Bash" plugins/factory/agents/*.md | head -50; grep -n "Bash" plugins/factory/scripts/evidence.py scripts/metrics.py scripts/retro.py | head -40
Exit: 0
Output:
    plugins/factory/agents/reviewer-security.md:5:tools: Read, Grep, Glob, Bash
    plugins/factory/agents/reviewer-test.md:5:tools: Read, Grep, Glob, Bash
    plugins/factory/scripts/evidence.py:8:The record. After each run, `agent` reads every Bash call the session ran itself from its own
    plugins/factory/scripts/evidence.py:128:    "> Written by factory.py from each agent session's own stream: every Bash call it ran, its "
    plugins/factory/scripts/evidence.py:685:# The harness's words for a Bash call it refused before the command started (322 R1), each the
    plugins/factory/scripts/evidence.py:854:# A Bash call's failure as Claude Code's stream gives it: its result's first line, when the
    plugins/factory/scripts/evidence.py:876:    """Each Bash call a session ran itself, in order, from its `--output-format stream-json
    plugins/factory/scripts/evidence.py:905:                if block.get("name") != "Bash" or not isinstance(given.get("command"), str):
    scripts/metrics.py:68:`shell_edits=` its `Bash` commands that write a file by a named shape (`_shell()`), `bg=` those that
    scripts/metrics.py:90:tool, and for `Bash` the program, from `_prompt_name()`: `Bash:git:push`. It is written as an
    scripts/metrics.py:583:            if name != "Bash":
    scripts/metrics.py:710:    """What a prompt was for, as names only: the tool, and for `Bash` the program's basename, with
    scripts/metrics.py:712:    flag: `Bash:git:push`, `Bash:sdlc.py:accept`, `Edit`, or `unknown` for what can't be read."""
    scripts/metrics.py:715:    if tool != "Bash":
    scripts/metrics.py:722:        return "Bash:unknown"
    scripts/metrics.py:732:    return "Bash:" + ":".join(_word(p) or "unknown" for p in parts)
    scripts/metrics.py:797:    """What a `Bash` command did, by its shape alone: whether it wrote a file (a redirect outside
    scripts/metrics.py:1058:                        elif name == "Bash":
    scripts/retro.py:2987:TOOL_CALL_RE = re.compile(r"^Bash:(sdlc\.py|factory\.py):([a-z][a-z0-9-]*)$")
    scripts/retro.py:3023:    plugin}`, a command named as `Sdlc-Tool` names its call without the `Bash:`."""

### Call 3

Command:
    grep -n "AGENT_TOOLS" -A30 tests/test_skills.py | head -70; sed -n 55,75p tests/test_factory_docs.py
Exit: 0
Output:
    def test_docs_is_a_reviewer_on_sonnet() -> None:
        """R1: in every copy of the roster, on sonnet unless `models` says otherwise."""
        assert "docs" in factory.REVIEWERS and "docs" in factory.ROLES and "docs" in factory.SCALED
        assert sdlc.AGENT_ROLES == factory.REVIEWERS
        assert sdlc.factory_records.REVIEWERS == factory.REVIEWERS
        cfg = factory.load_config(Path("/nonexistent"))[0]
        assert factory.model_for("docs", cfg, 2, "full") == "sonnet"
        assert factory.model_for("docs", {**cfg, "models": {"docs": "opus"}}, 2, "full") == "opus"
        agent = (ROOT / "plugins" / "factory" / "agents" / "reviewer-docs.md").read_text("utf-8")
        assert "model: sonnet" in agent and "tools: Read, Grep, Glob, Bash\n" in agent


    def test_an_untagged_docs_finding_is_context() -> None:
        """R2."""
        assert factory.finding_pass("docs", "docs/a.md:3: x") == ("context", "docs/a.md:3: x")


    def test_docs_is_never_chosen_in_a_reviewers_list(tmp_path) -> None:
        """R3: named in either list, it warns and is dropped."""
        root = _change(tmp_path)

### Call 4

Command:
    sed -n 1755,1790p tests/test_skills.py; sed -n 1,40p plugins/factory/scripts/evidence.py; sed -n 120,140p plugins/factory/scripts/evidence.py; sed -n 840,1000p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        says."""
        text = _result_text(block.get("content"))
        call["output"] = text
        if call["why"] == "it ran in the background":
            return
        first, _, rest = text.partition("\n")
        if block.get("is_error") is True and (m := EXIT_CODE_RE.match(first.strip())):
            call.update(exit=int(m.group(1)), why=None, output=rest)
        elif block.get("is_error") is True:
            call["why"] = first.strip() or "the tool gave an error with no text"
        elif block.get("is_error") is False:
            call.update(exit=0, why=None)
        else:
            call["why"] = "its result didn't say whether it failed"
        if call["exit"] == 0 and ECHO_EXIT_RE.search(call["command"]):
            echoed = [m.group(1) for m in map(EXIT_RE.match, text.splitlines()) if m]
            if echoed:
                call["exit"] = int(echoed[-1])
            else:
                call.update(exit=None, why="its echoed exit isn't in its output")

### Call 5

Command:
    cat tests/fixtures/stream-bash-calls.jsonl | head -30; grep -n "stream-bash-calls\|^def test\|EVIDENCE_NOTE\|Bash call" tests/test_evidence_record.py | head -80
Exit: 0
Output:
    949:def test_a_multi_line_citation_reads_as_it_ran(tmp_path) -> None:
    984:def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
    1005:def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
    1034:def test_a_placeholder_citation_matches_its_checkouts_run(tmp_path) -> None:
    1066:def test_a_worktree_citation_borrows_no_other_checkouts_run(tmp_path) -> None:
    1097:def test_a_cd_into_the_session_s_own_checkout_is_satisfied(tmp_path) -> None:
    1134:def test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied(tmp_path) -> None:
    1154:def test_a_cd_elsewhere_still_has_to_have_run(tmp_path) -> None:
    1178:def test_a_negated_pipefail_red_tells_only_the_last_stage(tmp_path) -> None:
    1203:def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
    1224:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    1242:def test_the_behaviour_brief_names_the_placeholder_form() -> None:
    1254:def test_the_mend_markers_are_the_evidence_wordings() -> None:
    1278:def test_a_refusal_is_only_the_harness_s_words() -> None:
    1313:def test_a_refused_run_is_no_run_for_judging(tmp_path) -> None:
    1328:def test_a_citation_only_refused_says_to_rerun_it_alone(tmp_path) -> None:
    1359:def test_a_run_that_started_with_no_exit_still_counts(tmp_path) -> None:
    1368:def test_judging_never_rewrites_a_record(tmp_path) -> None:
    1400:def test_a_cd_home_after_a_trip_elsewhere(tmp_path) -> None:
    1446:def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:

### Call 6

Command:
    sed -n 1,130p tests/test_evidence_record.py; sed -n 173,205p tests/test_evidence_record.py; sed -n 625,665p tests/test_evidence_record.py; sed -n 1359,1370p tests/test_evidence_record.py
Exit: 0
Output:
        fenced = "Built.\n\n## Evidence\n\n```\n$ git status --short\n## M a.py\n$ make\n```\n"
        found = _judged(tmp_path, "build/round-1.md", fenced, runs)
        assert found == ["build/round-1.md: `make`: the session never ran it"], "a fence hides `## `"


    def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
        """R7: a behaviour check's failing command is its finding, never a problem; one it never ran,
        or one with no exit, still is."""
    def test_a_run_that_started_with_no_exit_still_counts(tmp_path) -> None:
        """322 R4: a run that started and gave no exit (no result came, a timeout) is still the
        latest run, and its citation still has no exit."""
        reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
        for after in (_stream((PYTEST, None, None)), _stream((PYTEST, TIMED_OUT, True))):
            found, _ = _streamed(tmp_path, reply, _stream((PYTEST, "58 passed", False)), after)
            assert len(found) == 1 and factory.evidence.CITED_NO_EXIT in found[0], found


    def test_judging_never_rewrites_a_record(tmp_path) -> None:
        """322 R5: judging a record that holds refused calls leaves its bytes as they were, and a
        refusal is written as `Exit: none (<its first line>)`, as before."""

### Call 7

Command:
    grep -n "^def _judged\|^def _call\|^def _streamed\|^def _session\|CITED_NEVER_RAN\b\|CITED_RED_RUN\|CITED_NO_EXIT =" tests/test_evidence_record.py plugins/factory/scripts/evidence.py | head; grep -n "def _judged" -A25 tests/test_evidence_record.py
Exit: 0
Output:
    593-    path = folder / rel
    594-    path.parent.mkdir(parents=True, exist_ok=True)
    595-    path.write_text(reply, encoding="utf-8")
    596-    record = factory.evidence.evidence_record(folder, path)
    597-    if record.exists():
    598-        record.unlink()
    599-    for k, calls in enumerate(runs, 1):
    600-        factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
    601-    return factory.evidence.evidence_problems(root, folder, path, role)
    602-
    603-
    604-@pytest.mark.portable
    605-def test_no_old_rules_remain() -> None:
    606-    """280: the old rules' judge and its read allowlist are gone from every factory script, and
    607-    nothing names them."""
    608-    for path in sorted(SCRIPTS.glob("*.py")):
    609-        text = path.read_text(encoding="utf-8")
    610-        for name in ("read_evidence(", "is_read(", "_simple_read("):
    611-            assert name not in text, (path.name, name)
    612-    for name in ("read_evidence", "is_read", "READS"):

### Call 8

Command:
    sed -n 60,95p scripts/metrics.py; sed -n 560,620p scripts/metrics.py; sed -n 705,740p scripts/metrics.py; sed -n 790,830p scripts/metrics.py; sed -n 1030,1080p scripts/metrics.py
Exit: 0
Output:
                                # through `sdlc.py gate` or `factory.py check`, which run the base
                                # branch's.
                                line = str(inp.get("command", "")).strip()
                                ran = HAND_GATE_RE.search(line) or FACTORY_CHECK_RE.search(line)
                                if (check and line.startswith(check)) or ran:
                                    checks[str(block.get("id"))] = ts
                            elif name == "Agent":
                                agents.add(str(block.get("id")))
                if last is not None:
                    events.append({"ts": last, "kind": "mode", "modes": sorted(modes)})
                events.extend(_runtime([e for e, k in zip(entries, keep, strict=True) if k]))
                for sub in sorted((folder / path.stem / "subagents").glob("agent-*.jsonl")):
                    found = _subagent(sub, branch, check or None)
                    if found and found["parent"] in agents:
                        events.extend(found["events"])
        events.sort(key=lambda e: e["ts"])
        return events


    # ---------------------------------------------------------------- what they add up to

### Call 9

Command:
    grep -n "Sdlc-Calls: builder\|test_runs=1\|def test.*calls\|def test.*behaviour" tests/test_metrics.py | head -20; grep -n "TOOL_CALL_RE\|Bash:sdlc.py" tests/test_surface.py scripts/retro.py | head; grep -n "def _start_out\|def build_preview\|\"warnings\"\]\|warnings\.append\|out\[\"warnings\"\]" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    761:        warnings.append("light must be a table of reviewers and rounds")
    766:        warnings.append(
    771:        warnings.append(
    776:        warnings.append(
    781:        warnings.append(
    786:        warnings.append(
    814:            warnings.append(f"unknown role {role!r} in models: one of {', '.join(ROLES)}")
    816:            warnings.append(f"models.{role} must be a model name")
    854:            warnings.append(
    910:            warnings.append("ui.fixture must be a path inside the checkout, so none is served")
    912:            warnings.append(f"ui.{key} has the wrong shape, so its default stands")
    914:            warnings.append(f"unknown key ui.{key}")
    916:        warnings.append("ui.serve names {fixture}, but no ui.fixture is set")
    950:        warnings.append(f"{prefix}reviewers must be a list of names")
    969:            warnings.append(f"no known reviewer is configured in {prefix or 'the top level'}, so "
    975:        warnings.append(f"{prefix}rounds must be a whole number from 1 to {MAX_ROUNDS}")
    1839:def build_preview(
    2343:            warnings.append(f"depends_on: {ident} names {name}, a dropped change: nothing waits")
    2345:            warnings.append(f"depends_on: {ident} names this change itself")
    2347:            warnings.append(f"depends_on: {ident} names no open or closed change")

### Call 10

Command:
    sed -n 1835,1900p plugins/factory/scripts/factory.py; grep -n "build_preview(" plugins/factory/scripts/factory.py; grep -n "def cmd_start" -A5 plugins/factory/scripts/factory.py
Exit: 0
Output:
    def start_reask(root: Path, ident: str) -> dict | None:
        """The reask a rerun's yes approves (264 R12): `round` and `roles`, when the run's reading is
        a `stop` whose way is `reask`; None otherwise, or when it can't be read."""
        state, refusal = run_state.loop_state(root, ident, None)
        if refusal or state.get("next") != "stop" or state.get("way") != REASK:
            return None
        return {
            "round": max(mend_round(state, r) for r in state[REASK]),
            "roles": list(state[REASK]),
        }
    1839:def build_preview(
    2530:        out["preview"] = build_preview(out, check, spec, _sensitive(root, base), waits=waits)
    9639:    `## Requirements`, the worktree's `setup` command, then `build_preview()`'s run, cut to
    9651:    lines += ["", build_preview(start, check)]
    2434:def cmd_start(root: Path, ident: str, purpose: str) -> int:
    2435-    """Whether a factory step may start on this change now, and what it will run with
    2436-    (`_start_out()`); with none refused, what the change closes, recorded in the ledger. An
    2437-    approving hold that doesn't start (`released.starts` false) leads to the question, so its yes
    2438-    is spent first (`spend_hold()`, 303 D5), its stamp `released.voided`: whatever the person
    2439-    answers now is the answer, and a cause that clears later starts nothing. Never under

### Call 11

Command:
    sed -n 2470,2540p plugins/factory/scripts/factory.py; grep -n "def _preview_cut" -A15 plugins/factory/scripts/factory.py | head -20; grep -n "^def test_start\|warnings" tests/test_factory_agent.py | head -20
Exit: 0
Output:
    1594-# What the build question and its preview add after the light depth's rounds where a light run
    1595-# can take its docs round (271).
    1596-DOCS_ROUND_CLAUSE = ", plus one docs-only round"
    107:    cfg, warnings = factory.load_config(tree)
    108:    assert not any("unknown role" in w for w in warnings), warnings
    123:    cfg, warnings = factory.load_config(root)
    125:    assert any("read from the base branch" in w for w in warnings)
    141:    cfg, warnings = factory.load_config(tree)
    142:    assert any("unknown role 'designer'" in w for w in warnings), "the base's entries are checked"
    154:    cfg, warnings = factory.load_config(tree)
    156:    assert any("models is read from the base branch" in w for w in warnings), warnings
    170:    cfg, warnings = factory.load_config(root)
    172:    assert any("gate_jobs is read from the base branch" in w for w in warnings), warnings
    179:    cfg, warnings = factory.load_config(root)
    180:    assert cfg["gate_jobs"] == 1 and any("gate_jobs must be" in w for w in warnings), warnings
    1219:    models, warnings = factory._models({"verifier": "opus"})
    1220:    assert any("unknown role 'verifier'" in w for w in warnings), warnings
    1223:    models, warnings = factory._models({"verifier": "opus", "arbiter": "haiku"})
    1225:    assert len(warnings) == 1
    1613:def test_start_names_a_reask_in_its_question(tmp_path, capsys) -> None:

### Call 12

Command:
    sed -n 1600,1650p tests/test_factory_agent.py; grep -n "^def \|^from\|^import" tests/factory_helpers.py | head -50; grep -n "def test_start" tests/*.py | head
Exit: 0
Output:
    275:def _fixed(root: Path, n: int = 1) -> None:
    284:def _step(root: Path) -> Path:
    288:def _fields(root: Path) -> dict:
    302:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    312:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    322:def _commit_on_main(root: Path, name: str, text: str) -> None:
    328:def _files(folder: Path) -> dict[str, bytes]:
    351:def _tier1_run(
    366:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    423:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
    tests/test_factory_depth.py:391:def test_start_words_the_build_question_without_a_spec(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:487:def test_start_words_the_spec_question(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:514:def test_start_build_previews_the_run(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:532:def test_start_previews_no_gate(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:537:def test_start_previews_a_restart(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:546:def test_start_previews_an_upgraded_run(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:890:def test_start_takes_back_an_escalated_change(tmp_path, capsys, tier) -> None:
    tests/test_factory_decisions.py:904:def test_start_refuses_a_ready_or_unreadable_test_change(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1455:def test_start_reports_an_upgrade(tmp_path, capsys) -> None:
    tests/test_factory_agent.py:1613:def test_start_names_a_reask_in_its_question(tmp_path, capsys) -> None:

### Call 13

Command:
    sed -n 510,570p tests/test_factory_depth.py; sed -n 1730,1800p tests/test_metrics.py; sed -n 190,215p tests/test_surface.py
Exit: 0
Output:
    def test_a_call_counts_once(tmp_path: Path) -> None:
        """R4: a command's use is its `Sdlc-Tool` calls; `Sdlc-Calls` splits the same calls by role
        and is never added on top. A skill's is its `Sdlc-Skill` runs, summed across changes."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", "Sdlc-Skill: sdlc:ship runs=2",
               "Sdlc-Tool: Bash:sdlc.py:preflight calls=3 errors=0",
               "Sdlc-Calls: reviewer Bash:sdlc.py:preflight=3")  # fmt: skip
        _close(root, "002-keep-one-draft", "Sdlc-Skill: sdlc:ship runs=1",
               "Sdlc-Tool: Bash:sdlc.py:preflight calls=1 errors=0")  # fmt: skip
        s = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))["surface"]
        assert s == _surface(root), "retro reports the surface"
        assert _item(s, "command", "sdlc.py:preflight")["uses"] == 4
        assert _item(s, "skill", "sdlc:ship")["uses"] == 3
        assert _item(s, "command", "sdlc.py:ship")["state"] == "unused"


    def test_a_key_is_used_when_the_config_sets_it(tmp_path: Path, monkeypatch) -> None:
        """R4: a key is used when the base branch's config sets it, never by its default alone."""
        monkeypatch.setitem(sdlc.CONFIG_KEYS, "made", {"up": None})
        root = _repo(tmp_path, '[git]\nbase = "main"\n')

### Call 14

Command:
    sed -n 425,432p plugins/factory/README.md; echo ----; sed -n 597,604p plugins/factory/README.md; echo ----; sed -n 1489,1496p docs/REFERENCE.md; echo ----; sed -n 1922,1929p docs/REFERENCE.md; echo; for f in builder resolver arbiter reviewer-code reviewer-security reviewer-test reviewer-docs reviewer-behaviour; do echo "== $f"; grep -n "^## \|seq 30\|&&\|sleep" plugins/factory/agents/$f.md | head -20; done
Exit: 0
Output:
    61:## Later rounds, and what isn't this change's
    74:## What you return
    == reviewer-test
    16:## What you're given
    42:## What to check
    70:## Later rounds, and what isn't this change's
    83:## What you return
    == reviewer-docs
    16:## What you're given
    39:## The pass
    56:## Later rounds, and what isn't this change's
    69:## What you return
    == reviewer-behaviour
    17:## What you're given
    41:Never run `sleep` to wait: the harness refuses a `sleep` on its own, so each one is a spent turn.
    44:`for i in $(seq 30); do test -f out.log && break; sleep 2; done`. A loop with no bound is a session
    47:## What to run
    54:## checks.md: read, never run
    63:## Later rounds, and what isn't this change's
    75:## What you return

### Call 15

Command:
    grep -rn "Bash tool\|every Bash call\|Bash call it ran\|each Bash call's" tests/ plugins/factory/skills plugins/factory/README.md docs/ scripts/*.py plugins/factory/scripts/*.py | grep -v "^tests/fixtures" | head -30
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:111:shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
    plugins/factory/skills/land/SKILL.md:188:Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
    plugins/factory/skills/land/SKILL.md:214:And start the loop with the Bash tool's `run_in_background`:
    plugins/factory/README.md:429:  The agent never copies an exit or output: after each run, `agent` writes every Bash call the
    plugins/factory/README.md:601:                                section a run, each Bash call's command, exit and output's tail;
    plugins/factory/scripts/evidence.py:8:The record. After each run, `agent` reads every Bash call the session ran itself from its own
    plugins/factory/scripts/evidence.py:128:    "> Written by factory.py from each agent session's own stream: every Bash call it ran, its "

### Call 16

Command:
    python3 - <<'EOF'
    import json
    S="7d1c2b9e-0a4f-4e8b-b6c3-5f2a9d1e8c40"
    def use(i,name,inp,parent=None):
        return {"type":"assistant","message":{"model":"claude-opus-5-5","id":f"msg_{i}","type":"message","role":"assistant","content":[{"type":"tool_use","id":f"toolu_ps{i}","name":name,"input":inp,"caller":{"type":"direct"}}],"stop_reason":"tool_use"},"parent_tool_use_id":parent,"session_id":S}
    def res(i,content,err,parent=None):
        return {"type":"user","message":{"role":"user","content":[{"tool_use_id":f"toolu_ps{i}","type":"tool_result","content":content,"is_error":err}]},"parent_tool_use_id":parent,"session_id":S}
    lines=[{"type":"system","subtype":"init","session_id":S,"tools":["Read","Grep","Glob","Edit","Write","PowerShell","Agent"]}]
    lines+=[use(1,"PowerShell",{"command":"uv run --group dev pytest -q tests/test_drafts.py","description":"Run the drafts tests"}),
            res(1,"....\n4 passed in 0.31s",False),
            use(2,"PowerShell",{"command":"uv run --group dev pytest -q tests/test_reopen.py","description":"Run the reopen tests"}),
            res(2,"Exit code 1\nF.\nFAILED tests/test_reopen.py::test_reopens - assert 1 == 2\n1 failed, 1 passed in 0.22s",True),
            use(3,"PowerShell",{"command":"Start-Sleep 5; Write-Output done","description":"Wait in the background","run_in_background":True}),
            res(3,"Command running in background with ID: bp7k2q. Output is being written to: <home>/tasks/bp7k2q.output.",False),
            use(4,"Agent",{"subagent_type":"Explore","description":"Find the drafts store","prompt":"Where are drafts stored?"}),
            use(5,"PowerShell",{"command":"Get-ChildItem -Recurse -Name src","description":"List the sources"},parent="toolu_ps4"),
            res(5,"src\\drafts.py",False,parent="toolu_ps4"),
            res(4,[{"type":"text","text":"Drafts are stored in src/drafts.py."}],False),
            use(6,"Bash",{"command":"git status --short","description":"Show the working tree"}),
            res(6," M src/drafts.py",False),
            {"type":"result","subtype":"success","is_error":False,"result":"Done.","session_id":S}]
    open("tests/fixtures/stream-powershell-calls.jsonl","w",newline="\n").write("".join(json.dumps(l)+"\n" for l in lines))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 17

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "powershell" 2>&1 | tail -8
Exit: 0
Output:
    E                 Left contains one more item: 'build/round-1.md: `uv run --group dev pytest -q tests/test_drafts.py`: the session never ran it'
    E                 Use -v to get more diff

    tests/test_evidence_record.py:159: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash
    FAILED tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run
    2 failed, 53 deselected in 0.63s

### Call 18

Command:
    python3 - <<'EOF'
    p="plugins/factory/scripts/evidence.py"
    s=open(p).read()
    s=s.replace('''                if block.get("name") != "Bash" or not isinstance(given.get("command"), str):''','''                if block.get("name") not in SHELL_TOOLS or not isinstance(given.get("command"), str):''',1)
    s=s.replace('''# A Bash call's failure as Claude Code's stream gives it''','''# The shell tools a session may be given (330): `Bash`, or `PowerShell` where it is the primary
    # shell on Windows. Each call of either is read by the same rules, and a record never says which.
    SHELL_TOOLS = ("Bash", "PowerShell")
    # A shell call's failure as Claude Code's stream gives it''',1)
    s=s.replace('''    """Each Bash call a session ran itself, in order,''','''    """Each shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`) a session ran itself, in order,''',1)
    open(p,"w",newline="\n").write(s)
    EOF
    grep -n "SHELL_TOOLS" plugins/factory/scripts/evidence.py; sed -n 878,890p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    856:SHELL_TOOLS = ("Bash", "PowerShell")
    879:    """Each shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`) a session ran itself, in order, from its `--output-format stream-json
    908:                if block.get("name") not in SHELL_TOOLS or not isinstance(given.get("command"), str):
    def session_calls(stdout: str) -> list[dict] | None:
        """Each shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`) a session ran itself, in order, from its `--output-format stream-json
        --verbose` stream: the only reader of its `tool_use` and `tool_result` entries (244 R2). Each
        is `{"command", "exit", "why", "output"}`: exit 0 only for a result with `is_error: false`,
        `<n>` for an error whose first line is `Exit code <n>` (dropped from `output`), else None
        with `why` saying why (an error's first line, a background run, no result). A call ending in
        `ECHO_EXIT_RE` takes the last `exit:` line of its output (R3). A sub-agent's calls (a
        `parent_tool_use_id`) and every other tool are left out. None when no line is an event."""
        events = []
        for line in stdout.splitlines():
            try:
                event = json.loads(line)
            except ValueError:

### Call 19

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......................................................                  [100%]
    55 passed in 10.29s

### Call 20

Command:
    grep -n "def _role_events\|def _role_line\|def tool\b\|def tool(\|def said\|def result(" -A10 tests/test_metrics.py | head -70; grep -n "test_runs" tests/test_metrics.py | head
Exit: 0
Output:
    1670-    check: str | None = None,
    1671-) -> list:
    1672-    folder = tmp_path / "projects" / WORKTREE
    1673-    for name, entries in sessions.items():
    1674-        _write(folder, name, entries)
    1675-    return metrics.read_events([folder], BRANCH, "012", check, roles, models=models)
    --
    1678:def _role_line(events: list, role: str = "builder") -> dict:
    1679-    back = metrics.parse_trailers("\n".join(metrics.trailers(_summary(events, way="factory"))))
    1680-    return back["roles"][role]
    1681-
    1682-
    1683-ONE_OF_EACH = [
    1684-    user(0, "Build it."),
    1685-    asst(1, "m1", [tool("Edit", "e1", file_path="/x/a.py", new_string="x", old_string="y")]),
    1686-    result(2, "e1"),
    1687-    asst(3, "m2", [tool("Bash", "b1", command="uv run --group dev pytest -q 2>&1 | tail")]),
    1688-    said(4, "b1", "E   SyntaxError: invalid syntax", error=True),
    1655:BEHAVIOURS = ("edits", "shell_edits", "bg", "tool_errors", "test_runs", "broke")
    1750:    assert line["broke"] == broke and line["test_runs"] == 2

### Call 21

Command:
    grep -n "checks\[\|checks.pop\|checks = \|\"kind\": \"check\"" scripts/metrics.py | head; grep -n "kind.*\"check\"\|check=\"./check.sh\"\|check=" tests/test_metrics.py | head
Exit: 0
Output:
    983:                                events.append({"ts": ts, "kind": "check", "ok": ok})
    1065:                                checks[str(block.get("id"))] = ts
    1580:    checks = [e["ok"] for e, _, _ in walked if e["kind"] == "check"]
    1590:        build = exits <= 1 and (not checks or checks[0])
    746:    ], check=check)  # fmt: skip
    1328:        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)
    1354:        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)
    1387:        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)
    1512:        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

### Call 22

Command:
    sed -n 730,770p tests/test_metrics.py; sed -n 970,990p scripts/metrics.py
Exit: 0
Output:
                        mode = entry.get("permissionMode")
                        if isinstance(mode, str) and mode != "plan":
                            modes.add(mode)
                        events.extend({"ts": ts, **p} for p in _prompts(entry, content, uses))
                        _answered(content, calls)
                        if isinstance(content, list):
                            for block in content:
                                if not isinstance(block, dict) or block.get("type") != "tool_result":
                                    continue
                                use = block.get("tool_use_id")
                                if use in checks:
                                    ok = not block.get("is_error")
                                    events.append({"ts": ts, "kind": "check", "ok": ok})
                                elif use in pending:
                                    skill, called = pending.pop(use)
                                    if not block.get("is_error"):  # a refused call ran nothing
                                        _started(events, called, skill, last_human, skill_since)
                                        skill_since = True
                                elif use in dialogs:
                                    asked_at = dialogs.pop(use)

### Call 23

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k powershell 2>&1 | grep -E "Error|assert|passed|failed" | head -8
Exit: 0
Output:
                said(4, "p2", "Exit code 1\n1 failed", error=True),
    >       assert "Sdlc-Calls: builder Bash:git:status=1 PowerShell:check.sh=1 PowerShell:echo=1 " \
    E       AssertionError: ['Sdlc-Mode: factory', 'Sdlc-Coverage: stages=none', 'Sdlc-Totals: elapsed=0 agent=10 response=0 away=0 blocked=0 stop...its=0 shell_edits=0 bg=0 tool_errors=1 test_runs=0 broke=0', 'Sdlc-Calls: builder Bash:git:stat
    E       assert 'Sdlc-Calls: builder Bash:git:status=1 PowerShell:check.sh=1 PowerShell:echo=1 PowerShell:factory.py:check=1 PowerShell:git:push=1' in ['Sdlc-Mode: factory', 'Sdlc-Coverage: stages=none', 'Sdlc-Totals: elapsed=0 agent=10 resp
    tests/test_metrics.py:1813: AssertionError
    1 failed, 216 deselected in 18.12s

### Call 24

Command:
    grep -n "^BEHAVIOURS\|^EDIT_TOOLS" scripts/metrics.py
Exit: 0
Output:
    230:EDIT_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
    562:BEHAVIOURS = ("edits", "shell_edits", "bg", "tool_errors", "test_runs", "broke")

### Call 25

Command:
    python3 - <<'EOF'
    p="scripts/metrics.py"
    s=open(p).read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('EDIT_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")\n',
      'EDIT_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")\n# The shell tools a session may be given (330): `Bash`, or `PowerShell` where it is the primary\n# shell on Windows. Each is read by the same rules, and named by its own tool.\nSHELL_TOOLS = ("Bash", "PowerShell")\n')
    r('''            if name != "Bash":
                    continue
                writes, bg, test = _shell(''','''            if name not in SHELL_TOOLS:
                    continue
                writes, bg, test = _shell(''')
    r('''    if tool != "Bash":
            return _word(tool)''','''    if tool not in SHELL_TOOLS:
            return _word(tool)''')
    r('''        return "Bash:unknown"''','''        return f"{tool}:unknown"''')
    r('''    return "Bash:" + ":".join(_word(p) or "unknown" for p in parts)''','''    return f"{tool}:" + ":".join(_word(p) or "unknown" for p in parts)''')
    r('''                        elif name == "Bash":''','''                        elif name in SHELL_TOOLS:''')
    r('''    """What a prompt was for, as names only: the tool, and for `Bash` the program's basename, with
        the subcommand for `git`, `gh` and the plugin's own scripts. Never an argument, a path or a
        flag: `Bash:git:push`, `Bash:sdlc.py:accept`, `Edit`, or `unknown` for what can't be read."""''',
    '''    """What a prompt was for, as names only: the tool, and for a shell (`SHELL_TOOLS`) the
        program's basename, with the subcommand for `git`, `gh` and the plugin's own scripts, led by
        the shell's own name. Never an argument, a path or a flag: `Bash:git:push`,
        `PowerShell:sdlc.py:accept`, `Edit`, or `unknown` for what can't be read."""''')
    r('''    """What a `Bash` command did, by its shape alone''','''    """What a shell command did (`Bash` or `PowerShell`), by its shape alone''')
    r('''`shell_edits=` its `Bash` commands that write''','''`shell_edits=` its shell commands (`Bash` or `PowerShell`) that write''')
    r('''tool, and for `Bash` the program, from `_prompt_name()`: `Bash:git:push`.''','''tool, and for a shell the program, from `_prompt_name()`: `Bash:git:push`, `PowerShell:git:push`.''')
    open(p,"w",newline="\n").write(s)
    EOF
    sed -n 62,72p scripts/metrics.py; sed -n 86,94p scripts/metrics.py
Exit: 0
Output:
    `Sdlc-Totals`. A `Close` commit without `tools=` or `words=` was closed before they were counted,
    or measured from history alone: unrecorded, never none.

    How an agent worked is counted in the same pass over its run's entries (`_run()`, `_behaviour()`),
    never a second: a `subagent` event's `behaviour` holds `BEHAVIOURS` as counts and `calls` its tool
    calls by `_prompt_name()`, both None when counting raised. `edits=` is its `EDIT_TOOLS` calls,
    `shell_edits=` its shell commands (`Bash` or `PowerShell`) that write a file by a named shape (`_shell()`), `bg=` those that
    went to the background (a result's `toolUseResult.backgroundTaskId`, or a lone `&` anywhere
    outside quotes and heredoc bodies; before 168, only one ending the whole command),
    `tool_errors=` its results with `is_error`, `test_runs=` its runs of the host's check, the hand
    gate, the factory's `check` or a `TEST_RUNNERS` program, and `broke=` the test runs whose output
    `question`.

    A `permission` is a tool prompt the person answered (`_prompts()`): never their own questions or
    plan gates, which are `question` and `plan`, and never a `config` decision. Its `name` is the
    tool, and for a shell the program, from `_prompt_name()`: `Bash:git:push`, `PowerShell:git:push`. It is written as an
    `Sdlc-Prompt` line and `prompts=`; a `Close` commit from before that carries `permission=`,
    which counted questions and plan approvals, and is never read as prompts.

    `edit.role` is set on an edit a sub-agent made, and absent on the session's own. `artifact()` is

### Call 26

Command:
    python3 - <<'EOF'
    p="scripts/metrics.py"
    s=open(p).read()
    a='''calls by `_prompt_name()`, both None when counting raised. `edits=` is its `EDIT_TOOLS` calls,
    `shell_edits=` its shell commands (`Bash` or `PowerShell`) that write a file by a named shape (`_shell()`), `bg=` those that
    went to the background (a result's `toolUseResult.backgroundTaskId`, or a lone `&` anywhere
    outside quotes and heredoc bodies; before 168, only one ending the whole command),'''
    b='''calls by `_prompt_name()`, both None when counting raised. `edits=` is its `EDIT_TOOLS` calls,
    `shell_edits=` its shell commands (`SHELL_TOOLS`: `Bash`, or `PowerShell`, 330) that write a file
    by a named shape (`_shell()`), `bg=` those that went to the background (a result's
    `toolUseResult.backgroundTaskId`, or a lone `&` anywhere outside quotes and heredoc bodies; before
    168, only one ending the whole command),'''
    assert a in s; s=s.replace(a,b)
    a='''tool, and for a shell the program, from `_prompt_name()`: `Bash:git:push`, `PowerShell:git:push`. It is written as an
    `Sdlc-Prompt` line and `prompts=`; a `Close` commit from before that carries `permission=`,
    which counted questions and plan approvals, and is never read as prompts.'''
    b='''tool, and for a shell the program, led by the shell's name, from `_prompt_name()`:
    `Bash:git:push`, `PowerShell:git:push`. It is written as an `Sdlc-Prompt` line and `prompts=`; a
    `Close` commit from before that carries `permission=`, which counted questions and plan
    approvals, and is never read as prompts.'''
    assert a in s; s=s.replace(a,b)
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k powershell 2>&1 | grep -E "^E|passed|failed" | head -8
Exit: 0
Output:
                said(4, "p2", "Exit code 1\n1 failed", error=True),
    E       assert [] == [False, True]
    E
    E         Right contains 2 more items, first extra item: False
    E         Use -v to get more diff
    1 failed, 216 deselected in 0.05s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k powershell 2>&1 | grep -E "^E|passed|failed" | head -8
Exit: 0
Output:
    1 passed, 216 deselected in 0.19s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_surface.py -k powershell 2>&1 | grep -E "^E|passed|failed" | head -8
Exit: 0
Output:
    E       assert 0 == 2
    1 failed, 27 deselected in 1.00s

### Call 29

Command:
    sed -n 2983,2990p scripts/retro.py; sed -n 3018,3026p scripts/retro.py
Exit: 0
Output:
    COMMAND_RE = re.compile(r'@command\(\s*"([a-z][a-z0-9-]*)"')
    # A plugin script's command in a skill's bash, `…/scripts/sdlc.py" ship 179`.
    SCRIPT_CALL_RE = re.compile(r"scripts/(sdlc\.py|factory\.py)['\"]?\s+([a-z][a-z0-9-]*)")
    # A plugin script's call as `Sdlc-Tool` names it (`metrics._prompt_name()`).
    TOOL_CALL_RE = re.compile(r"^Bash:(sdlc\.py|factory\.py):([a-z][a-z0-9-]*)$")
    FACTORY_DIR = "plugins/factory"
    # The skills' cases' commands, like ship's branch for them (`OWN_REPO_BRANCHES`): a surface lists
    # them only in a repo with a suite, `sdlc.has_cases()`.
        return sdlc._own_repo(home) or sdlc.factory_enabled(home)[0]


    def _inventory(home: Path) -> list[dict]:
        """Every skill, script command and config key, from the code as it is now: `{kind, name,
        plugin}`, a command named as `Sdlc-Tool` names its call without the `Bash:`."""
        factory = _factory_in_play(home)
        cases = sdlc.has_cases(home)
        items = [

### Call 30

Command:
    python3 - <<'EOF'
    p="scripts/retro.py"
    s=open(p).read()
    a='''# A plugin script's call as `Sdlc-Tool` names it (`metrics._prompt_name()`).
    TOOL_CALL_RE = re.compile(r"^Bash:(sdlc\\.py|factory\\.py):([a-z][a-z0-9-]*)$")'''
    b='''# A plugin script's call as `Sdlc-Tool` names it (`metrics._prompt_name()`), through either shell
    # (330): `Bash:sdlc.py:vet` and `PowerShell:sdlc.py:vet` are the same command.
    TOOL_CALL_RE = re.compile(r"^(?:Bash|PowerShell):(sdlc\\.py|factory\\.py):([a-z][a-z0-9-]*)$")'''
    assert a in s; s=s.replace(a,b)
    a='''plugin}`, a command named as `Sdlc-Tool` names its call without the `Bash:`."""'''
    b='''plugin}`, a command named as `Sdlc-Tool` names its call without its shell's prefix (`Bash:` or
        `PowerShell:`)."""'''
    assert a in s; s=s.replace(a,b)
    open(p,"w",newline="\n").write(s)
    EOF
    grep -n "TOOL_CALL_RE.match" -B2 -A3 scripts/retro.py | head -40
Exit: 0
Output:
    3335-            uses[("skill", name)] += runs if isinstance(runs, int) else 0
    3336-        for name, fields in (m.get("tools") or {}).items():
    3337:            hit = TOOL_CALL_RE.match(name)
    3338-            n = fields.get("calls")
    3339-            if hit and isinstance(n, int):
    3340-                uses[("command", f"{hit[1]}:{hit[2]}")] += n
    --
    4713-            "tools": {
    4714-                n: {"calls": f.get("calls")} for n, f in (m.get("tools") or {}).items()
    4715:                if (hit := TOOL_CALL_RE.match(n)) and f"{hit[1]}:{hit[2]}" in vocab["command"]
    4716-                and isinstance(f, dict)
    4717-            },
    4718-        }  # fmt: skip
    --
    4812-                ran.add(name)
    4813-            for name, f in m.get("tools", {}).items():
    4814:                hit = TOOL_CALL_RE.match(name)
    4815-                commands[f"{hit[1]}:{hit[2]}"] += f["calls"] if isinstance(f["calls"], int) else 0
    4816-        for name in ran:
    4817-            skills[name]["hosts"] += 1

### Call 31

Command:
    uv run --group dev pytest -q -n auto tests/test_surface.py tests/test_metrics.py 2>&1 | tail -2
Exit: 0
Output:
    .............................                                            [100%]
    245 passed in 3.45s

### Call 32

Command:
    head -30 tests/test_factory_agent.py | grep -n "^import\|^from"; uv run --group dev pytest -q tests/test_factory_agent.py -k cannot_tell_the_shell 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    8:from __future__ import annotations
    10:import json
    11:import re
    12:import subprocess
    13:import sys
    14:from datetime import datetime
    15:from pathlib import Path
    17:import pytest
    18:from factory_helpers import (
    E       NameError: name 'os' is not defined. Did you forget to import 'os'
    1 failed, 154 deselected in 0.17s

### Call 33

Command:
    python3 - <<'EOF'
    p="tests/test_factory_agent.py"
    s=open(p).read()
    s=s.replace("import json\nimport re\n","import json\nimport os\nimport re\n",1)
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k cannot_tell_the_shell 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    E       AttributeError: module 'factory_under_test' has no attribute 'SHELL_UNKNOWN'
    1 failed, 154 deselected in 0.31s

### Call 34

Command:
    python3 - <<'EOF'
    p="plugins/factory/scripts/factory.py"
    s=open(p).read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''# What the build question and its preview add after the light depth's rounds where a light run
    # can take its docs round (271).''','''# What `start --for build` says on Windows (330 R8), where Claude Code may give a headless session
    # `PowerShell` and no `Bash`: a warning and the preview's last line, never a refusal.
    SHELL_UNKNOWN = (
        "Shell: on Windows a headless agent session gets the Bash or the PowerShell tool by Claude "
        "Code's own settings, which the script can't read without a paid run; every factory agent "
        "that runs commands lists both, and a session given neither stops at its first evidence check"
    )


    def shell_note(platform: str) -> str | None:
        """`SHELL_UNKNOWN` on Windows (`win32`), else None: which shell a session gets is Claude Code's
        choice, read by nothing here, and `claude` is never run to learn it (330 R8)."""
        return SHELL_UNKNOWN if platform == "win32" else None


    # What the build question and its preview add after the light depth's rounds where a light run
    # can take its docs round (271).''')
    r('''def build_preview(
        start: dict, check: str | None, spec: str | None = None, sensitive: list[str] = (),
        waits: list[dict] | None = None,
    ) -> str:  # fmt: skip''','''def build_preview(
        start: dict, check: str | None, spec: str | None = None, sensitive: list[str] = (),
        waits: list[dict] | None = None, note: str | None = None,
    ) -> str:  # fmt: skip''')
    r('''    list; with a hold, a `Waits on:` line first for each of `waits`. Cut to `PREVIEW_LINES`: the
        skill shows all of it above."""''','''    list; with a hold, a `Waits on:` line first for each of `waits`. Cut to `PREVIEW_LINES`: the
        skill shows all of it above; a `note` (`shell_note()`) is its last line, after the cut."""''')
    r('''        lines += (spec or "").splitlines()
        return _preview_cut("\\n".join(lines), None)''','''        lines += (spec or "").splitlines()
        cut = _preview_cut("\\n".join(lines), None)
        return f"{cut}\\n{note}" if note else cut''')
    r('''        out["preview"] = build_preview(out, check, spec, _sensitive(root, base), waits=waits)''','''        note = shell_note(sys.platform)
            out["warnings"] += [note] if note else []
            out["preview"] = build_preview(
                out, check, spec, _sensitive(root, base), waits=waits, note=note
            )''')
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k cannot_tell_the_shell 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    1 passed, 154 deselected in 0.51s

### Call 35

Command:
    python3 - <<'EOF'
    p="tests/test_skills.py"
    s=open(p).read()
    old=s[s.index("AGENT_TOOLS = {"):s.index("ADAPTED = {")]
    new=old.replace('"Bash", "Agent(Explore, Plan)"}','"Bash", "PowerShell",\n                "Agent(Explore, Plan)"}').replace('"Edit", "Bash"}','"Edit", "Bash", "PowerShell"}').replace('"Glob", "Bash"}','"Glob", "Bash", "PowerShell"}')
    new=new.replace('"builder": {"Read", "Grep", "Glob", "Edit", "Write", "Bash", "PowerShell",\n                "Agent(Explore, Plan)"}','"builder": {\n        "Read", "Grep", "Glob", "Edit", "Write", "Bash", "PowerShell", "Agent(Explore, Plan)"\n    }')
    new=new.replace("AGENT_TOOLS = {\n","# 330: every agent with a shell lists `Bash` and `PowerShell`, whichever the harness gives it.\nAGENT_TOOLS = {\n",1)
    s=s.replace(old,new)
    anchor="def test_sdlc_s_reviewer_reads_and_nothing_more() -> None:"
    add='''SHELL_AGENTS = {n for n, tools in AGENT_TOOLS.items() if "Bash" in tools}
    SHELL_PARAGRAPH = "**Your shell.**"


    def test_an_agent_with_a_shell_has_both() -> None:
        """330 R1: an agent's frontmatter lists `Bash` and `PowerShell` together or neither, so a
        session on Windows whose primary shell is PowerShell still has one."""
        assert len(SHELL_AGENTS) == 8, sorted(SHELL_AGENTS)
        for path in sorted((FACTORY / "agents").glob("*.md")):
            post = frontmatter.load(path)
            tools = {t.strip() for t in re.split(r",(?![^()]*\\))", str(post["tools"]))}
            assert ("Bash" in tools) == ("PowerShell" in tools), path.name


    def test_agents_with_a_shell_say_which_it_assumes() -> None:
        """330 R9: each agent with a shell says its commands are POSIX and how to run them under
        `PowerShell`, in the same paragraph; none names "the Bash tool"; the docs name both tools and
        the `PowerShell:` form of a call's name."""
        paragraphs = set()
        for name in sorted(SHELL_AGENTS):
            text = (FACTORY / "agents" / f"{name}.md").read_text(encoding="utf-8")
            assert "the Bash tool" not in text, name
            [para] = [p for p in text.split("\\n\\n") if p.startswith(SHELL_PARAGRAPH)] or [""]
            assert para, f"{name} has no {SHELL_PARAGRAPH} paragraph"
            paragraphs.add(para)
        [para] = paragraphs
        flat = " ".join(para.split())
        for words in ("POSIX", "PowerShell", "own call", "&&", "$?", "Start-Sleep"):
            assert words in flat, words
        for doc in (FACTORY / "README.md", ROOT / "docs" / "REFERENCE.md"):
            assert "PowerShell:" in doc.read_text(encoding="utf-8"), doc.name


    '''
    s=s.replace(anchor, add+anchor,1)
    open(p,"w",newline="\n").write(s)
    p="tests/test_factory_docs.py"
    s=open(p).read()
    s=s.replace('"tools: Read, Grep, Glob, Bash\\n" in agent','"tools: Read, Grep, Glob, Bash, PowerShell\\n" in agent',1)
    open(p,"w",newline="\n").write(s)
    EOF
    sed -n 1440,1470p tests/test_skills.py; grep -n "PowerShell" tests/test_factory_docs.py; grep -n "^ROOT\|^FACTORY" tests/test_skills.py
Exit: 0
Output:
        # It runs the suite; never checks.md, which it reads like a test.
        "reviewer-test": {"Read", "Grep", "Glob", "Bash", "PowerShell"},
        # It runs the gate and the spec's path; never checks.md (`accept` does, under a prompt).
        "reviewer-behaviour": {"Read", "Grep", "Glob", "Bash", "PowerShell"},
        # They judge the screenshots `factory.py shots` took: nothing to run, so no Bash at all.
        "reviewer-ui": {"Read", "Grep", "Glob"},
        "reviewer-ux": {"Read", "Grep", "Glob"},
        # 227: it reads the docs and greps the code; never edits a doc.
        "reviewer-docs": {"Read", "Grep", "Glob", "Bash", "PowerShell"},
        # It runs tests to settle a claim, like the reviewers; no Write or Edit, like every judge.
        "arbiter": {"Read", "Grep", "Glob", "Bash", "PowerShell"},
        "approver": {"Read", "Grep", "Glob"},
        # 216: autopilot's two judges, whose replies the script files and checks.
        "autopilot-planner": {"Read", "Grep", "Glob"},
        "intent-writer": {"Read", "Grep", "Glob"},
    }
    ADAPTED = {"spec-writer", "builder", "reviewer-code", "reviewer-security", "reviewer-test"}
    65:    assert "model: sonnet" in agent and "tools: Read, Grep, Glob, Bash, PowerShell\n" in agent
    19:ROOT = Path(__file__).resolve().parents[1]
    20:FACTORY = ROOT / "plugins" / "factory"

### Call 36

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py -k "tools or shell or sonnet" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -10
Exit: 0
Output:
    E           AssertionError: arbiter: ['Bash', 'Glob', 'Grep', 'Read']
    E           assert {'Bash', 'Glo...Grep', 'Read'} == {'Bash', 'Glo...hell', 'Read'}
    E
    E             Extra items in the right set:
    E             'PowerShell'
    E             Use -v to get more diff
    E           AssertionError: arbiter.md
    E           assert ('Bash' in {'Bash', 'Glob', 'Grep', 'Read'}) == ('PowerShell' in {'Bash', 'Glob', 'Grep', 'Read'})
    E           AssertionError: arbiter has no **Your shell.** paragraph
    E           assert ''

### Call 37

Command:
    sed -n 62,74p plugins/factory/agents/builder.md; sed -n 244,248p plugins/factory/agents/builder.md; sed -n 43,48p plugins/factory/agents/resolver.md; sed -n 59,63p plugins/factory/agents/resolver.md; sed -n 38,46p plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
    command you'll cite in a response of its own, with no other tool call beside it: auto mode can
      only `factory.py accept` runs them, under the person's prompt.
    - **Run the tests the conflict touched, by name**, to show the merge holds. The gate runs the
      whole suite at the train's tip; for a full run, the `check` command your prompt names, which
      waits for a gate slot, in the foreground with the Bash tool's longest timeout. Never a bare
      `[commands] check` or the test runner with no test named.

    exactly as you ran it, with no `exit:` line and no copied output. The script reads each command's
    exit and output from your session itself, so run a cited command unpiped: a pipe's exit is its
    last stage's. Run each command you'll cite as its own call, or join them with `&&`, never `;`
    (a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a
    command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    Run nothing in the background. A background task's notice wakes your session after your
    reply, to answer it again. Everything you run, you run in the foreground.

    Never run `sleep` to wait: the harness refuses a `sleep` on its own, so each one is a spent turn.
    To wait for something, give the command its own timeout (the Bash tool's `timeout`, or the
    command's own flag), or poll in one command, a loop with a bound that checks and pauses inside it:
    `for i in $(seq 30); do test -f out.log && break; sleep 2; done`. A loop with no bound is a session
    that never ends.

### Call 38

Command:
    grep -rn "join them with\|longest timeout\|own timeout (the\|seq 30" tests/*.py | head
Exit: 0
Output:
    tests/test_evidence_record.py:795:    run each cited command as its own call, or join them with `&&`, never `;` (259)."""
    tests/test_evidence_record.py:807:            for said in ("as its own call", "join them with `&&`, never `;`"):  # 259

### Call 39

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    A=Path("plugins/factory/agents")
    PARA='''**Your shell.** The commands this prompt shows are POSIX shell, as the `Bash` tool runs them.
    Where your session has the `PowerShell` tool instead (Windows, with PowerShell its primary shell),
    run each command you'll cite as its own call: Windows PowerShell 5.1 has no `&&`, and a `;`
    chain's exit is its last command's alone. Wait with a bounded loop in PowerShell's own form,
    `for ($i = 0; $i -lt 30 -and -not (Test-Path out.log); $i++) { Start-Sleep 2 }`, and never echo
    `$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    ran, in either shell.'''
    names=["builder","resolver","arbiter","reviewer-code","reviewer-security","reviewer-test","reviewer-docs","reviewer-behaviour"]
    for n in names:
        p=A/f"{n}.md"; s=p.read_text()
        s,k=re.subn(r"^(tools: .*?\bBash)\b", r"\1, PowerShell", s, count=1, flags=re.M); assert k==1,n
        s=s.replace("the Bash tool's","your shell tool's")
        s=s.replace("Run each command you'll cite as its own call, or join them with `&&`, never `;`",
                    "Run each command you'll cite as its own call, or, under `Bash`, join them with `&&`, never `;`")
        tail="`for i in $(seq 30); do test -f out.log && break; sleep 2; done`. A loop with no bound is a session\nthat never ends.\n"
        if tail in s:
            s=s.replace(tail, tail+"\n"+PARA+"\n",1)
        else:
            i=s.index("## What you're given")
            j=s.index("\n## ", i+5)
            s=s[:j].rstrip("\n")+"\n\n"+PARA+"\n"+s[j:]
        p.write_text(s, newline="\n")
    EOF
    git diff --stat; grep -n "under \`Bash\`" -A1 plugins/factory/agents/*.md
Exit: 0
Output:
     plugins/factory/agents/reviewer-behaviour.md | 12 +++++--
     plugins/factory/agents/reviewer-code.md      | 10 +++++-
     plugins/factory/agents/reviewer-docs.md      | 10 +++++-
     plugins/factory/agents/reviewer-security.md  | 10 +++++-
     plugins/factory/agents/reviewer-test.md      | 10 +++++-
     plugins/factory/scripts/evidence.py          | 15 +++++---
     plugins/factory/scripts/factory.py           | 28 ++++++++++++---
     scripts/metrics.py                           | 36 +++++++++++--------
     scripts/retro.py                             |  8 +++--
     tests/test_evidence_record.py                | 43 +++++++++++++++++++++++
     tests/test_factory_agent.py                  | 28 +++++++++++++++
     tests/test_factory_docs.py                   |  2 +-
     tests/test_metrics.py                        | 36 +++++++++++++++++++
     tests/test_skills.py                         | 52 +++++++++++++++++++++++-----
     tests/test_surface.py                        | 10 ++++++
     18 files changed, 300 insertions(+), 50 deletions(-)
    plugins/factory/agents/builder.md:254:last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with `&&`, never `;`
    plugins/factory/agents/builder.md-255-(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Send each
    plugins/factory/agents/resolver.md:69:last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with `&&`, never `;`
    plugins/factory/agents/resolver.md-70-(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a

### Call 40

Command:
    sed -n 250,262p plugins/factory/agents/builder.md; echo ---; sed -n 65,74p plugins/factory/agents/resolver.md
Exit: 0
Output:
    last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with `&&`, never `;`
    (a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Send each
    command you'll cite in a response of its own, with no other tool call beside it: auto mode can
    refuse a call sent alongside others before it starts. Cite a command that spans lines (a
    `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file and cite
    that file's run.

    ```
    ## Evidence
    ---

    **End it with `## Evidence`:** every command a claim above rests on, each on a `$ ` line, written
    exactly as you ran it, with no `exit:` line and no copied output. The script reads each command's
    exit and output from your session itself, so run a cited command unpiped: a pipe's exit is its
    last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with `&&`, never `;`
    (a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a
    command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    script in a file and cite that file's run.

    ```

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/agents/builder.md"); s=p.read_text()
    a='''last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with `&&`, never `;`
    (a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Send each
    command you'll cite in a response of its own, with no other tool call beside it: auto mode can
    refuse a call sent alongside others before it starts.'''
    b='''last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with
    `&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it
    ran. Send each command you'll cite in a response of its own, with no other tool call beside it:
    auto mode can refuse a call sent alongside others before it starts.'''
    assert a in s; p.write_text(s.replace(a,b),newline="\n")
    p=Path("plugins/factory/agents/resolver.md"); s=p.read_text()
    a='''last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with `&&`, never `;`
    (a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a
    command that spans lines'''
    b='''last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with
    `&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it
    ran. Cite a command that spans lines'''
    assert a in s; p.write_text(s.replace(a,b),newline="\n")
    EOF
    awk 'length > 100 {print FILENAME": "FNR": "length}' plugins/factory/agents/*.md; git diff plugins/factory/agents/arbiter.md plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
     reply, to answer it again. Everything you run, you run in the foreground.

     Never run `sleep` to wait: the harness refuses a `sleep` on its own, so each one is a spent turn.
    -To wait for something, give the command its own timeout (the Bash tool's `timeout`, or the
    +To wait for something, give the command its own timeout (your shell tool's `timeout`, or the
     command's own flag), or poll in one command, a loop with a bound that checks and pauses inside it:
     `for i in $(seq 30); do test -f out.log && break; sleep 2; done`. A loop with no bound is a session
     that never ends.

    +**Your shell.** The commands this prompt shows are POSIX shell, as the `Bash` tool runs them.
    +Where your session has the `PowerShell` tool instead (Windows, with PowerShell its primary shell),
    +run each command you'll cite as its own call: Windows PowerShell 5.1 has no `&&`, and a `;`
    +chain's exit is its last command's alone. Wait with a bounded loop in PowerShell's own form,
    +`for ($i = 0; $i -lt 30 -and -not (Test-Path out.log); $i++) { Start-Sleep 2 }`, and never echo
    +`$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    +ran, in either shell.
    +
     ## What to run

     - **The end-to-end path** the spec or Approach describes: the command a person would run, the

### Call 42

Command:
    sed -n 71p plugins/factory/agents/resolver.md; sed -n 257p plugins/factory/agents/builder.md; git show HEAD:plugins/factory/agents/resolver.md | awk 'length>100{print FNR}'; git show HEAD:plugins/factory/agents/builder.md | awk 'length>100{print FNR}'
Exit: 0
Output:
    ran. Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    auto mode can refuse a call sent alongside others before it starts. Cite a command that spans lines (a
    3
    3
    100
    135
    146
    168
    236

### Call 43

Command:
    sed -n 68,74p plugins/factory/agents/resolver.md; sed -n 254,262p plugins/factory/agents/builder.md
Exit: 0
Output:
    exit and output from your session itself, so run a cited command unpiped: a pipe's exit is its
    last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with
    `&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it
    ran. Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    script in a file and cite that file's run.

    ```
    last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with
    `&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it
    ran. Send each command you'll cite in a response of its own, with no other tool call beside it:
    auto mode can refuse a call sent alongside others before it starts. Cite a command that spans lines (a
    `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file and cite
    that file's run.

    ```
    ## Evidence

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/agents/resolver.md"); s=p.read_text()
    a='''ran. Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    script in a file and cite that file's run.'''
    b='''ran. Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of
    it, or put the script in a file and cite that file's run.'''
    assert a in s; p.write_text(s.replace(a,b),newline="\n")
    p=Path("plugins/factory/agents/builder.md"); s=p.read_text()
    a='''auto mode can refuse a call sent alongside others before it starts. Cite a command that spans lines (a
    `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file and cite
    that file's run.'''
    b='''auto mode can refuse a call sent alongside others before it starts. Cite a command that spans
    lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file
    and cite that file's run.'''
    assert a in s; p.write_text(s.replace(a,b),newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py -k "tools or shell or sonnet" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -10
Exit: 0
Output:
    E           AssertionError: README.md
    E           assert 'PowerShell:' in '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of it is u
    E            +  where '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of it is used, since it
    E            +    where read_text = PosixPath('<path-to-clone>/.claude/worktrees/330-agents-shell-on-windows/plugins/factory/README.md').read_text
    FAILED tests/test_skills.py::test_agents_with_a_shell_say_which_it_assumes - ...
    1 failed, 3 passed, 544 deselected in 0.10s

### Call 45

Command:
    grep -n "Bash:\|Sdlc-Calls\|tools:" plugins/factory/README.md | head; grep -n "Bash:" docs/REFERENCE.md | head
Exit: 0
Output:
    1493:`Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`), never `Sdlc-Calls` on top. A key's use is
    1927:the plugin's scripts (`Bash:git:push`, `Bash:sdlc.py:accept`, `Edit`), never an argument or a

### Call 46

Command:
    grep -n "Bash\|Windows" plugins/factory/README.md | head -20
Exit: 0
Output:
    429:  The agent never copies an exit or output: after each run, `agent` writes every Bash call the
    601:                                section a run, each Bash call's command, exit and output's tail;

### Call 47

Command:
    sed -n 427,440p plugins/factory/README.md; sed -n 1488,1495p docs/REFERENCE.md; sed -n 1923,1932p docs/REFERENCE.md
Exit: 0
Output:
      disagree, none of them first, a reply with no verdict or decision line at all, or an arbiter's
      answers in another shape), goes back to the agent that wrote it once a round, a
    `uses` and a `state`: `used`; `unused`, only where a record could have shown it; or `unmeasured`,
    with its `why`, where none could: a skill that runs outside a change's sessions (`/sdlc:idea`,
    `/sdlc:status`, `/sdlc:release` and the rest, whose sessions no `Close` commit measures), a
    command no skill's bash runs, or a skill or command when no change in the window recorded its
    kind of line. A skill's use is the runs on its `Sdlc-Skill` lines, a command's the calls on the
    `Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`), never `Sdlc-Calls` on top. A key's use is
    the base branch's `.sdlc/config.toml` setting it, a default alone being no setting, and its
    readers' uses: each `sdlc.py` command that reads it by name, through every function it calls
    Beside the stops, never among them, it records the tool prompts the person answered: a tool use
    they were asked to allow and allowed or rejected, never their own questions or plan approvals
    (counted as stops already), and never one the rules, the mode or the classifier decided. Each is
    named by the tool, and for `Bash` by the program it ran, with the subcommand for `git`, `gh` and
    the plugin's scripts (`Bash:git:push`, `Bash:sdlc.py:accept`, `Edit`), never an argument or a
    path: one `Sdlc-Prompt: <name> asked=<n> rejected=<n>` line each, `prompts=` on `Sdlc-Totals` and
    each `Sdlc-Stage`, and `prompt_modes=` on `Sdlc-Totals`, the permission modes the change ran in
    (`auto` asks no one, so its zero says nothing about a skill's rules). An older `Close` commit
    carries `permission=` instead, which counted questions and plan approvals, not prompts:
    `/sdlc:retro` reads it as unrecorded.

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path,a,b):
        p=Path(path); s=p.read_text(); assert s.count(a)==1,(path,a); p.write_text(s.replace(a,b),newline="\n")
    rep("plugins/factory/README.md",'''  The agent never copies an exit or output: after each run, `agent` writes every Bash call the
      session ran, from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md`
      and its kin), credentials redacted and vouched for in the records ledger, and the script checks''',
    '''  The agent never copies an exit or output: after each run, `agent` writes every shell call the
      session ran, from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md`
      and its kin), credentials redacted and vouched for in the records ledger, and the script checks''')
    rep("plugins/factory/README.md",'''  docstring. A verdict or decision that follows prose is read where it stands (`opening()`). A reply''',
    '''  docstring. A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
      that tool instead: each agent that runs commands lists both, the check reads both alike, and
      close counts each by its own name (`Bash:git:push`, `PowerShell:git:push`). A verdict or
      decision that follows prose is read where it stands (`opening()`). A reply''')
    rep("plugins/factory/README.md","section a run, each Bash call's command, exit and output's tail;",
        "section a run, each shell call's command, exit and output's tail;")
    rep("docs/REFERENCE.md",'''`Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`), never `Sdlc-Calls` on top. A key's use is''',
    '''`Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`, or `PowerShell:sdlc.py:<command>` where
    Windows gave a session that shell), never `Sdlc-Calls` on top. A key's use is''')
    rep("docs/REFERENCE.md",'''named by the tool, and for `Bash` by the program it ran, with the subcommand for `git`, `gh` and
    the plugin's scripts (`Bash:git:push`, `Bash:sdlc.py:accept`, `Edit`), never an argument or a''',
    '''named by the tool, and for a shell (`Bash`, or `PowerShell` where Windows gives a session that
    tool) by the program it ran, with the subcommand for `git`, `gh` and the plugin's scripts
    (`Bash:git:push`, `PowerShell:git:push`, `Bash:sdlc.py:accept`, `Edit`), never an argument or a''')
    rep("plugins/factory/scripts/evidence.py",'''The record. After each run, `agent` reads every Bash call the session ran itself from its own''',
    '''The record. After each run, `agent` reads every shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`,
    330) the session ran itself from its own''')
    rep("plugins/factory/scripts/evidence.py",'''    "> Written by factory.py from each agent session's own stream: every Bash call it ran, its "''',
    '''    "> Written by factory.py from each agent session's own stream: every shell call (`Bash` or "
        "`PowerShell`) it ran, its "''')
    EOF
    sed -n 6,14p plugins/factory/scripts/evidence.py; sed -n 425,445p plugins/factory/README.md
Exit: 0
Output:
      hand. A change is upgraded once and never back, and `fresh` holds an upgraded run where it is.
    - **Shown, not said.** Every builder report, resolver report and behaviour check ends with
      `## Evidence`: each command its claims rest on, cited as `$ <command>`, exactly as it ran it.
      The agent never copies an exit or output: after each run, `agent` writes every shell call the
      session ran, from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md`
      and its kin), credentials redacted and vouched for in the records ledger, and the script checks
      each citation against that record (`evidence_problems()`), never the reply's own lines. A
      citation the check refuses is a stop, and its mend names each one; a behaviour check's failing
      command is its finding instead. The rules the check applies (a chain's parts,
      `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
      after a trip elsewhere, a record never written) are `scripts/evidence.py`'s
      docstring. A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
      that tool instead: each agent that runs commands lists both, the check reads both alike, and
      close counts each by its own name (`Bash:git:push`, `PowerShell:git:push`). A verdict or
      decision that follows prose is read where it stands (`opening()`). A reply
      without its evidence, or holding answers the script can't read (verdict or decision lines that
      disagree, none of them first, a reply with no verdict or decision line at all, or an arbiter's
      answers in another shape), goes back to the agent that wrote it once a round, a
      landing round included, and its new reply is written over the old; a second stops the run.
      `agent` files the last of a session's replies that holds its answer, so a background task's

### Call 49

Command:
    uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_metrics.py tests/test_surface.py tests/test_skills.py tests/test_factory_agent.py tests/test_factory_docs.py tests/test_factory_depth.py tests/test_modules.py tests/test_windows.py tests/test_feature_map.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    1442 passed in 13.80s

### Call 50

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (121 > 100)
       --> scripts/metrics.py:803:101
        |
    802 | def _shell(command: str, check: str | None) -> tuple[bool, bool, bool]:
    803 |     """What a shell command did (`Bash` or `PowerShell`), by its shape alone: whether it wrote a file (a redirect outside
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^
    804 |     `SCRATCH`, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, or an inline interpreter script
    805 |     that writes), whether it went to the background (a lone `&`), and whether it ran tests (the
        |

    Found 1 error.

### Call 51

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unformatted: File would be reformatted
        --> tests/test_skills.py:1447:16
         |
    1446 |     "builder": {
         -         "Read", "Grep", "Glob", "Edit", "Write", "Bash", "PowerShell", "Agent(Explore, Plan)"
    1447 +         "Read",
    1448 +         "Grep",
    1449 +         "Glob",
    1450 +         "Edit",
    1451 +         "Write",
    1452 +         "Bash",
    1453 +         "PowerShell",
    1454 +         "Agent(Explore, Plan)",
    1455 |     },
         |

    1 file would be reformatted, 391 files already formatted

### Call 52

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    unformatted: File would be reformatted
        --> tests/test_skills.py:1446:17
         |
    1445 |     # The one that builds; its sub-agents may only be the read-only kinds, so they never edit.
         -     "builder": {"Read", "Grep", "Glob", "Edit", "Write", "Bash", "PowerShell",
         -                 "Agent(Explore, Plan)"},  # fmt: skip
    1446 +     "builder": {
    1447 +         "Read",
    1448 +         "Grep",
    1449 +         "Glob",
    1450 +         "Edit",
    1451 +         "Write",
    1452 +         "Bash",
    1453 +         "PowerShell",
    1454 +         "Agent(Explore, Plan)",
    1455 +     },  # fmt: skip
    1456 |     # It edits only a train's conflicted files, which `resolve --continue` checks: no Write, so no
         |

    1 file would be reformatted, 391 files already formatted

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_skills.py"); s=p.read_text()
    a=s[s.index("# 330: every agent with a shell"):s.index("ADAPTED = {")]
    b=a.replace('''# 330: every agent with a shell lists `Bash` and `PowerShell`, whichever the harness gives it.
    AGENT_TOOLS = {''','''# 330: every agent with a shell lists `Bash` and `PowerShell`, whichever the harness gives it.
    SHELLS = {"Bash", "PowerShell"}
    AGENT_TOOLS = {''')
    b=b.replace('''    "builder": {"Read", "Grep", "Glob", "Edit", "Write", "Bash", "PowerShell",
                    "Agent(Explore, Plan)"},  # fmt: skip''','''    "builder": {"Read", "Grep", "Glob", "Edit", "Write", "Agent(Explore, Plan)", *SHELLS},''')
    b=b.replace('"Bash", "PowerShell"}','*SHELLS}')
    s=s.replace(a,b); p.write_text(s,newline="\n")
    EOF
    sed -n 1440,1468p tests/test_skills.py; uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
        # It runs tests to settle a claim, like the reviewers; no Write or Edit, like every judge.
        "arbiter": {"Read", "Grep", "Glob", *SHELLS},
        "approver": {"Read", "Grep", "Glob"},
        # 216: autopilot's two judges, whose replies the script files and checks.
        "autopilot-planner": {"Read", "Grep", "Glob"},
        "intent-writer": {"Read", "Grep", "Glob"},
    }
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    F821 Undefined name `SHELLS`
        --> tests/test_skills.py:1443:12
         |
    1441 | # written.
    1442 | # 330: every agent with a shell lists `Bash` and `PowerShell`, whichever the harness gives it.
    1443 | SHELLS = {*SHELLS}
         |            ^^^^^^
    1444 | AGENT_TOOLS = {
    1445 |     "spec-writer": {"Read", "Grep", "Glob"},
         |

    Found 1 error.

### Call 54

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    392 files already formatted

### Call 55

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 330
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/330-agents-shell-on-windows/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 56

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_metrics.py::test_a_powershell_call_is_counted_as_a_bash_one tests/test_surface.py::test_a_powershell_tool_name_is_its_command tests/test_factory_agent.py::test_start_says_it_cannot_tell_the_shell_on_windows tests/test_skills.py::test_an_agent_with_a_shell_has_both tests/test_skills.py::test_agents_with_a_shell_say_which_it_assumes tests/test_skills.py::test_agents_have_their_tools_and_nothing_more tests/test_factory_docs.py::test_docs_is_a_reviewer_on_sonnet
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........                                                                [100%]
    9 passed in 1.56s

### Call 57

Command:
    cat > .sdlc/work/330-agents-shell-on-windows/notes.md <<'EOF'
    # Notes

    - [ ] `metrics._shell()` misses PowerShell's own cmdlets that write a file (`Set-Content`,
      `Out-File`, `New-Item`, `Add-Content`): `shell_edits=` stays a lower bound on a Windows host.
      Worth teaching it once a retrospective shows `PowerShell:` calls on hosts (spec, Alternatives).
    - [ ] `tests/fixtures/stream-powershell-calls.jsonl` is the assumed shape; replace it with a real
      Windows capture when the person runs the spec's Verification.
    EOF
    git status --short
Exit: 0
Output:
     M plugins/factory/agents/arbiter.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/resolver.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/agents/reviewer-code.md
     M plugins/factory/agents/reviewer-docs.md
     M plugins/factory/agents/reviewer-security.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_docs.py
     M tests/test_metrics.py
     M tests/test_skills.py
     M tests/test_surface.py
    ?? .sdlc/work/330-agents-shell-on-windows/
    ?? tests/fixtures/stream-powershell-calls.jsonl

## Run 2

Session: 49b14dee-e408-4b9a-a035-9b54daa68565
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_metrics.py tests/test_surface.py tests/test_skills.py tests/test_factory_agent.py tests/test_factory_docs.py tests/test_factory_depth.py tests/test_modules.py tests/test_windows.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 19%]
    ........................................................................ [ 24%]
    ........................................................................ [ 29%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ........................................................................ [ 44%]
    ........................................................................ [ 49%]
    ........................................................................ [ 54%]
    ........................................................................ [ 59%]
    ........................................................................ [ 64%]
    ........................................................................ [ 69%]
    ........................................................................ [ 74%]
    ........................................................................ [ 79%]
    ........................................................................ [ 84%]
    ........................................................................ [ 89%]
    ........................................................................ [ 94%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    1442 passed in 15.25s

