"""153: close, the push and the main lock live in `scripts/closing.py`, and the factory's landing
in `plugins/factory/scripts/landing.py`, each loaded by path and bound to a live view of its
script's names, so `[review] sensitive` can name them and a change elsewhere in either script
stays light. These read source: where the code lives, where the line between script and module
falls, and that neither module does anything while it loads."""

from __future__ import annotations

import ast
import importlib.util
import json
import re
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.portable

ROOT = Path(__file__).resolve().parents[1]
SDLC_PY = ROOT / "scripts" / "sdlc.py"
CLOSING_PY = ROOT / "scripts" / "closing.py"
UPDATES_PY = ROOT / "scripts" / "updates.py"
CI_READING_PY = ROOT / "scripts" / "ci_reading.py"
UPSTREAM_PY = ROOT / "scripts" / "upstream.py"
FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
LANDING_PY = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
RUN_STATE_PY = ROOT / "plugins" / "factory" / "scripts" / "run_state.py"
AUTOPILOT_PY = ROOT / "plugins" / "factory" / "scripts" / "autopilot.py"
EVIDENCE_PY = ROOT / "plugins" / "factory" / "scripts" / "evidence.py"
PARKING_PY = ROOT / "plugins" / "factory" / "scripts" / "parking.py"
HOLDING_PY = ROOT / "plugins" / "factory" / "scripts" / "holding.py"
MACHINE_PY = ROOT / "plugins" / "factory" / "scripts" / "machine_pool.py"
TRAIN_PY = ROOT / "plugins" / "factory" / "scripts" / "train.py"
PATCH_PY = ROOT / "plugins" / "factory" / "scripts" / "patch_round.py"

# R1's named entries: the lock family, close and its own helpers, and the push.
CLOSING_NAMES = {
    "_msvcrt_lock",
    "_msvcrt_unlock",
    "_flock_lock",
    "_flock_unlock",
    "_lock",
    "_unlock",
    "_lock_path",
    "_LOCK_DEPTH",
    "LOCK_HELD_ENV",
    "LOCK_RELEASE_ENV",
    "RELEASE_LINE",
    "_inherited",
    "_hand_back",
    "_lock_depth",
    "_main_lock",
    "_inherit_lock",
    "cmd_close",
    "_close_commit",
    "_drop_record",
    "_handoff",
    "HANDOFF_ENV",
    "_cleanup_plan",
    "CLEANUP_TIMEOUT",
    "_carries_others",
    "_ff_deletions",
    "_push",
    "_push_plan",
    # 172 R3: close's steps, and the stages around them.
    "_Close",
    "_step_merge",
    "_step_verify",
    "_step_measure",
    "_step_archive",
    "_step_remove_folder",
    "_step_tell_issues",
    "_step_record",
    "_step_remove_worktree",
    "_step_delete_branch",
    "_step_push",
    "_step_cleanup",
    "_close_target",
    "_close_refusals",
    "_close_preview",
    "_close_steps",
    "_run_close_steps",
}

# 312 R1: the update check. The readers of the plugin's installs, which `retro.py` and
# `upstream.py` read too, stay in `sdlc.py` (`SHARED_UPDATE_NAMES`).
UPDATES_NAMES = {
    "cmd_update", "hook_line", "update_nudge", "update_line", "check_update", "read_update_cache",
    "_update_cache_path", "installed_check", "update_report", "latest_release", "_stale",
    "UPDATE_CACHE", "UPDATE_EVERY", "RELEASE_TAG_RE", "IN_PLACE_WHY",
}  # fmt: skip
SHARED_UPDATE_NAMES = {
    "release_source", "in_place", "parse_installs", "plugin_installs", "most_specific",
    "_scope_rank", "SCOPE_ORDER", "UPDATE_PLUGINS", "UPDATE_MARKETPLACE", "UPDATE_TIMEOUT",
    "setup_nudge", "cli_update",
}  # fmt: skip

# 312 R2: the base branch's CI reading.
CI_READING_NAMES = {
    "base_ci", "ci_problem", "_ci_red_at", "_ci_cache_path", "_read_ci_cache", "_write_ci_cache",
    "CI_CACHE", "CI_EVERY", "CI_FRESH", "CI_TIMEOUT", "CI_STATES", "CI_FAILED",
}  # fmt: skip

# 312 R3: upstream bugs; `cli_upstream` stays in `sdlc.py`.
UPSTREAM_NAMES = {
    "upstream_tracker", "_upstream_path", "upstream_info", "parse_upstream_input",
    "host_specifics", "_layout", "_cut_path", "_cut_host", "_tool_version", "upstream_diagnostics",
    "_fence", "upstream_body", "_upstream_record", "_write_upstream_record", "upstream_render",
    "upstream_send",
    "UPSTREAM_INPUT", "UPSTREAM_RECORD", "UPSTREAM_FIELDS", "UPSTREAM_MARKER", "UPSTREAM_TAIL",
    "LEFT_OUT_NOTE", "UPSTREAM_COMMON", "UPSTREAM_GENERIC", "UPSTREAM_SHORT", "_URL_RE",
    "_PATH_RE", "_SCP_RE", "_MENTION_RE", "_TRAILER_RE", "_SHA_RE", "_ISSUE_REF_RE", "_REMOTE_RE",
    "_HELD",
}  # fmt: skip

# The modules bound to `sdlc.py`, each of whose `sdlc.<name>` calls counts as the script's own for
# every other one's line.
SDLC_BOUND = {
    "retro": ROOT / "scripts" / "retro.py",
    "board": ROOT / "scripts" / "board.py",
    "closing": CLOSING_PY,
    "updates": UPDATES_PY,
    "ci_reading": CI_READING_PY,
    "upstream": UPSTREAM_PY,
}


def _beside(name: str) -> list[Path]:
    """The modules bound to `sdlc.py` but `name`."""
    return [path for other, path in SDLC_BOUND.items() if other != name]


# R2's named entries, as 500 R3 left them: land, land --close, land-check and land-verdicts.
LANDING_NAMES = {
    "cmd_land",
    "cmd_land_close",
    "cmd_land_check",
    "_train_moved",
    "cmd_land_verdicts",
    "land_verdict",
    # 185: the train's clearance of a change's acceptance checks, which `agent --task
    # land-checks` asks before it runs and hashes the file it files a judgement of.
    "checks_clearance",
    "checks_sha",
    # 308 R7: the landing's acceptance checks cleared before ready, beside `_accept_state()`.
    "cmd_precheck",
    # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.
    "_unlanded",
    # 456 R9, R10, R21: what the patch round reads of a landing: the kept lines it is offered, a
    # fix a landing from before it carried and that fix's words.
    "kept_at_landing",
    "carried_fix",
    "read_fix_words",
}

# 500 R2: the train: its command, state, reading, tip gate and build, ejection, run loop and
# resolve, every entry `landing.py` held for them before 500, and the names the spec adds.
TRAIN_NAMES = {
    "cmd_train",
    "_train_fail",
    "_train_took_part",
    "_train_begin",
    "_train_reading",
    "_train_command",
    "_train_waits",
    "train_gating",
    "_train_gate",
    "_train_eject",
    "_train_stop",
    "_train_cancel",
    "_train_run",
    "train_path",
    "train_live",
    "train_onto",
    "train_names",
    "train_record",
    "train_running",
    "TRAIN_STATE",
    "TRAIN_RUN_LOCK",
    "TRAIN_CANCEL",
    "TRAIN_RUN_ENV",
    "TRAIN_STEPS",
    "RUN_STEPS",
    "RUN_UNDER_WAY",
    "RUN_EJECTS",
    "RUN_STOPS",
    "RERUN",
    "PUT_BACK",
    "run_lock",
    "_run_env",
    "_run_one",
    "_run_group",
    "_run_plan",
    "_run_end",
    "_run_loop",
    "_rebase_settling",
    "cmd_resolve",
    # 456 R21: whether a change a train put back still holds its landing commit.
    "_landing_commit",
    # 484 R2, R4: the one rule a landing gate stands on a round gate by, and the remainder it runs
    # in `check`'s place, which `gate --land` asks too.
    "reusable_gate",
    "land_rest_for",
    "leak_lines",
    # 500 R2: what the spec adds by name: the state's write, the tip's build, the loop's body and
    # its stop after a deploy, the put-back's tip rule and resolve's replay.
    "write_train",
    "build_due",
    "_train_build",
    "_run_steps",
    "_deploy_stop",
    "deploy_said",
    "landed_tip",
    "_replay",
    "_conflict_stages",
    "REPLAYED",
    "LAND_RESOLUTION",
}

# 500 R4: the patch round's commands and their own readers, from `factory.py`, and the two readers
# of which done rounds a landing commit holds, from `landing.py`.
PATCH_NAMES = {
    "cmd_patch", "patch_offer", "patch_question", "patch_preview", "patch_kept", "patch_reviews",
    "patch_fixes", "patch_mended", "patch_review_due", "patch_lines", "patch_build_id",
    "_patch_diff", "read_patch_words", "patch_verdicts", "_record_patch_end",
    "cmd_patch_verdicts", "_patch_task",
    "patch_unamended", "patch_amended",
}  # fmt: skip

# 500 R5: the round's neighbours that stay in `factory.py`: the record readers core's copies are
# pinned to and the gate reads, the worktree's tree, the round's config and gate command, and the
# two adapters.
PATCH_STAYS = {
    "patch_path", "patch_rounds", "read_patch_ask", "patch_asks", "patch_state", "done_patches",
    "worktree_tree", "_patch_cfg", "_patch_command",
    "cli_patch", "cli_patch_verdicts",
}  # fmt: skip
# 500 R5: the patch round's landing commit, which stays in `landing.py` beside the other commits.
PATCH_LANDING_STAYS = {
    "_amend_patch", "_write_amended", "_patch_plan", "_patch_item", "_patched_line", "PATCH_STRAYS",
}  # fmt: skip

# 171 R1: the build loop's one reading, and every function only it calls.
RUN_STATE_NAMES = {
    "loop_state",
    "early_stop",
    "settled",
    "_untouched",
    "cheap_nits",
    "_gate_state",
    "read_gate",
    "decision_preamble",
}

# 216: autopilot's command, its run's named state, and its loop. `factory.py` keeps the lock and
# what other modules read (`autopilot_running()`, `answer`, the agent's change-less tasks).
AUTOPILOT_NAMES = {
    "cmd_autopilot",
    "AUTOPILOT_CANCEL",
    "AUTOPILOT_STEPS",
    "TRAIN_COMMANDS",
    "autopilot_lock",
    "autopilot_config",
    "candidates",
    "review_debt",
    "change_risk",
    "hold_causes",
    "run_step",
    "run_loop",
    "summary",
    "write_summary",
}

# 292 R1: the evidence check: the session's calls read from its stream, the record `agent` writes,
# its redaction, a reply's citations, the refusals' words and `evidence_problems()`'s judgement.
EVIDENCE_NAMES = {
    "EVIDENCE", "EXIT_RE", "RUNS_THE_CHANGE", "EVIDENCE_ROLES", "UNRECORDED",
    "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",
    "REPLY_RE", "RECORD_EXIT_RE", "REDACTED", "SECRET_NAME", "SECRET_SHAPES",
    "_redacted", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
    "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
    "write_evidence_record", "REPLACED", "RUN_FIELD_RE", "record_runs", "citations_digest",
    "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
    "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "_home_walk",
    "_home_run", "HEREDOC_RE", "_still_open",
    "cited_commands",
    "_heredoc_end", "command_parts",
    "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
    "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
    "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",
    "CITED_REFUSED", "CITED_COPIED", "REFUSED_BEFORE_RUN", "NOT_EXECUTED", "_refused",
    "_refused_why", "_not_executed",
    "_ran_in", "_copied",
    "FILE_READERS", "READ_NOT_RUN", "_reads_a_file", "evidence_problems",
    "EXIT_CODE_RE", "ECHO_EXIT_RE", "_result_text", "session_calls", "_read_result",
    # 490: one judgement, its never-ran findings and their shapes, and the `&&` chain's reading.
    "_judged", "_problem", "never_ran_findings", "SHAPE_INSIDE", "SHAPE_PIPE", "SHAPE_CHAIN",
    "SHAPE_CD", "SHAPE_ALIKE", "SHAPE_UNSEEN", "_ran_as_cited", "_never_ran_shape", "MOVES",
    "_and_chain",
}  # fmt: skip

# 293 R1: the park (the host's busy answer, the record and its two moves) and readiness.
PARKING_NAMES = {
    "_park", "busy_of", "busy_line", "park_fields", "park_text", "read_park", "capped_park",
    "park_now", "_gate_busy", "cmd_park",
    # 468: an agent step's park, and its removal as the step's session starts.
    "_agent_busy", "drop_agent_park",
    # 475: a gate's park, removed at an attempt that isn't busy, never an agent's.
    "drop_gate_park",
    "cmd_ready", "ready",
}  # fmt: skip

# 338 R1: what a change waits on, the overlap measure, the hold's record and question, and its
# release and command.
HOLDING_NAMES = {
    "waits_on", "dep_states", "_change_trees", "change_texts",
    "named_paths", "named_symbols", "symbol_spans", "_md_spans", "_string_after", "_code_spans",
    "_hunks", "overlap_of", "_names_span", "_tracked",
    "held", "held_record", "held_approves", "held_question", "wait_text", "_measure_text",
    "wait_lines", "held_lines",
    "release_state", "spend_hold", "hold_release", "_pause", "hold_wait", "cmd_hold",
    "set_depends", "_id_key",
}  # fmt: skip

# 338 R3: the hold's neighbours that stay in `factory.py`, each called from outside the seam.
HOLD_STAYS = {
    "cli_hold", "depends_ids", "cmd_start", "_start_out", "run_digest", "build_preview",
}  # fmt: skip

# 491 R1: the machine's pool: the budget and weights, the gate queue and its slots, the holds and
# their records, the fit, and the memory and CPU readings.
MACHINE_NAMES = {
    "_machine", "machine_of", "step_weight",
    "read_ticket", "read_urgent", "queue_order", "gate_turns", "slot_range", "slot_pick",
    "take_plan", "gate_dependents", "_take_ticket", "_drop_ticket", "_drop_pair", "_live_tickets",
    "gate_queue_at", "_take_place", "_slots_text", "_use_text", "_place_line", "machine_slots",
    "_whole", "read_hold", "_note_cause", "_note_ticket", "_take_hold", "_clear_dead_holds",
    "_append_wait", "_children_usage", "_use_start", "_use_end", "_append_history",
    "_history_rows",
    "usable_cores", "machine_share", "held_weight", "_row_cores", "measured_cores", "fit_weight",
    "_read_cpu", "_cpu_busy", "_waiting_cores",
    "_read_memory", "_short_of_memory", "pressure_of", "memory_pressure", "figures_of",
    "memory_figures", "processes_of", "memory_split", "outside_pressure", "process_list",
    "_factory_roots", "cpu_of", "cpu_reading",
}  # fmt: skip

# 491 R2: the pool's neighbours that stay in `factory.py`, each serving more than the pool.
MACHINE_STAYS = {
    "_slot_dir", "_try_lock", "_unlock", "_write_atomic", "_record_write", "_ticket_alive",
    "_busy", "SlotWaitExpired", "MemoryWaitExpired", "agent_hold", "command_hold",
    "command_slots", "_agent_reading", "accept_share", "cmd_urgent", "child_env", "_run_check",
    "autopilot_running",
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

# The modules `factory.py` loads by path and binds, by what it calls each, and each one's named
# entries.
FACTORY_BOUND = {
    "landing": LANDING_PY,
    "run_state": RUN_STATE_PY,
    "autopilot": AUTOPILOT_PY,
    "evidence": EVIDENCE_PY,
    "parking": PARKING_PY,
    "holding": HOLDING_PY,
    "machine_pool": MACHINE_PY,
    "train": TRAIN_PY,
    "patch_round": PATCH_PY,
}
FACTORY_NAMES = {
    "landing": LANDING_NAMES,
    "run_state": RUN_STATE_NAMES,
    "autopilot": AUTOPILOT_NAMES,
    "evidence": EVIDENCE_NAMES,
    "parking": PARKING_NAMES,
    "holding": HOLDING_NAMES,
    "machine_pool": MACHINE_NAMES,
    "train": TRAIN_NAMES,
    "patch_round": PATCH_NAMES,
}


def _factory_beside(name: str) -> list[Path]:
    """The modules bound to `factory.py` but `name`: all eight others (500 R6)."""
    return [path for other, path in FACTORY_BOUND.items() if other != name]


# script, module, what the script calls the module, what the module calls the script, R's names,
# and the other modules bound to the script, whose `<script>.<name>` calls count as the script's.
PAIRS = [
    pytest.param(
        SDLC_PY,
        CLOSING_PY,
        "closing",
        "sdlc",
        CLOSING_NAMES,
        _beside("closing"),
        id="closing",
    ),
    pytest.param(
        SDLC_PY, UPDATES_PY, "updates", "sdlc", UPDATES_NAMES, _beside("updates"), id="updates"
    ),
    pytest.param(
        SDLC_PY,
        CI_READING_PY,
        "ci_reading",
        "sdlc",
        CI_READING_NAMES,
        _beside("ci_reading"),
        id="ci_reading",
    ),
    pytest.param(
        SDLC_PY, UPSTREAM_PY, "upstream", "sdlc", UPSTREAM_NAMES, _beside("upstream"), id="upstream"
    ),
    *(
        pytest.param(
            FACTORY_PY,
            path,
            modvar,
            "factory",
            FACTORY_NAMES[modvar],
            _factory_beside(modvar),
            id=modvar,
        )  # fmt: skip
        for modvar, path in FACTORY_BOUND.items()
    ),
]


def _tree(path: Path) -> ast.Module:
    """The parsed source of the file at `path`."""
    return ast.parse(path.read_text(encoding="utf-8"))


def _defined(tree: ast.Module) -> set[str]:
    """Every name a top-level statement defines: a def, a class, or an assignment's targets."""
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
            names.add(node.name)
        elif isinstance(node, ast.Assign | ast.AnnAssign):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                for sub in ast.walk(target):
                    if isinstance(sub, ast.Name):
                        names.add(sub.id)
    return names


def _functions(tree: ast.Module) -> dict[str, ast.AST]:
    """Each top-level function of `tree`, by its name."""
    return {
        node.name: node
        for node in tree.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }


def _reached(tree: ast.AST, via: str) -> set[str]:
    """The names `tree` reads as `<via>.<name>`."""
    return {
        node.attr
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id == via
    }


def _named(tree: ast.AST) -> set[str]:
    """Every bare name `tree` reads or writes, a call's function included."""
    return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}


def _load(name: str, path: Path):
    """The module at `path`, loaded by path under `name`, as the scripts load each other."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize(
    "script, module, names",
    [
        pytest.param(SDLC_PY, CLOSING_PY, CLOSING_NAMES, id="closing"),
        pytest.param(SDLC_PY, UPDATES_PY, UPDATES_NAMES, id="updates"),
        pytest.param(SDLC_PY, CI_READING_PY, CI_READING_NAMES, id="ci_reading"),
        pytest.param(SDLC_PY, UPSTREAM_PY, UPSTREAM_NAMES, id="upstream"),
        pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),
        pytest.param(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES, id="run_state"),
        pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
        pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
        pytest.param(FACTORY_PY, MACHINE_PY, MACHINE_NAMES, id="machine_pool"),
        pytest.param(FACTORY_PY, TRAIN_PY, TRAIN_NAMES, id="train"),
        pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),
    ],
)
def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
    """R1, R2: each named entry is defined in the module and not in the script, so the module's
    path in `[review] sensitive` names the code."""
    assert module.exists(), f"{module.name} is missing"
    in_script = names & _defined(_tree(script))
    missing = names - _defined(_tree(module))
    assert not in_script, f"{script.name} still defines {sorted(in_script)}"
    assert not missing, f"{module.name} lacks {sorted(missing)}"


def test_close_push_and_the_lock_live_in_closing() -> None:
    """R1, by its own name."""
    test_the_named_code_lives_in_its_module(SDLC_PY, CLOSING_PY, CLOSING_NAMES)


def test_the_update_check_lives_in_updates() -> None:
    """312 R1: the update check is `updates.py`'s, and the readers other modules share stay in
    `sdlc.py`, none of them taken by the module."""
    test_the_named_code_lives_in_its_module(SDLC_PY, UPDATES_PY, UPDATES_NAMES)
    left = SHARED_UPDATE_NAMES - _defined(_tree(SDLC_PY))
    assert not left, f"sdlc.py no longer defines {sorted(left)}"
    taken = SHARED_UPDATE_NAMES & _defined(_tree(UPDATES_PY))
    assert not taken, f"updates.py took {sorted(taken)}"


def test_the_default_branch_is_still_a_common_name(tmp_path: Path) -> None:
    """312 R4: `UPSTREAM_COMMON` can't read `DEFAULT_TRUNK` while `upstream.py` loads, so
    `host_specifics()` joins it when it runs: a repo on `main` never has `main` cut."""
    import subprocess

    repo = tmp_path / "host"
    repo.mkdir()
    for args in (["init", "-q", "-b", "main"], ["commit", "-q", "--allow-empty", "-m", "x"]):
        subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
    sdlc = _load("sdlc_common_branch_test", SDLC_PY)
    assert sdlc.DEFAULT_TRUNK not in sdlc.upstream.UPSTREAM_COMMON
    names = sdlc.upstream.host_specifics(repo)["names"]
    assert sdlc.DEFAULT_TRUNK not in names, names


def _module_doc(path: Path) -> str:
    """The module's docstring, its whitespace folded."""
    return " ".join((ast.get_docstring(_tree(path)) or "").split())


def _binding_said(doc: str) -> list[str]:
    """What a bound module's docstring must say of its line and its binding."""
    return [rule for rule in ("tests/test_modules.py", "live view") if rule not in doc]


def test_the_updates_docstring_holds_the_rules() -> None:
    """312 R11: `updates.py`'s docstring is the update check's contract."""
    doc = _module_doc(UPDATES_PY)
    rules = ("sdlc-update.json", "UPDATE_EVERY", "git ls-remote", "claude plugin list",
             "hooks/hooks.json", "exit 0", "in place")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"updates.py's docstring lacks {missing}"


def test_the_ci_reading_docstring_holds_the_rules() -> None:
    """312 R11: `ci_reading.py`'s docstring is the CI reading's contract."""
    doc = _module_doc(CI_READING_PY)
    rules = ("sdlc-ci.json", "ci()", "unknown", "never red", "CI_EVERY", "CI_FRESH")
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"ci_reading.py's docstring lacks {missing}"


def test_the_upstream_docstring_holds_the_rules() -> None:
    """312 R11: `upstream.py`'s docstring is upstream bugs' contract."""
    doc = _module_doc(UPSTREAM_PY)
    rules = ("sdlc-upstream-input.md", "sdlc-upstream.json", "sdlc:host-bug:", "allowlist",
             "--render", "--send", "recorded_issues()")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"upstream.py's docstring lacks {missing}"


def test_the_docs_point_to_the_new_modules() -> None:
    """312 R12: AGENTS.md's *Modules loaded by path* names the three modules, and AGENTS.md
    names none of their functions but those `sdlc.py` calls into; CONTRIBUTING.md's Layout has a
    row for each."""
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    para = agents[agents.index("**Modules loaded by path.**") :]
    para = para[: para.index("\n\n")]
    script = _tree(SDLC_PY)
    layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
    for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
                         ("upstream", UPSTREAM_PY)):  # fmt: skip
        assert path.name in para, f"*Modules loaded by path* doesn't name {path.name}"
        assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"
        functions = set(_functions(_tree(path))) - _reached(script, modvar)
        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", agents))
        assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"


def test_close_is_a_sequence_of_named_steps() -> None:
    """172 R1, R2: `cmd_close` is a short run of named steps, with no step nested inside it, and
    no function in `closing.py` is long enough to make a review of it a long read."""
    functions = _functions(_tree(CLOSING_PY))
    close = functions["cmd_close"]
    nested = [n.name for n in ast.walk(close) if n is not close and isinstance(n, ast.FunctionDef)]
    assert not nested, f"cmd_close defines {nested}: make each a top-level step"
    body = close.body[1:] if ast.get_docstring(close) else close.body
    lines = body[-1].end_lineno - body[0].lineno + 1
    assert lines <= 40, f"cmd_close's body is {lines} lines, over 40"
    long = {
        name: node.end_lineno - node.lineno + 1
        for name, node in functions.items()
        if node.end_lineno - node.lineno + 1 > 100
    }
    assert not long, f"over 100 lines: {long}"


def test_the_landing_lives_in_landing() -> None:
    """R2, by its own name."""
    test_the_named_code_lives_in_its_module(FACTORY_PY, LANDING_PY, LANDING_NAMES)


def test_the_train_lives_in_train() -> None:
    """500 R2: every train name is `train.py`'s, and neither `landing.py` nor `factory.py`
    defines one."""
    test_the_named_code_lives_in_its_module(FACTORY_PY, TRAIN_PY, TRAIN_NAMES)
    in_landing = TRAIN_NAMES & _defined(_tree(LANDING_PY))
    assert not in_landing, f"landing.py still defines {sorted(in_landing)}"


def test_the_patch_round_lives_in_patch_round() -> None:
    """500 R4: every patch-round name is `patch_round.py`'s, and neither `factory.py` nor
    `landing.py` defines one."""
    test_the_named_code_lives_in_its_module(FACTORY_PY, PATCH_PY, PATCH_NAMES)
    in_landing = PATCH_NAMES & _defined(_tree(LANDING_PY))
    assert not in_landing, f"landing.py still defines {sorted(in_landing)}"


def test_the_patch_rounds_neighbours_stay() -> None:
    """500 R5: the round's record readers, the worktree's tree, its config and gate command and
    the two adapters stay in `factory.py`, the round's landing commit stays in `landing.py`, none
    of them in `patch_round.py`; and `patch` and `patch-verdicts` stay in the registry with their
    help lines and arguments."""
    left = PATCH_STAYS - _defined(_tree(FACTORY_PY))
    assert not left, f"factory.py no longer defines {sorted(left)}"
    gone = PATCH_LANDING_STAYS - _defined(_tree(LANDING_PY))
    assert not gone, f"landing.py no longer defines {sorted(gone)}"
    taken = (PATCH_STAYS | PATCH_LANDING_STAYS) & _defined(_tree(PATCH_PY))
    assert not taken, f"patch_round.py took {sorted(taken)}"
    factory = _load("factory_patch_commands", FACTORY_PY)
    patch, verdicts = factory.COMMANDS["patch"], factory.COMMANDS["patch-verdicts"]
    assert (patch.run, verdicts.run) == (factory.cli_patch, factory.cli_patch_verdicts)
    assert patch.about == "open a patch round on a change at stage test, after the person's yes"
    assert verdicts.about == "name a patch round's next step"
    assert [spec[1] for spec in patch.specs] == [("id",), ("--words",)]
    assert [spec[1] for spec in verdicts.specs] == [("id",), ("--record",)]


def test_patch_round_defines_no_constant() -> None:
    """500 R5: every constant, regex and record path the patch round reads stays in `factory.py`,
    where `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the
    module's one top-level assignment is its binding."""
    assigned = [
        ast.unparse(node)
        for node in _tree(PATCH_PY).body
        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    ]
    assert assigned == ["factory = None"], assigned


def _reached_in(tree: ast.AST, via: str) -> set[str]:
    """The names `tree` reads as `factory.<via>.<name>`."""
    return {
        node.attr
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Attribute)
        and node.value.attr == via
        and isinstance(node.value.value, ast.Name)
        and node.value.value.id == "factory"
    }


@pytest.mark.parametrize(
    "module, modvar, names",
    [
        pytest.param(TRAIN_PY, "train", TRAIN_NAMES, id="train"),
        pytest.param(PATCH_PY, "patch_round", PATCH_NAMES, id="patch_round"),
    ],
)
def test_the_line_between_landing_and_its_modules_holds(
    module: Path, modvar: str, names: set[str]
) -> None:
    """500 R6: a function of `landing.py` that the module reaches as `factory.landing.<name>`,
    that nothing else in `landing.py` names and that `factory.py` doesn't reach as
    `landing.<name>`, should have moved; and a function of the module that `landing.py` reaches
    as `factory.<module>.<name>` but isn't one of the module's named entries should have
    stayed."""
    landing, module_tree = _tree(LANDING_PY), _tree(module)
    by_factory = _reached(_tree(FACTORY_PY), "landing")
    should_move = []
    for name, node in _functions(landing).items():
        if name not in _reached_in(module_tree, "landing") or name in by_factory:
            continue
        if not any(name in _named(n) for n in landing.body if n is not node):
            should_move.append(name)
    assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    stayed = sorted((_reached_in(landing, modvar) & set(_functions(module_tree))) - names)
    assert not stayed, f"landing.py calls these in {module.name}; they should stay: {stayed}"


def test_no_name_is_defined_twice_across_the_split() -> None:
    """500 R7: neither new module defines a top-level name `factory.py`, `landing.py` or the other
    new module defines, the binding aside, so no alias keeps an old reach working while the code
    calls another copy."""
    for module, other in ((TRAIN_PY, PATCH_PY), (PATCH_PY, TRAIN_PY)):
        elsewhere = set().union(*(_defined(_tree(p)) for p in (FACTORY_PY, LANDING_PY, other)))
        both = (_defined(_tree(module)) & elsewhere) - {"factory"}
        assert not both, f"{module.name} defines these again: {sorted(both)}"


# 500 R8: the calls that start git, by the function's own name under any owner, and the commands
# that would commit a change.
GIT_STARTERS = {"_git_run", "_git"}
SUBPROCESS_STARTERS = {"run", "Popen", "check_output", "check_call", "call"}
COMMITTING_CALLS = {"_land_commit", "_amend_patch"}


def _argv(call: ast.Call) -> list[ast.expr]:
    """A call's positional arguments, a list or tuple literal among them read as its items."""
    out: list[ast.expr] = []
    for arg in call.args:
        value = arg.value if isinstance(arg, ast.Starred) else arg
        out.extend(value.elts if isinstance(value, ast.List | ast.Tuple) else [value])
    return out


def _git_verb(argv: list[ast.expr]) -> str | None:
    """The first literal word of a git argv that is neither `git` nor an option, skipping the
    value `-C` or `-c` takes: the git command it runs."""
    skip = False
    for node in argv:
        if skip:
            skip = False
            continue
        if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
            continue
        if node.value == "git":
            continue
        if node.value.startswith("-"):
            skip = node.value in ("-C", "-c")
            continue
        return node.value
    return None


def _call_name(call: ast.Call) -> str | None:
    return getattr(call.func, "id", None) or getattr(call.func, "attr", None)


@pytest.mark.parametrize("module", [TRAIN_PY, PATCH_PY], ids=lambda p: p.name)
def test_the_train_and_the_patch_round_commit_nothing(module: Path) -> None:
    """500 R8: the commit stays in `landing.py`: neither module runs `git commit` through
    `_git_run`, `_git` or `subprocess` under any owner, asks `sdlc.py` to `ship` or `close`, or
    calls `_land_commit` or `_amend_patch`."""
    found = []
    for node in ast.walk(_tree(module)):
        if not isinstance(node, ast.Call):
            continue
        name = _call_name(node)
        owner = getattr(node.func, "value", None)
        starts_git = name in GIT_STARTERS or (
            name in SUBPROCESS_STARTERS and isinstance(owner, ast.Name) and owner.id == "subprocess"
        )
        if starts_git and _git_verb(_argv(node)) == "commit":
            found.append(f"line {node.lineno}: git commit")
        if name == "_sdlc" and any(
            isinstance(c, ast.Constant) and c.value in ("ship", "close")
            for arg in node.args
            for c in ast.walk(arg)
        ):
            found.append(f"line {node.lineno}: sdlc.py ship or close")
        if name in COMMITTING_CALLS:
            found.append(f"line {node.lineno}: {name}()")
    assert not found, f"{module.name} commits: {found}"


def test_no_factory_function_shadows_a_new_module() -> None:
    """500 R13: no function in `factory.py` binds a local named `train` or `patch_round`, by an
    assignment, a walrus, a loop target or a parameter, which would hide the loaded module from
    any later reach of it in that function."""
    found = []
    for fn in ast.walk(_tree(FACTORY_PY)):
        if not isinstance(fn, ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda):
            continue
        args = fn.args
        params = [a.arg for a in args.posonlyargs + args.args + args.kwonlyargs]
        params += [a.arg for a in (args.vararg, args.kwarg) if a is not None]
        stored = [
            n.id for n in ast.walk(fn) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)
        ]
        for name in ("train", "patch_round"):
            if name in params or name in stored:
                found.append(f"{getattr(fn, 'name', 'lambda')} (line {fn.lineno}): {name}")
    assert not found, f"these bind a local that hides a module: {sorted(set(found))}"


def test_the_train_docstring_holds_the_rules() -> None:
    """500 R14: `train.py`'s docstring is the train's contract: its state, its steps, the tip's
    gate and its reuse, the bisection and ejection, the run lock and its steps, the branch moves
    that print their undo, and the commit it leaves to `landing.py`."""
    doc = _module_doc(TRAIN_PY)
    rules = ("TRAIN_STATE", "git common dir", "TRAIN_STEPS", "reusable_gate()", "build_due()",
             "--eject", "reset --keep", "TRAIN_RUN_LOCK", "RUN_STEPS", "resolve --onto",
             "land --close", "--stop", "undo", "factory.FACTORY_SCRIPT", "_amend_record()",
             "landing.py")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"train.py's docstring lacks {missing}"


def test_the_patch_round_docstring_holds_the_rules() -> None:
    """500 R14: `patch_round.py`'s docstring is the patch round's contract."""
    doc = _module_doc(PATCH_PY)
    rules = ("build/patch-<k>", "ask record", "cmd_patch()", "patch_offer()", "patch_verdicts()",
             "patch_review_due()", "PATCH_FIXES", ".amended", "_amend_patch()", "landing.py",
             "NO_PATCH_AUTOPILOT", "factory_records.py")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"patch_round.py's docstring lacks {missing}"


def test_the_run_state_lives_in_run_state() -> None:
    """171 R1, R7, by its own name: the run's reading lives in `run_state.py`, while `verdicts`
    and the records it writes, which the board's copies are pinned to, stay in `factory.py`."""
    test_the_named_code_lives_in_its_module(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES)
    left = VERDICTS_NAMES - _defined(_tree(FACTORY_PY))
    assert not left, f"factory.py no longer defines {sorted(left)}"
    taken = VERDICTS_NAMES & _defined(_tree(RUN_STATE_PY))
    assert not taken, f"run_state.py took {sorted(taken)}"


def test_the_evidence_lives_in_evidence() -> None:
    """292 R1, by its own name: every evidence name is `evidence.py`'s, and `factory.py` keeps
    none of them."""
    test_the_named_code_lives_in_its_module(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES)


# 292 R4: the only `factory.<name>` the evidence module reaches: the records ledger, the
# placeholders and the folder-naming, each `factory.py`'s one implementation, and (354) the base
# branch's `[evidence] redact`, the one reader both the record and the judge ask.
EVIDENCE_REACHES = {"vouched", "_vouch", "_placeholders", "_own_folder", "evidence_redact"}


def test_evidence_reaches_only_its_named_factory_names() -> None:
    """292 R4: the module runs no process and loads nothing: it imports neither `subprocess` nor
    `importlib`, and of `factory.py` it reaches the names `EVIDENCE_REACHES` holds, no
    other."""
    tree = _tree(EVIDENCE_PY)
    imported = {
        alias.name.split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    } | {(n.module or "").split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    assert not imported & {"subprocess", "importlib"}, imported
    assert not {"subprocess", "importlib"} & _named(tree), "the module names no process or loader"
    reached = _reached(tree, "factory")
    assert reached == EVIDENCE_REACHES, f"it reaches {sorted(reached - EVIDENCE_REACHES)}"


def test_the_evidence_docstring_holds_the_rules() -> None:
    """292 R9: the module's docstring is the evidence rules' contract: the section and its
    citations, the record's redaction, a pipe's exit, the negation, the note of a record never
    written, and who runs the change."""
    doc = " ".join((ast.get_docstring(_tree(EVIDENCE_PY)) or "").split())
    rules = ("## Evidence", "$ <command>", "<redacted>", "pipefail", "`! `", "runs/unrecorded",
             "RUNS_THE_CHANGE", "<path-to-clone>")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc]
    assert not missing, f"evidence.py's docstring lacks {missing}"


def test_the_docs_point_to_the_evidence_module() -> None:
    """292 R10: the factory README and AGENTS.md name `evidence.py` and leave its rules to its
    docstring: neither names a function it defines but `evidence_problems()`."""
    functions = set(_functions(_tree(EVIDENCE_PY))) - {"evidence_problems"}
    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
        text = path.read_text(encoding="utf-8")
        assert "evidence.py" in text, f"{path.name} doesn't name evidence.py"
        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
        assert not named, f"{path.name} names {named}: leave them to evidence.py's docstring"


def test_the_park_and_readiness_live_in_parking() -> None:
    """293 R1, by its own name: every park and readiness name is `parking.py`'s, and `factory.py`
    keeps none of them."""
    test_the_named_code_lives_in_its_module(FACTORY_PY, PARKING_PY, PARKING_NAMES)


def test_parking_defines_no_constant() -> None:
    """293 R4: every constant, regex and path the park reads stays in `factory.py`, where
    `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
    one top-level assignment is its binding."""
    assigned = [
        ast.unparse(node)
        for node in _tree(PARKING_PY).body
        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    ]
    assert assigned == ["factory = None"], assigned


def test_park_and_ready_stay_factory_commands() -> None:
    """293 R5: `park` and `ready` stay in `factory.py`'s registry, each adapter defined there with
    its arguments and help line, so the retrospective's `surface` still reads both."""
    assert {"cli_park", "cli_ready"} <= _defined(_tree(FACTORY_PY))
    factory = _load("factory_park_commands", FACTORY_PY)
    park, ready = factory.COMMANDS["park"], factory.COMMANDS["ready"]
    assert (park.run, ready.run) == (factory.cli_park, factory.cli_ready)
    assert park.about == "wait out a parked change's retry, or clear a park past its deadline"
    assert ready.about == "the changes ready to land, in the order to land them"
    assert ready.specs == ()
    (kind, names, _), (group, required, options) = park.specs
    assert (kind, names, group, required) == ("arg", ("id",), "group", True)
    assert [o[1] for o in options] == [("--wait",), ("--clear",)]
    assert [o[2]["help"] for o in options] == [
        "until its retry or deadline; writes nothing",
        "remove an expired runs/parked.md",
    ]


def test_the_parking_docstring_holds_the_rules() -> None:
    """293 R11: the module's docstring is the park's and `ready`'s contract."""
    doc = " ".join((ast.get_docstring(_tree(PARKING_PY)) or "").split())
    rules = ("[park] exit", "SDLC-BUSY-RESOURCE", "SDLC-BUSY-UNTIL", "runs/parked.md", "deadline",
             "retry", "park --wait", "park --clear", "stage: test", "depends_on:")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc]
    assert not missing, f"parking.py's docstring lacks {missing}"


def test_the_docs_point_to_the_parking_module() -> None:
    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
    and `host_env()`, AGENTS.md `git_env()` too, and leave the park's rules to the module's
    docstring: neither names a function it defines."""
    functions = set(_functions(_tree(PARKING_PY)))
    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
        text = path.read_text(encoding="utf-8")
        assert "parking.py" in text, f"{path.name} doesn't name parking.py"
        assert "child_env()" in text, f"{path.name} doesn't name child_env()"
        assert "host_env()" in text, f"{path.name} doesn't name host_env() (332 R10)"
        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
        assert not named, f"{path.name} names {named}: leave them to parking.py's docstring"
    assert "git_env()" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"), "333 R9"


def test_the_hold_lives_in_holding() -> None:
    """338 R1, R6, by its own name: every hold and wait name is `holding.py`'s, `factory.py`
    keeps none of them, and the hold's tests are one file, `tests/test_holding.py`, renamed from
    `tests/test_factory.py`, which is gone."""
    test_the_named_code_lives_in_its_module(FACTORY_PY, HOLDING_PY, HOLDING_NAMES)
    assert not (ROOT / "tests" / "test_factory.py").exists(), "tests/test_factory.py is back"
    assert (ROOT / "tests" / "test_holding.py").is_file(), "tests/test_holding.py is missing"


def test_holding_defines_no_constant() -> None:
    """338 R4: every constant, regex and path the hold reads stays in `factory.py`, where
    `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
    one top-level assignment is its binding."""
    assigned = [
        ast.unparse(node)
        for node in _tree(HOLDING_PY).body
        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    ]
    assert assigned == ["factory = None"], assigned


def test_the_hold_command_stays_a_factory_command() -> None:
    """338 R3: `hold`'s adapter, `depends_ids()` and the callers outside the seam stay in
    `factory.py`, none in `holding.py`, and `hold` stays in the registry with its help line and
    arguments, so the retrospective's `surface` still reads it."""
    left = HOLD_STAYS - _defined(_tree(FACTORY_PY))
    assert not left, f"factory.py no longer defines {sorted(left)}"
    taken = (HOLD_STAYS | {"gate_dependents"}) & _defined(_tree(HOLDING_PY))
    assert not taken, f"holding.py took {sorted(taken)}"
    factory = _load("factory_hold_command", FACTORY_PY)
    hold = factory.COMMANDS["hold"]
    assert hold.run is factory.cli_hold
    assert hold.about == (
        "hold a change until what it waits on lands: its depends_on:, and no agent until then"
    )
    assert [spec[1] for spec in hold.specs] == [
        ("id",),
        ("--on",),
        ("--approves",),
        ("--run",),
        ("--release",),
        ("--wait",),
    ]


def test_the_holding_docstring_holds_the_rules() -> None:
    """338 R8: the module's docstring is the hold's contract."""
    doc = " ".join((ast.get_docstring(_tree(HOLDING_PY)) or "").split())
    rules = ("runs/held.md", "depends_on:", "HOLDS", "APPROVES:", "RUN:", "SEEN:", "RELEASED:",
             "hold --release", "hold --wait", "same code", "waits_on()", "release_state()",
             "tests/test_modules.py", "live view")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc]
    assert not missing, f"holding.py's docstring lacks {missing}"


def test_the_docs_point_to_the_holding_module() -> None:
    """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
    its docstring: neither names a function it defines but `waits_on()` and `spend_hold()`."""
    functions = set(_functions(_tree(HOLDING_PY))) - {"waits_on", "spend_hold"}
    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
        text = path.read_text(encoding="utf-8")
        assert "holding.py" in text, f"{path.name} doesn't name holding.py"
        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
        assert not named, f"{path.name} names {named}: leave them to holding.py's docstring"


def test_the_machine_pool_lives_in_machine_pool() -> None:
    """491 R1, by its own name: every function of the machine's pool is `machine_pool.py`'s, and
    `factory.py` keeps none of them."""
    test_the_named_code_lives_in_its_module(FACTORY_PY, MACHINE_PY, MACHINE_NAMES)


def test_the_machine_pools_neighbours_stay_in_factory() -> None:
    """491 R2: the lock and write primitives, the busy locks, the wait's exceptions and the
    per-command slots serve more than the pool, so they stay in `factory.py`."""
    left = MACHINE_STAYS - _defined(_tree(FACTORY_PY))
    assert not left, f"factory.py no longer defines {sorted(left)}"
    taken = MACHINE_STAYS & _defined(_tree(MACHINE_PY))
    assert not taken, f"machine_pool.py took {sorted(taken)}"


def test_machine_pool_defines_no_constant() -> None:
    """491 R3: every constant the pool reads stays in `factory.py`, where
    `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
    one top-level assignment is its binding."""
    assigned = [
        ast.unparse(node)
        for node in _tree(MACHINE_PY).body
        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    ]
    assert assigned == ["factory = None"], assigned


def test_no_name_is_defined_in_factory_and_machine_pool() -> None:
    """491 R3: no top-level name is defined in both, so a test's stand-in can't reach one copy
    while the real callers use the other."""
    both = (_defined(_tree(FACTORY_PY)) & _defined(_tree(MACHINE_PY))) - {"factory"}
    assert not both, f"defined in both: {sorted(both)}"


def test_the_machine_pool_docstring_holds_the_rules() -> None:
    """491 R10: the module's docstring is the machine's contract: slots, weights, the queue's
    order, holds, readings and pressure."""
    doc = " ".join((ast.get_docstring(_tree(MACHINE_PY)) or "").split())
    rules = ("[machine] slots", "step_weight()", "fit_weight()", "MACHINE_HISTORY",
             "queue_order()", "take_plan()", "URGENT_AFTER", "HOLD_NAME", "MACHINE_READING",
             "memory_pressure()", "cpu_reading()", "outside_pressure()", "SDLC_CPUS",
             "factory_records.py", "tests/test_modules.py", "live view")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc]
    assert not missing, f"machine_pool.py's docstring lacks {missing}"


# 491 R11: the module's functions the docs already name, `_note_cause()` and `_take_hold()` as
# AGENTS.md's names for core's copies.
MACHINE_DOC_NAMES = {
    "machine_slots", "step_weight", "measured_cores", "queue_order", "take_plan",
    "outside_pressure", "_note_cause", "_take_hold",
}  # fmt: skip


def test_the_docs_point_to_the_machine_pool_module() -> None:
    """491 R11: the factory README and AGENTS.md name `machine_pool.py` and leave the machine's
    rules to its docstring: neither names a function it defines but the eight they named before."""
    functions = set(_functions(_tree(MACHINE_PY))) - MACHINE_DOC_NAMES
    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
        text = path.read_text(encoding="utf-8")
        assert "machine_pool.py" in text, f"{path.name} doesn't name machine_pool.py"
        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
        assert not named, f"{path.name} names {named}: leave them to machine_pool.py's docstring"


def test_run_state_defines_no_constant() -> None:
    """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, where
    `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
    one top-level assignment is its binding."""
    assigned = [
        ast.unparse(node)
        for node in _tree(RUN_STATE_PY).body
        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    ]
    assert assigned == ["factory = None"], assigned


@pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
def test_the_line_between_script_and_module_holds(
    script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
) -> None:
    """R3: a function moves when it is a named entry or only moved code calls it. One the script
    reaches in the module that isn't named should have stayed; one in the script that only the
    module calls should have moved."""
    script_tree, module_tree = _tree(script), _tree(module)
    module_functions = set(_functions(module_tree))
    stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
    assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    called_by_module = _reached(module_tree, binding)
    called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
    should_move = []
    for name, node in _functions(script_tree).items():
        if name not in called_by_module or name in called_beside:
            continue
        rest = [n for n in script_tree.body if n is not node]
        if not any(name in _named(n) for n in rest):
            should_move.append(name)
    assert not should_move, f"only {module.name} calls these; they should move: {should_move}"


@pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
def test_the_modules_are_loaded_by_path(
    script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
) -> None:
    """R4: the script loads the module by its path, never by an import or a `sys.path` edit,
    which `uv run --script` and the tests would each resolve differently."""
    source = script.read_text(encoding="utf-8")
    tree = ast.parse(source)
    imported = {
        alias.name.split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    } | {
        (node.module or "").split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
    }
    assert modvar not in imported, f"{script.name} imports {modvar}"
    path_reads = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute)
        and node.attr == "path"
        and isinstance(node.value, ast.Name)
        and node.value.id == "sys"
    ]
    assert not path_reads, f"{script.name} touches sys.path at {path_reads}"
    loads = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "spec_from_file_location"
        and any(
            isinstance(c, ast.Constant) and c.value == module.name
            for arg in node.args
            for c in ast.walk(arg)
        )
    ]
    assert len(loads) == 1, f"{script.name} loads {module.name} by path once"


def test_the_modules_are_bound_live() -> None:
    """R4: each module reads its script's names through a live view of the script's globals, so
    a test's stand-in on the script reaches the moved code."""
    sdlc = _load("sdlc_modules_test", SDLC_PY)
    assert sdlc.closing.sdlc.__dict__ is vars(sdlc)
    assert sdlc.updates.sdlc.__dict__ is vars(sdlc)
    assert sdlc.ci_reading.sdlc.__dict__ is vars(sdlc)
    assert sdlc.upstream.sdlc.__dict__ is vars(sdlc)
    factory = _load("factory_modules_test", FACTORY_PY)
    assert factory.landing.factory.__dict__ is vars(factory)
    assert factory.run_state.factory.__dict__ is vars(factory)
    assert factory.autopilot.factory.__dict__ is vars(factory)
    assert factory.evidence.factory.__dict__ is vars(factory)
    assert factory.parking.factory.__dict__ is vars(factory)
    assert factory.holding.factory.__dict__ is vars(factory)
    assert factory.machine_pool.factory.__dict__ is vars(factory)
    assert factory.train.factory.__dict__ is vars(factory)
    assert factory.patch_round.factory.__dict__ is vars(factory)


def _at_load(tree: ast.Module):
    """Every node a module evaluates while it loads: its top-level statements, and each
    function's decorators and default values, never a function's body."""
    stack = list(tree.body)
    while stack:
        node = stack.pop()
        yield node
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda):
            args = node.args
            stack.extend(args.defaults + [d for d in args.kw_defaults if d is not None])
            stack.extend(getattr(node, "decorator_list", []))
            continue
        stack.extend(ast.iter_child_nodes(node))


@pytest.mark.parametrize(
    "module, binding",
    [
        pytest.param(CLOSING_PY, "sdlc", id="closing"),
        pytest.param(UPDATES_PY, "sdlc", id="updates"),
        pytest.param(CI_READING_PY, "sdlc", id="ci_reading"),
        pytest.param(UPSTREAM_PY, "sdlc", id="upstream"),
        pytest.param(LANDING_PY, "factory", id="landing"),
        pytest.param(RUN_STATE_PY, "factory", id="run_state"),
        pytest.param(AUTOPILOT_PY, "factory", id="autopilot"),
        pytest.param(EVIDENCE_PY, "factory", id="evidence"),
        pytest.param(PARKING_PY, "factory", id="parking"),
        pytest.param(HOLDING_PY, "factory", id="holding"),
        pytest.param(MACHINE_PY, "factory", id="machine_pool"),
        pytest.param(TRAIN_PY, "factory", id="train"),
        pytest.param(PATCH_PY, "factory", id="patch_round"),
    ],
)
def test_the_modules_read_nothing_while_loading(module: Path, binding: str) -> None:
    """R5: the binding is unset while the module loads, and the module has no path of its own:
    no `__file__`, no script block, no `__main__`, and nothing evaluated at load reads the
    script's names."""
    source = module.read_text(encoding="utf-8")
    tree = ast.parse(source)
    assert "# /// script" not in source
    assert "__file__" not in _named(tree)
    assert "__name__" not in _named(tree)
    early = sorted(
        f"line {node.lineno}: {binding}.{node.attr}"
        for node in _at_load(tree)
        if isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id == binding
    )
    assert not early, f"{module.name} reads {binding} while loading: {early}"


def test_close_keys_are_config_keys() -> None:
    """452 R5: each close key `landing.py` compares is a key `sdlc.py` reads, under the same
    section, so a rename or a typo fails here rather than naming nothing. D2: `release.remote`,
    where close's push goes, is one, last."""
    sdlc = _load("sdlc_close_keys", SDLC_PY)
    factory = _load("factory_close_keys", FACTORY_PY)
    keys = factory.landing.CLOSE_KEYS
    assert len(keys) == 7 and len(set(keys)) == 7, keys
    assert keys[-1] == ("release", "remote"), keys
    missing = [f"{s}.{k}" for s, k in keys if k not in sdlc.CONFIG_KEYS.get(s, {})]
    assert not missing, missing


@pytest.mark.parametrize(
    "path",
    [
        FACTORY_PY,
        LANDING_PY,
        RUN_STATE_PY,
        AUTOPILOT_PY,
        EVIDENCE_PY,
        PARKING_PY,
        HOLDING_PY,
        TRAIN_PY,
        PATCH_PY,
    ],  # fmt: skip
    ids=lambda p: p.name,
)
def test_the_factory_never_loads_sdlc_py(path: Path) -> None:
    """R9, 171 R8: `factory.py`, `landing.py` and `run_state.py` never import `sdlc.py` nor load
    it by path; the factory runs `sdlc.py` as a process (`_sdlc()`), and copies what it parses."""
    tree = _tree(path)
    imported = {
        alias.name
        for node in ast.walk(tree)
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    } | {node.module or "" for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)}
    assert not [name for name in imported if "sdlc" in name], imported
    loads = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "spec_from_file_location"
        and any(
            isinstance(c, ast.Constant) and isinstance(c.value, str) and "sdlc" in c.value
            for arg in node.args
            for c in ast.walk(arg)
        )
    ]
    assert not loads, f"{path.name} loads sdlc.py at {loads}"


# 293 R9: the factory's scripts, and the functions in them that start a child of their own kind:
# a fixed tool, the plugin's own `sdlc.py`, or a loop's own `factory.py` child, which carries a
# marker on purpose. Every other child is git's, or is given `child_env()`.
FACTORY_SCRIPTS = [
    FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
    TRAIN_PY, PATCH_PY,
]  # fmt: skip
# `_kill_group` runs `taskkill` on Windows, a fixed tool, to end the landing probe's tree (365);
# `memory_figures` runs `vm_stat` and `sysctl`, as `memory_pressure` runs `sysctl` (464), and
# `process_list` runs `ps` (468).
OWN_ENV = {
    "memory_pressure", "memory_figures", "process_list", "_stop", "_sdlc", "run_step", "_run_one",
    "_run_group", "_kill_group",
}  # fmt: skip
# The host's commands and `claude`, each of which must take `child_env()`: the check, the build
# and `claude` with a step's share of `[machine] slots` (one argument), the setup and the UI
# commands with no share of the script's (none), as REFERENCE.md's *The machine's share*
# promises. An agent's own command under `command-run` (363) takes an agent's share too.
SHARED_CHILDREN = {"_run_check", "_claude", "cmd_command_run"}
UNSHARED_CHILDREN = {"_run_setup", "_serve", "shots"}
HOST_CHILDREN = SHARED_CHILDREN | UNSHARED_CHILDREN


def _children(path: Path):
    """Each `subprocess.run` or `subprocess.Popen` call in `path`, with the top-level function
    it is in."""
    for top in _tree(path).body:
        for node in ast.walk(top):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr in ("run", "Popen")
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "subprocess"
            ):
                yield getattr(top, "name", "<module>"), node


def _given_child_env(call: ast.Call) -> ast.Call | None:
    """The `child_env()` call `call` passes as `env=`, bare or as `factory.child_env()`, or as the
    first entry a dict unpacks, values over it (`{**child_env(jobs), **extra}`, 321); None when
    its `env=` is built otherwise, or it passes none."""
    for keyword in call.keywords:
        value = keyword.value
        if isinstance(value, ast.Dict) and value.keys and value.keys[0] is None:
            value = value.values[0]
        if keyword.arg == "env" and isinstance(value, ast.Call):
            func = value.func
            if isinstance(func, ast.Name) and func.id == "child_env":
                return value
            if (
                isinstance(func, ast.Attribute)
                and func.attr == "child_env"
                and isinstance(func.value, ast.Name)
                and func.value.id == "factory"
            ):
                return value
    return None


def _git_call(call: ast.Call) -> bool:
    """Whether `call`'s argv is a list literal starting `"git"`."""
    first = call.args[0] if call.args else None
    return (
        isinstance(first, ast.List)
        and bool(first.elts)
        and isinstance(first.elts[0], ast.Constant)
        and first.elts[0].value == "git"
    )


def test_every_host_command_gets_child_env() -> None:
    """293 R9, R10: every child the factory starts is git's, one of `OWN_ENV`'s, or given
    `child_env()`; and each host command and `claude` takes `child_env()`, so a fifth host
    command added without it fails here. The check, the build and `claude` pass it the share, one
    argument; the setup and the UI commands pass none, so they are never given an
    `SDLC_CPUS` of the script's."""
    wrong, given, shares = [], set(), {}
    for path in FACTORY_SCRIPTS:
        for function, call in _children(path):
            env = _given_child_env(call)
            if env is not None:
                given.add(function)
                shares.setdefault(function, []).append(len(env.args) + len(env.keywords))
            elif not _git_call(call) and function not in OWN_ENV:
                wrong.append(f"{path.name}:{call.lineno} in {function}")
    assert not wrong, f"these start a child without child_env(): {wrong}"
    assert given >= HOST_CHILDREN, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
    shared = sorted(f for f in SHARED_CHILDREN if set(shares[f]) != {1})
    unshared = sorted(f for f in UNSHARED_CHILDREN if set(shares[f]) != {0})
    assert not shared, f"child_env() is given no jobs in {shared}: they take the share"
    assert not unshared, f"child_env() is given jobs in {unshared}: they take no SDLC_CPUS"


# 332 R4: the core's host commands today, each a `_sh(...)` child, by the function it is in.
CORE_HOST_CHILDREN = {
    "cmd_lookup", "cmd_accept", "cmd_gate", "_host_scope", "_run_host_cases", "cmd_release",
    "cmd_publish", "_evidence", "_step_cleanup", "archive",
}  # fmt: skip
# R5: the script's re-runs of itself, each building its child's environment from `host_env()`.
CORE_RERUNS = {"_handoff", "_run_own"}


def _given_host_env(call: ast.Call) -> bool:
    """Whether `call` passes as `env=` a `host_env()` call, bare or as `sdlc.host_env()`, or as
    the first entry a dict unpacks, its own values over it."""
    for keyword in call.keywords:
        value = keyword.value
        if isinstance(value, ast.Dict) and value.keys and value.keys[0] is None:
            value = value.values[0]
        if keyword.arg == "env" and isinstance(value, ast.Call):
            func = value.func
            if isinstance(func, ast.Name) and func.id == "host_env":
                return True
            if isinstance(func, ast.Attribute) and func.attr == "host_env":
                return isinstance(func.value, ast.Name) and func.value.id == "sdlc"
    return False


def _shell_child(call: ast.Call) -> bool:
    """Whether `call`'s argv is `_sh(...)` or `sdlc._sh(...)`: a host's command."""
    first = call.args[0] if call.args else None
    if not isinstance(first, ast.Call):
        return False
    func = first.func
    return (isinstance(func, ast.Name) and func.id == "_sh") or (
        isinstance(func, ast.Attribute) and func.attr == "_sh"
    )


def _methods_too(path: Path):
    """`_children()`, naming a method by its own name rather than its class's."""
    for top in _tree(path).body:
        tops = top.body if isinstance(top, ast.ClassDef) else [top]
        for fn in tops:
            for node in ast.walk(fn):
                if (
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and node.func.attr in ("run", "Popen")
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id == "subprocess"
                ):
                    yield getattr(fn, "name", "<module>"), node


def test_every_core_host_command_gets_host_env() -> None:
    """332 R4, R5: every child of `scripts/` whose argv is `_sh(...)` is given `host_env()`, and
    so are the script's re-runs of itself, `_handoff()` and `_run_own()`; fewer host commands
    than `CORE_HOST_CHILDREN` names means the check lost sight of one."""
    paths = [
        *sorted((ROOT / "scripts").glob("*.py")),
        *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
    ]
    wrong, found, reruns = [], set(), set()
    for path in paths:
        for function, call in _methods_too(path):
            if _shell_child(call):
                found.add(function)
                if not _given_host_env(call):
                    wrong.append(f"{path.name}:{call.lineno} in {function}")
            elif function in CORE_RERUNS:
                reruns.add(function)
                if not _given_host_env(call):
                    wrong.append(f"{path.name}:{call.lineno} in {function}")
    assert not wrong, f"these start a host command without host_env(): {wrong}"
    assert found >= CORE_HOST_CHILDREN, f"no host command in {sorted(CORE_HOST_CHILDREN - found)}"
    assert reruns == CORE_RERUNS, reruns


# 333 R3: every git child either script starts, counted when the change was built; fewer found
# means the check lost sight of some.
GIT_CHILDREN_FLOOR = 31
# The one git call left with the environment it inherits: a tracker never imports `sdlc.py`, and
# `remote -v` reads config alone, firing no hook (333's spec, Design).
GIT_EXEMPT = {("github.py", "remote")}
GIT_ENV_OWNERS = {"sdlc", "factory"}


def _git_argv(node: ast.AST) -> bool:
    """Whether `node` is a list literal starting `"git"`."""
    return (
        isinstance(node, ast.List)
        and bool(node.elts)
        and isinstance(node.elts[0], ast.Constant)
        and node.elts[0].value == "git"
    )


def _given_git_env(call: ast.Call) -> bool:
    """Whether `call` passes as `env=` a `git_env(...)` call, bare or as `sdlc.git_env(...)` or
    `factory.git_env(...)`."""
    for keyword in call.keywords:
        value = keyword.value
        if keyword.arg == "env" and isinstance(value, ast.Call):
            func = value.func
            if isinstance(func, ast.Name) and func.id == "git_env":
                return True
            if isinstance(func, ast.Attribute) and func.attr == "git_env":
                return isinstance(func.value, ast.Name) and func.value.id in GIT_ENV_OWNERS
    return False


def test_every_git_call_gets_git_env() -> None:
    """333 R3, R4, R8: every `subprocess` child of `scripts/` and the factory's scripts whose argv
    is a list literal starting `"git"` is given `git_env()` (or `sdlc.`/`factory.git_env()`),
    whose overrides carry what the call sets, never a spread of `os.environ`; no such list is
    anything but a child's argv, so an argv built elsewhere is caught; `--no-verify` appears only
    in `cmd_resolve()`'s two aside commits. `GIT_EXEMPT` is the one call left as it was."""
    paths = [
        *sorted((ROOT / "scripts").glob("*.py")),
        *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
        *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
    ]
    wrong, environ, stray, exempt, found, skips = [], [], [], set(), 0, []
    for path in paths:
        argvs = set()
        for function, call in _methods_too(path):
            first = call.args[0] if call.args else None
            if first is None or not _git_argv(first):
                continue
            argvs.add((first.lineno, first.col_offset))
            where = f"{path.name}:{call.lineno} in {function}"
            verb = next(
                (e.value for e in first.elts[1:]
                 if isinstance(e, ast.Constant) and not str(e.value).startswith("-")),
                None,
            )  # fmt: skip
            if (path.name, verb) in GIT_EXEMPT:
                exempt.add((path.name, verb))
                continue
            found += 1
            if not _given_git_env(call):
                wrong.append(where)
            env = next((k.value for k in call.keywords if k.arg == "env"), None)
            if env is not None and "os.environ" in ast.unparse(env):
                environ.append(where)
        tree = _tree(path)
        for top in tree.body:
            for fn in top.body if isinstance(top, ast.ClassDef) else [top]:
                for node in ast.walk(fn):
                    if _git_argv(node) and (node.lineno, node.col_offset) not in argvs:
                        stray.append(f"{path.name}:{node.lineno}")
                    if isinstance(node, ast.Constant) and node.value == "--no-verify":
                        skips.append((path.name, getattr(fn, "name", "<module>")))
    assert not wrong, f"these start git without git_env(): {wrong}"
    assert not environ, f"these give git os.environ: {environ}"
    assert not stray, f"a git argv not run where it is written: {stray}"
    assert exempt == GIT_EXEMPT, exempt
    assert found >= GIT_CHILDREN_FLOOR, f"only {found} git children found"
    assert skips == [("sdlc.py", "cmd_resolve")] * 2, skips


# 333 R4: what each git call sets over `git_env()`, by the function that sets it: every dict
# literal holding a `GIT_*` key, as written, so a value dropped, changed or spread over
# `os.environ` again changes the text; and every `git_env(...)` given anything, so an override
# lost on its way to git does too.
GIT_OVERRIDES = {
    ("sdlc.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    ("sdlc.py", "_base_tree"): [
        "{'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
    ],
    ("sdlc.py", "_fetch_notes"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    ("closing.py", "_push"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    ("updates.py", "latest_release"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    # 439: the person's `hosts --fetch`, one host's base branch into its tracking ref.
    ("retro.py", "fetch_host"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    ("landing.py", "_land_close_step"): ["{'GIT_EDITOR': 'true'}"],
    ("train.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    # 365: the landing probe's copy of `sdlc.py`'s, pinned in `tests/test_windows.py`.
    ("landing.py", "_base_tree"): [
        "{'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
    ],
    # 405: the base's ignore files, judged in a temporary working tree by the repo's own git dir.
    ("landing.py", "_base_ignored"): ["{'GIT_DIR': gitdir, 'GIT_WORK_TREE': str(where)}"],
    # 456 R10: a patch round's opening tree, written through a temporary copy of the index.
    ("factory.py", "worktree_tree"): ["{'GIT_INDEX_FILE': str(temp)}"],
}
GIT_ENV_GIVEN = {
    ("sdlc.py", "_git_env"): ["git_env(env)"],
    ("sdlc.py", "_go_on"): ["git_env(over)"],
    ("sdlc.py", "_fetch_notes"): ["git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    ("closing.py", "_push"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    ("updates.py", "latest_release"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    ("retro.py", "fetch_host"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    ("landing.py", "_git_run"): ["factory.git_env(env)"] * 2,
    ("landing.py", "_git_env"): ["factory.git_env(env)"],
    ("factory.py", "worktree_tree"): ["git_env({'GIT_INDEX_FILE': str(temp)})"],
}
# The wrappers that take a caller's overrides and hand them to `git_env()`.
GIT_FORWARDERS = {"_git_env", "_go_on", "_git_run", "_rebase_settling"}


def test_each_git_call_keeps_its_overrides() -> None:
    """333 R4: `GIT_EDITOR` for resolve's and the landing's rebases, `GIT_TERMINAL_PROMPT` for
    the push, the notes fetch and the update check, `GIT_INDEX_FILE` and `GIT_LFS_SKIP_SMUDGE`
    for `_base_tree()`: each is set where `GIT_OVERRIDES` says, as it says, and reaches
    `git_env()` as `GIT_ENV_GIVEN` says; and no function that hands overrides to a wrapper in
    `GIT_FORWARDERS` reads `os.environ`, so none lays the plugin's `PATH` back over them."""
    paths = [
        *sorted((ROOT / "scripts").glob("*.py")),
        *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
        *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
    ]
    overrides, given, environ = {}, {}, []
    for path in paths:
        for top in _tree(path).body:
            for fn in top.body if isinstance(top, ast.ClassDef) else [top]:
                if not isinstance(fn, ast.FunctionDef):
                    continue
                key, forwards = (path.name, fn.name), False
                for node in ast.walk(fn):
                    if isinstance(node, ast.Dict) and any(
                        isinstance(k, ast.Constant) and str(k.value).startswith("GIT_")
                        for k in node.keys
                    ):
                        overrides.setdefault(key, []).append(ast.unparse(node))
                    if not isinstance(node, ast.Call):
                        continue
                    func = node.func
                    name = getattr(func, "id", None) or getattr(func, "attr", None)
                    if name == "git_env" and (node.args or node.keywords):
                        given.setdefault(key, []).append(ast.unparse(node))
                    if name in GIT_FORWARDERS and fn.name not in GIT_FORWARDERS:
                        forwards = True
                if forwards and "os.environ" in ast.unparse(fn):
                    environ.append(f"{path.name} in {fn.name}")
    assert overrides == GIT_OVERRIDES, overrides
    assert given == GIT_ENV_GIVEN, given
    assert not environ, f"these read os.environ beside a git call's overrides: {environ}"


# 334: where each override is passed. A row is `(callee, the expression passed as its env)`:
# `env=` on `subprocess.run` (when it calls `git_env()` with a value) or `_git_run`, the argument
# `git_env()` gets, and the overrides argument of a wrapper in `GIT_PASSED_AT`.
GIT_PASSED = {
    ("sdlc.py", "_git_env"): [("git_env", "env"), ("run", "git_env(env)")],
    ("sdlc.py", "_base_tree"): [("_git_env", "env")] * 2,
    ("sdlc.py", "_go_on"): [("git_env", "over"), ("run", "git_env(over)")],
    ("sdlc.py", "cmd_resolve"): [("_go_on", "env")] * 2,
    ("sdlc.py", "_fetch_notes"): [
        ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
        ("run", "git_env({'GIT_TERMINAL_PROMPT': '0'})"),
    ],
    ("closing.py", "_push"): [
        ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
        ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
    ],
    ("updates.py", "latest_release"): [
        ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
        ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
    ],
    ("retro.py", "fetch_host"): [
        ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
        ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
    ],
    ("landing.py", "_git_run"): [("git_env", "env")] * 2 + [("run", "factory.git_env(env)")] * 2,
    ("train.py", "_rebase_settling"): [("_git_run", "env")] * 2,
    ("landing.py", "_land_close_step"): [("_git_run", "{'GIT_EDITOR': 'true'}")],
    ("train.py", "cmd_resolve"): [("_git_run", "env")] + [("_rebase_settling", "env")] * 2,
    ("landing.py", "_git_env"): [("git_env", "env"), ("run", "factory.git_env(env)")],
    ("landing.py", "_base_tree"): [("_git_env", "env")] * 2,
    ("landing.py", "_base_ignored"): [
        ("_git_run", "{'GIT_DIR': gitdir, 'GIT_WORK_TREE': str(where)}")
    ],
    ("factory.py", "worktree_tree"): [
        ("git_env", "{'GIT_INDEX_FILE': str(temp)}"),
        ("run", "git_env({'GIT_INDEX_FILE': str(temp)})"),
    ],
}
# Each wrapper's overrides argument, by position (a keyword `env=` is read for any callee).
GIT_PASSED_AT = {"_git_env": 1, "_go_on": 1, "_rebase_settling": 3}


def _passed(fn: ast.FunctionDef) -> list[tuple[str, ast.expr]]:
    """`GIT_PASSED`'s rows in `fn`, nested functions included, each with its expression."""
    rows = []
    for node in ast.walk(fn):
        if not isinstance(node, ast.Call):
            continue
        name = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
        env = next((k.value for k in node.keywords if k.arg == "env"), None)
        if name in GIT_PASSED_AT and len(node.args) > GIT_PASSED_AT[name]:
            env = node.args[GIT_PASSED_AT[name]]
        if name == "git_env" and node.args:
            env = node.args[0]
        if name == "run":
            # Only a git call with overrides: `git_env(<something>)`, never a bare `git_env()`.
            called = getattr(env, "func", None)
            if (getattr(called, "id", None) or getattr(called, "attr", None)) != "git_env":
                continue
            if not (env.args or env.keywords):
                continue
        elif name not in {*GIT_PASSED_AT, "_git_run", "git_env"}:
            continue
        if env is not None:
            rows.append((name, env))
    return rows


def test_each_override_is_passed_where_it_is_set() -> None:
    """334: each value `GIT_OVERRIDES` sets reaches the git call, not only `git_env()`: every
    call that passes overrides passes what `GIT_PASSED` says, so a call that passes nothing, `{}`
    or another dict fails here. A name passed is either the function's parameter (a wrapper in
    `GIT_FORWARDERS`), or a local bound once, to the dict `GIT_OVERRIDES` pins, and read only
    where it is passed, so nothing empties or edits it between."""
    paths = [
        *sorted((ROOT / "scripts").glob("*.py")),
        *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
        *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
    ]
    passed, loose = {}, []
    for path in paths:
        for fn in _tree(path).body:
            if not isinstance(fn, ast.FunctionDef):
                continue
            key, rows = (path.name, fn.name), _passed(fn)
            if not rows:
                continue
            passed[key] = sorted((name, ast.unparse(env)) for name, env in rows)
            names = {env.id for _, env in rows if isinstance(env, ast.Name)}
            params = {a.arg for a in [*fn.args.args, *fn.args.kwonlyargs]}
            for var in names:
                uses = [n for n in ast.walk(fn) if isinstance(n, ast.Name) and n.id == var]
                stores = [n for n in uses if not isinstance(n.ctx, ast.Load)]
                given = sum(1 for _, env in rows if isinstance(env, ast.Name) and env.id == var)
                bound = [
                    ast.unparse(n.value)
                    for n in ast.walk(fn)
                    if isinstance(n, ast.Assign)
                    and [ast.unparse(t) for t in n.targets] == [var]
                    and isinstance(n.value, ast.Dict)
                ]
                if var in params:
                    ok = fn.name in GIT_FORWARDERS | {"_git_env"} and not stores
                else:
                    ok = len(stores) == 1 and bound and bound[0] in GIT_OVERRIDES.get(key, [])
                if not ok or len(uses) - len(stores) != given:
                    loose.append(f"{path.name} {fn.name}: {var}")
    assert passed == {k: sorted(v) for k, v in GIT_PASSED.items()}, passed
    assert not loose, f"these pass an override that isn't bound once and only passed: {loose}"


def test_one_env_builder() -> None:
    """293 R8: `child_env()` is the one builder of a host command's or agent's environment:
    `factory.py` defines it, and neither it nor a bound module defines `share_env` or
    `agent_env`."""
    assert "child_env" in _defined(_tree(FACTORY_PY))
    for path in FACTORY_SCRIPTS:
        old = {"share_env", "agent_env"} & _defined(_tree(path))
        assert not old, f"{path.name} still defines {sorted(old)}"


# 163: the factory's records, read in core through one pure module.
RECORDS_PY = ROOT / "scripts" / "factory_records.py"
BOARD_PY = ROOT / "scripts" / "board.py"
RETRO_PY = ROOT / "scripts" / "retro.py"

# R3: every copy of the factory's record parsing, in the module.
RECORD_NAMES = {
    # regexes
    "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
    "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
    "ROUND_RE", "UPGRADED_FILE_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "STUCK_RE",
    "UNTESTABLE_RE", "MOVES_RE", "TRAIN_RE", "WAITS_RE", "GATE_FAIL_RE", "ATTEMPT_VERDICT_RE",
    "BUILD_RE", "SECONDS_RE", "WAITED_RE", "DEPTH_RE", "TRAIN_GATE_RE", "SCOPE_RE",
    # constants and paths
    "REASON_KINDS", "DECIDED", "SETTLED", "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS",
    "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",
    "REVIEWERS", "OPEN_BOX", "NO_DECISION", "GARBLED_LEDGER", "HAND_GATE", "CLONE_MARK",
    "HOME_MARK", "TMP_MARK", "USER_MARK", "TERM_MARK", "DEFUSE", "TERMS_FILE", "DECISION_FILE",
    "LEDGER_FILE", "BUILDER_SESSIONS", "SESSIONS", "ARCHIVE_RE", "MENDED", "KEPT_ANSWER",
    "CONFIRMED", "SUPERSEDED", "LOOK_SEEN", "PURPOSES", "WASTE", "EJECTIONS", "PARTS",
    "LAND_TRAIN", "LAND_ACCEPT", "SPEC_SESSIONS", "SPEC_DRAFT",
    # 245: autopilot's run, as the board's band reads it.
    "AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", "AUTOPILOT_FILES", "review_debt", "change_risk",
    "autopilot_state",
    # readers
    "opening", "no_verdict", "read_stop", "read_land_stop", "landing", "first_build",
    "upgraded_build", "newest_round", "reasons", "reading", "read_step", "read_land_step",
    "read_land_times", "cost", "card_reading", "reviewed", "builder_started", "run_counts",
    "session_roles", "session_models", "gate_kind", "gate_seconds", "gate_attempts", "_login",
    "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
    "read_gate_attempts", "resolved_files", "pipeline_counts", "specifying",
    # 344: rework spend shared by what sent the build back.
    "rework_causes", "REWORK_CAUSES", "ROUND_PURPOSE", "REWORK_MISSING",
    # 180: the overrides retro reads, and core's reader of a fix asked at landing.
    "ejections", "land_asks", "LAND_ASK_RE",
    # 222: a change parked on a host resource.
    "PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE", "ATTEMPTS_RE",
    "NOTE_RE", "read_park", "park", "CONTROL_RE",
    # 435: what the supervisor owes a change, and whether anything runs on it.
    "OWED", "OWED_RE", "OWED_BY_RE", "OWED_AT_RE", "BUSY_NAME", "BUSY_GLOB", "STALL_MINUTES",
    "read_owed", "owed",
    # 229: the park's deadline cut as `verdicts` cuts it.
    "capped_park",
    # 233: a mend under way, on the step record.
    "ROLE_RE", "mending",
    # 240: what a run left about its spec.
    "REVISION_RE", "RESTART_RE", "reconsider_section", "spec_counts",
    # 246: a reason line in backticks.
    "WRAPPED_RE", "unwrapped",
    # 254: ship's reader of a run's open ledger lines, with each default's alternatives.
    "OPTION_RE", "WHY_RE", "sub_lines", "open_ledger", "confirmed_defaults",
    # 262: a Reconsider section, filed as a look.
    "RECONSIDER_LOOK", "reconsider_look",
    # 465: a look's risk and answers, the approver's notes shown at landing, the reconsider line.
    "RISK_RE", "RISK_WORDS", "SHOWN_RE", "LOOK_ACCEPTED", "LOOK_FILE_RE", "LOOK_FIX_RE",
    "RECONSIDER_KEEP", "look_risk", "question_lines", "shown_items", "approver_line",
    "LOOK_ASKED", "look_mark",
    # 287: a seed's private folder, for the board's seed cards.
    "SEEDS", "SEED_ENTRY", "SEED_OPENED", "ENTRY_RE", "DRAFT_TITLE_RE", "ENTRY_TITLE_RE",
    "seed_entries", "seed_draft", "seed_drafts",
    # 290: each mend's cause, for the retrospective.
    "MEND_CAUSES", "MEND_CAUSE_NAMES",
    # 490: each citation a mend refused as never ran, and its shapes, for the retrospective.
    "NEVER_RAN", "NEVER_RAN_SHAPES",
    # 291: a change held until what it waits on lands.
    "HELD", "HELD_RE", "held",
    # 307: autopilot's log of its calls in a change, for the overturned figure.
    "AUTOPILOT_NOTES", "AUTOPILOT_NOTE_RE",
    # 303: what an approving hold approves, until it is released.
    "APPROVES_RE", "RELEASED_RE", "held_approves",
    # 308: what a ready change waited on, for close's split of `ready_wait`.
    "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
    # 316: the lines of an accept attempt a loop ran unasked, which no stop counts.
    "TRAIN_BY", "AUTOPILOT_BY",
    # 343: what a factory change's idle time waited on, for close's split of `idle`.
    "ANSWER_TASKS", "idle_waits",
    # 421: the replies whose sessions couldn't run, shown as unrun on the board.
    "UNRUN", "UNRUN_FORGED", "UNRUN_CHANGED", "read_unrun", "ever_vouched_in",
    # 434: the person's instructions about the queue, for status and the board.
    "SUPERVISOR_LEDGER", "INSTRUCTION_UNTIL_RE", "INSTRUCTION_LINE_KEYS", "INSTRUCTION_ID_RE",
    "read_instructions", "instruction_state", "_names_closed",
    # 485: a line's rank and `set` rows, and the order ranked lines come in.
    "_rank_ok", "_instruction_order",
    # 442: why a question was asked, filed under its ledger line.
    "QUESTION_REASONS", "QUESTION_REASON_RE",
}  # fmt: skip

# R3: the names the copies had before, in `sdlc.py`, `closing.py` and `board.py`.
OLD_NAMES = {
    *(f"FACTORY_{n}" for n in (
        "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
        "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
        "ROUND_RE", "UPGRADED_FILE_RE", "GATE_FAIL_RE", "REASON_KINDS", "DECIDED", "SETTLED",
        "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS", "LAND_STEPS", "AGENT_TIMEOUT",
        "RECONSIDER",
    )),
    "_factory_opening", "factory_stop", "factory_land_stop", "factory_landing",
    "factory_first_build", "factory_upgraded_build", "factory_newest_round", "factory_reasons",
    "factory_reading", "_gate_attempts", "_hand_placeholders", "_hand_login", "_hand_terms",
    "HAND_DEFUSE", "HAND_TERMS_FILE", "REVIEWER_ROLES", "_factory", "_reviewed", "_timed_rows",
    "_land_sinces",
}  # fmt: skip

# R4: core's own rules over the records, and the copies of what isn't a run's record.
CONSUMER_NAMES = {
    "needs_of", "column", "seen_stage", "answered", "decide_step", "touched_paths", "BY_STAGE",
    "FACTORY_STOP_NEEDS", "hand_gate", "hand_build", "cmd_gate", "GATE_TIMEOUT", "GATE_TAIL",
    "SLOT_NAME", "_try_lock", "_machine_at", "FACTORY_CONFIG", "_ui_at", "_current_shots",
    "UI_DEFAULTS", "_park_deadline_at", "mend_running", "waiting_on", "held_step",
}  # fmt: skip

# A name a script defines for something of its own that a record's copy shares: `sdlc.py`'s
# `MOVES_RE` reads the direction doc's `**Moves O<n>:**`, never a landing's `MOVES:` line.
UNRELATED = {("sdlc.py", "MOVES_RE")}
# `sdlc.py`'s `ENTRY_RE` reads a register heading's parts; the module's is the factory's, splitting
# a seed folder's `entry.md`.
UNRELATED |= {("sdlc.py", "ENTRY_RE")}

# R5: the factory's records by name. Kept here, so the module can't loosen it.
RECORD_FILES = (
    "decision.md", "decisions.md", "stopped.md", "step.md", "verified.md", "costs.jsonl",
    "land-times.jsonl", "gate.md", "round-", ".sessions", "ejections.jsonl", "land-train.md",
    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
    "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains", "sdlc-factory-supervisor",
    "owed.md", "sdlc-factory-busy",
)  # fmt: skip


def _loads_of(tree: ast.AST, name: str) -> list[int]:
    """The lines of every `spec_from_file_location` call naming `name` in a constant."""
    return [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "spec_from_file_location"
        and any(
            isinstance(c, ast.Constant) and isinstance(c.value, str) and name in c.value
            for arg in node.args
            for c in ast.walk(arg)
        )
    ]


def _docstrings(tree: ast.AST) -> set[int]:
    """The ids of every docstring's node: a module's, a class's or a function's first string."""
    found = set()
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if not isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
            continue
        first = body[0] if body else None
        if (
            isinstance(first, ast.Expr)
            and isinstance(first.value, ast.Constant)
            and isinstance(first.value.value, str)
        ):
            found.add(id(first.value))
    return found


def _strings(tree: ast.AST) -> list[ast.Constant]:
    """Every string constant but a docstring, f-string pieces included."""
    docs = _docstrings(tree)
    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docs
    ]


def _names_a_record(source: str) -> list[str]:
    """R5's checker: each string literal in `source` that names a factory record and holds no
    whitespace (prose does), as `line N: 'text'`."""
    return [
        f"line {node.lineno}: {node.value!r}"
        for node in _strings(ast.parse(source))
        if not any(ch.isspace() for ch in node.value)
        and any(name in node.value for name in RECORD_FILES)
    ]


def test_factory_records_is_pure_and_loaded_once() -> None:
    """163 R1: `sdlc.py` loads the module by path, once, and binds nothing into it; the module
    runs no process, names no `sdlc`, loads nothing, and only defines names while it loads."""
    assert RECORDS_PY.exists(), "scripts/factory_records.py is missing"
    scripts = [
        *sorted((ROOT / "scripts").glob("*.py")),
        *(ROOT / "scripts" / "trackers").glob("*.py"),
    ]
    sites = {p.name: _loads_of(_tree(p), "factory_records.py") for p in scripts}
    sites = {k: v for k, v in sites.items() if v}
    assert list(sites) == ["sdlc.py"] and len(sites["sdlc.py"]) == 1, sites
    tree = _tree(RECORDS_PY)
    names = (
        _named(tree)
        | _reached(tree, "importlib")
        | {
            alias.name.split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.Import | ast.ImportFrom)
            for alias in node.names
        }
        | {(n.module or "") for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    )
    assert "subprocess" not in names, "the module runs no process"
    assert "sdlc" not in names, "the module names no sdlc"
    assert "importlib" not in names and not _loads_of(tree, ""), "the module loads nothing"
    loads = [n.value for n in _strings(tree) if "sdlc.py" in n.value or "factory.py" in n.value]
    assert not loads, f"the module names a script outside its docstrings: {loads}"
    kinds = (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.ClassDef, ast.Assign, ast.AnnAssign)
    docs = _docstrings(tree)
    acts = [
        node.lineno
        for node in tree.body
        if not isinstance(node, kinds)
        and not (isinstance(node, ast.Expr) and id(node.value) in docs)
    ]
    assert not acts, f"the module does more than define names at load: lines {acts}"
    sdlc = _load("sdlc_records_test", SDLC_PY)
    assert not hasattr(sdlc.factory_records, "sdlc"), "sdlc binds nothing into the module"
    assert Path(sdlc.factory_records.__file__).name == "factory_records.py"


def test_the_board_and_close_read_records_through_sdlc() -> None:
    """163 R2: the board and close reach the module as `sdlc.factory_records`, never loading or
    naming it on their own, so they and `status` read through one module object; retro too (169
    R10)."""
    for path in (BOARD_PY, CLOSING_PY, RETRO_PY):
        tree = _tree(path)
        assert not _loads_of(tree, "factory_records"), f"{path.name} loads the module"
        assert "factory_records" not in _named(tree), f"{path.name} names it bare"
        assert "factory_records" in _reached(tree, "sdlc"), f"{path.name} reads no record"
    sdlc = _load("sdlc_records_bound_test", SDLC_PY)
    assert sdlc.factory_records is sdlc._load_board().sdlc.factory_records
    assert sdlc.factory_records is sdlc.closing.sdlc.factory_records
    assert sdlc.factory_records is sdlc.retro.sdlc.factory_records


def test_the_record_readers_live_in_factory_records() -> None:
    """163 R3, R4: every copy is defined in the module and nowhere else, under no old name, and
    core's own rules over the records stay in `sdlc.py`."""
    defined = _defined(_tree(RECORDS_PY))
    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    for path in (SDLC_PY, CLOSING_PY, BOARD_PY, RETRO_PY):
        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
        left -= {name for script, name in UNRELATED if script == path.name}
        assert not left, f"{path.name} still defines {sorted(left)}"
    script = _defined(_tree(SDLC_PY))
    assert not CONSUMER_NAMES - script, f"sdlc.py lacks {sorted(CONSUMER_NAMES - script)}"
    moved = CONSUMER_NAMES & defined
    assert not moved, f"the module took core's own rules: {sorted(moved)}"


def test_no_factory_record_is_named_outside_its_reader() -> None:
    """163 R5: no string in the core's scripts but the module's names a factory record, outside a
    docstring or a line of prose; the checker is shown to catch one first."""
    assert _names_a_record('text = (folder / "decision.md").read_text()\n')
    assert _names_a_record('p = f"{branch}:{folder}/runs/costs.jsonl"\n')
    assert not _names_a_record('def f():\n    """Reads `decision.md`."""\n')
    assert not _names_a_record('help = "into build/gate.md; never pre-approved"\n')
    scripts = [*(ROOT / "scripts").glob("*.py"), *(ROOT / "scripts" / "trackers").glob("*.py")]
    found = {
        p.name: hits
        for p in sorted(scripts)
        if p != RECORDS_PY and (hits := _names_a_record(p.read_text(encoding="utf-8")))
    }
    assert not found, f"a factory record named outside factory_records.py: {found}"


# 287 R7: a seed folder's names, which only the module spells: a string naming the folder or its
# `entry.md`, and a path joined with any of the three. A bare `"seeds"` or `"opened"` is a word
# core uses for its own (a dict key), so only a path join with one counts.
SEED_NAMES = ("seeds/", "entry.md")
SEED_PARTS = ("seeds", "entry.md", "opened")


def _names_a_seed_file(source: str) -> list[str]:
    """R7's checker: each string literal in `source`, outside a docstring and holding no
    whitespace, that names SEED_NAMES, and each path joined with one of SEED_PARTS."""
    tree = ast.parse(source)
    hits = [
        f"line {node.lineno}: {node.value!r}"
        for node in _strings(tree)
        if not any(ch.isspace() for ch in node.value)
        and any(name in node.value for name in SEED_NAMES)
    ]
    hits += [
        f"line {node.lineno}: / {node.right.value!r}"
        for node in ast.walk(tree)
        if isinstance(node, ast.BinOp)
        and isinstance(node.op, ast.Div)
        and isinstance(node.right, ast.Constant)
        and node.right.value in SEED_PARTS
    ]
    return hits


def test_no_seed_folder_is_named_outside_its_reader() -> None:
    """287 R7: no core script but the module spells a seed folder's names; the checker is shown
    to catch each first."""
    assert _names_a_seed_file('p = home / ".sdlc" / "reports" / "seeds"\n')
    assert _names_a_seed_file('p = f"{home}/.sdlc/reports/seeds/{lead}"\n')
    assert _names_a_seed_file('p = folder / "entry.md"\n')
    assert _names_a_seed_file('done = (folder / "opened").exists()\n')
    assert not _names_a_seed_file('n = state["counts"]["opened"] + by["seeds"]\n')
    assert not _names_a_seed_file('def f():\n    """Reads `entry.md`."""\n')
    scripts = [*(ROOT / "scripts").glob("*.py"), *(ROOT / "scripts" / "trackers").glob("*.py")]
    found = {
        p.name: hits
        for p in sorted(scripts)
        if p != RECORDS_PY and (hits := _names_a_seed_file(p.read_text(encoding="utf-8")))
    }
    assert not found, f"a seed folder's name outside factory_records.py: {found}"


# Seed folders as `factory.py seed` and the supervisor leave them: a group of two with a Tier 2
# draft, a Tier 1 draft, one with no draft yet, and a draft with no `# NNN — ` heading.
SEED_SAMPLES = {
    "2026-11-06-1": (
        "## [2026-11-06-1] [idea] Draft folders\n\nWhy.\n\n## [2026-11-07-2] [bug] Lost\n\n"
        "Severity: high\n",
        "---\nid: NNN\nslug: draft-folders\ntier: 2\n---\n\n# NNN — Folders for drafts\n",
    ),
    "2026-11-08-1": (
        "## [2026-11-08-1] [nit] A small thing\n\nTheme: drafts\n",
        "---\ntier:   1  \nslug: small-thing\n---\n\n# NNN — A small thing, fixed\n",
    ),
    "2026-11-09-1": ("## [2026-11-09-1] [idea] Undrafted\n\nWhy.\n", None),
    "2026-11-10-1": (
        "## [2026-11-10-1] [idea] Headless\n",
        "---\ntier: 2\nslug: headless\n---\n\n# Not the template's heading\n",
    ),
}


def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    """287 R7: the module's seed reader and `factory.py`'s `seed_ids()` and `_seed_draft()` agree
    on a folder's ids, tier and, where the draft has its heading, title; and both split
    `entry.md` alike (`seed_entries()`)."""
    records = _load("factory_records_seeds", RECORDS_PY)
    factory = _load("factory_seeds_theirs", FACTORY_PY)
    for lead, (entry, draft) in SEED_SAMPLES.items():
        folder = tmp_path / lead
        folder.mkdir()
        (folder / "entry.md").write_text(entry, encoding="utf-8", newline="\n")
        if draft is not None:
            (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
        card = records.seed_draft(folder, 0.0)
        assert records.seed_entries(entry) == factory.seed_entries(entry), lead
        assert card["ids"] == factory.seed_ids(folder), lead
        _, meta, title = factory._seed_draft(folder)
        assert card["tier"] == meta.get("tier"), lead
        if draft is not None and factory.DRAFT_TITLE_RE.search(draft):
            assert card["title"] == title, lead
    assert card["title"] == "Headless", "with no heading, the lead entry's title"


@pytest.mark.portable
@pytest.mark.parametrize("text", [
    "",
    "reviews/round-1/code.md: 2 of 2 commands refused for room\n",
    "reviews/round-1/code.md: 1 of 2\nreviews/land-2/test.md: 3 of 3: and more\n\nno separator\n",
    "reviews/round-1/code.md: old\nreviews/round-1/code.md: new\r\n",
])  # fmt: skip
def test_read_unrun_is_the_factorys(text) -> None:
    """421: the module's reader of `runs/unrun`, which the board's rounds read, is `factory.py`'s,
    and both name the note by the same path and its forged words alike."""
    records = _load("factory_records_unrun_pin", RECORDS_PY)
    factory = _load("factory_unrun_pin_theirs", FACTORY_PY)
    assert records.read_unrun(text) == factory.read_unrun(text)
    shared = {"UNRUN", "UNRUN_FORGED", "UNRUN_CHANGED"}
    assert shared <= set(vars(records)) & set(vars(factory))


@pytest.mark.portable
def test_the_gate_records_file_notes_reads_are_the_factorys(tmp_path) -> None:
    """450 R2: the gate and acceptance records the board's file notes read, `gate_record()`, are
    the paths `factory.py` writes them at: a round's and a landing round's gate, the hand gate and
    the landing's acceptance; a round's report and a landing's review are none of them."""
    records = _load("factory_records_gate_paths", RECORDS_PY)
    factory = _load("factory_gate_paths_theirs", FACTORY_PY)
    folder = tmp_path / "008-reopen-drafts"
    theirs = [
        factory.gate_path(folder, 1).relative_to(folder),
        factory.gate_path(folder, 12).relative_to(folder),
        factory.land_gate_path(folder, 3).relative_to(folder),
        factory.HAND_GATE,
        factory.LAND_ACCEPT,
    ]
    for path in theirs:
        assert records.gate_record(path.as_posix()), path
    for rel in ("build/round-1.md", "reviews/land-1/test.md", "build/round-1.evidence.md",
                "build/land-1.build.md", "notes.md", "xbuild/gate.md"):  # fmt: skip
        assert not records.gate_record(rel), rel


@pytest.mark.portable
def test_ever_vouched_in_is_the_factorys(tmp_path, monkeypatch) -> None:
    """421: the module's reading of whether the records ledger ever vouched for a record agrees
    with `factory.py`'s `ever_vouched()`: a script's row counts, a person's-write row (`from`), a
    row of another change or record, or a garbled line doesn't."""
    records = _load("factory_records_ever_pin", RECORDS_PY)
    factory = _load("factory_ever_pin_theirs", FACTORY_PY)
    ledger = tmp_path / factory.RECORDS_LEDGER
    monkeypatch.setattr(factory, "_slot_dir", lambda root: tmp_path)
    folder = tmp_path / "008-reopen-drafts"
    rows = [
        "not json",
        json.dumps({"change": "009-other", "record": "runs/unrun", "sha256": "a"}),
        json.dumps({"change": folder.name, "record": "runs/unrecorded", "sha256": "a"}),
        json.dumps({"change": folder.name, "record": "runs/unrun", "from": "x", "sha256": "a"}),
        json.dumps({"change": folder.name, "record": "runs/unrun", "sha256": "a"}),
    ]
    for n in range(len(rows) + 1):
        ledger.write_text("".join(f"{r}\n" for r in rows[:n]), encoding="utf-8", newline="\n")
        theirs = factory.ever_vouched(tmp_path, folder, "runs/unrun")
        assert records.ever_vouched_in(ledger, folder.name, "runs/unrun") == theirs, n
        assert theirs is (n == len(rows)), n
    ledger.unlink()
    assert not records.ever_vouched_in(ledger, folder.name, "runs/unrun")
    assert not factory.ever_vouched(tmp_path, folder, "runs/unrun")


def _clarified(lines: list[str], sub: bool) -> str:
    """497 R5: the filed ledger `lines` with D1 (blocking), D2 (default) and D3 (finding) each
    answered, and a direction appended, each with its `CLARIFIED FROM:` line last in its indented
    run when `sub`, as `tell --clarified` and the supervisor's `Edit` write them."""
    answers = {
        "D1": "Keep them 30 days, as the spec's storage limit says.",
        "D2": "Page at 50, one screen's worth.",
        "D3": "Seen: the archive page waits.",
    }
    out: list[str] = []
    current = None
    for line in [*lines, "- [x] R1 (person, direction): List the drafts newest first, ten a page."]:
        if current and not line[:1].isspace():
            out += [f"  - CLARIFIED FROM: {current} as I said"] if sub else []
            current = None
        ident = next((d for d in answers if line.startswith(f"- [ ] {d} (")), None)
        if ident:
            line = line.replace("- [ ] ", "- [x] ", 1) + f" → decided: {answers[ident]}"
            current = ident
        out.append(line)
    out += ["  - CLARIFIED FROM: flip it like the one I showed you"] if sub else []
    return "\n".join(out) + "\n"


@pytest.mark.usefixtures("as_the_person")
def test_a_clarified_sub_line_is_read_by_no_ledger_reader(tmp_path, capsys) -> None:
    """497 R5: a ledger holding a clarified direction, a clarified finding answer and a blocking
    and a default line answered with a `CLARIFIED FROM:` line reads the same as that ledger
    without them in every reader, `factory.py`'s and `factory_records.py`'s: the directions, the
    ledger's records, ship's open lines and the reading's scan, with no garbled or open line;
    and `factory.py decisions` rerun leaves the file byte for byte the same."""
    from factory_helpers import _build_report, _change, _run, factory

    records = _load("factory_records_clarified_pin", RECORDS_PY)
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / "008-reopen-drafts"
    _build_report(
        root, 1,
        "- DECISION: [blocking] Keep reopened drafts forever, or 30 days? Recommend 30 days.\n"
        "  - OPTION: 30 days — within the storage limit\n  - OPTION: forever — nothing lost\n"
        "  - WHY: the spec's storage limit\n"
        "- DECISION: [default: policy] Page the drafts list at 50? Going ahead with 50.\n"
        "  - OPTION: 50 — one screen\n  - OPTION: 100 — fewer pages\n  - WHY: the list view\n",
        "- FINDING: The list view also needs the archive page.\n",
    )  # fmt: skip
    assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D1", "D2", "D3"]
    ledger = folder / "decisions.md"
    filed = ledger.read_text(encoding="utf-8").splitlines()
    seen = []
    for sub in (False, True):
        text = _clarified(filed, sub)
        assert ("CLARIFIED FROM" in text) is sub, text
        ledger.write_text(text, encoding="utf-8", newline="\n")
        problems: list[str] = []
        seen.append((
            factory.read_directions(folder), factory.read_ledger(folder),
            records.open_ledger(folder), records.reading(folder),
            records.card_reading(folder, problems), problems,
        ))  # fmt: skip
    assert seen[0] == seen[1]
    directions, ledger_records, open_lines, reading, _, problems = seen[1]
    assert directions == [{"id": "R1", "words": "List the drafts newest first, ten a page."}]
    assert [(d["id"], d["decided_by"], len(d["options"])) for d in ledger_records] == [
        ("D1", "person", 2), ("D2", "person", 2), ("D3", "person", 0)]  # fmt: skip
    assert ledger_records[1]["answer"] == "Page at 50, one screen's worth."
    assert open_lines == {"assumed": [], "blocking": [], "problems": []}
    assert (reading["pending"], reading["assumed"], reading["findings"]) == ([], [], [])
    assert reading["problems"] == [] and problems == []
    before = ledger.read_bytes()
    assert _run(capsys, factory.cmd_decisions, root, "008")[0] == 0
    assert ledger.read_bytes() == before


# 434 R13: ledger texts the two readers must agree on: a good line and close, a landed line, a
# stale one, a garbled row, a row missing a field, and a close of a line it never names.
INSTRUCTION_TEXTS = [
    "",
    "not json\n[1]\n" + json.dumps({"kind": "line", "id": "S1"}) + "\n",
    "".join(json.dumps(r) + "\n" for r in [
        {"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "w", "names": ["8"],
         "until": "said", "points": ["hold:8"]},
        {"kind": "line", "id": "S2", "at": "a", "by": "person", "words": "x", "names": ["9"],
         "until": "lands:290", "points": []},
        {"kind": "line", "id": "S3", "at": "a", "by": "person", "words": "y", "names": ["9"],
         "until": "lands:777", "points": []},
        {"kind": "close", "id": "S1", "at": "b", "by": "person", "why": "said"},
        {"kind": "close", "id": "S9", "at": "b", "by": "person", "why": "said"},
        {"kind": "other", "id": "S4"},
    ]),
    # 442 R13: `line` rows with every field, of the wrong type.
    "".join(json.dumps(r) + "\n" for r in [
        {"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "w", "names": ["8"],
         "until": "said", "points": []},
        {"kind": "line", "id": "S2", "at": "a", "by": "person", "words": 3, "names": ["8"],
         "until": "said", "points": []},
        {"kind": "line", "id": "S3", "at": "a", "by": "person", "words": "w", "names": "8",
         "until": "said", "points": []},
        {"kind": "line", "id": "S4", "at": "a", "by": "person", "words": "w", "names": [8],
         "until": "said", "points": []},
        {"kind": "line", "id": "S5", "at": "a", "by": "person", "words": "w", "names": ["8"],
         "until": "said", "points": None},
        {"kind": "line", "id": "S6", "at": "a", "by": "person", "words": "w", "names": ["8"],
         "until": "said", "points": ["x", 1]},
    ]),
    # 485 R9: ranked lines, multi-line words, `set` rows good, wrongly typed and orphaned.
    "".join(json.dumps(r) + "\n" for r in [
        {"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "one\n  two",
         "names": [], "until": None, "points": [], "rank": None, "check": None},
        {"kind": "line", "id": "S2", "at": "a", "by": "person", "words": "x", "names": ["8"],
         "until": None, "points": [], "rank": 2, "check": "read ../other/plan.md"},
        {"kind": "line", "id": "S3", "at": "a", "by": "person", "words": "y", "names": [],
         "until": "said", "points": []},
        {"kind": "line", "id": "S4", "at": "a", "by": "person", "words": "z", "names": [],
         "until": None, "points": [], "rank": 1, "check": None},
        {"kind": "line", "id": "S5", "at": "a", "by": "person", "words": "r", "names": [],
         "until": None, "points": [], "rank": 0, "check": None},
        {"kind": "line", "id": "S6", "at": "a", "by": "person", "words": "r", "names": [],
         "until": None, "points": [], "rank": True, "check": None},
        {"kind": "line", "id": "S7", "at": "a", "by": "person", "words": "r", "names": [],
         "until": None, "points": [], "rank": None, "check": 3},
        {"kind": "set", "id": "S3", "at": "b", "by": "person", "rank": 1},
        {"kind": "set", "id": "S1", "at": "b", "by": "person", "check": "count the seeds"},
        {"kind": "set", "id": "S4", "at": "b", "by": "person", "rank": None},
        {"kind": "set", "id": "S2", "at": "b", "by": "person", "rank": "1"},
        {"kind": "set", "id": "S2", "at": "b", "by": "person", "rank": 1.5},
        {"kind": "set", "id": "S2", "at": "b", "by": "person", "check": ["x"]},
        {"kind": "set", "id": "S2", "at": "b", "by": "person"},
        {"kind": "set", "id": "S2", "by": "person", "rank": 3},
        {"kind": "set", "id": "S9", "at": "b", "by": "person", "rank": 1},
        {"kind": "set", "id": "S3", "at": "c", "by": "person", "rank": 4},
        {"kind": "close", "id": "S4", "at": "c", "by": "person", "why": "said"},
    ]),
    # 494: names on `line` and `set` rows, good and wrongly typed, and a line with none.
    "".join(json.dumps(r) + "\n" for r in [
        {"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "long words",
         "names": [], "until": None, "points": [], "rank": 1, "check": None, "name": "Short"},
        {"kind": "line", "id": "S2", "at": "a", "by": "person", "words": "x", "names": [],
         "until": None, "points": [], "rank": None, "check": None},
        {"kind": "line", "id": "S3", "at": "a", "by": "person", "words": "y", "names": [],
         "until": None, "points": [], "rank": None, "check": None, "name": 3},
        {"kind": "set", "id": "S2", "at": "b", "by": "person", "name": "Named later"},
        {"kind": "set", "id": "S1", "at": "b", "by": "person", "name": ["x"]},
        {"kind": "set", "id": "S1", "at": "c", "by": "person", "name": None},
    ]),
    # 497 R7: `clarified_from` as text, null or absent reads; any other value is a problem.
    "".join(json.dumps(r) + "\n" for r in [
        {"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "land 8 first",
         "names": ["8"], "until": None, "points": [], "rank": 1, "check": None,
         "clarified_from": "that one first\n  like I said"},
        {"kind": "line", "id": "S2", "at": "a", "by": "person", "words": "x", "names": [],
         "until": None, "points": [], "rank": None, "check": None, "clarified_from": None},
        {"kind": "line", "id": "S3", "at": "a", "by": "person", "words": "y", "names": [],
         "until": "said", "points": []},
        {"kind": "line", "id": "S4", "at": "a", "by": "person", "words": "z", "names": [],
         "until": None, "points": [], "clarified_from": 3},
        {"kind": "line", "id": "S5", "at": "a", "by": "person", "words": "z", "names": [],
         "until": None, "points": [], "clarified_from": ["said"]},
        {"kind": "set", "id": "S1", "at": "b", "by": "person", "rank": 2},
    ]),
    # 485 R8: a ledger with no ranks keeps its order; one of `set` rows alone lists nothing.
    "".join(json.dumps(r) + "\n" for r in [
        {"kind": "set", "id": "S1", "at": "b", "by": "person", "rank": 1},
        {"kind": "set", "id": "S2", "at": "b", "by": "person", "check": "c"},
    ]),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("text", INSTRUCTION_TEXTS)
def test_the_instruction_readers_are_the_factorys(text) -> None:
    """434 R13: the module's reading of the supervisor ledger, and each line's state from the
    closed and open changes, are `factory.py`'s, with or without the open names."""
    records = _load("factory_records_instructions_pin", RECORDS_PY)
    factory = _load("factory_instructions_pin_theirs", FACTORY_PY)
    assert records.read_instructions(text) == factory.read_instructions(text)
    rows, problems = records.read_instructions(text)
    closed = ["290-open-two", "100-other"]
    for opened in (None, ["008-reopen-drafts"], []):
        theirs = factory.instruction_state(rows, closed, opened)
        assert records.instruction_state(rows, closed, opened) == theirs, opened
    if "clarified_from" in text:
        assert [r["id"] for r in rows] == ["S1", "S2", "S3", "S1"] and len(problems) == 2, problems
        state = {s["id"]: s["clarified_from"] for s in factory.instruction_state(rows, closed)}
        assert state == {"S1": "that one first\n  like I said", "S2": None, "S3": None}, state
    assert {"SUPERVISOR_LEDGER", "INSTRUCTION_UNTIL_RE"} <= set(vars(records)) & set(vars(factory))


def _comparable(value) -> bool:
    """Whether `value` is plain data, so two copies of it compare by value: no function, no
    object."""
    if isinstance(value, tuple):
        return all(_comparable(v) for v in value)
    if isinstance(value, dict):
        return all(_comparable(k) and _comparable(v) for k, v in value.items())
    return isinstance(value, str | int | float | Path | re.Pattern)


def _shape(value):
    """`value` with every regex replaced by its pattern and flags, and every dict by its sorted
    items, so two copies loaded apart compare equal when they say the same."""
    if isinstance(value, tuple):
        return tuple(_shape(v) for v in value)
    if isinstance(value, dict):
        return ("dict", tuple(sorted((k, _shape(v)) for k, v in value.items())))
    if isinstance(value, re.Pattern):
        return ("pattern", value.pattern, value.flags)
    return value


def test_every_shared_name_is_the_factorys() -> None:
    """163 R6: each constant, regex and path the module shares with `factory.py` by name has the
    factory's value, so a copy added later under the factory's name is pinned with no new test."""
    records = _load("factory_records_pins", RECORDS_PY)
    factory = _load("factory_records_theirs", FACTORY_PY)
    shared = {
        name
        for name in set(vars(records)) & set(vars(factory))
        if not name.startswith("__") and _comparable(getattr(records, name))
    }
    assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",
            "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES", "NEVER_RAN", "NEVER_RAN_SHAPES",
            "ROUND_PURPOSE"} <= shared, shared  # fmt: skip
    assert _shape(re.compile("a")) != _shape(re.compile("a", re.I)), "flags count"
    drift = sorted(
        name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))
    )
    assert not drift, f"these differ from factory.py's: {drift}"


def test_the_park_records_names_stay_pinned() -> None:
    """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`
    compares, so none of `factory_records.py`'s copies drops out of the pin."""
    records = _load("factory_records_park_pins", RECORDS_PY)
    factory = _load("factory_park_pins_theirs", FACTORY_PY)
    shared = {
        name
        for name in set(vars(records)) & set(vars(factory))
        if not name.startswith("__") and _comparable(getattr(records, name))
    }
    park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
            "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"


def test_the_hold_records_names_stay_pinned() -> None:
    """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
    compares, so none of `factory_records.py`'s copies drops out of its pin."""
    records = _load("factory_records_hold_pins", RECORDS_PY)
    factory = _load("factory_hold_pins_theirs", FACTORY_PY)
    shared = {
        name
        for name in set(vars(records)) & set(vars(factory))
        if not name.startswith("__") and _comparable(getattr(records, name))
    }
    hold = {"HELD", "HELD_RE", "APPROVES_RE", "RELEASED_RE"}
    assert hold <= shared, f"no longer pinned: {sorted(hold - shared)}"


def test_the_stall_records_names_stay_pinned() -> None:
    """435 R9: the owed record's and the busy lock's names stay among those
    `test_every_shared_name_is_the_factorys` compares, and core's `read_owed()` reads each record
    as the factory's does."""
    records = _load("factory_records_stall_pins", RECORDS_PY)
    factory = _load("factory_stall_pins_theirs", FACTORY_PY)
    shared = {
        name
        for name in set(vars(records)) & set(vars(factory))
        if not name.startswith("__") and _comparable(getattr(records, name))
    }
    stall = {"OWED", "OWED_RE", "OWED_BY_RE", "OWED_AT_RE", "BUSY_NAME", "BUSY_GLOB",
             "STALL_MINUTES", "NEXT_RE", "ROUND_RE"}  # fmt: skip
    assert stall <= shared, f"no longer pinned: {sorted(stall - shared)}"
    at = "2026-12-18T02:00:00Z"
    texts = [
        factory.owed_text({"next": n, "round": r, "way": w}, o, "agent build", at)
        for n, r, w, o in (("gate", 1, None, "supervisor"), ("stop", 2, "mend", "supervisor"),
                           ("stop", None, "rerun", "person"), ("parked", 3, None, "wait"))
    ]  # fmt: skip
    texts += [
        "",
        "NEXT: gate\n",
        "OWED: person\nAT: x\n",
        f"NEXT: decide\nOWED: person\nAT: {at}\n",
    ]
    for text in texts:
        assert records.read_owed(text) == factory.read_owed(text), text


def test_the_machine_records_names_stay_pinned(tmp_path) -> None:
    """359 R4, R5, R9, R11: the names of what the machine's pool publishes (the holds, the memory
    reading, a change's wait rows, why a ticket waits) are among those
    `test_every_shared_name_is_the_factorys` compares; the two parks on the machine, which hold a
    `None` it skips, are equal here; and `read_hold()` reads a hold as `machine_slots()` writes
    it."""
    records = _load("factory_records_machine_pins", RECORDS_PY)
    factory = _load("factory_machine_pins_theirs", FACTORY_PY)
    shared = {
        name
        for name in set(vars(records)) & set(vars(factory))
        if not name.startswith("__") and _comparable(getattr(records, name))
    }
    machine = {"HOLD_NAME", "HOLD_LOCK", "HOLD_GLOB", "MACHINE_READING", "MACHINE_WAITS",
               "MACHINE_USE", "TICKET_CAUSES", "ADMISSIONS"}  # fmt: skip
    # 491 R6: the gate queue's, the busy locks' and the weights' names stay pinned too.
    machine |= {"BUSY_NAME", "BUSY_GLOB", "TICKET_NAME", "TICKET_LOCK", "TICKET_GLOB",
                "URGENT_FILE", "URGENT_AFTER", "QUEUE_LEVELS", "TICKET_KINDS", "GATE_SHARE",
                "STEP_KINDS"}  # fmt: skip
    # 366 R12: `read_hold()` is the factory's own source, so a hold reads the same in both; 491:
    # `machine_pool.py`'s, read with its `factory.` reach dropped, as `landed_tip()`'s is.
    for name in ("read_hold", "_whole"):
        assert _source_of(RECORDS_PY, name) == _unbound(_source_of(MACHINE_PY, name)), name
    # 425: the newer `claude`'s note reads the same in `status` as in `start` and `agent`.
    machine |= {"RULES_MATCH_CONFIRMED", "CLAUDE_SEEN"}
    for name in ("rules_note", "seen_note"):
        assert _source_of(RECORDS_PY, name) == _source_of(FACTORY_PY, name), name
    assert machine <= shared, f"no longer pinned: {sorted(machine - shared)}"
    for name in ("SLOT_BUSY", "MEMORY_BUSY", "OUTSIDE_BUSY"):
        assert getattr(records, name) == getattr(factory, name), name
    # 468 R10: both copies read an agent's park as a gate's.
    for regex in (records.PARKED_RE, factory.PARKED_RE):
        assert [regex.match(f"PARKED: {s}").group(1) for s in ("gate", "agent")] == [
            "gate", "agent",
        ]  # fmt: skip
    root = tmp_path / "repo"
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    pool = factory.machine_pool
    with pool.machine_slots(root, pool.machine_of(4), "008-x", "agent", step="agent"):
        common = Path(subprocess.run(
            ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root,
            capture_output=True, encoding="utf-8", check=True,
        ).stdout.strip())  # fmt: skip
        [path] = common.glob(factory.HOLD_GLOB)
        hold = records.read_hold(path.read_text(encoding="utf-8"))
    assert hold is not None and hold["change"] == "008-x" and hold["kind"] == "agent", hold
    assert hold["weight"] == 1 and hold["slots"] == [3] and hold["step"] == "agent", hold


def test_the_ready_wait_records_names_stay_pinned() -> None:
    """308 R4: the train log's and `precheck`'s rows' names are among those
    `test_every_shared_name_is_the_factorys` compares, so core reads them under the factory's
    names and values."""
    records = _load("factory_records_wait_pins", RECORDS_PY)
    factory = _load("factory_wait_pins_theirs", FACTORY_PY)
    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY", "TRAIN_BY", "AUTOPILOT_BY"):
        assert _shape(getattr(records, name)) == _shape(getattr(factory, name)), name


# Decisions as an approver writes them: one with the section, one without, and one where the
# section is followed by another `## ` heading.
DECISIONS = [
    "DECISION: ESCALATE\n\n- ESCALATED: gate: R7 is untestable\n\n## Reconsider the approach\n\n"
    "R7 needs a person.\n  Split it.\n",
    "DECISION: READY\n\nThe build holds.\n",
    "DECISION: ESCALATE\n\n  ## Reconsider the approach  \nDrop R3.\n\n## Notes\n\nR9 too.\n",
]


# A ledger line's indented alternatives: in order with a why, a why first, none, and a run a
# line that is neither ends.
SUB_LINES = [
    ["  - OPTION: 50 — one screen", "  - OPTION: 100 — fewer pages", "  - WHY: the spec"],
    ["  - WHY: first", "  - WHY: second", "  - OPTION: a — b"],
    ["- [ ] D2 (builder, default): next"],
    ["  - OPTION: a — b", "prose", "  - OPTION: c — d"],
    [],
]


@pytest.mark.parametrize("lines", SUB_LINES)
def test_sub_lines_is_the_factorys(lines) -> None:
    """254 R9: core's `sub_lines()` is a copy of `factory.py`'s, reading every run alike."""
    records = _load("factory_records_sub_lines", RECORDS_PY)
    factory = _load("factory_sub_lines_theirs", FACTORY_PY)
    assert records.sub_lines(lines) == factory.sub_lines(lines)


@pytest.mark.parametrize("text", DECISIONS)
def test_reconsider_section_is_the_factorys(text) -> None:
    """240 R1: core's `reconsider_section()` is a copy of `factory.py`'s, giving the same text."""
    records = _load("factory_records_reconsider", RECORDS_PY)
    factory = _load("factory_reconsider_theirs", FACTORY_PY)
    assert records.reconsider_section(text) == factory.reconsider_section(text)
    assert records.reconsider_look(text) == factory.reconsider_look(text)


# Gate records as `sdlc.py gate` and `factory.py gate` write them, and the fields both readers
# take from each attempt: a record from before the `Command:` line, a tail, and two attempts.
GATE_RECORDS = [
    "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\nExit: 0\n",
    "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: ./check.sh\nBuild: abc\nExit: 1\n"
    "Seconds: 3.0\n\nLast 80 lines of its output:\n\n    3 failed, 9 passed\n    \n"
    "    Exit: 7\n",
    "GATE: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: make check\nExit: timeout\n\n"
    "Last 80 lines of its output:\n\n    (no output)\n\n## Attempt 2\n\nVerdict: PASS\n"
    "Command: make check\nExit: 0\n\nLast 80 lines of its output:\n\n    12 passed\n",
    # 321: a round check's attempt, then a full one; a `Scope:` line in the tail is never read.
    "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: ./round-check.sh\nScope: round\n"
    "Exit: 0\n\nLast 80 lines of its output:\n\n    Scope: full\n\n## Attempt 2\n\n"
    "Verdict: PASS\nCommand: ./check.sh\nExit: 0\n\nLast 80 lines of its output:\n\n"
    "    Scope: round\n",
]


# Park records as `factory.py gate` writes them, and ones neither reader may take: no key line, a
# round that isn't a number, a note, and a step it doesn't park on.
PARK_RECORDS = [
    "PARKED: gate\nROUND: 1\nRESOURCE: staging db\nHOLDER: 219-other\n"
    "SINCE: 2026-11-21T15:00:00Z\nRETRY: 2026-11-21T15:05:00Z\nDEADLINE: 2026-11-21T16:00:00Z\n"
    "ATTEMPTS: 2\n\n- NOTE: SDLC-BUSY-UNTIL 'soon' didn't read\n",
    "PARKED: gate\nROUND: \nRESOURCE: x\nHOLDER: y\nSINCE: 2026-11-21T15:00:00Z\n"
    "RETRY: 2026-11-21T15:05:00Z\nDEADLINE: 2026-11-21T16:00:00Z\nATTEMPTS: 1\n",
    "PARKED: review\nROUND: 1\n",
    "PARKED: gate\nROUND: 1\nRESOURCE: x\n",
    "",
    # 299: a hand-edited record with control characters in what it names.
    "PARKED: gate\nROUND: 1\nRESOURCE: db\x1b[2J\x07\nHOLDER: \x9b31mh\x7f\n"
    "SINCE: 2026-11-21T15:00:00Z\nRETRY: 2026-11-21T15:05:00Z\nDEADLINE: 2026-11-21T16:00:00Z\n"
    "ATTEMPTS: 1\n\n- NOTE: busy\x1b[2J \x07until\x9b noon\n",
]


def test_a_park_s_control_characters_reach_no_reader() -> None:
    """299: what a hand-edited `runs/parked.md` holds reaches `status` and the board on a
    terminal, so neither reader keeps a C0 or C1 control character in its resource or holder,
    nor in its notes (318, 2026-12-07-34)."""
    records = _load("factory_records_park_control", RECORDS_PY)
    factory = _load("factory_park_control", FACTORY_PY)
    for read in (records.read_park, factory.parking.read_park):
        park = read(PARK_RECORDS[-1])
        assert (park["resource"], park["holder"]) == ("db[2J", "31mh"), read.__module__
        assert park["notes"] == ["busy[2J until noon"], read.__module__


@pytest.mark.parametrize("text", PARK_RECORDS)
def test_both_park_readers_read_a_record_alike(text) -> None:
    """222 R16: core's `read_park()` is a copy of `parking.py`'s, reading every record alike."""
    records = _load("factory_records_park", RECORDS_PY)
    factory = _load("factory_park_theirs", FACTORY_PY)
    assert records.read_park(text) == factory.parking.read_park(text)


def test_park_records_read_back_what_the_factory_writes() -> None:
    """222 R16: what `park_text()` writes, core's reader reads back field for field."""
    records = _load("factory_records_park_back", RECORDS_PY)
    factory = _load("factory_park_back", FACTORY_PY)
    fields = {"step": "gate", "round": 3, "resource": "db", "holder": "h",
              "since": "2026-11-21T15:00:00Z", "retry": "2026-11-21T15:05:00Z",
              "deadline": "2026-11-21T16:00:00Z", "attempts": 4}  # fmt: skip
    assert records.read_park(factory.parking.park_text(fields, ["n"])) == {**fields, "notes": ["n"]}


@pytest.mark.parametrize("minutes", [1, 30, 60, 1440])
def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    """229: core's `capped_park()` cuts a park's deadline and retry as `parking.py`'s does, given
    the base branch's `[park] deadline`."""
    records = _load("factory_records_cap", RECORDS_PY)
    factory = _load("factory_cap_theirs", FACTORY_PY)
    for text in PARK_RECORDS:
        park = records.read_park(text)
        if park is None:
            continue
        for deadline in ("2026-11-21T15:10:00Z", "2026-11-21T16:00:00Z", "2999-01-01T00:00:00Z"):
            given = {**park, "deadline": deadline}
            ours = records.capped_park(given, minutes)
            theirs = factory.parking.capped_park(given, {"park": {"deadline": minutes}})
            assert ours == theirs, given


@pytest.mark.parametrize("text", GATE_RECORDS)
def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7) and output
    tail as `factory.py`'s `read_gate_file()` does, so the board's badge says what the factory
    would."""
    records = _load("factory_records_gate", RECORDS_PY)
    factory = _load("factory_records_gate_theirs", FACTORY_PY)
    path = tmp_path / "gate.md"
    path.write_text(text, encoding="utf-8", newline="\n")
    theirs = factory.read_gate_file(path)["attempts"]
    ours = records.read_gate_attempts(text)
    keys = ("verdict", "build", "exit", "command", "scope", "tail")
    # What only the factory reads, the tree and changed paths a landing may reuse (484 R1), aside.
    assert [{k: a[k] for k in keys} for a in ours] == [{k: a[k] for k in keys} for a in theirs]
    assert all("Exit: 7" not in str(a["exit"]) for a in ours), "a tail line is never the record's"


def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    """180 R11: `LAND_ASK_RE` is core's own name for the file `factory.py`'s `land_ask_path()`
    writes, so it is pinned to that function, not to a name the two share."""
    records = _load("factory_records_ask", RECORDS_PY)
    factory = _load("factory_records_ask_theirs", FACTORY_PY)
    folder = tmp_path / "001-reopen-drafts"
    rel = factory.land_ask_path(folder, 3).relative_to(folder).as_posix()
    assert records.LAND_ASK_RE.match(rel), rel
    assert records.land_asks(lambda _: f"{rel}\nbuild/round-1.md") == 1


def test_spec_sessions_is_the_spec_writers_file() -> None:
    """195: `SPEC_SESSIONS` is core's own name for the file `factory.py agent` adds a spec-writer's
    session to, so it is pinned to the factory's naming of it, not to a name the two share."""
    records = _load("factory_records_spec", RECORDS_PY)
    factory = _load("factory_records_spec_theirs", FACTORY_PY)
    theirs = Path("runs") / f"{factory.agent_name('spec-writer')}.sessions"
    assert theirs == records.SPEC_SESSIONS
    assert factory.TASK_ROLE["spec"] == "spec-writer"


def test_look_seen_is_the_old_decide_answer() -> None:
    """169 R10, 465 R13, R16: `LOOK_SEEN` is core's own name for the answer the decide skill wrote
    on a look before 465, which the retrospective still counts; the skill offers it no more, and
    writes the look answers core's copies read, and the kept default's."""
    records = _load("factory_records_look", RECORDS_PY)
    skill = (ROOT / "plugins" / "factory" / "skills" / "decide" / "SKILL.md").read_text("utf-8")
    assert records.LOOK_SEEN == "seen"
    assert f"`→ decided: {records.LOOK_SEEN}`" not in skill
    assert f"`{records.LOOK_ACCEPTED}`" in skill
    assert "`file as seed: " in skill and "`file as bug: " in skill and "`fix: " in skill
    assert f"`{records.KEPT_ANSWER}`" in skill


# The shapes a decision's look, risk and SHOWN lines come in (465 R1, R5, R14).
LOOK_DECISIONS = [
    "DECISION: ESCALATE\n\n- ESCALATED: look: the copy\n  - RISK: High: it reads flat,\n"
    "    and no one notices\n- ESCALATED: gate: a test fails\n",
    "DECISION: ESCALATE\n\n`- ESCALATED: look: the copy`\n  `- RISK: low: a flake`\n"
    "- ESCALATED: taste: the colours\n\n  - RISK: medium: after a blank\n",
    "DECISION: ESCALATE\n\n- ESCALATED: look: no risk\n- RISK: high: not under it\n"
    "- ESCALATED: look: a bad word\n  - RISK: severe: x\n\n## Reconsider the approach\n\nSplit.\n",
    "DECISION: READY\n\n- SHOWN: one — why\n  - SHOWN: two — deeper\n- `SHOWN: three — x`\n"
    "- SHOWN: four — wraps\n    onto a line\n- SHOWN: one — why\n",
]


@pytest.mark.parametrize("text", LOOK_DECISIONS)
def test_look_readers_are_the_factorys(tmp_path, text) -> None:
    """465 R14: core's `reasons()` (with each look's risk and the reconsider kind),
    `shown_items()`, `look_risk()` and `question_lines()` read every shape as `factory.py`'s
    do; `approver_line()` is the factory's `is_reconsider()` for a blocking line; `look_mark()`
    reads the factory's look answers."""
    records = _load("factory_records_looks", RECORDS_PY)
    factory = _load("factory_looks_theirs", FACTORY_PY)
    (tmp_path / "decision.md").write_text(text, encoding="utf-8")
    lines = text.splitlines()
    assert records.reasons(lines) == factory.escalation_reasons(tmp_path)
    assert records.shown_items(lines) == factory.landing.shown_items(tmp_path)
    for i, line in enumerate(lines):
        assert records.look_risk(line, lines[i + 1 :]) == factory.look_risk(line, lines[i + 1 :])
        assert records.question_lines(line, lines[i + 1 :]) == factory.question_lines(
            line, lines[i + 1 :]
        )
    for source in ("approver round 2", "builder round 2", "code round 1"):
        for said in ("reconsider the approach — Split.", "Log it?"):
            assert records.approver_line(source, "blocking", said) == factory.is_reconsider(
                source, "blocking", said
            )
    assert records.look_mark("x", factory.LOOK_ACCEPTED) == "accepted"
    assert records.look_mark("x", "file as bug: high: a.py: t") == "filed"
    assert records.look_mark("x", "fix: widen it") == "fixed"
    assert records.RECONSIDER_KEEP == factory.RECONSIDER_KEEP


def _source_of(path: Path, name: str) -> str:
    """The source of the top-level function or assignment `name` in the script at `path`."""
    text = path.read_text(encoding="utf-8")
    for node in ast.parse(text).body:
        if getattr(node, "name", None) == name or any(
            getattr(t, "id", None) == name for t in getattr(node, "targets", [])
        ):
            return ast.get_source_segment(text, node)
    raise AssertionError(f"{path.name} has no {name}")


def _unbound(source: str) -> str:
    """`source` with each `factory.<name>` read as the bare `<name>`, as a function moved into a
    module reads the script's names (491): `factory.py` itself, a file's name, is left alone."""
    return re.sub(r"(?<![\w.])factory\.(?!py\b)", "", source)


def test_preview_cut_is_a_pinned_copy() -> None:
    """210 R4: `factory.py` never imports `sdlc.py`, so it holds a copy of the cut every WAIT's
    preview follows, the same text as `sdlc.py`'s."""
    for name in ("PREVIEW_LINES", "_preview_cut"):
        assert _source_of(SDLC_PY, name) == _source_of(FACTORY_PY, name), name


def test_landed_tip_is_the_factorys() -> None:
    """487: core reads a change a stopped train put back by the factory's own rule, a pinned copy
    of `train.py`'s `landed_tip()` (500 R10), the factory's names in it read bare, and of
    `factory.py`'s `frontmatter()` it reads with, under `LANDED`'s value (which
    `test_every_shared_name_is_the_factorys` compares); and it judges a tip as the factory does."""
    theirs = _source_of(TRAIN_PY, "landed_tip").replace("factory.", "")
    assert _source_of(RECORDS_PY, "landed_tip") == theirs
    assert _source_of(RECORDS_PY, "frontmatter") == _source_of(FACTORY_PY, "frontmatter")
    records = _load("factory_records_landed", RECORDS_PY)
    factory = _load("factory_landed_theirs", FACTORY_PY)
    assert records.LANDED == factory.LANDED
    shipped, built = "---\nid: 033\nstage: shipped\n---\n", "---\nstage: build\n---\n"
    for body, intent, want in [
        (f"Draft back\n\n{factory.LANDED}: by=person\n", shipped, True),
        (f"Draft back\n\n{factory.LANDED}: by=auto", shipped, True),
        ("Draft back\n\nSdlc-Findings: 0\n", shipped, False),  # shipped by hand
        (f"Draft back\n\n{factory.LANDED}: by=person\n", built, False),
        (f"Draft back\n\n{factory.LANDED}: by=person\n", "", False),  # no intent at the tip
    ]:
        assert records.landed_tip(body, intent) is factory.train.landed_tip(body, intent) is want


@pytest.mark.parametrize("script", [SDLC_PY, FACTORY_PY], ids=["sdlc", "factory"])
def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    """210 R4: past 40 lines a preview keeps the first 40 and names how many more there are, and
    where; at 40 or under nothing is added."""
    mod = _load(f"preview_cut_{script.stem}", script)
    assert mod.PREVIEW_LINES == 40
    forty = "\n".join(f"line {n}" for n in range(1, 41))
    assert mod._preview_cut(forty, "a/b.md") == forty
    assert mod._preview_cut(forty + "\n", None) == forty + "\n"
    cut = mod._preview_cut(forty + "\nline 41", "a/b.md")
    assert cut == forty + "\n… 1 more line in a/b.md"
    cut = mod._preview_cut(forty + "\nline 41\nline 42", None)
    assert cut == forty + "\n… 2 more lines, shown above"


def test_the_evidence_clone_mark_is_the_factorys() -> None:
    """305: the bare mark the evidence check reads a session's own checkout by is the one
    `_placeholders()` writes."""
    factory = _load("factory_clone_mark", FACTORY_PY)
    assert factory.evidence.BARE_CLONE == factory.CLONE_MARK


def _band_states() -> list[dict]:
    """Autopilot states the band's budgets read: calls of each kind (one repeated), and landed
    changes with each signal kind, a major and a minor impact, pushed and stacked."""
    autopilot = _load("factory_band_autopilot", FACTORY_PY).autopilot
    config = {"debt": 40, "risk": 30, "debt_weights": dict(autopilot.DEBT_WEIGHTS),
              "risk_weights": {**autopilot.RISK_WEIGHTS, **autopilot.RISK_FACTORS}}  # fmt: skip
    calls = [{"kind": k, "change": "040-a", "id": f"D{n}"}
             for n, k in enumerate(autopilot.DEBT_WEIGHTS)]  # fmt: skip
    calls += [calls[0], {"kind": "unknown", "change": "040-a", "id": "D9"}]
    changes = {
        "040-a": {"place": "landed", "signals": [["sensitive", "a"], ["impact", "impact: major"]],
                  "pushed": True, "stacked": True},
        "041-b": {"place": "landed", "signals": [["impact", "impact: minor"], ["issue", "#3"],
                                                 ["unknown", "x"]]},
        "042-c": {"place": "ready", "signals": [["sensitive", "a"]]},
    }  # fmt: skip
    return [
        {"config": config, "calls": [], "changes": {}},
        {"config": config, "calls": calls, "changes": changes},
        {"config": {**config, "debt": 1, "risk": 2}, "calls": calls[:2], "changes": changes},
    ]


@pytest.mark.parametrize("n", range(3))
def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    """245 R13: the board's budgets and dollars are autopilot's own: `factory_records`' copies of
    `review_debt()` and `change_risk()` give what `autopilot.py`'s give on the same state, and
    `cost()` summed over the run's folder and its changes' is `run_usd()`."""
    records = _load("factory_records_band", RECORDS_PY)
    factory = _load("factory_band_theirs", FACTORY_PY)
    state = _band_states()[n]
    assert records.review_debt(state) == factory.autopilot.review_debt(state)
    assert records.change_risk(state) == factory.autopilot.change_risk(state)
    assert (records.AUTOPILOT_STATE, records.AUTOPILOT_RUN_LOCK, records.REPORTS) == (
        factory.AUTOPILOT_STATE, factory.AUTOPILOT_RUN_LOCK, factory.REPORTS,
    )  # fmt: skip
    main = tmp_path / "main"
    run = {"id": "20261204T010000Z", "changes": {
        "040-a": {"name": "040-a", "worktree": str(tmp_path / "t" / "040-a")},
        "041-b": {"name": "041-b", "worktree": str(tmp_path / "t" / "041-b")},
    }}  # fmt: skip
    rows = [(main / records.REPORTS / "autopilot" / run["id"], [0.5, 1.0]),
            (tmp_path / "t" / "040-a" / ".sdlc" / "work" / "040-a", [2.25])]  # fmt: skip
    for folder, costs in rows:
        (folder / "runs").mkdir(parents=True)
        (folder / "runs" / "costs.jsonl").write_text(
            "".join(json.dumps({"session": f"s-{i}", "cost_usd": c}) + "\n"
                    for i, c in enumerate(costs)), encoding="utf-8", newline="\n",
        )  # fmt: skip
    folders = [main / records.REPORTS / "autopilot" / run["id"]] + [
        Path(m["worktree"]) / ".sdlc" / "work" / m["name"] for m in run["changes"].values()
    ]
    ours = round(sum((records.cost(f) or {"usd": 0.0})["usd"] for f in folders), 4)
    assert ours == factory.autopilot.run_usd(main, run) == 3.75


def test_autopilot_note_line_copy_matches(tmp_path) -> None:
    """307 R15: `factory_records`' `AUTOPILOT_NOTES` and `AUTOPILOT_NOTE_RE` read the line
    autopilot's own `record_calls()` writes, through `note()`, into a change's log."""
    records = _load("factory_records_notes", RECORDS_PY)
    factory = _load("factory_notes_theirs", FACTORY_PY)
    main, tree = tmp_path / "main", tmp_path / "t" / "040-a"
    folder = tree / ".sdlc" / "work" / "040-a"
    folder.mkdir(parents=True)
    main.mkdir()
    state = {"id": "20261204T010000Z", "calls": [],
             "changes": {"040-a": {"name": "040-a", "worktree": str(tree)}}}  # fmt: skip
    call = {"change": "040-a", "id": "D3", "kind": "default", "text": "Page at 50?",
            "answer": "50, one screen (a list)"}  # fmt: skip
    factory.autopilot.record_calls(main, state, [call])
    text = (folder / records.AUTOPILOT_NOTES).read_text(encoding="utf-8")
    found = [m.groups() for m in map(records.AUTOPILOT_NOTE_RE.match, text.splitlines()) if m]
    assert found == [("D3", "default", "50, one screen (a list)")], text


def test_agents_md_names_every_state_write_and_factory_read() -> None:
    """245 R19: AGENTS.md names the ship marker among the writes made with no WAIT (251 R17: with
    its review rounds), and
    autopilot's state, its run lock and the run's report folder among core's reads of the
    factory."""
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for name in ("SHIP_MARKER", "UPDATE_CACHE", "CI_CACHE", "AUTOPILOT_STATE",
                 "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/"):  # fmt: skip
        assert name in agents, name
    updates = agents[agents.index("**Updates:") :]
    updates = " ".join(updates[: updates.index("\n\n")].split())
    assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates
    # 251 R17: the marker also holds ship's review rounds, and a deep diff's blobs are said.
    assert "review rounds" in updates and "hash-object -w" in updates
    reads = agents[agents.index("**The factory:") :]
    reads = reads[: reads.index("\n\n")]
    assert "AUTOPILOT_STATE" in reads and "AUTOPILOT_RUN_LOCK" in reads


# ---------------------------------------------------------------- 291: what a held change waits on


RUN = "a" * 64
HELD_TEXTS = ["HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n", "HELD: 7\n", "SINCE: x\n", "",
              "HELD:  \n", "prose\nHELD: 012,  13 \n",
              f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: build\nRUN: {RUN}\n",
              f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: spec\nRUN: {RUN}\n",
              f"HELD: 288\nAPPROVES: build\nRUN: {RUN}\nRELEASED: 2026-12-08T05:00:00Z\n",
              "APPROVES: build\n", "HELD: 288\nAPPROVES: maybe\n"]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("text", HELD_TEXTS)
def test_the_held_record_is_one_name(tmp_path, text) -> None:
    """291 R11: core's `HELD` is the factory's path, and both `held()` readers read a record
    alike, a missing one included."""
    records = _load("factory_records_held", RECORDS_PY)
    factory = _load("factory_held", FACTORY_PY)
    assert records.HELD == factory.HELD and records.HELD.as_posix() == "runs/held.md"
    assert records.held(tmp_path) is None and factory.holding.held(tmp_path) is None
    (tmp_path / "runs").mkdir()
    (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\n")
    assert records.held(tmp_path) == factory.holding.held(tmp_path)
    # 303 R9: what an unspent hold approves, read alike.
    assert records.held_approves(tmp_path) == factory.holding.held_approves(tmp_path)
    want = {2: None, 6: "build", 7: "spec"}.get(HELD_TEXTS.index(text))
    assert factory.holding.held_approves(tmp_path) == want, text


@pytest.mark.portable
@pytest.mark.parametrize("text", HELD_TEXTS)
def test_held_since_reads_as_the_hold_does(tmp_path, text) -> None:
    """455 R8: core's `held_since()` reads `runs/held.md`'s `SINCE:` as `holding.held_record()`
    does, and gives None wherever that gives no record."""
    records = _load("factory_records_held_since", RECORDS_PY)
    factory = _load("factory_held_since", FACTORY_PY)
    assert records.held_since(tmp_path) is None
    (tmp_path / "runs").mkdir()
    (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\n")
    theirs = factory.holding.held_record(tmp_path)
    assert records.held_since(tmp_path) == (theirs["since"] if theirs else None), text


@pytest.mark.portable
def test_held_step_names_an_approved_run() -> None:
    """303 R9: an approving, unreleased hold still waiting says it then builds on its approved
    run; once nothing waits, that `/sdlc-factory:build NNN` starts it with no question; a plain or
    spent hold reads as 291's."""
    sdlc = _load("sdlc_held_step", ROOT / "scripts" / "sdlc.py")
    rec = {"id": "008", "stage": "design", "held": ["288"], "waits_on": ["288"],
           "held_approves": "build"}  # fmt: skip
    assert sdlc.held_step(rec) == "waits on 288 to land, then builds on its approved run"
    assert sdlc.held_step({**rec, "waits_on": []}) == (
        "/sdlc-factory:build 008 starts its approved run, with no question"
    )
    assert sdlc.held_step({**rec, "held_approves": "spec", "stage": "plan", "waits_on": []}) == (
        "/sdlc-factory:build 008 starts its approved run, with no question"
    )
    plain = {**rec, "held_approves": None}
    assert sdlc.held_step(plain) == "waits on 288 to land, then /sdlc-factory:build 008"
    assert sdlc.held_step({**plain, "waits_on": []}) == "/sdlc-factory:build 008"


def _wait_repo(tmp_path: Path):
    """A host whose change 008 depends on an open change (288), one shipped but not closed
    (289), a closed one (290), a dropped one (291) and an unknown id (777)."""
    import subprocess

    def git(where: Path, *args: str) -> None:
        subprocess.run(["git", "-C", str(where), "-c", "user.name=t", "-c", "user.email=t@t",
                        *args], capture_output=True, check=True)  # fmt: skip

    root = tmp_path / "repo"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "init")
    git(root, "commit", "-q", "--allow-empty", "-m", "Close 290-closed-one")
    for name, stage, depends in (
        ("288-open-one", "build", ""),
        ("289-shipped-one", "shipped", ""),
        ("291-dropped-one", "dropped", ""),
        ("008-reopen-drafts", "plan", "[288, 289, 290, 291, 777]"),
    ):
        tree = root / ".claude" / "worktrees" / name
        git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
        ident, slug = name.split("-", 1)
        folder = tree / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            f"---\nid: {ident}\nslug: {slug}\ntier: 1\nstage: {stage}\ncreated: 2026-12-07\n"
            f"updated: 2026-12-07\ndepends_on: {depends}\n---\n\n# {ident} — {slug}\n",
            encoding="utf-8", newline="\n",
        )  # fmt: skip
    return root


def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:
    """291 R10: core's `waiting_on()`, over `status`'s open and ready-to-close lists, reads the
    fixture set as the factory's `dep_states()` does: the open and the shipped-not-closed wait;
    the closed, the dropped and the unknown don't."""
    from factory_helpers import factory, sdlc

    root = _wait_repo(tmp_path)
    ids = ["288", "289", "290", "291", "777"]
    theirs = [i for i, state, _ in factory.holding.dep_states(root, "main", ids,
                                                              "008-reopen-drafts")
              if state == "waits"]  # fmt: skip
    a = sdlc.analyze(root)
    open_names = [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
        r["branch"] for r in sdlc.ready_to_close(root) if r["kind"] != "dropped"
    ]
    rec = next(r for r in a["open"] if r["id"] == "008")
    assert sdlc.waiting_on(rec, open_names) == theirs == ["288", "289"]


def test_a_stray_byte_in_the_ledger_reads_past_it(tmp_path) -> None:
    """315: a ledger holding a byte UTF-8 can't decode (a `—` saved as cp1252's 0x97) reads as
    the rest of its lines, as `reading()` reads it, in the board's card and in ship's rerun of
    `--confirmed`, rather than raising or reading as empty."""
    records = _load("factory_records_stray", RECORDS_PY)
    folder = tmp_path / "001-x"
    folder.mkdir()
    (folder / records.LEDGER_FILE).write_bytes(
        b"# Decisions \x97 a stray byte\n"
        b"- [ ] D1 (builder, default): Page at 50?\n"
        b"- [x] D2 (reviewer, default): Keep drafts 30 days?"
        + (records.DECIDED + records.CONFIRMED).encode("utf-8")
        + b"\n"
    )
    card = records.card_reading(folder, [])
    assert [d["id"] for d in card["assumed"]] == ["D1"] and card["ledger_lines"] == 2
    assert records.confirmed_defaults(folder) == {"D2"}
    assert [d["id"] for d in records.reading(folder)["assumed"]] == ["D1"]


def test_factory_records_reads_file_or_empty_through_one_helper() -> None:
    """315: each `<path>.read_text(…) if <path>.is_file() else …` goes through `_text_or_empty()`,
    so the file-or-empty reads are UTF-8 with `errors="replace"` in one place; only the strict
    readers named here keep their own read, each saying why beside it."""
    kept_apart = {"open_ledger", "_terms"}
    tree = _tree(RECORDS_PY)
    found = [
        (fn.name, n.lineno)
        for fn in tree.body
        if isinstance(fn, ast.FunctionDef) and fn.name not in kept_apart | {"_text_or_empty"}
        for n in ast.walk(fn)
        if isinstance(n, ast.IfExp)
        and "read_text" in ast.unparse(n.body)
        and "is_file" in ast.unparse(n.test)
    ]
    assert not found, f"a file-or-empty read outside `_text_or_empty()`: {found}"
    assert "_text_or_empty" in _named(tree)


# ---------------------------------------------------------------- 343: what idle time waited on


def _cost(task: str, role: str, started: str | None, ended: str | None, rnd=None) -> str:
    """One `runs/costs.jsonl` row, its times on 2026-10-01."""
    row = {"session": "s", "role": role, "model": "m", "task": task, "round": rnd}
    if started:
        row.update(started=f"2026-10-01T{started}:00Z", ended=f"2026-10-01T{ended}:00Z")
    return json.dumps(row) + "\n"


def _at(hm: str):
    from datetime import UTC, datetime

    return datetime.fromisoformat(f"2026-10-01T{hm}:00").replace(tzinfo=UTC)


def _branch(files: dict):
    """`show` and `listing` over a change folder's `files`, as close's `_branch_files()` gives."""

    def show(rel: str) -> str | None:
        return files.get(rel)

    def listing(rel: str) -> str:
        return "\n".join(k for k in sorted(files) if k.startswith(f"{rel}/"))

    return show, listing


def test_decide_waits_are_the_gaps_before_an_answered_run() -> None:
    """343 R3: each `decided`, `direct` or `reask` row's wait runs from the latest `ended` among the
    rows that started before it to its own `started`; the first row, one whose wait has no length,
    and one with no times give nothing, and no other task gives a wait."""
    records = _load("factory_records_decide", RECORDS_PY)
    costs = "".join([
        _cost("reask", "builder", "09:00", "09:05", 1),      # the first row: nothing before it
        _cost("build", "builder", "10:00", "10:20", 1),
        _cost("review", "code", "10:25", "10:40", 1),
        _cost("approve", "approver", "10:30", "10:35", 1),   # ends before the reviewer
        _cost("decided", "builder", "11:00", "11:10", 1),    # waits 10:40 to 11:00
        _cost("review", "code", "11:10", "11:20", 2),
        _cost("direct", "builder", "11:20", "11:30", 2),     # starts as the reviewer ends
        _cost("rework", "builder", "11:50", "12:00", 2),     # not an answer's run
        _cost("reask", "approver", "12:30", "12:35", 2),     # waits 12:00 to 12:30
        _cost("decided", "builder", None, None, 2),          # no times
    ])  # fmt: skip
    show, listing = _branch({"runs/costs.jsonl": costs})
    got = records.idle_waits(show, listing, _at("12:40"))
    assert got["decide"] == [(_at("10:40"), _at("11:00")), (_at("12:00"), _at("12:30"))]
    assert (got["gate"], got["slot"]) == (0.0, 0.0)
    empty = records.idle_waits(*_branch({}), _at("12:40"))
    assert empty == {"decide": [], "gate": 0.0, "slot": 0.0, "pool": [], "memory": []}


def test_round_gates_count_only_rounds_up_to_ready() -> None:
    """343 R3: `gate` and `slot` sum every attempt's `Seconds:` and `Waited:` in the round gate
    files of rounds up to the highest `round` of an approver row ended by `ready`; a later round,
    a landing's gate and the hand gate count nothing, nor does an attempt without the line."""
    records = _load("factory_records_round_gates", RECORDS_PY)
    costs = "".join([
        _cost("approve", "approver", "10:30", "10:35", 1),
        _cost("approve", "approver", "11:30", "11:40", 2),
        _cost("approve", "approver", "12:20", "12:30", 3),   # after ready
        _cost("build", "builder", "11:00", "11:20", 5),      # not an approver's
        _cost("land", "approver", "12:40", "12:45", None),   # a landing's, no round
    ])  # fmt: skip

    def gate(*attempts: str) -> str:
        return "# Gate\n" + "".join(
            f"\n## Attempt {i}\n\nVerdict: PASS\n{a}" for i, a in enumerate(attempts, 1)
        )

    files = {
        "runs/costs.jsonl": costs,
        "build/round-1.gate.md": gate("Seconds: 120\nWaited: 60\n", "Seconds: 30\n"),
        "build/round-2.gate.md": gate("Seconds: 60\n", "Exit: 1\n"),
        "build/round-3.gate.md": gate("Seconds: 600\nWaited: 600\n"),
        "build/round-5.gate.md": gate("Seconds: 700\n"),
        "build/land-1.gate.md": gate("Seconds: 999\nWaited: 999\n"),
        "build/gate.md": gate("Seconds: 50\nWaited: 50\n"),
        "build/round-2.md": "Seconds: 400\n",
    }
    got = records.idle_waits(*_branch(files), _at("11:40"))
    assert (got["gate"], got["slot"]) == (210.0, 60.0)
    # Ready before any approver row ended: no round, no gate.
    got = records.idle_waits(*_branch(files), _at("10:00"))
    assert (got["gate"], got["slot"]) == (0.0, 0.0)


def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:
    """465 R8: core's `unbuilt()` reads a look answered `fix:` as `factory.py`'s
    `unbuilt_answers()` does, before and after the patch round that builds it, with the records
    ledger and without."""
    import test_factory_decisions as decisions
    from factory_helpers import factory

    records = _load("factory_records_look_fix_pin", RECORDS_PY)
    root, folder = decisions._look_fix_fixture(tmp_path, capsys)
    ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    assert [u["id"] for u in records.unbuilt(folder)] == ["D1"]
    decisions._patch_done(root, folder, 1, "Patched.\n- BUILT: D1: widened\n")
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder) == []


def test_core_reads_a_slow_gate_step_as_the_factory_does(tmp_path, capsys) -> None:
    """483: core's `unbuilt()` reads a `Before the slow gate:` line answered `done` or `not needed`
    as no answer the build doesn't follow, as `factory.py`'s `unbuilt_answers()` does, and one in
    the person's own words as changed, with the records ledger and without; the prefix and the
    options are copies pinned to the factory's by name."""
    import test_factory_decisions as decisions
    from factory_helpers import factory

    records = _load("factory_records_slow_gate_pin", RECORDS_PY)
    root, folder = decisions._slow_gate_fixture(tmp_path, capsys)
    ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    assert [u["id"] for u in records.unbuilt(folder)] == ["D1", "D4"]
    assert records.BEFORE_BUILD_TEXT == factory.BEFORE_BUILD_TEXT
    assert records.BEFORE_BUILD_ANSWERS == factory.BEFORE_BUILD_ANSWERS


def test_answer_tasks_are_the_factorys() -> None:
    """343 R3: every task core reads as a run started by an answer is one of `factory.py`'s."""
    records = _load("factory_records_answer_tasks", RECORDS_PY)
    factory = _load("factory_answer_tasks_theirs", FACTORY_PY)
    assert records.ANSWER_TASKS == ("decided", "direct", "reask")
    assert set(records.ANSWER_TASKS) <= set(factory.TASKS), factory.TASKS


def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:
    """456 R4: `factory_records.unbuilt()` reads the R1, R2 and R28 fixtures as `factory.py`'s
    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
    done patch round counts, erring towards Needs you; `patch_reading()` agrees with
    `patch_state()`, and with no ledger reads no patch round; and `unfenced_lines()` is the
    factory's on every fence case."""
    import test_factory_decisions as decisions
    from factory_helpers import factory

    records = _load("factory_records_unbuilt_pin", RECORDS_PY)
    root, folder = decisions._unbuilt_fixture(tmp_path / "r1")
    ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    without = {u["id"] for u in records.unbuilt(folder)}
    # No ledger: no directed or answered record (D6, D18) nor a done patch round (D9) counts.
    assert without - {u["id"] for u in factory.unbuilt_answers(root, folder)} == {"D6", "D9", "D18"}

    # R28: a BUILT line after the raise in its own round's report, read alike, ledger or none.
    root, folder = decisions._raised_and_built_fixture(tmp_path / "r28")
    ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    assert records.unbuilt(folder) == factory.unbuilt_answers(root, folder)
    assert [u["id"] for u in records.unbuilt(folder)] == ["D2", "D3", "D4", "D5"]

    decisions.test_a_run_from_before_built_lines_reads_its_loop_answers_built(
        tmp_path / "r2", capsys, monkeypatch
    )
    folder = tmp_path / "r2" / "repo" / ".sdlc" / "work" / decisions.NAME
    root = folder.parents[2]
    ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    assert [u["id"] for u in records.unbuilt(folder, ledger)] == ["D3"]

    ask = factory.patch_path(folder, 1, "ask")
    ask.write_text("ANSWER: D3\n", encoding="utf-8", newline="\n")
    assert records.patch_reading(folder, ledger) is factory.patch_state(root, folder) is None
    factory._vouch(root, folder, ask, "ANSWER: D3\n")
    assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
    assert factory.patch_state(root, folder)["state"] == "running"
    assert records.patch_reading(folder) is None, "no ledger: no patch round counts"
    stop = factory.patch_path(folder, 1, "stop")
    stop.write_text("WHY: red\n", encoding="utf-8", newline="\n")
    factory._vouch(root, folder, stop, "WHY: red\n")
    assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
    assert factory.patch_state(root, folder) == {"round": 1, "state": "stopped", "why": "red"}

    cases = ["a\n```\nb\n```\nc", "~~~~\nx\n~~~\ny\n~~~~\nz", "```text\nnever closed", "``` `x`\nk"]
    for text in cases:
        assert list(records.unfenced_lines(text)) == list(factory.unfenced_lines(text)), text
