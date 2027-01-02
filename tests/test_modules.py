"""153: close, the push and the main lock live in `scripts/closing.py`, a change's, a release's and
a record's landing through a pull request in `scripts/land_change.py` (726),
`scripts/land_release.py` and `scripts/land_record.py` (690), and the factory's landing in
`plugins/factory/scripts/landing.py`, each loaded by path and bound to a live view of its script's
names, so `[review] sensitive` can name them and a change elsewhere in either script stays light.
These read source: where the code lives, where the line between script and module falls, and
that neither module does anything while it loads."""

from __future__ import annotations

import ast
import functools
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.portable

ROOT = Path(__file__).resolve().parents[1]
SDLC_PY = ROOT / "scripts" / "sdlc.py"
CLOSING_PY = ROOT / "scripts" / "closing.py"
LAND_CHANGE_PY = ROOT / "scripts" / "land_change.py"
LAND_RELEASE_PY = ROOT / "scripts" / "land_release.py"
LAND_RECORD_PY = ROOT / "scripts" / "land_record.py"
UPDATES_PY = ROOT / "scripts" / "updates.py"
CI_READING_PY = ROOT / "scripts" / "ci_reading.py"
PR_READING_PY = ROOT / "scripts" / "pr_reading.py"
UPSTREAM_PY = ROOT / "scripts" / "upstream.py"
PULL_REVIEW_PY = ROOT / "scripts" / "pull_review.py"
REGISTER_FILE_PY = ROOT / "scripts" / "register_file.py"
REGISTER_GITHUB_PY = ROOT / "scripts" / "register_github.py"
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
ROUND_EDITS_PY = ROOT / "plugins" / "factory" / "scripts" / "round_edits.py"
TUNING_PY = ROOT / "plugins" / "factory" / "scripts" / "tuning.py"
TRIAL_PY = ROOT / "plugins" / "factory" / "scripts" / "trial.py"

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
    # 554: a drop's way where changes land through a pull request.
    "_drops_apart",
    "drop_clause",
    # 535: what `checkout` asks of close: the remote, and the record of a proposal made elsewhere.
    "_ask_remote",
    "proposed_entry",
    "adopt_proposal",
    # 681: the pull of the base from the remote's, which `new`, `base` and `resolve` make first.
    "pull_base",
    # 685: a local landing's reading of the remote's base, which release makes too.
    "landing_pull",
    # 792 R13, R14: the fixed bugs a change's `Close` commit records as unknown.
    "unknown_fixes",
}

# 527: a change's landing through a pull request, and (682) its direct landing; `pr-check`'s
# reading of what a repo needs first. In its own module since 726.
LAND_CHANGE_NAMES = {"_close_pr", "cmd_pr_check", "_land_direct", "_push_direct", "_propose"}
# 534: a release's own ending through a pull request, in its own module since 690.
LAND_RELEASE_NAMES = {"_ReleasePr", "_release_pr", "_leave_proposal"}
# 554: a retrospective's, a setup refresh's or a register move's commit through a pull request;
# 589: a register move's question, in a record's words. In its own module since 690.
LAND_RECORD_NAMES = {"_RecordPr", "_record_pr", "_leave_record", "_record_clause"}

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

# 536: what GitHub says of a proposed change's pull request.
PR_READING_NAMES = {
    "reader", "asked", "load", "newest", "due", "refresh", "shown", "for_status", "_at", "_ask",
    "_unknown", "PR_CACHE", "PR_EVERY", "PR_TIMEOUT", "PR_LIMIT", "PR_STATES", "LISTING",
    "WHY_MAX", "UNREAD",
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

# 537 R24: a teammate's pull request, reviewed; `cli_review_pr` and `cli_post_review` (722) stay
# in `sdlc.py`.
PULL_REVIEW_NAMES = {
    "review_read", "review_render", "review_post", "review_clear",
    "_runs_here", "_workspace", "_gather", "_passes", "_inert", "_write_tree", "_write_diff",
    "_changed", "_unquoted", "_new_lines", "_sections", "_finding", "_read_draft", "_placed",
    "_review_question", "_rendered", "_record", "_write_record", "_posted", "_moved",
    "REVIEW_DIR", "REVIEW_REFS", "REVIEW_RECORD", "REVIEW_MARKER", "REVIEW_NEEDS", "VERDICTS",
}  # fmt: skip

# 553: the register kept as a file, one backend of `sdlc.register_of()`: its four calls.
REGISTER_FILE_NAMES = {"read", "plan", "write", "files", "plan_text"}
# 558: the register kept as GitHub issues, its second backend: the four calls, and what core
# asks of the issues alone; 585: what it asks of an issue someone filed that a change took.
REGISTER_GITHUB_NAMES = {
    "read", "plan", "write", "files", "fresh", "cached", "view", "render", "problems",
    "holder_of", "notes_of", "ids_used", "sends", "post_notes", "post_verdict", "verdicts",
    "verdict_comment", "entry_comment", "retired_comment", "seed_body", "nits_body",
    "labels_of", "status_line", "adopt", "seed_of", "give_back", "REGISTER_CACHE",
    "REGISTER_SENDS", "REGISTER_EVERY", "ENTRY_CAP", "return_body", "filed_by_someone",
    "FILED_MARK", "move_plan", "moving",
}  # fmt: skip

# The modules bound to `sdlc.py`, each of whose `sdlc.<name>` calls counts as the script's own for
# every other one's line.
SDLC_BOUND = {
    "retro": ROOT / "scripts" / "retro.py",
    "board": ROOT / "scripts" / "board.py",
    "closing": CLOSING_PY,
    "land_change": LAND_CHANGE_PY,
    "land_release": LAND_RELEASE_PY,
    "land_record": LAND_RECORD_PY,
    "updates": UPDATES_PY,
    "ci_reading": CI_READING_PY,
    "pr_reading": PR_READING_PY,
    "upstream": UPSTREAM_PY,
    "pull_review": PULL_REVIEW_PY,
    "register_file": REGISTER_FILE_PY,
    "register_github": REGISTER_GITHUB_PY,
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
    # 529 R15: a check's own limit in the landing's words, which the approver's prompt gives too.
    "limit_said",
    # 308 R7: the landing's acceptance checks cleared before ready, beside `_accept_state()`.
    "cmd_precheck",
    # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.
    "_unlanded",
    # 515 R1, R2, R4: the one reader of a checkout's untracked paths outside a folder, the
    # landing's and the build gate's, and the landing's `git status` reading the gate gives it.
    "untracked_outside",
    "_status_entries",
    # 456 R9, R10, R21: what the patch round reads of a landing: the kept lines it is offered, a
    # fix a landing from before it carried and that fix's words.
    "kept_at_landing",
    "carried_fix",
    "read_fix_words",
    # 560: the acceptance checks' read-only list, its split and its path rule, which `command-run`'s
    # `slot_free()` judges a read by; they stay beside the landing that runs checks unattended.
    "read_only_command",
    "_simple_commands",
    "_path_refusal",
    # 581 R9: `land --patched`, a train round amended into the landing commit.
    "cmd_land_patched",
    # 708 R2: whether a landing's pull requests' named checks are its gate, which `gate --land`
    # asks before it picks the command to run.
    "pr_gated",
    # 792 R2: a landed change's close, stopped part way, run again.
    "_finish_landed",
    # 792 R1 (D2): whether the base still holds a landed change's `Close`, read by both halves.
    "close_gone",
    "close_back",
}

# 500 R2: the train: its command, state, reading, tip gate and build, ejection, run loop and
# resolve, every entry `landing.py` held for them before 500, and the names the spec adds.
TRAIN_NAMES = {
    "cmd_train",
    # 792 R1, R6: the landed members whose close is unfinished, which the reading and `--stop` read.
    "_unfinished",
    # 780: what a resolution drops from the register, read once the builder's resolve was gone.
    "frontmatter_ids",
    # 596: the marshal's prompt, which `agent --task marshal` sends.
    "marshal_prompt",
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
    # 594: the scan apart, the change folders and the files the landing pushes, which `gate
    # --land` words apart.
    "leak_scan",
    # 564 R3, R9: what a bisected prefix runs in `check`'s place, which `gate --land` asks too, and
    # the one rule of which train gates cover a change, which the landing's readers ask.
    "bisect_for",
    "covers",
    # 500 R2: what the spec adds by name: the state's write, the tip's build, the loop's body and
    # its stop after a deploy, and resolve's replay; the put-back's tip rule is `run_records.py`'s
    # alone (495).
    "write_train",
    "build_due",
    "_train_build",
    "_run_steps",
    "_deploy_stop",
    "deploy_said",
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
    # 581 R6, R8, R9: the build a train round's reviewer read, which `agent` records as its reply
    # is written, and a done round's record, which the landing's kept lines are answered by.
    "review_build", "record_review_build", "done_record",
}  # fmt: skip

# 500 R5: the round's neighbours that stay in `factory.py`: the record readers `run_records.py`'s
# copies are pinned to and the gate reads, the worktree's tree, the round's config and gate
# command, and the two adapters.
PATCH_STAYS = {
    "patch_path", "patch_rounds", "read_patch_ask", "patch_asks", "patch_state", "done_patches",
    "worktree_tree", "_patch_cfg", "_patch_command",
    "cli_patch", "cli_patch_verdicts",
}  # fmt: skip
# 500 R5: the patch round's landing commit, which stays in `landing.py` beside the other commits.
PATCH_LANDING_STAYS = {
    "_amend_patch", "_write_amended", "_patch_plan", "_patch_item", "_patched_line",
}  # fmt: skip

# 814 R1: the one reading of which patch round made each edit, moved from `landing.py`, with the
# end-tree reader and a round's own paths for the train's pair, and the helpers only they call.
ROUND_EDITS_NAMES = {
    "round_owners", "put_back_owners", "unmade_edits", "_landed_put_back", "_tree_paths",
    "_gone_unmade", "_end_tree", "round_paths", "_rounds_made", "_own_paths",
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
    "hold_causes",
    "run_step",
    "run_loop",
    "summary",
    "write_summary",
}

# 292 R1: the evidence record: the session's calls read from its stream, the record `agent`
# writes, its redaction, and `evidence_problems()`'s one judgement of it (642: the record alone).
EVIDENCE_NAMES = {
    "EVIDENCE", "EXIT_RE", "RUNS_THE_CHANGE", "EVIDENCE_ROLES", "UNRECORDED",
    "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",
    "REPLY_RE", "RECORD_EXIT_RE", "redacted_calls", "_record_evidence", "_note_unrecorded",
    "unrecorded",
    "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
    "write_evidence_record", "HEREDOC_RE", "_heredoc_end", "command_parts",
    "EVIDENCE_NO_RECORD", "RAN_NOTHING", "REFUSED_BEFORE_RUN", "NOT_EXECUTED", "_refused",
    "_not_executed", "evidence_problems", "_judged",
    "EXIT_CODE_RE", "ECHO_EXIT_RE", "_result_text", "session_calls", "_read_result",
    # 607: a pipe's stage exits, captured and kept in the record.
    "stage_key", "CAPTURE_PROBE", "TRAP_RE", "READING_RE", "capture_joiner", "STAGE_LINE_RE",
    "_agrees", "staged_calls", "STAGES_FIELD", "RECORD_STAGES_RE", "COMPOUND_WORDS",
    "_final_start", "_compound",
}  # fmt: skip

# 293 R1: the park (the host's busy answer, the record and its two moves) and readiness.
PARKING_NAMES = {
    "_park", "busy_of", "busy_line", "park_fields", "park_text",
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
    "waits_on", "dep_states", "_change_trees", "_being_landed", "change_texts",
    "named_paths", "named_symbols", "symbol_spans", "_md_spans", "_string_after", "_code_spans",
    "_hunks", "overlap_of", "_names_span", "_tracked",
    "held_record", "held_question", "wait_text", "_measure_text",
    "wait_lines", "held_lines",
    "release_state", "spend_hold", "hold_release", "_pause", "hold_wait", "cmd_hold",
    "set_depends", "_id_key",
}  # fmt: skip

# 338 R3: the hold's neighbours that stay in `factory.py`, each called from outside the seam.
HOLD_STAYS = {
    "cli_hold", "depends_ids", "cmd_start", "_start_out", "run_digest", "build_preview",
}  # fmt: skip

# 491 R1: the machine's pool: the budget, the gate queue and its slots, the holds, the fit, and
# the memory and CPU readings. The weights, the slot picks and the ticket, urgent and hold readers
# are `run_records.py`'s alone, which the pool reads as `factory.run_records.<name>` (495).
MACHINE_NAMES = {
    "_machine", "machine_of",
    "gate_dependents", "_take_ticket", "_drop_ticket", "_drop_pair", "_live_tickets",
    "gate_queue_at", "_take_place", "_slots_text", "_use_text", "_place_line", "machine_slots",
    "_note_cause", "_note_ticket", "_take_hold", "_clear_dead_holds",
    "_append_wait", "_children_usage", "_use_start", "_use_end", "_append_history",
    "_history_rows",
    "usable_cores", "machine_share", "held_weight", "_row_cores", "measured_cores", "fit_weight",
    "_read_cpu", "_reserved_cores", "_waiting_cores",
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

# 171 R7: `verdicts` and the records it writes stay; their readers are `run_records.py`'s (495).
VERDICTS_NAMES = {
    "cmd_verdicts",
    "cli_verdicts",
    "stop_text",
    "early_lines",
    "step_text",
    "_record_step",
}

# 616 R19: the settings beside what the runs show: the window, `few`, which keys can lighten a
# review, and the one entry `factory.py` calls.
TUNING_NAMES = {"tune", "TUNE_WINDOW", "TUNE_FEW", "LIGHTENS_REVIEW"}

# 769 R21: the `/code-review` trial, kept apart to be taken out whole: its rule and identity, the
# key, the take-in, the round's models and hooks, the scratch and the session, the reader of the
# reply, the pooling and marks, and the report, result and sample `factory.py trial` prints.
TRIAL_NAMES = {
    "TRIAL_CHANGES", "TRIAL_SPEND", "TRIAL_KEEP_AT", "TRIAL_SAMPLE", "TRIAL_DISAGREE",
    "TRIAL_MODELS", "TRIAL_EFFORT", "IDENTITY", "setting", "config_warnings", "take_in",
    "session_model", "in_run", "scratch", "run_code_review", "read_code_review", "pool",
    "pool_round", "marked", "hold_round", "missing", "carried", "arbiter_denies", "records",
    "standing", "report", "result", "sample", "taken", "config_field", "run_field", "extra_runs",
    "eye_lines", "question_clause", "arbiter_part", "cost_tag", "report_text",
}  # fmt: skip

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
    "round_edits": ROUND_EDITS_PY,
    "tuning": TUNING_PY,
    "trial": TRIAL_PY,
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
    "round_edits": ROUND_EDITS_NAMES,
    "tuning": TUNING_NAMES,
    "trial": TRIAL_NAMES,
}


def _factory_beside(name: str) -> list[Path]:
    """The modules bound to `factory.py` but `name`."""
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
        SDLC_PY,
        LAND_CHANGE_PY,
        "land_change",
        "sdlc",
        LAND_CHANGE_NAMES,
        _beside("land_change"),
        id="land_change",
    ),
    pytest.param(
        SDLC_PY,
        LAND_RELEASE_PY,
        "land_release",
        "sdlc",
        LAND_RELEASE_NAMES,
        _beside("land_release"),
        id="land_release",
    ),
    pytest.param(
        SDLC_PY,
        LAND_RECORD_PY,
        "land_record",
        "sdlc",
        LAND_RECORD_NAMES,
        _beside("land_record"),
        id="land_record",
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
        SDLC_PY,
        PR_READING_PY,
        "pr_reading",
        "sdlc",
        PR_READING_NAMES,
        _beside("pr_reading"),
        id="pr_reading",
    ),
    pytest.param(
        SDLC_PY, UPSTREAM_PY, "upstream", "sdlc", UPSTREAM_NAMES, _beside("upstream"), id="upstream"
    ),
    pytest.param(
        SDLC_PY,
        PULL_REVIEW_PY,
        "pull_review",
        "sdlc",
        PULL_REVIEW_NAMES,
        _beside("pull_review"),
        id="pull_review",
    ),
    pytest.param(
        SDLC_PY,
        REGISTER_FILE_PY,
        "register_file",
        "sdlc",
        REGISTER_FILE_NAMES,
        _beside("register_file"),
        id="register_file",
    ),
    pytest.param(
        SDLC_PY,
        REGISTER_GITHUB_PY,
        "register_github",
        "sdlc",
        REGISTER_GITHUB_NAMES,
        _beside("register_github"),
        id="register_github",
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
    """The parsed source of the file at `path`, parsed once per process and the same object on
    every call (670 R10): read-only, so a test that would edit a node edits a copy."""
    return _parsed(Path(path).resolve())


@functools.cache
def _parsed(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"))


@functools.cache
def _lines(path: Path) -> list[str]:
    """The file at `path`, split into its lines once."""
    return Path(path).read_text(encoding="utf-8").splitlines(keepends=True)


@functools.cache
def _reach(path: Path, via: str) -> frozenset[str]:
    """`_reached()` of the file at `path`, once per `(path, via)`."""
    return frozenset(_reached(_tree(path), via))


@functools.cache
def _top_named(path: Path) -> tuple[tuple[ast.AST, frozenset[str]], ...]:
    """Each top-level statement of the file at `path` with the bare names it holds."""
    return tuple((node, frozenset(_named(node))) for node in _tree(path).body)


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
        pytest.param(SDLC_PY, LAND_CHANGE_PY, LAND_CHANGE_NAMES, id="land_change"),
        pytest.param(SDLC_PY, LAND_RELEASE_PY, LAND_RELEASE_NAMES, id="land_release"),
        pytest.param(SDLC_PY, LAND_RECORD_PY, LAND_RECORD_NAMES, id="land_record"),
        pytest.param(SDLC_PY, UPDATES_PY, UPDATES_NAMES, id="updates"),
        pytest.param(SDLC_PY, CI_READING_PY, CI_READING_NAMES, id="ci_reading"),
        pytest.param(SDLC_PY, PR_READING_PY, PR_READING_NAMES, id="pr_reading"),
        pytest.param(SDLC_PY, UPSTREAM_PY, UPSTREAM_NAMES, id="upstream"),
        pytest.param(SDLC_PY, PULL_REVIEW_PY, PULL_REVIEW_NAMES, id="pull_review"),
        pytest.param(SDLC_PY, REGISTER_FILE_PY, REGISTER_FILE_NAMES, id="register_file"),
        pytest.param(SDLC_PY, REGISTER_GITHUB_PY, REGISTER_GITHUB_NAMES, id="register_github"),
        pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),
        pytest.param(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES, id="run_state"),
        pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
        pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
        pytest.param(FACTORY_PY, MACHINE_PY, MACHINE_NAMES, id="machine_pool"),
        pytest.param(FACTORY_PY, TRAIN_PY, TRAIN_NAMES, id="train"),
        pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),
        pytest.param(FACTORY_PY, ROUND_EDITS_PY, ROUND_EDITS_NAMES, id="round_edits"),
        pytest.param(FACTORY_PY, TUNING_PY, TUNING_NAMES, id="tuning"),
        pytest.param(FACTORY_PY, TRIAL_PY, TRIAL_NAMES, id="trial"),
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


GITHUB_PY = ROOT / "scripts" / "trackers" / "github.py"


def test_the_landed_close_readers_live_where_their_callers_share_them() -> None:
    """792: `close_on_trunk()`, which `status` and close's `unknown_fixes()` both read, stays in
    `sdlc.py`, reached from `closing.py` as `sdlc.close_on_trunk`; `_labels_held()` is the GitHub
    tracker's own, beside the `_managed()` and `_wanted()` it compares."""
    assert "close_on_trunk" in _defined(_tree(SDLC_PY))
    assert "close_on_trunk" not in _defined(_tree(CLOSING_PY))
    assert "close_on_trunk" in _reached(_tree(CLOSING_PY), "sdlc")
    tracker = next(n for n in _tree(GITHUB_PY).body if isinstance(n, ast.ClassDef))
    held = {n.name for n in tracker.body if isinstance(n, ast.FunctionDef)}
    assert {"_labels_held", "_managed", "_wanted"} <= held, held


def test_nearly_ready_is_one_rule_in_factory() -> None:
    """614 R16: the rule for a building change nearly ready lives in `factory.py` alone, as
    `nearly_ready()`, which autopilot's `landing_due()` and the handback both call: autopilot keeps
    no `near()` of its own."""
    assert "nearly_ready" in _defined(_tree(FACTORY_PY))
    assert not {"near", "nearly_ready"} & _defined(_tree(AUTOPILOT_PY))
    assert "factory.nearly_ready(" in AUTOPILOT_PY.read_text(encoding="utf-8")
    assert _tree(FACTORY_PY) is _tree(FACTORY_PY), "670 R10: each script parsed once"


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


def test_the_pr_reading_docstring_holds_the_rules() -> None:
    """536: `pr_reading.py`'s docstring is the pull request reading's contract."""
    doc = _module_doc(PR_READING_PY)
    rules = ("sdlc-pull-requests.json", "proposal()", "unknown", "PR_EVERY", "PR_TIMEOUT",
             "never reads a reading made here", "The board writes nothing")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"pr_reading.py's docstring lacks {missing}"


def test_the_upstream_docstring_holds_the_rules() -> None:
    """312 R11: `upstream.py`'s docstring is upstream bugs' contract."""
    doc = _module_doc(UPSTREAM_PY)
    rules = ("sdlc-upstream-input.md", "sdlc-upstream.json", "sdlc:host-bug:", "allowlist",
             "--render", "--send", "recorded_issues()")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"upstream.py's docstring lacks {missing}"


def test_the_pull_review_docstring_holds_the_rules() -> None:
    """537 R24: `pull_review.py`'s docstring is the contract for reviewing a pull request."""
    doc = _module_doc(PULL_REVIEW_PY)
    rules = ("sdlc-review/<n>/", "sdlc-reviews.json", "refs/sdlc/review/", "sdlc:review:",
             "--render", "post-review <n> --key <key>", "--clear", "An approval is never proposed",
             "`cli_review_pr` and `cli_post_review`")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"pull_review.py's docstring lacks {missing}"


def test_the_register_file_docstring_holds_the_rules() -> None:
    """553: `register_file.py`'s docstring is the contract a second backend keeps."""
    doc = _module_doc(REGISTER_FILE_PY)
    rules = ("register_of()", "`read(root, at=None)`", "`write(home, plan)`", "`files(plan)`",
             "`plan(home, edits, at=None, landing=False)`", "sibling")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"register_file.py's docstring lacks {missing}"


def test_the_register_github_docstring_holds_the_rules() -> None:
    """558: `register_github.py`'s docstring is the issues register's contract."""
    doc = _module_doc(REGISTER_GITHUB_PY)
    rules = ("sdlc-register.json", "sdlc-register-sends.json", "REGISTER_EVERY", "<!-- sdlc:entry:",
             "untrusted", "`files(plan)`", "copy_only", "sending")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"register_github.py's docstring lacks {missing}"


@pytest.mark.parametrize(
    "path, rules",
    [
        pytest.param(LAND_CHANGE_PY, ("_close_pr()", "sdlc.closing.<name>",
                                      "[review] sensitive"), id="land_change"),
        pytest.param(LAND_RELEASE_PY, ("_release_pr()", "sdlc.closing.<name>",
                                       "[review] sensitive"), id="land_release"),
        pytest.param(LAND_RECORD_PY, ("_record_pr()", "sdlc.closing.<name>",
                                      "[review] sensitive"), id="land_record"),
    ],
)  # fmt: skip
def test_the_landing_modules_docstrings_hold_their_rules(path: Path, rules: tuple) -> None:
    """690: each landing module's docstring names its entry, which `closing.py`'s docstring holds
    to the one contract, and how it reaches what close shares."""
    doc = _module_doc(path)
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"{path.name}'s docstring lacks {missing}"
    shared = _module_doc(CLOSING_PY)
    assert "an entry takes its holder" in shared, "closing.py's docstring states the contract"


# 553 R12: what else in `scripts/` names the register's file, and why it may. None opens it.
HISTORY = "reads what a commit held, which stays a file whatever the backend"
NAMES_IT = "names the path in a message or a report"
LEAVES_OUT = "leaves the path out of what it counts"
MOVES_IT = "reads the base branch's file to move it to issues, and its one commit removes it (589)"
NAMES_THE_REGISTER = {
    ("sdlc.py", "INBOX"): "the file's name itself",
    ("sdlc.py", "DOC_TEMPLATES"): "the name of the template a new register starts from",
    ("sdlc.py", "register_path"): "the path itself, which the backend and the messages read",
    ("sdlc.py", "cmd_config"): "`config`'s `work.register` key",
    ("sdlc.py", "load_change"): NAMES_IT,
    ("sdlc.py", "analyze"): NAMES_IT,
    ("sdlc.py", "leftover_register"): NAMES_IT,
    ("sdlc.py", "_nits_report"): NAMES_IT,
    ("sdlc.py", "cmd_bugs"): NAMES_IT,
    ("sdlc.py", "cmd_ship"): NAMES_IT,
    ("sdlc.py", "recorded_issues"): NAMES_IT,
    ("sdlc.py", "cmd_ship_question"): NAMES_IT,
    ("sdlc.py", "cmd_register_move"): MOVES_IT,
    ("sdlc.py", "_move_record"): MOVES_IT,
    ("sdlc.py", "next_entry_ids"): HISTORY,
    ("sdlc.py", "retired_entries"): HISTORY,
    ("closing.py", "fix_trailers"): HISTORY,
    ("land_record.py", "_replayed_register"): HISTORY,
    ("land_change.py", "cmd_pr_check"): "asks only whether a first setup finds the file there, to "
    "judge the backend its yes would write, and never opens it (603)",
    ("retro.py", "_register_at"): HISTORY,
    ("retro.py", "_seed_follow"): HISTORY,
    ("retro.py", "_restored"): HISTORY,
    ("retro.py", "_bug_texts_at"): HISTORY,
    ("retro.py", "_file_register"): HISTORY,
    ("retro.py", "_is_process"): LEAVES_OUT,
    ("retro.py", "_rework"): LEAVES_OUT,
    ("retro.py", "_spend"): LEAVES_OUT,
    ("retro.py", "_skip"): LEAVES_OUT,
}


def _names_the_register(tree: ast.Module) -> set[str]:
    """Each top-level function, class or assignment in `tree` whose code, docstrings aside,
    holds `INBOX`, `register_path` or a string with `inbox.md` in it."""
    found = set()
    for top in tree.body:
        prose = {
            id(node.body[0].value)
            for node in ast.walk(top)
            if isinstance(node, ast.FunctionDef | ast.ClassDef)
            and isinstance(node.body[0], ast.Expr)
        }
        for node in ast.walk(top):
            said = getattr(node, "id", None) or getattr(node, "attr", None)
            if isinstance(node, ast.Constant) and id(node) not in prose:
                said = "INBOX" if "inbox.md" in str(node.value) else None
            if said in ("INBOX", "register_path"):
                found.add(getattr(top, "name", None) or ast.unparse(top.targets[0]))
    return found


def test_only_the_backend_opens_the_register_s_file() -> None:
    """553 R12: `register_file.py` alone reads or writes the current register's file; everything
    else in `scripts/` that names it is listed with its reason."""
    found = {
        (path.name, name)
        for path in sorted((ROOT / "scripts").rglob("*.py"))
        if path != REGISTER_FILE_PY
        for name in _names_the_register(_tree(path))
    }
    assert not found - set(NAMES_THE_REGISTER), (
        f"read and write the register through `register_of()`: {found - set(NAMES_THE_REGISTER)}"
    )
    assert not set(NAMES_THE_REGISTER) - found, "listed and no longer naming it"
    planted = 'def peek(root):\n    return (root / ".sdlc/work/inbox.md").read_text()\n'
    assert _names_the_register(ast.parse(planted)) == {"peek"}, "the control"


def test_the_docs_point_to_the_new_modules() -> None:
    """312 R12: CONTRIBUTING.md's Layout has a row for each module, and AGENTS.md names none of
    their functions but those `sdlc.py` calls into (695: AGENTS.md no longer lists the modules,
    and every module in `scripts/` has its Layout row, so a new one is on the map there)."""
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    script = _tree(SDLC_PY)
    layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
    for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
                         ("pr_reading", PR_READING_PY), ("upstream", UPSTREAM_PY),
                         ("pull_review", PULL_REVIEW_PY),
                         ("register_file", REGISTER_FILE_PY),
                         ("register_github", REGISTER_GITHUB_PY)):  # fmt: skip
        assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"
        functions = set(_functions(_tree(path))) - _reached(script, modvar)
        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", agents))
        assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"
    rowless = [
        p.name for p in sorted((ROOT / "scripts").glob("*.py"))
        if f"| `scripts/{p.name}` |" not in layout
    ]  # fmt: skip
    assert not rowless, f"CONTRIBUTING.md's Layout has no row for {rowless}"


# The files a landing's code lives in, each held to the 100-line cap (690).
LANDING_WAYS = (CLOSING_PY, LAND_CHANGE_PY, LAND_RELEASE_PY, LAND_RECORD_PY)


def _too_long(tree: ast.Module) -> dict[str, int]:
    """Each top-level function of `tree` over 100 lines, with its length."""
    return {
        name: node.end_lineno - node.lineno + 1
        for name, node in _functions(tree).items()
        if node.end_lineno - node.lineno + 1 > 100
    }


def test_the_docs_point_to_the_landing_modules() -> None:
    """690: CONTRIBUTING.md's Layout has a row for each landing module (726: `land_change.py`
    too); 695 left the names out of AGENTS.md, whose push rules point at `tests/test_skills.py`,
    which holds the pushers."""
    layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
    for path in (LAND_CHANGE_PY, LAND_RELEASE_PY, LAND_RECORD_PY):
        assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"


def _defined_again(trees: dict[str, ast.Module]) -> set[tuple[str, str]]:
    """Each `(file, name)` a file of `trees` defines that another of them defines too, the
    binding `sdlc` aside."""
    return {
        (name, defined)
        for name, tree in trees.items()
        for other, theirs in trees.items()
        if other != name
        for defined in (_defined(tree) & _defined(theirs)) - {"sdlc"}
    }


def test_no_name_is_defined_twice_across_the_landing_ways() -> None:
    """690: no landing module defines a top-level name `closing.py` or another of them defines
    (726: `land_change.py` too), the binding aside, so no alias keeps an old reach working while
    the code calls another copy; the check is shown to catch one planted in each file first."""
    trees = {path.name: _tree(path) for path in LANDING_WAYS}
    # A name each defines that another of the four does: the record's entry, or close's own.
    plants = {
        "closing.py": "_record_pr",
        "land_change.py": "_push_change",
        "land_release.py": "_main_lock",
        "land_record.py": "_ReleasePr",
    }
    for name, planted in plants.items():
        text = LANDING_WAYS[list(trees).index(name)].read_text(encoding="utf-8")
        seeded = {**trees, name: ast.parse(f"{text}\n{planted} = None\n")}
        assert (name, planted) in _defined_again(seeded), name
    both = _defined_again(trees)
    assert not both, f"defined in two of the landing ways: {sorted(both)}"


def test_close_is_a_sequence_of_named_steps() -> None:
    """172 R1, R2: `cmd_close` is a short run of named steps, with no step nested inside it, and
    no function in `closing.py`, `land_release.py`, `land_record.py` (690) or `land_change.py`
    (726) is long enough to make a review of it a long read; the cap is shown to bite on one
    planted in each first."""
    planted = "\n\ndef big():\n" + "    x = 1\n" * 100
    for path in LANDING_WAYS:
        tree = ast.parse(path.read_text(encoding="utf-8") + planted)
        assert _too_long(tree).get("big") == 101, path.name
    functions = _functions(_tree(CLOSING_PY))
    close = functions["cmd_close"]
    nested = [n.name for n in ast.walk(close) if n is not close and isinstance(n, ast.FunctionDef)]
    assert not nested, f"cmd_close defines {nested}: make each a top-level step"
    body = close.body[1:] if ast.get_docstring(close) else close.body
    lines = body[-1].end_lineno - body[0].lineno + 1
    assert lines <= 40, f"cmd_close's body is {lines} lines, over 40"
    long = {path.name: found for path in LANDING_WAYS if (found := _too_long(_tree(path)))}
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
    or, a record's, in `run_records.py` (495); the module's one top-level assignment is its
    binding."""
    assigned = [
        ast.unparse(node)
        for node in _tree(PATCH_PY).body
        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    ]
    assert assigned == ["factory = None"], assigned


def test_round_edits_defines_no_constant() -> None:
    """814 R1: every constant, regex and record path the reading of a round's edits reads stays in
    `factory.py`, `landing.py` or `run_records.py`; the module's one top-level assignment is its
    binding."""
    assigned = [
        ast.unparse(node)
        for node in _tree(ROUND_EDITS_PY).body
        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    ]
    assert assigned == ["factory = None"], assigned


def test_the_round_edits_docstring_holds_the_rules() -> None:
    """814 R1: `round_edits.py`'s docstring is the reading's contract: its three answers, a running
    round's exception, that a reading that won't read is never clean, and that it only reads."""
    doc = _module_doc(ROUND_EDITS_PY)
    rules = ("owned", "after", "made by none", "still running", "_patch_diff()", "None",
             "never clean", "only reads", "landing.py", "round_owners()",
             "round_paths()")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"round_edits.py's docstring lacks {missing}"


# 814 R13: each function outside `round_edits.py` that reads a patch round's end tree or
# snapshot, or lists the paths between two trees, and why its question isn't which round made an
# edit. Compared both ways with what `_round_readers()` finds.
ROUND_READERS = {
    "patch_round._record_patch_end": "the writer of a round's end records and snapshot",
    "train._set_aside": "the writer of a set-aside round's record, and its undo",
    "patch_round.done_record": "the parser of a done round's record",
    "patch_round._patch_diff": "a running round's build: the worktree as it stands",
    "landing._review_reach": "what a review read (761), not who made it",
    "train._round_diffs": "carries a round's content onto the pre-train commit, naming no owner",
    "patch_round.loop_stop": "the lines a round undid (581 R12 (c))",
    "factory._check_stale": "whether a check's run still stands for a build round's gate (559)",
    "factory.deleted_sides": "what a rebase's modify/delete conflict's kept side changed",
    "train._matching_attempt": "whether a gate attempt's tree is the tree that lands (484 R2)",
}

# What marks a reading of a round's end tree: the record lines' regexes, the lines as a writer
# spells them, and a `done_record()` result's `tree`.
END_TREE_NAMES = {"PATCH_DONE_TREE_RE", "PATCH_STOP_TREE_RE", "PATCH_ASIDE_TREE_RE"}
END_TREE_LINES = ("DONE-TREE: ", "STOP-TREE: ", "ASIDE-TREE: ")


def _reads_round_edits(fn: ast.AST) -> bool:
    """Whether function `fn` reads a patch round's end tree (R13), its snapshot (`patch_path(...,
    "snapshot")`), or the paths between two trees (`diff-tree` with `--name-only`)."""
    names = {n.attr if isinstance(n, ast.Attribute) else n.id
             for n in ast.walk(fn) if isinstance(n, ast.Attribute | ast.Name)}  # fmt: skip
    if names & END_TREE_NAMES:
        return True
    words = [
        n.value for n in ast.walk(fn) if isinstance(n, ast.Constant) and isinstance(n.value, str)
    ]
    if any(w.startswith(END_TREE_LINES) for w in words):
        return True
    if "done_record" in names and "tree" in words:
        return True
    for call in (n for n in ast.walk(fn) if isinstance(n, ast.Call)):
        said = {c.value for c in ast.walk(call) if isinstance(c, ast.Constant)}
        if _call_name(call) == "patch_path" and "snapshot" in said:
            return True
        if {"diff-tree", "--name-only"} <= said:
            return True
    return False


def _round_readers(scripts: dict[str, ast.Module]) -> set[str]:
    """`<module>.<function>` for each top-level function of `scripts` (by module) that
    `_reads_round_edits()`, a nested one counted as its enclosing function's."""
    return {
        f"{module}.{node.name}"
        for module, tree in scripts.items()
        for node in tree.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) and _reads_round_edits(node)
    }


def test_one_module_says_which_round_made_each_edit() -> None:
    """814 R13: no script of the factory but `round_edits.py` works out a round's edits for itself:
    each function that reads a round's end tree or snapshot, or lists the paths between two
    trees, is in `ROUND_READERS` with why its question is another, and every one listed still
    does."""
    scripts = {p.stem: _tree(p) for p in sorted(FACTORY_PY.parent.glob("*.py"))
               if p != ROUND_EDITS_PY}  # fmt: skip
    found = _round_readers(scripts)
    unlisted = sorted(found - set(ROUND_READERS))
    assert not unlisted, f"these work out a round's edits; ask round_edits.py: {unlisted}"
    stale = sorted(set(ROUND_READERS) - found)
    assert not stale, f"these are listed but read no round's edits now: {stale}"
    assert _round_readers({"round_edits": _tree(ROUND_EDITS_PY)}), "the finder finds the reading"


def test_the_round_edits_guard_finds_a_new_reader(tmp_path: Path) -> None:
    """814 R13: a scratch module holding an unlisted function of each kind the guard looks for is
    found, function by function, and a function that reads none is not."""
    sample = tmp_path / "scratch.py"
    sample.write_text(
        "def ends(root, folder, k):\n"
        "    return factory.patch_round.done_record(root, folder, k)['tree']\n"
        "def stopped(line):\n    return factory.PATCH_STOP_TREE_RE.match(line)\n"
        "def snapped(folder, k):\n    return factory.patch_path(folder, k, 'snapshot')\n"
        "def listed(root, a, b):\n"
        "    return factory._git_z(root, 'diff-tree', '-r', '--name-only', '-z', a, b)\n"
        "def other(root):\n    return factory._git_z(root, 'diff-tree', '-r', '-p', 'a', 'b')\n",
        encoding="utf-8",
        newline="\n",
    )
    found = _round_readers({"scratch": ast.parse(sample.read_text(encoding="utf-8"))})
    assert found == {"scratch.ends", "scratch.stopped", "scratch.snapped", "scratch.listed"}, found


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
        pytest.param(ROUND_EDITS_PY, "round_edits", ROUND_EDITS_NAMES, id="round_edits"),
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
    by_factory = _reach(FACTORY_PY, "landing")
    by_module = _reached_in(module_tree, "landing")
    should_move = []
    for name, node in _functions(landing).items():
        if name not in by_module or name in by_factory:
            continue
        if not any(name in named for n, named in _top_named(LANDING_PY) if n is not node):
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
    # 616 R19: nor does `tuning.py` define one `factory.py`, a module bound beside it or the
    # records' reader defines.
    others = [p for p in (*FACTORY_BOUND.values(), RECORDS_PY) if p != TUNING_PY]
    elsewhere = set().union(*(_defined(_tree(p)) for p in (FACTORY_PY, *others)))
    both = (_defined(_tree(TUNING_PY)) & elsewhere) - {"factory"}
    assert not both, f"tuning.py defines these again: {sorted(both)}"
    # 769 R21: nor does `trial.py`, so taking it out leaves no other module's name behind.
    others = [p for p in (*FACTORY_BOUND.values(), RECORDS_PY) if p != TRIAL_PY]
    elsewhere = set().union(*(_defined(_tree(p)) for p in (FACTORY_PY, *others)))
    both = (_defined(_tree(TRIAL_PY)) & elsewhere) - {"factory"}
    assert not both, f"trial.py defines these again: {sorted(both)}"


# 500 R8: the calls that start git, by the function's own name under any owner, and the commands
# that would commit a change.
GIT_STARTERS = {"_git_run", "_git"}
SUBPROCESS_STARTERS = {"run", "Popen", "check_output", "check_call", "call"}
COMMITTING_CALLS = {"_land_commit", "_amend_patch"}
# 814 R2: what `round_edits.py`, which only reads, never runs: a git command that stages, amends or
# moves the index or a ref, and the landing's writers and a file's.
WRITING_GIT = {"add", "rm", "mv", "reset", "restore", "checkout", "update-index", "update-ref",
               "stash", "apply", "read-tree"}  # fmt: skip
WRITING_CALLS = {"_stage", "_write_amended", "_amend_record", "_amend_message", "_vouch",
                 "_record_land", "write_text", "write_bytes", "open", "unlink",
                 "mkdir"}  # fmt: skip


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


@pytest.mark.parametrize("module", [TRAIN_PY, PATCH_PY, ROUND_EDITS_PY], ids=lambda p: p.name)
def test_the_train_and_the_patch_round_commit_nothing(module: Path) -> None:
    """500 R8: the commit stays in `landing.py`: neither module runs `git commit` through
    `_git_run`, `_git` or `subprocess` under any owner, asks `sdlc.py` to `ship` or `close`, or
    calls `_land_commit` or `_amend_patch`. 814 R2: nor does `round_edits.py`, which only reads:
    it stages, amends and writes nothing either."""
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
        if module == ROUND_EDITS_PY:
            if (starts_git or name == "_git_call") and _git_verb(_argv(node)) in WRITING_GIT:
                found.append(f"line {node.lineno}: git {_git_verb(_argv(node))}")
            if name in WRITING_CALLS:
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
             "NO_PATCH_AUTOPILOT", "run_records.py")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    assert not missing, f"patch_round.py's docstring lacks {missing}"


def test_the_run_state_lives_in_run_state() -> None:
    """171 R1, R7, by its own name: the run's reading lives in `run_state.py`, while `verdicts`
    and the records it writes stay in `factory.py`."""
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
# branch's `[evidence] redact`, the one reader both the record and the judge ask, and (839) the
# records module, whose `redacted()` is every committed record's one cleaner.
EVIDENCE_REACHES = {
    "vouched", "_vouch", "_placeholders", "_own_folder", "evidence_redact", "run_records",
}  # fmt: skip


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
    """292 R9, 642 R12: the module's docstring is the record's contract: the prose section it
    sits beside, the record's redaction and paths, its vouching and the note of a record never
    written, a pipe's stage exits, who runs the change, and the one judgement, ran nothing."""
    doc = " ".join((ast.get_docstring(_tree(EVIDENCE_PY)) or "").split())
    rules = ("## Evidence", "<redacted>", "[evidence] redact", "<path-to-clone>", "runs/unrecorded",
             "Stages:", "RUNS_THE_CHANGE", "RAN_NOTHING", "never parses")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc]
    assert not missing, f"evidence.py's docstring lacks {missing}"


def test_the_docs_point_to_the_evidence_module() -> None:
    """292 R10: the factory README names `evidence.py` (695: AGENTS.md points there), and both
    leave its rules to its docstring: neither names a function it defines but
    `evidence_problems()`."""
    functions = set(_functions(_tree(EVIDENCE_PY))) - {"evidence_problems"}
    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
        text = path.read_text(encoding="utf-8")
        if path.name == "README.md":  # 695: AGENTS.md points at the README's Mechanism
            assert "evidence.py" in text, f"{path.name} doesn't name evidence.py"
        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
        assert not named, f"{path.name} names {named}: leave them to evidence.py's docstring"


def test_the_park_and_readiness_live_in_parking() -> None:
    """293 R1, by its own name: every park and readiness name is `parking.py`'s, and `factory.py`
    keeps none of them."""
    test_the_named_code_lives_in_its_module(FACTORY_PY, PARKING_PY, PARKING_NAMES)


def test_parking_defines_no_constant() -> None:
    """293 R4: every constant, regex and path the park reads stays in `factory.py`, or, the
    park record's own, in `run_records.py` (495); the module's one top-level assignment is its
    binding."""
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
    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `child_env()` and
    `host_env()`, AGENTS.md `git_env()` too, the README `parking.py` (695: AGENTS.md points there),
    and both leave the park's rules to the module's
    docstring: neither names a function it defines."""
    functions = set(_functions(_tree(PARKING_PY)))
    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
        text = path.read_text(encoding="utf-8")
        if path.name == "README.md":  # 695: AGENTS.md points at the README's Mechanism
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
    """338 R4: every constant, regex and path the hold reads stays in `factory.py`, or, the
    hold record's own, in `run_records.py` (495); the module's one top-level assignment is its
    binding."""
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
    """338 R9: the factory README names `holding.py` (695: AGENTS.md points there), and both leave
    the hold's rules to its docstring: neither names a function it defines but `waits_on()` and
    `spend_hold()`."""
    functions = set(_functions(_tree(HOLDING_PY))) - {"waits_on", "spend_hold"}
    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
        text = path.read_text(encoding="utf-8")
        if path.name == "README.md":  # 695: AGENTS.md points at the README's Mechanism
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
    """491 R3: every constant the pool reads stays in `factory.py`, or, a record's, in
    `run_records.py` (495); the module's one top-level assignment is its binding."""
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
             "run_records.py", "tests/test_modules.py", "live view")  # fmt: skip
    missing = [rule for rule in rules if rule not in doc]
    assert not missing, f"machine_pool.py's docstring lacks {missing}"


# 491 R11: the module's functions the docs already name, `_note_cause()` and `_take_hold()` as
# the README's names for `sdlc.py`'s copies (507).
MACHINE_DOC_NAMES = {
    "machine_slots", "step_weight", "measured_cores", "queue_order", "take_plan",
    "outside_pressure", "_note_cause", "_take_hold",
}  # fmt: skip


def test_the_docs_point_to_the_machine_pool_module() -> None:
    """491 R11: the factory README names `machine_pool.py` (695: AGENTS.md points there), and both
    leave the machine's rules to its docstring: neither names a function it defines but the eight
    they named before."""
    functions = set(_functions(_tree(MACHINE_PY))) - MACHINE_DOC_NAMES
    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
        text = path.read_text(encoding="utf-8")
        if path.name == "README.md":  # 695: AGENTS.md points at the README's Mechanism
            assert "machine_pool.py" in text, f"{path.name} doesn't name machine_pool.py"
        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
        assert not named, f"{path.name} names {named}: leave them to machine_pool.py's docstring"


def test_the_docs_name_every_factory_module() -> None:
    """507 R2: the factory README's `## Mechanism` names every module in `plugins/factory/scripts/`,
    with its docstring as its rules, so a new module is in the README before it lands (695: and
    AGENTS.md, which points there, no longer lists them)."""
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    mechanism = readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0]
    flat = " ".join(mechanism.split())
    modules = sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py"))
    assert len(modules) > 1, modules
    for path in modules:
        assert path.name in mechanism, f"the README's Mechanism doesn't name {path.name}"
    assert "Each docstring is its module's rules" in flat, "the README leaves no rule to them"


def test_run_state_defines_no_constant() -> None:
    """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, or, a
    record's, in `run_records.py` (495); the module's one top-level assignment is its binding."""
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
    stayed = sorted((_reach(script, modvar) & module_functions) - names)
    assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    called_by_module = _reach(module, binding)
    called_beside = set().union(*(_reach(p, binding) for p in siblings))
    should_move = []
    for name, node in _functions(script_tree).items():
        if name not in called_by_module or name in called_beside:
            continue
        if not any(name in named for n, named in _top_named(script) if n is not node):
            should_move.append(name)
    assert not should_move, f"only {module.name} calls these; they should move: {should_move}"


@pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
def test_the_modules_are_loaded_by_path(
    script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
) -> None:
    """R4: the script loads the module by its path, never by an import or a `sys.path` edit,
    which `uv run --script` and the tests would each resolve differently."""
    imported, path_reads, loaded = _loading(Path(script).resolve())
    assert modvar not in imported, f"{script.name} imports {modvar}"
    assert not path_reads, f"{script.name} touches sys.path at {path_reads}"
    loads = [names for names in loaded if module.name in names]
    assert len(loads) == 1, f"{script.name} loads {module.name} by path once"


@functools.cache
def _loading(path: Path) -> tuple[frozenset[str], list[int], list[frozenset]]:
    """What the script at `path` imports, the lines where it reads `sys.path`, and the constants
    in each `spec_from_file_location` call's arguments: read once per script."""
    tree = _tree(path)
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
    path_reads = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute)
        and node.attr == "path"
        and isinstance(node.value, ast.Name)
        and node.value.id == "sys"
    ]
    loaded = [
        frozenset(
            c.value for arg in node.args for c in ast.walk(arg) if isinstance(c, ast.Constant)
        )
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "spec_from_file_location"
    ]
    return frozenset(imported), path_reads, loaded


def test_the_modules_are_bound_live() -> None:
    """R4: each module reads its script's names through a live view of the script's globals, so
    a test's stand-in on the script reaches the moved code."""
    sdlc = _load("sdlc_modules_test", SDLC_PY)
    assert sdlc.closing.sdlc.__dict__ is vars(sdlc)
    assert sdlc.land_change.sdlc.__dict__ is vars(sdlc)
    assert sdlc.land_release.sdlc.__dict__ is vars(sdlc)
    assert sdlc.land_record.sdlc.__dict__ is vars(sdlc)
    assert sdlc.updates.sdlc.__dict__ is vars(sdlc)
    assert sdlc.ci_reading.sdlc.__dict__ is vars(sdlc)
    assert sdlc.pr_reading.sdlc.__dict__ is vars(sdlc)
    assert sdlc.upstream.sdlc.__dict__ is vars(sdlc)
    assert sdlc.pull_review.sdlc.__dict__ is vars(sdlc)
    assert sdlc.register_file.sdlc.__dict__ is vars(sdlc)
    assert sdlc.register_github.sdlc.__dict__ is vars(sdlc)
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
    assert factory.round_edits.factory.__dict__ is vars(factory)
    assert factory.tuning.factory.__dict__ is vars(factory)
    assert factory.trial.factory.__dict__ is vars(factory)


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
        pytest.param(LAND_CHANGE_PY, "sdlc", id="land_change"),
        pytest.param(LAND_RELEASE_PY, "sdlc", id="land_release"),
        pytest.param(LAND_RECORD_PY, "sdlc", id="land_record"),
        pytest.param(UPDATES_PY, "sdlc", id="updates"),
        pytest.param(CI_READING_PY, "sdlc", id="ci_reading"),
        pytest.param(PR_READING_PY, "sdlc", id="pr_reading"),
        pytest.param(UPSTREAM_PY, "sdlc", id="upstream"),
        pytest.param(PULL_REVIEW_PY, "sdlc", id="pull_review"),
        pytest.param(REGISTER_FILE_PY, "sdlc", id="register_file"),
        pytest.param(REGISTER_GITHUB_PY, "sdlc", id="register_github"),
        pytest.param(LANDING_PY, "factory", id="landing"),
        pytest.param(RUN_STATE_PY, "factory", id="run_state"),
        pytest.param(AUTOPILOT_PY, "factory", id="autopilot"),
        pytest.param(EVIDENCE_PY, "factory", id="evidence"),
        pytest.param(PARKING_PY, "factory", id="parking"),
        pytest.param(HOLDING_PY, "factory", id="holding"),
        pytest.param(MACHINE_PY, "factory", id="machine_pool"),
        pytest.param(TRAIN_PY, "factory", id="train"),
        pytest.param(PATCH_PY, "factory", id="patch_round"),
        pytest.param(ROUND_EDITS_PY, "factory", id="round_edits"),
        pytest.param(TUNING_PY, "factory", id="tuning"),
        pytest.param(TRIAL_PY, "factory", id="trial"),
    ],
)
def test_the_modules_read_nothing_while_loading(module: Path, binding: str) -> None:
    """R5: the binding is unset while the module loads, and the module has no path of its own:
    no `__file__`, no script block, no `__main__`, and nothing evaluated at load reads the
    script's names."""
    source = module.read_text(encoding="utf-8")
    tree = _tree(module)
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
    assert len(keys) == 10 and len(set(keys)) == 10 and ("git", "land") in keys, keys
    # 682 R3: who is offered a direct landing is a close key too.
    assert ("git", "direct") in keys, keys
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
        TUNING_PY,
        TRIAL_PY,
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
    TRAIN_PY, PATCH_PY, TUNING_PY, TRIAL_PY,
]  # fmt: skip
# `_kill_group` runs `taskkill` on Windows, a fixed tool, to end the landing probe's tree (365);
# `memory_figures` runs `vm_stat` and `sysctl`, as `memory_pressure` runs `sysctl` (464),
# `process_list` runs `ps` (468), and `start_loop` starts autopilot's loop, with no marker (755),
# through `_start_detached` (786).
OWN_ENV = {
    "memory_pressure", "memory_figures", "process_list", "_stop", "_sdlc", "run_step", "_run_one",
    "_run_group", "_kill_group", "start_loop", "_start_detached",
}  # fmt: skip
# The host's commands and `claude`, each of which must take `child_env()`: the check, the build
# and `claude` with a step's share of `[machine] slots` (one argument), the setup and the UI
# commands with no share of the script's (none), as REFERENCE.md's *The machine's share*
# promises. An agent's own command under `command-run` (363) takes an agent's share too.
SHARED_CHILDREN = {"_run_check", "_session", "cmd_command_run"}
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
    "cmd_lookup", "cmd_accept", "cmd_gate", "_host_scope", "_run_host_cases",
    "_run_release_command", "cmd_publish", "_evidence", "_step_cleanup", "archive",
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
# The git calls left with the environment they inherit: a tracker never imports `sdlc.py`, and
# neither fires a hook. `remote -v` reads config alone (333's spec, Design), and the pull request's
# `fetch` is given no hooks folder (537).
GIT_EXEMPT = {("github.py", "remote"), ("github.py", "fetch")}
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
    in `cmd_resolve()`'s two aside commits. `GIT_EXEMPT` holds the calls left as they were."""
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
    # 527: a pull request's own reads and its one push, and its `Close` commit made off any index;
    # 681: the second, a read bounded in time.
    ("closing.py", "_ask_remote"): ["{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"] * 2,
    # 533: `--check` reads a teammate's commits into a folder of their own, and a fold keeps the
    # change's own author.
    ("land_change.py", "_read_fixups"): [
        "{'GIT_OBJECT_DIRECTORY': tmp, 'GIT_ALTERNATE_OBJECT_DIRECTORIES': "
        "str(sdlc.git_common_dir(c.main) / 'objects')}"
    ],
    ("land_change.py", "_folded"): [
        "{'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': email, 'GIT_AUTHOR_DATE': dated}"
    ],
    ("closing.py", "_push_change"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    ("land_change.py", "_pr_tree"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    ("land_change.py", "_pr_commit"): ["{'GIT_AUTHOR_DATE': proposed}"],
    # 534: a release's commit, made off any index as that one is.
    ("land_release.py", "_release_commit"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    # 554: a retrospective's or setup's, each tree off any index too, made again as its author's.
    ("land_record.py", "_record_commit"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    ("land_record.py", "_tree_with"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    ("land_record.py", "_remade_on_tip"): [
        "{'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': email, 'GIT_AUTHOR_DATE': at}"
    ],
    ("updates.py", "latest_release"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    # 537: a pull request's files on an index of their own, and the tracker's fetch of it.
    ("pull_review.py", "_write_tree"): [
        "{'GIT_INDEX_FILE': str(work / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
    ],
    ("github.py", "_fetch"): ["{**os.environ, 'GIT_TERMINAL_PROMPT': '0'}"],
    # 439: the person's `hosts --fetch`, one host's base branch into its tracking ref.
    ("retro.py", "fetch_host"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    ("landing.py", "_close_guards"): ["{'GIT_EDITOR': 'true'}"],
    ("train.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    # 581 R15: a put-back's train rounds, checked to apply on an index of their own first.
    ("train.py", "_round_diffs"): ["{'GIT_INDEX_FILE': str(tmp / 'index')}"],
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
    ("closing.py", "_ask_remote"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"]
    * 2,
    ("closing.py", "_push_change"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    ("closing.py", "_git_bytes"): ["sdlc.git_env(env)"],
    ("updates.py", "latest_release"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    ("retro.py", "fetch_host"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    ("landing.py", "_git_run"): ["factory.git_env(env)"] * 2,
    ("landing.py", "_git_env"): ["factory.git_env(env)"],
    ("factory.py", "worktree_tree"): ["git_env({'GIT_INDEX_FILE': str(temp)})"],
}
# The wrappers that take a caller's overrides and hand them to `git_env()`.
GIT_READERS = {"_ask_remote", "_sort_fixups", "_holds", "_read_commit", "_git_said"}  # 533
GIT_FORWARDERS = {
    "_git_env", "_go_on", "_git_run", "_git_bytes", "_rebase_settling", "_commit_tree",
    *GIT_READERS,
}  # fmt: skip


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
    ("pull_review.py", "_write_tree"): [("_git_env", "env")] * 2,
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
    ("closing.py", "_ask_remote"): [
        ("git_env", "{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"),
        ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"),
        # 681: the read bounded in time, its git in a process group of its own.
        ("git_env", "{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"),
        ("Popen", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"),
    ],
    ("land_change.py", "_read_fixups"): [("_ask_remote", "apart"), ("_sort_fixups", "apart")],
    ("land_change.py", "_sort_fixups"): [("_git_said", "env")] * 4
    + [("_holds", "env"), ("_read_commit", "env")],
    ("land_change.py", "_holds"): [("_git_said", "env")],
    ("land_change.py", "_read_commit"): [("_git_said", "env")],
    ("closing.py", "_git_said"): [("_git_bytes", "env")],
    ("land_change.py", "_folded"): [("_git_bytes", "authored")],
    ("closing.py", "_push_change"): [
        ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
        ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
    ],
    ("closing.py", "_git_bytes"): [("git_env", "env"), ("run", "sdlc.git_env(env)")],
    ("land_change.py", "_pr_tree"): [("_git_bytes", "env")],
    ("land_change.py", "_pr_commit"): [("_git_bytes", "dated")],
    ("land_release.py", "_release_commit"): [("_git_bytes", "env")],
    ("land_record.py", "_record_commit"): [("_git_bytes", "env")],
    ("land_record.py", "_tree_with"): [("_git_bytes", "env")] * 3 + [("_git_said", "env")],
    ("land_record.py", "_commit_tree"): [("_git_bytes", "env")],
    ("land_record.py", "_remade_on_tip"): [("_commit_tree", "env")],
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
    ("landing.py", "_close_guards"): [("_git_run", "{'GIT_EDITOR': 'true'}")],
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
GIT_PASSED_AT = {"_git_env": 1, "_go_on": 1, "_rebase_settling": 3, "_commit_tree": 4}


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
        if name in ("run", "Popen"):
            # Only a git call with overrides: `git_env(<something>)`, never a bare `git_env()`.
            called = getattr(env, "func", None)
            if (getattr(called, "id", None) or getattr(called, "attr", None)) != "git_env":
                continue
            if not (env.args or env.keywords):
                continue
        elif name not in {*GIT_PASSED_AT, *GIT_READERS, "_git_run", "_git_bytes", "git_env"}:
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
RECORDS_PY = ROOT / "scripts" / "run_records.py"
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
    "REMOTE_RE",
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
    "opening", "no_verdict", "read_stop", "read_land_stop", "landing", "built_by",
    "plan_owed", "newest_round", "reasons", "reading", "read_step", "read_land_step",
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
    # 629: the person's stop of a build-loop session.
    "PERSON_STOP", "PERSON_STOP_RE",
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
    # 831: the approver's note on what went unchecked, read apart from the plain ones.
    "UNCHECKED_RE", "unchecked_items", "_note_items",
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
    # 518: the handback mark, for close's `handed` wait.
    "HANDBACK", "handbacks",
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
    "owed.md", "sdlc-factory-busy", "stopped-by-person.md",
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


def _names_a_record(source: str | ast.Module) -> list[str]:
    """R5's checker: each string literal in `source`, a planted text or a file's tree, that names
    a factory record and holds no whitespace (prose does), as `line N: 'text'`."""
    tree = ast.parse(source) if isinstance(source, str) else source
    return [
        f"line {node.lineno}: {node.value!r}"
        for node in _strings(tree)
        if not any(ch.isspace() for ch in node.value)
        and any(name in node.value for name in RECORD_FILES)
    ]


def _binds_at_top(tree: ast.Module, name: str) -> int:
    """How many top-level assignments of `tree` bind `name`."""
    return sum(
        isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == name for t in node.targets)
        for node in tree.body
    )


def test_run_records_is_pure_and_loaded_twice() -> None:
    """163 R1, 495 R2, R3: `sdlc.py` and `factory.py` alone load the module by path, each once,
    each binding it as `run_records` and nothing into it, the factory from beside the `sdlc.py`
    `sdlc_path()` names, so both read one file; the module runs no process, names no `sdlc`,
    loads nothing, only defines names while it loads, and holds no attribute it doesn't define."""
    assert RECORDS_PY.exists(), "scripts/run_records.py is missing"
    scripts = [
        *sorted((ROOT / "scripts").glob("*.py")),
        *(ROOT / "scripts" / "trackers").glob("*.py"),
        *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
    ]
    sites = {p.name: _loads_of(_tree(p), "run_records.py") for p in scripts}
    sites = {k: len(v) for k, v in sites.items() if v}
    assert sites == {"sdlc.py": 1, "factory.py": 1}, sites
    for path in (SDLC_PY, FACTORY_PY):
        assert _binds_at_top(_tree(path), "run_records") == 1, f"{path.name} binds it once"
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
    imported = {
        (alias.asname or alias.name).split(".")[0]
        for node in tree.body
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    }
    own = _defined(tree) | imported
    sdlc = _load("sdlc_records_test", SDLC_PY)
    factory = _load("factory_run_records_test", FACTORY_PY)
    for script, mod in (("sdlc", sdlc.run_records), ("factory", factory.run_records)):
        bound = {k for k in vars(mod) if not k.startswith("__")} - own
        assert not bound, f"{script} binds {sorted(bound)} into the module"
    assert sdlc.run_records is not factory.run_records, "each script loads its own"
    mine = Path(sdlc.run_records.__file__).resolve()
    assert mine == Path(factory.run_records.__file__).resolve() == RECORDS_PY.resolve()
    assert mine == factory.sdlc_path()[0].parent.resolve() / "run_records.py"


CHANGE_RECORDS_PY = ROOT / "scripts" / "change_records.py"


def test_change_records_is_pure_and_loaded_by_retro_alone() -> None:
    """811 R3: `retro.py` alone loads the change records' module by path, once, binding it as
    `change_records` and nothing into it; the module runs no process, names no `sdlc`, loads
    nothing, only defines names while it loads, and never names a gate record's own lines, which
    `run_records.py` alone parses."""
    scripts = [
        *sorted((ROOT / "scripts").glob("*.py")),
        *(ROOT / "scripts" / "trackers").glob("*.py"),
        *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
    ]
    sites = {p.name: _loads_of(_tree(p), "change_records.py") for p in scripts}
    assert {k: len(v) for k, v in sites.items() if v} == {"retro.py": 1}, sites
    retro_py = ROOT / "scripts" / "retro.py"
    assert _binds_at_top(_tree(retro_py), "change_records") == 1
    tree = _tree(CHANGE_RECORDS_PY)
    imported = {
        alias.name.split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    } | {(n.module or "") for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    names = _named(tree) | _reached(tree, "importlib") | imported
    assert "subprocess" not in names, "the module runs no process"
    assert "sdlc" not in names and "run_records" not in names, "the module names no script"
    assert "importlib" not in names and not _loads_of(tree, ""), "the module loads nothing"
    docs = _docstrings(tree)
    kinds = (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.ClassDef, ast.Assign, ast.AnnAssign)
    acts = [
        node.lineno
        for node in tree.body
        if not isinstance(node, kinds)
        and not (isinstance(node, ast.Expr) and id(node.value) in docs)
    ]
    assert not acts, f"the module does more than define names at load: lines {acts}"
    own = _defined(tree) | {
        (alias.asname or alias.name).split(".")[0]
        for node in tree.body
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    }
    mod = _load("sdlc_change_records_test", SDLC_PY).retro.change_records
    bound = {k for k in vars(mod) if not k.startswith("__")} - own
    assert not bound, f"retro binds {sorted(bound)} into the module"
    assert Path(mod.__file__).resolve() == CHANGE_RECORDS_PY.resolve()


def test_the_factory_refuses_without_its_own_sdlc(tmp_path) -> None:
    """495 R4: a factory with no `sdlc` of its own version beside it runs no command: it exits 1
    before it reads its arguments, saying why in one line on stderr."""
    copy = tmp_path / "plugins" / "factory"
    shutil.copytree(
        ROOT / "plugins" / "factory", copy, ignore=shutil.ignore_patterns("__pycache__")
    )
    version = json.loads((copy / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))[
        "version"
    ]
    done = subprocess.run(
        [sys.executable, str(copy / "scripts" / "factory.py"), "config"],
        cwd=tmp_path, capture_output=True, encoding="utf-8", errors="replace",
        stdin=subprocess.DEVNULL,
    )  # fmt: skip
    assert done.returncode == 1, (done.returncode, done.stdout, done.stderr)
    lines = done.stderr.strip().splitlines()
    assert len(lines) == 1, done.stderr
    assert "no sdlc" in lines[0] and version in lines[0], lines[0]
    assert not done.stdout, done.stdout


# 495 R5: the factory's scripts, none of which may define a name `run_records.py` defines.
FACTORY_SIDE = [
    FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
    TRAIN_PY, PATCH_PY, MACHINE_PY, TUNING_PY, TRIAL_PY,
]  # fmt: skip

# 495 R5, 515 R9: the names a factory script and the module each define, by script, and how the
# two differ: each pair differs in meaning; a pair that differed only in what it was given was
# merged.
KEPT_APART = {
    ("factory.py", "landing"): "a name shared by chance: the factory's binds `landing.py`; the "
    "module's says whether a landing is in flight in a change folder",
    ("autopilot.py", "_whole"): "autopilot's is a whole number above 0, its bounds' test; the "
    "module's any whole number, 0 and below too, each caller bounding it",
    ("landing.py", "gate_kind"): "landing's says how a change's landing was gated, `train`, "
    "`none` or its passing attempt's kind (484 R11); the module's which gate a `build/` file "
    "records, from its name",
    ("landing.py", "look_mark"): "landing's is the words a look's filed entry opens with; the "
    "module's a ledger look line's state word, from its box and answer",
    ("evidence.py", "REPLY_RE"): "evidence's matches a builder report's or a reviewer's reply's "
    "path, a patch round's included, and splits it; the module's only a round or landing "
    "reviewer's reply, for the board's note",
    ("holding.py", "release_state"): "holding's is whether an approving hold starts its run now; "
    "the module's where a release's pull request stands (534)",
}


def _definitions(tree: ast.Module) -> dict[str, list[ast.AST]]:
    """Each top-level definition of `tree` by the name it defines: a def, a class or an
    assignment's targets; an import is none."""
    found: dict[str, list[ast.AST]] = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
            found.setdefault(node.name, []).append(node)
        elif isinstance(node, ast.Assign | ast.AnnAssign):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                for sub in ast.walk(target):
                    if isinstance(sub, ast.Name):
                        found.setdefault(sub.id, []).append(node)
    return found


class _Bare(ast.NodeTransformer):
    """A definition as either side would write it bare: `factory.<name>`,
    `factory.run_records.<name>` and `run_records.<name>` read as `<name>`, docstrings dropped."""

    def visit_Attribute(self, node: ast.Attribute) -> ast.AST:
        self.generic_visit(node)
        if ast.unparse(node.value) in ("factory", "run_records", "factory.run_records"):
            return ast.copy_location(ast.Name(id=node.attr, ctx=node.ctx), node)
        return node

    def generic_visit(self, node: ast.AST) -> ast.AST:
        body = getattr(node, "body", None)
        if (
            isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef)
            and body
            and isinstance(body[0], ast.Expr)
            and isinstance(body[0].value, ast.Constant)
            and isinstance(body[0].value.value, str)
        ):
            node.body = body[1:] or [ast.Pass()]
        return super().generic_visit(node)


def _bare(nodes: list[ast.AST]) -> list[str]:
    return [ast.dump(_Bare().visit(ast.parse(ast.unparse(n)).body[0])) for n in nodes]


def _defined_twice(records: ast.Module, scripts: dict[str, ast.Module]) -> set[tuple[str, str]]:
    """Each `(script, name)` that a script in `scripts` (its name to its tree) defines and the
    module's tree `records` defines too."""
    ours = set(_definitions(records))
    return {
        (script, name)
        for script, tree in scripts.items()
        for name in set(_definitions(tree)) & ours
    }


def test_no_record_reader_is_defined_twice() -> None:
    """495 R5: no factory script defines a name the module defines, but the pairs `KEPT_APART`
    lists, each still defined on both sides and still differing once both are read bare; the
    checker is shown to catch a sample first, and an import to be no definition."""
    records = _tree(RECORDS_PY)
    sample = {"sample.py": ast.parse('LEDGER_RE = re.compile("x")\nfrom x import VERDICT_RE\n')}
    assert _defined_twice(records, sample) == {("sample.py", "LEDGER_RE")}
    scripts = {p.name: _tree(p) for p in FACTORY_SIDE}
    twice = _defined_twice(records, scripts)
    unlisted = sorted(twice - set(KEPT_APART))
    assert not unlisted, f"defined in run_records.py and again in a factory script: {unlisted}"
    gone = sorted(set(KEPT_APART) - twice)
    assert not gone, f"KEPT_APART lists a pair one side no longer defines: {gone}"
    ours = _definitions(records)
    same = sorted(
        (script, name)
        for script, name in KEPT_APART
        if _bare(ours[name]) == _bare(_definitions(scripts[script])[name])
    )
    assert not same, f"these kept pairs are one definition now: move them: {same}"


def _reads_through(source: str | ast.Module) -> dict[str, set[str]]:
    """The names `source`, a planted text or a file's tree, reads through a binding:
    `run_records`' (as `run_records.<name>`, `sdlc.run_records.<name>` or
    `factory.run_records.<name>`) and `factory`'s (`factory.<name>`)."""
    found: dict[str, set[str]] = {"run_records": set(), "factory": set()}
    tree = ast.parse(source) if isinstance(source, str) else source
    for node in ast.walk(tree):
        if not isinstance(node, ast.Attribute) or node.attr.startswith("__"):
            continue
        via = ast.unparse(node.value)
        if via in ("run_records", "sdlc.run_records", "factory.run_records"):
            found["run_records"].add(node.attr)
        elif via == "factory":
            found["factory"].add(node.attr)
    return found


def _bindings(tree: ast.Module) -> set[str]:
    """Every name a module binds at its top level: its definitions and its imports."""
    return set(_definitions(tree)) | {
        (alias.asname or alias.name).split(".")[0]
        for node in tree.body
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    }


def test_every_bound_record_name_exists() -> None:
    """495 R6: each name a script reads through `run_records` is one the module defines, and
    each `factory.<name>` a bound module reads is one `factory.py` binds, so a moved name still
    read by its old path fails here, not in a run; the reader is shown to catch a made-up name
    first."""
    sample = _reads_through("x = run_records.MADE_UP + sdlc.run_records.LEDGER_RE\n")
    assert sample["run_records"] == {"MADE_UP", "LEDGER_RE"}
    assert _reads_through("factory.run_records.X\nfactory.Y\n") == {
        "run_records": {"X"},
        "factory": {"run_records", "Y"},
    }
    ours = set(_definitions(_tree(RECORDS_PY)))
    factory_names = _bindings(_tree(FACTORY_PY))
    bound = {LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
             TRAIN_PY, PATCH_PY, MACHINE_PY, TUNING_PY, TRIAL_PY}  # fmt: skip
    scripts = [
        *sorted((ROOT / "scripts").glob("*.py")),
        *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
        *FACTORY_SIDE,
    ]
    missing = {}
    for path in scripts:
        reads = _reads_through(_tree(path))
        gone = reads["run_records"] - ours
        if path in bound:
            gone |= {f"factory.{name}" for name in reads["factory"] - factory_names}
        if gone:
            missing[path.name] = sorted(gone)
    assert not missing, f"read through a binding but defined nowhere: {missing}"


def _module_reads(tree: ast.Module, script: bool) -> set[tuple[str, str]]:
    """Each `(module, name)` that `tree` reads as `sdlc.<module>.<name>`, for a module bound to
    `sdlc.py`; with `script`, `sdlc.py`'s own `<module>.<name>` too, outside a function that
    binds the module's name to something else (`closing = …`)."""
    found = set()
    scopes = [tree] if not script else [*tree.body]
    for scope in scopes:
        local = {
            n.id
            for n in ast.walk(scope)
            if isinstance(n, ast.Name) and not isinstance(n.ctx, ast.Load)
        } | {a.arg for a in ast.walk(scope) if isinstance(a, ast.arg)}
        for node in ast.walk(scope):
            if not isinstance(node, ast.Attribute) or node.attr.startswith("__"):
                continue
            via = ast.unparse(node.value)
            mod = via.removeprefix("sdlc.") if via.startswith("sdlc.") else None
            if script and isinstance(scope, ast.FunctionDef) and via not in local:
                mod = mod or via
            if mod in SDLC_BOUND:
                found.add((mod, node.attr))
    return found


def test_every_name_read_through_a_core_module_exists() -> None:
    """690: each `sdlc.<module>.<name>` read in `scripts/` (and `sdlc.py`'s `<module>.<name>`), for
    a module bound to `sdlc.py`, is one that module binds, so a name moved between two of them and
    still read by its old path fails here, not in a run; the reader is shown to catch a made-up
    name first."""
    planted = ast.parse("def f():\n    return sdlc.closing._nope(), sdlc.land_record._RecordPr\n")
    assert _module_reads(planted, False) == {("closing", "_nope"), ("land_record", "_RecordPr")}
    shadowed = ast.parse("def f(closing):\n    return closing.x\ndef g():\n    return retro.y\n")
    assert _module_reads(shadowed, True) == {("retro", "y")}
    bindings = {mod: _bindings(_tree(path)) | {"sdlc"} for mod, path in SDLC_BOUND.items()}
    missing = {}
    for path in [
        *sorted((ROOT / "scripts").glob("*.py")),
        *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
    ]:
        reads = _module_reads(_tree(path), path == SDLC_PY)
        gone = sorted(f"{mod}.{name}" for mod, name in reads if name not in bindings[mod])
        if gone:
            missing[path.name] = gone
    assert not missing, f"read through a bound module but defined nowhere: {missing}"
    fault = {(m, n) for m, n in _module_reads(planted, False) if n not in bindings[m]}
    assert fault == {("closing", "_nope")}, fault


def test_the_board_and_close_read_records_through_sdlc() -> None:
    """163 R2: the board and close reach the module as `sdlc.run_records`, never loading or
    naming it on their own, so they and `status` read through one module object; retro too (169
    R10)."""
    for path in (BOARD_PY, CLOSING_PY, RETRO_PY):
        tree = _tree(path)
        assert not _loads_of(tree, "run_records"), f"{path.name} loads the module"
        assert "run_records" not in _named(tree), f"{path.name} names it bare"
        assert "run_records" in _reached(tree, "sdlc"), f"{path.name} reads no record"
    sdlc = _load("sdlc_records_bound_test", SDLC_PY)
    assert sdlc.run_records is sdlc._load_board().sdlc.run_records
    assert sdlc.run_records is sdlc.closing.sdlc.run_records
    assert sdlc.run_records is sdlc.retro.sdlc.run_records


def test_the_record_readers_live_in_run_records() -> None:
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
        if p != RECORDS_PY and (hits := _names_a_record(_tree(p)))
    }
    assert not found, f"a factory record named outside run_records.py: {found}"


# 287 R7: a seed folder's names, which only the module spells: a string naming the folder or its
# `entry.md`, and a path joined with any of the three. A bare `"seeds"` or `"opened"` is a word
# core uses for its own (a dict key), so only a path join with one counts.
SEED_NAMES = ("seeds/", "entry.md")
SEED_PARTS = ("seeds", "entry.md", "opened")


def _names_a_seed_file(source: str | ast.Module) -> list[str]:
    """R7's checker: each string literal in `source`, a planted text or a file's tree, outside a
    docstring and holding no whitespace, that names SEED_NAMES, and each path joined with one of
    SEED_PARTS."""
    tree = ast.parse(source) if isinstance(source, str) else source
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
        if p != RECORDS_PY and (hits := _names_a_seed_file(_tree(p)))
    }
    assert not found, f"a seed folder's name outside run_records.py: {found}"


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
    on a folder's ids, tier and, where the draft has its heading, title."""
    records = _load("run_records_seeds", RECORDS_PY)
    factory = _load("factory_seeds_theirs", FACTORY_PY)
    for lead, (entry, draft) in SEED_SAMPLES.items():
        folder = tmp_path / lead
        folder.mkdir()
        (folder / "entry.md").write_text(entry, encoding="utf-8", newline="\n")
        if draft is not None:
            (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
        card = records.seed_draft(folder, 0.0)
        assert card["ids"] == factory.seed_ids(folder), lead
        _, meta, title = factory._seed_draft(folder)
        assert card["tier"] == meta.get("tier"), lead
        if draft is not None and records.DRAFT_TITLE_RE.search(draft):
            assert card["title"] == title, lead
    assert card["title"] == "Headless", "with no heading, the lead entry's title"


@pytest.mark.portable
def test_the_gate_records_file_notes_reads_are_the_factorys(tmp_path) -> None:
    """450 R2: the gate and acceptance records the board's file notes read, `gate_record()`, are
    the paths `factory.py` writes them at: a round's and a landing round's gate, the hand gate and
    the landing's acceptance; a round's report and a landing's review are none of them."""
    records = _load("run_records_gate_paths", RECORDS_PY)
    factory = _load("factory_gate_paths_theirs", FACTORY_PY)
    folder = tmp_path / "008-reopen-drafts"
    theirs = [
        factory.gate_path(folder, 1).relative_to(folder),
        factory.gate_path(folder, 12).relative_to(folder),
        factory.land_gate_path(folder, 3).relative_to(folder),
        records.HAND_GATE,
        records.LAND_ACCEPT,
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
    records = _load("run_records_ever_pin", RECORDS_PY)
    factory = _load("factory_ever_pin_theirs", FACTORY_PY)
    ledger = tmp_path / records.RECORDS_LEDGER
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
    without them in every reader, `factory.py`'s and `run_records.py`'s: the directions, the
    ledger's records, ship's open lines and the reading's scan, with no garbled or open line;
    and `factory.py decisions` rerun leaves the file byte for byte the same."""
    from factory_helpers import _build_report, _change, _run, factory

    records = _load("run_records_clarified", RECORDS_PY)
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
    # 559: an attempt taken from a `check`; the same line in a gate's own tail is never read.
    "GATE: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: ./check.sh\nBuild: abc\nExit: 1\n"
    "Seconds: 3.0\nWaited: 0\n\nLast 80 lines of its output:\n\n"
    "    From: check, 9.0s, ended 2026-12-24T10:00:00Z\n\n## Attempt 2\n\nVerdict: PASS\n"
    "Command: ./check.sh\nBuild: abd\nExit: 0\nPython: python3\n"
    "From: check, 571.3s, ended 2026-12-24T10:09:31Z\nTree: unchanged\n\n"
    "Last 80 lines of its output:\n\n    in the session that ran the check\n",
    # 529: a check out of time, named in the attempt's header; a `Timed out:` line a check printed
    # is indented, so never read as the record's.
    "ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: abc\nBy: train\n"
    "Timed out: The tables match (300s), It builds (5s)\n\n"
    "- The tables match: timed out after 300s\n    Timed out: nothing (1s)\n\n"
    "## Attempt 2\n\nVerdict: FAIL\nBuild: abc\n\n- It broke: exit 1, failed\n"
    "    Timed out: The tables match (300s)\n",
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
    terminal, so the reader keeps no C0 or C1 control character in its resource or holder, nor
    in its notes (318, 2026-12-07-34)."""
    records = _load("run_records_park_control", RECORDS_PY)
    park = records.read_park(PARK_RECORDS[-1])
    assert (park["resource"], park["holder"]) == ("db[2J", "31mh")
    assert park["notes"] == ["busy[2J until noon"]


def test_park_records_read_back_what_the_factory_writes() -> None:
    """222 R16: what `park_text()` writes, core's reader reads back field for field."""
    records = _load("run_records_park_back", RECORDS_PY)
    factory = _load("factory_park_back", FACTORY_PY)
    fields = {"step": "gate", "round": 3, "resource": "db", "holder": "h",
              "since": "2026-11-21T15:00:00Z", "retry": "2026-11-21T15:05:00Z",
              "deadline": "2026-11-21T16:00:00Z", "attempts": 4}  # fmt: skip
    assert records.read_park(factory.parking.park_text(fields, ["n"])) == {**fields, "notes": ["n"]}


@pytest.mark.parametrize("text", GATE_RECORDS)
def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7), the checks
    that ran out of time (529 R9), its `source` (559 R16) and output tail as `factory.py`'s
    `read_gate_file()` does, so the board's badge says what the factory would."""
    records = _load("run_records_gate", RECORDS_PY)
    factory = _load("run_records_gate_theirs", FACTORY_PY)
    path = tmp_path / "gate.md"
    path.write_text(text, encoding="utf-8", newline="\n")
    theirs = factory.read_gate_file(path)["attempts"]
    ours = records.read_gate_attempts(text)
    keys = ("verdict", "build", "exit", "command", "scope", "timed_out", "source", "tail")
    # What only the factory reads, the tree and changed paths a landing may reuse (484 R1), aside.
    assert [{k: a[k] for k in keys} for a in ours] == [{k: a[k] for k in keys} for a in theirs]
    assert all("Exit: 7" not in str(a["exit"]) for a in ours), "a tail line is never the record's"
    named = [a["timed_out"] for a in ours]
    if text.startswith("ACCEPT: "):
        assert named == ["The tables match (300s), It builds (5s)", None], named
    else:
        assert set(named) == {None}, named
    sources = [a["source"] for a in ours]
    assert sources == ([None, "check"] if "571.3s" in text else [None] * len(ours)), sources


def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    """180 R11: `LAND_ASK_RE` is core's own name for the file `factory.py`'s `land_ask_path()`
    writes, so it is pinned to that function, not to a name the two share."""
    records = _load("run_records_ask", RECORDS_PY)
    factory = _load("run_records_ask_theirs", FACTORY_PY)
    folder = tmp_path / "001-reopen-drafts"
    rel = factory.land_ask_path(folder, 3).relative_to(folder).as_posix()
    assert records.LAND_ASK_RE.match(rel), rel
    assert records.land_asks(lambda _: f"{rel}\nbuild/round-1.md") == 1


def test_spec_sessions_is_the_spec_writers_file() -> None:
    """195: `SPEC_SESSIONS` is core's own name for the file `factory.py agent` adds a spec-writer's
    session to, so it is pinned to the factory's naming of it, not to a name the two share."""
    records = _load("run_records_spec", RECORDS_PY)
    factory = _load("run_records_spec_theirs", FACTORY_PY)
    theirs = Path("runs") / f"{factory.agent_name('spec-writer')}.sessions"
    assert theirs == records.SPEC_SESSIONS
    assert factory.TASK_ROLE["spec"] == "spec-writer"


def test_look_seen_is_the_old_decide_answer() -> None:
    """169 R10, 465 R13, R16: `LOOK_SEEN` is core's own name for the answer the decide skill wrote
    on a look before 465, which the retrospective still counts; the skill offers it no more, and
    writes the look answers `run_records.py` reads, and the kept default's."""
    records = _load("run_records_look", RECORDS_PY)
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
    """465 R14: core's `reasons()` (with each look's risk and the reconsider kind) reads every
    shape as `factory.py`'s does; `approver_line()` is the factory's `is_reconsider()` for a
    blocking line; `look_mark()` reads the factory's look answers. `shown_items()` is one
    definition the landing reads through (515 R6), so nothing is compared for it."""
    records = _load("run_records_looks", RECORDS_PY)
    factory = _load("factory_looks_theirs", FACTORY_PY)
    (tmp_path / "decision.md").write_text(text, encoding="utf-8")
    lines = text.splitlines()
    assert records.reasons(lines) == factory.escalation_reasons(tmp_path)
    for source in ("approver round 2", "builder round 2", "code round 1"):
        for said in ("reconsider the approach — Split.", "Log it?"):
            assert records.approver_line(source, "blocking", said) == factory.is_reconsider(
                source, "blocking", said
            )
    assert records.look_mark("x", records.LOOK_ACCEPTED) == "accepted"
    assert records.look_mark("x", "file as bug: high: a.py: t") == "filed"
    assert records.look_mark("x", "fix: widen it") == "fixed"


def _source_of(path: Path, name: str) -> str:
    """The source of the top-level function or assignment `name` in the script at `path`."""
    for node in _tree(path).body:
        if getattr(node, "name", None) == name or any(
            getattr(t, "id", None) == name for t in getattr(node, "targets", [])
        ):
            return "".join(_lines(Path(path).resolve())[node.lineno - 1 : node.end_lineno])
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


def test_landed_tip_reads_a_put_back_tip() -> None:
    """487: a change a stopped train put back reads as landed by its tip: a body with a
    `Sdlc-Landed:` line over an intent at `stage: shipped`, the one rule core and the train read."""
    records = _load("run_records_landed", RECORDS_PY)
    landed = records.LANDED
    shipped, built = "---\nid: 033\nstage: shipped\n---\n", "---\nstage: build\n---\n"
    for body, intent, want in [
        (f"Draft back\n\n{landed}: by=person\n", shipped, True),
        (f"Draft back\n\n{landed}: by=auto", shipped, True),
        ("Draft back\n\nSdlc-Findings: 0\n", shipped, False),  # shipped by hand
        (f"Draft back\n\n{landed}: by=person\n", built, False),
        (f"Draft back\n\n{landed}: by=person\n", "", False),  # no intent at the tip
    ]:
        assert records.landed_tip(body, intent) is want, (body, intent)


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


def test_the_bands_figures_are_autopilots(tmp_path) -> None:
    """245 R13: the board's dollars are autopilot's own: `cost()` summed over the run's folder
    and its changes' is `run_usd()`, and the board's band gives the same; a landed change whose
    folder is gone counts the figure its entry kept (729)."""
    records = _load("run_records_band", RECORDS_PY)
    factory = _load("factory_band_theirs", FACTORY_PY)
    sdlc = _load("sdlc_band_theirs", SDLC_PY)
    main = tmp_path / "main"
    run = {"id": "20261204T010000Z", "started": "2026-12-04T01:00:00Z", "bounds": {"usd": 9},
           "waves": [], "calls": [],
           "config": {"debt": 40, "risk": 30, "debt_weights": {}, "risk_weights": {}},
           "changes": {
        "040-a": {"name": "040-a", "worktree": str(tmp_path / "t" / "040-a"), "place": "ready"},
        "041-b": {"name": "041-b", "worktree": str(tmp_path / "t" / "041-b"), "place": "ready"},
        "042-c": {"name": "042-c", "worktree": str(tmp_path / "t" / "042-c"), "usd": 4.0,
                  "place": "landed"},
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
    ours = round(sum((records.cost(f) or {"usd": 0.0})["usd"] for f in folders), 4) + 4.0
    assert ours == factory.autopilot.run_usd(main, run) == 7.75
    band = sdlc._load_board()._autopilot_running(main, run, 0.0)
    assert band["usd"]["spent"] == ours, band


def test_autopilot_note_line_copy_matches(tmp_path) -> None:
    """307 R15: `run_records`' `AUTOPILOT_NOTES` and `AUTOPILOT_NOTE_RE` read the line
    autopilot's own `record_calls()` writes, through `note()`, into a change's log."""
    records = _load("run_records_notes", RECORDS_PY)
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


def _said_of(path: Path, name: str) -> str:
    """What the file at `path` says of its top-level `name`, its spaces squeezed: a function's
    docstring, or the `#` lines right above a constant's assignment."""
    for node in _tree(path).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return " ".join((ast.get_docstring(node) or "").split())
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == name for t in node.targets
        ):
            lines = _lines(path)[: node.lineno - 1]
            above = []
            while lines and lines[-1].lstrip().startswith("#"):
                above.insert(0, lines.pop().lstrip()[1:])
            return " ".join(" ".join(above).split())
    raise AssertionError(f"{path.name} defines no {name}")


# 695: the words AGENTS.md tells a reader to search for, in place of its lists, and where each of
# today's holders is. A new one is added here and tagged in its own docstring or comment.
BEFORE_WAIT = "a write before its WAIT, by a named exception"
NO_WAIT = "a write with no WAIT, state like the main lock"
WRITES_BEFORE_A_WAIT = (
    (SDLC_PY, "cmd_base"),
    (SDLC_PY, "cmd_resolve"),
    (FACTORY_PY, "cmd_fresh"),
    (CLOSING_PY, "pull_base"),
    (SDLC_PY, "findings_entries"),
    (UPSTREAM_PY, "UPSTREAM_INPUT"),
    (PULL_REVIEW_PY, "REVIEW_DIR"),
    (FACTORY_PY, "cmd_seed"),
    (FACTORY_PY, "cmd_start"),
    (AUTOPILOT_PY, "RANKING_FILE"),
    (FACTORY_PY, "cmd_spike"),
)
WRITES_WITH_NO_WAIT = (
    (UPDATES_PY, "UPDATE_CACHE"),
    (CI_READING_PY, "CI_CACHE"),
    (PR_READING_PY, "PR_CACHE"),
    (SDLC_PY, "SHIP_MARKER"),
    (SDLC_PY, "SHIP_ROUNDS"),
    (REGISTER_GITHUB_PY, "REGISTER_CACHE"),
    (REGISTER_GITHUB_PY, "REGISTER_LOCK"),
    (ROOT / "scripts" / "retro.py", "TESTS_READING"),
    (ROOT / "scripts" / "retro.py", "TEST_CASES"),
    (ROOT / "scripts" / "retro.py", "RECORDS_FILE"),
    (LANDING_PY, "LAND_SHOWN"),
)


def test_each_write_before_a_wait_says_so() -> None:
    """695 (was 245 R19's AGENTS.md list): each write a skill makes before its WAIT says so in
    the words AGENTS.md gives to search for."""
    missing = [
        f"{path.name}: {name}"
        for path, name in WRITES_BEFORE_A_WAIT
        if BEFORE_WAIT not in _said_of(path, name)
    ]
    assert not missing, f"no {BEFORE_WAIT!r} in {missing}"
    agents = " ".join((ROOT / "AGENTS.md").read_text(encoding="utf-8").split())
    assert BEFORE_WAIT in agents, "AGENTS.md gives the words to search for"


# 778: the scripts the reverse scan reads, the skills' own exceptions left to test_skills.py.
SCANNED_SCRIPTS = (
    ROOT / "scripts",
    ROOT / "scripts" / "trackers",
    ROOT / "plugins" / "factory" / "scripts",
)


def _sayings(path: Path):
    """Each top-level function and constant in the file at `path`, with what `_said_of()` reads
    of it, its spaces squeezed."""
    for node in _tree(path).body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield node.name, _said_of(path, node.name)
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    yield target.id, _said_of(path, target.id)


def _carrying(phrase: str, files) -> set[tuple[Path, str]]:
    """Each `(path, name)` among `files` whose docstring or comment carries `phrase`, however
    it wraps."""
    return {(path, name) for path in files for name, said in _sayings(path) if phrase in said}


def _scripts() -> list[Path]:
    return sorted(p for folder in SCANNED_SCRIPTS for p in folder.glob("*.py"))


def _unlisted(phrase: str, listed, files) -> list[str]:
    return sorted(f"{p.name}: {n}" for p, n in _carrying(phrase, files) - set(listed))


@pytest.mark.parametrize(
    ("phrase", "listed"),
    [(BEFORE_WAIT, WRITES_BEFORE_A_WAIT), (NO_WAIT, WRITES_WITH_NO_WAIT)],
    ids=["before-a-wait", "no-wait"],
)
def test_every_write_saying_so_is_listed(phrase, listed) -> None:
    """778: the reverse of the two tests above. Every top-level function's docstring and
    constant's comment in the plugin's scripts that carries the words, wrapped or not, is on its
    list, so a new write can't say so and go unlisted. A write that carries no words at all
    still passes: nothing in the source tells it apart, which is why the lists stay."""
    found = _carrying(phrase, _scripts())
    unseen = sorted(f"{p.name}: {n}" for p, n in set(listed) - found)
    assert not unseen, f"the scan misses listed {unseen}"
    unlisted = _unlisted(phrase, listed, _scripts())
    assert not unlisted, f"{phrase!r} is said of {unlisted}, not on its list in test_modules.py"


def test_the_reverse_scan_finds_an_unlisted_write(tmp_path) -> None:
    """778: the scan finds a made-up write that says so over two lines and is on no list, and
    passes over a listed one and one whose words name no write."""
    source = tmp_path / "made_up.py"
    source.write_text(
        "# The made-up cache: a write with no WAIT, state like the\n"
        "# main lock.\n"
        "MADE_UP_CACHE = 'x'\n\n\n"
        "def listed():\n"
        '    """Its folder: a write before its WAIT, by a named\n'
        '    exception."""\n\n\n'
        "def quiet():\n"
        '    """Writes nothing."""\n',
        encoding="utf-8",
        newline="\n",
    )
    assert _unlisted(NO_WAIT, (), [source]) == ["made_up.py: MADE_UP_CACHE"]
    assert _unlisted(BEFORE_WAIT, ((source, "listed"),), [source]) == []
    assert _unlisted(BEFORE_WAIT, (), [source]) == ["made_up.py: listed"]


def test_each_write_with_no_wait_says_so() -> None:
    """695 (was 245 R19, 251 R17, 558 R22, 674 R12 on AGENTS.md's list): each write made with no
    WAIT at all says so beside its constant, the ship marker's review rounds and a deep diff's
    blobs included, in the words AGENTS.md gives to search for."""
    missing = [
        f"{path.name}: {name}"
        for path, name in WRITES_WITH_NO_WAIT
        if NO_WAIT not in _said_of(path, name)
    ]
    assert not missing, f"no {NO_WAIT!r} in {missing}"
    rounds = _said_of(SDLC_PY, "SHIP_ROUNDS")
    assert "review rounds" in rounds and "hash-object -w" in rounds, rounds
    agents = " ".join((ROOT / "AGENTS.md").read_text(encoding="utf-8").split())
    assert NO_WAIT in agents, "AGENTS.md gives the words to search for"


CORES_READS_HEADING = "### What sdlc reads and writes of the factory's"


def test_the_readme_names_cores_reads_of_the_factory() -> None:
    """245 R19, 507 R4: what `sdlc` reads and writes of the factory's files is a section of the
    factory README's `## Mechanism`, autopilot's state, its run lock and the run's report folder
    among them, and AGENTS.md's factory paragraph names that heading."""
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    mechanism = readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0]
    assert f"\n{CORES_READS_HEADING}\n" in mechanism, "the section isn't under ## Mechanism"
    section = mechanism.split(f"\n{CORES_READS_HEADING}\n", 1)[1].split("\n#", 1)[0]
    names = ("AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/", "TRAIN_STATE",
             "TRAIN_LOG", "SUPERVISOR_LEDGER", "CLAUDE_SEEN", "REMOTE_WARNING", "HOLD_NAME",
             "MACHINE_READING",
             "BUSY_GLOB", "runs/owed.md", "runs/step.md", "runs/land-step.md", "train_of()",
             "missing owed record", ".sdlc/reports/seeds/", ".sdlc/reports/shots/",
             "_vouch()", "_note_cause()", "_take_hold()")  # fmt: skip
    missing = [name for name in names if name not in section]
    assert not missing, f"the README's section doesn't name {missing}"
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    factory = agents[agents.index("**The factory: `plugins/factory/`.**") :]
    factory = " ".join(factory[: factory.index("\n\n")].split())
    assert CORES_READS_HEADING.removeprefix("### ") in factory, "the map doesn't point to it"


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
    """291 R11: `HELD` is `runs/held.md`, and `held()` reads none with no record; 303 R9: what an
    unspent hold approves."""
    records = _load("run_records_held", RECORDS_PY)
    assert records.HELD.as_posix() == "runs/held.md"
    assert records.held(tmp_path) is None and records.held_approves(tmp_path) is None
    (tmp_path / "runs").mkdir()
    (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\n")
    want = {2: None, 6: "build", 7: "spec"}.get(HELD_TEXTS.index(text))
    assert records.held_approves(tmp_path) == want, text


@pytest.mark.portable
@pytest.mark.parametrize("text", HELD_TEXTS)
def test_held_since_reads_as_the_hold_does(tmp_path, text) -> None:
    """455 R8: core's `held_since()` reads `runs/held.md`'s `SINCE:` as `holding.held_record()`
    does, and gives None wherever that gives no record."""
    records = _load("run_records_held_since", RECORDS_PY)
    factory = _load("factory_held_since", FACTORY_PY)
    assert records.held_since(tmp_path) is None
    (tmp_path / "runs").mkdir()
    (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\n")
    theirs = factory.holding.held_record(tmp_path)
    assert records.held_since(tmp_path) == (theirs["since"] if theirs else None), text


OLD_HELD = {
    "plain": "HELD: 288\nSINCE: 2026-12-07T05:00:00Z\n",
    "approving": f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: build\nRUN: {RUN}\n"
    "SEEN: 290\n",
    "spent": f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: build\nRUN: {RUN}\n"
    "RELEASED: 2026-12-08T05:00:00Z\n",
}  # fmt: skip


def test_held_kinds_reads_new_records_and_old_ones_read_as_before(tmp_path) -> None:
    """650 R6: `held_kinds()` maps each `HELD:` id to its `KINDS:` word, `None` for one the line
    doesn't name or a word it doesn't know, and is `None` for an old record, no record or one
    with no `HELD:`; `held()`, `held_since()` and `held_approves()` read an old record as before
    and a new one as the old one it extends; `held_record()` carries the kinds; and
    `release_state()` decides on an old approving record as on the same record with kinds."""
    from factory_helpers import factory

    records = factory.run_records
    folder = tmp_path / "008-reopen-drafts"
    (folder / "runs").mkdir(parents=True)
    path = folder / "runs" / "held.md"
    assert records.held_kinds(folder) is None, "no record"
    for text in ("SINCE: 2026-12-07T05:00:00Z\nKINDS: 288 overlap\n", "garbage\x00\n"):
        path.write_text(text, encoding="utf-8", newline="\n")
        assert records.held_kinds(folder) is None, text
    want = {"plain": (None,), "approving": ("build",), "spent": (None,)}
    for shape, text in OLD_HELD.items():
        path.write_text(text, encoding="utf-8", newline="\n")
        read = (records.held(folder), records.held_since(folder), records.held_approves(folder))
        assert read == (["288"], "2026-12-07T05:00:00Z", *want[shape]), shape
        assert records.held_kinds(folder) is None, shape
        assert factory.holding.held_record(folder)["kinds"] is None, shape
        new = text.split("\n", 2)
        new = f"{new[0]}\n{new[1]}\nKINDS: 288 overlap\n{new[2]}"
        path.write_text(new, encoding="utf-8", newline="\n")
        assert (
            records.held(folder), records.held_since(folder), records.held_approves(folder)
        ) == read, shape  # fmt: skip
        assert records.held_kinds(folder) == {"288": "overlap"}, shape
        assert factory.holding.held_record(folder)["kinds"] == {"288": "overlap"}, shape
    for line, kinds in (
        ("KINDS: 288 dependency, 290 overlap", {"288": "dependency", "290": "overlap"}),
        ("KINDS: 290 overlap", {"288": None, "290": "overlap"}),
        ("KINDS: 288 maybe, 290 dependency, 777 overlap", {"288": None, "290": "dependency"}),
        ("KINDS: 288, 290 overlap", {"288": None, "290": "overlap"}),
    ):
        path.write_text(f"HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n{line}\n",
                        encoding="utf-8", newline="\n")  # fmt: skip
        assert records.held_kinds(folder) == kinds, line

    # `release_state()` on the old approving record, vouched, decides as on it with kinds.
    (tmp_path / "host").mkdir()
    root = _wait_repo(tmp_path / "host")
    tree = root / ".claude" / "worktrees" / "008-reopen-drafts"
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    run = factory.run_digest(
        factory._run_fields(tree, 1, folder), factory._base_check(tree, "main"),
        factory._sensitive(tree, "main"), factory._base_command(tree, "main", "round_check"),
    )  # fmt: skip
    start = {"base": "main", "tier": 1, "stage": "plan", "waits_on": []}
    decided = []
    for text in (f"HELD: 290\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: build\nRUN: {run}\n"
                 "SEEN: 288\n",
                 f"HELD: 290\nSINCE: 2026-12-07T05:00:00Z\nKINDS: 290 dependency\n"
                 f"APPROVES: build\nRUN: {run}\nSEEN: 288\n"):  # fmt: skip
        path = folder / "runs" / "held.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        factory._vouch(tree, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")
        decided.append(factory.holding.release_state(tree, folder, start))
    assert decided[0] == decided[1], decided
    assert decided[0]["starts"] is True and decided[0]["why"] == [], decided[0]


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
    records = _load("run_records_stray", RECORDS_PY)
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


def test_run_records_reads_file_or_empty_through_one_helper() -> None:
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
    records = _load("run_records_decide", RECORDS_PY)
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
    assert empty == {"decide": [], "gate": 0.0, "slot": 0.0, "pool": [], "memory": [], "busy": []}


def test_round_gates_count_only_rounds_up_to_ready() -> None:
    """343 R3: `gate` and `slot` sum every attempt's `Seconds:` and `Waited:` in the round gate
    files of rounds up to the highest `round` of an approver row ended by `ready`; a later round,
    a landing's gate and the hand gate count nothing, nor does an attempt without the line."""
    records = _load("run_records_round_gates", RECORDS_PY)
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


def test_idle_waits_read_a_holds_span() -> None:
    """692: `hold` runs from `runs/held.md`'s `SINCE:` to its `RELEASED:`, or, a plain hold, to the
    start of the next recorded run; with no file, no `HELD:` line or no `SINCE:`, there is no
    `hold` key, and a plain hold no run followed is an empty one."""
    records = _load("run_records_hold", RECORDS_PY)
    costs = _cost("spec", "spec-writer", "09:00", "09:20") + _cost("build", "builder", "11:30",
                                                                    "11:50")  # fmt: skip
    since = "HELD: 674\nSINCE: 2026-10-01T10:00:00Z\nKINDS: 674 dependency\n"
    cases = {
        since + "APPROVES: build\nRELEASED: 2026-10-01T11:00:00Z\n": [(_at("10:00"), _at("11:00"))],
        since: [(_at("10:00"), _at("11:30"))],
    }
    for held, spans in cases.items():
        got = records.idle_waits(*_branch({"runs/costs.jsonl": costs, "runs/held.md": held}),
                                 _at("12:00"))  # fmt: skip
        assert got["hold"] == spans, held
    late = "HELD: 674\nSINCE: 2026-10-01T11:40:00Z\n"
    got = records.idle_waits(*_branch({"runs/costs.jsonl": costs, "runs/held.md": late}),
                             _at("12:00"))  # fmt: skip
    assert got["hold"] == [], got
    for held in (None, "HELD: 674\nKINDS: 674 dependency\n", "SINCE: 2026-10-01T10:00:00Z\n",
                 "HELD: 674\nSINCE: yesterday\n"):  # fmt: skip
        files = {"runs/costs.jsonl": costs, **({"runs/held.md": held} if held else {})}
        assert "hold" not in records.idle_waits(*_branch(files), _at("12:00")), held


def test_idle_waits_read_the_gates_and_checks_spans() -> None:
    """692: `busy`, the span of each `runs/machine-use.jsonl` row a gate or a check ran, which a
    stall leaves out; an agent's row, or one of its commands, is no such span, and a row without
    its times is passed over."""
    records = _load("run_records_busy", RECORDS_PY)

    def use(step: str, kind: str, since: str, until: str) -> str:
        row = {"step": step, "kind": kind, "since": f"2026-10-01T{since}:00Z",
               "until": f"2026-10-01T{until}:00Z", "wall": 1, "cpu": 1}  # fmt: skip
        return json.dumps(row) + "\n"

    rows = "".join([
        use("gate", "gate", "10:00", "10:10"), use("check", "gate", "10:20", "10:25"),
        use("remote-gate", "agent", "10:30", "10:35"), use("agent", "agent", "10:40", "11:00"),
        use("command", "agent", "10:45", "10:46"), '{"step": "gate", "wall": 1, "cpu": 1}\n',
    ])  # fmt: skip
    got = records.idle_waits(*_branch({"runs/machine-use.jsonl": rows}), _at("12:00"))
    assert got["busy"] == [(_at("10:00"), _at("10:10")), (_at("10:20"), _at("10:25")),
                           (_at("10:30"), _at("10:35"))], got  # fmt: skip
    assert records.idle_waits(*_branch({}), _at("12:00"))["busy"] == []


def test_a_gate_from_a_check_adds_no_idle_time() -> None:
    """559 R17: an attempt taken from a `check` ran inside the builder's own time, so
    `idle_waits()` adds none of it, while the gate attempt beside it still counts."""
    records = _load("run_records_from_check", RECORDS_PY)
    head = "# Gate\n\n## Attempt 1\n\nVerdict: FAIL\nSeconds: 120\nWaited: 60\n"
    taken = (
        "\n## Attempt 2\n\nVerdict: PASS\nExit: 0\n"
        "From: check, 570.0s, ended 2026-10-01T10:20:00Z\nTree: unchanged\n"
    )
    assert records.read_gate_attempts(head + taken)[1]["source"] == "check"
    costs = _cost("approve", "approver", "10:30", "10:35", 1)
    for text in (head, head + taken):
        files = {"runs/costs.jsonl": costs, "build/round-1.gate.md": text}
        got = records.idle_waits(*_branch(files), _at("11:00"))
        assert (got["gate"], got["slot"]) == (120.0, 60.0), text


def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:
    """465 R8: core's `unbuilt()` reads a look answered `fix:` as `factory.py`'s
    `unbuilt_answers()` does, before and after the patch round that builds it, with the records
    ledger and without."""
    import test_factory_decisions as decisions
    from factory_helpers import factory

    records = _load("run_records_look_fix_pin", RECORDS_PY)
    root, folder = decisions._look_fix_fixture(tmp_path, capsys)
    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    assert [u["id"] for u in records.unbuilt(folder)] == ["D1"]
    decisions._patch_done(root, folder, 1, "Patched.\n- BUILT: D1: widened\n")
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder) == []


def test_core_reads_a_slow_gate_step_as_the_factory_does(tmp_path, capsys) -> None:
    """483: core's `unbuilt()` reads a `Before the slow gate:` line answered `done` or `not needed`
    as no answer the build doesn't follow, as `factory.py`'s `unbuilt_answers()` does, and one in
    the person's own words as changed, with the records ledger and without; the factory offers
    the answers the module reads as settled."""
    import test_factory_decisions as decisions
    from factory_helpers import factory

    records = _load("run_records_slow_gate_pin", RECORDS_PY)
    root, folder = decisions._slow_gate_fixture(tmp_path, capsys)
    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    assert [u["id"] for u in records.unbuilt(folder)] == ["D1", "D4"]
    assert tuple(option for option, _ in factory.BEFORE_BUILD_OPTIONS) == (
        records.BEFORE_BUILD_ANSWERS
    )


def test_core_reads_an_echoed_builder_default_as_the_factory_does(tmp_path) -> None:
    """649: core's `unbuilt()` reads a reviewer's default naming a builder default the build
    follows as built, and every other echo case as `factory.py`'s `unbuilt_answers()` does, with
    the records ledger and without."""
    import test_factory_decisions as decisions
    from factory_helpers import factory

    records = _load("run_records_echo_pin", RECORDS_PY)
    for name, text in (("594", decisions.ECHO_594), ("588", decisions.ECHO_588),
                       ("cases", decisions.ECHO_CASES)):  # fmt: skip
        root, folder = decisions._echo_fixture(tmp_path / name, text)
        ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder), name
        assert records.unbuilt(folder) == factory.unbuilt_answers(root, folder), name
    assert [u["id"] for u in records.unbuilt(folder)] == [
        "D2", "D3", "D4", "D5", "D6", "D7", "D12", "D13"
    ]  # fmt: skip


BASE_TREE = "BASE-TREE: " + "a" * 40 + "\n"
# 516 R12: ask records as `cmd_patch()` writes them, and ones that won't read.
ASKS = [
    "ANSWER: D6\nDIRECTION: R1\nKEPT: land-1: code: say it louder\n" + BASE_TREE,
    "ANSWER: D2\nANSWER: D3\n" + BASE_TREE + "UNTRACKED: notes/x.md\n",
    "KEPT: patch-1: docs: name the key\nKEPT: land-2: ux: one line\n" + BASE_TREE,
    "ANSWER: D2\nnot a line of it\n" + BASE_TREE,
    "ANSWER: D4\n",
    BASE_TREE + BASE_TREE,
    # 849 R6: a train round opened for this change's own red landing gate, and one for another's.
    "OPENED-BY: train 2027-01-01T00:00:00Z\nCAUSE: gate\n"
    "GATE: 516-patch-asks/build/land-2.gate.md attempt 3\n" + BASE_TREE,
    "CAUSE: gate\nGATE: 099-draft-other/build/land-1.gate.md attempt 1\n" + BASE_TREE,
]


def test_core_reads_an_ask_record_as_the_factory_does(tmp_path) -> None:
    """516 R12: the ask record's line patterns are `run_records.py`'s alone, which `factory.py`
    reads as `run_records.<name>`; `patch_round_rows()` reads each ask fixture's answers,
    directions and kept lines as `read_patch_ask()` does, and none from one it won't read; and
    its `answers` (849 R6) is `read_patch_ask()`'s `gate` when that names this change's own
    landing gate, else None."""
    from factory_helpers import factory

    records = _load("run_records_patch_asks", RECORDS_PY)
    for name in ("PATCH_ANSWER_RE", "PATCH_KEPT_RE", "PATCH_DIRECTION_RE", "PATCH_BASE_RE",
                 "PATCH_UNTRACKED_RE"):  # fmt: skip
        assert hasattr(records, name) and name not in vars(factory), name
        assert f"run_records.{name}" in FACTORY_PY.read_text(encoding="utf-8"), name
    root = tmp_path / "repo"
    folder = root / ".sdlc" / "work" / "516-patch-asks"
    (folder / "build").mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    for k, text in enumerate(ASKS, 1):
        path = factory.patch_path(folder, k, "ask")
        path.write_text(text, encoding="utf-8", newline="\n")
        factory._vouch(root, folder, path, text)
    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    rows = {r["round"]: r for r in records.patch_round_rows(folder, ledger)}
    assert sorted(rows) == list(range(1, len(ASKS) + 1)), rows
    for k in rows:
        ask = factory.read_patch_ask(folder, k)
        want = ask and {
            "answers": ask["answers"], "directions": ask["directions"],
            "kept": [f"{x['round']} {x['role']}" for x in ask["kept"]],
        }  # fmt: skip
        assert rows[k]["builds"] == want, (k, rows[k]["builds"], ask)
        red = (ask or {}).get("gate")
        own = red and re.fullmatch(rf"{folder.name}/build/land-(\d+)\.gate\.md", red["file"])
        answers = {"round": int(own.group(1)), "attempt": red["attempt"]} if own else None
        assert rows[k]["answers"] == answers, (k, rows[k]["answers"], ask)
    assert rows[1]["builds"] == {"answers": ["D6"], "directions": ["R1"], "kept": ["land-1 code"]}
    assert [k for k in rows if rows[k]["builds"] is None] == [4, 5, 6]
    assert [k for k in rows if rows[k]["answers"]] == [7], "only this change's own red"


def test_answer_tasks_are_the_factorys() -> None:
    """343 R3: every task core reads as a run started by an answer is one of `factory.py`'s."""
    records = _load("run_records_answer_tasks", RECORDS_PY)
    factory = _load("factory_answer_tasks_theirs", FACTORY_PY)
    assert records.ANSWER_TASKS == ("decided", "direct", "reask")
    assert set(records.ANSWER_TASKS) <= set(factory.TASKS), factory.TASKS


def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:
    """456 R4: `run_records.unbuilt()` reads the R1, R2 and R28 fixtures as `factory.py`'s
    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
    done patch round counts, erring towards Needs you; `patch_reading()` agrees with
    `patch_state()`, and with no ledger reads no patch round."""
    import test_factory_decisions as decisions
    from factory_helpers import factory

    records = _load("run_records_unbuilt_pin", RECORDS_PY)
    root, folder = decisions._unbuilt_fixture(tmp_path / "r1")
    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    without = {u["id"] for u in records.unbuilt(folder)}
    # No ledger: no directed or answered record (D6, D18) nor a done patch round (D9) counts.
    assert without - {u["id"] for u in factory.unbuilt_answers(root, folder)} == {"D6", "D9", "D18"}

    # R28: a BUILT line after the raise in its own round's report, read alike, ledger or none.
    root, folder = decisions._raised_and_built_fixture(tmp_path / "r28")
    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    assert records.unbuilt(folder) == factory.unbuilt_answers(root, folder)
    assert [u["id"] for u in records.unbuilt(folder)] == ["D2", "D3", "D4", "D5", "D6"]

    decisions.test_a_run_from_before_built_lines_reads_its_loop_answers_built(
        tmp_path / "r2", capsys, monkeypatch
    )
    folder = tmp_path / "r2" / "repo" / ".sdlc" / "work" / decisions.NAME
    root = folder.parents[2]
    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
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


def test_core_reads_a_changed_default_as_the_factory_does(tmp_path, capsys) -> None:
    """760: `run_records.unbuilt()` reads a default answered the other way as `factory.py`'s
    `unbuilt_answers()` does: built in its own round and a later one, by a patch round not sent
    it and one sent it, by a restart that names it and an answer given after it, and on a restart
    record written before its `ANSWER:` lines; with no ledger, no record builds it."""
    import test_factory_decisions as decisions
    from factory_helpers import NAME, _build_report, factory

    records = _load("run_records_changed_default", RECORDS_PY)

    def agree(root: Path, folder: Path, want: list[str]) -> None:
        ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
        assert [u["id"] for u in records.unbuilt(folder, ledger)] == want

    root, folder = decisions._changed_default_fixture(tmp_path / "built")
    agree(root, folder, ["D1", "D2"])
    decisions._patched(root, folder, 1, "DIRECTION: R1\n", "- BUILT: D2: open\n")
    agree(root, folder, ["D1", "D2"])
    decisions._patched(root, folder, 2, "ANSWER: D2\n", "- BUILT: D2: open\n")
    agree(root, folder, ["D1"])
    assert [u["id"] for u in records.unbuilt(folder)] == ["D1", "D2"], "no ledger: no patch"

    root, folder = decisions._restarted_with_answers(tmp_path / "restart", capsys)
    agree(root, folder, ["D1"])
    _build_report(root, 4, "- BUILT: D1: by name\n")
    agree(root, folder, [])
    assert [u["id"] for u in records.unbuilt(folder)] == ["D1"], "no ledger: no restart record"
    path = folder / "decisions.md"
    path.write_text(
        path.read_text(encoding="utf-8")
        + "- [x] D3 (code round 4, default): Wrap it? Assuming yes. → decided: no\n",
        encoding="utf-8",
    )
    _build_report(root, 5, "- BUILT: D3: unwrapped\n")
    agree(root, folder, ["D3"])
    (folder / "build" / "round-4.restart.md").write_text(
        "RESTART: decision-1.md\n", encoding="utf-8", newline="\n"
    )
    agree(root, folder, ["D1", "D3"])
    assert folder.name == NAME


def _reached_from(path: Path, entry: str) -> dict[str, ast.AST]:
    """`entry` and every function of the file at `path` it calls, however deep, by name."""
    defined = _functions(_tree(path))
    found, todo = {}, [entry]
    while todo:
        name = todo.pop()
        if name in found or name not in defined:
            continue
        found[name] = defined[name]
        todo += [n for n in _named(defined[name]) if n in defined]
    return found


def test_pull_base_never_forces() -> None:
    """681 R11: the pull's one write to the base is `merge --ff-only`: no reset, force,
    `update-ref`, rebase or stash in `pull_base()` or anything it calls in `closing.py`, and no
    `merge` without `--ff-only` beside it."""
    reached = _reached_from(CLOSING_PY, "pull_base")
    assert {"pull_base", "_fetch_base", "_ff_base", "_ask_remote"} <= set(reached), reached
    assert not _forcing(reached)


def test_the_landing_pull_never_forces() -> None:
    """685 R14: the same of `landing_pull()`, a landing's reading, and all it calls."""
    reached = _reached_from(CLOSING_PY, "landing_pull")
    assert {"landing_pull", "pull_base", "_ask_remote", "_held_here"} <= set(reached), reached
    assert not _forcing(reached)


def _forcing(reached: dict[str, ast.AST]) -> list[str]:
    """Each call among `reached` that could force the base, named."""
    banned = {"reset", "--force", "-f", "update-ref", "rebase", "stash", "--hard"}
    wrong = []
    for name, fn in reached.items():
        for call in (n for n in ast.walk(fn) if isinstance(n, ast.Call)):
            words = {
                n.value for n in ast.walk(call)
                if isinstance(n, ast.Constant) and isinstance(n.value, str)
            }  # fmt: skip
            if hit := words & banned:
                wrong.append(f"{name}: {sorted(hit)}")
            if "merge" in words and "--ff-only" not in words:
                wrong.append(f"{name}: a merge without --ff-only")
    return wrong


NETWORK_GIT = {"fetch", "pull", "ls-remote", "push", "clone"}


def test_the_factory_makes_no_network_git_call() -> None:
    """681 R16: the factory reaches the remote only through `sdlc.py`'s commands: no git call in
    `plugins/factory/scripts/`, an argv list or a `_git`-like helper's arguments, names a verb
    that reaches the network."""
    found = []
    for path in sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")):
        for call in (n for n in ast.walk(_tree(path)) if isinstance(n, ast.Call)):
            name = getattr(call.func, "id", None) or getattr(call.func, "attr", None) or ""
            first = call.args[0] if call.args else None
            argv = first.elts if first is not None and _git_argv(first) else None
            if argv is None and "git" not in name.lower():
                continue
            words = {
                n.value for n in [*(argv or []), *call.args]
                if isinstance(n, ast.Constant) and isinstance(n.value, str)
            }  # fmt: skip
            # 769 R6: a `clone --local` copies a checkout on this machine, never the network.
            hit = words & NETWORK_GIT - ({"clone"} if "--local" in words else set())
            if hit:
                found.append(f"{path.name}:{call.lineno} {sorted(hit)}")
    assert not found, f"the factory reaches the network itself: {found}"
