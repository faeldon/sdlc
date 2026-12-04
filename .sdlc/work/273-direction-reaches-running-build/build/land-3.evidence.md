# Evidence: build/land-3.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a82c769b-f479-4d44-b316-fa920488b8b9
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; git diff | head -700
Exit: 0
Output:
    @@@ -366,10 -357,10 +366,11 @@@ line only when `--seeds` names it, open
      and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `sdlc.py`'s own
      `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
      `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    - `runs/parked.md` and the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    - session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the clock only for a
    - park (`now`, which its caller may give): a host's check
    - exiting the base branch's `[park] exit` parks the change on the resource it names until a retry,
     -`runs/parked.md` and the vouched answered and directed round records
     -(`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the clock only for a park
     -(`now`, which its caller may give): a host's check exiting the base branch's `[park] exit` parks
     -the change on the resource it names until a retry,
    ++`runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    ++session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the vouched answered
    ++and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
    ++clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
    ++`[park] exit` parks the change on the resource it names until a retry,
      with a deadline from the base branch alone, past which it stops; `STEPS` and the factory README's
    ...
    </persisted-output>

### Call 2

Command:
    grep -c '^<<<<<<<' AGENTS.md plugins/factory/README.md plugins/factory/prompts/*.md plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_docs.py; git log --oneline -5 HEAD
Exit: 0
Output:
    plugins/factory/prompts/reask.md:0
    plugins/factory/prompts/land-arbitrate.md:0
    plugins/factory/prompts/spec.md:0
    plugins/factory/prompts/fix.md:0
    tests/test_factory_agent.py:0
    plugins/factory/prompts/resolve.md:0
    plugins/factory/prompts/review.md:0
    plugins/factory/prompts/mend.md:0
    plugins/factory/prompts/land-review.md:0
    plugins/factory/prompts/rework.md:0
    tests/test_factory_docs.py:0
    plugins/factory/scripts/run_state.py:0
    plugins/factory/scripts/factory.py:0
    plugins/factory/prompts/train-resolve.md:0
    tests/test_factory_decisions.py:0
    4727c614 Close 284-status-recommends-build
    d1082763 With the factory on, status recommends build for a seed, not intent
    6cff1586 Close 280-evidence-cleanup
    095748f6 The evidence check reads only the session's record: no old-rules fallback, a missing record named, a narrower redaction
    e07faea7 Close 285-build-opens-several-seeds

### Call 3

Command:
    grep -n '^\(<<<<<<<\|=======\|>>>>>>>\|||||||\)' AGENTS.md plugins/factory/README.md plugins/factory/prompts/common.md plugins/factory/prompts/decided.md plugins/factory/prompts/review.md plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_docs.py | head -50; git status | head -30
Exit: 0
Output:
      (use "git restore --staged <file>..." to unstage)
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/land-1.evidence.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/land-1.gate.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/land-1.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/land-2.ask.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/land-2.evidence.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/land-2.gate.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/land-2.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/land-2.untracked
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/land-accept.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/round-1.behaviour.evidence.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/round-1.evidence.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/round-1.files
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/round-1.gate.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/build/round-1.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/checks.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/decision.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/decisions.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/findings.md
    	new file:   .sdlc/work/273-direction-reaches-running-build/intent.md

### Call 4

Command:
    git status | sed -n 30,200p; git diff --stat | tail -15
Exit: 0
Output:
      (use "git restore <file>..." to discard changes in working directory)
    	modified:   .sdlc/work/273-direction-reaches-running-build/runs/land-step.md
    	modified:   .sdlc/work/273-direction-reaches-running-build/runs/land-times.jsonl
    	modified:   .sdlc/work/273-direction-reaches-running-build/runs/resolver.sessions

     plugins/factory/prompts/decided.md                 | Unmerged
     plugins/factory/prompts/decided.md                 |   6 +-
     plugins/factory/prompts/review.md                  | Unmerged
     plugins/factory/prompts/review.md                  |   4 +
     plugins/factory/scripts/factory.py                 | Unmerged
     plugins/factory/scripts/factory.py                 | 215 ++++++++++++++++++---
     plugins/factory/scripts/run_state.py               | Unmerged
     plugins/factory/scripts/run_state.py               |  49 ++++-
     tests/test_factory_agent.py                        | Unmerged
     tests/test_factory_agent.py                        | 152 +++++++++++++++
     tests/test_factory_decisions.py                    | Unmerged
     tests/test_factory_decisions.py                    |  85 ++++++++
     tests/test_factory_docs.py                         | Unmerged
     tests/test_factory_docs.py                         |  27 +++
     13 files changed, 539 insertions(+), 42 deletions(-)

### Call 5

Command:
    git grep -n -E '^(<<<<<<<|>>>>>>>|=======$)' -- AGENTS.md plugins tests | head; uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_prompts.py tests/test_factory_loop.py 2>&1 | tail -8
Exit: 0
Output:
    tests/test_factory_loop.py:2291: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[decided-version]
    FAILED tests/test_factory_agent.py::test_a_direction_written_mid_run_is_in_the_next_builder_prompt
    FAILED tests/test_factory_loop.py::test_verdicts_names_direct_for_an_undelivered_direction
    FAILED tests/test_factory_loop.py::test_a_blocking_reraise_resumes_the_builder_with_the_answer
    4 failed, 526 passed in 15.50s

### Call 6

Command:
    uv run --group dev pytest -q tests/test_prompts.py tests/test_factory_agent.py::test_a_direction_written_mid_run_is_in_the_next_builder_prompt tests/test_factory_loop.py::test_verdicts_names_direct_for_an_undelivered_direction tests/test_factory_loop.py::test_a_blocking_reraise_resumes_the_builder_with_the_answer 2>&1 | grep -v '^$' | head -120
Exit: 0
Output:
            assert out["reraised"] == [{"id": "D1", "source": "builder round 2"}] and out["pending"] == []
            out = _verdicts(root, capsys)
            assert (out["next"], out["round"]) == ("direct", 2), out
            assert out["again"] == [{"id": "D1", "answer": "50"}]
            seen = _session(root, monkeypatch, reply=REASKED.replace("at 50?", "at fifty?"))
            code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
            assert code == 0 and out["directed"] == ["D1"], out
            assert "D1 is decided in decisions.md: 50. Build on it; never raise it again." in seen[-1]
            _, out = _run(capsys, factory.cmd_decisions, root, "008")
            assert out["added"] == [] and out["pending"] == []
    >       assert _verdicts(root, capsys)["next"] == "gate", "a third raise moves the run on"
    E       AssertionError: a third raise moves the run on
    E       assert 'stop' == 'gate'
    E
    E         - gate
    E         + stop
    tests/test_factory_loop.py:2291: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[decided-version]
    FAILED tests/test_factory_agent.py::test_a_direction_written_mid_run_is_in_the_next_builder_prompt

### Call 7

Command:
    cat plugins/factory/prompts/decided.md; echo ----; git diff HEAD -- plugins/factory/prompts/decided.md tests/prompts/decided-builder.txt; grep -c "Every other ticked" tests/prompts/decided-*.txt; git show 4727c614:plugins/factory/prompts/decided.md
Exit: 0
Output:
    tests/prompts/decided-version.txt:0
    tests/prompts/decided-other.txt:1
    # decided

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    ${decided} is decided in decisions.md: ${answer}. Continue.

    ## reviews

    Round ${round}'s reviews are in ${rel}/reviews/round-${round}/.

    ## version

    ${decided} approved version ${version}: build from that version, and name it in your report on a line `- VERSION: ${decided}: <the version you built from>`.

### Call 8

Command:
    grep -n "decided-version" -B3 -A12 tests/test_prompts.py | head -60
Exit: 0
Output:
    448-    "approve-directed": lambda c: _directed(c, "approve", _reviewed(2, next="approve"), "approver"),
    449-    "decided-builder": lambda c: _decided(c, "builder round 1"),
    450-    "decided-other": lambda c: _decided(c, "code round 1"),
    451:    "decided-version": _decided_version,
    452-    "rework-versions": _rework_versions,
    453-    "review-versions": _review_versions,
    454-    "mend-approver": lambda c: _mend(c, "approver"),
    455-    "mend-confirm": _mend_confirm,
    456-    "mend-reason": _mend_reason,
    457-    "mend-arbiter": lambda c: _mend(c, "arbiter"),
    458-    "mend-verdict": lambda c: _mend(c, "code"),
    459-    "mend-builder": lambda c: _mend(c, "builder"),
    460-    "mend-behaviour": lambda c: _mend(c, "behaviour"),
    461-    "reask-builder": lambda c: _reask(c, "builder"),
    462-    "reask-verdict": lambda c: _reask(c, "code"),
    463-    "land-reask-evidence": lambda c: _land_reask(c, "behaviour"),

### Call 9

Command:
    cat tests/prompts/decided-version.txt; echo; git log --oneline -3 4727c614 -- tests/prompts/decided-version.txt; git show e4740eb7 --stat | grep -E "prompts|decided"; git show e4740eb7 -- plugins/factory/scripts/factory.py | grep -n "decided" | head -40
Exit: 0
Output:
    205:+    "rework": "builder", "decided": "builder", "direct": "builder", "approve": "approver",
    214:-ROUND_PURPOSE = ("build", "review", "arbitrate", "decided")
    215:+ROUND_PURPOSE = ("build", "review", "arbitrate", "decided", "direct")
    227:-RESUMES = ("fix", "rework", "decided", "mend", "resolve", "land-fix")
    228:+RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    255:-        "decided": {"main": "decided answer", "reviews": "round rel"},
    258:+        "decided": {"main": "decided answer", "reviews": "round rel", "again": "decided answer"},
    267:+    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
    269:                          "decided", "resolve", "train-resolve", "land-fix", "land-review",
    297:+    (`state["directions"]`, 273 R2) and each decided line it raised again (`state["again"]`,
    298:+    R6): the `common.direction` part, then a `decided.again` part each; empty with neither."""
    305:+        told.append(prompt_part("decided", "again", decided=again["id"], answer=again["answer"]))
    338:+    refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
    341:     planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
    380:             prompt += " " + prompt_part("decided", "reviews", round=reviewed, rel=rel)
    385:+        # which `_task()` adds): filed as a `decided` reply is (273 R4).
    395:-    elif task == "decided":
    396:+    elif task in ("decided", "direct"):
    402:     if task == "decided":
    403:         out["answered"] = record_answer(root, folder, target, decided, before)

### Call 10

Command:
    git diff e4740eb7^ e4740eb7 -- plugins/factory/scripts/run_state.py | head -150; grep -n "def verdicts" -A5 plugins/factory/scripts/*.py | head
Exit: 0
Output:
    +    told = set(factory.read_directed(folder, built) or [])
    +    told = told if told and factory.vouched(root, folder, record) else set()
    +    source, found = f"builder round {built}", {}
    +    for where, kind, text, options, why, first in factory.raised_decisions(folder):
    +        if where != source:
    +            continue
    +        named = factory.SUPERSEDES_RE.match(text) if kind == "default" else None
    +        alone = factory.SUPERSEDES_RE.match(first) if named else None
    +        text, first = (
    +            (named.group(2), alone.group(2) if alone else first) if named else (text, first)
    +        )
    +        d = factory.reraise_of(ledger, source, kind, text, first, options, why)
    +        if d is not None and d["id"] not in told:
    +            found.setdefault(d["id"], {"id": d["id"], "answer": d["answer"]})
    +    return list(found.values())
    +
    +
     def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
         """The first move the person answered whose requirement still stands unmoved in `spec.md`, as
         `{"decision", "requirement"}` (241 R9), and a problem for each move the spec can't place: a

### Call 11

Command:
    sed -n 2205,2236p tests/test_factory_loop.py; grep -n "def _verdicts" -A12 tests/test_factory_loop.py | head -20
Exit: 0
Output:
    def test_verdicts_names_direct_for_an_undelivered_direction(tmp_path, capsys, monkeypatch):
        """273 R4: an undelivered direction names `direct` over the gate of a build no review has
        started on and over `approve`; a review or an arbitration in flight finishes first. A direct
        round is gated again, then reviewed by the run's whole list."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _gate_config(root, "true")
        _build_report(root, 1)
        _direct(folder)
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["directing"]) == ("direct", 1, ["R1"]), out
        seen = _session(root, monkeypatch)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
        assert code == 0 and out["to"].endswith("build/round-1.md") and out["directed"] == ["R1"]
        assert "R1: keep the screen in this change" in seen[-1]
        assert (folder / "build" / "round-1.md").read_text(encoding="utf-8").count("Followed it.") == 1
        assert _verdicts(root, capsys)["next"] == "gate", "the direct round is gated"
        _gate(root, capsys)
        out = _verdicts(root, capsys)

### Call 12

Command:
    cat > /tmp/dbg_conftest.txt <<'E'
    E
    uv run --group dev pytest -q tests/test_factory_loop.py::test_verdicts_names_direct_for_an_undelivered_direction 2>&1 | grep -n "problems\|Captured" | head; grep -n "def _verdicts" -A10 tests/test_factory_loop.py | head -14
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    rm /tmp/dbg_conftest.txt; grep -n "_verdicts\b" tests/test_factory_loop.py | head -3; grep -n "^def _verdicts\|^_verdicts" -A12 tests/*.py | head -20
Exit: 0
Output:
    tests/factory_helpers.py:179:def _verdicts(root, capsys, head=None) -> dict:
    tests/factory_helpers.py-180-    return _run(capsys, factory.cmd_verdicts, root, "008", head)[1]
    tests/factory_helpers.py-181-
    tests/factory_helpers.py-182-
    tests/factory_helpers.py-183-# ---------------------------------------------------------------- the stop record (085)
    tests/factory_helpers.py-184-
    tests/factory_helpers.py-185-
    tests/factory_helpers.py-186-def _record(root, capsys, head: str) -> tuple[int, dict]:
    tests/factory_helpers.py-187-    return _run(capsys, factory.cmd_verdicts, root, "008", head, True)
    tests/factory_helpers.py-188-
    tests/factory_helpers.py-189-
    tests/factory_helpers.py-190-def _head(root: Path) -> str:
    tests/factory_helpers.py-191-    return _git(root, "rev-parse", "--short", "HEAD")
    tests/test_evals.py:419:def _verdicts(scope: str, first: dict, reruns: dict | None = None) -> dict:
    tests/test_evals.py-420-    runs = sdlc.case_runs(first)
    tests/test_evals.py-421-    sdlc.classify_runs(runs)
    tests/test_evals.py-422-    return sdlc.case_verdicts(scope, runs, reruns or {})
    tests/test_evals.py-423-
    tests/test_evals.py-424-
    tests/test_evals.py-425-def test_a_case_fails_only_twice() -> None:

### Call 14

Command:
    cat > /tmp/dbg_test.py <<'E'
    import sys
    sys.path.insert(0, "tests")
    from tests.test_factory_loop import *
    from tests.test_factory_loop import _verdicts
    def test_x(tmp_path, capsys, monkeypatch):
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _gate_config(root, "true")
        _build_report(root, 1)
        _direct(folder)
        seen = _session(root, monkeypatch)
        _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
        print("OUT", _verdicts(root, capsys))
        assert 0
    E
    cp /tmp/dbg_test.py tests/test_zz_dbg.py && uv run --group dev pytest -q tests/test_zz_dbg.py 2>&1 | grep OUT; rm tests/test_zz_dbg.py /tmp/dbg_test.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    cat > tests/test_zz_dbg.py <<'E'
    from tests.test_factory_loop import *
    from tests.test_factory_loop import _verdicts, _session, _direct, _build_report
    def test_x(tmp_path, capsys, monkeypatch):
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _gate_config(root, "true")
        _build_report(root, 1)
        _direct(folder)
        seen = _session(root, monkeypatch)
        _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
        o = _verdicts(root, capsys)
        assert 0, o
    E
    uv run --group dev pytest -q tests/test_zz_dbg.py 2>&1 | tail -15; rm tests/test_zz_dbg.py
Exit: 0
Output:
    ==================================== ERRORS ====================================
    ____________________ ERROR collecting tests/test_zz_dbg.py _____________________
    ImportError while importing test module '<path-to-clone>/.claude/worktrees/273-direction-reaches-running-build/tests/test_zz_dbg.py'.
    Hint: make sure your test modules/packages have valid Python names.
    Traceback:
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/importlib/__init__.py:90: in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    tests/test_zz_dbg.py:1: in <module>
        from tests.test_factory_loop import *
    E   ModuleNotFoundError: No module named 'tests'
    =========================== short test summary info ============================
    ERROR tests/test_zz_dbg.py
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.03s

### Call 16

Command:
    cat > tests/test_zz_dbg.py <<'E'
    from test_factory_loop import *
    from test_factory_loop import _verdicts, _session, _direct, _build_report
    def test_x(tmp_path, capsys, monkeypatch):
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _gate_config(root, "true")
        _build_report(root, 1)
        _direct(folder)
        seen = _session(root, monkeypatch)
        _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
        o = _verdicts(root, capsys)
        assert 0, o
    E
    uv run --group dev pytest -q tests/test_zz_dbg.py 2>&1 | grep -E "^E " | head; rm tests/test_zz_dbg.py
Exit: 0
Output:
    E       AssertionError: the direct round is gated
    E       assert 'stop' == 'gate'
    E
    E         - gate
    E         + stop
    E       AssertionError: a third raise moves the run on
    E       assert 'stop' == 'gate'
    E
    E         - gate
    E         + stop

### Call 17

Command:
    cat > tests/test_zz_dbg.py <<'E'
    import test_factory_loop as t
    def test_x(tmp_path, capsys, monkeypatch):
        root = t._change(tmp_path)
        folder = root / ".sdlc" / "work" / t.NAME
        t._gate_config(root, "true")
        t._build_report(root, 1)
        t._direct(folder)
        t._session(root, monkeypatch)
        t._run(capsys, t.factory.cmd_agent, root, "008", "direct", None, None)
        o = t._verdicts(root, capsys)
        assert 0, o
    E
    uv run --group dev pytest -q tests/test_zz_dbg.py -k test_x 2>&1 | grep -E "^E " | head; rm tests/test_zz_dbg.py
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': 'fd66308', ...}
    E       assert 0

### Call 18

Command:
    cat > tests/test_zz_dbg.py <<'E'
    import test_factory_loop as t
    def test_x(tmp_path, capsys, monkeypatch):
        root = t._change(tmp_path)
        folder = root / ".sdlc" / "work" / t.NAME
        t._gate_config(root, "true")
        t._build_report(root, 1)
        t._direct(folder)
        t._session(root, monkeypatch)
        t._run(capsys, t.factory.cmd_agent, root, "008", "direct", None, None)
        o = t._verdicts(root, capsys)
        assert 0, {k: o[k] for k in o if k in ("next","problems","stop","why","gate","gate_why","reason")}
    E
    uv run --group dev pytest -q tests/test_zz_dbg.py -k test_x 2>&1 | grep -E "^E " | head; rm tests/test_zz_dbg.py
Exit: 0
Output:
    E       AssertionError: {'problems': ["build/round-1.md: its session's evidence record wasn't written (the session gave no stream to read its ...ew] sensitive paths', 'gate_why': None, 'gate': {'command': 'true', 'round': 1, 'fails': 0, 'cu
    E       assert 0

### Call 19

Command:
    git show 095748f6 --stat | head -30; grep -n "def _claude" -A25 plugins/factory/scripts/factory.py | head -50; grep -n "monkeypatch.setattr(factory, \"_claude\"" -B6 tests/factory_helpers.py | head -40
Exit: 0
Output:
    6465-    except subprocess.TimeoutExpired:
    6466-        return 124, [], f"the agent ran past {AGENT_TIMEOUT // 60} minutes", None, None
    6467-    except OSError as e:
    6468-        return 127, [], f"claude couldn't be run: {e}", None, None
    6469-    replies, results = _stream(done.stdout or "")
    6470-    figures = _figures(results)
    6471-    calls = session_calls(done.stdout or "")
    6472-    if done.returncode or not results or results[-1].get("is_error") or not replies:
    6473-        tail = (done.stderr or done.stdout or "").strip()[-500:]
    6474-        why = f"the agent session failed: {tail or 'no reply'}"
    6475-        return done.returncode or 1, [], why, figures, calls
    6476-    return 0, replies, None, figures, calls
    6477-
    422-        for p in paths:
    423-            (root / p).parent.mkdir(parents=True, exist_ok=True)
    424-            (root / p).write_text("answered\n", encoding="utf-8")
    425-        reply = "Answered it.\n" + EVIDENCE
    426-        return 0, [reply], None, None, said_calls(reply)
    427-
    428:    monkeypatch.setattr(factory, "_claude", session)

### Call 20

Command:
    grep -n "def _prompts" -A14 tests/test_factory_agent.py; grep -n "said_calls" tests/factory_helpers.py | head -3
Exit: 0
Output:
    1580:def _prompts(monkeypatch, reply: str = "Built it.\n") -> list[str]:
    1581-    """A stand-in builder session that keeps each prompt it is sent."""
    1582-    seen: list[str] = []
    1583-
    1584-    def session(argv, cwd):
    1585-        seen.append(argv[argv.index("-p") + 1])
    1586-        return 0, [reply + EVIDENCE], None, None
    1587-
    1588-    monkeypatch.setattr(factory, "_claude", session)
    1589-    return seen
    1590-
    1591-
    1592-def _kept(root: Path, n: int) -> None:
    1593-    """Round `n` reviewed, one change asked for and kept: the next step is a rework."""
    1594-    _round(root, n, code="CHANGES")
    111:def said_calls(text: str) -> list[dict]:
    129:    `write_evidence_record()` from the calls the reply says it ran (`said_calls()`), as `agent`
    140:    factory.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))

### Call 21

Command:
    grep -n "said_calls" tests/test_factory_agent.py | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    sed -n 1,60p tests/test_factory_agent.py | grep -n "import\|factory_helpers" | head -20
Exit: 0
Output:
    4:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    8:from __future__ import annotations
    10:import json
    11:import re
    12:import subprocess
    13:import sys
    14:from datetime import datetime
    15:from pathlib import Path
    17:import pytest
    18:from factory_helpers import (

### Call 23

Command:
    sed -n 18,60p tests/test_factory_agent.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the supervisor


    def test_a_change_is_found_in_its_worktree_from_the_main_checkout(tmp_path, capsys) -> None:
        root, tree = _from_main(tmp_path)
        assert factory.change_root(root, "8").resolve() == tree.resolve()
        assert factory.change_root(tree, "008") == tree, "already in it"
        assert factory.change_root(root, "9") == root, "no worktree: left for find_change to refuse"
        code, out = _run(capsys, factory.cmd_start, factory.change_root(root, "008"), "008", "build")
        assert code == 0 and Path(out["worktree"]).resolve() == tree.resolve()


    def test_the_worktree_lister_is_sdlc_s_own(tmp_path) -> None:
        root, _ = _from_main(tmp_path)
        assert factory.worktrees(root) == sdlc.worktrees(root)


    def test_a_tier_two_at_plan_starts_with_a_spec_draft_and_shows_its_models(tmp_path, capsys):
        root = _change(tmp_path, tier=2, stage="plan")

### Call 24

Command:
    python3 - <<'E'
    p="tests/test_factory_agent.py"
    s=open(p).read()
    s=s.replace("    _verified,\n    factory,\n    sdlc,\n)","    _verified,\n    factory,\n    said_calls,\n    sdlc,\n)",1)
    s=s.replace("        return 0, [reply + EVIDENCE], None, None\n\n    monkeypatch.setattr(factory, \"_claude\", session)\n    return seen\n\n\ndef _kept","        return 0, [reply + EVIDENCE], None, None, said_calls(reply + EVIDENCE)\n\n    monkeypatch.setattr(factory, \"_claude\", session)\n    return seen\n\n\ndef _kept",1)
    open(p,"w",newline="\n").write(s)
    E
    git diff -- tests/test_factory_agent.py | grep -c said_calls; uv run --group dev pytest -q tests/test_factory_agent.py 2>&1 | tail -3
Exit: 0
Output:
    2
    ........................................................................ [ 52%]
    ................................................................         [100%]
    136 passed in 30.64s

