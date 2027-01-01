"""What a change cost, read from fixture transcripts: which entries are the change's, its stages,
the four clocks, stops against the gates, tokens, and the trailers close writes.

Every fixture is a transcript built here under a made-up path, the shape Claude Code writes (an
entry per line, `gitBranch` and `timestamp` on each); nothing reads this machine's own.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sdlc_metrics_test", ROOT / "scripts" / "metrics.py")
metrics = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(metrics)

BRANCH = "012-reopen-drafts"
OTHER = "013-draft-titles"
SENTINEL = "words only the person typed"
T0 = datetime(2026, 10, 1, 9, 0, tzinfo=UTC)
CFG = {"idle_minutes": 30, "stop_allowance": 1}


def _at(minutes: float) -> str:
    return (T0 + timedelta(minutes=minutes)).isoformat().replace("+00:00", "Z")


def user(t: float, text: object, branch: str = BRANCH, **kw) -> dict:
    return {"type": "user", "timestamp": _at(t), "gitBranch": branch, "message": {"content": text},
            **kw}  # fmt: skip


def cmd(t: float, name: str, args: str = "", branch: str = BRANCH) -> dict:
    text = f"<command-name>/{name}</command-name>\n<command-args>{args}</command-args>"
    return user(t, text, branch)


def turn(t: float, minutes: float, branch: str = BRANCH) -> dict:
    return {"type": "system", "subtype": "turn_duration", "timestamp": _at(t), "gitBranch": branch,
            "durationMs": int(minutes * 60_000)}  # fmt: skip


def asst(t: float, mid: str, tools: list[dict] = (), branch: str = BRANCH, tokens: int = 10,
         text: str = SENTINEL):  # fmt: skip
    usage = {"input_tokens": 1, "cache_creation_input_tokens": tokens,
             "cache_read_input_tokens": tokens * 100, "output_tokens": tokens}  # fmt: skip
    content = [{"type": "text", "text": text}, *tools]
    return {"type": "assistant", "timestamp": _at(t), "gitBranch": branch,
            "message": {"id": mid, "content": content, "usage": usage}}  # fmt: skip


def tool(name: str, ident: str = "t1", **inp) -> dict:
    return {"type": "tool_use", "id": ident, "name": name, "input": inp}


def result(t: float, ident: str, error: bool = False, branch: str = BRANCH, **kw) -> dict:
    block = {"type": "tool_result", "tool_use_id": ident, "is_error": error, "content": SENTINEL}
    return user(t, [block], branch, **kw)


def _write(folder: Path, name: str, entries: list[dict]) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{name}.jsonl"
    path.write_text("\n".join(json.dumps(e) for e in entries) + "\n", encoding="utf-8")
    return path


def _events(tmp_path: Path, *sessions: list[dict], check: str | None = "./check.sh") -> list:
    folder = tmp_path / "projects" / "-made-up-repo"
    for n, entries in enumerate(sessions):
        _write(folder, f"s{n}", entries)
    return metrics.read_events([folder], BRANCH, "012", check)


def _summary(events: list, deps: dict | None = None, way: str = "manual", tier: int = 2):
    return metrics.summarize(events, deps or {}, CFG, way, tier)


# ---------------------------------------------------------------- which entries are the change's


def test_attribution_by_branch_with_the_intent_and_close_on_main(tmp_path: Path) -> None:
    intent_session = [
        cmd(0, "sdlc:status", "", "main"),  # before the intent: another matter
        turn(1, 0.5, "main"),
        cmd(2, "sdlc:intent", "reopen drafts", "main"),
        turn(4, 1, "main"),
        user(5, "yes", "main"),
        turn(6, 0.5, BRANCH),  # the session moved into the change's worktree
    ]
    other_work = [cmd(3, "sdlc:spec", "", OTHER), turn(5, 2, OTHER), user(7, "yes", OTHER)]
    close_session = [
        cmd(100, "sdlc:intent", "titles", "main"),  # another change's intent, on main
        turn(101, 1, "main"),
        cmd(110, "sdlc:close", "12", "main"),
        turn(111, 1, "main"),
        user(112, "yes", "main"),
        turn(113, 1, "main"),
        user(120, f"now something else: {SENTINEL}", "main"),  # after close's approval
        turn(121, 3, "main"),
    ]
    events = _events(tmp_path, intent_session, other_work, close_session)
    skills = [e["name"] for e in events if e["kind"] == "skill"]
    assert skills == ["sdlc:intent", "sdlc:close"]
    assert sum(e["ms"] for e in events if e["kind"] == "turn") == (1 + 0.5 + 1 + 1) * 60_000
    assert SENTINEL not in json.dumps(events, default=str)


def test_a_sub_agent_counts_toward_the_change_by_its_parent_call(tmp_path: Path) -> None:
    folder = tmp_path / "projects" / "-made-up-repo"
    _write(folder, "s0", [
        cmd(0, "sdlc-factory:build", "12"),
        asst(1, "m1", [tool("Agent", "a1")]),
        asst(1, "m2", [tool("Agent", "a2")], branch=OTHER),
    ])  # fmt: skip
    for agent, role, mins in (("a1", "builder", 7), ("a2", "reviewer-code", 3)):
        sub = folder / "s0" / "subagents"
        edit = tool("Edit", "e1", file_path="/x/src/thing.py", new_string="a\nb", old_string="a")
        _write(sub, f"agent-{agent}", [asst(2, f"x{agent}", [edit]), asst(2 + mins, f"y{agent}")])
        (sub / f"agent-{agent}.meta.json").write_text(
            json.dumps({"agentType": role, "toolUseId": agent})
        )
    events = metrics.read_events([folder], BRANCH, "012", None)
    [sub] = [e for e in events if e["kind"] == "subagent"]
    assert (sub["role"], sub["ms"], sub["out"]) == ("builder", 7 * 60_000, 20)
    [edit] = [e for e in events if e["kind"] == "edit"]
    assert (edit["role"], edit["artifact"], edit["added"]) == ("builder", "code", 2)
    roles = _summary(events)["roles"]
    assert set(roles) == {"builder"} and roles["builder"]["runs"] == 1


def test_a_prompt_answered_for_a_sub_agent_s_tool_is_counted(tmp_path: Path) -> None:
    """A reviewer's tool prompt stops the person as the session's own do."""
    folder = tmp_path / "projects" / "-made-up-repo"
    _write(folder, "s0", [cmd(0, "sdlc:ship"), asst(1, "m1", [tool("Agent", "a1")])])
    sub = folder / "s0" / "subagents"
    _write(sub, "agent-a1", [
        asst(2, "x1", [tool("Bash", "b1", command="git log --oneline -3")]),
        result(3, "b1", permissionDecision={"decision": "accept", "source": "user_temporary"}),
        asst(4, "x2", [tool("Read", "r1", file_path="/x/a.md")]),
        result(5, "r1", permissionDecision={"decision": "accept", "source": "config"}),
    ])  # fmt: skip
    (sub / "agent-a1.meta.json").write_text(
        json.dumps({"agentType": "sdlc:reviewer", "toolUseId": "a1"})
    )
    summary = _summary(metrics.read_events([folder], BRANCH, "012", None))
    assert summary["prompts"] == {"Bash:git:log": {"asked": 1, "rejected": 0}}
    assert summary["stages"]["ship"]["prompts"] == 1


@pytest.mark.parametrize(
    "path, kind",
    [(f"work/{BRANCH}/spec.md", "spec"), (f"/abs/work/{BRANCH}/notes.md", "notes"),
     (f"work/{BRANCH}/build/round-1.md", "artifact"), ("tests/test_x.py", "test"),
     ("src/x.test.ts", "test"), ("README.md", "doc"), ("work/inbox.md", "doc"),
     ("scripts/x.py", "code")],
)  # fmt: skip
def test_the_classifier_takes_paths_relative_or_absolute(path: str, kind: str) -> None:
    assert metrics.artifact(path, BRANCH) == kind


def test_a_message_repeated_per_content_block_counts_once(tmp_path: Path) -> None:
    events = _events(tmp_path, [cmd(0, "sdlc:spec"), asst(1, "m1"), asst(1, "m1"), asst(2, "m2")])
    assert sum(e["out"] for e in events if e["kind"] == "tokens") == 20


# ---------------------------------------------------------------- stages


def test_stages_from_skills_plan_mode_and_stage_edits_with_reentry(tmp_path: Path) -> None:
    intent = f"/x/.claude/worktrees/{BRANCH}/work/{BRANCH}/intent.md"
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"),
        asst(10, "m1", [tool("EnterPlanMode", "p1")]),
        asst(20, "m2", [tool("Edit", "e1", file_path=intent, new_string="stage: test\n")]),
        cmd(30, "sdlc:spec"),  # back to design: a re-entry
        cmd(40, "sdlc:ship"),
    ])  # fmt: skip
    s = _summary(events)
    assert [seg["stage"] for seg in s["segments"]] == ["design", "build", "test", "design", "ship"]
    assert s["totals"]["reenter"] == 1
    assert s["stages"]["design"]["segments"] == 2
    assert s["stages"]["test"]["elapsed"] == 10 * 60
    assert "intent" not in s["stages"] and "close" not in s["stages"], "unseen, never guessed"


def _ship_after_spec(asked: list[dict]) -> list[dict]:
    """A spec run approved, then ship asked for by `asked`, then its WAIT approved."""
    return [
        cmd(0, "sdlc:spec"), turn(1, 1), user(2, "yes"),
        *asked,
        turn(14, 2), user(15, "yes"),
    ]  # fmt: skip


def _skill_call(t: float, name: str) -> list[dict]:
    """The session starting `name` itself: its tool call, the result, the skill's text as meta."""
    return [
        asst(t, f"m{t}", [tool("Skill", f"s{t}", skill=name)]),
        result(t + 0.5, f"s{t}"),
        user(t + 0.5, "Base directory for this skill: ...", isMeta=True),
    ]


def test_a_skill_the_session_starts_counts_as_typed(tmp_path: Path) -> None:
    """A ` /sdlc:ship` that reaches the session as text, which then starts the skill with the
    Skill tool, opens ship where the person asked, and is no stop, as the typed command is."""
    typed = _summary(_events(tmp_path / "a", _ship_after_spec([cmd(10, "sdlc:ship")])))
    started = _events(tmp_path / "b", _ship_after_spec(
        [user(10, " /sdlc:ship"), *_skill_call(11, "sdlc:ship")]
    ))  # fmt: skip
    s = _summary(started)
    assert [seg["stage"] for seg in s["segments"]] == ["design", "ship"]
    assert s["segments"] == typed["segments"]
    assert s["coverage"] == typed["coverage"]
    assert s["totals"]["stops"] == typed["totals"]["stops"]
    assert s["totals"]["ship_runs"] == typed["totals"]["ship_runs"] == 1
    assert s["stages"]["design"]["extra"] == typed["stages"]["design"]["extra"] == 0


def test_a_typed_command_and_its_skill_call_count_once(tmp_path: Path) -> None:
    events = _events(tmp_path, [cmd(0, "sdlc:ship"), *_skill_call(1, "sdlc:ship")])
    assert [e["name"] for e in events if e["kind"] == "skill"] == ["sdlc:ship"]


def test_a_refused_skill_call_opens_nothing(tmp_path: Path) -> None:
    """A call the harness refuses ran no skill: the stage stays where it was."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"), turn(1, 1), user(2, " /sdlc:ship"),
        asst(3, "m3", [tool("Skill", "s3", skill="sdlc:ship")]),
        result(3.5, "s3", error=True),
    ])  # fmt: skip
    assert [e["name"] for e in events if e["kind"] == "skill"] == ["sdlc:spec"]
    assert [seg["stage"] for seg in _summary(events)["segments"]] == ["design"]


def test_a_skill_started_unasked_opens_at_its_call(tmp_path: Path) -> None:
    """Started with no mention in the person's text, the stage opens at the call; a skill that
    isn't the plugins' opens nothing."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"), turn(1, 1), user(2, "carry on"),
        *_skill_call(5, "simplify"),
        *_skill_call(8, "sdlc:ship"),
    ])  # fmt: skip
    assert [e["name"] for e in events if e["kind"] == "skill"] == ["sdlc:spec", "sdlc:ship"]
    s = _summary(events)
    assert s["segments"][-1]["stage"] == "ship"
    assert s["segments"][-1]["start"] == T0 + timedelta(minutes=8)


def test_a_turn_longer_than_its_stage_is_split_across_the_segments(tmp_path: Path) -> None:
    intent = f"/x/work/{BRANCH}/intent.md"
    events = _events(tmp_path, [
        asst(0, "m1", [tool("EnterPlanMode", "p1")]),
        asst(30, "m2", [tool("Edit", "e1", file_path=intent, new_string="stage: test\n")]),
        turn(40, 40),  # one turn from minute 0 to 40, across build and test
    ])  # fmt: skip
    s = _summary(events)
    assert s["stages"]["build"]["agent"] == 30 * 60
    assert s["stages"]["test"]["agent"] == 10 * 60


def test_activity_before_any_stage_opens_is_counted_under_intent(tmp_path: Path) -> None:
    """A session on the branch before any skill: its tokens still add up in a stage line."""
    events = _events(tmp_path, [asst(0, "m0"), turn(2, 2), cmd(3, "sdlc:ship"), asst(4, "m1")])
    s = _summary(events)
    assert s["stages"]["intent"]["segments"] == 0 and s["stages"]["intent"]["out"] == 10
    assert sum(v["out"] for v in s["stages"].values()) == s["totals"]["out"] == 20
    assert "stages=ship" in s["coverage"], "seen means opened, not merely counted"


# ---------------------------------------------------------------- the clocks


def test_a_short_wait_is_response_and_a_long_one_is_away(tmp_path: Path) -> None:
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"),
        turn(5, 5), user(15, "tell me more"),  # 10 minutes: answering
        turn(20, 5), user(20 + 9 * 60, "yes"),  # 9 hours: asleep
    ])  # fmt: skip
    design = _summary(events)["stages"]["design"]
    assert design["agent"] == 10 * 60
    assert design["response"] == [10 * 60]
    assert design["away"] == 9 * 3600


def test_waiting_on_a_dependency_is_blocked_until_it_closes(tmp_path: Path) -> None:
    events = _events(tmp_path, [cmd(0, "sdlc:spec"), turn(10, 10), user(10 + 5 * 60, "yes")])
    closes = T0 + timedelta(minutes=10 + 2 * 60)  # the dependency closes two hours in
    s = _summary(events, {"011-first": closes, "010-done": T0 - timedelta(days=1)})
    design = s["stages"]["design"]
    assert design["blocked"] == 2 * 3600 and design["away"] == 3 * 3600
    assert s["blocked"] == {"011-first": 2 * 3600, "010-done": 0.0}


# ---------------------------------------------------------------- stops


def test_the_gate_is_the_last_approval_and_the_rest_are_extra_or_questions(tmp_path) -> None:
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"),
        turn(1, 1), user(2, "what about drafts?"),  # an interview answer
        asst(3, "m1", [tool("AskUserQuestion", "q1")]),
        turn(4, 1), user(5, "yes"),  # the WAIT
        turn(6, 1), user(7, "now plan it"),  # moving on: not the gate
        asst(7.5, "m2", [tool("EnterPlanMode", "p1")]),
        asst(8, "m3", [tool("ExitPlanMode", "x1")]),
    ])  # fmt: skip
    s = _summary(events)
    design = s["stages"]["design"]
    assert (design["gate"], design["question"], design["extra"]) == (1, 1, 2)
    assert design["reply"] == ["approve"]
    assert s["stages"]["build"]["gate"] == 1, "the plan approval is a gate too"
    assert s["totals"]["stops"] == 5
    assert design["kinds"] == {"after_gate": 1, "revise": 0, "asked": 0, "unprompted": 1,
                               "interrupt": 0, "fix": 0}  # fmt: skip


def _spec_session(*between: dict) -> list[dict]:
    """A spec run with one prose answer, and `between` after it, before the WAIT."""
    return [
        cmd(0, "sdlc:spec"),
        turn(1, 1), user(2, "what about drafts?"),
        *between,
        turn(8, 1), user(9, "yes"),
    ]  # fmt: skip


def test_harness_entries_are_not_the_person(tmp_path: Path) -> None:
    """R1: a background task's notice and a compaction summary add no stop and end no wait."""
    plain = _summary(_events(tmp_path / "a", _spec_session()))
    events = _events(tmp_path / "b", _spec_session(
        turn(3, 1),
        user(4, "<task-notification>done</task-notification>",
             origin={"kind": "task-notification", "producer": "session-task"}),
        user(5, f"This session is being continued. {SENTINEL}", isCompactSummary=True),
    ))  # fmt: skip
    assert {e["kind"] for e in events} >= {"harness"}
    s = _summary(events)
    design = s["stages"]["design"]
    assert (design["extra"], design["harness"], s["totals"]["harness"]) == (1, 2, 2)
    assert s["totals"]["stops"] == plain["totals"]["stops"]
    assert design["away"] == plain["stages"]["design"]["away"]
    assert design["response"] == plain["stages"]["design"]["response"] == [60.0, 60.0]


def test_another_slash_command_is_not_a_stop(tmp_path: Path) -> None:
    """R2: `/reload-plugins` is the person's, and a command like the plugins' own: no stop."""
    plain = _summary(_events(tmp_path / "a", _spec_session()))
    s = _summary(_events(tmp_path / "b", _spec_session(turn(3, 1), cmd(4, "reload-plugins"))))
    assert (s["stages"]["design"]["command"], s["totals"]["command"]) == (1, 1)
    assert s["totals"]["stops"] == plain["totals"]["stops"]
    assert s["coverage"] == plain["coverage"], "only the plugins' skills open stages"


def _out(t: float, text: str = "Reloaded 2 plugins") -> dict:
    """What Claude Code records beside a typed command that starts no turn: its output."""
    return user(t, f"<local-command-stdout>{text}</local-command-stdout>")


def _counted(s: dict) -> tuple:
    """A summary's stops, gates, kinds and waits, all a command before a reply could change."""
    design = s["stages"]["design"]
    return (s["totals"]["stops"], design["gate"], design["extra"], design["kinds"],
            s["totals"]["response"], s["totals"]["away"])  # fmt: skip


def test_an_approval_typed_after_a_command_is_the_gate(tmp_path: Path) -> None:
    """742: `/reload-plugins` and its output, typed between the turn's end and the `yes`, leave the
    same stops and the same gate as the `yes` alone."""
    plain = _summary(_events(tmp_path / "a", [cmd(0, "sdlc:spec"), turn(1, 1), user(2, "yes")]))
    s = _summary(_events(tmp_path / "b", [
        cmd(0, "sdlc:spec"), turn(1, 1), cmd(1.5, "reload-plugins"), _out(1.5), user(2, "yes"),
    ]))  # fmt: skip
    assert plain["stages"]["design"]["gate"] == 1
    assert _counted(s) == _counted(plain)
    assert s["totals"]["command"] == 1


def test_a_wait_split_by_a_command_adds_up(tmp_path: Path) -> None:
    """742: a reply 60 minutes after the turn ended, a command typed two minutes in: a two-minute
    response and 58 minutes away, where no command gives 60 away."""
    plain = _summary(_events(tmp_path / "a", [cmd(0, "sdlc:spec"), turn(3, 1), user(63, "yes")]))
    s = _summary(_events(tmp_path / "b", [
        cmd(0, "sdlc:spec"), turn(3, 1), cmd(5, "effort", "high"), _out(5), user(63, "yes"),
    ]))  # fmt: skip
    design, before = s["stages"]["design"], plain["stages"]["design"]
    assert before["away"] == 60 * 60
    assert design["away"] == 58 * 60 and 120.0 in design["response"]
    assert sum(design["response"]) + design["away"] == sum(before["response"]) + before["away"]
    assert s["totals"]["stops"] == plain["totals"]["stops"]
    assert design["kinds"] == before["kinds"]


def test_two_commands_in_a_row_are_both_counted(tmp_path: Path) -> None:
    """742: the second command of two is in `command=`, and the reply after them still counts."""
    plain = _summary(_events(tmp_path / "a", _spec_session(turn(3, 1), user(4, "and drafts?"))))
    s = _summary(_events(tmp_path / "b", _spec_session(
        turn(3, 1), cmd(3.2, "reload-plugins"), _out(3.2), cmd(3.5, "effort", "high"), _out(3.5),
        user(4, "and drafts?"),
    )))  # fmt: skip
    assert s["totals"]["command"] == 2
    assert _counted(s) == _counted(plain)


def test_a_commands_output_is_never_the_person(tmp_path: Path) -> None:
    """742: `<local-command-stdout>` and `<local-command-stderr>` make no event: no stop, no wait,
    no words, no `harness=`."""
    plain = _summary(_events(tmp_path / "a", _spec_session(turn(3, 1), cmd(4, "login"))))
    events = _events(tmp_path / "b", _spec_session(
        turn(3, 1), cmd(4, "login"), _out(4, "Login successful for some account"),
        user(4.5, "<local-command-stderr>Error: no such model</local-command-stderr>"),
    ))  # fmt: skip
    s = _summary(events)
    assert not [e for e in events if T0 + timedelta(minutes=4) < e["ts"] < T0 + timedelta(minutes=8)
                and e["kind"] in ("human", "harness")]  # fmt: skip
    assert _counted(s) == _counted(plain)
    assert (s["totals"]["words"], s["totals"]["harness"]) == (
        plain["totals"]["words"], plain["totals"]["harness"],
    )  # fmt: skip


def test_a_command_before_any_turn_is_counted(tmp_path: Path) -> None:
    """742: a command typed before any turn has ended is in `command=`, in the stage open then."""
    s = _summary(_events(tmp_path, [cmd(0, "sdlc:spec"), cmd(0.5, "effort", "high"),
                                    turn(1, 1), user(2, "yes")]))  # fmt: skip
    assert (s["stages"]["design"]["command"], s["totals"]["command"]) == (1, 1)
    first = _summary(_events(tmp_path / "c", [cmd(0, "model", "opus"), cmd(0.5, "sdlc:spec")]))
    assert (first["stages"]["intent"]["command"], first["totals"]["command"]) == (1, 1)


def test_a_command_that_starts_a_turn_leaves_no_wait(tmp_path: Path) -> None:
    """742: an interrupt during the turn a custom command started is no stop, as before: the agent's
    output after the command ends what the command left open."""
    plain = _summary(_events(tmp_path / "a", _spec_session()))
    s = _summary(_events(tmp_path / "b", _spec_session(
        turn(3, 1), cmd(4, "tidy-notes"), asst(4.5, "m9"),
        user(5, "[Request interrupted by user]"),
    )))  # fmt: skip
    assert s["totals"]["stops"] == plain["totals"]["stops"]
    assert s["stages"]["design"]["kinds"]["interrupt"] == 0
    assert s["totals"]["command"] == 1


def test_a_slash_command_written_message_first_is_a_command(tmp_path: Path) -> None:
    """410 R9: Claude Code can record a typed command with its `<command-message>` first, the shape
    `test_a_step_typed_message_first_names_the_skill` reads too: still a command, its words never
    read from its tags."""
    text = (
        "<command-message>reload-plugins</command-message>\n"
        "<command-name>/reload-plugins</command-name>\n<command-args></command-args>"
    )
    plain = _summary(_events(tmp_path / "a", _spec_session()))
    events = _events(tmp_path / "b", _spec_session(turn(3, 1), user(4, text)))
    [typed] = [e for e in events if e["kind"] == "human" and e["ts"] == T0 + timedelta(minutes=4)]
    assert (typed["command"], typed["plugin"], typed["words"]) == (True, False, 1)
    s = _summary(events)
    assert (s["stages"]["design"]["command"], s["totals"]["command"]) == (1, 1)
    assert s["totals"]["stops"] == plain["totals"]["stops"]


def test_each_extra_stop_has_its_kind(tmp_path: Path) -> None:
    """R3: by shape alone: answering a prose question, revising before the WAIT, moving on after
    it, an interrupt, and the rest."""
    events = _events(tmp_path, [
        turn(0, 0.5), user(0.5, "an idea before anything"),
        cmd(1, "sdlc:spec"),
        asst(2, "m1", text="Shall I fold it in?"), turn(2, 1), user(3, "fold it in"),
        asst(4, "m2"), turn(4, 1), user(5, "revise R2 first"),
        turn(6, 1), user(7, "[Request interrupted by user]"),
        turn(8, 1), user(9, "yes"),
        turn(10, 1), user(11, "now plan it"),
    ])  # fmt: skip
    s = _summary(events)
    kinds = s["stages"]["design"]["kinds"]
    assert kinds == {"after_gate": 1, "revise": 1, "asked": 1, "unprompted": 0, "interrupt": 1,
                     "fix": 0}  # fmt: skip
    assert s["stages"]["intent"]["kinds"]["unprompted"] == 1
    assert s["stages"]["design"]["extra"] == sum(kinds.values())


@pytest.mark.parametrize(
    "text, asked",
    [
        ("Shall I fold it in?", True),
        ("Fix F1, then commit this, with 049-x stamped shipped? (yes / edit the message)", True),
        ("Fix F2, then review again? (yes / edit the findings)\n\n", True),
        ("> `Create this as Tier 1 change 050-x? (yes / change the tier / edit a section)`", True),
        ("**Ready to go?**", True),
        ("Done. Next: `/sdlc:close 049`.", False),
        ("It reads (yes / no) everywhere.", False),
    ],
)  # fmt: skip
def test_a_question_ends_with_a_question_mark_its_answers_after_it_or_not(text, asked) -> None:
    assert metrics._ends_with_question(text) is asked


def test_answering_ship_s_question_before_its_gate_is_asked_not_unprompted(tmp_path) -> None:
    """049's ship: two questions ending with their options, each answered, then the commit's."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:ship"),
        asst(1, "m1", text="Fix F1, then commit this, …? (yes / edit the message)"),
        turn(1, 1), user(2, "yes"),
        asst(3, "m2", text="Fix F2, then review again? (yes / edit the findings)"),
        turn(3, 1), user(4, "yes"),
        asst(5, "m3", text="Commit this, …? (yes / edit the message)"),
        turn(5, 1), user(6, "yes"),
    ])  # fmt: skip
    kinds = _summary(events)["stages"]["ship"]["kinds"]
    assert (kinds["asked"], kinds["unprompted"]) == (2, 0)


def test_harness_entries_never_move_where_a_change_s_run_starts_or_ends() -> None:
    main = "main"
    summary = user(1, f"Continued. It ran <command-name>/sdlc:intent</command-name> {SENTINEL}",
                   main, isCompactSummary=True)  # fmt: skip
    entries = [user(0, "unrelated work", main), summary, user(2, "more", main), user(3, "x")]
    assert metrics._membership(entries, BRANCH, "012") == [False, False, False, True]
    notice = user(5, "<command-name>/sdlc:close</command-name><command-args>012</command-args>",
                  main, origin={"kind": "task-notification"})  # fmt: skip
    entries = [user(4, "x"), notice, user(6, "elsewhere", main)]
    assert metrics._membership(entries, BRANCH, "012") == [True, False, False]
    close = [
        user(4, "x"), cmd(5, "sdlc:close", "012", main), user(6, "yes", main),
        user(7, "<task-notification>done</task-notification>", main,
             origin={"kind": "task-notification"}),
        user(8, "next thing", main),
    ]  # fmt: skip
    assert metrics._membership(close, BRANCH, "012") == [True, True, True, True, False], (
        "a notice after close's approval doesn't end its run; what's typed next does"
    )


def test_no_text_leaves_a_human_event(tmp_path: Path) -> None:
    """R3: a human or harness event holds classes and flags, never what was said."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"),
        asst(1, "m1", text=f"{SENTINEL}?"), turn(1, 1), user(2, f"no {SENTINEL}"),
        user(3, SENTINEL, isCompactSummary=True),
    ])  # fmt: skip
    for e in events:
        if e["kind"] in ("human", "harness"):
            rest = {k: v for k, v in e.items() if k not in ("ts", "kind")}
            flags = {k: v for k, v in rest.items() if k not in ("reply", "words")}
            assert all(isinstance(v, bool) for v in flags.values()), e
            assert isinstance(rest.get("words", 0), int) and not isinstance(rest.get("words"), bool)
            assert rest.get("reply") in (None, "approve", "revise", "other")


def test_extra_kinds_round_trip_through_the_trailers(tmp_path: Path) -> None:
    """R4: `Sdlc-Extra` per stage with any, and `harness=`/`command=` on `Sdlc-Totals` always."""
    events = _events(tmp_path, _spec_session(
        turn(3, 1), cmd(4, "reload-plugins"),
        user(5, "<task-notification/>", origin={"kind": "task-notification"}),
    ) + [cmd(20, "sdlc:ship"), turn(21, 1), user(22, "yes")])  # fmt: skip
    lines = metrics.trailers(_summary(events))
    assert (
        "Sdlc-Extra: design after_gate=0 revise=0 asked=0 unprompted=1 interrupt=0 fix=0 harness=1 "
        "command=1"
    ) in lines
    assert not any(line.startswith("Sdlc-Extra: ship") for line in lines), "nothing extra there"
    back = metrics.parse_trailers("\n".join(lines))
    assert back["extra"]["design"]["unprompted"] == 1 and set(back["extra"]) == {"design"}
    assert (back["totals"]["harness"], back["totals"]["command"]) == (1, 1)
    assert back["stages"]["design"]["extra"] == 1


def test_an_after_gate_stop_names_the_skill_whose_gate_it_followed(tmp_path: Path) -> None:
    """169 R11: each `after_gate` stop keeps the gated skill whose span it fell in, written as one
    `Sdlc-AfterGate` line a skill and read back; the `Sdlc-Extra` lines are as they were."""
    events = _events(tmp_path, [
        *_spec_session(), turn(10, 1), user(11, "now plan it"),
        cmd(20, "sdlc:ship"), turn(21, 1), user(22, "yes"),
        turn(23, 1), user(24, "and the next one"), turn(25, 1), user(26, "then close it"),
    ])  # fmt: skip
    s = _summary(events)
    assert s["after_gate"] == {"sdlc:spec": 1, "sdlc:ship": 2}
    lines = metrics.trailers(s)
    assert [x for x in lines if x.startswith("Sdlc-AfterGate:")] == [
        "Sdlc-AfterGate: sdlc:ship stops=2", "Sdlc-AfterGate: sdlc:spec stops=1",
    ]  # fmt: skip
    extra = [x for x in lines if x.startswith("Sdlc-Extra:")]
    assert extra == [
        "Sdlc-Extra: design after_gate=1 revise=0 asked=0 unprompted=1 interrupt=0 fix=0 "
        "harness=0 command=0",
        "Sdlc-Extra: ship after_gate=2 revise=0 asked=0 unprompted=0 interrupt=0 fix=0 "
        "harness=0 command=0",
    ]
    back = metrics.parse_trailers("\n".join(lines))
    assert back["after_gate"] == {"sdlc:ship": {"stops": 2}, "sdlc:spec": {"stops": 1}}
    plain = metrics.trailers(_summary(_events(tmp_path / "b", _spec_session())))
    assert not any(x.startswith("Sdlc-AfterGate") for x in plain), "none written for none"


def test_close_names_each_skill_it_ran(tmp_path: Path) -> None:
    """One `Sdlc-Skill` line a plugin skill the change's events started, typed or by the
    Skill tool, each run counted; read back as `skills`. A commit without one is unrecorded."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"), turn(1, 1), user(2, "yes"),
        cmd(10, "sdlc:ship"), turn(11, 1), user(12, "fix all 2 first"),
        user(20, " /sdlc:ship"), *_skill_call(21, "sdlc:ship"), turn(22, 1), user(23, "yes"),
    ])  # fmt: skip
    s = _summary(events)
    assert s["skills"] == {"sdlc:ship": 2, "sdlc:spec": 1}
    lines = metrics.trailers(s)
    assert [x for x in lines if x.startswith("Sdlc-Skill:")] == [
        "Sdlc-Skill: sdlc:ship runs=2", "Sdlc-Skill: sdlc:spec runs=1",
    ]  # fmt: skip
    back = metrics.parse_trailers("\n".join(lines))
    assert back["skills"] == {"sdlc:ship": {"runs": 2}, "sdlc:spec": {"runs": 1}}
    assert "skills" not in metrics.parse_trailers("Sdlc-Mode: manual"), "unrecorded, never zero"


def test_the_factorys_build_gate_comes_first_and_its_decisions_are_questions(tmp_path) -> None:
    events = _events(tmp_path, [
        cmd(0, "sdlc-factory:build", "12"),
        turn(1, 1), user(2, "yes"),  # the run's approval
        turn(30, 28), user(31, "option b"),  # a blocking decision
    ])  # fmt: skip
    s = _summary(events, way="factory")
    build = s["stages"]["build"]
    assert (build["gate"], build["question"], build["extra"]) == (1, 1, 0)
    assert s["totals"]["required"] == 4, "the supervisor drafted the spec before its gate"


def test_a_revise_of_the_supervisors_spec_draft_is_a_question_and_the_yes_the_gate(
    tmp_path,
) -> None:
    """The supervisor shows the spec-writer's draft before its one WAIT: a revise of it comes first
    and is answered, but the gate is the first approval, never the revise."""
    events = _events(tmp_path, [
        cmd(0, "sdlc-factory:build", "12"),
        asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", "revise a requirement"),
        asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes"),  # the WAIT
        asst(5, "m3", [tool("AskUserQuestion", "q3")]), chose(6, "q3", "option b"),  # a decision
    ])  # fmt: skip
    stops = _summary(events, way="factory")["stops"]
    assert [(s["kind"], s["reply"]) for s in stops] == [
        ("question", "revise"), ("gate", "approve"), ("question", "other"),
    ]  # fmt: skip


@pytest.mark.parametrize("skill", ["sdlc-factory:build", "sdlc-factory:land"])
def test_show_the_details_is_never_the_approval(tmp_path, skill) -> None:
    """499 R6: `show the details` asks the same dialog again; it reads as no approval, so the
    `yes` after it is the gate and it is a question, in a build's span and a landing's."""
    assert metrics._reply("show the details") != "approve"
    events = _events(tmp_path, [
        cmd(0, skill, "12"),
        asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", "show the details"),
        asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes"),  # the WAIT
    ])  # fmt: skip
    stops = _summary(events, way="factory")["stops"]
    assert [(s["kind"], s["reply"]) for s in stops] == [
        ("question", "other"), ("gate", "approve"),
    ]  # fmt: skip


def test_a_close_on_main_is_found_in_a_session_read_after_a_tool_result(tmp_path) -> None:
    """`read_events` once reused its `ident` for a tool result's id, so every session read after
    the first tool result lost the change's number, and its typed close with it."""
    events = _events(
        tmp_path,
        [asst(0, "m1", [tool("Bash", "b1", command="ls")]), result(1, "b1")],
        [cmd(110, "sdlc:close", "12", "main"), turn(111, 1, "main")],
    )
    assert [e["name"] for e in events if e["kind"] == "skill"] == ["sdlc:close"]


def ask(t: float, ident: str, question: str, branch: str = "main") -> dict:
    """An `AskUserQuestion` call asking `question`, from the supervisor's session on `main`."""
    call = tool("AskUserQuestion", ident, questions=[{"question": question}])
    return asst(t, f"m-{ident}", [call], branch=branch)


def test_the_supervisor_gives_each_change_only_its_own_command_and_dialogs(tmp_path) -> None:
    """One supervisor session on `main` carries two changes: each change's span opens at the
    `/sdlc-factory:build` naming it and holds only the dialogs naming its `NNN-slug`, so the other
    change's command never closes it and its gate never lands in it."""
    folder = tmp_path / "projects" / "-made-up-repo"
    _write(folder, "supervisor", [
        cmd(0, "sdlc-factory:build", "12", "main"),
        cmd(1, "sdlc-factory:build", "13", "main"),
        ask(2, "q1", f"Run the factory on {OTHER}: at most 12 agent runs?"),
        chose(3, "q1", "yes", "main"),
        ask(4, "q2", f"Write this spec and run the factory on {BRANCH}?"),
        chose(5, "q2", "revise a requirement", "main"),
        ask(6, "q3", f"Write this spec and run the factory on {BRANCH}?"),
        chose(7, "q3", "yes", "main"),
        ask(8, "q4", f"{BRANCH}: D1, which store?"), chose(9, "q4", "option b", "main"),
    ])  # fmt: skip
    events = metrics.read_events([folder], BRANCH, "012", None)
    assert [e["name"] for e in events if e["kind"] == "skill"] == ["sdlc-factory:build"]
    stops = _summary(events, way="factory")["stops"]
    assert [(s["kind"], s["reply"]) for s in stops] == [
        ("question", "revise"), ("gate", "approve"), ("question", "other"),
    ]  # fmt: skip
    assert OTHER not in json.dumps(events, default=str), "no question text leaves"


def test_a_session_the_factory_ran_as_an_agent_is_a_run_of_its_role(tmp_path) -> None:
    """The factory runs each agent as a headless session in the change's worktree, by a session id
    it records: that session is one run of its role, its own read-only explorers runs of theirs,
    and none of it is the person's stages."""
    folder = tmp_path / "projects" / "-made-up-repo--claude-worktrees-012-reopen-drafts"
    _write(folder, "sess-b", [
        user(0, "Build it: plan.md first (Tier 2), then the code, test first."),
        asst(1, "m1", [tool("Agent", "a1", subagent_type="Explore")], tokens=5),
        asst(9, "m2", [tool("Edit", "e1", file_path="/x/drafts.py", new_string="a\nb",
                            old_string="a")], tokens=7),
        turn(10, 10),
    ])  # fmt: skip
    sub = folder / "sess-b" / "subagents"
    _write(sub, "agent-x1", [asst(2, "s1", tokens=3), asst(4, "s2", tokens=3)])
    (sub / "agent-x1.meta.json").write_text(
        json.dumps({"agentType": "Explore", "toolUseId": "a1"}), encoding="utf-8"
    )
    events = metrics.read_events([folder], BRANCH, "012", None, roles={"sess-b": "builder"})
    runs = {e["role"]: e for e in events if e["kind"] == "subagent"}
    assert set(runs) == {"builder", "Explore"}
    assert runs["builder"]["out"] == 12 and runs["Explore"]["out"] == 6
    assert not [e for e in events if e["kind"] in ("turn", "human", "skill")]
    assert [e.get("role") for e in events if e["kind"] == "edit"] == ["builder"]
    lines = metrics.trailers(_summary(events, way="factory"))
    assert any(line.startswith("Sdlc-Role: builder runs=1") for line in lines)
    assert any(line.startswith("Sdlc-Role: Explore runs=1") for line in lines)


def chose(t: float, ident: str, answer: str | None, branch: str = BRANCH, error: bool = False):
    """A dialog's result: the answer the person chose, or none (dismissed, timed out empty)."""
    answers = {"Write this?": answer} if answer is not None else {}
    return result(t, ident, error, branch, toolUseResult={"answers": answers})


def test_a_gate_answered_in_a_dialog_is_the_gate_and_other_dialogs_questions(tmp_path) -> None:
    events = _events(tmp_path, [
        cmd(0, "sdlc:intent"),
        asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", "O3 (Few stops)"),
        asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes"),  # the WAIT
        turn(5, 5),
    ])  # fmt: skip
    assert [e["reply"] for e in events if e["kind"] == "answer"] == ["other", "approve"]
    intent = _summary(events)["stages"]["intent"]
    assert (intent["gate"], intent["question"], intent["extra"]) == (1, 1, 0)
    assert intent["reply"] == ["approve"]


@pytest.mark.parametrize("first, second, reply", [
    ("yes", "3 fine", "approve"), ("revise", "4 smooth", "revise"),
])  # fmt: skip
def test_a_two_question_gate_reads_its_approval_from_the_first_answer(
    tmp_path, first, second, reply
) -> None:
    """190 R11: the retro's WAIT asks the approval and then the rating in one dialog; the answer
    is the first question's, so the rating never reads as the reply."""
    answers = {"Write the direction doc?": first, "How did it feel?": second}
    events = _events(tmp_path, [
        cmd(0, "sdlc:retro"),
        asst(1, "m1", [tool("AskUserQuestion", "q1")]),
        result(2, "q1", False, BRANCH, toolUseResult={"answers": answers}),
    ])  # fmt: skip
    assert [e["reply"] for e in events if e["kind"] == "answer"] == [reply]


def test_a_dialog_nobody_answered_is_a_question_and_never_the_gate(tmp_path) -> None:
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"),
        asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", None),  # dismissed
        asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes", error=True),
        turn(5, 5), user(6, "no, rethink the design"),
    ])  # fmt: skip
    assert not [e for e in events if e["kind"] == "answer"]
    design = _summary(events)["stages"]["design"]
    assert (design["gate"], design["question"], design["extra"]) == (1, 2, 0)
    assert design["reply"] == ["revise"]


def test_a_dialogs_wait_is_the_persons_time_never_the_agents(tmp_path) -> None:
    """Claude Code's turn duration leaves out the time a dialog waits, so the 42 minutes from the
    command to the turn's end record as a 2-minute turn, and the 40 are the person's."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"),
        asst(1, "m1", [tool("AskUserQuestion", "q1")]),
        chose(41, "q1", "yes"),  # answered after 40 minutes away
        turn(42, 2),
    ])  # fmt: skip
    design = _summary(events)["stages"]["design"]
    assert design["away"] == 40 * 60
    assert design["agent"] == pytest.approx(2 * 60)
    assert design["gate"] == 1


def test_a_revise_chosen_in_a_dialog_counts_as_rework(tmp_path) -> None:
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"),
        asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", "revise a requirement"),
        asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes"),
        turn(5, 5),
    ])  # fmt: skip
    s = _summary(events)
    assert s["stages"]["design"]["gate"] == 1 and s["stages"]["design"]["question"] == 1
    assert metrics.rework(events, s, None, None, 2)["revise"] == 1


def test_close_approved_in_a_dialog_ends_its_window_at_what_is_typed_next(tmp_path) -> None:
    events = _events(tmp_path, [
        cmd(110, "sdlc:close", "12", "main"),
        asst(111, "m1", [tool("AskUserQuestion", "q1")], branch="main"),
        chose(112, "q1", "yes", "main"),
        turn(113, 3, "main"),
        user(120, f"now something else: {SENTINEL}", "main"),  # after close's approval
        turn(121, 5, "main"),
    ])  # fmt: skip
    assert [e["ms"] for e in events if e["kind"] == "turn"] == [3 * 60_000]
    assert not [e for e in events if e["kind"] == "human" and not e["command"]]


@pytest.mark.parametrize(
    "text, reply",
    [("yes", "approve"), ("Yes, go ahead", "approve"), ("lgtm", "approve"),
     ("revise R3 first", "revise"), ("no, change the tier", "revise"),
     ("what does this do?", "other")],
)  # fmt: skip
def test_a_reply_is_kept_as_its_class_only(text: str, reply: str) -> None:
    assert metrics._reply(text) == reply


def test_tool_prompts_and_gate_runs_are_counted(tmp_path: Path) -> None:
    events = _events(tmp_path, [
        cmd(0, "sdlc:ship"),
        asst(1, "m1", [tool("Bash", "c1", command="./check.sh 2>&1 | tail -3")]),
        result(2, "c1", error=True, permissionDecision={"source": "user_temporary"}),
        asst(3, "m2", [tool("Bash", "c2", command="./check.sh")]),
        result(4, "c2"),
        asst(5, "m3", [tool("Bash", "c3", command="git status")]),
        result(6, "c3", permissionDecision={"source": "config"}),
    ])  # fmt: skip
    summary = _summary(events)
    ship = summary["stages"]["ship"]
    assert (ship["checks"], ship["checks_failed"], ship["prompts"]) == (2, 1, 1)
    assert summary["prompts"] == {"Bash:check.sh": {"asked": 1, "rejected": 0}}


@pytest.mark.parametrize("check", ["./check.sh", None])
def test_a_hand_gate_is_counted_as_a_check(tmp_path: Path, check) -> None:
    """091 R12: `sdlc.py gate` runs the base branch's check, so it is a `check` event like the
    command itself, failed on an error; with no `commands.check` set too. Nothing else is."""
    gate = "uv run --quiet --script /x/scripts/sdlc.py gate 012"
    status = gate.replace("gate 012", "status")
    quoted = "uv run --quiet --script '/a b/scripts/sdlc.py' gate 012"  # 168 R13
    events = _events(tmp_path, [
        cmd(0, "sdlc:ship"),
        asst(1, "m1", [tool("Bash", "g1", command=gate)]),
        result(2, "g1", error=True),
        asst(3, "m2", [tool("Bash", "g2", command=f"FOO=1 {gate} 2>&1 | tail -3")]),
        result(4, "g2"),
        asst(5, "m3", [tool("Bash", "g3", command=status)]),
        result(6, "g3"),
        asst(7, "m4", [tool("Bash", "g4", command=quoted)]),
        result(8, "g4"),
    ], check=check)  # fmt: skip
    ship = _summary(events)["stages"]["ship"]
    assert (ship["checks"], ship["checks_failed"]) == (3, 1)


def _decided(source: str, decision: str = "accept", **extra) -> dict:
    return {"decision": decision, "source": source, **extra}


def test_a_prompt_is_a_tool_the_person_was_asked_to_allow(tmp_path: Path) -> None:
    """R1: the person's own decisions on a tool, rejections included; never their questions or
    plan gates, which are `question` and `gate`, and never a rule, the mode or the classifier."""
    script = "FOO=1 uv run --quiet --script /x/scripts/sdlc.py accept 042"
    events = _events(tmp_path, [
        cmd(0, "sdlc:ship"),
        asst(1, "m1", [tool("Bash", "b1", command="git push -q origin main")]),
        result(2, "b1", permissionDecision=_decided("user_temporary", grantScope="once")),
        asst(3, "m2", [tool("Bash", "b2", command=script)]),
        result(4, "b2", permissionDecision=_decided("user_reject", "reject")),
        asst(5, "m3", [tool("AskUserQuestion", "q1", questions=[])]),
        result(6, "q1", permissionDecision=_decided("user_temporary", grantScope="once")),
        asst(7, "m4", [tool("ExitPlanMode", "p1")]),
        result(8, "p1", permissionDecision=_decided("user_temporary", grantScope="session")),
        asst(9, "m5", [tool("Bash", "b3", command="git status")]),
        result(10, "b3", permissionDecision=_decided("config", reasonType="classifier")),
        result(11, "gone", permissionDecision=_decided("user_temporary")),
    ])  # fmt: skip
    prompts = [(e["name"], e["rejected"]) for e in events if e["kind"] == "permission"]
    assert prompts == [
        ("Bash:git:push", False),
        ("Bash:sdlc.py:accept", True),
        ("unknown", False),
    ]
    summary = _summary(events)
    assert summary["totals"]["prompts"] == 3
    assert summary["prompts"]["Bash:sdlc.py:accept"] == {"asked": 1, "rejected": 1}
    ship = summary["stages"]["ship"]
    assert (ship["question"], ship["gate"]) == (1, 1)  # still counted, as a question and the plan


@pytest.mark.parametrize(
    ("command", "name"),
    [
        ("git -C /x/y push -q origin main", "Bash:git:push"),
        ("cd /x/y && make -j4 test", "Bash:make"),
        ('cd "$(git rev-parse --show-toplevel)" && ./scripts/client-report.sh --token abc',
         "Bash:client-report.sh"),
        ("uv run --quiet --script /x/plugins/factory/scripts/factory.py verdicts 042",
         "Bash:factory.py:verdicts"),
        ("uv run --group dev pytest -q", "Bash:uv"),
        ("gh issue view 41 --json state", "Bash:gh:issue"),
        ("echo 'unbalanced", "Bash:echo"),
        ("A=1 B=2", "Bash:unknown"),
        ("", "Bash:unknown"),
    ],
)  # fmt: skip
def test_a_prompt_is_named_by_its_program_never_its_arguments(command: str, name: str) -> None:
    """R2: the program's basename, and a fixed subcommand for git, gh and the plugin's scripts."""
    got = metrics._prompt_name("Bash", {"command": command})
    assert got == name
    assert not {"/", "=", " "} & set(got)


def test_a_tool_other_than_bash_is_named_by_the_tool() -> None:
    assert metrics._prompt_name("Edit", {"file_path": "/x/secret.txt"}) == "Edit"
    assert metrics._prompt_name("mcp__notes__search", {"q": "x"}) == "mcp__notes__search"
    assert metrics._prompt_name("", {}) == "unknown"


def test_the_modes_a_change_ran_in_are_kept_beside_its_prompts(tmp_path: Path) -> None:
    """R4: `auto` decides without asking, so a reader needs the mode to read zero prompts."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:ship"),
        user(1, "go on", permissionMode="auto"),
        user(2, "and on", permissionMode="plan"),
    ], [
        user(3, "more", permissionMode="default"),
    ])  # fmt: skip
    assert _summary(events)["totals"]["prompt_modes"] == "auto,default"
    assert (
        _summary(_events(tmp_path / "none", [cmd(0, "sdlc:ship")]))["totals"]["prompt_modes"] == "-"
    )


def test_prompts_round_trip_through_the_trailers(tmp_path: Path) -> None:
    """R3: `Sdlc-Prompt` lines and `prompts=` back out as written; no `permission=` any more."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:ship"),
        user(1, "go on", permissionMode="default"),
        asst(2, "m1", [tool("Bash", "b1", command="git push origin main")]),
        result(3, "b1", permissionDecision=_decided("user_reject", "reject")),
    ])  # fmt: skip
    lines = metrics.trailers(_summary(events))
    assert "Sdlc-Prompt: Bash:git:push asked=1 rejected=1" in lines
    assert not any("permission=" in line for line in lines)
    back = metrics.parse_trailers("\n".join(lines))
    assert back["prompts"] == {"Bash:git:push": {"asked": 1, "rejected": 1}}
    assert (back["totals"]["prompts"], back["totals"]["prompt_modes"]) == (1, "default")
    assert back["stages"]["ship"]["prompts"] == 1


def test_edits_are_kept_as_artifact_kinds(tmp_path: Path) -> None:
    base = f"/x/work/{BRANCH}"
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"),
        asst(1, "m1", [tool("Write", "w1", file_path=f"{base}/spec.md", content="a\nb\n")]),
        asst(2, "m2", [tool("Edit", "e1", file_path="/x/scripts/thing.py", new_string="x",
                            old_string="y\nz")]),
        asst(3, "m3", [tool("Edit", "e2", file_path="/x/tests/test_thing.py", new_string="x")]),
        asst(4, "m4", [tool("Edit", "e3", file_path="/x/README.md", new_string="x")]),
    ])  # fmt: skip
    edits = [e for e in events if e["kind"] == "edit"]
    assert [e["artifact"] for e in edits] == ["spec", "code", "test", "doc"]
    assert (edits[0]["added"], edits[1]["removed"]) == (2, 2)
    assert "/x/" not in json.dumps(events, default=str)


@pytest.mark.parametrize(
    "way, tier, plan, specced, required",
    [("manual", 2, False, False, 5), ("manual", 1, False, False, 3), ("manual", 1, True, False, 4),
     ("factory", 2, False, False, 4), ("factory", 2, False, True, 5),
     ("factory", 1, False, False, 4)],
)  # fmt: skip
def test_the_gates_each_way_of_running_requires(
    tmp_path, way, tier, plan, specced, required
) -> None:
    """A factory change's spec is drafted by the supervisor before its one gate, so it owes no
    spec gate, unless it ran a spec stage of its own; a Tier 1 never has one."""
    entries = [cmd(0, "sdlc:intent")]
    if plan:
        entries.append(asst(1, "m1", [tool("ExitPlanMode", "x1")]))
    if specced:
        entries.append(cmd(2, "sdlc-factory:spec"))
    s = _summary(_events(tmp_path, entries), way=way, tier=tier)
    assert s["totals"]["required"] == required
    assert s["totals"]["target"] == required + 1, "measured against its own gates, plus one"
    assert s["totals"]["allowance"] == 1


def test_an_allowance_of_zero_targets_the_gates_alone(tmp_path: Path) -> None:
    events = _events(tmp_path, [cmd(0, "sdlc:intent")])
    s = metrics.summarize(events, {}, {**CFG, "stop_allowance": 0}, "manual", 1)
    assert s["totals"]["target"] == s["totals"]["required"] == 3


# ---------------------------------------------------------------- trailers


def test_trailers_hold_numbers_and_names_and_read_back(tmp_path: Path) -> None:
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"), turn(5, 5), user(6, f"yes {SENTINEL}"),
        cmd(10, "sdlc:ship"), turn(12, 2), user(13, "yes"),
    ])  # fmt: skip
    s = _summary(events, {"011-first": None})
    s["coverage"] = f"transcripts=1 {s['coverage']}"
    lines = metrics.trailers(s)
    body = "\n".join(lines)
    assert all(line.startswith("Sdlc-") for line in lines)
    assert "/" not in body and "~" not in body and SENTINEL not in body
    back = metrics.parse_trailers(f"Close {BRANCH}\n\nIts artifacts are in abc.\n\n{body}")
    assert back["mode"] == "manual"
    assert back["coverage"] == "transcripts=1 stages=design,ship"
    assert back["totals"]["agent"] == 7 and back["totals"]["required"] == 5
    assert (back["totals"]["target"], back["totals"]["allowance"]) == (6, 1)
    assert back["stages"]["design"]["reply"] == ["approve"]
    assert back["stages"]["design"]["edits"] is None
    assert back["blocked"] == {"011-first": 0}


def test_history_alone_says_why_and_still_reads_back() -> None:
    s = metrics.history_summary(3 * 3600, "factory", 2, CFG, "no transcripts for this change")
    back = metrics.parse_trailers("\n".join(metrics.trailers(s)))
    assert back["coverage"] == "none: no transcripts for this change"
    assert back["totals"] == {"elapsed": 180, "required": 4, "target": 5, "allowance": 1}
    assert back["mode"] == "factory"


def test_where_a_change_started_reads_back_as_its_sha() -> None:
    body = "Close 001-x\n\nIts artifacts are in abc.\n\nSdlc-Mode: manual\nSdlc-Base: 158aa72\n"
    assert metrics.parse_trailers(body)["base"] == "158aa72"


def test_a_commit_without_trailers_reads_as_none() -> None:
    assert metrics.parse_trailers("Close 001-x\n\nIts artifacts are in abc.") is None
    assert metrics.parse_trailers(None) is None


def test_fixes_and_retirements_read_by_id_beside_the_rest() -> None:
    """Two lines of one key never overwrite each other, and the other keys read as before."""
    body = (
        "Close 001-x\n\nIts artifacts are in abc.\n\n"
        "Sdlc-Mode: manual\n"
        "Sdlc-Fixes: 2026-10-01-1 severity=high reported=2026-10-01 introduced_by=000-start\n"
        "Sdlc-Fixes: 2026-10-02-1 severity=low reported=2026-10-02 introduced_by=unknown\n"
        "Sdlc-Retired: 2026-10-03-1 severity=med reported=2026-10-03 reason=duplicate\n"
    )
    back = metrics.parse_trailers(body)
    assert back["mode"] == "manual"
    assert back["fixes"]["2026-10-01-1"] == {
        "severity": "high",
        "reported": "2026-10-01",
        "introduced_by": "000-start",
    }
    assert back["fixes"]["2026-10-02-1"]["severity"] == "low"
    assert back["retired"]["2026-10-03-1"]["reason"] == "duplicate"


# ---------------------------------------------------------------- rework within a change


def ev(t: float, kind: str, **kw) -> dict:
    """An event as `read_events` makes it, built directly."""
    return {"ts": T0 + timedelta(minutes=t), "kind": kind, **kw}


def skill(t: float, name: str) -> dict:
    return ev(t, "skill", name=name)


def say(t: float, reply: str) -> dict:
    return ev(t, "human", reply=reply, command=False)


def stage(t: float, to: str) -> dict:
    return ev(t, "stage", to=to)


def edit(t: float, artifact: str, added: int = 10, removed: int = 0, **kw) -> dict:
    return ev(t, "edit", artifact=artifact, added=added, removed=removed, **kw)


def check(t: float, ok: bool) -> dict:
    return ev(t, "check", ok=ok)


TOKENS = dict.fromkeys(("in", "cache_create", "cache_read", "out"), 1)


def _measure(events, factory=None, final=None, tier=2, way="manual"):
    s = _summary(events, way=way, tier=tier)
    done = metrics.rework(events, s, factory, final, tier)
    return s, done, metrics.happy(events, s, factory, tier, done)


# A change that goes through first time: each gate approved once, the gate green at once.
CLEAN = [
    skill(0, "sdlc:intent"), say(1, "approve"), stage(2, "plan"),
    skill(3, "sdlc:spec"), say(4, "approve"), edit(5, "spec"), stage(5, "design"),
    ev(6, "plan", action="enter"), ev(7, "plan", action="exit"), edit(8, "plan"),
    edit(9, "code", 300), edit(10, "test", 100), check(11, True), stage(12, "test"),
    check(13, True), skill(14, "sdlc:ship"), say(15, "approve"),
    skill(16, "sdlc:close"), say(17, "approve"),
]  # fmt: skip


# A factory change landed by `/sdlc-factory:land`: no ship or close skill of its own.
LANDED = [
    skill(0, "sdlc:intent"), say(1, "approve"), stage(2, "plan"),
    skill(3, "sdlc-factory:build"), say(4, "approve"), stage(5, "build"), edit(6, "code", 50),
    stage(7, "test"), skill(8, "sdlc-factory:land"),
]  # fmt: skip


@pytest.mark.parametrize("by, auto", [("auto", 1), ("person", 0)])
def test_a_landed_change_owes_one_gate_for_ship_and_close_and_an_auto_pass_is_apart(
    by, auto
) -> None:
    """One gate, the batch's, stands for ship's and close's; when it passed itself it is counted
    as `auto`, beside `stops`, never as the person's, and its ship and close read `auto`, which
    no first-time rate counts."""
    events = [*LANDED, say(9, "approve")] if by == "person" else LANDED
    s = metrics.summarize(events, {}, CFG, "factory", 1, by)
    assert s["required"] == ["intent", "run", "land"]
    unlanded = metrics.summarize(events, {}, CFG, "factory", 1)
    assert s["totals"]["auto"] == auto and s["totals"]["stops"] == unlanded["totals"]["stops"]
    back = metrics.parse_trailers("\n".join(metrics.trailers(s)))
    assert back["totals"]["auto"] == auto, "auto= reads back"
    first = metrics.happy(events, s, None, 1, metrics.rework(events, s, None, None, 1), 0, by)
    assert (first["ship"], first["close"]) == (("auto", "auto") if by == "auto" else ("yes", "yes"))


def test_landed_by_autopilot_is_its_own_value() -> None:
    """216 R3: `by=autopilot` reads back as itself, counted as `autopilot=1` beside `auto=0`, its
    ship and close marked `autopilot`, which no first-time rate counts, and its `unreviewed=`
    carried as a landing's: never read as `auto`, never as the person's."""
    tip = metrics.parse_trailers("Sdlc-Landed: by=autopilot unreviewed=1")
    assert tip["landed"]["by"] == "autopilot"
    s = metrics.summarize(LANDED, {}, CFG, "factory", 1, "autopilot")
    metrics.landed_unreviewed(s, tip)
    back = metrics.parse_trailers("\n".join(metrics.trailers(s)))
    assert back["totals"]["autopilot"] == 1 and back["totals"]["auto"] == 0
    assert back["totals"]["unreviewed"] == 1
    person = metrics.summarize([*LANDED, say(9, "approve")], {}, CFG, "factory", 1, "person")
    assert "autopilot" not in person["totals"], "only an autopilot landing says it"
    first = metrics.happy(LANDED, s, None, 1, metrics.rework(LANDED, s, None, None, 1), 0,
                          "autopilot")  # fmt: skip
    assert (first["ship"], first["close"]) == ("autopilot", "autopilot")
    # The same change landed by the person counts its ship and close; autopilot's counts neither.
    by_person = metrics.happy(LANDED, s, None, 1, metrics.rework(LANDED, s, None, None, 1), 0,
                              "person")  # fmt: skip
    counted = sum(by_person[st] in ("yes", "fixed", "no") for st in ("ship", "close"))
    assert counted and by_person["of"] - first["of"] == counted, (by_person, first)


def test_a_landing_gated_by_its_pull_request_reads_back_as_pr() -> None:
    """708 R11: `gate=pr`, a landing whose pull request's named checks were its gate, is one of
    `LANDED_GATES`, read back as written, and the module's contract names it."""
    assert "pr" in metrics.LANDED_GATES
    assert metrics.parse_trailers("Sdlc-Landed: by=person gate=pr")["landed"]["gate"] == "pr"
    doc = " ".join(metrics.__doc__.split())
    assert "`pr`, " in doc.split("`gate=<kind>`", 1)[1], "documented"


def test_sdlc_landed_reads_back_impact_and_proposed() -> None:
    """275 R5: a landing whose person changed the impact says so on `Sdlc-Landed`, `impact=` and
    `proposed=` before any `unreviewed=`, read back as fields of `landed`, and the module's
    contract documents both."""
    tip = metrics.parse_trailers("Sdlc-Landed: by=person impact=minor proposed=major unreviewed=2")
    assert tip["landed"] == {
        "by": "person",
        "impact": "minor",
        "proposed": "major",
        "unreviewed": 2,
    }
    unset = metrics.parse_trailers("Sdlc-Landed: by=person impact=patch proposed=unset")
    assert unset["landed"] == {"by": "person", "impact": "patch", "proposed": "unset"}
    doc = " ".join(metrics.__doc__.split())
    assert "`impact=<part>`" in doc and "`proposed=<part|unset>`" in doc, "documented"


@pytest.mark.parametrize("kind", ["full", "reused", "rest", "train", "none"])
def test_sdlc_landed_reads_back_how_it_was_gated(kind) -> None:
    """484 R11: `gate=<kind>`, last on `Sdlc-Landed`, reads back as `landed["gate"]` as written,
    beside the line's other fields; a line without it has no `gate`, and the module's contract
    names all five kinds and says a line without it is unknown, never a gate."""
    tip = metrics.parse_trailers(f"Sdlc-Landed: by=auto impact=minor proposed=major gate={kind}")
    assert tip["landed"] == {"by": "auto", "impact": "minor", "proposed": "major", "gate": kind}
    assert "gate" not in metrics.parse_trailers("Sdlc-Landed: by=person")["landed"]
    doc = " ".join(metrics.__doc__.split())
    assert "`gate=<kind>`" in doc, "documented"
    for word in ("`full`", "`reused`", "`rest`", "`train`", "`none`", "unknown, never a gate"):
        assert word in doc, word


@pytest.mark.parametrize(
    ("line", "kinds"),
    [
        ("by=person signals=finding,checks gate=full", ["finding", "checks"]),
        ("by=person signals=open gate=full", ["open"]),
        ("by=auto signals=none gate=reused", []),
        ("by=person gate=full", None),
        ("by=person signals=unknown gate=full", None),
        ("by=person signals=finding,smell gate=full", None),
    ],
)
def test_landed_signals_reads_what_a_landing_recorded(line, kinds) -> None:
    """817 R8: `signals=` on `Sdlc-Landed` reads back as the recorded kinds, `[]` for `none`, and
    None, unrecorded, for a line without it, for `unknown` or for any word outside
    `LANDED_SIGNALS`."""
    landed = metrics.parse_trailers(f"Sdlc-Landed: {line}")["landed"]
    assert metrics.landed_signals(landed) == kinds
    assert metrics.landed_signals(None) is None


@pytest.mark.parametrize("unreviewed", [2, "unknown"])
def test_a_landing_with_unreviewed_paths_carries_them_to_totals(unreviewed) -> None:
    """104 R15: `unreviewed=` on a landed change's `Sdlc-Landed` is carried to `Sdlc-Totals`,
    beside `auto=`, and reads back. It appears only on a landed change whose tip has the field."""
    tip = metrics.parse_trailers(f"Sdlc-Landed: by=person unreviewed={unreviewed}")
    s = metrics.summarize([*LANDED, say(9, "approve")], {}, CFG, "factory", 1, "person")
    metrics.landed_unreviewed(s, tip)
    back = metrics.parse_trailers("\n".join(metrics.trailers(s)))
    assert back["totals"]["unreviewed"] == unreviewed and back["totals"]["auto"] == 0
    bare = metrics.summarize(LANDED, {}, CFG, "factory", 1, "auto")
    metrics.landed_unreviewed(bare, metrics.parse_trailers("Sdlc-Landed: by=auto"))
    assert "unreviewed" not in bare["totals"], "a landing with nothing unreviewed"
    unlanded = metrics.summarize(LANDED, {}, CFG, "factory", 1)
    metrics.landed_unreviewed(unlanded, None)
    assert "unreviewed" not in unlanded["totals"], "never on a change no landing made"
    odd = metrics.summarize(LANDED, {}, CFG, "factory", 1, "person")
    metrics.landed_unreviewed(odd, metrics.parse_trailers("Sdlc-Landed: by=person unreviewed=x"))
    assert "unreviewed" not in odd["totals"], "an unreadable value is left out"


def test_a_land_typed_on_main_names_each_change_it_lands(tmp_path) -> None:
    """The supervisor's `/sdlc-factory:land 012 013` opens each change's span, so a dialog naming
    one change counts on it alone."""
    folder = tmp_path / "projects" / "-made-up-repo"
    _write(folder, "lander", [
        cmd(0, "sdlc-factory:land", "12 13", "main"),
        ask(1, "q1", f"Land {BRANCH} and {OTHER}, each closed and pushed?"),
        chose(2, "q1", "yes", "main"),
    ])  # fmt: skip
    for branch, ident in ((BRANCH, "012"), (OTHER, "013")):
        events = metrics.read_events([folder], branch, ident, None)
        assert [e["name"] for e in events if e["kind"] == "skill"] == ["sdlc-factory:land"]
        assert _summary(events, way="factory")["stages"]["ship"]["gate"] == 1


def test_a_clean_change_is_happy_at_every_stage_with_no_rework() -> None:
    _, done, first = _measure(CLEAN, final=400)
    assert first == {"intent": "yes", "design": "yes", "build": "yes", "test": "yes",
                     "ship": "yes", "close": "yes", "first": 6, "of": 6}  # fmt: skip
    assert done == {
        "spec_edits": 0, "spec_lines": 0, "plan_edits": 0, "plan_lines": 0, "revise": 0,
        "reenter": 0, "check_fail_first": 0, "check_fail": 0, "ship_reruns": 0,
        "written": 400, "final": 400, "rewrite": 100,
    }  # fmt: skip


def test_a_circling_change_counts_each_kind_of_rework() -> None:
    events = [
        skill(0, "sdlc:intent"), say(1, "revise"), say(2, "approve"), stage(3, "plan"),
        skill(4, "sdlc:spec"), say(5, "approve"), edit(6, "spec"), stage(6, "design"),
        ev(7, "plan", action="enter"), ev(8, "plan", action="exit"),
        ev(9, "plan", action="exit"),  # the first plan was sent back
        edit(10, "plan"), edit(11, "code", 300), edit(12, "plan", 4, 2),  # changed mid-build
        check(13, False), check(14, False), check(15, True), check(16, False),
        edit(17, "spec", 3, 1),  # the spec reworded after design
        skill(18, "sdlc:spec"), say(19, "approve"),  # back to design: a re-entry
        skill(20, "sdlc:ship"), say(21, "revise"),
        skill(22, "sdlc:ship"), say(23, "approve"),
        skill(24, "sdlc:close"), skill(25, "sdlc:close"),  # rerun after a refusal
    ]  # fmt: skip
    _, done, first = _measure(events, final=200)
    assert (done["spec_edits"], done["spec_lines"]) == (1, 4)
    assert (done["plan_edits"], done["plan_lines"]) == (1, 6)
    assert done["revise"] == 2 and done["reenter"] == 1
    assert (done["check_fail_first"], done["check_fail"]) == (2, 3)
    assert done["ship_reruns"] == 1
    assert (done["written"], done["final"], done["rewrite"]) == (300, 200, 150)
    assert first["intent"] == first["design"] == first["build"] == "no"
    assert first["ship"] == first["close"] == "no"
    assert (first["first"], first["of"]) == (0, 5) and first["test"] == "unknown"


# Ship run, stopped for its review's findings ("fix them", not a revise word), and run again.
RERUN = [
    *CLEAN[:14], skill(14, "sdlc:ship"), say(15, "approve"), say(15.5, "other"),
    skill(15.8, "sdlc:ship"), say(15.9, "approve"), *CLEAN[16:],
]  # fmt: skip


@pytest.mark.parametrize(
    "events, fixed, ship",
    [
        (CLEAN, 0, "yes"),
        (CLEAN, 2, "yes"),  # fixed inside one run's yes: first time, plainly
        (RERUN, 2, "fixed"),  # rerun only for its own review's findings
        (RERUN, 0, "no"),  # rerun with nothing the review fixed
        ([*RERUN[:-2], say(15.95, "revise"), *RERUN[-2:]], 2, "no"),  # the person revised
        # "fix all 5 first" inside one run: the review working, never a revise
        ([*CLEAN[:15], say(15.2, "fix"), *CLEAN[15:]], 1, "yes"),
        # "fix F1", then ship run again, the finding fixed
        ([*RERUN[:16], say(15.6, "fix"), *RERUN[16:]], 1, "fixed"),
    ],
    ids=[
        "one-run",
        "one-run-fixed",
        "rerun-for-findings",
        "rerun-for-else",
        "revised",
        "fix-all-in-one-run",
        "fix-then-rerun",
    ],  # fmt: skip
)
def test_a_ship_rerun_for_its_own_findings_reads_fixed(events, fixed, ship) -> None:
    s = _summary(events, way="manual", tier=2)
    done = metrics.rework(events, s, None, None, 2)
    first = metrics.happy(events, s, None, 2, done, fixed)
    assert first["ship"] == ship
    assert first["first"] == sum(first[k] in ("yes", "fixed") for k in metrics.HAPPY_STAGES)


@pytest.mark.parametrize(
    "text, reply",
    [
        ("fix all 5 first", "fix"),
        ("Fix F1", "fix"),
        ("fix F2 and F4, then commit", "fix"),
        ("fix the spec's second requirement", "revise"),
        ("commit without fixing, recording F2 as a nit", "other"),
        ("yes", "approve"),
    ],
)
def test_asking_for_the_reviews_fixes_is_its_own_reply_class(text: str, reply: str) -> None:
    assert metrics._reply(text) == reply


def test_a_failed_check_in_test_is_a_test_rework_not_a_build_one() -> None:
    events = [*CLEAN[:14], check(12.5, False), *CLEAN[14:]]
    _, done, first = _measure(events)
    assert first["build"] == "yes" and first["test"] == "no"
    assert (done["check_fail_first"], done["check_fail"]) == (0, 1)


@pytest.mark.parametrize(
    "path",
    [["build", "spike", "build"], ["plan", "spike", "design"], ["design", "spike", "plan"]],
)
def test_a_spike_and_the_way_back_are_never_rework(path: list[str]) -> None:
    events = [stage(0, path[0]), edit(1, "code", 5),
              stage(10, path[1]), edit(11, "code", 50, 40), check(12, False), say(13, "revise"),
              stage(30, path[2]), check(31, True)]  # fmt: skip
    s, done, _ = _measure(events)
    assert done["reenter"] == 0 and done["check_fail"] == 0 and done["revise"] == 0
    assert done["written"] == 5, "a spike's edits aren't written lines"
    spiked = metrics.spike(events, s)
    assert spiked["segments"] == 1 and spiked["elapsed"] == 20
    assert (spiked["edits"], spiked["lines"]) == (1, 90)


def test_a_change_without_a_spike_reports_none() -> None:
    assert metrics.spike(CLEAN, _summary(CLEAN)) is None


# ---------------------------------------------------------------- 584: a spike on a seed

SPIKE_BRANCH = "sdlc-spike/2026-12-26-10"
SPIKE_FIGURES = {"sessions": 1, "elapsed": 12, "agent": 8, "in": 3, "cache_create": 35,
                 "cache_read": 3500, "out": 35}  # fmt: skip


def _spike_dirs(tmp_path: Path) -> list[Path]:
    """A session that starts on the base branch and moves onto the spike's branch at minute 40,
    with a sub-agent it starts there; and an earlier spike's session on the same branch, all before
    minute 30."""
    folder = tmp_path / "projects" / "-made-up-repo"
    _write(folder, "s1", [
        user(20, "before the spike", "main"), asst(21, "m0", branch="main", tokens=7),
        turn(22, 1, "main"),
        user(40, "try it", SPIKE_BRANCH),
        asst(41, "m1", [tool("Agent", "a1")], SPIKE_BRANCH, tokens=10), turn(45, 4, SPIKE_BRANCH),
        asst(50, "m2", branch=SPIKE_BRANCH, tokens=20), turn(52, 2, SPIKE_BRANCH),
    ])  # fmt: skip
    sub = folder / "s1" / "subagents"
    _write(sub, "agent-a1", [user(41, "look", SPIKE_BRANCH),
                             asst(43, "x1", branch=SPIKE_BRANCH, tokens=5)])  # fmt: skip
    (sub / "agent-a1.meta.json").write_text(json.dumps({"agentType": "Explore", "toolUseId": "a1"}))
    _write(folder, "s0", [user(0, "an earlier spike", SPIKE_BRANCH),
                          asst(5, "o1", branch=SPIKE_BRANCH, tokens=99),
                          turn(6, 5, SPIKE_BRANCH)])  # fmt: skip
    return [folder]


def test_branch_figures_count_a_session_from_where_it_moves_onto_the_branch(tmp_path) -> None:
    """584 R13: a session that starts on the base branch is counted only from its first entry on
    the spike's branch: its earlier turn and tokens are not the spike's."""
    figures = metrics.branch_figures(_spike_dirs(tmp_path), SPIKE_BRANCH, _at(30))
    assert figures == SPIKE_FIGURES
    assert figures["cache_create"] != 7 + 10 + 20 + 5, "the turn on main is not counted"


def test_branch_figures_count_a_sub_agent_of_a_counted_session(tmp_path) -> None:
    """584 R13: a sub-agent the counted entries started adds its tokens and its time."""
    dirs = _spike_dirs(tmp_path)
    figures = metrics.branch_figures(dirs, SPIKE_BRANCH, _at(30))
    assert (figures["agent"], figures["out"]) == (6 + 2, 10 + 20 + 5)
    (dirs[0] / "s1" / "subagents" / "agent-a1.meta.json").write_text(
        json.dumps({"agentType": "Explore", "toolUseId": "elsewhere"})
    )
    alone = metrics.branch_figures(dirs, SPIKE_BRANCH, _at(30))
    assert (alone["agent"], alone["out"]) == (6, 30), "a sub-agent no counted call started"


def test_branch_figures_leave_out_an_earlier_spike_on_the_same_branch(tmp_path) -> None:
    """584 R13: entries on the branch before `since` are an earlier spike's: never counted; and
    with no entry on the branch since, there are no figures."""
    dirs = _spike_dirs(tmp_path)
    figures = metrics.branch_figures(dirs, SPIKE_BRANCH, _at(30))
    assert figures["sessions"] == 1 and figures["cache_create"] == 35
    every = metrics.branch_figures(dirs, SPIKE_BRANCH, _at(0))
    assert every["sessions"] == 2 and every["cache_create"] == 35 + 99
    assert metrics.branch_figures(dirs, SPIKE_BRANCH, _at(60)) is None
    assert metrics.branch_figures(dirs, "sdlc-spike/2026-12-26-11", _at(0)) is None


def _launch(t: float, call: str, run: object, branch: str = BRANCH) -> list[dict]:
    """A `Workflow` call and its result as Claude Code writes them: the run's id on the result's
    `toolUseResult`, the folder it names holding the run's agents."""
    launched = {"status": "async_launched", "taskType": "local_workflow", "runId": run}
    call_entry = asst(t, f"w{call}", [tool("Workflow", call)], branch)
    del call_entry["message"]["usage"]
    return [call_entry, result(t, call, branch=branch, toolUseResult=launched)]


def _with(path: Path, *added: dict) -> None:
    """A transcript with `added` among its entries, in time order."""
    entries = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    _write(path.parent, path.stem, sorted([*entries, *added], key=lambda e: e["timestamp"]))


def _workflow(folder: Path, session: str, run: str, agents: dict[str, tuple]) -> None:
    """A run's folder, `<session>/subagents/workflows/<run>/`: its journal, and each agent's
    transcript with the `.meta.json` beside it, which names no `toolUseId`."""
    runs = folder / session / "subagents" / "workflows" / run
    _write(runs, "journal", [{"type": "started"}])
    for name, (role, start, end, out, branch) in agents.items():
        ran = [user(start, "check it", branch), asst(end, f"z{name}", branch=branch, tokens=out)]
        _write(runs, f"agent-{name}", ran)
        (runs / f"agent-{name}.meta.json").write_text(
            json.dumps({"agentType": role, "inWorkflowRun": True}), encoding="utf-8"
        )


def _spike_with_workflows(tmp_path: Path) -> list[Path]:
    """The spike's session, launching one workflow on its branch in its window (two agents, 3 and
    4 minutes, 5 and 6 out), one before the window and one on the base branch."""
    dirs = _spike_dirs(tmp_path)
    _with(dirs[0] / "s1.jsonl", *_launch(23, "w0", "wf_main-1", "main"),
          *_launch(25, "w1", "wf_early-1", SPIKE_BRANCH),
          *_launch(46, "w2", "wf_spike-1", SPIKE_BRANCH))  # fmt: skip
    _workflow(dirs[0], "s1", "wf_spike-1", {
        "b1": ("workflow-subagent", 46, 49, 5, SPIKE_BRANCH),
        "b2": ("workflow-subagent", 46, 50, 6, SPIKE_BRANCH),
    })  # fmt: skip
    for run in ("wf_main-1", "wf_early-1"):
        _workflow(dirs[0], "s1", run, {"c1": ("workflow-subagent", 23, 33, 40, "main")})
    return dirs


def test_branch_figures_count_the_agents_of_a_workflow_launched_on_the_branch(tmp_path) -> None:
    """718: a workflow's agents, filed under the run's id with no `toolUseId`, are counted in
    tokens and minutes when its launch is on the branch and in the window, and only then."""
    figures = metrics.branch_figures(_spike_with_workflows(tmp_path), SPIKE_BRANCH, _at(30))
    assert (figures["agent"], figures["out"]) == (8 + 3 + 4, 35 + 5 + 6)
    assert figures["sessions"] == 1


def test_a_workflow_launched_twice_under_one_id_is_counted_once(tmp_path) -> None:
    """718: a run resumed under the same id is launched again into the same folder: read once."""
    dirs = _spike_with_workflows(tmp_path)
    _with(dirs[0] / "s1.jsonl", *_launch(51, "w3", "wf_spike-1", SPIKE_BRANCH))
    figures = metrics.branch_figures(dirs, SPIKE_BRANCH, _at(30))
    assert figures["out"] == 35 + 5 + 6


@pytest.mark.parametrize(
    "run", [None, 7, "wf_", "../wf_spike-1", "wf_spike-1/../../wf_spike-1", "wf_gone-1"]
)
def test_a_launch_that_names_no_readable_run_leaves_the_figures_as_they_were(tmp_path, run):
    """718: measuring never refuses: a launch with no `runId`, one not shaped `wf_<letters, digits,
    hyphens>` (a path in a transcript is never followed) or one whose folder is gone counts nothing
    and leaves the rest."""
    dirs = _spike_dirs(tmp_path)
    _with(dirs[0] / "s1.jsonl", *_launch(46, "w2", run, SPIKE_BRANCH))
    # What a path-shaped id would reach, were it followed.
    _workflow(dirs[0], "s1", "../wf_spike-1", {"b1": ("workflow-subagent", 46, 49, 5, "x")})
    assert metrics.branch_figures(dirs, SPIKE_BRANCH, _at(30)) == SPIKE_FIGURES


def test_a_change_s_events_hold_its_workflow_agents_under_their_own_types(tmp_path) -> None:
    """718: the change's workflow agents are `subagent` runs, each of its own type; one launched
    from entries that aren't the change's is left out, in the person's session and in one the
    factory ran as an agent."""
    folder = tmp_path / "projects" / "-made-up-repo"
    for session, roles in (("s0", None), ("s1", {"s1": "builder"})):
        _write(folder, session, [
            cmd(0, "sdlc-factory:build", "12"),
            *_launch(1, "w1", "wf_mine-1"),
            *_launch(2, "w2", "wf_other-1", OTHER),
        ])  # fmt: skip
        _workflow(folder, session, "wf_mine-1", {
            "b1": ("workflow-subagent", 1, 4, 5, BRANCH),
            "b2": ("sdlc:reviewer", 1, 3, 6, BRANCH),
        })  # fmt: skip
        _workflow(folder, session, "wf_other-1", {"c1": ("workflow-subagent", 2, 9, 40, OTHER)})
        events = metrics.read_events([folder], BRANCH, "012", None, roles)
        runs = sorted((e["role"], e["ms"], e["out"]) for e in events if e["kind"] == "subagent"
                      and e["role"] != "builder")  # fmt: skip
        assert runs == [("sdlc:reviewer", 2 * 60_000, 6), ("workflow-subagent", 3 * 60_000, 5)]
        (folder / f"{session}.jsonl").unlink()


SEED_ROWS = [
    {"seed": "2026-12-26-10", "started": "2026-12-26T01:00:00Z", "ended": "2026-12-26T02:00:00Z",
     "kept": True, "base": "1a2b3c4", "figures": SPIKE_FIGURES},
    {"seed": "2026-12-26-10", "started": "2026-12-26T03:00:00Z", "ended": "2026-12-26T04:00:00Z",
     "kept": False, "base": "1a2b3c4", "figures": None, "why": "metrics.transcripts is off"},
]  # fmt: skip


def test_a_seeds_spikes_alone_give_the_seed_keys_from_history() -> None:
    """584 R16: a change with seed rows and no spike of its own gets the line with the seed keys
    alone, measured from history too; a row with no figures counts, and adds to no sum."""
    s = metrics.history_summary(60, "factory", 2, CFG, "no transcripts for this change")
    assert metrics.spike([], s, seeded=SEED_ROWS) == {
        "seed": 2, "seed_kept": 1, "seed_elapsed": 12, "seed_agent": 8, "seed_in": 3,
        "seed_cache_create": 35, "seed_cache_read": 3500, "seed_out": 35,
    }  # fmt: skip
    assert metrics.spike(CLEAN, _summary(CLEAN), seeded=SEED_ROWS[1:]) == {
        "seed": 1,
        "seed_kept": 0,
    }, "no row has figures: each sum is left out, never 0"
    line = metrics.in_change_trailers({}, {}, metrics.spike([], s, seeded=SEED_ROWS))[-1]
    assert metrics.parse_trailers(line)["spike"]["seed_kept"] == 1


def test_a_seeds_spikes_follow_the_changes_own_spike_keys() -> None:
    """584 R16: with a spike of its own, its keys come first, as they were, then the seed's."""
    events = [stage(0, "build"), stage(10, "spike"), edit(11, "code", 50, 40), stage(30, "build")]
    s = _summary(events)
    own = metrics.spike(events, s)
    both = metrics.spike(events, s, seeded=SEED_ROWS)
    assert list(both)[: len(own)] == list(own) and {k: both[k] for k in own} == own
    assert (both["seed"], both["seed_kept"], both["seed_elapsed"]) == (2, 1, 12)


def test_no_seed_rows_change_nothing() -> None:
    """584 R16: a change with no rows gets exactly the line, or none, it got before."""
    assert metrics.spike(CLEAN, _summary(CLEAN), seeded=[]) is None
    events = [stage(0, "build"), stage(10, "spike"), edit(11, "code", 5), stage(30, "build")]
    s = _summary(events)
    assert metrics.spike(events, s, seeded=[]) == metrics.spike(events, s)


def test_a_stage_never_opened_is_unknown_and_tier_one_has_no_design() -> None:
    events = [ev(0, "tokens", **TOKENS), skill(1, "sdlc:ship"), say(2, "approve")]
    _, _, first = _measure(events, tier=1)
    assert "design" not in first
    assert first["intent"] == "unknown", "activity before any stage opens isn't the stage seen"
    assert (first["ship"], first["first"], first["of"]) == ("yes", 1, 1)


FACTORY = {
    "rounds": 2,
    "reviews": {"code": {"changes": 1, "requests": 3}, "test": {"changes": 0, "requests": 0}},
    "decision": "READY", "blocking": 1, "defaults": 2, "defaults_open": 1,
}  # fmt: skip


def test_the_factorys_rework_comes_from_its_files_and_its_builders_edits() -> None:
    events = [skill(0, "sdlc-factory:build"), say(1, "approve"),
              edit(5, "code", 120, role="builder"),
              ev(6, "subagent", role="builder", ms=1, **TOKENS)]  # fmt: skip
    _, done, first = _measure(events, FACTORY, final=80, way="factory")
    assert (done["written"], done["rewrite"]) == (120, 150), "the builder's lines count"
    assert (done["rounds"], done["changes"], done["escalate"]) == (2, 1, 0)
    assert (done["blocking"], done["defaults"], done["defaults_open"]) == (1, 2, 1)
    assert first["build"] == "no"
    one = {**FACTORY, "rounds": 1, "blocking": 0,
           "reviews": {"code": {"changes": 0, "requests": 0}}}  # fmt: skip
    assert _measure(events, one, way="factory")[2]["build"] == "yes"
    assert _measure(events, {**one, "decision": "ESCALATE"}, way="factory")[2]["build"] == "no"


def test_without_transcripts_only_the_commits_numbers_are_written() -> None:
    s = metrics.history_summary(60, "factory", 2, CFG, "no transcripts for this change")
    done = metrics.rework([], s, FACTORY, 80, 2)
    assert set(done) == {"final", "rounds", "changes", "escalate", "blocking", "defaults",
                         "defaults_open", "reviews"}, "absent, never a zero"  # fmt: skip
    assert "defaults_settled" not in metrics.rework([], s, None, 80, 2), "by hand: no key"
    first = metrics.happy([], s, FACTORY, 2, done)
    assert set(first.values()) - {0} == {"unknown"}


def test_the_walk_opens_the_same_segments_as_summarize() -> None:
    events = [*CLEAN, stage(18, "spike"), stage(19, "test")]
    walked: list[str] = []
    for _, st, _ in metrics._walk(events):
        if not walked or walked[-1] != st:
            walked.append(st)
    assert walked == [seg["stage"] for seg in _summary(events)["segments"]]


def test_the_new_lines_read_back_and_leave_012s_lines_as_they_were() -> None:
    events = [*CLEAN, stage(18, "spike"), edit(19, "code", 2)]
    s = _summary(events)
    s["coverage"] = f"transcripts=1 {s['coverage']}"
    before = metrics.trailers(s)
    done = metrics.rework(events, s, FACTORY, 400, 2)
    first = metrics.happy(events, s, FACTORY, 2, done)
    extra = metrics.in_change_trailers(done, first, metrics.spike(events, s))
    assert metrics.trailers(s) == before, "012's trailers are untouched"
    assert [ln.split(":")[0] for ln in extra] == [
        "Sdlc-Rework", "Sdlc-Review", "Sdlc-Review", "Sdlc-Happy", "Sdlc-Spike"]  # fmt: skip
    body = "\n".join(before + extra)
    assert "/" not in body and "~" not in body and SENTINEL not in body
    back = metrics.parse_trailers(body)
    assert back["rework"]["rewrite"] == 100 and back["rework"]["rounds"] == 2
    assert back["reviews"] == {"code": {"changes": 1, "requests": 3},
                               "test": {"changes": 0, "requests": 0}}  # fmt: skip
    assert back["happy"]["build"] == "no" and back["happy"]["first"] == 5
    assert back["spike"]["edits"] == 1 and back["stages"]["design"]["segments"] == 1


SUPERSEDED_LEDGER = """\
# Decisions

- [ ] D1 (builder round 1, blocking): Keep drafts 30 days or forever?
- [x] D2 (builder round 1, default): No badge on a shipped card. → superseded by D4
- [x] D3 (code round 1, default): Log the draft id? → decided: no
- [ ] D4 (builder round 2, default): Keep `was ESCALATE` on a card.
"""


def test_a_superseded_default_is_counted_but_not_open(tmp_path: Path) -> None:
    """105 R8: `_factory_files()` reads a superseded line, ticked by `decisions`, as no open
    default, with no edit to its copy of the ledger's pattern; `defaults` still counts it."""

    def git(*args: str) -> None:
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

    spec = importlib.util.spec_from_file_location("sdlc_superseded", ROOT / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sdlc)
    name = "008-reopen-drafts"
    git("init", "-q", "-b", "main")
    (tmp_path / "README.md").write_text("a repo\n", encoding="utf-8")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "init")
    git("checkout", "-q", "-b", name)
    folder = tmp_path / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    (folder / "decisions.md").write_text(SUPERSEDED_LEDGER, encoding="utf-8", newline="\n")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "built")
    found = sdlc.closing._factory_files(tmp_path, name)
    assert (found["blocking"], found["defaults"], found["defaults_open"]) == (1, 3, 1)


def test_the_metrics_read_a_verdict_and_a_decision_after_prose(tmp_path: Path) -> None:
    """140 R8: `_factory_files()` counts a round's verdict and changes, and the decision, where
    each follows prose, as `verdicts` reads them; a reply whose verdicts disagree counts none."""

    def git(*args: str) -> None:
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

    spec = importlib.util.spec_from_file_location("sdlc_prose", ROOT / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sdlc)
    name = "008-reopen-drafts"
    git("init", "-q", "-b", "main")
    (tmp_path / "README.md").write_text("a repo\n", encoding="utf-8")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "init")
    git("checkout", "-q", "-b", name)
    folder = tmp_path / ".sdlc" / "work" / name
    (folder / "reviews" / "round-1").mkdir(parents=True)
    (folder / "decision.md").write_text("I read every round.\n\nDECISION: READY\n", "utf-8")
    (folder / "reviews" / "round-1" / "code.md").write_text(
        "Status: read.\nVERDICT: CHANGES\n- CHANGE: src/drafts.py:3: saves twice\n", "utf-8"
    )
    (folder / "reviews" / "round-1" / "test.md").write_text(
        "Hmm.\nVERDICT: PASS\nVERDICT: CHANGES\n- CHANGE: tests/x.py: one\n", "utf-8"
    )
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "built")
    found = sdlc.closing._factory_files(tmp_path, name)
    assert found["decision"] == "READY"
    assert found["reviews"]["code"] == {"changes": 1, "requests": 1}
    assert found["reviews"]["test"]["changes"] == 0


def test_a_settled_default_is_counted_apart(tmp_path: Path) -> None:
    """137 R11: a line the approver settled is a default, no open one, and `defaults_settled`;
    its sub-lines are no lines of the ledger."""

    def git(*args: str) -> None:
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

    spec = importlib.util.spec_from_file_location("sdlc_settled", ROOT / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sdlc)
    name = "008-reopen-drafts"
    git("init", "-q", "-b", "main")
    (tmp_path / "README.md").write_text("a repo\n", encoding="utf-8")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "init")
    git("checkout", "-q", "-b", name)
    folder = tmp_path / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    ledger = SUPERSEDED_LEDGER + (
        "  - OPTION: keep it — the card says what happened; one more badge\n"
        "- [x] D5 (code round 2, default): Page at 50? → settled by the approver: spec R2\n"
    )
    (folder / "decisions.md").write_text(ledger, encoding="utf-8", newline="\n")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "built")
    found = sdlc.closing._factory_files(tmp_path, name)
    assert (found["blocking"], found["defaults"], found["defaults_open"],
            found["defaults_settled"]) == (1, 4, 1, 1)  # fmt: skip
    done = metrics.rework([], {}, {**FACTORY, "defaults_settled": 1}, None, 2)
    assert done["defaults_settled"] == 1


def test_both_intent_yes_answers_read_as_approval() -> None:
    """093 R9: intent's two yes answers, by hand and for the factory, are both the gate's yes."""
    assert metrics._reply("yes, by hand") == "approve"
    assert metrics._reply("yes, for the factory") == "approve"


# ---------------------------------------------------------------- words and tool calls (118)


def test_words_are_counted_and_no_text_leaves(tmp_path: Path) -> None:
    """R1: a typed reply's words, a command's name and arguments; never the text itself."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec", "12 reopen"), turn(1, 1), user(2, f"yes {SENTINEL}"),
        cmd(10, "sdlc:ship"), turn(11, 1), user(12, "fix all please"),
    ])  # fmt: skip
    humans = [e["words"] for e in events if e["kind"] == "human"]
    assert humans == [3, 1 + len(SENTINEL.split()), 1, 3]
    s = _summary(events)
    assert (s["stages"]["design"]["words"], s["stages"]["ship"]["words"]) == (9, 4)
    assert s["totals"]["words"] == 13
    lines = metrics.trailers(s)
    body = "\n".join(lines)
    assert SENTINEL not in json.dumps(events, default=str) and SENTINEL not in body
    back = metrics.parse_trailers(body)
    assert back["stages"]["design"]["words"] == 9 and back["totals"]["words"] == 13


def test_every_tool_call_is_counted_with_its_error(tmp_path: Path) -> None:
    """R2: each `tool_use`, named as a prompt is, with its result's `is_error`; one with no
    result has no error. A factory agent's session counts its calls with its role."""
    folder = tmp_path / "projects" / "-made-up-repo"
    _write(folder, "s0", [
        cmd(0, "sdlc:ship"),
        asst(1, "m1", [tool("Bash", "b1", command="git -C /x push origin main"),
                       tool("Read", "r1", file_path="/x/secret.py")]),
        result(2, "b1", error=True),
        result(2, "r1"),
        asst(3, "m2", [tool("Bash", "b2", command="git status")]),  # interrupted: no result
    ])  # fmt: skip
    _write(folder, "builder", [
        user(4, "build it"),
        asst(5, "m3", [tool("Edit", "e1", file_path="/x/a.py", new_string="x")]),
        result(6, "e1"),
    ])  # fmt: skip
    events = metrics.read_events([folder], BRANCH, "012", None, {"builder": "builder"})
    calls = [(e["name"], e["error"], e.get("role")) for e in events if e["kind"] == "tool"]
    assert calls == [
        ("Bash:git:push", True, None), ("Read", False, None), ("Bash:git:status", None, None),
        ("Edit", False, "builder"),
    ]  # fmt: skip
    assert "/x/" not in json.dumps(events, default=str)
    s = _summary(events)
    assert s["tools"]["Bash:git:push"] == {"calls": 1, "errors": 1, "ship": 1}
    assert s["tools"]["Edit"] == {"calls": 1, "errors": 0, "ship": 1}
    assert s["totals"]["tools"] == 4
    assert s["stages"]["ship"]["tools"]["Read"] == 1


def test_tool_lines_round_trip(tmp_path: Path) -> None:
    """R3: one `Sdlc-Tool` line a name, `tools=` on the totals, read back as written."""
    events = _events(tmp_path, [
        cmd(0, "sdlc:spec"),
        asst(1, "m1", [tool("Grep", "g1", pattern="x")]),
        result(2, "g1"),
        cmd(3, "sdlc:ship"),
        asst(4, "m2", [tool("Grep", "g2", pattern="y"), tool("Bash", "b1", command="make")]),
        result(5, "g2", error=True),
        result(5, "b1"),
    ])  # fmt: skip
    lines = metrics.trailers(_summary(events))
    assert "Sdlc-Tool: Grep calls=2 errors=1 design=1 ship=1" in lines
    assert "Sdlc-Tool: Bash:make calls=1 errors=0 ship=1" in lines
    back = metrics.parse_trailers("\n".join(lines))
    assert back["tools"] == {
        "Bash:make": {"calls": 1, "errors": 0, "ship": 1},
        "Grep": {"calls": 2, "errors": 1, "design": 1, "ship": 1},
    }
    assert back["totals"]["tools"] == 3


def test_a_close_from_before_tool_lines_is_unrecorded() -> None:
    """R3, R8: no `tools=` is unrecorded, never no calls; history alone writes none either."""
    old = "Sdlc-Mode: manual\nSdlc-Totals: elapsed=10 agent=5 prompts=0 out=7"
    back = metrics.parse_trailers(old)
    assert "tools" not in back["totals"] and "words" not in back["totals"]
    assert "tools" not in back
    s = metrics.history_summary(600, "manual", 1, CFG, "metrics.transcripts is off")
    lines = metrics.trailers(s)
    assert not any(line.startswith("Sdlc-Tool:") or "tools=" in line for line in lines)


def test_a_cleared_escalation_still_measures_as_escalate(tmp_path: Path) -> None:
    """145 R14: every reason cleared (a look acknowledged, a gate green by hand) leaves the
    approver's call as measuring reads it, since `decision.md` is never rewritten; the look line
    counts in no ledger figure."""

    def git(*args: str) -> None:
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

    spec = importlib.util.spec_from_file_location("sdlc_cleared", ROOT / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sdlc)
    name = "008-reopen-drafts"
    git("init", "-q", "-b", "main")
    (tmp_path / "README.md").write_text("a repo\n", encoding="utf-8")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "init")
    git("checkout", "-q", "-b", name)
    folder = tmp_path / ".sdlc" / "work" / name
    (folder / "build").mkdir(parents=True)
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\n- ESCALATED: gate: red\n- ESCALATED: look: odd\n", encoding="utf-8"
    )
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] D1 (approver round 1, look): odd → decided: seen\n",
        encoding="utf-8",
        newline="\n",
    )
    (folder / "build" / "gate.md").write_text(
        "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\n", encoding="utf-8"
    )
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "built")
    found = sdlc.closing._factory_files(tmp_path, name)
    assert found["decision"] == "ESCALATE"
    assert (found["blocking"], found["defaults"], found["defaults_open"]) == (0, 0, 0)
    assert "gate_fail" not in found, "the hand gate's record is no round's gate"


def test_sdlcs_reasons_and_newest_round_are_the_factorys(tmp_path: Path) -> None:
    """145: `factory_reasons()` reads a decision as `escalation_reasons()` does, and
    `factory_newest_round()` is `newest_round()`, on one folder as it grows."""

    def load(path: Path, name: str):
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    sdlc = load(ROOT / "scripts" / "sdlc.py", "sdlc_for_reasons")
    factory = load(ROOT / "plugins" / "factory" / "scripts" / "factory.py", "factory_reasons")
    folder = tmp_path / "008-reopen-drafts"
    folder.mkdir()
    text = (
        "DECISION: ESCALATE\n\n- ESCALATED: D2: the product's call\n- ESCALATED: gate: red\n"
        "  - ESCALATED: look: odd at 390px\n- ESCALATED: taste: flat\n- ESCALATED: D3x: what\n"
        "- ESCALATED: no word here\n"
        # 246 R11: both wrapped forms, the backticks inside kept, and a quote that is no reason.
        "`- ESCALATED: look: the `drafts` page — odd`\n- `ESCALATED: gate: `x` red`\n"
        "> - ESCALATED: look: quoted\n`- ESCALATED: D4: wrapped default`\n"
        # 262: a Reconsider section is one more look, last.
        "\n## Reconsider the approach\n\nSplit it. Then retry.\n"
    )
    (folder / "decision.md").write_text(text, encoding="utf-8")
    assert sdlc.run_records.reasons(text.splitlines()) == factory.escalation_reasons(folder)
    assert len(factory.escalation_reasons(folder)) == 7
    for files, want in (([], 0), (["build/round-1.md"], 1),
                        (["reviews/round-2/code.md", "build/round-1.md"], 2),
                        (["build/round-3.restart.md", "build/round-3.gate.md"], 2)):  # fmt: skip
        for rel in files:
            (folder / rel).parent.mkdir(parents=True, exist_ok=True)
            (folder / rel).write_text("x\n", encoding="utf-8")
        assert sdlc.run_records.newest_round(folder) == want, files


# ---------------------------------------------------------------- how an agent worked


@pytest.mark.parametrize(
    "command, writes",
    [
        ("echo x > notes.txt", True),
        ("echo x >> notes.txt", True),
        ("echo x 1> notes.txt", True),
        ("printf x | tee notes.txt", True),
        ("sed -i '' 's/a/b/' lib.py", True),
        ("perl -pi -e 's/a/b/' lib.py", True),
        ("patch -p1 < fix.diff", True),
        ("git apply fix.diff", True),
        ("python3 -c \"from pathlib import Path; Path('a').write_text('x')\"", True),
        ("uv run python -c \"open('a', 'w').write('x')\"", True),
        ("python3 - <<'EOF'\nimport pathlib\npathlib.Path('a').write_text('x')\nEOF", True),
        ("cat > lib.py <<'EOF'\nx = 1\nEOF", True),
        ("pytest -q 2>&1 | tail", False),
        ("make > /dev/null", False),
        ("echo x > /tmp/scratch.txt", False),
        ('echo x > "$TMPDIR/scratch.txt"', False),
        ("grep '>' lib.py", False),
        ("sed -n '1,5p' lib.py", False),
        ("python3 -c \"print(open('lib.py').read())\"", False),
        ("cat <<'EOF'\nx > y\nEOF", False),
        # 423: PowerShell's own cmdlets that write a file, and their unambiguous aliases.
        ("Set-Content -Path lib.py -Value 'x = 1'", True),
        ("set-content lib.py 'x = 1'", True),
        ("'x' | Out-File -FilePath notes.txt -Encoding utf8", True),
        ("Add-Content notes.txt 'more'", True),
        ("New-Item -ItemType File -Path notes.txt", True),
        ("New-Item notes.txt -Value 'x'", True),
        # A `Bash` call's `ac` is the accounting command, its `ni` @antfu/ni's: neither writes.
        ("ac -p", False),
        ("ac -d", False),
        ("ni --version", False),
        ("New-Item -ItemType Directory -Path build", False),
        ("New-Item -ItemType:Directory build", False),
        ("Get-Content lib.py | Select-String 'x'", False),
        ("Test-Path out.log", False),
    ],
)
def test_a_shell_edit_is_known_by_its_command(command: str, writes: bool) -> None:
    """R3: a `Bash` command writes a file by the named shapes alone; 423: a `PowerShell` one by
    its cmdlets too. A cmdlet row is read as a `PowerShell` call as well (609): `PS_WRITES`
    applies to either tool."""
    assert metrics._shell(command, None)[0] is writes
    if command.split()[0].lower() in metrics.PS_WRITES:
        assert metrics._shell(command, None, "PowerShell")[0] is writes


@pytest.mark.parametrize(
    "command, writes",
    [
        ("ac notes.txt 'more'", True),
        ("ni notes.txt", True),
        ("NI notes.txt", True),
        ("ni -ItemType Directory build", False),
        ("Get-Content lib.py", False),
    ],
)
def test_a_powershell_alias_writes_only_in_powershell(command: str, writes: bool) -> None:
    """423: `ac` and `ni` are `Add-Content` and `New-Item` only in a `PowerShell` call."""
    assert metrics._shell(command, None, "PowerShell")[0] is writes
    assert metrics._shell(command, None, "Bash")[0] is False


@pytest.mark.parametrize(
    "command, check, test",
    [
        ("uv run --group dev pytest -q", None, True),
        ("./check.sh 2>&1 | tail", "./check.sh", True),
        ("python -m pytest tests", None, True),
        ("cd x && CI=1 npx jest", None, True),
        ("cargo test", None, True),
        ("npm test", None, True),
        ('uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py gate 012', None, True),
        ("uv run --quiet --script /x/plugins/factory/scripts/factory.py check 155", None, True),
        ("uv run --quiet --script '/a b/scripts/factory.py' check 155", None, True),
        ("uv run --quiet --script '/a b/scripts/sdlc.py' gate 012", None, True),
        ("npx --yes pnpm test", None, True),
        ("uvx --quiet tox", None, True),
        ("uv run --quiet --script /x/scripts/factory.py land-check", None, False),
        ("uv run --quiet --script /x/scripts/factory.py gate 155", None, False),
        ("grep pytest x", None, False),
        ("cat pytest.ini", None, False),
        ("go build ./...", None, False),
    ],
)
def test_a_test_run_is_known_by_its_program(command: str, check, test: bool) -> None:
    """R5: the host's check, the hand gate, the factory's `check` (155 R11), or a known runner past
    `uv run`, `npx`, `python -m` and `VAR=`: never a word that only names one, nor the factory's
    `gate` or `land-check`, which the script runs, not an agent."""
    assert metrics._shell(command, check)[2] is test


@pytest.mark.parametrize(
    "command, bg", [("pytest -q &", True), ("sleep 5 & ", True), ("a && b", False),
                    ("make 2>&1", False), ("a &\nb", True), ("sleep 5 & echo hi", True),
                    ("make &> log", False), ("cat <&3", False), ("a |& b", False),
                    ("echo 'a & b'", False), ("echo a \\& b", False),
                    ("curl x?a=1&b=2", True), ("curl 'x?a=1&b=2'", False)],
)  # fmt: skip
def test_a_command_ending_in_a_lone_ampersand_goes_to_the_background(command, bg) -> None:
    """R4: the `&` half; the result's half is read from the transcript below. An unquoted `&`
    inside a URL backgrounds the command before it, as the shell runs it (174 R10)."""
    assert metrics._shell(command, None)[1] is bg


BEHAVIOURS = ("edits", "shell_edits", "bg", "tool_errors", "test_runs", "broke")
WORKTREE = "-made-up-repo--claude-worktrees-012-reopen-drafts"


def said(t: float, ident: str, text: str, error: bool = False, **kw) -> dict:
    """A tool's result whose output is `text`."""
    block = {"type": "tool_result", "tool_use_id": ident, "is_error": error, "content": text}
    return user(t, [block], **kw)


def _role_events(
    tmp_path: Path,
    sessions: dict,
    roles: dict,
    models: dict | None = None,
    check: str | None = None,
) -> list:
    folder = tmp_path / "projects" / WORKTREE
    for name, entries in sessions.items():
        _write(folder, name, entries)
    return metrics.read_events([folder], BRANCH, "012", check, roles, models=models)


def _role_line(events: list, role: str = "builder") -> dict:
    back = metrics.parse_trailers("\n".join(metrics.trailers(_summary(events, way="factory"))))
    return back["roles"][role]


ONE_OF_EACH = [
    user(0, "Build it."),
    asst(1, "m1", [tool("Edit", "e1", file_path="/x/a.py", new_string="x", old_string="y")]),
    result(2, "e1"),
    asst(3, "m2", [tool("Bash", "b1", command="uv run --group dev pytest -q 2>&1 | tail")]),
    said(4, "b1", "E   SyntaxError: invalid syntax", error=True),
    asst(5, "m3", [tool("Bash", "b2", command="sed -i '' 's/a/b/' /x/a.py")]),
    result(6, "b2"),
    asst(7, "m4", [tool("Bash", "b3", command="sleep 100", run_in_background=True)]),
    said(8, "b3", "Command running in background",
         toolUseResult={"stdout": "", "stderr": "", "backgroundTaskId": "bt1"}),
    asst(9, "m5", [tool("Read", "r1", file_path="/x/a.py")]),  # interrupted: no result
]  # fmt: skip


def test_a_role_s_behaviours_are_counted_from_its_transcript(tmp_path: Path) -> None:
    """R1, R2: one of each behaviour, each counted once; an interrupted call adds nothing."""
    events = _role_events(tmp_path, {"sess-b": ONE_OF_EACH}, {"sess-b": "builder"})
    line = _role_line(events)
    assert {k: line.get(k) for k in BEHAVIOURS} == dict.fromkeys(BEHAVIOURS, 1)
    assert line["runs"] == 1


def test_a_backgrounded_command_is_known_by_its_result(tmp_path: Path) -> None:
    """R4: `run_in_background`, the harness moving a long command there, and a trailing `&`; a
    plain `a && b` is none of them."""
    entries = [
        user(0, "Build it."),
        asst(1, "m1", [tool("Bash", "b1", command="./check.sh", run_in_background=True)]),
        said(2, "b1", "running", toolUseResult={"stdout": "", "backgroundTaskId": "bt1"}),
        asst(3, "m2", [tool("Bash", "b2", command="uv run pytest -q | tail")]),
        said(4, "b2", "moved", toolUseResult={"stdout": "", "stderr": "", "interrupted": False,
                                              "backgroundTaskId": "bt2",
                                              "timedOutAfterMs": 120000}),
        asst(5, "m3", [tool("Bash", "b3", command="make serve &")]),
        said(6, "b3", ""),
        asst(7, "m4", [tool("Bash", "b4", command="git status && git diff")]),
        said(8, "b4", "", toolUseResult={"stdout": "", "stderr": ""}),
    ]  # fmt: skip
    events = _role_events(tmp_path, {"sess-b": entries}, {"sess-b": "builder"})
    assert _role_line(events)["bg"] == 3


@pytest.mark.parametrize(
    "edit, output, broke",
    [
        (True, "E   SyntaxError: invalid syntax", 1),
        (True, "ModuleNotFoundError: No module named 'drafts'", 1),
        (False, "E   SyntaxError: invalid syntax", 0),
        (True, "E   assert 1 == 2\n1 failed", 0),
    ],
)
def test_a_broken_build_is_a_failed_parse_after_an_edit(tmp_path, edit, output, broke) -> None:
    """R6: a test run that couldn't parse or import, with an edit since the last run; never the
    same output with no edit before it, nor a failing assertion."""
    entries = [user(0, "Build it.")]
    if edit:
        entries += [asst(1, "m1", [tool("Write", "w1", file_path="/x/a.py", content="x")]),
                    result(2, "w1")]  # fmt: skip
    entries += [
        asst(3, "m2", [tool("Bash", "b1", command="python -m pytest -q")]),
        said(4, "b1", output, error=True),
        asst(5, "m3", [tool("Bash", "b2", command="python -m pytest -q")]),  # no edit since
        said(6, "b2", output, error=True),
    ]
    events = _role_events(tmp_path, {"sess-b": entries}, {"sess-b": "builder"})
    line = _role_line(events)
    assert line["broke"] == broke and line["test_runs"] == 2


def test_a_broken_build_is_read_from_text_blocks_too(tmp_path: Path) -> None:
    """R6: a result's output as a list of text blocks, the other shape a transcript holds."""
    entries = [
        user(0, "Build it."),
        asst(1, "m1", [tool("Bash", "b0", command="echo x > a.py")]),
        result(2, "b0"),
        asst(3, "m2", [tool("Bash", "b1", command="pytest")]),
        user(4, [{"type": "tool_result", "tool_use_id": "b1", "is_error": True,
                  "content": [{"type": "text", "text": "ERROR collecting tests/test_a.py"}]}]),
    ]  # fmt: skip
    events = _role_events(tmp_path, {"sess-b": entries}, {"sess-b": "builder"})
    line = _role_line(events)
    assert (line["shell_edits"], line["broke"]) == (1, 1)


def test_a_role_s_tools_are_listed_by_name(tmp_path: Path) -> None:
    """R7: one `Sdlc-Calls` line a role, every name it called with its count, sorted, never
    more than `Sdlc-Tool` counts for the name."""
    builder = [
        user(0, "Build it."),
        asst(1, "m1", [tool("Bash", "b1", command="sed -n '1,5p' /x/a.py"),
                       tool("Bash", "b2", command="sed -i '' 's/a/b/' /x/a.py")]),
        result(2, "b1"), result(2, "b2"),
        asst(3, "m2", [tool("Edit", "e1", file_path="/x/a.py", new_string="x", old_string="y")]),
        result(4, "e1"),
    ]  # fmt: skip
    reviewer = [user(5, "Review it."), asst(6, "m3", [tool("Bash", "b3", command="sed -n 1p a")]),
                result(7, "b3")]  # fmt: skip
    events = _role_events(tmp_path, {"sess-b": builder, "sess-r": reviewer},
                          {"sess-b": "builder", "sess-r": "code"})  # fmt: skip
    lines = metrics.trailers(_summary(events, way="factory"))
    assert "Sdlc-Calls: builder Bash:sed=2 Edit=1" in lines
    assert "Sdlc-Calls: code Bash:sed=1" in lines
    back = metrics.parse_trailers("\n".join(lines))
    for name, row in back["tools"].items():
        assert sum(c.get(name, 0) for c in back["calls"].values()) <= row["calls"]
    assert back["calls"]["builder"] == {"Bash:sed": 2, "Edit": 1}


def test_a_powershell_call_is_counted_as_a_bash_one(tmp_path: Path) -> None:
    """330 R6: a `PowerShell` call is named `PowerShell:<program>[:<subcommand>]`, its writes,
    background runs and test runs counted by `_shell()` as a `Bash` call's, and its run of the
    host's check is a `check` event, as `stream-powershell-calls.jsonl`'s calls are shaped."""
    factory_check = "uv run --quiet --script /x/plugins/factory/scripts/factory.py check 012"
    builder = [
        user(0, "Build it."),
        asst(1, "m1", [tool("PowerShell", "p1", command="git push -q origin main")]),
        result(2, "p1"),
        asst(3, "m2", [tool("PowerShell", "p2", command="./check.sh")]),
        said(4, "p2", "Exit code 1\n1 failed", error=True),
        asst(5, "m3", [tool("PowerShell", "p3", command="echo x > a.py")]),
        result(6, "p3"),
        asst(7, "m4", [tool("PowerShell", "p4", command=factory_check)]),
        result(8, "p4"),
        asst(9, "m5", [tool("Bash", "b1", command="git status --short")]),
        result(10, "b1"),
    ]
    events = _role_events(tmp_path, {"sess-b": builder}, {"sess-b": "builder"},
                          check="./check.sh")  # fmt: skip
    lines = metrics.trailers(_summary(events, way="factory"))
    assert "Sdlc-Calls: builder Bash:git:status=1 PowerShell:check.sh=1 PowerShell:echo=1 " \
           "PowerShell:factory.py:check=1 PowerShell:git:push=1" in lines, lines  # fmt: skip
    line = _role_line(events)
    assert (line["test_runs"], line["shell_edits"], line["tool_errors"]) == (2, 1, 1), line
    events = _events(tmp_path / "ship", [
        cmd(0, "sdlc:ship"),
        asst(1, "m1", [tool("PowerShell", "g1", command="./check.sh")]),
        result(2, "g1", error=True),
        asst(3, "m2", [tool("PowerShell", "g2", command=factory_check)]),
        result(4, "g2"),
    ], check="./check.sh")  # fmt: skip
    ship = _summary(events)["stages"]["ship"]
    assert (ship["checks"], ship["checks_failed"]) == (2, 1)


def test_an_alias_counts_as_a_write_only_from_the_powershell_tool(tmp_path: Path) -> None:
    """423: a session's `PowerShell` call `ni a.py` is a shell edit; its `Bash` calls `ac -p`
    and `ni --version` are none."""
    builder = [
        user(0, "Build it."),
        asst(1, "m1", [tool("PowerShell", "p1", command="ni a.py")]),
        result(2, "p1"),
        asst(3, "m2", [tool("Bash", "b1", command="ac -p"),
                       tool("Bash", "b2", command="ni --version")]),
        result(4, "b1"), result(4, "b2"),
    ]  # fmt: skip
    events = _role_events(tmp_path, {"sess-b": builder}, {"sess-b": "builder"})
    assert _role_line(events)["shell_edits"] == 1


@pytest.mark.parametrize(
    "models, want",
    [
        ({"sess-b": "model-a"}, "model-a"),
        ({"sess-b": "model-b", "sess-c": "model-a"}, "model-a,model-b"),
        ({"sess-b": "provider:model/x"}, "provider-model-x"),
        ({}, None),
        (None, None),
    ],
)
def test_a_role_s_model_comes_from_its_costs(tmp_path, models, want) -> None:
    """R8: `model=` from the session ids' `costs.jsonl` rows, several joined sorted, every name
    made a word; with no row, left off."""
    entries = lambda t: [user(t, "Build it."), asst(t + 1, f"m{t}")]  # noqa: E731
    events = _role_events(tmp_path, {"sess-b": entries(0), "sess-c": entries(10)},
                          {"sess-b": "builder", "sess-c": "builder"}, models)  # fmt: skip
    lines = metrics.trailers(_summary(events, way="factory"))
    [role] = [ln for ln in lines if ln.startswith("Sdlc-Role: builder")]
    back = metrics.parse_trailers(role)["roles"]["builder"]
    assert back.get("model") == want and back["runs"] == 2
    assert ("model=" in role) is (want is not None)


def test_a_behaviour_count_that_fails_drops_only_its_fields(tmp_path, monkeypatch) -> None:
    """R10: counting that raises drops that role's counts, `model=` and `Sdlc-Calls`, says
    `behaviour=failed`, and leaves every other line as it was."""
    sessions, roles = {"sess-b": ONE_OF_EACH}, {"sess-b": "builder"}
    models = {"sess-b": "model-a"}
    good = metrics.trailers(
        _summary(_role_events(tmp_path, sessions, roles, models), way="factory")
    )

    def broken(*_):
        raise RuntimeError("a transcript shape nobody planned for")

    monkeypatch.setattr(metrics, "_behaviour", broken)
    s = _summary(_role_events(tmp_path, sessions, roles, models), way="factory")
    bad = metrics.trailers(s)
    assert s["coverage"].endswith(" behaviour=failed")
    keep = ("Sdlc-Totals", "Sdlc-Stage", "Sdlc-Tool")
    assert [ln for ln in bad if ln.startswith(keep)] == [ln for ln in good if ln.startswith(keep)]
    [role] = [ln for ln in bad if ln.startswith("Sdlc-Role:")]
    assert role.startswith("Sdlc-Role: builder runs=1 agent=")
    assert not any(f"{k}=" in role for k in (*BEHAVIOURS, "model"))
    assert not any(ln.startswith("Sdlc-Calls:") for ln in bad)


def test_behaviour_trailers_carry_no_text(tmp_path: Path) -> None:
    """R11: numbers and names only: no command, path or output reaches a role's lines."""
    marker = "zzmarker"
    entries = [
        user(0, f"Build {marker}."),
        asst(1, "m1", [tool("Edit", "e1", file_path=f"~/{marker}/a.py", new_string=marker)]),
        said(2, "e1", f"edited {marker}"),
        asst(3, "m2", [tool("Bash", "b1", command=f"pytest tests/{marker} -k '{marker} x'")]),
        said(4, "b1", f"SyntaxError in /{marker}/a.py", error=True),
        asst(5, "m3", [tool("Bash", "b2", command=f"echo {marker} > ~/{marker}.txt &")]),
        said(6, "b2", marker, toolUseResult={"backgroundTaskId": marker}),
    ]  # fmt: skip
    events = _role_events(tmp_path, {"sess-b": entries}, {"sess-b": "builder"},
                          {"sess-b": "m x/y~z"})  # fmt: skip
    lines = [ln for ln in metrics.trailers(_summary(events, way="factory"))
             if ln.startswith(("Sdlc-Role:", "Sdlc-Calls:"))]  # fmt: skip
    assert len(lines) == 2
    for line in lines:
        assert marker not in line
        assert "/" not in line and "~" not in line
        for word in line.split(": ", 1)[1].split()[1:]:
            assert "=" in word, word
    role = next(ln for ln in lines if ln.startswith("Sdlc-Role:"))
    assert "model=m-x-y-z" in role, "the model is a name, made a word"


def test_a_close_from_before_behaviours_parses_as_before() -> None:
    """R12: an old body reads exactly as it did: no `calls`, no new role fields."""
    old = (
        "Sdlc-Mode: factory\n"
        "Sdlc-Coverage: transcripts=3 stages=build,ship\n"
        "Sdlc-Totals: elapsed=90 agent=40 tools=12 words=5 out=7\n"
        "Sdlc-Role: builder runs=1 agent=30 in=1 cache_create=2 cache_read=3 out=4\n"
        "Sdlc-Role: Explore runs=2 agent=5 in=1 cache_create=0 cache_read=0 out=1\n"
        "Sdlc-Tool: Bash:sed calls=3 errors=0 build=3\n"
    )
    assert metrics.parse_trailers(old) == {
        "mode": "factory",
        "coverage": "transcripts=3 stages=build,ship",
        "stages": {},
        "blocked": {},
        "totals": {"elapsed": 90, "agent": 40, "tools": 12, "words": 5, "out": 7},
        "roles": {
            "builder": {"runs": 1, "agent": 30, "in": 1, "cache_create": 2, "cache_read": 3,
                        "out": 4},
            "Explore": {"runs": 2, "agent": 5, "in": 1, "cache_create": 0, "cache_read": 0,
                        "out": 1},
        },
        "tools": {"Bash:sed": {"calls": 3, "errors": 0, "build": 3}},
    }  # fmt: skip


# ---------------------------------------------------------------- lead time (162)


def _t(minutes: float) -> datetime:
    return T0 + timedelta(minutes=minutes)


@pytest.mark.portable
def test_lead_time_parts_sum_to_lead_and_overlapping_agents_count_once() -> None:
    """162 R4: opened 0, first 10, ready 100, landing 130, closed 150. A builder 10 to 30, two
    reviewers overlapping in 40 to 70 and a run past `ready` cut at it make 60 minutes of
    agents, never 70."""
    intervals = [(_t(10), _t(30)), (_t(40), _t(70)), (_t(50), _t(60)), (_t(90), _t(120))]
    got = metrics.lead_time(_t(0), _t(150), _t(10), _t(100), _t(130), intervals)
    assert got == {"lead": 9000, "queued": 600, "agents": 3600, "idle": 1800,
                   "ready_wait": 1800, "landing": 1200}  # fmt: skip
    assert sum(v for k, v in got.items() if k != "lead") == got["lead"]


@pytest.mark.portable
def test_without_a_landing_ready_waits_until_close() -> None:
    got = metrics.lead_time(_t(0), _t(60), _t(5), _t(20), None, [(_t(5), _t(15))])
    assert got == {"lead": 3600, "queued": 300, "agents": 600, "idle": 300, "ready_wait": 2400}


@pytest.mark.portable
@pytest.mark.parametrize(
    "marks, kept",
    [
        ((None, _t(20), None), {"lead", "ready_wait"}),  # no first: no queued, agents or idle
        ((_t(5), None, _t(50)), {"lead", "landing"}),  # no ready
        ((_t(30), _t(20), None), {"lead"}),  # ready before first
        ((_t(5), _t(20), _t(70)), {"lead"}),  # landing after closed
        ((_t(5), _t(70), None), {"lead"}),  # ready after closed
        ((_t(5), _t(40), _t(30)), {"lead"}),  # landing before ready
    ],
)
def test_lead_time_leaves_out_what_it_cant_know(marks, kept) -> None:
    """162 R5: a part it can't know is absent, never 0."""
    first, ready, landing = marks
    got = metrics.lead_time(_t(0), _t(60), first, ready, landing, [(_t(5), _t(10))])
    assert set(got) == kept and got["lead"] == 3600


@pytest.mark.portable
def test_lead_time_with_opened_after_closed_is_nothing() -> None:
    assert metrics.lead_time(_t(10), _t(5), None, None, None, []) == {}


@pytest.mark.portable
def test_agents_before_opened_are_clipped_to_it() -> None:
    """A first event before `new` (the session that ran it) starts the clock at `opened`."""
    got = metrics.lead_time(_t(10), _t(60), _t(0), _t(30), None, [(_t(0), _t(20))])
    assert got == {"lead": 3000, "queued": 0, "agents": 600, "idle": 600, "ready_wait": 1800}


@pytest.mark.portable
def test_the_lead_line_round_trips_with_minutes_and_a_source_word() -> None:
    """162 R6: whole minutes and a source word, read back as `metrics["lead"]`."""
    parts = {"lead": 9000, "queued": 600, "agents": 3610, "idle": 1790,
             "ready_wait": 1800, "landing": 1200}  # fmt: skip
    line = metrics.lead_trailer(parts, "runs")
    assert line == (
        "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 ready_wait=30 landing=20 source=runs"
    )
    assert metrics.parse_trailers(line)["lead"] == {
        "lead": 150, "queued": 10, "agents": 60, "idle": 30, "ready_wait": 30, "landing": 20,
        "source": "runs",
    }  # fmt: skip
    short = metrics.lead_trailer({"lead": 600, "ready_wait": 120}, "git")
    assert short == "Sdlc-Lead: lead=10 ready_wait=2 source=git"
    assert "Sdlc-Lead" in metrics.__doc__ and "lead_time(" in metrics.__doc__


@pytest.mark.portable
def test_ready_split_parts_sum_to_ready_wait() -> None:
    """308 R1, 343 R7: ready 0, end 100. Checks 10 to 30 and the person asked 20 to 40 overlap:
    20 to 30 is the checks', counted once. A train from -50 to 15 is clipped to 0 to 15, of which
    10 to 15 is the checks'; one from 90 to 200 to 90 to 100. Of the 50 minutes left, the hand
    gate's 20 minutes running count first, then a slot wait of 80 counts the 30 left, and nothing
    is left for the rest."""
    timed = {
        "checks": [(_t(10), _t(30))],
        "asked": [(_t(20), _t(40))],
        "train": [(_t(-50), _t(15)), (_t(90), _t(200))],
    }
    got = metrics.ready_split(_t(0), _t(100), timed, 80 * 60, 20 * 60)
    # 518 R1: the late causes before the rest, left out of a split that isn't given them.
    assert metrics.READY_CAUSES == ("checks", "asked", "train", "pool", "memory", "gate", "slot",
                                    "depends", "handed", "rest")  # fmt: skip
    assert got == {"checks": 1200, "asked": 600, "train": 1200, "pool": 0, "memory": 0,
                   "gate": 1200, "slot": 1800, "rest": 0}  # fmt: skip
    assert sum(got.values()) == 6000
    small = metrics.ready_split(_t(0), _t(100), {"asked": [(_t(10), _t(20))]}, 300, 120)
    assert small == {"checks": 0, "asked": 600, "train": 0, "pool": 0, "memory": 0, "gate": 120,
                     "slot": 300, "rest": 4980}  # fmt: skip
    # The gate alone larger than what is left: capped, and the slot gets nothing.
    capped = metrics.ready_split(_t(0), _t(10), {"asked": [(_t(0), _t(5))]}, 60, 3600)
    assert capped == {
        "checks": 0,
        "asked": 300,
        "train": 0,
        "pool": 0,
        "memory": 0,
        "gate": 300,
        "slot": 0,
        "rest": 0,
    }
    # Without a gate the split is 308's, `gate` 0.
    got = metrics.ready_split(_t(0), _t(100), {"asked": [(_t(10), _t(20))]}, 300)
    assert got["gate"] == 0 and got["rest"] == 5100
    # A train over both: 0 to 50 less the 30 minutes the checks and the person already hold.
    timed = {"checks": [(_t(10), _t(30))], "asked": [(_t(20), _t(40))], "train": [(_t(0), _t(50))]}
    got = metrics.ready_split(_t(0), _t(100), timed, 0)
    assert got == {"checks": 1200, "asked": 600, "train": 1200, "pool": 0, "memory": 0, "gate": 0,
                   "slot": 0, "rest": 3000}  # fmt: skip
    older = (c for c in metrics.READY_CAUSES if c not in metrics.READY_LATE)
    assert metrics.ready_split(_t(0), _t(0), {}, 60, 60) == dict.fromkeys(older, 0)


@pytest.mark.portable
def test_lead_trailer_writes_the_split_after_ready_wait() -> None:
    """308 R2, 343 R7: the split's `wait_*` fields right after `ready_wait=`, in its order (here a
    six-cause split of `metrics.READY_CAUSES`), `wait_gate` between `wait_train` and `wait_slot`,
    whole minutes, `wait_rest` the minutes left so they add up to `ready_wait`; read back under
    `lead`. Without a split the line is as it was, and `LEAD_PARTS` is unchanged."""
    parts = {"lead": 9000, "queued": 600, "agents": 3600, "idle": 1800,
             "ready_wait": 1800, "landing": 1200}  # fmt: skip
    split = {"checks": 290, "asked": 310, "train": 600, "gate": 120, "slot": 0, "rest": 480}
    line = metrics.lead_trailer(parts, "runs", split)
    assert line == (
        "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 ready_wait=30 wait_checks=5 "
        "wait_asked=5 wait_train=10 wait_gate=2 wait_slot=0 wait_rest=8 landing=20 source=runs"
    )
    read = metrics.parse_trailers(line)["lead"]
    assert sum(read.get(f"wait_{c}", 0) for c in metrics.READY_CAUSES) == read["ready_wait"]
    assert metrics.lead_trailer(parts, "runs") == metrics.lead_trailer(parts, "runs", None)
    assert "wait_" not in metrics.lead_trailer(parts, "runs")
    # Rounded cumulatively: 40s three times in a 2-minute wait is 1, 0 and 1 minutes, never 3.
    short = metrics.lead_trailer(
        {"lead": 600, "ready_wait": 120},
        "runs",
        {"checks": 40, "asked": 40, "train": 40, "gate": 0, "slot": 0, "rest": 0},
    )
    read = metrics.parse_trailers(short)["lead"]
    assert sum(read.get(f"wait_{c}", 0) for c in metrics.READY_CAUSES) == read["ready_wait"] == 2, (
        short
    )
    assert (read["wait_checks"], read["wait_asked"], read["wait_train"]) == (1, 0, 1), short
    no_wait = metrics.lead_trailer({"lead": 600}, "runs", split)
    assert "wait_" not in no_wait, "no ready_wait, no split"
    assert metrics.LEAD_PARTS == ("queued", "agents", "idle", "ready_wait", "landing")


@pytest.mark.portable
def test_idle_split_parts_sum_to_idle() -> None:
    """343 R1: first 0, ready 100, agents 0 to 20, 30 to 60 and 90 to 130 (clipped to 100), and
    one before first, so idle is 20 to 30 and 60 to 90. A wait asked 15 to 25 overlaps an agent
    (15 to 20 is the agent's); a decision 22 to 35 overlaps it and an agent, and holds 22 to 30,
    first; the person asked keeps 20 to 22. The 30 minutes left are the gate's 30, which leaves
    nothing of a 20-minute slot wait, and no rest."""
    first, ready = _t(0), _t(100)
    intervals = [(_t(0), _t(20)), (_t(30), _t(60)), (_t(-30), _t(-10)), (_t(90), _t(130))]
    idle = metrics.lead_time(_t(-60), _t(200), first, ready, None, intervals)["idle"]
    timed = {"decide": [(_t(22), _t(35)), (_t(-20), _t(-5))], "asked": [(_t(15), _t(25))]}
    got = metrics.idle_split(first, ready, intervals, timed, 30 * 60, 20 * 60)
    assert metrics.IDLE_CAUSES == ("decide", "asked", "pool", "memory", "gate", "slot", "hold",
                                   "stall", "rest")  # fmt: skip
    assert got == {
        "decide": 480,
        "asked": 120,
        "pool": 0,
        "memory": 0,
        "gate": 1800,
        "slot": 0,
        "rest": 0,
    }, got
    assert sum(got.values()) == idle
    # Smaller untimed seconds leave a rest; every part is non-negative and they sum to idle.
    got = metrics.idle_split(first, ready, intervals, timed, 300, 60)
    assert got == {
        "decide": 480,
        "asked": 120,
        "pool": 0,
        "memory": 0,
        "gate": 300,
        "slot": 60,
        "rest": 1440,
    }
    assert sum(got.values()) == idle and min(got.values()) >= 0
    # Overlapping time counts once: two causes over the same idle span take it once between them.
    both = {"decide": [(_t(60), _t(100))], "asked": [(_t(60), _t(100))]}  # 90 to 100 an agent's
    got = metrics.idle_split(first, ready, intervals, both, 0, 0)
    assert got == {
        "decide": 1800,
        "asked": 0,
        "pool": 0,
        "memory": 0,
        "gate": 0,
        "slot": 0,
        "rest": 600,
    }
    # Idle of 0: a zero for each cause, adding up to it.
    full = [(_t(0), _t(100))]
    got = metrics.idle_split(first, ready, full, both, 600, 600)
    assert got == dict.fromkeys((c for c in metrics.IDLE_CAUSES if c not in ("hold", "stall")), 0)


@pytest.mark.portable
def test_lead_trailer_writes_the_idle_split_after_idle() -> None:
    """343 R2: the split's `idle_*` fields right after `idle=` (here five of
    `metrics.IDLE_CAUSES`), whole minutes rounded cumulatively, `idle_rest` the minutes the others
    leave, so they read back adding up to `idle`; without
    `idle` the line is today's text."""
    parts = {"lead": 9000, "queued": 600, "agents": 3600, "idle": 1800,
             "ready_wait": 1800, "landing": 1200}  # fmt: skip
    split = {"checks": 290, "asked": 310, "train": 600, "gate": 120, "slot": 0, "rest": 480}
    idle = {"decide": 600, "asked": 300, "gate": 240, "slot": 60, "rest": 600}
    line = metrics.lead_trailer(parts, "runs", split, idle)
    assert line == (
        "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 idle_decide=10 idle_asked=5 idle_gate=4 "
        "idle_slot=1 idle_rest=10 ready_wait=30 wait_checks=5 wait_asked=5 wait_train=10 "
        "wait_gate=2 wait_slot=0 wait_rest=8 landing=20 source=runs"
    )
    read = metrics.parse_trailers(line)["lead"]
    assert sum(read.get(f"idle_{c}", 0) for c in metrics.IDLE_CAUSES) == read["idle"]
    # Without `idle`, the line is today's text.
    assert metrics.lead_trailer(parts, "runs", split) == metrics.lead_trailer(
        parts, "runs", split, None
    )
    assert metrics.lead_trailer(parts, "runs") == (
        "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 ready_wait=30 landing=20 source=runs"
    )
    # 31 seconds four times in a 2-minute idle: each alone rounds up to 1, cumulatively 1, 0, 1, 0.
    short = metrics.lead_trailer(
        {"lead": 600, "idle": 124}, "runs", None,
        {"decide": 31, "asked": 31, "gate": 31, "slot": 31, "rest": 0},
    )  # fmt: skip
    read = metrics.parse_trailers(short)["lead"]
    assert sum(read.get(f"idle_{c}", 0) for c in metrics.IDLE_CAUSES) == read["idle"] == 2, short
    assert [read[f"idle_{c}"] for c in metrics.IDLE_CAUSES if f"idle_{c}" in read] == [
        1,
        0,
        1,
        0,
        0,
    ], short
    # No `idle` part, no idle fields.
    assert "idle_" not in metrics.lead_trailer({"lead": 600}, "runs", None, idle)


@pytest.mark.portable
def test_every_lead_cause_field_is_documented() -> None:
    """343 R11: the module's contract names every `idle_<cause>` and `wait_<cause>` field, and it
    and REFERENCE.md's *Metrics* the coverage word a failed idle split leaves. REFERENCE.md's
    naming of each field is `test_reference_names_every_wait_and_idle_cause`'s (605)."""
    reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    fields = [f"idle_{c}" for c in metrics.IDLE_CAUSES] + [
        f"wait_{c}" for c in metrics.READY_CAUSES
    ]
    missing = [f for f in [*fields, "idle_split=failed"] if f"`{f}`" not in metrics.__doc__]
    assert not missing, f"metrics.py doesn't name {missing}"
    assert "`idle_split=failed`" in reference


# ---------------------------------------------------------------- what ran underneath (170)


def _ran(entry: dict, version: str | None, model: str | None = None) -> dict:
    """An entry as Claude Code writes it: `version` on every entry, `message.model` on an
    assistant's. The values are made up; the shape is a real transcript's."""
    if version is not None:
        entry["version"] = version
    if model is not None:
        entry["message"]["model"] = model
    return entry


def test_runtime_is_read_from_each_entrys_version_and_model(tmp_path: Path) -> None:
    """170 R1: each distinct version and model the change's entries carry, from the main session,
    a factory agent's session and a sub-agent's transcript; never an empty value, the harness's
    `<synthetic>`, or another branch's session."""
    folder = tmp_path / "projects" / WORKTREE
    _write(folder, "main", [
        _ran(cmd(0, "sdlc-factory:build", "12"), "9.1.10"),
        _ran(asst(1, "m1", [tool("Agent", "a1")]), "9.1.10", "model-main"),
        _ran(asst(2, "m2"), "9.1.11", "<synthetic>"),
        _ran(asst(3, "m3"), "", ""),
        _ran(asst(4, "m4", branch=OTHER), "9.9.9", "model-other"),
    ])  # fmt: skip
    sub = folder / "main" / "subagents"
    _write(sub, "agent-a1", [_ran(asst(5, "s1"), "9.1.11", "model-sub")])
    (sub / "agent-a1.meta.json").write_text(json.dumps({"agentType": "Explore", "toolUseId": "a1"}))
    _write(folder, "sess-b", [_ran(user(6, "Build it."), "9.1.12"),
                              _ran(asst(7, "b1"), "9.1.12", "model-builder")])  # fmt: skip
    _write(folder, "other", [_ran(asst(8, "o1", branch=OTHER), "9.9.8", "model-leak")])
    events = metrics.read_events([folder], BRANCH, "012", None, {"sess-b": "builder"})
    ran = [e for e in events if e["kind"] == "runtime"]
    claude = sorted({e["claude"] for e in ran if "claude" in e})
    models = sorted({e["model"] for e in ran if "model" in e})
    assert claude == ["9.1.10", "9.1.11", "9.1.12"]
    assert models == ["model-builder", "model-main", "model-sub"]
    assert all(set(e) <= {"ts", "kind", "claude", "model"} for e in ran)
    # One event a value a run: the main session's 9.1.10 is on two entries.
    assert sum(e.get("claude") == "9.1.10" for e in ran) == 1
    # The kind moves no clock: the summary is the same with and without it.
    plain = [e for e in events if e["kind"] != "runtime"]
    assert metrics.trailers(_summary(events, way="factory")) == metrics.trailers(
        _summary(plain, way="factory")
    )


@pytest.mark.portable
def test_runtime_values_are_capped() -> None:
    """174 R11: an odd transcript value makes no very long trailer line: each value is at most 64
    characters, and the line still reads back."""
    long = "v" * 200
    line = metrics.runtime_trailer([{"ts": T0, "kind": "runtime", "claude": long}], [long], "1.0")
    back = metrics.parse_trailers(line)["runtime"]
    assert back["claude"] == "v" * 64 and back["models"] == "v" * 64, back
    assert back["plugin"] == "1.0"


def test_runtime_trailer_round_trips() -> None:
    """170 R2: one line, every value sorted, deduplicated and a word; read back as text."""
    at = T0
    events = [
        {"ts": at, "kind": "runtime", "claude": "2.1.10"},
        {"ts": at, "kind": "runtime", "claude": "2.1.9 made/x"},
        {"ts": at, "kind": "runtime", "claude": "2.1.10"},
        {"ts": at, "kind": "runtime", "model": "model~b"},
        {"ts": at, "kind": "tokens", "in": 1},
    ]
    line = metrics.runtime_trailer(events, ["model-a", "model-a", "provider:model/x"], "1.9.0")
    assert line == (
        "Sdlc-Runtime: claude=2.1.10,2.1.9-made-x models=model-a,model-b,provider-model-x "
        "plugin=1.9.0"
    )
    back = metrics.parse_trailers(line)["runtime"]
    assert back == {"claude": "2.1.10,2.1.9-made-x", "models": "model-a,model-b,provider-model-x",
                    "plugin": "1.9.0"}  # fmt: skip
    one = metrics.parse_trailers(metrics.runtime_trailer([], [], "2.1.10"))["runtime"]
    assert one == {"plugin": "2.1.10"} and isinstance(one["plugin"], str)
    rest = line.removeprefix("Sdlc-Runtime: ")
    assert not any(c in rest for c in "/~") and rest.count(" ") == 2
    assert metrics.runtime_trailer([], [], None) is None
    assert metrics.runtime_trailer([], ["", "  "], "") is None
    assert "runtime_trailer(" in metrics.__doc__ and "runtime{" in metrics.__doc__


def test_parse_trailers_reads_origin_as_text() -> None:
    """`Sdlc-Origin: host` is one word with no `=`, which would read as a name with no fields."""
    body = "Close 001-a\n\nSdlc-Base: abc1234\nSdlc-Origin: host\n"
    out = metrics.parse_trailers(body)
    assert out["origin"] == "host" and out["base"] == "abc1234"
    assert metrics.parse_trailers("Sdlc-Origin: self")["origin"] == "self"
    assert "origin" not in metrics.parse_trailers("Sdlc-Base: abc1234")


# ---------------------------------------------------------------- where specs fail (240)


def _spec(n: int, design: str = "", **changed: str) -> str:
    """A spec with `n` requirements, `R1.`…, each on two lines; `changed` replaces an item's
    text by its id."""
    items = []
    for i in range(1, n + 1):
        text = changed.get(f"R{i}", f"Requirement {i} holds.")
        items.append(f"R{i}. {text}\n    `test_r{i}` fails without it.\n")
    return (
        "---\nid: 001\n---\n\n# 001 — Drafts · spec\n\n## Requirements\n\n"
        + "\n".join(items)
        + f"\n## Design\n\n{design or 'Nothing more.'}\n"
    )


def test_requirements_are_read_from_their_section_alone() -> None:
    """240 R2: `R<n>.` items in `## Requirements` only, text collapsed with its continuation
    lines; plain `<n>.` items when there are none; nothing with no section."""
    found = metrics.requirements(_spec(19, design="R5 is the hard one; R20. is not one."))
    assert list(found) == [f"R{i}" for i in range(1, 20)]
    assert found["R5"] == "R5. Requirement 5 holds. `test_r5` fails without it."
    plain = "## Requirements\n\n1. One thing.\n   More of it.\n2. Another.\n\n## Design\n\n3. No.\n"
    assert metrics.requirements(plain) == {"R1": "1. One thing. More of it.", "R2": "2. Another."}
    marked = "## Requirements\n\n- **R1.** Bold.\n* R2: Colon.\n  R3) Paren.\n"
    assert list(metrics.requirements(marked)) == ["R1", "R2", "R3"]
    assert metrics.requirements("# Spec\n\nR1. Not in a section.\n") == {}


@pytest.mark.portable
@pytest.mark.parametrize("wrapped", ["R1. holds", "R1) holds", "R1: holds"])
def test_a_wrapped_line_opening_with_an_id_is_its_items_own_text(wrapped: str) -> None:
    """546 R18: in a plain-numbered spec, once the first `<n>.` item has come, an indented line
    that opens with an id and no list marker is the item's text, never an item."""
    spec = f"## Requirements\n\n1. One.\n2. Two, where\n   {wrapped}.\n3. Three.\n"
    assert metrics.requirements(spec) == {
        "R1": "1. One.", "R2": f"2. Two, where {wrapped}.", "R3": "3. Three.",
    }  # fmt: skip


def _decision(rel: str, said: str, escalate: bool = True) -> dict:
    return {"rel": rel, "escalate": escalate, "said": said}


HOST_CASE = {
    "writer": True, "models": ["model-s"], "revisions": 0, "untestable": ["R7"],
    "decisions": [_decision("decision.md", "R7 needs a person: a paid eval run"),
                  _decision("decision-1.md", "gate: R7 has no test the repo can run")],
    "restarts": ["decision-1.md"],
}  # fmt: skip


def test_spec_line_counts_what_failed() -> None:
    """240 R4: the host's case, in order; a hand spec has two fields; a ledger id, an `R<n>` the
    spec doesn't hold and a revision's id never count as cited."""
    spec = _spec(19)
    line = metrics.spec_line(spec, {**HOST_CASE, "draft": spec}, 2)
    assert line == (
        "Sdlc-Spec: requirements=19 model=model-s revisions=0 drift=0 drift_reqs=0 untestable=1 "
        "escalations=2 escalations_cited=2 restarts=1 restarts_cited=1"
    )
    assert metrics.spec_line(spec, None, 2) == "Sdlc-Spec: requirements=19 model=hand"
    assert metrics.spec_line(spec, None, 1) is None and metrics.spec_line(None, None, 2) is None
    uncited = {
        **HOST_CASE, "draft": spec, "untestable": [],
        "decisions": [_decision("decision.md", "D3: the retention call; R99 too; R1-ish"),
                      _decision("decision-1.md", "R1 holds", escalate=False)],
    }  # fmt: skip
    fields = metrics.parse_trailers(metrics.spec_line(spec, uncited, 2))["spec"]
    assert (fields["escalations"], fields["escalations_cited"], fields["restarts_cited"]) == (
        1, 0, 0
    )  # fmt: skip
    drifted = _spec(19, R2="Requirement 2 now says more.")
    later = drifted.replace("R19. ", "R19. Moved.\nR20. ", 1)
    fields = metrics.parse_trailers(
        metrics.spec_line(later, {**HOST_CASE, "draft": spec, "revisions": 2}, 2)
    )["spec"]
    assert fields["revisions"] == 2 and fields["drift"] == 5
    assert (fields["drift_reqs"], fields["drift_ids"]) == (3, "R2,R19,R20")
    unknown = metrics.spec_line(spec, {**HOST_CASE, "draft": None, "models": [],
                                       "revisions": None}, 2)  # fmt: skip
    assert "model=unknown " in unknown and "drift" not in unknown and "revisions" not in unknown


def test_the_spec_line_holds_no_text() -> None:
    """240 R6: numbers and names only, whatever the draft, the reasons and the model say."""
    spec = _spec(3, R2="Write srv/drafts/a b.md, then say so in a sentence.")
    counts = {
        **HOST_CASE, "draft": _spec(3, R3="Read /tmp/x and the person's words."),
        "models": ["claude opus/5 is: the best ~model"],
        "decisions": [_decision("decision.md", "R2 at /srv/x/y.py failed: a sentence.")],
    }  # fmt: skip
    line = metrics.spec_line(spec, counts, 2)
    for field in line.removeprefix("Sdlc-Spec: ").split(" "):
        assert re.fullmatch(r"[a-z_]+=(\d+|[A-Za-z0-9_.,-]+)", field), field
        if field.startswith("drift_ids="):
            assert all(re.fullmatch(r"R\d+", i) for i in field[10:].split(",")), field


def test_spec_line_round_trips() -> None:
    """240 R7: the line reads back as the dict it was built from, numbers as ints."""
    spec = _spec(7, R1="Changed.")
    counts = {**HOST_CASE, "draft": _spec(7), "models": ["model-b", "model-a"]}
    assert metrics.parse_trailers(metrics.spec_line(spec, counts, 2))["spec"] == {
        "requirements": 7, "model": "model-a,model-b", "revisions": 0, "drift": 2,
        "drift_reqs": 1, "drift_ids": "R1", "untestable": 1, "escalations": 2,
        "escalations_cited": 2, "restarts": 1, "restarts_cited": 1,
    }  # fmt: skip


def test_the_spec_trailer_records_the_plan() -> None:
    """597 R13: `plan=1` for a written plan and `plan=0` for none, on a hand spec's line and a
    run's, read back as `spec["plan"]`; a line written before it was recorded reads as
    unrecorded, never 0."""
    spec = _spec(3)
    for counts in (None, {**HOST_CASE, "draft": spec}):
        for plan, want in ((True, 1), (False, 0)):
            line = metrics.spec_line(spec, counts, 2, plan=plan)
            assert line.endswith(f" plan={want}"), line
            assert metrics.parse_trailers(line)["spec"]["plan"] == want
        old = metrics.spec_line(spec, counts, 2)
        assert "plan=" not in old
        assert "plan" not in metrics.parse_trailers(old)["spec"]


def test_the_spec_line_leaves_rework_alone() -> None:
    """240 R7: adding the line beside `Sdlc-Rework` changes none of its fields."""
    events = [
        skill(0, "sdlc:spec"), say(1, "approve"), edit(2, "spec"), stage(2, "design"),
        stage(3, "build"), edit(3, "code", 30), edit(4, "spec", 3, 1),
    ]  # fmt: skip
    summary, done, first = _measure(events, final=30)
    lines = metrics.in_change_trailers(done, first, None)
    spec = metrics.spec_line(_spec(3, R1="Drifted."), {**HOST_CASE, "draft": _spec(3)}, 2)
    alone = metrics.parse_trailers("\n".join(lines))
    both = metrics.parse_trailers("\n".join([*lines, spec]))
    assert both["rework"] == alone["rework"] and alone["rework"]["spec_edits"] == 1
    assert both["spec"]["drift"] > 0


# ---------------------------------------------------------------- 359: waits for the machine


@pytest.mark.portable
def test_machine_waits_split_ready_wait_and_idle() -> None:
    """359 R12: `pool` and `memory` are timed causes after the ones before them, so a train
    keeps an instant it holds; `rest` stays last, and the trailer gains `wait_pool`,
    `wait_memory`, `idle_pool` and `idle_memory` in that order."""
    assert metrics.READY_CAUSES == ("checks", "asked", "train", "pool", "memory", "gate", "slot",
                                    "depends", "handed", "rest")  # fmt: skip
    assert metrics.IDLE_CAUSES == ("decide", "asked", "pool", "memory", "gate", "slot", "hold",
                                   "stall", "rest")  # fmt: skip
    # Ready 0 to 100: a train 0 to 20 holds its instants; the pool's wait 10 to 30 keeps 20 to 30;
    # memory 30 to 40; then the gate's 5 untimed minutes, and the rest.
    timed = {"train": [(_t(0), _t(20))], "pool": [(_t(10), _t(30))], "memory": [(_t(30), _t(40))]}
    got = metrics.ready_split(_t(0), _t(100), timed, 0, 5 * 60)
    assert got == {"checks": 0, "asked": 0, "train": 1200, "pool": 600, "memory": 600,
                   "gate": 300, "slot": 0, "rest": 3300}, got  # fmt: skip
    # Idle 0 to 100 with an agent 0 to 50: the pool's wait 40 to 60 keeps only 50 to 60; a
    # decision 55 to 70 came first and holds 55 to 70, so the pool keeps 50 to 55.
    timed = {"decide": [(_t(55), _t(70))], "pool": [(_t(40), _t(60))], "memory": [(_t(80), _t(90))]}
    got = metrics.idle_split(_t(0), _t(100), [(_t(0), _t(50))], timed, 0, 0)
    assert got == {"decide": 900, "asked": 0, "pool": 300, "memory": 600, "gate": 0, "slot": 0,
                   "rest": 1200}, got  # fmt: skip
    parts = {"lead": 9000, "idle": 3000, "ready_wait": 6000}
    line = metrics.lead_trailer(parts, "runs", metrics.ready_split(
        _t(0), _t(100), {"pool": [(_t(10), _t(30))]}, 0), got)  # fmt: skip
    assert "idle_asked=0 idle_pool=5 idle_memory=10 idle_gate=0" in line, line
    assert "wait_train=0 wait_pool=20 wait_memory=0 wait_gate=0" in line, line


@pytest.mark.portable
def test_the_causes_still_add_up_with_machine_waits() -> None:
    """359 R12: with machine waits, the fields of each split still add up to their part, read
    back from the trailer; a split with no machine waits writes `wait_pool=0`."""
    timed = {"checks": [(_t(5), _t(25))], "asked": [(_t(20), _t(33))],
             "pool": [(_t(0), _t(17)), (_t(60), _t(61))], "memory": [(_t(15), _t(47))]}  # fmt: skip
    split = metrics.ready_split(_t(0), _t(97), timed, 600, 120)
    assert sum(split.values()) == 97 * 60 and min(split.values()) >= 0
    agents = [(_t(0), _t(11)), (_t(70), _t(80))]
    idle = metrics.idle_split(_t(0), _t(97), agents, {**timed, "decide": timed["checks"]}, 60, 60)
    total = metrics.lead_time(_t(-1), _t(200), _t(0), _t(97), None, agents)["idle"]
    assert sum(idle.values()) == total and min(idle.values()) >= 0
    line = metrics.lead_trailer({"lead": 9000, "idle": total, "ready_wait": 97 * 60}, "runs",
                                split, idle)  # fmt: skip
    read = metrics.parse_trailers(line)["lead"]
    assert sum(read.get(f"wait_{c}", 0) for c in metrics.READY_CAUSES) == read["ready_wait"]
    assert sum(read.get(f"idle_{c}", 0) for c in metrics.IDLE_CAUSES) == read["idle"]
    plain = metrics.lead_trailer({"lead": 600, "ready_wait": 60}, "runs",
                                 metrics.ready_split(_t(0), _t(1), {}, 0))  # fmt: skip
    assert "wait_pool=0 wait_memory=0" in plain, plain


# ---------------------------------------------------------------- 518: the late causes

# Ready 0 to 100: its checks 10 to 30, the person asked 20 to 40 (30 to 40 theirs), a train 35 to
# 50 (40 to 50 its own) and the pool's wait 60 to 70, so 0 to 10, 50 to 60 and 70 to 100 are
# untimed.
OLDER = {"checks": [(_t(10), _t(30))], "asked": [(_t(20), _t(40))],
         "train": [(_t(35), _t(50))], "pool": [(_t(60), _t(70))]}  # fmt: skip
# A dependency from before ready to 65 (0 to 10 and 50 to 60 its own) and the handback from 25 to
# 90, over every older cause and the dependency (70 to 90 its own).
LATE = {"depends": [(_t(-20), _t(65))], "handed": [(_t(25), _t(90))]}


@pytest.mark.portable
def test_late_causes_take_only_from_the_rest() -> None:
    """518 R1: `depends` and then `handed` claim only instants no `READY_TIMED` cause holds, after
    `gate` and `slot` are capped, each capped at what those and the late ones before it leave:
    every older cause is what it was with the late keys removed, and the three last causes share
    that call's rest."""
    assert metrics.READY_CAUSES == ("checks", "asked", "train", "pool", "memory", "gate", "slot",
                                    "depends", "handed", "rest")  # fmt: skip
    assert metrics.READY_TIMED == ("checks", "asked", "train", "pool", "memory")
    assert metrics.READY_LATE == ("depends", "handed")
    got = metrics.ready_split(_t(0), _t(100), {**OLDER, **LATE}, 120, 60)
    assert got == {"checks": 1200, "asked": 600, "train": 600, "pool": 600, "memory": 0,
                   "gate": 60, "slot": 120, "depends": 1200, "handed": 1200,
                   "rest": 420}, got  # fmt: skip
    cases = [
        (LATE, 120, 60),
        # Spans inside an older cause and past both ends.
        ({"depends": [(_t(5), _t(15)), (_t(45), _t(90))], "handed": [(_t(-10), _t(200))]}, 0, 0),
        # The gate and its slot leave nothing: the late causes get nothing, never the gate's time.
        ({"depends": [(_t(0), _t(100))], "handed": [(_t(0), _t(100))]}, 3000, 600),
        # The same span for both: the dependency's, first.
        ({"depends": [(_t(70), _t(80))], "handed": [(_t(70), _t(80))]}, 0, 0),
    ]
    for late, slot, gate in cases:
        got = metrics.ready_split(_t(0), _t(100), {**OLDER, **late}, slot, gate)
        before = metrics.ready_split(_t(0), _t(100), OLDER, slot, gate)
        assert {c: got[c] for c in before if c != "rest"} == {
            c: v for c, v in before.items() if c != "rest"
        }, late
        assert got["depends"] + got["handed"] + got["rest"] == before["rest"], late
        assert sum(got.values()) == 6000 and min(got.values()) >= 0, late
    full = metrics.ready_split(_t(0), _t(100), {**OLDER, **cases[2][0]}, 3000, 600)
    assert (full["depends"], full["handed"], full["rest"]) == (0, 0, 0), full
    same = metrics.ready_split(_t(0), _t(100), {**OLDER, **cases[3][0]}, 0, 0)
    assert (same["depends"], same["handed"]) == (600, 0), same


@pytest.mark.portable
def test_a_late_cause_not_given_is_left_out() -> None:
    """518 R2: a late cause `timed` doesn't hold is missing from the split, one given with no
    spans is 0, and the parts are never negative and add up to `end - ready`."""
    got = metrics.ready_split(_t(0), _t(100), OLDER, 0)
    assert "depends" not in got and "handed" not in got, got
    got = metrics.ready_split(_t(0), _t(100), {**OLDER, "depends": []}, 0)
    assert got["depends"] == 0 and "handed" not in got, got
    got = metrics.ready_split(_t(0), _t(100), {**OLDER, "handed": [], "depends": []}, 0)
    assert got["depends"] == got["handed"] == 0, got
    for timed in (OLDER, {**OLDER, **LATE}, {"handed": [(_t(-5), _t(-1))]}, {}):
        for slot, gate in ((0, 0), (600, 60), (9000, 9000)):
            got = metrics.ready_split(_t(0), _t(100), timed, slot, gate)
            assert sum(got.values()) == 6000 and min(got.values()) >= 0, (timed, got)
    assert metrics.ready_split(_t(0), _t(0), LATE, 60, 60) == dict.fromkeys(metrics.READY_CAUSES, 0)


@pytest.mark.portable
def test_the_trailer_adds_the_late_causes_before_the_rest() -> None:
    """518 R3: `wait_depends` and `wait_handed` come between `wait_slot` and `wait_rest`, every
    older field is the minutes it was without them, they read back adding up to `ready_wait`, and
    a late cause the split doesn't hold has no field."""
    parts = {"lead": 9000, "ready_wait": 6000}
    line = metrics.lead_trailer(parts, "runs", metrics.ready_split(
        _t(0), _t(100), {**OLDER, **LATE}, 120, 60))  # fmt: skip
    plain = metrics.lead_trailer(parts, "runs", metrics.ready_split(
        _t(0), _t(100), OLDER, 120, 60))  # fmt: skip
    assert re.findall(r"wait_([a-z]+)=", line) == ["checks", "asked", "train", "pool", "memory",
                                                   "gate", "slot", "depends", "handed",
                                                   "rest"], line  # fmt: skip
    read, was = metrics.parse_trailers(line)["lead"], metrics.parse_trailers(plain)["lead"]
    assert all(read[k] == v for k, v in was.items() if k != "wait_rest"), (line, plain)
    assert (read["wait_depends"], read["wait_handed"], read["wait_rest"]) == (20, 20, 7), line
    assert sum(read[f"wait_{c}"] for c in metrics.READY_CAUSES) == read["ready_wait"] == 100
    line = metrics.lead_trailer(parts, "runs", metrics.ready_split(
        _t(0), _t(100), {**OLDER, "depends": []}, 120, 60))  # fmt: skip
    assert "wait_slot=2 wait_depends=0 wait_rest=" in line and "wait_handed" not in line, line


@pytest.mark.portable
def test_handbacks_read_only_their_rows() -> None:
    """518 R5: `run_records.handbacks()` reads the handback rows of `runs/ready-waits.jsonl`,
    passing over one with no readable `at` or another `mark`, and `ready_waits()` reads the file
    as it would without them."""
    checks = (
        '{"cause": "checks", "since": "2026-12-21T10:00:00Z", "until": "2026-12-21T10:05:00Z"}\n'
    )
    marks = (
        '{"mark": "handback", "at": "2026-12-21T10:06:00Z"}\n'
        '{"mark": "handback", "at": "not a time"}\n'
        '{"mark": "handback"}\n'
        '{"mark": "ready", "at": "2026-12-21T10:07:00Z"}\n'
        '{"at": "2026-12-21T10:08:00Z"}\n'
        "not a row\n"
        '{"mark": "handback", "at": "2026-12-21T11:00:00Z"}\n'
    )
    at = lambda h, m: datetime(2026, 12, 21, h, m, tzinfo=UTC)  # noqa: E731
    assert records.HANDBACK == "handback"
    assert records.handbacks(checks + marks) == [at(10, 6), at(11, 0)]
    assert records.handbacks(checks) == records.handbacks("") == []
    assert (
        records.ready_waits(checks + marks)
        == records.ready_waits(checks)
        == {"checks": [(at(10, 0), at(10, 5))]}
    )


def _branch_of(files: dict):
    def show(rel: str) -> str | None:
        return files.get(rel)

    def listing(rel: str) -> str:
        return "\n".join(k for k in sorted(files) if k.startswith(f"{rel}/"))

    return show, listing


@pytest.mark.portable
def test_a_wait_recorded_twice_counts_once() -> None:
    """359 R13: a round gate's `Waited:` is `idle_slot` only while the branch has no
    `runs/machine-waits.jsonl`; with it, the gate's wait is the rows' `pool` and `memory`, never
    both."""
    spec = importlib.util.spec_from_file_location(
        "run_records_twice", ROOT / "scripts" / "run_records.py"
    )
    records = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(records)
    cost = json.dumps(
        {
            "role": "approver",
            "task": "approve",
            "round": 1,
            "started": "2026-10-01T11:00:00Z",
            "ended": "2026-10-01T11:05:00Z",
        }
    )
    gate = "# Gate\n\n## Attempt 1\n\nVerdict: PASS\nSeconds: 120\nWaited: 90\n"
    row = json.dumps(
        {
            "step": "gate",
            "kind": "gate",
            "since": "2026-10-01T10:00:00Z",
            "until": "2026-10-01T10:01:30Z",
            "pool": 60,
            "memory": 30,
            "took": True,
        }
    )
    files = {"runs/costs.jsonl": cost + "\n", "build/round-1.gate.md": gate}
    ready = datetime(2026, 10, 1, 12, tzinfo=UTC)
    old = records.idle_waits(*_branch_of(files), ready)
    assert (old["slot"], old["pool"], old["memory"]) == (90.0, [], [])
    new = records.idle_waits(*_branch_of({**files, "runs/machine-waits.jsonl": row + "\n"}), ready)
    at = datetime(2026, 10, 1, 10, tzinfo=UTC)
    assert new["slot"] == 0.0 and new["gate"] == 120.0
    assert new["pool"] == [(at, at + timedelta(seconds=60))]
    assert new["memory"] == [(at + timedelta(seconds=60), at + timedelta(seconds=90))]
    timed = {"pool": new["pool"], "memory": new["memory"]}
    split = metrics.idle_split(at, ready, [], timed, new["gate"], new["slot"])
    assert (split["pool"], split["memory"], split["slot"]) == (60, 30, 0), split


# ---------------------------------------------------------------- 692: holds and stalls

# Idle 0 to 200 with agents 0 to 20, 40 to 60, 120 to 130 and 190 to 200, so the gaps are 20 to
# 40, 60 to 120 and 130 to 190. A decision holds 20 to 35, leaving 5 minutes of the first gap, a
# handoff; a hold 60 to 100 leaves 20 of the second, a stall; a gate's 55 minutes, 130 to 185 in
# the machine's record, leave 5 of the third, a handoff.
STALL_AGENTS = [(_t(0), _t(20)), (_t(40), _t(60)), (_t(120), _t(130)), (_t(190), _t(200))]
STALL_TIMED = {"decide": [(_t(20), _t(35))], "hold": [(_t(60), _t(100))]}


@pytest.mark.portable
def test_idle_split_names_holds_and_stalls() -> None:
    """692: `hold` claims what the timed causes leave, before `stall`; a gap still longer than
    `stall_after` once those, the hold and the gate spans are out is a stall, counted whole less
    them, and a shorter one stays in `rest`; every cause before them keeps its seconds, and they
    add up to `idle` exactly."""
    assert metrics.IDLE_CAUSES == ("decide", "asked", "pool", "memory", "gate", "slot", "hold",
                                   "stall", "rest")  # fmt: skip
    idle = metrics.lead_time(_t(-10), _t(300), _t(0), _t(200), None, STALL_AGENTS)["idle"]
    busy = [(_t(130), _t(185))]
    got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 55 * 60, 0, 600, busy)
    assert got == {"decide": 900, "asked": 0, "pool": 0, "memory": 0, "gate": 3300, "slot": 0,
                   "hold": 2400, "stall": 1200, "rest": 600}, got  # fmt: skip
    assert sum(got.values()) == idle
    # Without the gate's span the third gap's whole 60 minutes pass the threshold: a stall,
    # capped at the 30 the gate's untimed 55 and the hold leave.
    got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 55 * 60, 0, 600, [])
    assert (got["stall"], got["rest"]) == (1800, 0), got
    assert sum(got.values()) == idle and min(got.values()) >= 0
    # The causes there before keep their seconds: the old split's rest is shared, never taken from.
    old = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, {"decide": STALL_TIMED["decide"]},
                             55 * 60, 0)  # fmt: skip
    assert "hold" not in old and "stall" not in old, old
    new = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 55 * 60, 0, 600, busy)
    assert {c: new[c] for c in old if c != "rest"} == {c: v for c, v in old.items() if c != "rest"}
    assert new["rest"] + new["hold"] + new["stall"] == old["rest"]


@pytest.mark.portable
def test_a_stall_is_a_gap_longer_than_ten_minutes() -> None:
    """692: a gap of exactly `stall_after` is a handoff, one a minute longer a stall; no hold
    in `timed` gives no `hold` field, and no `stall_after`, or no runs, no `stall` field."""
    agents = [(_t(0), _t(10)), (_t(20), _t(30)), (_t(41), _t(50))]
    got = metrics.idle_split(_t(0), _t(50), agents, {}, 0, 0, 600)
    assert "hold" not in got and (got["stall"], got["rest"]) == (660, 600), got
    assert "stall" not in metrics.idle_split(_t(0), _t(50), agents, {}, 0, 0)
    assert "stall" not in metrics.idle_split(_t(0), _t(50), [], {}, 0, 0, 600)
    # A gate's untimed seconds taking every instant leave the hold and the stall nothing.
    got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 10**6, 0, 600, [])
    assert (got["hold"], got["stall"], got["rest"]) == (0, 0, 0), got
    # A hold and a stall in one gap: the hold's instants are never also the stall's, so 60 to 70
    # and 110 to 120 are, with the first gap's 20; the third, a gate's throughout, is no stall.
    got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, {"hold": [(_t(70), _t(110))]}, 0, 0,
                             600, [(_t(130), _t(190))])  # fmt: skip
    assert (got["hold"], got["stall"], got["rest"]) == (2400, 2400, 3600), got


@pytest.mark.portable
def test_lead_trailer_writes_hold_and_stall_before_rest() -> None:
    """692: `idle_hold` and `idle_stall` follow `idle_slot` and come before `idle_rest`, read back
    adding up to `idle`; a split without them writes neither."""
    got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 55 * 60, 0, 600,
                             [(_t(130), _t(185))])  # fmt: skip
    line = metrics.lead_trailer({"lead": 300 * 60, "idle": 140 * 60}, "runs", None, got)
    assert "idle_slot=0 idle_hold=40 idle_stall=20 idle_rest=10" in line, line
    read = metrics.parse_trailers(line)["lead"]
    assert sum(read[f"idle_{c}"] for c in metrics.IDLE_CAUSES) == read["idle"] == 140
    plain = metrics.lead_trailer({"lead": 600, "idle": 60}, "runs", None,
                                 metrics.idle_split(_t(0), _t(1), [], {}, 0, 0))  # fmt: skip
    assert "idle_hold" not in plain and "idle_stall" not in plain, plain


# ---------------------------------------------------------------- 360: what each step used

_records_spec = importlib.util.spec_from_file_location(
    "run_records_use", ROOT / "scripts" / "run_records.py"
)
records = importlib.util.module_from_spec(_records_spec)
_records_spec.loader.exec_module(records)


def _use(step: str, since: str, until: str, **fields) -> str:
    return json.dumps({"step": step, "kind": fields.pop("kind", step), "level": "normal",
                       "since": f"2026-12-13T{since}Z", "until": f"2026-12-13T{until}Z",
                       **fields})  # fmt: skip


@pytest.mark.portable
def test_machine_use_reads_every_row_shape() -> None:
    """360 R9: `machine_use()` keeps good rows in order, reads a missing peak, share, weight or
    nested as None, passes over a row without both times, with them out of order, or with a
    negative or no-number `wall` or `cpu`, and never raises."""
    text = "\n".join([
        _use("gate", "10:00:00", "10:01:40", wall=100, cpu=640.5, peak_kb=204800, share=12,
             weight=4, nested=0, pool=6),
        _use("agent", "11:00:00", "11:10:00", wall=600.0, cpu=90),
        json.dumps({"step": "gate", "since": "2026-12-13T12:00:00Z", "wall": 1, "cpu": 1}),
        _use("gate", "12:00:10", "12:00:00", wall=1, cpu=1),
        _use("gate", "12:00:00", "12:00:10", wall=-1, cpu=1),
        _use("gate", "12:00:00", "12:00:10", wall=10, cpu="lots"),
        _use("gate", "12:00:00", "12:00:10", wall=10, cpu=True),
        _use("gate", "12:00:00", "12:00:10", wall=10),
        json.dumps({"step": 7, "since": "2026-12-13T13:00:00Z", "until": "2026-12-13T13:00:05Z",
                    "wall": 5, "cpu": 2, "peak_kb": "big", "share": -3}),
        "not json", "[1]", "",
    ])  # fmt: skip
    found = records.machine_use(text)
    assert [(r["step"], r["wall"], r["cpu"]) for r in found] == [
        ("gate", 100.0, 640.5),
        ("agent", 600.0, 90.0),
        ("unknown", 5.0, 2.0),
    ]
    gate, agent, odd = found
    assert (gate["peak_kb"], gate["share"], gate["weight"], gate["nested"], gate["pool"]) == (
        204800, 12, 4, 0, 6
    )  # fmt: skip
    assert (agent["peak_kb"], agent["share"], agent["weight"], agent["nested"]) == (None,) * 4
    assert (odd["peak_kb"], odd["share"], odd["kind"]) == (None, None, None)
    assert gate["since"] < gate["until"] and gate["kind"] == "gate"
    for bad in ("", "{", "\x00", "null"):
        assert records.machine_use(bad) == []


@pytest.mark.portable
def test_use_by_step_sums_each_step_apart() -> None:
    """360 R10: each step's runs, wall and cpu summed, share and slots as seconds held, the
    largest known peak; a check nested inside an agent's session is its own step, never added
    into the agent's, and an unknown peak stays None."""
    rows = records.machine_use("\n".join([
        _use("gate", "10:00:00", "10:01:40", wall=100, cpu=600, peak_kb=1000, share=12, weight=4,
             nested=0),
        _use("gate", "10:10:00", "10:10:50", wall=50, cpu=300, peak_kb=3000, share=12, weight=4,
             nested=0),
        _use("agent", "11:00:00", "11:10:00", wall=600, cpu=120, share=3, weight=1, nested=0),
        _use("check", "11:02:00", "11:03:00", wall=60, cpu=500, peak_kb=2000, share=9, weight=3,
             nested=1, kind="gate"),
    ]))  # fmt: skip
    got = records.use_by_step(rows)
    assert got == {
        "gate": {"runs": 2, "wall": 150.0, "cpu": 900.0, "share_s": 1800.0, "slots_s": 600.0,
                 "peak_kb": 3000},
        "agent": {"runs": 1, "wall": 600.0, "cpu": 120.0, "share_s": 1800.0, "slots_s": 600.0,
                  "peak_kb": None},
        "check": {"runs": 1, "wall": 60.0, "cpu": 500.0, "share_s": 540.0, "slots_s": 180.0,
                  "peak_kb": 2000},
    }  # fmt: skip
    assert records.use_by_step([]) == {}


@pytest.mark.portable
def test_use_trailers_round_trip() -> None:
    """360 R11: one `Sdlc-Use` line per step, in the retrospective's step order then any other
    by name, whole numbers only, `peak_mb` from KiB; read back as `use: {step: {field: int}}`;
    the order is a copy of `retro.WAIT_STEPS`, pinned."""
    by_step = {
        "agent": {"runs": 2, "wall": 1200.4, "cpu": 240.6, "share_s": 3601.2, "slots_s": 1200.4,
                  "peak_kb": 512 * 1024 + 300},
        "odd/step": {"runs": 1, "wall": 1.0, "cpu": 0.2, "share_s": 1.0, "slots_s": 1.0,
                     "peak_kb": 2048},
        "gate": {"runs": 1, "wall": 99.5, "cpu": 640.49, "share_s": 1194.0, "slots_s": 398.0,
                 "peak_kb": 300 * 1024},
    }  # fmt: skip
    lines = metrics.use_trailers(by_step)
    assert lines == [
        "Sdlc-Use: gate runs=1 wall=100 cpu=640 share=1194 slots=398 peak_mb=300",
        "Sdlc-Use: agent runs=2 wall=1200 cpu=241 share=3601 slots=1200 peak_mb=512",
        "Sdlc-Use: odd-step runs=1 wall=1 cpu=0 share=1 slots=1 peak_mb=2",
    ], lines
    back = metrics.parse_trailers("\n".join(lines))["use"]
    assert back["gate"] == {"runs": 1, "wall": 100, "cpu": 640, "share": 1194, "slots": 398,
                            "peak_mb": 300}  # fmt: skip
    assert set(back) == {"gate", "agent", "odd-step"}
    assert metrics.use_trailers({}) == []
    sdlc = _sdlc_module("sdlc_use_order")
    assert metrics.USE_STEPS == sdlc.retro.WAIT_STEPS


@pytest.mark.portable
def test_use_trailer_leaves_unknown_peak_out() -> None:
    """360 R11: a step with no known peak has no `peak_mb`, never `peak_mb=0`, and reads back
    without it."""
    [line] = metrics.use_trailers({"check": {"runs": 1, "wall": 60.0, "cpu": 500.0,
                                             "share_s": 540.0, "slots_s": 180.0,
                                             "peak_kb": None}})  # fmt: skip
    assert line == "Sdlc-Use: check runs=1 wall=60 cpu=500 share=540 slots=180", line
    assert "peak_mb" not in metrics.parse_trailers(line)["use"]["check"]


def _sdlc_module(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


USE_ROWS = "\n".join([
    _use("gate", "10:00:00", "10:01:40", wall=100, cpu=600, peak_kb=2048, share=12, weight=4,
         nested=0),
    _use("agent", "11:00:00", "11:10:00", wall=600, cpu=120, share=3, weight=1, nested=0),
]) + "\n"  # fmt: skip


def _factory_branch(root: Path, name: str, files: dict) -> None:
    """A repo whose branch `name` holds a change folder with `files`, committed."""

    def git(*args: str) -> None:
        subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c",
                        "user.email=t@example.com", *args], check=True,
                       capture_output=True)  # fmt: skip

    root.mkdir(parents=True, exist_ok=True)
    git("init", "-q", "-b", "main")
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    git("add", "-A")
    git("commit", "-q", "-m", "init")
    git("checkout", "-q", "-b", name)
    folder = root / ".sdlc" / "work" / name
    for rel, text in files.items():
        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
        (folder / rel).write_text(text, encoding="utf-8", newline="\n")
    git("add", "-A")
    git("commit", "-q", "-m", "built")


class _Frozen(datetime):
    """`datetime` with a fixed `now()`, so two closes measure the same elapsed time."""

    @classmethod
    def now(cls, tz=None):
        return cls(2026, 12, 14, 9, 30, tzinfo=tz)


INTENT = "---\nid: 008\nslug: reopen-drafts\ntier: 1\nstage: {stage}\ncreated: 2026-12-13\n---\n"


def test_close_writes_use_lines_or_says_it_failed(tmp_path: Path, monkeypatch) -> None:
    """360 R12: close writes a factory change's `Sdlc-Use` lines from its branch's
    `runs/machine-use.jsonl`; a change with no rows, one built by hand and a dropped one get
    none; a reader that raises drops only these lines, adds ` use=failed` to `Sdlc-Coverage`
    and leaves every other trailer as it was."""
    sdlc = _sdlc_module("sdlc_use_close")
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    name = "008-reopen-drafts"

    def measured(case: str, files: dict) -> list[str]:
        root = tmp_path / case
        _factory_branch(root, name, files)
        cfg = sdlc.load_config(root)[0]
        cfg["metrics"]["transcripts"] = False
        return sdlc.closing.measure_change(root, name, cfg)[1]

    built = {"intent.md": INTENT.format(stage="test"), "decision.md": "DECISION: READY\n"}
    lines = measured("factory", {**built, "runs/machine-use.jsonl": USE_ROWS})
    use = [ln for ln in lines if ln.startswith("Sdlc-Use:")]
    assert use == [
        "Sdlc-Use: gate runs=1 wall=100 cpu=600 share=1200 slots=400 peak_mb=2",
        "Sdlc-Use: agent runs=1 wall=600 cpu=120 share=1800 slots=600",
    ], lines
    assert not [ln for ln in measured("no-rows", built) if ln.startswith("Sdlc-Use:")]
    by_hand = {"intent.md": INTENT.format(stage="test"), "runs/machine-use.jsonl": USE_ROWS}
    assert not [ln for ln in measured("by-hand", by_hand) if ln.startswith("Sdlc-Use:")]
    dropped = {**built, "intent.md": INTENT.format(stage="dropped"),
               "runs/machine-use.jsonl": USE_ROWS}  # fmt: skip
    assert not [ln for ln in measured("dropped", dropped) if ln.startswith("Sdlc-Use:")]

    def raising(rows):
        raise RuntimeError("a bad sum")

    monkeypatch.setattr(sdlc.run_records, "use_by_step", raising)
    failed = measured("failed", {**built, "runs/machine-use.jsonl": USE_ROWS})
    assert not [ln for ln in failed if ln.startswith("Sdlc-Use:")]
    [coverage] = [ln for ln in failed if ln.startswith("Sdlc-Coverage:")]
    assert coverage.endswith(" use=failed"), coverage
    [before] = [ln for ln in lines if ln.startswith("Sdlc-Coverage:")]
    assert coverage == before + " use=failed"
    rest = [ln for ln in lines if not ln.startswith(("Sdlc-Use:", "Sdlc-Coverage:"))]
    assert [ln for ln in failed if not ln.startswith("Sdlc-Coverage:")] == rest


def test_close_reports_a_seeds_spikes_from_the_branch(tmp_path: Path, monkeypatch) -> None:
    """584 R16: close reads the branch's `runs/spike.jsonl` through `run_records.spike_rows()`, and
    a change measured from history with seed rows gets `Sdlc-Spike` with the seed keys alone; one
    with no rows gets no line, and every other line is as it was."""
    sdlc = _sdlc_module("sdlc_spike_close")
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    name = "008-reopen-drafts"

    def measured(case: str, files: dict) -> list[str]:
        root = tmp_path / case
        _factory_branch(root, name, files)
        cfg = sdlc.load_config(root)[0]
        cfg["metrics"]["transcripts"] = False
        return sdlc.closing.measure_change(root, name, cfg)[1]

    built = {"intent.md": INTENT.format(stage="test"), "decision.md": "DECISION: READY\n"}
    rows = "".join(json.dumps(r) + "\n" for r in SEED_ROWS) + "not a row\n"
    seeded = measured("seeded", {**built, "runs/spike.jsonl": rows})
    assert [ln for ln in seeded if ln.startswith("Sdlc-Spike:")] == [
        "Sdlc-Spike: seed=2 seed_kept=1 seed_elapsed=12 seed_agent=8 seed_in=3 "
        "seed_cache_create=35 seed_cache_read=3500 seed_out=35"
    ]
    plain = measured("plain", built)
    assert not [ln for ln in plain if ln.startswith("Sdlc-Spike:")]
    assert [ln for ln in seeded if not ln.startswith("Sdlc-Spike:")] == plain


def test_branch_figures_command_reads_this_repos_transcripts(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    """584 R13: `sdlc.py branch-figures` gives `branch_figures()` over the repo's transcript
    folders; null with a `why` when `metrics.transcripts` is off or no entry is on the branch."""
    sdlc = _sdlc_module("sdlc_branch_figures")
    root = tmp_path / "repo"
    _factory_branch(root, "008-reopen-drafts", {"intent.md": INTENT.format(stage="test")})
    dirs = _spike_dirs(tmp_path)
    monkeypatch.setattr(sdlc, "_project_dirs", lambda main: dirs)

    def figures(*argv: str) -> tuple[int, dict]:
        monkeypatch.setattr("sys.argv", ["sdlc.py", "branch-figures", *argv])
        monkeypatch.chdir(root)
        code = sdlc.main()
        return code, json.loads(capsys.readouterr().out)

    code, out = figures(SPIKE_BRANCH, "--since", _at(30))
    assert code == 0 and out == {"branch": SPIKE_BRANCH, "since": _at(30),
                                 "figures": SPIKE_FIGURES, "why": None}, out  # fmt: skip
    code, out = figures(SPIKE_BRANCH, "--since", _at(60))
    assert code == 0 and out["figures"] is None and SPIKE_BRANCH in out["why"], out
    (root / ".sdlc" / "config.toml").write_text("[metrics]\ntranscripts = false\n")
    code, out = figures(SPIKE_BRANCH, "--since", _at(30))
    assert code == 0 and out["figures"] is None, out
    assert out["why"] == "metrics.transcripts is off"
    code, out = figures(SPIKE_BRANCH, "--since", "yesterday")
    assert code == 1 and out["figures"] is None and "--since" in out["why"], out


@pytest.mark.portable
def test_docs_name_the_use_record() -> None:
    """360 R14: REFERENCE.md names `runs/machine-use.jsonl` and `Sdlc-Use`, and the factory's
    README names the record beside the machine's waits."""
    reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    assert "runs/machine-use.jsonl" in reference and "Sdlc-Use" in reference
    assert "runs/machine-use.jsonl" in readme


def _reference_paragraph(phrase: str) -> str:
    """The paragraph of REFERENCE.md holding `phrase`, its lines joined and its spaces squeezed, so
    a rewrap reads alike."""
    reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    [para] = [p for p in reference.split("\n\n") if phrase in " ".join(p.split())]
    return " ".join(para.split())


def _fields(text: str, prefix: str) -> list[str]:
    """Each `` `<prefix><cause>` `` span in `text`, in order, as its cause."""
    return re.findall(rf"`{prefix}([a-z]+)`", text)


def test_reference_names_every_wait_and_idle_cause() -> None:
    """507 R7: REFERENCE.md's paragraph splitting `ready_wait` names `wait_<cause>` for each of
    `metrics.READY_CAUSES` and no other, its splitting of `idle` `idle_<cause>` for each of
    `metrics.IDLE_CAUSES` and no other, and each one's retrospective share names the fields every
    split has had, `retro.READY_SPLIT` and `retro.IDLE_SPLIT`, in order."""
    retro = _sdlc_module("sdlc_split_fields").retro
    ready = _reference_paragraph("splits `ready_wait` by what it waited on")
    assert set(_fields(ready, "wait_")) == set(metrics.READY_CAUSES), ready
    idle = _reference_paragraph("splits `idle` the same way")
    assert set(_fields(idle, "idle_")) == set(metrics.IDLE_CAUSES), idle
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


def test_a_machine_class_reads_back_as_written() -> None:
    """372 R4: `Sdlc-Machine` reads back as `machine`, its numbers as ints and its class as the
    text it was written as, so an all-digit class keeps its leading zero."""
    back = metrics.parse_trailers(
        "Close 001-reopen-drafts\n\nSdlc-Machine: cores=8 mem_gb=16 arch=arm64 class=01234567"
    )
    assert back["machine"] == {"cores": 8, "mem_gb": 16, "arch": "arm64", "class": "01234567"}


def test_the_machine_line_names_only_what_was_read() -> None:
    """372 R1: the line names the facts read, in order, never a missing one as 0, and a class only
    when all three are known; with none known there is no line."""
    full = metrics.machine_trailer({"cores": 8, "mem_gb": 16, "arch": "arm64"})
    cls = metrics.machine_class(8, 16, "arm64")
    assert full == f"Sdlc-Machine: cores=8 mem_gb=16 arch=arm64 class={cls}"
    partial = metrics.machine_trailer({"cores": 8, "mem_gb": None, "arch": "arm64"})
    assert partial == "Sdlc-Machine: cores=8 arch=arm64"
    assert "=0" not in partial and "class=" not in partial
    assert metrics.machine_trailer({"cores": None, "mem_gb": 16, "arch": None}) == (
        "Sdlc-Machine: mem_gb=16"
    )
    assert metrics.machine_trailer({"cores": None, "mem_gb": None, "arch": None}) is None
    assert metrics.machine_trailer({}) is None


def test_a_machine_class_is_stable_and_ignores_small_memory_differences() -> None:
    """372 R2: the class is the first 8 hex digits of a hash of the cores, the memory rounded to
    the nearest power of two and the arch: 15 and 16 GB share one, 16 and 32 don't, and the same
    facts always give the same class."""
    one = metrics.machine_class(8, 16, "arm64")
    assert re.fullmatch(r"[0-9a-f]{8}", one)
    hashed = hashlib.sha256(b"cores=8 mem=16 arch=arm64").hexdigest()[:8]
    assert metrics.machine_class(8, 15, "arm64") == hashed
    assert metrics.machine_class(8, 16, "arm64") == one
    assert metrics.machine_class(8, 15, "arm64") == one
    assert metrics.machine_class(8, 32, "arm64") != one
    assert metrics.machine_class(16, 16, "arm64") != one
    assert metrics.machine_class(8, 16, "x86_64") != one


def test_the_machine_line_matches_its_fixed_shape() -> None:
    """372 R3: the line holds numbers, one arch word and a hex hash, nothing else: an arch holding
    a path and a space loses both, and the common spellings are made one."""
    shape = re.compile(
        r"^Sdlc-Machine: cores=\d+ mem_gb=\d+ arch=[A-Za-z0-9_.:,-]{1,16} class=[0-9a-f]{8}$"
    )
    line = metrics.machine_trailer({"cores": 4, "mem_gb": 8, "arch": "/srv/rig 7/x86 box"})
    assert shape.match(line), line
    arch = line.split("arch=")[1].split()[0]
    assert "/" not in arch and len(arch) <= 16, arch
    assert line.count(" ") == 4, line
    assert metrics.arch_word("AMD64") == "x86_64"
    assert metrics.arch_word("aarch64") == "arm64"
    assert metrics.arch_word("ARM64") == "arm64"
    assert metrics.arch_word("") is None and metrics.arch_word(None) is None


# ---------------------------------------------------------------- a stage run by hand (428)


def _run_step(t: float, step: str, ident: str = "b1") -> list[dict]:
    """A Bash call running `sdlc.py <step>` as a skill runs it, and its result."""
    line = f'uv run --quiet --script "${{CLAUDE_PLUGIN_ROOT}}"/scripts/sdlc.py {step} 012'
    return [asst(t, f"m{t}", [tool("Bash", ident, command=line)]), result(t + 0.5, ident)]


def _steps(events: list) -> list[tuple]:
    return [(e["name"], e["stage"], e["skill"]) for e in events if e["kind"] == "step"]


def test_a_step_run_inside_its_skill_names_the_skill(tmp_path: Path) -> None:
    events = _events(tmp_path, [cmd(0, "sdlc:intent"), user(1, "yes"), *_run_step(2, "new")])
    assert _steps(events) == [("new", "intent", "sdlc:intent")]


def test_a_step_typed_message_first_names_the_skill(tmp_path: Path) -> None:
    """The shape Claude Code records a typed command in, `<command-message>` first."""
    text = (
        "<command-message>sdlc:ship</command-message>\n"
        "<command-name>/sdlc:ship</command-name>\n<command-args>012</command-args>"
    )
    events = _events(tmp_path, [user(0, text), *_run_step(1, "ship")])
    assert _steps(events) == [("ship", "ship", "sdlc:ship")]


def test_a_step_run_with_no_skill_started_has_none(tmp_path: Path) -> None:
    events = _events(tmp_path, [user(0, "please open a change"), *_run_step(1, "new")])
    assert _steps(events) == [("new", "intent", None)]


def test_another_slash_command_ends_the_skill(tmp_path: Path) -> None:
    session = [cmd(0, "sdlc:spec"), cmd(1, "reload-plugins"), *_run_step(2, "mark-spec")]
    assert _steps(_events(tmp_path, session)) == [("mark-spec", "design", None)]


def test_a_plain_reply_keeps_the_skill_and_the_skill_tool_starts_one(tmp_path: Path) -> None:
    session = [
        user(0, " /sdlc:close 012"), *_skill_call(1, "sdlc:close"), user(2, "yes"),
        *_run_step(3, "close"),
    ]  # fmt: skip
    assert _steps(_events(tmp_path, session)) == [("close", "close", "sdlc:close")]


def test_a_mention_is_no_step(tmp_path: Path) -> None:
    """A command naming the script in a message or a search runs no step."""
    line = "git commit -m 'teach ship the check'  # scripts/sdlc.pyx ship"
    session = [asst(0, "m0", [tool("Bash", "b1", command=line)]), result(0.5, "b1")]
    assert _steps(_events(tmp_path, session)) == []


def test_a_factory_role_session_gives_no_step(tmp_path: Path) -> None:
    session = [user(0, "build it"), *_run_step(1, "ship")]
    events = _role_events(tmp_path, {"b1": session}, {"b1": "builder"})
    assert _steps(events) == []


def test_by_hand_names_each_stage_a_step_ran_outside_its_skill() -> None:
    def step(name: str, stage: str, skill: str | None) -> dict:
        return {"ts": T0, "kind": "step", "name": name, "stage": stage, "skill": skill}

    assert metrics.by_hand([]) == []
    events = [
        step("new", "intent", "sdlc:intent"),
        step("mark-spec", "design", "sdlc-factory:spec"),
        step("ship", "ship", None),
        step("close", "close", "sdlc:ship"),
        step("close", "close", "sdlc:close"),
    ]
    assert metrics.by_hand(events) == ["ship", "close"]
    landed = [
        step("ship", "ship", "sdlc-factory:land"),
        step("close", "close", "sdlc-factory:land"),
    ]
    assert metrics.by_hand(landed) == []
    assert metrics.by_hand([step("close", "close", "sdlc:drop")]) == []


def test_the_by_hand_trailer_round_trips() -> None:
    summary = _summary([])
    assert not any(line.startswith("Sdlc-ByHand") for line in metrics.trailers(summary))
    for stages, line in ((["intent", "ship"], "stages=intent,ship"), ([], "stages=none")):
        summary["coverage"] = "transcripts=1 complete"
        summary["by_hand"] = stages
        lines = metrics.trailers(summary)
        assert f"Sdlc-ByHand: {line}" in lines
        assert metrics.parse_trailers("\n".join(lines))["by_hand"] == stages
    summary["coverage"] = "none: no transcripts for this repo"
    assert not any(line.startswith("Sdlc-ByHand") for line in metrics.trailers(summary))
    assert "by_hand" not in metrics.parse_trailers("Sdlc-Mode: manual")


# ---------------------------------------------------------------- 468: memory held outside


@pytest.mark.portable
def test_an_outside_rerun_line_counts_as_no_mend_or_reask() -> None:
    """468 R13: `<role> <round> outside` in `runs/mended` is neither a mend nor a reask to the
    retrospective's counts."""
    sdlc = _sdlc_module("sdlc_outside_counts")
    records = sdlc.run_records
    files = {
        records.DECISION_FILE: "DECISION: READY\n",
        records.MENDED.as_posix(): "code 1 outside\ncode 1\nbuilder 2 reask\n",
    }
    counts = records.autonomy_counts(files.get, lambda rel: "")
    assert counts["mends"] == {"build": 1, "landing": 0}, counts
    assert counts["roles"] == {"code": 1}, counts


def test_process_names_stay_out_of_the_commit(tmp_path: Path, monkeypatch, capsys) -> None:
    """468 R16: an agent park and an outside-unrun record made under a stand-in process named
    `examplecached` leave that name in no file of the change's folder, nor in a trailer close's
    `measure` writes; the machine's reading, in the git common dir, alone holds it."""
    from factory_helpers import NAME, _change, _git, _run, factory

    name = "examplecached"
    gb = 2**30
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    answers = iter([True])
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: next(answers, None))
    monkeypatch.setattr(
        factory.machine_pool,
        "memory_figures",
        lambda: {"wanted": 18 * gb, "has": 16 * gb, "parts": {}, "critical": False},
    )
    monkeypatch.setattr(factory.machine_pool, "process_list", lambda: [
        {"pid": 300, "ppid": 1, "bytes": 8 * gb, "name": name},
        {"pid": 400, "ppid": 1, "bytes": gb, "name": "python3"}])  # fmt: skip
    monkeypatch.setattr(factory.machine_pool, "_factory_roots", lambda where: {400})
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["parked"]["step"] == "agent", out
    reading = (factory._slot_dir(root) / factory.run_records.MACHINE_READING).read_text(
        encoding="utf-8"
    )
    assert name in reading, "the reading names it, outside the tree"
    target = folder / "reviews" / "round-1" / "code.md"
    target.parent.mkdir(parents=True)
    target.write_text("UNRUN: tests\n", encoding="utf-8")
    factory._note_unrun(root, folder, target,
                        f"1 of 1 commands refused for room, {factory.OUTSIDE_MARK}")  # fmt: skip
    (folder / factory.run_records.MENDED).write_text("code 1 outside\n", encoding="utf-8")
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    for path in folder.rglob("*"):
        if path.is_file():
            assert name not in path.read_text(encoding="utf-8", errors="replace"), path
    _git(root, "add", "-A")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "x")
    sdlc = _sdlc_module("sdlc_outside_names")
    cfg = sdlc.load_config(root)[0]
    cfg["metrics"]["transcripts"] = False
    lines = sdlc.closing.measure_change(root, NAME, cfg)[1]
    assert lines and not [ln for ln in lines if name in ln], lines


def test_a_marshal_session_gets_its_own_role_line(tmp_path) -> None:
    """596 R16: a change folder whose `runs/marshal.sessions` names a session, with its
    `costs.jsonl` row, measures that session under a role of its own: an `Sdlc-Role: marshal …`
    line with its runs, time, tokens and model, never folded into the builder's or another's."""
    files = {
        "runs/marshal.sessions": "sess-m\n",
        "runs/builder.sessions": "sess-b\n",
        "runs/costs.jsonl": json.dumps({"session": "sess-m", "role": "marshal",
                                        "model": "claude-opus-4", "purpose": "land"}) + "\n"
        + json.dumps({"session": "sess-b", "role": "builder", "model": "claude-sonnet-4"}) + "\n",
    }  # fmt: skip
    listing = lambda d: "\n".join(p for p in files if p.startswith(d + "/"))  # noqa: E731
    roles = records.session_roles(files.get, listing)
    models = records.session_models(files.get)
    assert roles == {"sess-m": "marshal", "sess-b": "builder"}, roles
    sessions = {
        "sess-m": [user(0, "Rule on the train."), asst(1, "m1", tokens=9), turn(2, 2)],
        "sess-b": [user(10, "Build it."), asst(11, "m2", tokens=4), turn(12, 2)],
    }
    events = _role_events(tmp_path, sessions, roles, models)
    lines = metrics.trailers(_summary(events, way="factory"))
    [line] = [ln for ln in lines if ln.startswith("Sdlc-Role: marshal ")]
    back = metrics.parse_trailers(line)["roles"]["marshal"]
    assert back["runs"] == 1 and back["out"] == 9 and back["model"] == "claude-opus-4", back
    assert back["agent"] > 0, "its time"
    builder = _role_line(events)
    assert builder["out"] == 4 and builder["model"] == "claude-sonnet-4", "never folded in"
