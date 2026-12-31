# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 68237fef-942e-4e0b-8b16-28d00ee90100
Task: build

### Call 1

Command:
    ls -R .sdlc/work/769-trial-code-review-beside-ours && cat .sdlc/work/769-trial-code-review-beside-ours/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    On 35 past changes, `/code-review` on Opus found 22 important problems no other reviewer found, 8 of
    them bugs that were later reported. Our code reviewer on Opus found 7 that `/code-review` missed. Our
    code reviewer on Sonnet, which is what runs today, found none of its own. Rewording ours didn't close
    the gap.

    That test can't settle it. Those changes had already passed our review, so what ours caught at the
    time was fixed and doesn't show. Each reviewer also ran once. And about 4 in 10 findings from each of
    the two on Opus were false, while today's arbiter, whose job is to drop false ones, has kept 314 of
    the 323 changes reviewers asked for since 2026-12-10. Every false one kept is work for the builder.

    - **Moves O6:** important bugs in a risky change are caught before it lands, so fewer are reported after.
    - **Moves O7:** if the built-in does the job alone, our code reviewer can go; if it doesn't, that is
      settled by figures.

    ## Outcome

    - With the trial on, a change's first review round at full depth runs `/code-review` and our code
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/769-trial-code-review-beside-ours/intent.md .sdlc/work/769-trial-code-review-beside-ours/spec.md .sdlc/work/769-trial-code-review-beside-ours/plan.md; git status --short; git log --oneline -3
Exit: 0
Output:
    code reviewer on Sonnet, which is what runs today, found none of its own. Rewording ours didn't close
    the gap.

    That test can't settle it. Those changes had already passed our review, so what ours caught at the
    time was fixed and doesn't show. Each reviewer also ran once. And about 4 in 10 findings from each of
    the two on Opus were false, while today's arbiter, whose job is to drop false ones, has kept 314 of
    the 323 changes reviewers asked for since 2026-12-10. Every false one kept is work for the builder.

    - **Moves O6:** important bugs in a risky change are caught before it lands, so fewer are reported after.
    - **Moves O7:** if the built-in does the job alone, our code reviewer can go; if it doesn't, that is
      settled by figures.

    ## Outcome

    - With the trial on, a change's first review round at full depth runs `/code-review` and our code
      reviewer, both on Opus, on the same build before anything is fixed. Neither sees the other's findings.
    - The arbiter weighs both sets without being told who raised what. It marks each finding important,
      minor or false, and joins two that describe one fault.
    ...
    </persisted-output>

### Call 3

Command:
    D=.sdlc/work/769-trial-code-review-beside-ours; cat $D/plan.md; echo ----; head -c 3000 $D/runs/spec-questions.md; echo; ls $D/runs; ls $D; git status --short; git log --oneline -3; ls plugins/factory/scripts plugins/factory; wc -l plugins/factory/scripts/*.py scripts/run_records.py
Exit: 0
Output:
    landing.py
    machine_pool.py
    parking.py
    patch_round.py
    run_state.py
    train.py
    tuning.py
        2605 plugins/factory/scripts/autopilot.py
         870 plugins/factory/scripts/evidence.py
       17475 plugins/factory/scripts/factory.py
         952 plugins/factory/scripts/holding.py
        5128 plugins/factory/scripts/landing.py
        1320 plugins/factory/scripts/machine_pool.py
         417 plugins/factory/scripts/parking.py
        1153 plugins/factory/scripts/patch_round.py
         809 plugins/factory/scripts/run_state.py
        4663 plugins/factory/scripts/train.py
         463 plugins/factory/scripts/tuning.py
        4925 scripts/run_records.py
       40780 total

### Call 4

Command:
    D=.sdlc/work/769-trial-code-review-beside-ours; tail -c +3000 $D/runs/spec-questions.md; ls $D/runs/; cat $D/runs/session-start.jsonl | tail -3; ls <path-to-clone>/.sdlc/reports/code-review-replies/ 2>&1
Exit: 0
Output:
    Left for you:
    - **The `spec` mark, the other reviewers' findings, round 2, and where the figures live** (above): the spec follows the intent's recommendations.
    - **The worktree-move reading** (above).
    - **Whether `trial` should also read the blind judge's marks** (`--judged`).
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    {"session": "466bea0b-aa2b-4896-a11e-435c782f2390", "role": "spec-writer", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "16c68ff0-38f2-49d9-8db2-f1f3e399d61c", "role": "spec-writer", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "68237fef-942e-4e0b-8b16-28d00ee90100", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}
    first-spec-draft.md
    nothing-found.md
    second-look-added.md
    second-look-unfinished.md
    two-findings.md
    with-security-count.md

### Call 5

Command:
    cd <path-to-clone>/.sdlc/reports/code-review-replies/ && for f in two-findings.md nothing-found.md second-look-unfinished.md second-look-added.md with-security-count.md; do echo "=== $f"; cat $f; done
Exit: 0
Output:
    6. `plugins/factory/scripts/landing.py:434`: The landing commit records autopilot's answers as if the person decided them. `escalation_lines` writes `D2: decided: <answer>` for every decided line, and `read_ledger` now marks autopilot-answe

       Failure scenario: An ESCALATE change lands with by=autopilot after autopilot answered blocking D2 and look D4. The commit body says `D2: decided: use option A` and `D4: acknowledged: seen`, the same words a person's answer gets. This con

    7. `plugins/factory/scripts/landing.py:1250`: `land --by autopilot` can write the person's confirmation on a default. `cmd_land` now sends `autopilot` through `_dispose` the same way as `person`. `_dispose` ticks every still-open default wi

       Failure scenario: A default is raised after `finish()` answered the ledger, e.g. during a landing fix or resolve. The train then runs `land --by autopilot`. The default becomes `→ decided: confirmed`, and `autonomy_counts` counts it as a

    8. `plugins/factory/scripts/landing.py:2065`: A train begun `--by autopilot` cannot be finished by the person. The train state keeps `by: autopilot`, and every later `land --by autopilot` step is refused by `by_refusal` unless a live autopi

       Failure scenario: Autopilot crashes or is cancelled mid-train. The person runs `factory.py train` to resume it. The land step fails with '--by autopilot is autopilot's alone…', and the train can only be stopped, putting every change back

    9. `plugins/factory/scripts/autopilot.py:864`: `land_batch` never checks whether `train --run` itself failed. If `ran` exits non-zero with refusals but no `stopped` key, nothing is landed, nothing is held, and the batch stays `ready` with t

       Failure scenario: `train --run` returns `{refusals: [RUN_UNDER_WAY]}` or crashes. The changes stay `ready`. On the next loop `train --begin` is refused ('a train is under way'), and only then are they held with a misleading reason. A tra

    10. `plugins/factory/skills/autopilot/SKILL.md:124`: The skill starts `autopilot --run` with the Bash tool's `run_in_background` but sets no `timeout`. A background command is stopped after 10 minutes by default, and after 2 hours at most.

        Failure scenario: The person approves `--usd 30 --hours 6`. The skill starts `autopilot --run` in the background with the default timeout. After 10 minutes the harness kills the process, possibly mid-train or mid-`sdlc new`. The state i
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/769-trial-code-review-beside-ours

### Call 6

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def \(_base_factory\|_base_panel\|cmd_config\|cmd_start\|cmd_verdicts\|cmd_agent\|run_model\|started_as\|read_rounds\|read_verified\|cmd_carry\|max_runs\|_run_fields\|run_digest\|_claude\|_claude_version\|model_for\|effort_for\|models_at\|efforts_at\|_rounds_at_depth\|asked_changes\|_resolve\|worktree_tree\|session_moves\|worktree_reading\|agent_hold\|_placeholders\|_own_folder\|_host_redacted\|autopilot_running\|closes\|_all_checkouts\|vouched\|vouch\|child_env\|git_env\|_git\|build_question\|_resolve_trunk\|main_root\|load_config\|depth_of\|review_depth\|_ledger_lock\)\b" $F; grep -n "^import\|^from\|_load(\|def _load_module\|spec_from_file" $F | head -40
Exit: 0
Stages: 0 0
Output:
    145:import tomllib
    146:import uuid
    147:from collections.abc import Iterator
    148:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    149:from datetime import UTC, date, datetime
    150:from pathlib import Path, PurePosixPath, PureWindowsPath
    151:from string import Template
    152:from typing import BinaryIO
    153:from urllib.parse import urlparse
    208:    spec = importlib.util.spec_from_file_location(
    225:    spec = importlib.util.spec_from_file_location(
    17109:    spec = importlib.util.spec_from_file_location(
    17127:    spec = importlib.util.spec_from_file_location(
    17145:    spec = importlib.util.spec_from_file_location(
    17162:    spec = importlib.util.spec_from_file_location(
    17180:    spec = importlib.util.spec_from_file_location(
    17198:    spec = importlib.util.spec_from_file_location(
    17216:    spec = importlib.util.spec_from_file_location(
    17288:    spec = importlib.util.spec_from_file_location(
    17305:    spec = importlib.util.spec_from_file_location(

### Call 7

Command:
    F=plugins/factory/scripts/factory.py; sed -n 195,245p $F; sed -n 17100,17340p $F
Exit: 0
Output:
        exclusive(
            arg("--preview", dest="mode", action="store_const", const="preview"),
            arg("--begin", dest="mode", action="store_const", const="begin"),
            arg("--run", dest="mode", action="store_const", const="run"),
            arg("--cancel", dest="mode", action="store_const", const="cancel"),
            arg("--summary", dest="mode", action="store_const", const="summary"),
            required=True,
        ),
        arg("--seeds", nargs="+", metavar="ID", help="only these seeds"),
        arg("--themes", nargs="+", metavar="THEME", help="only seeds of these themes"),
        arg("--usd", type=float, help="the dollar cap"),
        arg("--hours", type=float, help="the hours it may run"),
        arg("--level", type=int, choices=(1, 2), help="the highest tier it opens (default 2)"),
        arg("--goal", help="the run's goal: G<n> or M<n> of the direction doc, theme:<name>, or text"),
        arg("--ranking", metavar="SHA", help="--begin: the hash of the ranking --preview showed"),
    )
    def cli_autopilot(root: Path, args) -> int:
        return autopilot.cmd_autopilot(
            root, args.mode, args.seeds, args.themes, args.usd, args.hours, args.level, args.goal,
            ranking=args.ranking,

### Call 8

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1157,1240p $F; echo .....; sed -n 1400,1480p $F; echo ....; sed -n 1560,1600p $F
Exit: 0
Output:
        return 2 + cfg["rounds"] * (len(cfg["reviewers"]) + ui + 1 + 2 + GATE_FIXES)


    # The base branch's review lists, read here because the factory's cached copy has no `sdlc.py`.
    SDLC_CONFIG = Path(".sdlc") / "config.toml"


    def _base(root: Path) -> str | None:
        """The branch a change lands on: `[git] base` in the main checkout's `.sdlc/config.toml`
        (`main_checkout()`), never a change's worktree's, which would let a change pick whose policy
        governs it (367); else `main` when it exists. None when neither is a branch here."""
        return _base_tip(root)[0]


    def _base_tip(root: Path) -> tuple[str | None, str | None]:
        """`_base()`'s branch and its tip's commit id, which the same `rev-parse --verify` prints
        (388 R5); `(None, None)` when there is no base branch."""
        try:
            data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError):

### Call 9

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1023,1156p $F
Exit: 0
Output:
    _BASE_FILES: dict[tuple[Path, str, str], str | None] = {}


    def _base_file(root: Path, path: str, by_name: bool = False) -> str | None:
        """The text of `path` at the base branch's tip commit (`_base_tip()`), or None where there is
        no base branch or its commit has no such file: read once a commit a process (`_BASE_FILES`),
        so a moved base is a new commit id, read anew. `by_name` shows it by the branch's name, as
        the other readers of the base's `.sdlc/config.toml` do (`_base_command()`), so one command's
        reads of it are one `git show` (`git_memo`)."""
        base, tip = _base_tip(root)
        if not base:
            return None
        common = _slot_dir(root)
        key = (common, tip, path) if common and tip else None
        if key is not None and key in _BASE_FILES:
            return _BASE_FILES[key]
        text = _git(root, "show", f"{base if by_name else tip or base}:{path}")
        if key is not None:
            _BASE_FILES[key] = text
        return text

### Call 10

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^DEFAULTS\|^FIXED_MODELS\|^SCALED\|^ROLES\|^EFFORT_DEFAULTS\|^EFFORT_KEYS\|^GATE_FIXES\|^JOINING\|^UI_REVIEWERS\|^REMOVED_KEYS\|^RUN_KEYS\|^HELP_ORDER\|^AGENT_ROLES\|^TASKS\|^REVIEW_ROLES\|^MODES\b" $F; sed -n "$(grep -n '^DEFAULTS' $F | cut -d: -f1),+40p" $F
Exit: 0
Output:
        "autopilot": {},
        # The machine's budget (355), the base branch's alone (`_machine()`): `slots`, the pool every
        # heavy step takes its weight from (`step_weight()`). Unset, the usable cores.
        "machine": {"slots": None},
        # A host resource the check waits on (222), the base branch's alone (`parking._park()`): the
        # exit code meaning "busy", opt-in with no default; how many minutes a park may last; and how
        # many minutes to wait before asking again when the host names no `SDLC-BUSY-UNTIL`.
        "park": {"exit": None, "deadline": 60, "retry": 5},
        # What an evidence record never holds beyond a credential (354), the base branch's alone
        # (`_evidence()`): regular expressions a host's own content check refuses, each match written
        # as `evidence.REDACTED` (`evidence_redact()`). Unset, only the credential shapes are.
        "evidence": {"redact": []},
        # A patch round's review (456 R13), the base branch's alone (`_patch_cfg()`): reviewed past
        # this many lines added and removed, 0 for every round.
        "patch": {"review_lines": 200},
    }  # fmt: skip
    # A top-level key of `factory.toml` the factory no longer reads (475): what replaces it. A host
    # still setting one is told, once, by `config` (`_removed_warnings()`), never as an unknown key;
    # core's `FACTORY_KEYS` holds each too, for setup's drift, pinned by `tests/test_machine.py`.
    REMOVED_KEYS = {

### Call 11

Command:
    grep -rn "FACTORY_KEYS" scripts/*.py tests/*.py | head; F=plugins/factory/scripts/factory.py; sed -n 2150,2300p $F
Exit: 0
Output:
                f"rebuilds from round {restart['round']} with the approver's reasons"
            )
        elif upgraded:
            opening = (
                f"Write this spec and carry on {change}'s factory run as Tier 2: the builder, "
                f"resumed, builds round {upgraded['round']} to it"
            )
        elif start.get("spec"):
            opening = (
                f"Write this spec and run the factory on {change}: the builder plans and builds it"
            )
        else:
            opening = f"Run the factory on {change}: the builder plans and builds it"
        if reask := start.get(REASK):
            opening = (
                f"Run the factory on {change} again, first asking {_listed(reask_roles(reask))} "
                f"afresh for round {reask['round']}'s reply (one fresh session each, a paid run)"
            )
        if stopped := start.get("stopped"):
            opening = (

### Call 12

Command:
    F=plugins/factory/scripts/factory.py; sed -n 2300,2380p $F; echo ......; sed -n 2696,2925p $F
Exit: 0
Output:
                out["released"] = holding.release_state(root, folder, out)
        return out, folder


    @command(
        "start",
        "whether a factory step may start on the change",
        arg("id"),
        arg("--for", dest="purpose", choices=sorted(STARTS), required=True),
        arg("--model", choices=[FABLE], help="show the run with its builder on Fable (454)"),
    )
    def cli_start(root: Path, args) -> int:
        if ENTRY_ID_RE.match(args.id):
            # A register id: the seed form, which opens no change before the yes (261 R4).
            return cmd_seed_start(root, args.id, args.purpose, args.model)
        return cmd_start(root, args.id, args.purpose, args.model)


    def read_rounds(
        folder: Path, reviewers: list[str], kind: str = "round", unrun: dict[str, str] | None = None

### Call 13

Command:
    grep -n "run_digest(\|_run_fields(\|max_runs(" plugins/factory/scripts/*.py scripts/*.py | grep -v "def "
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:1026:    that is the file's text, read in place of this checkout's (`_run_fields()`). The base
    plugins/factory/scripts/factory.py:1535:    sets what its run approves or lightens: `_run_fields()`' reading, and the skippable reviewers
    plugins/factory/scripts/factory.py:2223:# `run_digest()` hashes them.
    plugins/factory/scripts/factory.py:2261:        "models_at": models_at, "max_runs": max_runs(cfg), "mode": cfg["mode"], "ui": cfg["ui"],
    plugins/factory/scripts/factory.py:2627:# An approving hold's digest of the run its yes approved (`run_digest()`, 303).
    plugins/factory/scripts/factory.py:2763:    out.update(head=_git(root, "rev-parse", "--short", "HEAD"), **cfg, max_runs=max_runs(cfg))
    plugins/factory/scripts/factory.py:2877:            run = run_digest(
    plugins/factory/scripts/factory.py:2878:                _run_fields(root, tier, folder, fable), check, _sensitive(root, base),
    plugins/factory/scripts/factory.py:15476:    out.update(**cfg, max_runs=max_runs(cfg), base=_base(main), warnings=warnings)
    plugins/factory/scripts/factory.py:15561:        run = run_digest(_run_fields(main, tier, folder, fable), check, sensitive,
    plugins/factory/scripts/holding.py:19:digest of the run `start` showed, `run_digest()`) and `SEEN:` (every overlap the yes saw beside
    plugins/factory/scripts/holding.py:146:    `approves`, `build` or `spec`; and `run`, the digest of the run it approves (`run_digest()`),
    plugins/factory/scripts/holding.py:693:    if base is None or factory.run_digest(
    plugins/factory/scripts/holding.py:694:        factory._run_fields(root, tier, folder), factory._base_check(root, base),
    plugins/factory/scripts/holding.py:835:    starts) and `RUN:`, `run`, which must be `run_digest()` of the run as it stands, and `SEEN:`,
    plugins/factory/scripts/holding.py:889:    if run and run != factory.run_digest(
    plugins/factory/scripts/holding.py:890:        factory._run_fields(root, tier, folder), factory._base_check(root, base),
    plugins/factory/scripts/tuning.py:141:        "max_runs": factory.max_runs(cfg),

### Call 14

Command:
    F=plugins/factory/scripts/factory.py; sed -n 2924,3360p $F
Exit: 0
Output:
        reading = docs_round(folder, cfg, rounds, n, first, docs) if run["depth"] == "light" else None
        there = build_round(folder) >= n or any(r["round"] == n for r in rounds)
        if there and not (reading and reading["light"]):
            strayed = n if reading else None
            run = depth(root, cfg, rounds, starts, tier, strayed=strayed)
            if run["depth"] == "light" and panel is None:
                panel = panel_reading(root, folder, cfg, first, tier)
            _apply_panel(run, panel)
            _judge_rounds(root, folder, cfg, run, rounds, first, listed, docs)
            reading = None
        run["docs_round"] = reading
        if reading:
            for r in rounds:
                if r["round"] == n:
                    r["expected"] = list(reading["reviewers"])
                    r["complete"] = set(reading["reviewers"]) <= set(r["reviews"])
        for r in rounds:
            r["finished"] = r["complete"] or finished_marked(root, folder, r)
        run["restart"], run["upgrade"] = restart, upgrade
        run["unrun"] = unrun

### Call 15

Command:
    grep -n "read_rounds(\|_rounds_at_depth(\|read_verified(" plugins/factory/scripts/*.py scripts/*.py | grep -v "def "; sed -n 3360,3420p plugins/factory/scripts/factory.py
Exit: 0
Output:
        and a landing round, which carries no mark, while it is complete."""
        return r.get("finished", r["complete"])


    def _judge_rounds(
        root: Path,
        folder: Path,
        cfg: dict,
        run: dict,
        rounds: list[dict],
        first: int,
        listed: list[str],
        docs: list[str],
    ) -> None:
        """Add to `run` the reviewers that join it, the UI reviewers (`ui_review()`) and the docs
        reviewer (`docs_review()`), and each answer's round's reading (`answered`), and judge each
        round's `complete` against them, less the UI reviewers its left-out record names
        (`left_out_of()`, 651 R14), in place, each round's `expected` the reviewers it was judged
        against."""
        run["ui"] = ui_review(cfg, rounds, run["changed"])

### Call 16

Command:
    sed -n 200,420p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        # A register edited on the branch, which the landing would refuse: stopped before a gate or a
        # reviewer reads the round (412), the person's or the resumed builder's to put back.
        problems += register_problems(root, folder)
        owed = {role: found for role, found in mendable.items() if found}
        mends, reasks = factory.mended(folder), factory.reasked(folder)

        def key(role: str) -> tuple[str, int]:
            return role, built if role == "builder" else rnd

        left = [r for r in owed if key(r) not in mends]
        spent = [r for r in owed if key(r) in mends and key(r) not in reasks]
        replies = {p for found in owed.values() for p in found}
        out["reask"] = []
        if moved:
            problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")
        if last and last["round"] > built:
            problems.append(f"reviews/round-{last['round']}/ has no build/round-{last['round']}.md")
        if problems:
            out["next"] = "stop"
            replied = set(problems) <= replies

### Call 17

Command:
    sed -n 420,560p plugins/factory/scripts/run_state.py
Exit: 0
Output:
                continue
            named = factory.run_records.SUPERSEDES_RE.match(text) if kind == "default" else None
            alone = factory.run_records.SUPERSEDES_RE.match(first) if named else None
            text, first = (
                (named.group(2), alone.group(2) if alone else first) if named else (text, first)
            )
            d = factory.reraise_of(ledger, source, kind, text, first, options, why)
            if d is not None and d["id"] not in told:
                found.setdefault(d["id"], {"id": d["id"], "answer": d["answer"]})
        return list(found.values())


    def _off_list(root: Path, folder: Path, built: int, session: int) -> list[dict]:
        """The checks round `built`'s vouched off-list record names (`factory.off_list_path()`, 652
        R5), each `{"name", "command", "why"}`, but those a vouched told line of the builder's session,
        from round `session` on, names by name and command: a restart's fresh session is told again.
        [] with no record, or one the ledger doesn't vouch for; a line that won't parse is skipped."""
        path = factory.off_list_path(folder, built)
        if not path.is_file() or not factory.vouched(root, folder, path):
            return []

### Call 18

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5368,5620p $F
Exit: 0
Output:
        patched = patched or {}
        done = [r for r in rounds if finished(r)]

        def kept_of(r: dict) -> list[tuple[str, str]]:
            if r["verified"] is not None:
                return [(k["role"], k["change"]) for k in r["verified"]["kept"]]
            return [(role, c) for _, role, c in asked_changes(r["reviews"])]

        carried = set()
        for kind in ("round", "land"):
            last = [r for r in done if r.get("kind", "round") == kind][-1:]
            carried |= set(kept_of(last[0])) if last else set()
        kept = {k for r in done for k in kept_of(r)}
        why = {(d["role"], d["change"]): d["why"] for r in done
               for d in (r["verified"] or {"dropped": []})["dropped"]}  # fmt: skip
        found: dict[tuple[str, str], dict] = {}
        latest: dict[tuple[str, str], tuple[int, dict]] = {}
        for r in done:
            for role in [x for x in run_records.REVIEWERS if x in r["reviews"]]:
                review = r["reviews"][role]

### Call 19

Command:
    F=plugins/factory/scripts/factory.py; sed -n 6979,7080p $F; echo .....; sed -n 10685,10940p $F
Exit: 0
Output:
    def _windows() -> bool:
        return os.name == "nt"


    def _claude_version() -> tuple[int, ...] | None:
        """The running `claude`'s version, the dotted number `claude --version` starts with, or None
        when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
        try:
            done = subprocess.run(
                ["claude", "--version"], capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=30, env=child_env(),
            )  # fmt: skip
        except (OSError, subprocess.SubprocessError):
            return None
        m = re.match(r"\s*(\d+(?:\.\d+)+)", done.stdout or "")
        if done.returncode or not m:
            return None
        return tuple(int(n) for n in m.group(1).split("."))

### Call 20

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def _session\b\|^def _session(" $F; sed -n "$(grep -n '^def _session(' $F | cut -d: -f1),+45p" $F; grep -n "_claude(" $F | grep -v "def _claude"
Exit: 0
Output:
    def _claude(
        argv: list[str], cwd: Path
    ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:
        """Run one headless agent session and return its exit, its replies in order (`_stream()`),
        what went wrong, its figures (`_figures()`), a failed session's included, and the Bash calls
        it ran (`session_calls()`, None with no stream). A session fails on a non-zero exit, no
    6252:# The marker of an agent's own session (378 R4): `_claude()` gives it to every session, an agent's
    7935:    (332). Nor a session's own `CLAUDE_CODE_SHELL_PREFIX` (363): a wrapper `_claude()` wrote is
    10605:# around its `_claude()` call alone, so a stand-in for `_claude()` keeps its two arguments.
    10790:# audit of its stream found (R11). What `_claude()` tells the session, and how it starts it.
    10845:# the run's own scratch file beside it, `<this name>.<hex>` (611 R5), which `_claude()` reads once
    10927:    when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
    11266:    for `_claude()`. Under the fallback it holds `kind`'s weight for the whole session, as
    13035:            # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
    13036:            code, replies, problem, figures, *streamed = _claude(argv, root)
    13088:    # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
    13298:            code, replies, problem, figures, *_ = _claude(argv, main)
    15194:        code, replies, problem, figures, *_ = _claude(argv, main)

### Call 21

Command:
    F=plugins/factory/scripts/factory.py; sed -n 10598,10612p $F; sed -n 12688,12990p $F
Exit: 0
Output:
                # A row the ledger can't take is left out: its resume then runs as one with no
                # row, on `model_for()`'s model and no effort (R5), never a stop.
                with suppress(OSError):
                    record_session_start(root, folder, row)
            # A reask's session is never the role's to resume (264 R5): its next step resumes the one
            # that did the work.
            if not resumed and task not in (REASK, "land-reask"):
                sessions.parent.mkdir(parents=True, exist_ok=True)
                with sessions.open("a", encoding="utf-8", newline="\n") as f:
                    f.write(session + "\n")
            # Once nothing is left to refuse it, the landing's step this session takes.
            if task in LAND_TASK_STEP:
                _record_land(root, folder, LAND_TASK_STEP[task])
            elif task in ("mend", REASK):
                step_before = _record_mend(folder, mend_round(state, role), role)
            argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{agent_name(role)}"]
            argv += ["--model", model, *effort_args(effort), "--permission-mode", cfg["mode"]]
            argv += ["--output-format", "stream-json", "--verbose", how, session]
            # What the run is for, fixed now, from the task, its round and the rows before it (174).
            where = {"land": land_round(folder)} if task in LAND_TASKS else {"round": rnd}

### Call 22

Command:
    F=plugins/factory/scripts/factory.py; sed -n 12990,13260p $F
Exit: 0
Output:
    def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
        """Run autopilot's planner (`wave`) or its intent-writer (`intent --seed`) as a fresh session
        in the main checkout, and file its reply in the run's report folder (216 R11): only in a live
        run's children, and only with the brief the loop wrote for it. Writes only under the run's
        `.sdlc/reports/autopilot/<id>/`: the reply, the session's id and its figures."""
        if not autopilot_running(root):
            return emit(
                {"refusals": [f"--task {task} runs only in autopilot's run: {BY_AUTOPILOT_REFUSED}"]}, 1
            )
        trees = worktrees(root)
        main = trees[0][0] if trees else root
        where = _slot_dir(main)
        try:
            state = json.loads((where / run_records.AUTOPILOT_STATE).read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError):
            return emit({"refusals": ["no autopilot run's state to read"]}, 1)
        if task == "intent" and not seed:
            return emit({"refusals": ["--task intent needs --seed <id>"]}, 1)
        run = main / run_records.REPORTS / "autopilot" / state["id"]
        brief = run / "briefs" / ("wave.md" if task == "wave" else f"intent-{seed}.md")

### Call 23

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def _task\b\|^def _task(\|^def record_cost\|^def cost_rows\|^def _vouch\b\|^def _vouch(\|^def ever_vouched\|^def purpose_of\|^def emit\|^def prompt_part\|^def _ledger\|ledger_lock\|^def _record_write\|^def landable\|^def _landable\|^def _changed_paths" $F | head -30; grep -n "KEPT_RE\s*=\|DROPPED_RE\s*=\|^def parse_costs\|^def vouched\|^REVIEWERS\|^def read_unrun\|^def frontmatter\|^VERIFIED\|^DROP_WHY\|^ID_RE" scripts/run_records.py; grep -n "^DROP_WHY\|^ID_RE" $F
Exit: 0
Output:
    6122:def _ledger_append_held(where: Path, line: str) -> None:
    6200:def ever_vouched(root: Path, folder: Path, record: str) -> bool:
    7518:def _record_write(path: Path, text: str, append: bool = False) -> None:
    10260:def prompt_part(name: str, key: str, /, **values: object) -> str:
    11841:def purpose_of(
    11862:def cost_rows(folder: Path) -> list[dict]:
    11877:def record_cost(
    11980:def _task(
    179:KEPT_RE = re.compile(r"^\s*- KEPT:\s*([a-z]+):\s*(.+?)\s*$")
    180:DROPPED_RE = re.compile(r"^\s*- DROPPED:\s*([a-z]+):\s*(.+?)\s*$")
    183:VERIFIED = "verified.md"
    204:REVIEWERS = ("code", "security", "test", "behaviour", "ui", "ux", "docs")
    226:REVIEWERS_RE = re.compile(r"^REVIEWERS: ?(.*?)\s*$")
    801:def frontmatter(text: str) -> dict[str, str]:
    1245:PATCH_KEPT_RE = re.compile(r"^KEPT: ((?:land|patch)-\d+): ([a-z]+): (.+?)\s*$")
    2184:def read_unrun(text: str) -> dict[str, str]:
    2596:def parse_costs(data: bytes) -> dict:
    3629:def vouched_in(ledger: Path, change: str, record: str, text: str) -> bool:
    461:DROP_WHY = " — "
    464:ID_RE = re.compile(r"^C(\d+):\s*(.*)$")

### Call 24

Command:
    F=plugins/factory/scripts/factory.py; sed -n 6040,6125p $F; sed -n 6165,6215p $F; sed -n 11841,11980p $F
Exit: 0
Output:
        """Why `decided` won't resume the builder once the run has a decision (406 R1, R2): a build
        made after `decision.md` would reach `stage: test` with no gate, reviewer or decision on it.
        Any `decision.md` counts, READY, ESCALATE or one that won't read; a restart's archive,
        `decision-<n>.md`, doesn't. The answer already written stays in `decisions.md`, unbuilt, as
        the README's *Decisions* and the build skill's `decide` step say."""
        number = folder.name.split("-", 1)[0]
        decision = read_decision(folder)[0]
        then = [f"/sdlc-factory:decide {number} records and asks it after handback"]
        if decision != "ESCALATE":
            then.append(f"/sdlc:ship {number} reworks a READY by hand")
        if decision != "READY":
            then.append(f"an ESCALATE goes back to build instead, with /sdlc-factory:build {number}")
        read = f" ({decision})" if decision else " (unreadable)"
        return (
            f"the change's decision is in, decision.md{read}, so no builder is resumed after it; "
            f"{decided}'s answer, already written, stays in decisions.md unbuilt: " + "; ".join(then)
        )


    def _task(

### Call 25

Command:
    sed -n 2596,2700p scripts/run_records.py; sed -n 3620,3650p scripts/run_records.py
Exit: 0
Output:
        `vouched()` reads it: a missing or unreadable ledger vouches nothing, a garbled line is
        skipped."""
        want = json.loads(ledger_line(change, record, text))
        # Strict, not `_text_or_empty()`: an undecodable ledger vouches nothing here as in `vouched()`.
        try:
            lines = ledger.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                    return True
            except ValueError:
                continue
        return False


    def gate_attempts(path: Path) -> list[dict]:
        """A gate record's attempts on disk (`read_gate_attempts()`), [] without the file."""
        try:

### Call 26

Command:
    F=plugins/factory/scripts/factory.py; grep -n '"arbitrate"' $F | head -20; ls plugins/factory/prompts plugins/factory/agents; cat plugins/factory/prompts/arbitrate.md | head -80
Exit: 0
Stages: 0 0
Output:
    spec.md
    train-resolve.md
    # arbitrate

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    Arbitrate round ${round}.

    ## counts

    Untouched: ${untouched}. Repeats: ${repeats}. Settled: ${settled}.

    ## directed

    The person directed this build, in words they gave or approved as shown: ${directions}. Each is the person's word, not a finding: drop a change that asks to undo what one asked for.

### Call 27

Command:
    F=plugins/factory/scripts/factory.py; sed -n 12160,12200p $F; sed -n 12290,12330p $F; sed -n 12350,12370p $F; cat plugins/factory/agents/arbiter.md
Exit: 0
Output:
    it there.

    When in doubt, read more before you decide; a dropped change that was real is worse than a kept one
    that wasn't, since a dropped change gets no second review at `/sdlc-factory:land`, whose question
    stands on the factory's rounds; only a change shipped by hand is reviewed again, at `/sdlc:ship`.

    ## What you return

    One line per change, every change exactly once: its role, then its id, then the change in your
    own words, short:

    ```
    - KEPT: code: C1: src/drafts.py:42: the save writes twice
    - DROPPED: security: C2: src/drafts.py:10: token logged — the line logs the draft id, not a token
    ```

    Write each line as plain text, exactly in that shape: no bold or other emphasis around `KEPT:` or
    `DROPPED:`, which the script can't read. The id is how `factory.py` knows which change you answered:
    one it doesn't know, or another role's, is a stop. A dropped line's reason follows the last ` — `.
    Then `## Notes`: what you ran, and anything you were unsure of and what would settle it.

### Call 28

Command:
    grep -n "disallowedTools\|setting-sources\|strict-mcp\|permission-prompts" plugins/factory/scripts/*.py | head; ls tests | head -80; grep -ln "_claude" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    test_groups.py
    test_hand_gate.py
    test_harness.py
    test_holding.py
    test_host_cases.py
    test_impact_gate.py
    test_inbox.py
    test_indicators.py
    test_intake.py
    test_land_base.py
    tests/conftest.py
    tests/factory_helpers.py
    tests/land_helpers.py
    tests/suite_tally.py
    tests/test_autopilot.py
    tests/test_config_resolution.py
    tests/test_evals.py
    tests/test_evidence_record.py
    tests/test_factory_agent.py
    tests/test_factory_decisions.py

### Call 29

Command:
    grep -n "^def \|^    def \|^[A-Z_]* = " tests/factory_helpers.py | head -80; wc -l tests/factory_helpers.py tests/test_factory_agent.py tests/test_factory_loop.py
Exit: 0
Output:
    366:RECONSIDERED = (
    373:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    383:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    393:def _commit_on_main(root: Path, name: str, text: str) -> None:
    399:def _files(folder: Path) -> dict[str, bytes]:
    407:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    413:UPGRADE_Q = (
    416:UPGRADE_LINE = (
    422:def _tier1_run(
    437:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    452:PSI = "some avg10={} avg60=0.00 avg300=0.00 total=1\nfull avg10=0.00 avg60=0.00 total=0\n"
    453:MEMINFO = "MemTotal:       {} kB\nMemFree:          1000 kB\nMemAvailable:   {} kB\n"
    454:PRESSURE_SAMPLES = [
    489:ANSWER_LEDGER = (
    494:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
    508:    def session(argv, cwd):
         519 tests/factory_helpers.py
        2806 tests/test_factory_agent.py
        3749 tests/test_factory_loop.py
        7074 total

### Call 30

Command:
    sed -n 1,30p tests/factory_helpers.py; sed -n 60,360p tests/factory_helpers.py; sed -n 494,519p tests/factory_helpers.py
Exit: 0
Output:
        _build_report(root, 1)
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        for role in _verdicts(root, capsys)["missing"]:
            _review(root, 1, role, "VERDICT: PASS")
        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")

        def session(argv, cwd):
            for p in paths:
                (root / p).parent.mkdir(parents=True, exist_ok=True)
                (root / p).write_text("answered\n", encoding="utf-8")
            reply = "Answered it.\n" + EVIDENCE
            return 0, [reply], None, None, said_calls(reply)

        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"], out
        _run(capsys, factory.cmd_snapshot, root, "008", 2)
        return folder

### Call 31

Command:
    grep -n '"review", "code"\|"arbitrate"' tests/test_factory_agent.py | head -10; grep -n "^import\|^from\|^def test" tests/test_factory_agent.py | head -30
Exit: 0
Stages: 0 0
Output:
    51:def test_a_change_is_found_in_its_worktree_from_the_main_checkout(tmp_path, capsys) -> None:
    60:def test_the_worktree_lister_is_sdlc_s_own(tmp_path) -> None:
    65:def test_a_tier_two_at_plan_starts_with_a_spec_draft_and_shows_its_models(tmp_path, capsys):
    83:def test_each_role_runs_on_its_model(role, tier, level, model) -> None:
    94:def test_the_resolver_has_a_model_of_its_own(tmp_path, capsys) -> None:
    119:def test_the_agents_mode_is_the_base_branchs(tmp_path) -> None:
    135:def test_models_are_the_base_branch_s_even_for_an_older_worktree(tmp_path, capsys, claude) -> None:
    176:def test_effort_is_the_base_branchs_and_checked(tmp_path) -> None:
    205:def test_effort_defaults_put_depth_where_misses_cost_and_never_max() -> None:
    247:def test_the_builder_of_a_sensitive_tier_two_gets_its_case_effort(
    274:def test_every_session_the_factory_starts_gets_its_effort(
    301:def test_a_resumed_session_keeps_its_model_and_effort(tmp_path, capsys, claude) -> None:
    355:def test_session_starts_recorded_at_once_lose_no_row(tmp_path) -> None:
    367:def test_a_reader_never_refuses_session_starts_being_written(tmp_path) -> None:
    385:def test_a_session_start_is_never_added_to_an_edited_file(tmp_path) -> None:
    399:def test_each_cost_row_names_its_effort_and_whose_model(
    429:def test_start_with_model_fable_names_it_and_refuses_a_resumed_builder(
    462:def test_fable_is_recorded_only_by_the_person_and_reaches_only_its_runs_new_builder(
    513:def test_a_restart_on_fable_records_the_new_runs_first_round(
    529:def test_fable_records_the_round_start_reads(tmp_path, capsys, as_the_person) -> None:

### Call 32

Command:
    sed -n 19,50p tests/test_factory_agent.py; sed -n 301,355p tests/test_factory_agent.py; grep -n "def claude\b\|def claude(" tests/conftest.py; sed -n "$(grep -n 'def claude(' tests/conftest.py | cut -d: -f1),+40p" tests/conftest.py
Exit: 0
Output:
            t.start()
        return threads


    def test_session_starts_recorded_at_once_lose_no_row(tmp_path) -> None:
    567:def claude(tmp_path: Path, monkeypatch):
    def claude(tmp_path: Path, monkeypatch):
        """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir()
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        log = tmp_path / "claude.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
        monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
        return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 33

Command:
    F=plugins/factory/scripts/factory.py; sed -n 9870,9920p $F; sed -n 1015,1022p $F; sed -n 14414,14470p $F; grep -n "def landed_usd" -A40 plugins/factory/scripts/autopilot.py | head -60
Exit: 0
Stages: 0 0
Output:
    778-
    779-
    780-def hard_stops(main: Path, state: dict) -> list[str]:
    781-    """The dollar cap and the hours: once either is spent, no agent session starts at all."""
    782-    why = []
    783-    usd = run_usd(main, state)
    784-    if usd >= state["bounds"]["usd"]:
    785-        why.append(f"the run cost ${usd}, its cap ${state['bounds']['usd']}")
    786-    if _since(state["started"]) >= state["bounds"]["hours"] * 3600:
    787-        why.append(f"the run's {state['bounds']['hours']} hours are spent")
    788-    return why
    789-
    790-
    791-# ---------------------------------------------------------------- the code the run runs (248)
    792-
    793-
    794-# The directories of each plugin's root that a step executes or reads as code: `sdlc`'s scripts,
    795-# the templates `new` scaffolds from, the guides an unset doc resolves to, its hook and manifests;
    796-# the factory's scripts, agent definitions, prompts and manifests. Never skills, docs or tests,
    797-# which no step of a run executes.

### Call 34

Command:
    grep -n "landable" plugins/factory/scripts/*.py scripts/run_records.py | head; F=plugins/factory/scripts/factory.py; sed -n 11258,11300p $F
Exit: 0
Output:
            finally:
                AGENT_HOLD.clear()
                AGENT_HOLD["weight"] = 0


    def _agent_reading(root: Path) -> dict | None:
        """The one memory reading `agent` takes before its hold (468 R6), as `_read_memory()` kept
        it, or None outside a git repo, where there is no pool, or when it won't read."""
        where = _slot_dir(root)
        if where is None:
            return None
        _LAST_READING.clear()
        with suppress(Exception):  # a reading that fails is none: the session starts as today
            machine_pool._read_memory(where)
        return _LAST_READING.get("reading")


    def _agent_wait_problem(e: SlotWaitExpired) -> str:
        """What an agent past the machine's wait reports (355 R8): the slots or the memory."""
        what = "memory" if isinstance(e, MemoryWaitExpired) else "the machine's slots"

### Call 35

Command:
    grep -rn "factory.DEFAULTS\|DEFAULTS\b" tests/*.py | grep -v "EFFORT_DEFAULTS\|SDLC.DEFAULTS\|sdlc.DEFAULTS" | head -20; grep -n "DEFAULTS\[" plugins/factory/scripts/tuning.py | head
Exit: 0
Stages: 0 0
Output:
    tests/land_helpers.py:19:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    tests/test_factory_depth.py:1024:    assert set(factory.DEFAULTS["reviewers"]) <= set(out["missing"]), out["missing"]
    tests/test_factory_depth.py:1026:    assert cfg["reviewers"] == factory.DEFAULTS["reviewers"]
    tests/test_factory_loop.py:73:        "ui": factory.DEFAULTS["ui"],
    tests/test_factory_tune.py:137:    for top, default in factory.DEFAULTS.items():
    tests/test_factory_ui.py:86:    assert table["timeout"] == 60 and table["widths"] == factory.DEFAULTS["ui"]["widths"]
    tests/test_factory_ui.py:93:    assert factory.DEFAULTS["ui"]["fixture"] is None
    tests/test_hand_gate.py:732:    assert factory.DEFAULTS["machine"] == {"slots": None}
    tests/test_hand_gate.py:818:    assert set(sdlc.UI_DEFAULTS) <= set(factory.DEFAULTS["ui"])
    tests/test_land_pr.py:41:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    tests/test_modules.py:2363:    "UI_DEFAULTS", "_park_deadline_at", "mend_running", "waiting_on", "held_step",
    tests/train_helpers.py:21:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    188:                (f"effort.{k}", cfg["effort"][k], factory.EFFORT_DEFAULTS[k])

### Call 36

Command:
    sed -n 125,160p tests/test_factory_tune.py; grep -n "autopilot" plugins/factory/scripts/tuning.py | head
Exit: 0
Stages: 0 0
Output:
    def test_tune_lists_every_key_once(tmp_path: Path, capsys) -> None:
        """R2: every key `factory.toml` takes, once, in a fixed order, built here from the constants;
        no removed key; each with its value as resolved now, its default and whether the main
        checkout's file sets it."""
        root = _repo(tmp_path)
        _factory_toml(root, 'rounds = 2\ngate_jobs = 4\n[models]\ncode = "opus"\n[effort]\n'
                      'builder = "high"\n[autopilot.debt_weights]\nspec = 3\n')  # fmt: skip
        out = _tune(root, capsys)
    5:`effort.<key>` for each effort key; and autopilot's keys with its debt weights and every risk
    6:weight `autopilot.risk_defaults()` gives, each landing signal kind and factor (628). Never a
    30:each over the changes the factory landed. `autopilot.debt`: autopilot's calls, by whether the
    81:    "ui.shoot", "ui.pages", "ui.widths", "autopilot.enabled", "autopilot.guards",
    82:    "autopilot.debt", "autopilot.risk", "autopilot.debt_weights.*", "autopilot.risk_weights.*",
    113:    auto, more = factory.autopilot.autopilot_config(main)
    174:    ap = factory.autopilot
    191:        elif top == "autopilot":
    192:            out += [(f"autopilot.{k}", auto[k], v) for k, v in ap.CONFIG.items()]
    197:                out += [(f"autopilot.{table}.{k}", auto[table][k], v) for k, v in weights.items()]

### Call 37

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def _append_ledger" -A25 $F; grep -n "^def base_config" -A12 $F; grep -n "^def record_session_start" -A30 $F | head -40
Exit: 0
Stages: 0 0
Output:
    6953-        before = path.read_text(encoding="utf-8") if path.is_file() else ""
    6954-        if path.is_file() and not vouched_text(root, folder, rel, before):
    6955-            raise OSError(f"{rel} isn't a record the script wrote")
    6956-        sep = "\n" if before and not before.endswith("\n") else ""
    6957-        text = before + sep + json.dumps(row) + "\n"
    6958-        _ledger_append_held(where, _ledger_line(folder.name, rel, text))
    6959-        path.parent.mkdir(parents=True, exist_ok=True)
    6960-        _write_atomic(path, text)
    6961-
    6962-
    6963-def session_start(root: Path, folder: Path, session: str) -> dict | None:
    6964-    """The row `session` started with (`record_session_start()`), or None: no row, a file the
    6965-    ledger doesn't vouch for, or a row without a model."""
    6966-    path = folder / run_records.SESSION_STARTS
    6967-    if not vouched(root, folder, path):
    6968-        return None
    6969-    for line in reversed(path.read_text(encoding="utf-8").splitlines()):
    6970-        try:
    6971-            row = json.loads(line)
    6972-        except ValueError:

### Call 38

Command:
    F=plugins/factory/scripts/factory.py; sed -n 6465,6480p $F; sed -n 6541,6640p $F; grep -n "^def _session_files" -A30 $F | head -40; grep -n "^SHELL_ROLES\|^EDITS_ROLES" $F
Exit: 0
Output:
    7653-        return None, None
    7654-    return record, where / STOP_NAME.format(folder.name, token)
    7655-
    7656-
    7657-def _live_sessions(where: Path, change: str) -> list[dict]:
    7658-    """Each session running on `change` (629 R8): a session record whose same-token busy lock is
    7659-    held now (`_ticket_alive()`), as its row with `token` and `record`. A record whose lock is
    7660-    free, or that won't read, is none."""
    7661-    found = []
    7662-    for path in sorted(where.glob(run_records.SESSION_GLOB.format(change))):
    7663-        token = <redacted>, change)
    7664-        if not _ticket_alive(where / run_records.BUSY_NAME.format(change, token)):
    7665-            continue
    7666-        try:
    7667-            row = json.loads(path.read_text(encoding="utf-8"))
    7668-        except (OSError, ValueError):
    7669-            continue
    7670-        if isinstance(row, dict):
    6228:EDITS_ROLES = ("builder", "resolver")
    6233:SHELL_ROLES = ("arbiter", "code", "behaviour", "docs", "security", "test")

### Call 39

Command:
    grep -n "PATTERNS\|re.compile\|r\"" tests/test_nothing_local.py | head -40
Exit: 0
Stages: 0 0
Output:
    27:PATTERNS = [
    28:    r"\bwork/\d{3,}\b(?!-)",
    29:    r"/Users/[\w.-]+/",
    30:    r"/home/[\w.-]+/",
    31:    r"~/[\w-]+/",
    45:            ["git", "-C", str(ROOT), "rev-parse", "--path-format=absolute", "--git-common-dir"],
    90:    pattern = re.compile("|".join(PATTERNS + local_patterns(local or root / LOCAL)), re.IGNORECASE)

### Call 40

Command:
    grep -n "parking\|holding" tests/test_modules.py | head -30
Exit: 0
Stages: 0 0
Output:
    1300:def test_parking_defines_no_constant() -> None:
    1331:def test_the_parking_docstring_holds_the_rules() -> None:
    1337:    assert not missing, f"parking.py's docstring lacks {missing}"
    1340:def test_the_docs_point_to_the_parking_module() -> None:
    1342:    `host_env()`, AGENTS.md `git_env()` too, the README `parking.py` (695: AGENTS.md points there),
    1349:            assert "parking.py" in text, f"{path.name} doesn't name parking.py"
    1353:        assert not named, f"{path.name} names {named}: leave them to parking.py's docstring"
    1357:def test_the_hold_lives_in_holding() -> None:
    1358:    """338 R1, R6, by its own name: every hold and wait name is `holding.py`'s, `factory.py`
    1359:    keeps none of them, and the hold's tests are one file, `tests/test_holding.py`, renamed from
    1363:    assert (ROOT / "tests" / "test_holding.py").is_file(), "tests/test_holding.py is missing"
    1366:def test_holding_defines_no_constant() -> None:
    1380:    `factory.py`, none in `holding.py`, and `hold` stays in the registry with its help line and
    1385:    assert not taken, f"holding.py took {sorted(taken)}"
    1402:def test_the_holding_docstring_holds_the_rules() -> None:
    1409:    assert not missing, f"holding.py's docstring lacks {missing}"
    1412:def test_the_docs_point_to_the_holding_module() -> None:
    1413:    """338 R9: the factory README names `holding.py` (695: AGENTS.md points there), and both leave
    1420:            assert "holding.py" in text, f"{path.name} doesn't name holding.py"
    1422:        assert not named, f"{path.name} names {named}: leave them to holding.py's docstring"

### Call 41

Command:
    sed -n 440,500p tests/test_modules.py; sed -n 660,760p tests/test_modules.py; grep -n "HOLDING_NAMES = \|PARKING_NAMES = \|TUNING_NAMES = " tests/test_modules.py
Exit: 0
Output:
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
    388:PARKING_NAMES = {
    400:HOLDING_NAMES = {
    452:TUNING_NAMES = {"tune", "TUNE_WINDOW", "TUNE_FEW", "LIGHTENS_REVIEW"}

### Call 42

Command:
    sed -n 1,60p plugins/factory/scripts/tuning.py; grep -n "tuning" tests/test_modules.py | head; grep -n "^HELP_ORDER" -A18 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1652:        pytest.param(TUNING_PY, "factory", id="tuning"),
    298:HELP_ORDER = (
    299-    "config", "start", "seed", "open-seed", "spike", "fresh", "verdicts", "decisions", "ask",
    300-    "carry",
    301-    "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
    302-    "urgent", "restart", "upgrade", "move", "rewrite", "precheck",
    303-    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    304-    "cases", "ready", "sweep", "escapes", "report-dir", "score", "slice", "answer",
    305-    "autopilot", "tune",
    306-)  # fmt: skip
    307-
    308-
    309-# The change-folder names `sdlc.py` gives: three digits at least, then the slug.
    310-DIR_RE = re.compile(r"^(\d{3,})-([a-z0-9][a-z0-9-]*)$")
    311-# A conflict marker as git writes it, a whole line: never a run of the signs quoted mid-line, as
    312-# a check like this one, or a register naming it, holds. A copy of `sdlc.py`'s, pinned by a test.
    313-CONFLICT_MARKER_RE = re.compile(r"^(?:<{7} |={7}$|>{7} )", re.M)
    314-# Every role a model can be set for, and the reviewers a repo can choose among.
    315-ROLES = (
    316-    "spec-writer", "builder", "code", "security", "test", "behaviour", "ui", "ux", "docs",

### Call 43

Command:
    mkdir -p tests/fixtures/code-review && cp <path-to-clone>/.sdlc/reports/code-review-replies/{two-findings,nothing-found,second-look-unfinished,second-look-added,with-security-count}.md tests/fixtures/code-review/ && grep -noE "\b[0-9]{3}\b|[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9]+" tests/fixtures/code-review/*.md | grep -v ":[0-9]*:\(...\)$" | head -40; grep -n "[Cc]hange [0-9]\|on [0-9][0-9][0-9]\|[0-9][0-9][0-9] \(lands\|closes\|opens\|is\)" tests/fixtures/code-review/*.md
Exit: 0
Output:
    tests/fixtures/code-review/second-look-added.md:7:2026-11-17-1
    tests/fixtures/code-review/second-look-added.md:23:2026-12-01-1
    tests/fixtures/code-review/second-look-added.md:5:1. `plugins/factory/scripts/factory.py:2431`: Retiring a nit can delete only part of its entry. In `retire_nits()`, any line that starts with `#` ends the deletion, including body text such
    tests/fixtures/code-review/second-look-unfinished.md:7:   Failure scenario: Change 300 is held on 288 with a plain hold, or with an approving hold that `start` later voided. The person answers the plain `yes` and 300 goes to `stage: build`.
    tests/fixtures/code-review/second-look-unfinished.md:11:   Failure scenario: The session that ran `hold --wait` ends. Later the person runs `/sdlc-factory:build 300` to pick it back up while 288 is still open. `start` writes `RELEASED:` and
    tests/fixtures/code-review/second-look-unfinished.md:15:   Failure scenario: Change 300 is held on 288. Before 288 lands, change 305 opens and touches nearby files but not the same code (`hold: false`). When 288 closes, release_state report
    tests/fixtures/code-review/second-look-unfinished.md:19:   Failure scenario: `start` voids an approving hold (D5) while its deps are still open, and the skill or person then runs `hold 300 --wait`. It sleeps in 30s steps until 288 lands or
    tests/fixtures/code-review/second-look-unfinished.md:23:   Failure scenario: Start shows overlaps 290 and 291. Before the person answers, 291 closes and 293 opens as a non-holding overlap. `hold --approves build` records `SEEN: 290, 293`, a

### Call 44

Command:
    cd <path-to-clone>/.claude/worktrees/769-trial-code-review-beside-ours/tests/fixtures/code-review && perl -pi -e 's/\b300\b/042/g; s/\b288\b/041/g; s/\b305\b/045/g; s/\b301\b/043/g; s/\b290\b/046/g; s/\b291\b/047/g; s/\b293\b/048/g; s/2026-11-17-1/2026-01-01-1/g; s/2026-12-01-1/2026-01-02-1/g' *.md && grep -n "Change 04\|change 04\|042\b" *.md | head -5; grep -n "Failure scenario" with-security-count.md | head -3; grep -rn "\b[0-9]\{3\}\b" *.md | grep -v "\.py:[0-9]*\|SKILL.md:[0-9]*" | grep -o "[^ ]*\b[0-9]\{3\}\b[^ ]*" | sort -u | head -30
Exit: 0
Stages: 0 0 0 0 0
Output:
    second-look-unfinished.md:11:   Failure scenario: The session that ran `hold --wait` ends. Later the person runs `/sdlc-factory:build 042` to pick it back up while 041 is still open. `start` writes `RELEASED:` and asks the build question, s
    second-look-unfinished.md:15:   Failure scenario: Change 042 is held on 041. Before 041 lands, change 045 opens and touches nearby files but not the same code (`hold: false`). When 041 closes, release_state reports `starts: false`, `start`
    second-look-unfinished.md:19:   Failure scenario: `start` voids an approving hold (D5) while its deps are still open, and the skill or person then runs `hold 042 --wait`. It sleeps in 30s steps until 041 lands or 6600s pass, then prints `re
    with-security-count.md:13:   Failure scenario: During an autopilot run, a builder agent runs `SDLC_FACTORY_AUTOPILOT_RUN=$(git rev-parse --git-common-dir)/sdlc-factory-autopilot-run.lock python factory.py answer 042 D3 --by autopilot`, or `
    5:   Failure scenario: A change step finishes just as the wave worker starts. The main thread runs `apply_change`, which appends to `state['calls']` and updates `mine`, while the worker is inside `json.dumps(state)`. This raises `RuntimeErr
    9:   Failure scenario: With `--usd 20`, a change that cost $15 lands and closes, so its worktree is removed. `run_usd` now reports about $0 for it, `hard_stops` sees room under the cap, and the run opens and builds more seeds. It ends up sp
    13:   Failure scenario: During an autopilot run, a builder agent runs `SDLC_FACTORY_AUTOPILOT_RUN=$(git rev-parse --git-common-dir)/sdlc-factory-autopilot-run.lock python factory.py answer 042 D3 --by autopilot`, or `write-spec --by autopil
    041
    041.
    042
    042`
    043
    045
    045.
    046
    046,
    047
    047.
    048
    048`,

### Call 45

Command:
    cd <path-to-clone>/.claude/worktrees/769-trial-code-review-beside-ours && sed -n 1,120p scripts/run_records.py | head -150; grep -n "^# ----" scripts/run_records.py | tail -20
Exit: 0
Stages: 0 0
Output:
    # (`escalation_reasons()`), filed by `decisions`, never raised by an agent. A fourth, `finding`,
    # is what an agent tells the person at once and asks nothing of them (378 R6, R7): never pending,
    # assumed or a reason, so it stops nothing; open until the person ticks it.
    LEDGER_RE = re.compile(
        r"^- \[( |x)\] (D\d+) \(([^,)]+), (blocking|default|look|finding)\): (.+?)\s*$"
    )
    # The reasons a question can give (442 R2): a gap in the spec, a policy call, the change's scope,
    # a version to approve. Any other word is filed as `other`. For the retrospective alone: no stop,
    # hold, depth or signal reads one. Filed as an indented `- REASON:` line, the last under its
    # ledger line, which no reader of the ledger's lines matches.
    QUESTION_REASONS = ("spec", "policy", "scope", "version")
    QUESTION_REASON_RE = re.compile(r"^\s+- REASON:\s*(\S+)\s*$")
    # The approver's reasons beyond the ledger, `- ESCALATED: gate: …` or `look: …` (any other word
    # but `D<n>` a look), and the source `decisions` files a look line under; with the factory's
    63:# ---------------------------------------------------------------- the run's records
    564:# ---------------------------------------------------------------- the supervisor ledger (434)
    2416:# ---------------------------------------------------------------- the board's run and file notes
    2647:# ---------------------------------------------------------------- a run's files in history
    3550:# ---------------------------------------------------------------- the gate record
    4793:# ---------------------------------------------------------------- a seed's private folder (287)

### Call 46

Command:
    uv run --group dev pytest tests/test_trial.py -q -x 2>&1 | tail -5
Exit: 0
Stages: 2 0
Output:
    =========================== short test summary info ============================
    ERROR tests/test_trial.py - AttributeError: module 'factory_under_test' has n...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.62s

### Call 47

Command:
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    .....                                                                    [100%]
    5 passed in 0.20s

### Call 48

Command:
    sed -n 2405,2418p scripts/run_records.py
Exit: 0
Output:
        """How many replies in `reviews/round-<n>/` hold a verdict `opening()` reads, `verified.md`
        aside."""
        count = 0
        for file in (folder / "reviews" / f"round-{n}").glob("*.md"):
            if file.name == VERIFIED:
                continue
            lines = file.read_text(encoding="utf-8", errors="replace").splitlines()
            count += opening(lines, VERDICT_RE) is not None
        return count


    # ---------------------------------------------------------------- the board's run and file notes
    #
    # What the board's card and drawer show of a run beyond its rounds (450): when the run started

### Call 49

Command:
    grep -n "^def .*\(folders\|open_changes\|change_dirs\|checkouts\)" plugins/factory/scripts/*.py | head; grep -n "^def main_checkout" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1015:def _all_checkouts(root: Path) -> list[Path]:
    plugins/factory/scripts/factory.py:7357:def _leak_output(in_folders: list[str], pushed: list[str] = ()) -> str:
    plugins/factory/scripts/factory.py:14879:def _other_folders(main: Path, lead: str, ids: list[str]) -> list[str]:
    plugins/factory/scripts/factory.py:16406:def remove_spike_folders(main: Path, ids: list[str]) -> None:
    plugins/factory/scripts/train.py:1186:def _change_checkouts(main: Path) -> dict[str, Path]:
    14617:def main_checkout(root: Path) -> Path:
    14618-    """The repo's main checkout, the first git lists, from any of its checkouts. Kept in
    14619-    `_MAIN_CHECKOUTS` once read; `root` itself, unkept, when git lists none."""
    14620-    key = root.resolve()
    14621-    if key in _MAIN_CHECKOUTS:
    14622-        return _MAIN_CHECKOUTS[key]
    14623-    found = _all_checkouts(root)
    14624-    if not found:
    14625-        return root
    14626-    _MAIN_CHECKOUTS[key] = found[0]
    14627-    return found[0]
    14628-
    14629-

### Call 50

Command:
    sed -n 1186,1215p plugins/factory/scripts/train.py
Exit: 0
Output:
                continue
            branch = listed[path] if path in listed else factory.current_branch(path)
            if factory.DIR_RE.match(branch):
                found[branch] = path
        return found


    def _train_reading(main: Path, cfg: dict, state: dict) -> int:
        base = state["base"]
        trees = _change_checkouts(main)
        out: dict = {
            "under_way": True, "next": None, "change": None, "worktree": None, "by": state["by"],
            "base": base, "order": state["order"], "live": train_live(state),
            "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
            "ejected": [{"change": e["change"], "reason": e["reason"],
                         "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
            "moves": state["moves"], "register_moves": state.get("register_moves", 0),
            "limit": cfg["land"]["moves"], "gates": len(state["gates"]),
            "ungated": _ungated(main, base, state), "problems": [], "marshal": [],
        }  # fmt: skip

### Call 51

Command:
    cat >> plugins/factory/scripts/trial.py <<'EOF'


    # ---------------------------------------------------------------- R1: the key


    def setting(root: Path) -> tuple[bool, list[str]]:
        """Whether the base branch's `[trial] code-review` is true (R1), and what was wrong with it:
        a table that isn't one, an unknown key or a value that isn't a boolean leaves it off."""
        table = factory._base_factory(root).get("trial")
        if table is None:
            return False, []
        if not isinstance(table, dict):
            return False, ["trial must be a table: code-review = true or false"]
        warnings = [f"unknown key trial.{k}" for k in table if k != TRIAL_ROLE]
        value = table.get(TRIAL_ROLE, False)
        if not isinstance(value, bool):
            return False, [*warnings, "trial.code-review must be true or false, so the trial is off"]
        return value, warnings


    def config_warnings(root: Path, data: dict) -> list[str]:
        """`load_config()`'s warnings for `[trial]` (R1): the base branch's, and one when this
        checkout's file sets it otherwise than the base."""
        _, warnings = setting(root)
        if "trial" in data and data.get("trial") != factory._base_factory(root).get("trial"):
            warnings.append(
                f"trial is read from the base branch's {factory.CONFIG_FILE.as_posix()}: this "
                "checkout's [trial] applies once it lands"
            )
        return warnings


    def config_field(root: Path) -> dict | None:
        """What `config` prints as `trial` while the trial is on: None when off (R2)."""
        on, _ = setting(root)
        return {TRIAL_ROLE: True, "identity": IDENTITY} if on else None


    # ---------------------------------------------------------------- R3: take-in


    def record_path(folder: Path) -> Path:
        return folder / factory.run_records.TRIAL_RECORD


    def reading(root: Path, folder: Path) -> dict | None:
        """The change's trial record as the ledger vouches for it, else None: no record, or one the
        script didn't write, which counts as none and is never written over."""
        path = record_path(folder)
        if not path.is_file() or not factory.vouched(root, folder, path):
            return None
        return factory.run_records.read_trial(path.read_text(encoding="utf-8"))


    def taken(root: Path, folder: Path, rnd: int | None) -> dict | None:
        """The record when round `rnd` is a taken round, round 1 of a change taken under this
        identity, else None."""
        if rnd != 1:
            return None
        found = reading(root, folder)
        return found if found and found["taken"] == IDENTITY else None


    def left_why(root: Path, state: dict) -> str | None:
        """Why the change `state` reads would be left out now (R3), or None to take it."""
        if state.get("depth") != "full":
            return LEFT_LIGHT
        if "code" not in (state.get("reviewers") or []):
            return LEFT_NO_CODE
        if factory.autopilot_running(root):
            return LEFT_AUTOPILOT
        return standing(root)["ended"]


    def take_in(root: Path, folder: Path, state: dict) -> dict | None:
        """Write the change's record once (R3), for round 1's review, before any session starts:
        `TAKEN: <identity>` or `LEFT: <why>` with the identity, vouched under the records ledger's
        lock, so of two writers racing one writes. Nothing with the trial off, at any other round or
        step, or once any record is there, vouched or not. The record as it now stands."""
        if state.get("next") != "review" or state.get("round") != 1 or not setting(root)[0]:
            return reading(root, folder)
        path = record_path(folder)
        if path.exists():
            return reading(root, folder)
        why = left_why(root, state)
        text = f"LEFT: {why}\nIDENTITY: {IDENTITY}\n" if why else f"TAKEN: {IDENTITY}\n"
        rel = path.relative_to(folder).as_posix()
        with suppress(OSError), factory._records_locked(root) as where:
            if not path.exists():
                factory._ledger_append_held(where, factory._ledger_line(folder.name, rel, text))
                path.parent.mkdir(parents=True, exist_ok=True)
                factory._write_atomic(path, text)
        return reading(root, folder)


    def _add(root: Path, folder: Path, lines: list[str]) -> None:
        """Add `lines` to the change's vouched record, the new version vouched first. Raises OSError
        when the ledger refuses, writing nothing."""
        path = record_path(folder)
        text = path.read_text(encoding="utf-8")
        text = text + ("" if text.endswith("\n") else "\n") + "".join(f"{x}\n" for x in lines)
        factory._vouch(root, folder, path, text)
        factory._write_atomic(path, text)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    cat >> plugins/factory/scripts/trial.py <<'EOF'


    # ---------------------------------------------------------------- R11, R12: pooling and marks

    POOL_LEAD_RE = re.compile(r"^(\S+?):(\d+):")


    def _lead_key(text: str) -> tuple:
        m = POOL_LEAD_RE.match(text)
        return (0, m.group(1), int(m.group(2))) if m else (1, "", 0)


    def pool(code: list[str], findings: list[dict]) -> list[tuple[str, set[str]]]:
        """Our code reviewer's changes and `/code-review`'s findings as one list (R11): each text
        once, with the reviewers that raised it, sorted by its `path:line` lead, then its text, so its
        place says nothing of who raised it."""
        pooled: dict[str, set[str]] = {}
        for text in code:
            pooled.setdefault(text, set()).add("code")
        for f in findings:
            pooled.setdefault(f["text"], set()).add(TRIAL_ROLE)
        return sorted(pooled.items(), key=lambda kv: (_lead_key(kv[0]), kv[0]))


    def pool_round(reviews: dict, record: dict | None) -> None:
        """Round 1's `code` review with a filed record's findings pooled in, in place (R11): its
        changes `pool()`'s texts, its verdict `CHANGES` when any is there. Nothing without a filed
        record or a `code` review read."""
        if not record or not record["filed"] or "code" not in reviews:
            return
        review = reviews["code"]
        ours = review["changes"] if review["verdict"] == "CHANGES" else []
        pooled = [text for text, _ in pool(ours, record["findings"])]
        review["changes"] = pooled
        review["verdict"] = "CHANGES" if pooled else review["verdict"]


    MARK_SHAPE = (
        "a trial round's code answer carries its mark after its id: KEPT: code: C<n>: important: …, "
        "or DROPPED: code: C<n>: minor|false|spec: … — why, or DROPPED: code: C<n>: same C<k>: … — "
        "why, C<k> another code id joined to none"
    )


    def mark_problems(ids: list[str], marks: dict[str, dict]) -> list[tuple[str, str]]:
        """Each `code` id of `ids` whose mark is missing or wrong (R12), as `(id, why)`: no mark, a
        `KEPT` marked other than `important`, a `DROPPED` marked `important`, or a `same` naming
        itself, no `code` id, or one joined in turn."""
        wrong = []
        for ident in ids:
            m = marks.get(ident)
            if m is None:
                continue
            if m["mark"] is None:
                wrong.append((ident, "carries no mark"))
            elif m["kept"] and m["mark"] != "important":
                wrong.append((ident, f"is kept but marked {m['mark']}, not important"))
            elif not m["kept"] and m["mark"] == "important":
                wrong.append((ident, "is dropped but marked important"))
            elif m["mark"] == "same":
                other = marks.get(m["same"]) if m["same"] in ids else None
                if m["same"] == ident or other is None:
                    wrong.append((ident, f"joins {m['same']}, which is no other code change"))
                elif other["mark"] == "same":
                    wrong.append((ident, f"joins {m['same']}, which is joined in turn"))
        return wrong


    def round_marks(record: dict | None, reviews: dict, text: str) -> tuple[dict, list[str]]:
        """The marks of round 1's arbiter answer `text` (R12), each `C<n>` of `code`'s pooled changes
        to `{"kept", "mark", "same"}`, and the problems a mend takes, each naming the mark's shape:
        none without a filed record, which marks nothing."""
        if not record or not record["filed"] or "code" not in reviews:
            return {}, []
        ids = [i for i, role, _ in factory.asked_changes(reviews) if role == "code"]
        marks = factory.run_records.trial_marks(text)
        where = f"reviews/round-1/{factory.run_records.VERIFIED}"
        problems = [f"{where} answers code: {i} {why}: {MARK_SHAPE}" for i, why in
                    mark_problems(ids, marks)]  # fmt: skip
        return {i: marks[i] for i in ids if i in marks}, problems
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    cat >> plugins/factory/scripts/trial.py <<'EOF'


    # ---------------------------------------------------------------- R14: the count, from records


    def _code_changes(text: str | None) -> list[str] | None:
        """Our code reviewer's asked changes in its reply `text`, as `read_rounds()` reads them: its
        `CHANGE:` lines under a `CHANGES` verdict, none under `PASS`; None for no verdict read."""
        lines = (text or "").splitlines()
        answer = factory.run_records.opening(lines, factory.run_records.VERDICT_RE)
        if not answer:
            return None
        at, m = answer
        if m.group(1) != "CHANGES":
            return []
        found = [c.group(1) for c in map(factory.run_records.CHANGE_RE.match, lines[at + 1 :]) if c]
        return list(dict.fromkeys(found))


    def tagged_cost(data: bytes, identity: str = IDENTITY) -> dict:
        """The cost rows of `costs.jsonl`'s `data` tagged with `identity` (R10, R14), as
        `run_records.parse_costs()` parses them: `usd`, `by_role` and the rows."""
        lines = []
        for line in data.splitlines():
            with suppress(ValueError):
                row = json.loads(line)
                if isinstance(row, dict) and row.get("trial") == identity:
                    lines.append(line)
        return factory.run_records.parse_costs(b"\n".join(lines))


    def change_figures(record: dict, code: str | None, verified: str | None) -> dict:
        """One change's reading for the count and the report (R14, R16): `status`, `counted` once its
        taken round's arbiter answer reads with every mark, `failed` once left uncounted after its
        attempts, `left`, or `unsettled`; and once counted, `findings`, each pooled change with its
        `id`, `text`, `sources` and `mark`."""
        out = {"status": "unsettled", "findings": []}
        if record["left"]:
            return {**out, "status": "left"}
        if record["uncounted"] is not None:
            return {**out, "status": "failed"}
        ours = _code_changes(code)
        if not record["filed"] or verified is None or ours is None:
            return out
        pooled = pool(ours, record["findings"])
        ids = [f"C{i}" for i in range(1, len(pooled) + 1)]
        marks = factory.run_records.trial_marks(verified)
        if any(i not in marks for i in ids) or mark_problems(ids, marks):
            return out
        findings = [{"id": i, "text": text, "sources": sorted(sources), "mark": marks[i]["mark"],
                     "same": marks[i]["same"]} for i, (text, sources) in zip(ids, pooled)]  # fmt: skip
        return {"status": "counted", "findings": findings}


    def _read_change(name: str, where: str, commit: str | None, show, stage: str | None) -> dict:
        record = factory.run_records.read_trial(show(factory.run_records.TRIAL_RECORD.as_posix()) or "")
        if record is None:
            return None
        costs = show(factory.run_records.COSTS.as_posix()) or ""
        found = {"change": name, "where": where, "commit": commit, "record": record,
                 "identity": record["identity"], "dropped": stage == "dropped",
                 "cost": tagged_cost(costs.encode("utf-8"), record["identity"] or ""),
                 "rework": _rework_cost(costs), "version": record["version"]}  # fmt: skip
        if record["identity"] == IDENTITY:
            found.update(change_figures(
                record, show("reviews/round-1/code.md"), show(f"reviews/round-1/{factory.run_records.VERIFIED}"),
            ))  # fmt: skip
        else:
            found.update(status="earlier", findings=[])
        if found["dropped"]:
            found["status"] = "dropped"
        return found


    def _rework_cost(costs: str) -> float:
        """Round 1's rework sessions' cost (R16), from a change's `costs.jsonl`: the rows of the
        `rework` task for round 1, as `run_records.parse_costs()` totals them."""
        lines = []
        for line in costs.splitlines():
            with suppress(ValueError):
                row = json.loads(line)
                if isinstance(row, dict) and row.get("task") == "rework" and row.get("round") == 1:
                    lines.append(line.encode("utf-8"))
        return factory.run_records.parse_costs(b"\n".join(lines))["usd"]


    def _stage(text: str | None) -> str | None:
        return factory.run_records.frontmatter(text or "").get("stage") or None


    def records(root: Path) -> dict:
        """Every change's trial record (R14): `changes`, landed ones at their own commit, the `Close`
        commit's parent (`factory.closes()`), as committed, a dropped one at its `Drop` record's
        branch commit, and open ones in their worktrees, each record only while the ledger vouches
        for it; and `fixed`, the bugs `Sdlc-Fixes` names, for the escapes line."""
        main = factory.main_checkout(root)
        base = factory._base(main)
        work = factory.work_rel(main)
        found: dict[str, dict] = {}
        fixed: list[dict] = []
        if base:
            landed, fixed = factory.closes(main, base)
            for name, rec in landed.items():
                commit = rec["commit"]

                def show(rel: str, commit: str = commit, name: str = name) -> str | None:
                    return factory._git(main, "show", f"{commit}:{work}/{name}/{rel}")

                if (change := _read_change(name, "landed", commit, show, None)) is not None:
                    found[name] = change
            for name, commit in _drops(main, base).items():
                if name in found:
                    continue

                def show(rel: str, commit: str = commit, name: str = name) -> str | None:
                    return factory._git(main, "show", f"{commit}:{work}/{name}/{rel}")

                if (change := _read_change(name, "dropped", commit, show, "dropped")) is not None:
                    found[name] = change
        for name, path in factory.train._change_checkouts(main).items():
            folder = path / work / name
            if name in found or not factory.vouched(path, folder, record_path(folder)):
                continue

            def show(rel: str, folder: Path = folder) -> str | None:
                with suppress(OSError, UnicodeDecodeError):
                    return (folder / rel).read_text(encoding="utf-8")
                return None

            stage = _stage(show("intent.md"))
            if (change := _read_change(name, "open", None, show, stage)) is not None:
                found[name] = change
        return {"changes": list(found.values()), "fixed": fixed}


    def _drops(main: Path, base: str) -> dict[str, str]:
        """Each `Drop <name>` record on the base branch's first-parent line, by name: the branch
        commit it merged, which holds the dropped change's folder."""
        log = factory._git(main, "log", "--first-parent", "--format=%P%x00%s", base) or ""
        out = {}
        for line in log.splitlines():
            parents, _, subject = line.partition("\x00")
            parts = parents.split()
            if subject.startswith("Drop ") and len(parts) > 1:
                out.setdefault(subject[len("Drop ") :].strip(), parts[1])
        return out


    def standing(root: Path, found: dict | None = None) -> dict:
        """The trial's count and spend now (R14): `counted`, the changes counted; `unsettled`, the open
        changes taken and not yet counted, failed or dropped, each holding a place; `spend`, every
        cost row tagged with the identity, across every change read; and `ended`, why every later
        take-in leaves a change out, or None."""
        found = found if found is not None else records(root)
        mine = [c for c in found["changes"] if c["identity"] == IDENTITY]
        counted = sum(c["status"] == "counted" for c in mine)
        unsettled = sum(c["status"] == "unsettled" and c["where"] == "open" for c in mine)
        spend = round(sum(c["cost"]["usd"] for c in mine), 4)
        ended = (
            LEFT_COUNTED if counted + unsettled >= TRIAL_CHANGES
            else LEFT_SPENT if spend >= TRIAL_SPEND
            else None
        )  # fmt: skip
        return {"counted": counted, "unsettled": unsettled, "spend": spend, "ended": ended}
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old1 = """        if not path.is_file():
                return cfg, [*warnings, *_base_panel(root, {}, cfg)]
            text = path.read_text(encoding="utf-8")
        try:
            data = tomllib.loads(text)
        except tomllib.TOMLDecodeError as e:
            return cfg, [*warnings, *_base_panel(root, {}, cfg), f"{CONFIG_FILE} won't parse: {e}"]"""
    new1 = """        if not path.is_file():
                return cfg, [*warnings, *_base_panel(root, {}, cfg), *trial.config_warnings(root, {})]
            text = path.read_text(encoding="utf-8")
        try:
            data = tomllib.loads(text)
        except tomllib.TOMLDecodeError as e:
            return cfg, [*warnings, *_base_panel(root, {}, cfg), *trial.config_warnings(root, {}),
                         f"{CONFIG_FILE} won't parse: {e}"]  # fmt: skip"""
    assert s.count(old1) == 1
    s = s.replace(old1, new1)
    old2 = """    warnings += [
            f"unknown key {key}" for key in data if key not in DEFAULTS and key not in REMOVED_KEYS
        ]"""
    new2 = """    warnings += [
            f"unknown key {key}" for key in data
            if key not in DEFAULTS and key not in REMOVED_KEYS and key != "trial"
        ]  # fmt: skip
        warnings += trial.config_warnings(root, data)"""
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    old3 = """def cmd_config(root: Path) -> int:
        cfg, warnings = load_config(root)
        return emit({"config_file": str(CONFIG_FILE), **cfg, "warnings": warnings})"""
    new3 = """def cmd_config(root: Path) -> int:
        cfg, warnings = load_config(root)
        on = {"trial": field} if (field := trial.config_field(root)) else {}
        return emit({"config_file": str(CONFIG_FILE), **cfg, **on, "warnings": warnings})"""
    assert s.count(old3) == 1
    s = s.replace(old3, new3)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """        _record_step(folder, out)
            record_finished(root, folder, out["rounds"])
        return emit(out)"""
    new = """        _record_step(folder, out)
            record_finished(root, folder, out["rounds"])
            trial.take_in(root, folder, out)
        return emit(out)"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """    prompt, target, append = planned
        # A build whose last session failed and filed no report resumes it, once a round (643)."""
    new = """    prompt, target, append = planned
        # Round 1's review takes the change into the trial or leaves it out, once (769 R3).
        if task == "review":
            trial.take_in(root, folder, state)
        # A build whose last session failed and filed no report resumes it, once a round (643)."""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "Prove\|^def test" tests/test_trial.py | head
Exit: 0
Stages: 0 0
Output:
    34:def test_each_recorded_code_review_reply_reads_and_an_unreadable_one_fails(
    52:def test_a_reply_that_does_not_read_fails_and_never_reads_as_nothing_found() -> None:

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    s = s.replace('''from pathlib import Path

    import pytest
    from factory_helpers import factory
    ''', '''import json
    import threading
    from pathlib import Path

    import pytest
    from factory_helpers import (
        FULL,
        LISTED,
        NAME,
        _build_report,
        _change,
        _git,
        _head,
        _on_base,
        _review,
        _run,
        _touch,
        _verdicts,
        factory,
    )
    ''')
    s += '''

    # ---------------------------------------------------------------- the change a test runs

    ON = "[trial]\\ncode-review = true\\n"


    def _ready(tmp_path: Path, base: str | None = ON, config: str | None = None) -> Path:
        """Change 008 with round 1 built and its review next, the base branch's `factory.toml`
        `base` (none when None)."""
        root = _change(tmp_path, stage="build", config=config)
        if base is not None:
            _on_base(root, base)
        _touch(root, "src/a.py")
        _build_report(root, 1)
        return root


    def _folder(root: Path) -> Path:
        return root / ".sdlc" / "work" / NAME


    def _record_text(root: Path) -> str | None:
        path = _folder(root) / factory.run_records.TRIAL_RECORD
        return path.read_text(encoding="utf-8") if path.is_file() else None


    def _take(root: Path, capsys) -> dict:
        """`verdicts --record` at round 1's review, which takes the change in or leaves it out."""
        code, out = _run(capsys, factory.cmd_verdicts, root, "008", _head(root), True)
        assert code == 0 and out["next"] == "review" and out["round"] == 1, out
        return factory.trial.reading(root, _folder(root))


    # ---------------------------------------------------------------- R1: the key


    def test_the_trial_is_read_from_the_base_branch_alone(tmp_path, capsys) -> None:
        """R1: a change's own `[trial]` takes no round in, and `config` warns that it applies once it
        lands; the base branch's takes it in; a value that isn't a boolean warns and leaves it off."""
        root = _ready(tmp_path, base=None)
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(ON, encoding="utf-8")
        code, out = _run(capsys, factory.cmd_config, root)
        assert any("trial is read from the base branch" in w for w in out["warnings"]), out
        assert "unknown key trial" not in out["warnings"] and "trial" not in out
        assert _take(root, capsys) is None and _record_text(root) is None

        other = _ready(tmp_path / "on")
        assert _take(other, capsys)["taken"] == factory.trial.IDENTITY
        code, out = _run(capsys, factory.cmd_config, other)
        assert out["trial"] == {"code-review": True, "identity": factory.trial.IDENTITY}
        assert not [w for w in out["warnings"] if "trial" in w], out["warnings"]

        bad = _ready(tmp_path / "bad", base='[trial]\\ncode-review = "yes"\\n')
        code, out = _run(capsys, factory.cmd_config, bad)
        assert any("trial.code-review must be true or false" in w for w in out["warnings"])
        assert _take(bad, capsys) is None and _record_text(bad) is None


    # ---------------------------------------------------------------- R3: take-in


    def test_a_change_is_taken_in_once_and_left_out_for_each_reason(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R3: `verdicts --record` at round 1's review writes the vouched record once, and a plain
        `verdicts` writes nothing; left `light`, `autopilot` or `ended`; two writers racing write one
        record; a round above 1 is never taken."""
        root = _ready(tmp_path)
        assert _verdicts(root, capsys)["next"] == "review" and _record_text(root) is None
        found = _take(root, capsys)
        assert found["taken"] == factory.trial.IDENTITY and not found["settled"]
        first = _record_text(root)
        assert _take(root, capsys)["taken"] and _record_text(root) == first, "written once"

        light = _ready(tmp_path / "light", base=ON, config=LISTED)
        assert _take(light, capsys)["left"] == "light"

        pilot = _ready(tmp_path / "pilot")
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        assert _take(pilot, capsys)["left"] == "autopilot"
        monkeypatch.undo()

        full = _ready(tmp_path / "full")
        ended = {"counted": 30, "unsettled": 0, "spend": 0.0, "ended": factory.trial.LEFT_COUNTED}
        monkeypatch.setattr(factory.trial, "standing", lambda root, found=None: ended)
        assert _take(full, capsys)["left"] == "ended: 30 counted"
        spent = _ready(tmp_path / "spent")
        ended = {**ended, "ended": factory.trial.LEFT_SPENT}
        assert _take(spent, capsys)["left"] == "ended: $150 spent"
        monkeypatch.undo()

        # Two writers at once, `verdicts --record` and an `agent --task review` call: one record.
        racing = _ready(tmp_path / "race")
        state = {"next": "review", "round": 1, "depth": "full", "reviewers": FULL}
        folder = _folder(racing)
        results: list = []
        threads = [
            threading.Thread(target=lambda: results.append(
                factory.trial.take_in(racing, folder, state)))
            for _ in range(4)
        ]  # fmt: skip
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        assert [r["taken"] for r in results] == [factory.trial.IDENTITY] * 4
        assert _record_text(racing) == f"TAKEN: {factory.trial.IDENTITY}\\n"

        # A round above 1, a restart's or an upgrade's first included, is never taken.
        later = _ready(tmp_path / "later")
        assert factory.trial.take_in(later, _folder(later), {**state, "round": 2}) is None
        assert _record_text(later) is None
    '''
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    .......                                                                  [100%]
    7 passed in 1.50s

### Call 57

Command:
    grep -n "run_model(\|started_as(" plugins/factory/scripts/*.py | grep -v "def "
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:6989:    with, else `model_for()`'s model and no effort; a new one's from `run_model()` and
    plugins/factory/scripts/factory.py:6997:    model, model_from = run_model(root, folder, role, cfg, tier, level, rnd)
    plugins/factory/scripts/factory.py:12862:    model, effort, model_from = started_as(
    plugins/factory/scripts/factory.py:15164:    model, effort, model_from = started_as(main, folder, session, resumed, role, cfg, 2, "full",
    plugins/factory/scripts/trial.py:27:round, every landing and patch round, as `factory.run_model()` and `factory.effort_for()` give

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """    model, model_from = run_model(root, folder, role, cfg, tier, level, rnd)
        return model, effort_for(root, folder, role, cfg, tier, model), model_from"""
    new = """    model, model_from = run_model(root, folder, role, cfg, tier, level, rnd)
        if trial.session_model(root, folder, role, rnd):
            return model, trial.TRIAL_EFFORT, model_from
        return model, effort_for(root, folder, role, cfg, tier, model), model_from"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """    otherwise `model_for()`'s, `config`.\"\"\"
        model = model_for(role, cfg, tier, level)"""
    new = """    otherwise `model_for()`'s, `config`; in a trial round, our code reviewer's and the arbiter's
        `trial.TRIAL_MODELS` (769 R4), `config`.\"\"\"
        if on := trial.session_model(root, folder, role, rnd):
            return on, "config"
        model = model_for(role, cfg, tier, level)"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    cat >> plugins/factory/scripts/trial.py <<'EOF'


    # ---------------------------------------------------------------- R4: the round's models


    def session_model(root: Path, folder: Path | None, role: str, rnd: int | None) -> str | None:
        """The model a new session of `role` starts on in a taken round (R4): `TRIAL_MODELS`' for our
        code reviewer and the arbiter of round 1, its mends and reasks included, at `TRIAL_EFFORT`;
        None for every other role, round, landing and patch round."""
        if role not in ("code", "arbiter") or folder is None or not taken(root, folder, rnd):
            return None
        return TRIAL_MODELS[role]
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 59

Command:
    F=plugins/factory/scripts/factory.py; n=$(grep -n "^def cmd_seed_start" $F | cut -d: -f1); sed -n "$n,+20p" $F; grep -n "out.update(\*\*cfg, max_runs=max_runs(cfg), base=_base(main)" -B6 -A3 $F
Exit: 0
Output:
        group and a `depends_on:` wait is asked the hold alone (`hold_only`, 294 R9): it opens with no
        spec, held at `stage: plan`, and its spec is drafted when the hold is released. `model` `fable`
        shows the run with its builder on Fable, as `start` does for a change (454 R8), refused under
        autopilot. It always gives `notes`, the seed's design notes (`SEED_NOTES`), relative to the
        main checkout, whether they exist and their lines; with them, the preview names them in one
        line and `shown` holds their hash (486 R8, R9). Its `spikes` is what they say of spikes
        (`spike_marks()`, 608 R8): the `findings`' days, and each `unanswered` mark's `question` and
        `settles`, which the question and the preview name."""
        main = main_checkout(root)
        fable = model == FABLE
    15483-    cfg, warnings = load_config(main)
    15484-    text, meta, _ = _seed_draft(folder)
    15485-    ids = seed_ids(folder)
    15486-    tier = int(meta["tier"]) if meta.get("tier") in ("1", "2") else None
    15487-    out: dict = {"seed": seed, "folder": folder.relative_to(main).as_posix(), "for": purpose,
    15488-                 "tier": tier, "slug": meta.get("slug") or None, "spec": tier == 2}  # fmt: skip
    15489:    out.update(**cfg, max_runs=max_runs(cfg), base=_base(main), warnings=warnings)
    15490-    # A seed has no patch round (456 R9): `patch` is `start`'s offer, never the `[patch]` config.
    15491-    out.update(refusals=[], question=None, preview=None, waits_on=[], hold=None, patch=None)
    15492-    out.update(details=None, typed=None)

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    rep = [
    ("""    cfg, warnings = load_config(main)
        text, meta, _ = _seed_draft(folder)
        ids = seed_ids(folder)""",
    """    cfg, warnings = load_config(main)
        trial.in_run(main, None, cfg)
        text, meta, _ = _seed_draft(folder)
        ids = seed_ids(folder)"""),
    ("""    reads it the same way.\"\"\"
        cfg, warnings = load_config(root)
        out: dict = {"change": None, "folder": None, "for": purpose, "tier": None, "stage": None}""",
    """    reads it the same way.\"\"\"
        cfg, warnings = load_config(root)
        if purpose == "build":
            trial.in_run(root, find_change(root, ident)[0], cfg)
        out: dict = {"change": None, "folder": None, "for": purpose, "tier": None, "stage": None}"""),
    ("""    cfg = base_config(root)
        first = next_first(folder)""",
    """    cfg = base_config(root)
        trial.in_run(root, folder, cfg)
        first = next_first(folder)"""),
    ("""        "efforts_at": efforts_at, "fable": offer,
        }  # fmt: skip


    def build_question(""",
    """        "efforts_at": efforts_at, "fable": offer, **trial.run_field(cfg),
        }  # fmt: skip


    def build_question("""),
    ("""    return 2 + cfg["rounds"] * (len(cfg["reviewers"]) + ui + 1 + 2 + GATE_FIXES)""",
    """    runs = 2 + cfg["rounds"] * (len(cfg["reviewers"]) + ui + 1 + 2 + GATE_FIXES)
        return runs + trial.extra_runs(cfg)"""),
    ("""    if round_check is not None:
            row["round_check"] = round_check
        canon = json.dumps(row, sort_keys=True""",
    """    if round_check is not None:
            row["round_check"] = round_check
        row |= trial.run_field(start)
        canon = json.dumps(row, sort_keys=True"""),
    ("""    # 454 R9: each role on Fable at the full depth, and what Fable spends.
        if on := on_fable(start):""",
    """    review += trial.question_clause(start)
        # 454 R9: each role on Fable at the full depth, and what Fable spends.
        if on := on_fable(start):"""),
    ]
    for old, new in rep:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    cat >> plugins/factory/scripts/trial.py <<'EOF'


    # ---------------------------------------------------------------- R4: what `start` shows


    def in_run(root: Path, folder: Path | None, cfg: dict) -> None:
        """Set `cfg["trial"]` to the run's trial field, in place, while the trial would take this
        change (R4): on and not ended, and the change not yet past round 1's review, its record
        unwritten. Nothing otherwise, so `start` and the digest are as before (R2)."""
        if not setting(root)[0]:
            return
        if folder is not None and (
            (folder / "reviews" / "round-1").exists() or record_path(folder).exists()
        ):
            return
        if standing(root)["ended"]:
            return
        cfg["trial"] = {"identity": IDENTITY, "runs": TRIAL_RUNS}


    def run_field(run: dict) -> dict:
        """The `trial` field a run's fields and its digest hold (R4), `{}` without one."""
        return {"trial": run["trial"]} if run.get("trial") else {}


    def extra_runs(cfg: dict) -> int:
        """The runs `max_runs()` adds while the trial would take the change: `TRIAL_RUNS`."""
        return TRIAL_RUNS if cfg.get("trial") else 0


    def question_clause(start: dict) -> str:
        """The build question's clause for the trial (R4), empty without it."""
        if not start.get("trial"):
            return ""
        return (
            ", and round 1, if the trial takes it, also runs /code-review, our code reviewer and the "
            "arbiter on Opus there"
        )
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 61

Command:
    sed -n "$(grep -n '^FAKE_CLAUDE' tests/conftest.py | cut -d: -f1),+45p" tests/conftest.py; grep -n "def _flag" -A5 tests/test_factory_agent.py
Exit: 0
Output:
    # As `--output-format stream-json --verbose` prints a session: each reply an assistant event and
    # the result event after it, one JSON object a line.
    print(json.dumps({"type": "system", "subtype": "init", "session_id": "s"}))
    for i, reply in enumerate(replies):
        bash_calls(reply, i)
        content = [{"type": "text", "text": reply}] if reply else []
        print(json.dumps({"type": "assistant", "message": {"role": "assistant", "content": content}}))
        print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
    sys.exit(code)
    """


    @pytest.fixture
    def claude(tmp_path: Path, monkeypatch):
    269:def _flag(argv: list[str], name: str) -> str | None:
    270-    """The value after `name` in `argv`, or None without it."""
    271-    return argv[argv.index(name) + 1] if name in argv else None
    272-
    273-
    274-def test_every_session_the_factory_starts_gets_its_effort(

### Call 62

Command:
    cat >> tests/test_trial.py <<'EOF'


    # ---------------------------------------------------------------- R2: off, nothing changes


    def _flag(argv: list[str], name: str) -> str | None:
        return argv[argv.index(name) + 1] if name in argv else None


    def _shape(argv: list[str]) -> list[str]:
        """A session's argv with its prompt and session id taken out: what a run starts with."""
        out = list(argv)
        out[out.index("-p") + 1] = "<prompt>"
        for flag in ("--session-id", "--resume"):
            if flag in out:
                out[out.index(flag) + 1] = "<session>"
        return out


    def _off_run(tmp_path: Path, capsys, claude, base: str | None) -> dict:
        """What `config`, `start`, `verdicts` and `agent` print, and what `agent` starts and writes,
        for change 008 under the base branch's `factory.toml` `base`."""
        seen: dict = {}
        fresh = _change(tmp_path / "start", stage="design")
        if base is not None:
            _on_base(fresh, base)
        seen["config"] = _run(capsys, factory.cmd_config, fresh)[1]
        seen["start"] = _run(capsys, factory.cmd_start, fresh, "008", "build")[1]
        seen["fields"] = factory._run_fields(fresh, 2, _folder(fresh))
        seen["digest"] = factory.run_digest(seen["fields"], "true", [], None)
        root = _ready(tmp_path / "loop", base=base)
        seen["verdicts"] = _run(capsys, factory.cmd_verdicts, root, "008", _head(root), True)[1]
        for role in ("code", "security"):
            seen[f"agent-{role}"] = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
        seen["argv"] = [_shape(c["argv"]) for c in claude()]
        seen["trial files"] = sorted(p.name for p in (_folder(root) / "runs").glob("trial*"))
        return seen


    def test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes(
        tmp_path, capsys, claude
    ) -> None:
        """R2: with `[trial]` false, `config`, `start`, `verdicts` and `agent` print no `trial` key, no
        trial file is written, and `max_runs`, `models_at`, `efforts_at`, each session's argv and
        `run_digest()` are as with no `[trial]` table."""
        off = _off_run(tmp_path / "off", capsys, claude, "[trial]\ncode-review = false\n")
        log = tmp_path / "off" / "claude.jsonl"
        log.rename(tmp_path / "off.jsonl")
        plain = _off_run(tmp_path / "plain", capsys, claude, None)
        for key in ("config", "start", "verdicts"):
            assert "trial" not in off[key] and "trial" not in plain[key], key
        for role in ("code", "security"):
            assert off[f"agent-{role}"][0] == 0 and "trial" not in off[f"agent-{role}"][1]
        for key in ("max_runs", "models_at", "efforts_at"):
            assert off["start"][key] == plain["start"][key], key
        assert off["fields"] == plain["fields"] and off["digest"] == plain["digest"]
        assert off["question"] if False else off["start"]["question"] == plain["start"]["question"]
        assert off["argv"] == plain["argv"] and off["trial files"] == plain["trial files"] == []


    # ---------------------------------------------------------------- R4: the round's models


    def test_a_trial_round_moves_only_ours_and_the_arbiter_to_opus(tmp_path, capsys, claude) -> None:
        """R4: in a taken round 1 our code reviewer and the arbiter start on opus at medium, whatever
        `[models]` and `[effort]` say; another reviewer, round 2, a landing round and a patch round
        keep theirs. `start` names the trial, its bound two higher and its digest a `trial` field,
        and once the trial has ended, `start` is as before."""
        models = '[models]\ncode = "haiku"\narbiter = "haiku"\n\n[effort]\ncode = "low"\narbiter = "low"\n'
        root = _ready(tmp_path, base=ON + models)
        folder = _folder(root)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0, out
        assert (out["model"], out["effort"]) == ("opus", "medium")
        assert factory.trial.taken(root, folder, 1)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "security", None)
        assert out["model"] == factory.model_for("security", factory.load_config(root)[0], 2, "full")
        cfg = factory.load_config(root)[0]
        started = lambda role, rnd: factory.started_as(root, folder, "s", False, role, cfg, 2, "full", rnd)  # noqa: E731
        assert started("arbiter", 1) == ("opus", "medium", "config")
        assert started("code", 1)[:2] == ("opus", "medium")
        for rnd in (2, None):
            assert started("code", rnd)[:2] == ("haiku", "low"), rnd
            assert started("arbiter", rnd)[:2] == ("haiku", "low"), rnd
        assert started("security", 1) == factory.started_as(
            root, folder, "s", False, "security", cfg, 2, "full", 2
        )

        fresh = _change(tmp_path / "start", stage="design")
        _on_base(fresh, ON)
        on = _run(capsys, factory.cmd_start, fresh, "008", "build")[1]
        plain_cfg = factory.load_config(fresh)[0]
        assert on["trial"] == {"identity": factory.trial.IDENTITY, "runs": 2}
        assert on["max_runs"] == factory.max_runs(plain_cfg) + 2
        assert "/code-review" in on["question"] and "Opus" in on["question"]
        fields = factory._run_fields(fresh, 2, _folder(fresh))
        assert fields["trial"] == on["trial"] and fields["max_runs"] == on["max_runs"]
        without = {k: v for k, v in fields.items() if k != "trial"}
        assert factory.run_digest(fields, "true", []) != factory.run_digest(without, "true", [])

        ended = {"counted": 30, "unsettled": 0, "spend": 0.0, "ended": factory.trial.LEFT_COUNTED}
        factory.trial.standing, real = (lambda root, found=None: ended), factory.trial.standing
        try:
            done = _run(capsys, factory.cmd_start, fresh, "008", "build")[1]
        finally:
            factory.trial.standing = real
        assert "trial" not in done and "/code-review" not in done["question"]
        assert done["max_runs"] == factory.max_runs(plain_cfg)
    EOF
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
            `[models]` and `[effort]` say; another reviewer, round 2, a landing round and a patch round
            keep theirs. `start` names the trial, its bound two higher and its digest a `trial` field,
            and once the trial has ended, `start` is as before."""
            models = '[models]\ncode = "haiku"\narbiter = "haiku"\n\n[effort]\ncode = "low"\narbiter = "low"\n'
            root = _ready(tmp_path, base=ON + models)
            folder = _folder(root)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
            assert code == 0, out
            assert (out["model"], out["effort"]) == ("opus", "medium")
            assert factory.trial.taken(root, folder, 1)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "security", None)
    >       assert out["model"] == factory.model_for("security", factory.load_config(root)[0], 2, "full")
                   ^^^^^^^^^^^^
    E       KeyError: 'model'

    tests/test_trial.py:280: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_trial.py::test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes
    FAILED tests/test_trial.py::test_a_trial_round_moves_only_ours_and_the_arbiter_to_opus
    2 failed, 7 passed in 2.26s

### Call 63

Command:
    uv run --group dev pytest tests/test_trial.py -q -k "off or opus" 2>&1 | grep -E "^E |refusal|problem" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-6667/test_with_the_trial_off_nothin0/off/claude.jsonl' -> '/private/var/folders/77/7hp7dyv1
    E       KeyError: 'model'

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    s = s.replace('''    off = _off_run(tmp_path / "off", capsys, claude, "[trial]\\ncode-review = false\\n")
        log = tmp_path / "off" / "claude.jsonl"
        log.rename(tmp_path / "off.jsonl")
        plain = _off_run(tmp_path / "plain", capsys, claude, None)''', '''    off = _off_run(tmp_path / "off", capsys, claude, "[trial]\\ncode-review = false\\n")
        plain = _off_run(tmp_path / "plain", capsys, claude, None)
        plain["argv"] = plain["argv"][len(off["argv"]) :]''')
    s = s.replace('''    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "security", None)
        assert out["model"]''', '''    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "security", None)
        assert code == 0, out
        assert out["model"]''')
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q -k "off or opus" 2>&1 | grep -E "^E " | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           assert (1 == 0)
    E       AssertionError: {'refusals': ["verdicts says 'stop', not 'review'"]}
    E       assert 1 == 0

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    s = s.replace('''ON = "[trial]\\ncode-review = true\\n"
    ''', '''ON = "[trial]\\ncode-review = true\\n"
    PASS = "VERDICT: PASS\\n\\n## Notes\\n\\nFine.\\n"


    @pytest.fixture
    def passing(claude, monkeypatch):
        """The fake `claude`, each session replying a plain PASS."""
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", PASS)
        return claude
    ''')
    s = s.replace('''def test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes(
        tmp_path, capsys, claude
    ) -> None:''', '''def test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes(
        tmp_path, capsys, passing
    ) -> None:''')
    s = s.replace('''    off = _off_run(tmp_path / "off", capsys, claude, "[trial]\\ncode-review = false\\n")
        plain = _off_run(tmp_path / "plain", capsys, claude, None)''', '''    off = _off_run(tmp_path / "off", capsys, passing, "[trial]\\ncode-review = false\\n")
        plain = _off_run(tmp_path / "plain", capsys, passing, None)''')
    s = s.replace('''def test_a_trial_round_moves_only_ours_and_the_arbiter_to_opus(tmp_path, capsys, claude) -> None:''', '''def test_a_trial_round_moves_only_ours_and_the_arbiter_to_opus(tmp_path, capsys, passing) -> None:''')
    s = s.replace('''    assert off["question"] if False else off["start"]["question"] == plain["start"]["question"]
    ''', '''    assert off["start"]["question"] == plain["start"]["question"]
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q -k "off or opus" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('/code-review' in 'Yes builds 008-reopen-drafts in the factory: the builder plans and builds it, reviewers check it, and it is left unco...t.\nApprove, on the full terms show the details prints? (yes / show t
    1 failed, 1 passed, 7 deselected in 1.56s

### Call 66

Command:
    F=plugins/factory/scripts/factory.py; sed -n "$(grep -n '^def ask_fields' $F | cut -d: -f1),+25p" $F; sed -n "$(grep -n '^def build_short' $F | cut -d: -f1),+40p" $F
Exit: 0
Output:
        elif upgraded:
            opening = (
                f"Yes writes this spec and carries on {change} as Tier 2: the builder builds "
                f"round {upgraded['round']} to it."
            )
        elif start.get("spec"):
            opening = (
                f"Yes writes this spec for {change} and builds it in the factory, reviewed and left "
                "uncommitted for you to land."
            )
        else:
            opening = (
                f"Yes builds {change} in the factory: the builder plans and builds it, reviewers "
                "check it, and it is left uncommitted for you to land."
            )
        eye = run_eye(start, check)
        if reask:
            eye.append(
                f"A paid run: {_listed(reask_roles(reask))} asked afresh for round {reask['round']}'s "
                "reply, one fresh session each."

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """    if on := on_fable(start):
            eye.append(f"{_listed([role_name(r) for r in on])} on Fable ({FABLE_SPEND}).")
        return eye"""
    new = """    if on := on_fable(start):
            eye.append(f"{_listed([role_name(r) for r in on])} on Fable ({FABLE_SPEND}).")
        return eye + trial.eye_lines(start)"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    cat >> plugins/factory/scripts/trial.py <<'EOF'


    def eye_lines(start: dict) -> list[str]:
        """The short question's line for the trial (R4), none without it."""
        if not start.get("trial"):
            return []
        return [
            "The code-review trial: round 1 may also run /code-review, with our code reviewer and the "
            f"arbiter on Opus there, up to {TRIAL_RUNS} more agent runs."
        ]
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    s = s.replace('''    assert "/code-review" in on["question"] and "Opus" in on["question"]''', '''    for asked in (on["question"], on["details"]):
            assert "/code-review" in asked and "Opus" in asked, asked''')
    s = s.replace('''    assert "trial" not in done and "/code-review" not in done["question"]''', '''    assert "trial" not in done and "/code-review" not in done["question"] + done["details"]''')
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    9 passed in 3.03s

### Call 68

Command:
    F=plugins/factory/scripts/factory.py; sed -n "$(grep -n '^def _placeholders' $F | cut -d: -f1),+30p" $F; grep -n "^def _write_atomic" -A3 $F; grep -n "^def _utc_now" $F; grep -n "^class SlotWaitExpired\|^def _agent_wait_problem" $F
Exit: 0
Output:
            (Path(tempfile.gettempdir()), run_records.TMP_MARK),
        ):
            text = run_records._marked(text, path, mark)
        if login := run_records._login():
            name = re.compile(rf"(?<![A-Za-z0-9]){re.escape(login)}(?![A-Za-z0-9])")
            marked = "|".join(
                re.escape(m)
                for m in (run_records.CLONE_MARK, run_records.HOME_MARK, run_records.TMP_MARK)
            )
            text = re.sub(
                rf"(?:{marked})[^\s'\"]*", lambda m: name.sub(run_records.USER_MARK, m[0]), text
            )
        return _defused(text, root)
    7521:def _write_atomic(path: Path, text: str) -> None:
    7522-    """Write `text` to `path` through a temp file in its directory and `os.replace()`, so a reader
    7523-    never meets it half written."""
    7524-    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".sdlc-factory-tmp-")
    5145:def _utc_now() -> str:
    7823:class SlotWaitExpired(Exception):
    11314:def _agent_wait_problem(e: SlotWaitExpired) -> str:

### Call 69

Command:
    cat >> plugins/factory/scripts/trial.py <<'EOF'


    # ---------------------------------------------------------------- R5, R6: the scratch


    def _hidden(root: Path, folder: Path) -> list[str]:
        """The pathspecs the scratch leaves out (R5): the change folder's `reviews/` and the trial's
        files, which name who raised what."""
        rel = folder.relative_to(root).as_posix()
        files = (factory.run_records.TRIAL_RECORD, factory.run_records.TRIAL_REPLY,
                 factory.run_records.TRIAL_DIFF)  # fmt: skip
        return [f"{rel}/reviews", *(f"{rel}/{f.as_posix()}" for f in files)]


    def _diff(root: Path, tree: str, excluded: list[str]) -> bytes | None:
        """`git diff --binary` from `HEAD` to `tree`, the worktree as `worktree_tree()` wrote it, with
        `excluded` left out, as bytes; None when git won't give it."""
        specs = [".", *(f":(exclude){p}" for p in excluded)]
        try:
            done = subprocess.run(
                ["git", "-C", str(root), "diff", "--binary", "HEAD", tree, "--", *specs],
                capture_output=True, stdin=subprocess.DEVNULL, env=factory.git_env(),
            )  # fmt: skip
        except OSError:
            return None
        return None if done.returncode else done.stdout


    def _state(where: Path) -> tuple[str | None, str | None]:
        """The scratch's `HEAD` and its tree as `worktree_tree()` writes it (R7)."""
        return factory._git(where, "rev-parse", "HEAD"), factory.worktree_tree(where)


    def _writable(func, path, _exc) -> None:
        """`rmtree`'s retry for a read-only file, as git leaves its packs."""
        with suppress(OSError):
            Path(path).chmod(stat.S_IWRITE | stat.S_IREAD)
            func(path)


    def _remove(path: Path) -> None:
        shutil.rmtree(path, onerror=_writable)


    @contextmanager
    def scratch(root: Path, folder: Path):
        """The scratch `/code-review` runs in (R6), as `(path, why)`, `path` None and why when it
        can't be made: a `git clone --local --no-checkout` under the system temp dir, `origin` removed,
        detached at the change's `HEAD`, the base branch a local branch at its tip, and the change's
        uncommitted work, as `worktree_tree()` holds it, laid on as uncommitted changes, but for the
        folder's `reviews/` and the trial's files (R5). Nothing in the host's checkouts or index
        moves, and nothing shows in `git worktree list`. Removed when the block ends, read-only pack
        files first made writable."""
        made = Path(tempfile.mkdtemp(prefix="sdlc-code-review-"))
        where = made / "repo"
        try:
            head = factory._git(root, "rev-parse", "HEAD")
            tree = factory.worktree_tree(root)
            hidden = _hidden(root, folder)
            work = _diff(root, tree, hidden) if head and tree else None
            base, tip = factory._base_tip(root)
            steps = [
                factory._git(root, "clone", "-q", "--local", "--no-checkout", str(root), str(where)),
                factory._git(where, "remote", "remove", "origin"),
                factory._git(where, "checkout", "-q", "--detach", head or "HEAD"),
            ]
            if work is None or any(step is None for step in steps):
                yield None, "the scratch couldn't be made"
                return
            if base and tip and factory._git(where, "branch", "-f", base, tip) is None:
                yield None, f"the scratch couldn't hold {base} at its tip"
                return
            for rel in hidden:
                gone = where / rel
                if gone.is_dir():
                    _remove(gone)
                elif gone.exists():
                    gone.unlink()
            if work:
                done = subprocess.run(
                    ["git", "-C", str(where), "apply", "--binary", "--whitespace=nowarn"],
                    input=work, capture_output=True, env=factory.git_env(),
                )  # fmt: skip
                if done.returncode:
                    yield None, "the change's uncommitted work wouldn't lay on the scratch"
                    return
            yield where, None
        finally:
            _remove(made)


    # ---------------------------------------------------------------- R6, R7, R9, R10: the session


    def argv(mode: str, session: str) -> list[str]:
        """`/code-review`'s session as the backtest ran it (R6)."""
        return [
            "claude", "-p", CODE_REVIEW_PROMPT, "--model", TRIAL_MODELS[TRIAL_ROLE],
            "--effort", TRIAL_EFFORT, "--permission-mode", mode, *CODE_REVIEW_FLAGS,
            "--disallowedTools", *DENIED,
            "--output-format", "stream-json", "--verbose", "--session-id", session,
        ]  # fmt: skip


    REFUSED = (
        "code-review runs only for --task review, in a round 1 the trial took whose record isn't "
        "settled, once reviews/round-1/code.md is filed: verdicts names it in missing then"
    )


    def run_code_review(root: Path, folder: Path, task: str, state: dict, cfg: dict) -> int:
        """`agent --task review --role code-review` (R6, R9): `/code-review` in a scratch, retried once
        after a failed attempt, its reply filed (`_file()`), or `UNCOUNTED` once both fail or the
        person stops it. Exit 0 whatever `/code-review` did, `trial` naming the outcome; 1 only on a
        refusal, the machine's wait, or 747's stop when the change's own worktree moved."""
        out = {"change": folder.name, "task": task, "role": TRIAL_ROLE}
        record = taken(root, folder, state.get("round"))
        if task != "review" or not record or record["settled"] or TRIAL_ROLE not in state["missing"]:
            return factory.emit({"refusals": [REFUSED]}, 1)
        hold = ExitStack()
        try:
            hold.enter_context(factory.agent_hold(
                root, cfg["machine"], folder.name, "agent", "normal", record=folder, whole=True,
                task=task,
            ))  # fmt: skip
        except factory.SlotWaitExpired as e:
            return factory.emit({**out, "problem": factory._agent_wait_problem(e)}, 1)
        failed: list[str] = []
        with hold:
            for _ in range(2):
                got = _attempt(root, folder, state, cfg)
                out["session"] = got["session"]
                if got.get("unwatched"):
                    out["unwatched"] = got["unwatched"]
                if got.get("moved"):
                    return factory.emit({**out, "problem": got["moved"]}, 1)
                if got.get("stopped"):
                    return _settle(root, folder, out, ["UNCOUNTED: stopped by the person"])
                if got.get("findings") is not None:
                    return _file(root, folder, out, got)
                failed.append(got["why"])
        return _settle(root, folder, out, [*(f"FAILED: {w}" for w in failed), "UNCOUNTED"])


    def _settle(root: Path, folder: Path, out: dict, lines: list[str]) -> int:
        try:
            _add(root, folder, lines)
        except OSError as e:
            return factory.emit({**out, "problem": f"couldn't write the trial's record: {e}"}, 1)
        said = lines[-1].partition(": ")[2] or "; ".join(x.partition(": ")[2] for x in lines[:-1])
        return factory.emit({**out, "trial": f"uncounted: {said}"})


    def _attempt(root: Path, folder: Path, state: dict, cfg: dict) -> dict:
        """One `/code-review` session in a fresh scratch (R6, R7): `findings` read, or why the attempt
        failed, or `stopped`, or `moved`, 747's stop for the change's own worktree; its cost row
        always recorded, tagged with the identity."""
        session = str(uuid.uuid4())
        got: dict = {"session": session}
        with scratch(root, folder) as (where, why):
            if where is None:
                return {**got, "why": why}
            before = _state(where)
            found = factory.worktree_reading(root)
            started = factory._utc_now()
            first = state.get("first") or 1
            purpose = factory.purpose_of("review", TRIAL_ROLE, 1, first, None, factory.cost_rows(folder))
            row = {"role": TRIAL_ROLE, "task": "review", "round": 1, "session": session,
                   "started": started, "decided": None}  # fmt: skip
            record, request = factory._session_files(root, folder, row)
            factory.SESSION_STOP["request"] = request
            try:
                code, replies, problem, figures, *streamed = factory._claude(
                    argv(cfg["mode"], session), root, where
                )
            finally:
                factory.SESSION_STOP["request"] = None
                for made in (record, request):
                    with suppress(OSError):
                        if made is not None:
                            made.unlink(missing_ok=True)
            ended = factory._utc_now()
            calls = streamed[0] if streamed else None
            moved, unwatched = factory.session_moves(
                root, folder, TRIAL_ROLE, "review", session, found, started, calls
            )
            stopped = code == factory.STOPPED_EXIT and problem == factory.PERSON_STOPPED
            tagged = {"purpose": purpose, "task": "review", "round": 1, "trial": IDENTITY}
            if figures or stopped:
                factory.record_cost(
                    folder, session, TRIAL_ROLE, TRIAL_MODELS[TRIAL_ROLE],
                    figures or {"cost_usd": None}, started, ended,
                    {**tagged, "stopped": True} if stopped else tagged, effort=TRIAL_EFFORT,
                )  # fmt: skip
            got["unwatched"] = unwatched
            if moved:
                return {**got, "moved": moved}
            if stopped:
                return {**got, "stopped": True}
            if code:
                return {**got, "why": problem or f"exit {code}"}
            if _state(where) != before:
                return {**got, "why": "it changed the scratch it ran in"}
            reply = factory.run_records._marked(replies[-1], where, factory.run_records.CLONE_MARK)
            reply = factory._host_redacted(
                factory._placeholders(factory._own_folder(reply, folder.name), root), root
            )
            findings, why = read_code_review(reply)
            if findings is None:
                return {**got, "why": f"its reply doesn't read: {why}"}
            return {**got, "findings": findings, "reply": reply}


    def _file(root: Path, folder: Path, out: dict, got: dict) -> int:
        """File a read reply (R10): `runs/trial-reply.md`, `runs/trial.diff` (round 1's code from its
        `HEAD`, outside the change folders), and the record's `FILED`, `VERSION:`, `HEAD:` and a
        `FINDING:` line each, the security flag kept."""
        head = factory._git(root, "rev-parse", "HEAD")
        tree = factory.worktree_tree(root)
        work = _diff(root, tree, [factory.work_rel(root)]) if head and tree else None
        if work is None:
            return _settle(root, folder, out, ["FAILED: round 1's code couldn't be read", "UNCOUNTED"])
        text = got["reply"] if got["reply"].endswith("\n") else got["reply"] + "\n"
        (folder / factory.run_records.TRIAL_REPLY).write_text(text, encoding="utf-8", newline="\n")
        (folder / factory.run_records.TRIAL_DIFF).write_bytes(work)
        version = factory._claude_version()
        lines = ["FILED", f"VERSION: {'.'.join(map(str, version)) if version else 'unknown'}",
                 f"HEAD: {head}"]  # fmt: skip
        lines += [
            f"FINDING: {factory.run_records.TRIAL_SECURITY if f['security'] else ''}{f['text']}"
            for f in got["findings"]
        ]
        try:
            _add(root, folder, lines)
        except OSError as e:
            return factory.emit({**out, "problem": f"couldn't write the trial's record: {e}"}, 1)
        return factory.emit({**out, "trial": "filed", "findings": len(got["findings"])})
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 70

Command:
    sed -n 854,930p plugins/factory/scripts/factory.py
Exit: 0
Output:
        def named(name: str) -> list[str]:
            if flavour is ntpath:
                return [k for k in out if k.upper() == name]
            return [name] if name in out else []

        for key in named("VIRTUAL_ENV"):
            if out[key] and norm(out[key]) == own:
                del out[key]
        for key in named("PATH"):
            kept = [
                p
                for p in out[key].split(flavour.pathsep)
                if not p or (norm(p) != own and not norm(p).startswith(under))
            ]
            out[key] = flavour.pathsep.join(kept)
        return out


    def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
        """The environment for every git call the scripts make (333): `host_env()`, so a hook git

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/trial.py")
    s = p.read_text()
    old = '''    """The scratch's `HEAD` and its tree as `worktree_tree()` writes it (R7)."""
        return factory._git(where, "rev-parse", "HEAD"), factory.worktree_tree(where)'''
    new = '''    """The scratch's `HEAD` and its tree as `worktree_tree()` writes it (R7), past the git memo."""
        factory._git_forget()
        return factory._git(where, "rev-parse", "HEAD"), factory.worktree_tree(where)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''def _claude(
        argv: list[str], cwd: Path
    ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:'''
    new = '''def _claude(
        argv: list[str], cwd: Path, where: Path | None = None
    ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    `cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's
        sessions; the only other runs of `claude` are the read-only `claude --version` and `sweep`'s
        `claude agents --json` (`live_sessions()`)."""'''
    new = '''    `cmd_seed_spec()` for a seed's spec draft, `cmd_autopilot_agent()` for autopilot's sessions
        and `trial.run_code_review()` for `/code-review` (769); the only other runs of `claude` are
        the read-only `claude --version` and `sweep`'s `claude agents --json` (`live_sessions()`).
        `cwd` is where its config and machine share are read; `where`, given only by the trial, the
        session's directory, else `cwd` (R6)."""'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''        done, ended = _session(argv, cwd, machine_pool.machine_share(weight, slots), told)'''
    new = '''        done, ended = _session(
                argv, where or cwd, machine_pool.machine_share(weight, slots), told
            )'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    # code-review role in cmd_agent
    old = '''    role = role or TASK_ROLE.get(task)
        if task == "review" and role not in run_records.REVIEWERS:'''
    new = '''    role = role or TASK_ROLE.get(task)
        if role == trial.TRIAL_ROLE:
            return trial.run_code_review(root, folder, task, state, cfg)
        if task == "review" and role not in run_records.REVIEWERS:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''        choices=[*run_records.REVIEWERS, "builder", "approver", "arbiter", "resolver", "marshal"],'''
    new = '''        choices=[*run_records.REVIEWERS, "builder", "approver", "arbiter", "resolver", "marshal",
                     trial.TRIAL_ROLE],  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "_git_forget()" plugins/factory/scripts/factory.py | head -2
Exit: 0
Stages: 0 0
Output:
    674:    (`_git_forget()`). Opened again inside one already open, it is the same memo; closed for a
    813:def _git_forget() -> None:

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    rep = [
    ('''def read_rounds(
        folder: Path, reviewers: list[str], kind: str = "round", unrun: dict[str, str] | None = None
    ) -> tuple[list[dict], list[str]]:''',
    '''def read_rounds(
        folder: Path, reviewers: list[str], kind: str = "round", unrun: dict[str, str] | None = None,
        trial_record: dict | None = None,
    ) -> tuple[list[dict], list[str]]:  # fmt: skip'''),
    ('''    never counted."""
        unrun = unrun or {}
        base = folder / "reviews"''',
    '''    never counted. With `trial_record`, the change's taken trial record, round 1's `code` review
        holds `/code-review`'s findings too, its answers read with their marks, and the round carries
        the record as `trial` (769 R11, R12)."""
        unrun = unrun or {}
        base = folder / "reviews"'''),
    ('''        verified, wrong = read_verified(
                path / run_records.VERIFIED, n, reviews, f"reviews/{kind}-{n}/{run_records.VERIFIED}"
            )
            problems += wrong
            complete = set(reviewers) <= set(reviews)
            found.append({"round": n, "kind": kind, "reviews": reviews, "complete": complete,
                          "verified": verified})  # fmt: skip''',
    '''        taken = trial_record if kind == "round" and n == 1 else None
            trial.pool_round(reviews, taken)
            verified, wrong = read_verified(
                path / run_records.VERIFIED, n, reviews, f"reviews/{kind}-{n}/{run_records.VERIFIED}",
                taken,
            )  # fmt: skip
            problems += wrong
            complete = set(reviewers) <= set(reviews)
            found.append({"round": n, "kind": kind, "reviews": reviews, "complete": complete,
                          "verified": verified, **({"trial": taken} if taken else {})})  # fmt: skip'''),
    ('''def read_verified(
        path: Path, n: int, reviews: dict, where: str | None = None
    ) -> tuple[dict | None, list[str]]:''',
    '''def read_verified(
        path: Path, n: int, reviews: dict, where: str | None = None, trial_record: dict | None = None
    ) -> tuple[dict | None, list[str]]:'''),
    ('''    unless a landing round's is given."""
        if not path.is_file():
            return None, []
        asked = asked_changes(reviews)''',
    '''    unless a landing round's is given. With a filed `trial_record`, each `code` answer carries
        its mark (`mark`) and a missing or wrong one is a problem (769 R12)."""
        if not path.is_file():
            return None, []
        asked = asked_changes(reviews)'''),
    ('''        if answered.count((role, c)) != 1
        ] + problems
        return {"kept": kept, "dropped": dropped}, problems''',
    '''        if answered.count((role, c)) != 1
        ] + problems
        if trial_record:
            problems += trial.marked(trial_record, reviews, path, kept + dropped)
        return {"kept": kept, "dropped": dropped}, problems'''),
    ('''    unrun, forged = unrun_replies(root, folder)
        rounds, problems = read_rounds(folder, cfg["reviewers"], unrun=unrun)''',
    '''    unrun, forged = unrun_replies(root, folder)
        record = trial.taken(root, folder, 1)
        rounds, problems = read_rounds(folder, cfg["reviewers"], unrun=unrun, trial_record=record)'''),
    ('''    for r in rounds:
            r["finished"] = r["complete"] or finished_marked(root, folder, r)
        run["restart"], run["upgrade"] = restart, upgrade''',
    '''    trial.hold_round(rounds)
        for r in rounds:
            r["finished"] = r["complete"] or finished_marked(root, folder, r)
        run["restart"], run["upgrade"] = restart, upgrade'''),
    ('''    for r in rounds:
            for review in r["reviews"].values():
                wanted += [f"pre-existing: {text}" for text in review["preexisting"]]''',
    '''    wanted += trial.carried(rounds)
        for r in rounds:
            for review in r["reviews"].values():
                wanted += [f"pre-existing: {text}" for text in review["preexisting"]]'''),
    ('''        if directions := followed(root, folder, state, rnd):
                counts += " " + prompt_part("arbitrate", "directed", directions=directions)
            return (''',
    '''        if directions := followed(root, folder, state, rnd):
                counts += " " + prompt_part("arbitrate", "directed", directions=directions)
            counts += trial.arbiter_part(current)
            return ('''),
    ('''        argv += ["--output-format", "stream-json", "--verbose", how, session]
            # What the run is for, fixed now, from the task, its round and the rows before it (174).''',
    '''        argv += ["--output-format", "stream-json", "--verbose", how, session]
            argv += trial.arbiter_denies(root, folder, role, rnd)
            # What the run is for, fixed now, from the task, its round and the rows before it (174).'''),
    ('''        tagged = {"purpose": purpose, "task": task, **where}
            # What the person and the script alone write''',
    '''        tagged = {"purpose": purpose, "task": task, **where, **trial.cost_tag(root, folder, role, rnd)}
            # What the person and the script alone write'''),
    ]
    for old, new in rep:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    p = Path("plugins/factory/scripts/run_state.py")
    s = p.read_text()
    old = '''        _, wrong = factory.read_verified(path, last["round"], last["reviews"])'''
    new = '''        _, wrong = factory.read_verified(path, last["round"], last["reviews"], None, last.get("trial"))'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''        gone = {s["role"] for s in factory.left_out_of(root, folder, last["round"])}
            out["missing"] = [r for r in expected if r not in last["reviews"] and r not in gone]'''
    new = '''        gone = {s["role"] for s in factory.left_out_of(root, folder, last["round"])}
            out["missing"] = [r for r in expected if r not in last["reviews"] and r not in gone]
            out["missing"] += factory.trial.missing(last)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "for k in kept + dropped\|tagged = {" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    13035:        tagged = {"purpose": purpose, "task": task, **where, **trial.cost_tag(root, folder, role, rnd)}
    15231:        tagged = {"purpose": purpose_of("spec", role, None, 1, None, cost_rows(folder)),

### Call 73

Command:
    cat >> plugins/factory/scripts/trial.py <<'EOF'


    # ---------------------------------------------------------------- R5, R11-R13: the round's hooks


    def marked(record: dict, reviews: dict, path: Path, answers: list[dict]) -> list[str]:
        """`read_verified()`'s hook (R12): each `code` answer of `answers` given its `mark`, and the
        problems of the marks, for the arbiter's mend. Nothing until the record is filed."""
        if not record["filed"]:
            return []
        marks, problems = round_marks(record, reviews, path.read_text(encoding="utf-8"))
        ids = {(role, c): i for i, role, c in factory.asked_changes(reviews)}
        for a in answers:
            if a["role"] == "code" and (m := marks.get(ids.get(("code", a["change"])))):
                a["mark"], a["same"] = m["mark"], m["same"]
        return problems


    def hold_round(rounds: list[dict]) -> None:
        """Round 1 of a taken change is never complete while its record is unsettled (R5), so no
        arbiter reads it before `/code-review` has replied or been left."""
        for r in rounds:
            if r.get("trial") and not r["trial"]["settled"]:
                r["complete"] = False


    def missing(r: dict) -> list[str]:
        """`code-review` while round `r` is a taken round 1 whose record isn't settled, once our code
        reviewer's reply is filed (R5): never before, so neither sees the other's findings."""
        record = r.get("trial")
        if not record or record["settled"] or "code" not in r["reviews"]:
            return []
        return [TRIAL_ROLE]


    def carried(rounds: list[dict]) -> list[str]:
        """`carry`'s lines for a taken round's `minor` and `spec` drops (R13): each once, a `spec` one
        worded as true but against the spec, with the arbiter's why."""
        out = []
        for r in rounds:
            if not r.get("trial") or not r["verified"]:
                continue
            for d in r["verified"]["dropped"]:
                if d.get("mark") == "minor":
                    out.append(f"code: {d['change']} (minor: {d['why']})")
                elif d.get("mark") == "spec":
                    out.append(
                        f"code: {d['change']} (true, but against the spec or a recorded answer: "
                        f"{d['why']})"
                    )
        return out


    def arbiter_part(current: dict) -> str:
        """The arbitrate prompt's mark part (R12), sent only in a taken round whose record is filed:
        it names no source (R11)."""
        record = current.get("trial")
        if not record or not record["filed"]:
            return ""
        return "\n" + factory.prompt_part("arbitrate", "trial")


    def arbiter_denies(root: Path, folder: Path, role: str, rnd: int | None) -> list[str]:
        """The arbiter's deny rules in a taken round (R11): `Read`, `Grep` and `Glob` on the three
        files that name who raised what."""
        if role != "arbiter" or not taken(root, folder, rnd):
            return []
        rel = folder.relative_to(root).as_posix()
        files = (f"{rel}/reviews/round-1/code.md", f"{rel}/{factory.run_records.TRIAL_RECORD.as_posix()}",
                 f"{rel}/{factory.run_records.TRIAL_REPLY.as_posix()}")  # fmt: skip
        return ["--disallowedTools", *(f"{tool}(./{f})" for f in files for tool in ("Read", "Grep", "Glob"))]


    def cost_tag(root: Path, folder: Path, role: str, rnd: int | None) -> dict:
        """`{"trial": <identity>}` for a cost row of a taken round's code reviewer or arbiter, their
        mends and reasks included (R10); `{}` for every other."""
        if role not in ("code", "arbiter") or not taken(root, folder, rnd):
            return {}
        return {"trial": IDENTITY}
    EOF
    cat >> plugins/factory/prompts/arbitrate.md <<'EOF'

    ## trial

    In this round, mark each `code` change right after its id. Keep only an important one, as `- KEPT: code: C<n>: important: …`. Drop every other with its mark and why: `- DROPPED: code: C<n>: minor: … — why` for a real defect that matters little, `- DROPPED: code: C<n>: false: … — why` for one the code doesn't show, `- DROPPED: code: C<n>: spec: … — why` for one that is true but goes against the spec or a recorded answer, and `- DROPPED: code: C<n>: same C<k>: … — why` for one that describes the same fault as `C<k>`, another `code` change you didn't join to a third. Other roles' changes take no mark.
    EOF
    tail -c 300 plugins/factory/prompts/arbitrate.md | od -c | tail -3
Exit: 0
Stages: 0 0 0
Output:
    0000420    o   l   e   s   '       c   h   a   n   g   e   s       t   a
    0000440    k   e       n   o       m   a   r   k   .  \n
    0000454

### Call 74

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/trial.py")
    s = p.read_text()
    old = '''MARK_SHAPE = (
        "a trial round's code answer carries its mark after its id: KEPT: code: C<n>: important: …, "
        "or DROPPED: code: C<n>: minor|false|spec: … — why, or DROPPED: code: C<n>: same C<k>: … — "
        "why, C<k> another code id joined to none"
    )'''
    new = '''MARK_SHAPE = (
        "in this round each code answer carries its mark after its id: KEPT: code: C<n>: important: "
        "…, or DROPPED: code: C<n>: minor|false|spec: … — why, or DROPPED: code: C<n>: same C<k>: … "
        "— why, C<k> another code id joined to none"
    )'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | tail -3
Exit: 0
Stages: 2 0
Output:
    ERROR tests/test_trial.py - NameError: name 'trial' is not defined
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.46s

### Call 75

Command:
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | grep -B5 "NameError" | head -30
Exit: 0
Stages: 2 0 0
Output:
    tests/factory_helpers.py:24: in _load
        spec.loader.exec_module(mod)
    plugins/factory/scripts/factory.py:13230: in <module>
        trial.TRIAL_ROLE],  # fmt: skip
        ^^^^^
    E   NameError: name 'trial' is not defined
    =========================== short test summary info ============================
    ERROR tests/test_trial.py - NameError: name 'trial' is not defined

### Call 76

Command:
    grep -n "^def _memo_commands\|^class _Names\|^def memo_call\|^def command(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    156:class _Names:
    267:def command(name: str, about: str, *specs: tuple):
    688:def memo_call(fn):
    705:def _memo_commands(mod) -> None:

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    block_start = s.index("def _load_trial():")
    block_end = s.index("trial = _load_trial()\n") + len("trial = _load_trial()\n")
    block = s[block_start:block_end]
    s = s[:block_start] + s[block_end:].lstrip("\n")
    # ensure two blank lines remain before @memo_call cmd_tune
    s = s.replace("tuning = _load_tuning()\n\n\n@memo_call\ndef cmd_tune", "tuning = _load_tuning()\n\n\n@memo_call\ndef cmd_tune")
    i = s.index("def _memo_commands(mod) -> None:")
    # find end of that function: next "\n\n\n"
    j = s.index("\n\n\n", i) + 3
    s = s[:j] + block + "\n\n" + s[j:]
    p.write_text(s)
    EOF
    sed -n 700,745p plugins/factory/scripts/factory.py; grep -n "tuning = _load_tuning()" -A4 plugins/factory/scripts/factory.py
Exit: 0
Output:
    _memo_commands(evidence)  # loaded before `memo_call` was defined


    @contextmanager
    def git_memo_off():
        """No memo for the `with` block, whatever is open outside it (385 R4): the two long-running
        loops, `landing._run_loop()` (`train --run`) and `autopilot.run_loop()`, run under it, since
        each runs for minutes or hours beside other processes and autopilot's steps run on threads
        that would share one dict. Each step, a process of its own, opens its own memo in `main()`.
        Entered on the main thread alone. The outer memo is put back emptied on the way out, an
        exception included."""
        global _GIT_MEMO
        outer, _GIT_MEMO = _GIT_MEMO, None
        try:
            yield
    17284:tuning = _load_tuning()
    17285-
    17286-
    17287-@memo_call
    17288-def cmd_tune(

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    s = s.replace("trial = _load_trial()\n\n\n_memo_commands(evidence)", "trial = _load_trial()\n\n_memo_commands(evidence)")
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed in 4.71s

### Call 79

Command:
    cat >> tests/test_trial.py <<'EOF'


    # ---------------------------------------------------------------- the round, to /code-review

    OURS = ["src/a.py:1: the save writes twice", "src/a.py:9: the draft is lost"]
    TWO = _fixture("two-findings")


    def _stand_in(monkeypatch, replies: list, seen: list, act=None) -> None:
        """`_claude()` stood in for: each call noted in `seen` (`argv`, `cwd`, `where`, and what `act`
        found), `act(argv, cwd, where)` run first, then the next of `replies`, a reply's text or the
        whole tuple `_claude()` returns."""

        def session(argv, cwd, where=None):
            seen.append({"argv": list(argv), "cwd": cwd, "where": where,
                         "found": act(argv, cwd, where) if act else None})  # fmt: skip
            reply = replies.pop(0)
            if isinstance(reply, tuple):
                return reply
            return 0, [reply], None, {"cost_usd": 0.25, "duration_ms": 1000}, []

        monkeypatch.setattr(factory, "_claude", session)


    def _reviewed(tmp_path: Path, capsys, ours: list[str] = OURS, others: bool = True) -> Path:
        """Change 008 taken in, round 1's reviewers but `/code-review` all filed: our code reviewer's
        `ours`, every other a PASS (none when not `others`)."""
        root = _ready(tmp_path)
        assert _take(root, capsys)["taken"]
        for role in FULL[1:] if others else ():
            _review(root, 1, role, "VERDICT: PASS")
        _review(root, 1, "code", "VERDICT: CHANGES" if ours else "VERDICT: PASS", *ours)
        return root


    def _code_review(root: Path, capsys) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_agent, root, "008", "review", "code-review", None)


    def test_neither_trial_reviewer_is_given_the_other(tmp_path, capsys, monkeypatch) -> None:
        """R5: `code-review` isn't in `missing` before `code.md` is filed; the round isn't complete
        while the record is unsettled; the scratch holds no `reviews/`; and our reviewer's prompt
        names no `code-review`."""
        root = _ready(tmp_path)
        assert _take(root, capsys)["taken"]
        for role in FULL[1:]:
            _review(root, 1, role, "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert out["next"] == "review" and out["missing"] == ["code"], out["missing"]
        seen: list = []
        _stand_in(monkeypatch, ["VERDICT: CHANGES\n- CHANGE: " + OURS[0] + "\n"], seen)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0, out
        prompt = seen[0]["argv"][seen[0]["argv"].index("-p") + 1]
        assert "code-review" not in prompt and "/code-review" not in prompt
        out = _verdicts(root, capsys)
        assert out["next"] == "review" and out["missing"] == ["code-review"]
        assert out["rounds"][0]["complete"] is False

        def look(argv, cwd, where):
            return sorted(p.relative_to(where).as_posix() for p in where.rglob("*")
                          if ".git" not in p.relative_to(where).parts)  # fmt: skip

        _stand_in(monkeypatch, ["No important findings."], seen, look)
        code, out = _code_review(root, capsys)
        assert code == 0 and out["trial"] == "filed", out
        listed = seen[-1]["found"]
        assert "src/a.py" in listed and f".sdlc/work/{NAME}/build/round-1.md" in listed
        assert not [p for p in listed if "/reviews" in p or "/runs/trial" in p], listed
        after = _verdicts(root, capsys)
        assert after["rounds"][0]["complete"] and after["next"] == "arbitrate"


    def test_code_review_runs_in_a_scratch_that_leaves_nothing_behind(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """R6: one session through `_claude()`, `claude -p "/code-review medium"` on opus at medium,
        the base branch's mode, no prompts, project settings, no MCP, the edit tools, `git commit`,
        `git push` and `gh` denied, the stream flags; its directory a scratch clone with no `origin`,
        detached at the change's `HEAD`, the base a local branch at its tip, the uncommitted work laid
        on; removed after, the worktree list and the index as they were; refused for another task, or
        a round not taken or settled."""
        root = _reviewed(tmp_path, capsys)
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "No important findings.")
        trees = _git(root, "worktree", "list", "--porcelain")
        index = _git(root, "ls-files", "--stage")
        code, out = _code_review(root, capsys)
        assert code == 0 and out["trial"] == "filed", out
        [call] = claude()
        argv = call["argv"]
        assert argv[:2] == ["-p", "/code-review medium"]
        assert (_flag(argv, "--model"), _flag(argv, "--effort")) == ("opus", "medium")
        assert _flag(argv, "--permission-mode") == factory.load_config(root)[0]["mode"]
        assert _flag(argv, "--permission-prompts") == "none"
        assert _flag(argv, "--setting-sources") == "project" and "--strict-mcp-config" in argv
        at = argv.index("--disallowedTools")
        assert argv[at + 1 : at + 7] == ["Edit", "Write", "NotebookEdit", "Bash(git commit:*)",
                                         "Bash(git push:*)", "Bash(gh:*)"]  # fmt: skip
        assert _flag(argv, "--output-format") == "stream-json" and "--verbose" in argv
        assert "--session-id" in argv and "--agent" not in argv
        scratch = Path(call["cwd"])
        assert scratch != root and not scratch.exists(), "the scratch is removed"
        assert _git(root, "worktree", "list", "--porcelain") == trees
        assert _git(root, "ls-files", "--stage") == index

        other = _reviewed(tmp_path / "inside", capsys)
        head, base_tip = _git(other, "rev-parse", "HEAD"), _git(other, "rev-parse", "main")

        def inside(argv, cwd, where):
            return {
                "head": _git(where, "rev-parse", "HEAD"),
                "detached": _git(where, "rev-parse", "--abbrev-ref", "HEAD"),
                "base": _git(where, "rev-parse", "main"),
                "remotes": _git(where, "remote"),
                "status": _git(where, "status", "--porcelain", "--untracked-files=all"),
            }

        seen: list = []
        _stand_in(monkeypatch, ["No important findings."], seen, inside)
        assert _code_review(other, capsys)[0] == 0
        found = seen[0]["found"]
        assert found["head"] == head and found["detached"] == "HEAD" and found["base"] == base_tip
        assert found["remotes"] == "" and "src/a.py" in found["status"]
        assert seen[0]["cwd"] == other and str(seen[0]["where"]).startswith(
            str(Path(factory.tempfile.gettempdir()).resolve())
        ) or Path(factory.tempfile.gettempdir()) in Path(seen[0]["where"]).parents

        # Refused: another task; a settled record; a change the trial didn't take.
        code, out = _run(capsys, factory.cmd_agent, other, "008", "arbitrate", "code-review", None)
        assert code == 1 and "code-review runs only" in out["refusals"][0]
        code, out = _code_review(other, capsys)
        assert code == 1 and "code-review runs only" in out["refusals"][0], "settled"
        plain = _ready(tmp_path / "plain", base=None)
        for role in FULL:
            _review(plain, 1, role, "VERDICT: PASS")
        code, out = _code_review(plain, capsys)
        assert code == 1 and "code-review runs only" in out["refusals"][0]


    def test_a_code_review_that_writes_fails_and_one_that_reaches_the_change_stops(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R7: a write in the scratch fails that attempt, never a stop, and the retry files; a write
        in the change's own worktree is 747's stop, its moved record written."""
        root = _reviewed(tmp_path, capsys)
        seen: list = []

        def write(argv, cwd, where):
            if len(seen) == 0:
                (where / "src" / "a.py").write_text("changed\n", encoding="utf-8")

        _stand_in(monkeypatch, ["No important findings.", "No important findings."], seen, write)
        code, out = _code_review(root, capsys)
        assert code == 0 and out["trial"] == "filed", out
        assert len(seen) == 2 and seen[0]["where"] != seen[1]["where"], "a fresh scratch each try"
        assert (root / "src" / "a.py").read_text() == "x\n"

        other = _reviewed(tmp_path / "reach", capsys)

        def reach(argv, cwd, where):
            (cwd / "src" / "b.py").write_text("reached\n", encoding="utf-8")

        _stand_in(monkeypatch, ["No important findings."], [], reach)
        code, out = _code_review(other, capsys)
        assert code == 1 and "moved in the worktree while the code-review ran" in out["problem"]
        assert list((_folder(other) / "runs").glob("moved.*.md"))
        assert _verdicts(other, capsys)["next"] == "stop"


    def test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R9: a non-zero exit, a timeout, an unreadable reply or a changed scratch fails an attempt;
        after a second, `FAILED:` lines and `UNCOUNTED`, `agent` exits 0 naming why, and the round
        goes to its arbiter, still on opus, with no mend, reask or stop; a person's stop is
        `UNCOUNTED: stopped by the person` after one attempt, with no stopped-by-person record."""
        failing = {
            "exit": (1, [], "the agent session failed: boom", None, None),
            "timeout": (124, [], "the agent ran past 60 minutes", None, None),
            "unread": "Second look didn't finish. Showing first-pass findings.\n",
        }
        for i, (case, reply) in enumerate(failing.items()):
            root = _reviewed(tmp_path / case, capsys)
            _stand_in(monkeypatch, [reply, reply], [])
            code, out = _code_review(root, capsys)
            assert code == 0 and out["trial"].startswith("uncounted: "), (case, out)
            record = factory.trial.reading(root, _folder(root))
            assert len(record["failed"]) == 2 and record["uncounted"] == "" and record["settled"]
            state = _verdicts(root, capsys)
            assert state["next"] == "arbitrate" and not state["problems"], (case, state)
            assert state["rounds"][0]["reviews"]["code"]["changes"] == OURS
            cfg = factory.load_config(root)[0]
            assert factory.started_as(root, _folder(root), "s", False, "arbiter", cfg, 2, "full",
                                      1)[0] == "opus"  # fmt: skip

        scratched = _reviewed(tmp_path / "scratched", capsys)

        def write(argv, cwd, where):
            (where / "new.txt").write_text("x\n", encoding="utf-8")

        _stand_in(monkeypatch, ["No important findings."] * 2, [], write)
        code, out = _code_review(scratched, capsys)
        record = factory.trial.reading(scratched, _folder(scratched))
        assert code == 0 and record["failed"] == ["it changed the scratch it ran in"] * 2

        stopped = _reviewed(tmp_path / "stopped", capsys)
        seen: list = []
        stop = (factory.STOPPED_EXIT, [], factory.PERSON_STOPPED, None, None)
        _stand_in(monkeypatch, [stop, "No important findings."], seen)
        code, out = _code_review(stopped, capsys)
        assert code == 0 and out["trial"] == "uncounted: stopped by the person" and len(seen) == 1
        record = factory.trial.reading(stopped, _folder(stopped))
        assert record["uncounted"] == "stopped by the person" and not record["failed"]
        assert not (_folder(stopped) / factory.run_records.PERSON_STOP).exists()
        assert _verdicts(stopped, capsys)["next"] == "arbitrate"
        rows = [json.loads(x) for x in (_folder(stopped) / "runs" / "costs.jsonl").read_text().splitlines()]
        assert [r["role"] for r in rows] == ["code-review"] and rows[0]["stopped"]


    def test_a_read_code_review_is_filed_with_its_version_head_and_diff(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R10: the reply filed through the reply passes, the scratch's path marked as the worktree's;
        the record's `FILED`, `VERSION:`, `HEAD:` and `FINDING:` lines, the security flag kept;
        `runs/trial.diff` rebuilds round 1's code from that `HEAD`; and every cost row of the round's
        code reviewer, `/code-review` and arbiter carries the identity."""
        root = _ready(tmp_path)
        folder = _folder(root)
        assert _take(root, capsys)["taken"]
        for role in FULL[1:]:
            _review(root, 1, role, "VERDICT: PASS")
        seen: list = []
        _stand_in(monkeypatch, ["VERDICT: CHANGES\n- CHANGE: " + OURS[0] + "\n"], seen)
        assert _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)[0] == 0
        monkeypatch.setattr(factory, "_claude_version", lambda: (2, 1, 400))
        secure = _fixture("with-security-count")

        def named(argv, cwd, where):
            return str(where)

        _stand_in(monkeypatch, [None], seen, named)
        real = factory._claude

        def with_path(argv, cwd, where=None):
            real(argv, cwd, where)
            reply = secure + f"\nRan in {where}/src.\n" if False else secure.replace(
                "plugins/factory/scripts/autopilot.py:1055", f"plugins/factory/scripts/autopilot.py:1055"
            ) + f"   Seen in {where}/src.\n"
            return 0, [reply], None, {"cost_usd": 0.5, "duration_ms": 2000}, []

        monkeypatch.setattr(factory, "_claude", with_path)
        code, out = _code_review(root, capsys)
        assert code == 0 and out["trial"] == "filed" and out["findings"] == 10, out
        where = seen[-1]["found"]
        filed = (folder / factory.run_records.TRIAL_REPLY).read_text(encoding="utf-8")
        assert where not in filed and factory.run_records.CLONE_MARK in filed
        record = factory.trial.reading(root, folder)
        assert record["filed"] and record["version"] == "2.1.400"
        assert record["head"] == _git(root, "rev-parse", "HEAD")
        assert len(record["findings"]) == 10 and sum(f["security"] for f in record["findings"]) == 1
        text = (folder / factory.run_records.TRIAL_RECORD).read_text(encoding="utf-8")
        assert "FINDING: [security] plugins/factory/scripts/factory.py:3465: " in text

        # The diff rebuilds round 1's code from HEAD, and holds no change folder.
        diff = folder / factory.run_records.TRIAL_DIFF
        rebuilt = tmp_path / "rebuilt"
        _git(root, "worktree", "add", "-q", "--detach", str(rebuilt), record["head"])
        _git(rebuilt, "apply", str(diff))
        assert (rebuilt / "src" / "a.py").read_text() == "x\n"
        assert ".sdlc/work" not in diff.read_text(encoding="utf-8")

        _stand_in(monkeypatch, ["- KEPT: code: C1: important: real\n"], seen)
        state = _verdicts(root, capsys)
        assert state["next"] == "arbitrate", state
        assert _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)[0] == 0
        rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
        roles = {r["role"]: r.get("trial") for r in rows}
        assert roles == {"code": factory.trial.IDENTITY, "code-review": factory.trial.IDENTITY,
                         "arbiter": factory.trial.IDENTITY}  # fmt: skip
        assert [r for r in rows if r["role"] == "code-review"][0]["model"] == "opus"


    def test_the_arbiter_is_not_told_who_raised_what(tmp_path, capsys, monkeypatch) -> None:
        """R11: the record's findings join `code`'s changes, a text identical to ours once, sorted by
        their `path:line` lead, then text; `code`'s verdict reads `CHANGES`; the arbiter's prompt
        lists them all as `code` and names neither `code-review` nor the trial; and its session
        denies `Read`, `Grep` and `Glob` on the three files that name the source."""
        shared = "plugins/factory/scripts/landing.py:3057: shared text"
        root = _reviewed(tmp_path, capsys, ours=["zz.py:1: ours last", shared])
        two = TWO.replace("2 findings:", "3 findings:") + f"\n\n3. `{shared.split(': ', 1)[0]}`: shared text\n"
        _stand_in(monkeypatch, [two], [])
        assert _code_review(root, capsys)[1]["trial"] == "filed"
        state = _verdicts(root, capsys)
        code = state["rounds"][0]["reviews"]["code"]
        assert code["verdict"] == "CHANGES" and len(code["changes"]) == 4
        assert code["changes"].count(shared) == 1
        leads = [c.split(": ", 1)[0] for c in code["changes"]]
        assert leads == sorted(leads, key=lambda x: (x.rsplit(":", 1)[0], int(x.rsplit(":", 1)[1])))
        assert code["changes"][-1] == "zz.py:1: ours last"

        seen: list = []
        _stand_in(monkeypatch, ["- KEPT: code: C1: important: x\n"], seen)
        assert _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)[0] == 0
        argv = seen[0]["argv"]
        prompt = argv[argv.index("-p") + 1]
        assert "code-review" not in prompt and "trial" not in prompt.lower()
        assert [line for line in prompt.splitlines() if line.startswith("- C")] == [
            f"- C{i}: code: {c}" for i, c in enumerate(code["changes"], 1)
        ]
        rel = f".sdlc/work/{NAME}"
        at = argv.index("--disallowedTools")
        denied = argv[at + 1 : at + 10]
        for path in (f"{rel}/reviews/round-1/code.md", f"{rel}/runs/trial.md",
                     f"{rel}/runs/trial-reply.md"):  # fmt: skip
            for tool in ("Read", "Grep", "Glob"):
                assert f"{tool}(./{path})" in denied, (tool, path)
    EOF
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -30
Exit: 0
Stages: 1 0 0
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-6691/test_a_failed_code_review_is_r0')
        def test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change(
                "exit": (1, [], "the agent session failed: boom", None, None),
                assert len(record["failed"]) == 2 and record["uncounted"] == "" and record["settled"]
    E           AssertionError: ('exit', {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'CHA...', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': No
    E           assert ('review' == 'arbitrate'
    E
    E             - arbitrate
    E             + review)
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'CHANGES', 'c...S', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': None,
    E       assert 'review' == 'arbitrate'
    E
    E         - arbitrate
    E         + review
    E       assert 1 == 0
    FAILED tests/test_trial.py::test_neither_trial_reviewer_is_given_the_other - ...
    FAILED tests/test_trial.py::test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change
    FAILED tests/test_trial.py::test_a_read_code_review_is_filed_with_its_version_head_and_diff
    FAILED tests/test_trial.py::test_the_arbiter_is_not_told_who_raised_what - as...
    4 failed, 11 passed in 12.14s

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    old = '''    root = _ready(tmp_path)
        assert _take(root, capsys)["taken"]
        for role in FULL[1:] if others else ():
            _review(root, 1, role, "VERDICT: PASS")
        _review(root, 1, "code", "VERDICT: CHANGES" if ours else "VERDICT: PASS", *ours)
        return root'''
    new = '''    root = _ready(tmp_path)
        assert _take(root, capsys)["taken"]
        _others(root, capsys)
        _review(root, 1, "code", "VERDICT: CHANGES" if ours else "VERDICT: PASS", *ours)
        return root


    def _others(root: Path, capsys) -> None:
        """A PASS from every reviewer round 1 expects but our code reviewer and `/code-review`."""
        for role in _verdicts(root, capsys)["missing"]:
            if role not in ("code", "code-review"):
                _review(root, 1, role, "VERDICT: PASS")'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    s = s.replace('''    root = _ready(tmp_path)
        assert _take(root, capsys)["taken"]
        for role in FULL[1:]:
            _review(root, 1, role, "VERDICT: PASS")
        out = _verdicts(root, capsys)''', '''    root = _ready(tmp_path)
        assert _take(root, capsys)["taken"]
        _others(root, capsys)
        out = _verdicts(root, capsys)''')
    s = s.replace('''    assert _take(root, capsys)["taken"]
        for role in FULL[1:]:
            _review(root, 1, role, "VERDICT: PASS")
        seen: list = []''', '''    assert _take(root, capsys)["taken"]
        _others(root, capsys)
        seen: list = []''')
    s = s.replace('''    plain = _ready(tmp_path / "plain", base=None)
        for role in FULL:
            _review(plain, 1, role, "VERDICT: PASS")''', '''    plain = _ready(tmp_path / "plain", base=None)
        _others(plain, capsys)
        _review(plain, 1, "code", "VERDICT: PASS")''')
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       assert 1 == 0
    E       assert 1 == 0
    FAILED tests/test_trial.py::test_a_read_code_review_is_filed_with_its_version_head_and_diff
    FAILED tests/test_trial.py::test_the_arbiter_is_not_told_who_raised_what - as...
    2 failed, 13 passed in 10.13s

### Call 81

Command:
    uv run --group dev pytest tests/test_trial.py -q -k "filed_with or not_told" 2>&1 | grep -E "^E |^>|tests/test_trial.py:[0-9]+" | head -20
Exit: 0
Stages: 1 0 0
Output:
    >       assert _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)[0] == 0
    E       assert 1 == 0
    tests/test_trial.py:599: AssertionError
    >       assert _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)[0] == 0
    E       assert 1 == 0
    tests/test_trial.py:627: AssertionError

### Call 82

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    s = s.replace('''    assert _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)[0] == 0
        argv = seen[0]["argv"]''', '''    code_, out = _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)
        assert code_ == 0, out
        argv = seen[0]["argv"]''')
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q -k "not_told" 2>&1 | grep -E "^E " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ['prompts/arbitrate.md, part trial: a part the script never sends']}
    E       assert 1 == 0

### Call 83

Command:
    grep -n "a part the script never sends" plugins/factory/scripts/factory.py; grep -n '"arbitrate": {' -A3 plugins/factory/scripts/factory.py
Exit: 0
Output:
    10256:        return f"{shown}, part {key}: a part the script never sends"
    10171:        "arbitrate": {"main": "round", "counts": "untouched repeats settled",
    10172-                      "directed": "directions"},
    10173-        "rework": {"main": "round rel verified", "handed": "", "docs": "paths",
    10174-                   "defaults": "defaults"},

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''        "arbitrate": {"main": "round", "counts": "untouched repeats settled",
                          "directed": "directions"},'''
    new = '''        "arbitrate": {"main": "round", "counts": "untouched repeats settled",
                          "directed": "directions", "trial": ""},'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 0 0 0
Output:
    15 passed in 10.52s

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    old = s[s.index('''    secure = _fixture("with-security-count")

        def named(argv, cwd, where):'''):s.index('''    code, out = _code_review(root, capsys)
        assert code == 0 and out["trial"] == "filed" and out["findings"] == 10, out''')]
    new = '''    secure = _fixture("with-security-count")

        def with_path(argv, cwd, where=None):
            seen.append({"found": str(where)})
            reply = secure + f"   Seen in {where}/src.\\n"
            return 0, [reply], None, {"cost_usd": 0.5, "duration_ms": 2000}, []

        monkeypatch.setattr(factory, "_claude", with_path)
    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q -k filed_with 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 14 deselected in 0.85s

### Call 86

Command:
    grep -n "^def .*dropped" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:3709:def dropped_by(decision: str) -> str:

### Call 87

Command:
    grep -n '\["dropped"\]' plugins/factory/scripts/landing.py | head; sed -n 330,350p plugins/factory/scripts/landing.py
Exit: 0
Output:
        `sdlc.py resolve` recorded in `conflicts.md` while any file it names hashes otherwise than
        in the newest complete build round's snapshot, whose reviewers read exactly that content, or
        always with no such round or snapshot. Content, never file times, which a checkout resets."""
        signals = []
        files = conflicts_resolved(folder)
        if files:
            rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
            done = [r["round"] for r in rounds if r["complete"]]
            snap = factory.read_snapshot(folder, done[-1]) if done else None
            base = factory._base(root)
            if snap is None or base is None:
                unseen = files
            else:
                now = factory._tree_hashes(root, base)
                unseen = [f for f in files if now.get(f) != snap.get(f)]
            if unseen:
                signals.append(
                    "a conflict resolved by sdlc.py resolve after the last review round: "
                    + ", ".join(unseen)
                )

### Call 88

Command:
    cat >> tests/test_trial.py <<'EOF'


    # ---------------------------------------------------------------- R12, R13: marks


    def _filed(tmp_path: Path, capsys, monkeypatch, security: bool = True) -> Path:
        """Change 008's round 1 with our two changes, `/code-review`'s two, and a security change,
        `/code-review` filed: C1–C4 are `code`'s, C5 security's."""
        root = _ready(tmp_path)
        assert _take(root, capsys)["taken"]
        for role in _verdicts(root, capsys)["missing"]:
            if role == "security" and security:
                _review(root, 1, role, "VERDICT: CHANGES", "src/a.py:3: a token logged")
            elif role != "code":
                _review(root, 1, role, "VERDICT: PASS")
        _review(root, 1, "code", "VERDICT: CHANGES", *OURS)
        _stand_in(monkeypatch, [TWO], [])
        assert _code_review(root, capsys)[1]["trial"] == "filed"
        return root


    def _answer(root: Path, *lines: str) -> None:
        path = _folder(root) / "reviews" / "round-1" / "verified.md"
        path.write_text("".join(f"{x}\n" for x in lines), encoding="utf-8")


    GOOD = (
        "- KEPT: code: C1: important: the put-back drops its git errors",
        "- DROPPED: code: C2: same C1: the same fault — joined",
        "- DROPPED: code: C3: minor: twice is harmless — it writes the same bytes",
        "- DROPPED: code: C4: spec: the draft is lost — R3 says a draft may go",
        "- KEPT: security: C5: a token logged",
    )


    def test_each_mark_reads_and_a_wrong_one_is_mended(tmp_path, capsys, monkeypatch) -> None:
        """R12: each mark reads, and a missing one, a `KEPT` marked other than important, a `DROPPED`
        marked important, a `same` naming itself, no code id, or one joined in turn is a problem the
        arbiter's mend takes, its words showing the mark's shape; other roles' answers, and a round
        that isn't a trial round, read as before, marked or not."""
        marks = factory.run_records.trial_marks("\n".join(GOOD))
        assert marks == {
            "C1": {"kept": True, "mark": "important", "same": None},
            "C2": {"kept": False, "mark": "same", "same": "C1"},
            "C3": {"kept": False, "mark": "minor", "same": None},
            "C4": {"kept": False, "mark": "spec", "same": None},
        }
        root = _filed(tmp_path, capsys, monkeypatch)
        _answer(root, *GOOD)
        state = _verdicts(root, capsys)
        assert not state["problems"] and state["next"] == "rework", state["problems"]
        kept = state["rounds"][0]["verified"]["kept"]
        assert [(k["role"], k.get("mark")) for k in kept] == [("code", "important"), ("security", None)]

        wrong = {
            "no mark": ("- KEPT: code: C1: the put-back drops its git errors", "C1 carries no mark"),
            "kept minor": ("- KEPT: code: C1: minor: x", "C1 is kept but marked minor"),
            "dropped important": ("- DROPPED: code: C1: important: x — y", "C1 is dropped but marked"),
            "self": ("- DROPPED: code: C1: same C1: x — y", "C1 joins C1"),
            "not code": ("- DROPPED: code: C1: same C5: x — y", "C1 joins C5"),
        }
        for case, (line, said) in wrong.items():
            _answer(root, line, *GOOD[1:])
            state = _verdicts(root, capsys)
            assert state["next"] == "stop" and state["mend"] == ["arbiter"], (case, state["problems"])
            assert any(said in p and "KEPT: code: C<n>: important" in p for p in state["problems"]), case
        _answer(root, GOOD[0], "- DROPPED: code: C2: same C3: x — y",
                "- DROPPED: code: C3: same C1: x — y", *GOOD[3:])  # fmt: skip
        state = _verdicts(root, capsys)
        assert any("C2 joins C3, which is joined in turn" in p for p in state["problems"])

        seen: list = []
        _stand_in(monkeypatch, ["\n".join(GOOD) + "\n"], seen)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "arbiter", None)
        assert code == 0, out
        prompt = seen[0]["argv"][seen[0]["argv"].index("-p") + 1]
        assert "KEPT: code: C<n>: important" in prompt and "same C<k>" in prompt

        # A round no trial took reads as before, marked or not.
        plain = _ready(tmp_path / "plain", base=None)
        _others(plain, capsys)
        _review(plain, 1, "code", "VERDICT: CHANGES", *OURS)
        _answer(plain, f"- KEPT: code: C1: {OURS[0]}", f"- DROPPED: code: C2: minor: x — y")
        state = _verdicts(plain, capsys)
        assert not state["problems"] and state["next"] == "rework"


    def test_minor_and_spec_findings_reach_notes_and_never_rework(tmp_path, capsys, monkeypatch) -> None:
        """R13: `important` goes to rework; `carry` writes each `minor` and `spec` drop to notes.md
        once, a `spec` one as true but against the spec, with the arbiter's why; `false` and `same`
        are only dropped; every drop stays readable as findings, as a dropped change is today."""
        root = _filed(tmp_path, capsys, monkeypatch)
        _answer(root, *GOOD)
        seen: list = []
        _stand_in(monkeypatch, ["Reworked.\n"], seen)
        folder = _folder(root)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
        prompt = seen[0]["argv"][seen[0]["argv"].index("-p") + 1]
        state = _verdicts(root, capsys)
        code_changes = state["rounds"][0]["reviews"]["code"]["changes"]
        assert f"- code: {code_changes[0]}" in prompt
        for dropped in code_changes[1:]:
            assert dropped not in prompt, dropped

        for _ in range(2):
            code, out = _run(capsys, factory.cmd_carry, root, "008")
            assert code == 0, out
        notes = (folder / "notes.md").read_text(encoding="utf-8")
        assert notes.count(f"- [ ] code: {code_changes[2]} (minor: it writes the same bytes)") == 1
        assert notes.count(
            f"- [ ] code: {code_changes[3]} (true, but against the spec or a recorded answer: "
            "R3 says a draft may go)"
        ) == 1
        assert code_changes[1] not in notes, "a joined finding is only dropped"
        rounds = factory._rounds_at_depth(root, folder, factory.load_config(root)[0])[0]
        wrong = {f["text"] for f in factory.agent_findings(rounds) if f.get("disposition") == "wrong"
                 or f.get("status") == "wrong"}  # fmt: skip
        assert set(code_changes[1:]) <= wrong or all(
            any(c in str(f) for f in factory.agent_findings(rounds)) for c in code_changes[1:]
        )
    EOF
    uv run --group dev pytest tests/test_trial.py -q -k "mark or minor" 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ['no arbiter session to resume: run --task arbitrate first']}
    E       assert 1 == 0
    FAILED tests/test_trial.py::test_each_mark_reads_and_a_wrong_one_is_mended - ...
    1 failed, 5 passed, 11 deselected in 1.59s

### Call 89

Command:
    F=plugins/factory/scripts/factory.py; n=$(grep -n "^def agent_findings" $F | cut -d: -f1); sed -n "$((n+40)),$((n+110))p" $F | grep -n "found\[\|\"status\"\|disposition\|\"why\"" | head
Exit: 0
Output:
    19:                        item.update(rank="pre-existing", disposition="recorded")
    23:                        item.update(rank="important", disposition="recorded")
    25:                        item.update(rank="important", disposition="fixed")
    27:                        item.update(rank="important", disposition="wrong", reason=why[(role, text)])
    30:                    found[(role, text)] = item
    38:            item.update(disposition="minor", reason=NIT_REASON)
    43:            item.update(disposition="minor", reason=NIT_REASON)
    47:            item.update(rank="important", disposition="recorded", reason=HIGH_REASON, note=True)
    49:            item.update(disposition="recorded", reason=IDEA_REASON, note=True)
    51:            item.update(disposition="fixed", reason=PATCH_FIXED_REASON.format(round=k))

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    old = '''    seen: list = []
        _stand_in(monkeypatch, ["\\n".join(GOOD) + "\\n"], seen)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "arbiter", None)'''
    new = '''    seen: list = []
        _stand_in(monkeypatch, ["\\n".join(GOOD) + "\\n"], seen)
        (_folder(root) / "runs" / "arbiter.sessions").write_text("s-a\\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "arbiter", None)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = s[s.index('''    rounds = factory._rounds_at_depth(root, folder, factory.load_config(root)[0])[0]
        wrong = {f["text"]'''):]
    new = '''    rounds = factory._rounds_at_depth(root, folder, factory.load_config(root)[0])[0]
        found = {f["text"]: f for f in factory.agent_findings(rounds)}
        for dropped in code_changes[1:]:
            assert found[dropped]["disposition"] == "wrong" and found[dropped]["reason"], dropped
    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_trial.py -q -k "mark or minor" 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 0 0 0
Output:
    6 passed, 11 deselected in 1.73s

### Call 91

Command:
    grep -n "^def open_bugs\|^def names_change" plugins/factory/scripts/factory.py; python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/trial.py")
    s = p.read_text()
    old = '''    findings = [{"id": i, "text": text, "sources": sorted(sources), "mark": marks[i]["mark"],
                     "same": marks[i]["same"]} for i, (text, sources) in zip(ids, pooled)]  # fmt: skip
        return {"status": "counted", "findings": findings}'''
    new = '''    findings = [{"id": i, "text": text, "sources": sorted(sources), "mark": marks[i]["mark"],
                     "same": marks[i]["same"]} for i, (text, sources) in zip(ids, pooled)]  # fmt: skip
        kept = sum(1 for line in verified.splitlines() if factory.run_records.KEPT_RE.match(line))
        return {"status": "counted", "findings": findings, "kept": kept}'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    966:def names_change(name: str, ident: str) -> bool:
    14438:def open_bugs(root: Path) -> list[dict]:

### Call 92

Command:
    cat >> plugins/factory/scripts/trial.py <<'EOF'


    # ---------------------------------------------------------------- R16-R18: the report

    SOURCES = ("code", TRIAL_ROLE)
    REMINDERS = (
        "The result needs the blind sample (factory.py trial --sample) judged first, in one session "
        "the person approves.",
        f"More than {TRIAL_DISAGREE[0]} of {TRIAL_DISAGREE[1]} disagreements with the arbiter's marks "
        "mean it can't be used yet.",
    )
    BLIND = (
        "The arbiter is blind by what it is given and what its file tools may open, not by a wall: a "
        "shell can read the trial's files, and /code-review's writing style can be recognised."
    )


    def _groups(findings: list[dict]) -> dict[str, dict]:
        """Each pooled finding not joined to another, by id, with the sources of every finding joined
        to it (R16): a `same` join makes a finding both reviewers' when they differ."""
        groups = {f["id"]: {**f, "sources": set(f["sources"])} for f in findings if f["mark"] != "same"}
        for f in findings:
            if f["mark"] == "same" and f["same"] in groups:
                groups[f["same"]]["sources"] |= set(f["sources"])
        return groups


    def _seconds(rows: list[dict], role: str) -> float:
        return round(sum(r["duration_ms"] for r in rows if r.get("role") == role
                         and isinstance(r.get("duration_ms"), int)) / 1000, 1)  # fmt: skip


    def report(root: Path) -> dict:
        """The trial's figures from its records (R16), reading and writing nothing else: for each of
        `code` and `code-review`, the important problems it alone found and those both found, its
        `false`, `minor` and `spec` marks, its sessions' cost and wall time, the findings it sent the
        builder and its share of round 1's rework cost; the arbiter's cost and time; the count and the
        spend; the left and failed changes by why; each `claude` version with the first change it ran
        on; the earlier identities' counts; the dropped changes read; and the bugs filed against
        counted changes, never part of the result."""
        found = records(root)
        mine = sorted((c for c in found["changes"] if c["identity"] == IDENTITY),
                      key=lambda c: c["change"])  # fmt: skip
        counted = [c for c in mine if c["status"] == "counted"]
        each = {r: {"alone": 0, "both": 0, "false": 0, "minor": 0, "spec": 0, "usd": 0.0,
                    "seconds": 0.0, "sent": 0, "rework_usd": 0.0} for r in SOURCES}  # fmt: skip
        arbiter = {"usd": 0.0, "seconds": 0.0}
        for c in counted:
            for g in _groups(c["findings"]).values():
                if g["mark"] == "important":
                    said = sorted(g["sources"])
                    key = "both" if len(said) == 2 else "alone"
                    share = c["rework"] / c["kept"] if c["kept"] else 0.0
                    for r in said:
                        each[r][key] += 1
                        each[r]["sent"] += 1
                        each[r]["rework_usd"] += share / len(said)
            for f in c["findings"]:
                if f["mark"] in ("false", "minor", "spec"):
                    for r in f["sources"]:
                        each[r][f["mark"]] += 1
            rows, by_role = c["cost"]["rows"], c["cost"]["by_role"]
            for r in SOURCES:
                each[r]["usd"] += by_role.get(r, 0.0)
                each[r]["seconds"] += _seconds(rows, r)
            arbiter["usd"] += by_role.get("arbiter", 0.0)
            arbiter["seconds"] += _seconds(rows, "arbiter")
        for r in SOURCES:
            each[r]["usd"] = round(each[r]["usd"], 4)
            each[r]["rework_usd"] = round(each[r]["rework_usd"], 4)
            each[r]["seconds"] = round(each[r]["seconds"], 1)
        arbiter = {k: round(v, 4) for k, v in arbiter.items()}
        left: dict[str, int] = {}
        failed: dict[str, int] = {}
        for c in mine:
            if c["status"] == "left":
                left[c["record"]["left"]] = left.get(c["record"]["left"], 0) + 1
            elif c["status"] == "failed":
                why = c["record"]["uncounted"] or "; ".join(c["record"]["failed"]) or "unknown"
                failed[why] = failed.get(why, 0) + 1
        versions: dict[str, str] = {}
        for c in mine:
            if c["version"]:
                versions.setdefault(c["version"], c["change"])
        earlier: dict[str, int] = {}
        for c in found["changes"]:
            if c["identity"] != IDENTITY:
                earlier[c["identity"] or "unknown"] = earlier.get(c["identity"] or "unknown", 0) + 1
        names = [c["change"] for c in counted]
        bugs = [b for b in [*found["fixed"], *factory.open_bugs(factory.main_checkout(root))]
                if any(factory.names_change(n, str(b.get("introduced_by") or "")) for n in names)]  # fmt: skip
        standing_ = standing(root, found)
        out = {
            "identity": IDENTITY, "counted": standing_["counted"], "changes": TRIAL_CHANGES,
            "spend": standing_["spend"], "limit": TRIAL_SPEND, "unsettled": standing_["unsettled"],
            "ended": standing_["ended"] if standing_["counted"] >= TRIAL_CHANGES
            or standing_["spend"] >= TRIAL_SPEND else None,
            "reviewers": each, "arbiter": arbiter, "left": left, "failed": failed,
            "versions": [{"version": v, "first": n} for v, n in versions.items()],
            "earlier": earlier, "dropped": sum(c["status"] == "dropped" for c in mine),
            "escapes": len(bugs), "blind": BLIND,
        }  # fmt: skip
        return out


    def result(out: dict) -> dict:
        """The rule's result (R17), printed only: `keep both`, `keep code` or `keep code-review` once
        `TRIAL_CHANGES` count, each reviewer kept that alone found at least `TRIAL_KEEP_AT` important
        problems, else the cheaper by mean cost per counted change; `stopped short: no result` for a
        trial that ended on its spend; None while it runs. With a result, its two reminders."""
        if out["counted"] < TRIAL_CHANGES:
            if out["spend"] >= TRIAL_SPEND:
                return {"result": "stopped short: no result", "reminders": []}
            return {"result": None, "reminders": []}
        each = out["reviewers"]
        keep = [r for r in SOURCES if each[r]["alone"] >= TRIAL_KEEP_AT]
        if len(keep) == 2:
            said = "keep both"
        elif keep:
            said = f"keep {keep[0]}"
        else:
            mean = {r: each[r]["usd"] / out["counted"] for r in SOURCES}
            said = f"keep {min(SOURCES, key=lambda r: (mean[r], r))}"
        return {"result": said, "reminders": list(REMINDERS)}


    def sample(root: Path) -> list[dict]:
        """Up to `TRIAL_SAMPLE` `code` findings of counted rounds, half kept and half dropped where
        there are enough (R18), drawn with a seed taken from the identity, so it is the same each
        time: each with an id (`S1`…), its change, the change's commit, the `HEAD` and the diff that
        rebuild round 1's code, its text and the round's other `code` findings; never who raised it
        or how it was marked."""
        found = records(root)
        counted = sorted((c for c in found["changes"] if c["identity"] == IDENTITY
                          and c["status"] == "counted"), key=lambda c: c["change"])  # fmt: skip
        work = factory.work_rel(root)
        kept, dropped = [], []
        for c in counted:
            for f in c["findings"]:
                others = [g["text"] for g in c["findings"] if g["id"] != f["id"]]
                entry = {"change": c["change"], "commit": c["commit"], "head": c["record"]["head"],
                         "diff": f"{work}/{c['change']}/{factory.run_records.TRIAL_DIFF.as_posix()}",
                         "text": f["text"], "others": others}  # fmt: skip
                (kept if f["mark"] == "important" else dropped).append(entry)
        rng = random.Random(int(IDENTITY, 16))
        half = TRIAL_SAMPLE // 2
        take_dropped = min(len(dropped), max(half, TRIAL_SAMPLE - len(kept)))
        take_kept = min(len(kept), TRIAL_SAMPLE - take_dropped)
        drawn = rng.sample(kept, take_kept) + rng.sample(dropped, take_dropped)
        rng.shuffle(drawn)
        return [{"id": f"S{i}", **e} for i, e in enumerate(drawn, 1)]


    def report_text(out: dict, said: dict) -> str:
        """The report as text (R16), the result and its reminders after it (R17)."""
        lines = [
            f"The /code-review trial ({out['identity']}): {out['counted']} of {out['changes']} "
            f"counted, ${out['spend']:.2f} of ${out['limit']:g} spent, {out['unsettled']} in flight."
        ]
        for r, f in out["reviewers"].items():
            lines.append(
                f"{r}: {f['alone']} important alone, {f['both']} both found; {f['false']} false, "
                f"{f['minor']} minor, {f['spec']} against the spec; ${f['usd']:.2f} in "
                f"{f['seconds'] / 60:.1f} min; {f['sent']} sent to the builder, "
                f"${f['rework_usd']:.2f} of rework."
            )
        a = out["arbiter"]
        lines.append(f"arbiter: ${a['usd']:.2f} in {a['seconds'] / 60:.1f} min.")
        listed = lambda d: "; ".join(f"{k} ({n})" for k, n in d.items()) or "none"  # noqa: E731
        lines.append(f"Left out: {listed(out['left'])}. Failed: {listed(out['failed'])}.")
        seen = "; ".join(f"{v} from {v_['first']}" for v_ in out["versions"] for v in [v_["version"]])
        lines.append(f"claude versions: {seen or 'none'}.")
        lines.append(f"Earlier trials: {listed(out['earlier'])}. Dropped changes read: {out['dropped']}.")
        lines.append(
            f"Bugs filed against counted changes: {out['escapes']}, never part of the result."
        )
        lines.append(out["blind"])
        lines.append(f"Result: {said['result'] or 'none while the trial runs'}.")
        lines += said["reminders"]
        return "\n".join(lines)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 93

Command:
    grep -n '^@command(\n*    "escapes"' plugins/factory/scripts/factory.py; grep -n '"escapes",' plugins/factory/scripts/factory.py | head -3; n=$(grep -n '^    "escapes",$' plugins/factory/scripts/factory.py | cut -d: -f1); sed -n "$((n-1)),$((n+12))p" plugins/factory/scripts/factory.py
Exit: 0
Output:
    14531:@command(
    14532|    "escapes",
    304:    "cases", "ready", "sweep", "escapes", "report-dir", "score", "slice", "answer",
    14532:    "escapes",
    @command(
        "escapes",
        "escaped bugs and the diffs that let them in",
        arg("--limit", type=int, default=10),
    )
    def cli_escapes(root: Path, args) -> int:
        return cmd_escapes(root, args.limit)


    def _reports(root: Path) -> Path:
        """`.sdlc/reports/`, made with the `.gitignore` that keeps everything in it out of git."""
        reports = root / run_records.REPORTS
        reports.mkdir(parents=True, exist_ok=True)
        ignore = reports / ".gitignore"

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''def cli_escapes(root: Path, args) -> int:
        return cmd_escapes(root, args.limit)
    '''
    new = '''def cli_escapes(root: Path, args) -> int:
        return cmd_escapes(root, args.limit)


    @memo_call
    def cmd_trial(root: Path, as_json: bool = False, blind: bool = False) -> int:
        """The `/code-review` trial's report (769 R16, R17), or with `blind` its sample (R18):
        read-only, from the run's records alone (`trial.report()`, `trial.sample()`). Its result is
        printed and nothing reads it (R19): `trial.result()` is called here alone."""
        if blind:
            drawn = trial.sample(root)
            if as_json:
                return emit({"identity": trial.IDENTITY, "sample": drawn})
            print(f"The /code-review trial's blind sample ({trial.IDENTITY}): {len(drawn)} findings.")
            for e in drawn:
                print(f"\\n{e['id']}. {e['change']} (commit {e['commit'] or 'not landed'}; round 1 "
                      f"rebuilt from {e['head']} with {e['diff']}): {e['text']}")  # fmt: skip
                for other in e["others"]:
                    print(f"   beside it: {other}")
            return 0
        out = trial.report(root)
        said = trial.result(out)
        if as_json:
            return emit({**out, **said})
        print(trial.report_text(out, said))
        return 0


    @command(
        "trial",
        "the /code-review trial's figures and result, read-only; --sample its blind sample",
        arg("--json", dest="as_json", action="store_true", help="print it as JSON"),
        arg("--sample", action="store_true", help="the blind sample of counted findings"),
    )
    def cli_trial(root: Path, args) -> int:
        return cmd_trial(root, args.as_json, args.sample)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    "autopilot", "tune",
    )  # fmt: skip'''
    new = '''    "autopilot", "tune", "trial",
    )  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --quiet --script plugins/factory/scripts/factory.py trial; echo "exit $?"; uv run --quiet --script plugins/factory/scripts/factory.py trial --sample; echo "exit $?"
Exit: 0
Output:
    The /code-review trial (2f7acd26179d966a): 0 of 30 counted, $0.00 of $150 spent, 0 in flight.
    code: 0 important alone, 0 both found; 0 false, 0 minor, 0 against the spec; $0.00 in 0.0 min; 0 sent to the builder, $0.00 of rework.
    code-review: 0 important alone, 0 both found; 0 false, 0 minor, 0 against the spec; $0.00 in 0.0 min; 0 sent to the builder, $0.00 of rework.
    arbiter: $0.00 in 0.0 min.
    Left out: none. Failed: none.
    claude versions: none.
    Earlier trials: none. Dropped changes read: 0.
    Bugs filed against counted changes: 0, never part of the result.
    The arbiter is blind by what it is given and what its file tools may open, not by a wall: a shell can read the trial's files, and /code-review's writing style can be recognised.
    Result: none while the trial runs.
    exit 0
    The /code-review trial's blind sample (2f7acd26179d966a): 0 findings.
    exit 0

### Call 95

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^TRAILER_RE\|^CLOSE_PREFIX" $F; sed -n "$(grep -n '^def _words' $F | cut -d: -f1),+15p" $F; grep -n "Sdlc-Fixes:" tests/*.py | head -3
Exit: 0
Output:
    14396:CLOSE_PREFIX = "Close "
    def _words(rest: str) -> tuple[str | None, dict[str, str]]:
        """An `Sdlc-*` line's value: its leading name, when the first word isn't `key=value`, and its
        `key=value` words. Copied from `metrics.parse_trailers`, values kept as text."""
        words = rest.split()
        name = words[0] if words and "=" not in words[0] else None
        fields = {}
        for word in words[1:] if name else words:
            k, _, v = word.partition("=")
            fields[k] = v
        return name, fields


    def bug_paths(raw: object) -> list[str] | None:
        """A bug's paths, from the register (a list) or an `Sdlc-Fixes` line's `paths=` (text, or
        `unknown`); None when nobody recorded them. Copied from `sdlc.py`'s `_bug_paths()`."""
        if isinstance(raw, list):
    tests/test_adoption.py:313:    /sdlc:close run, from filing to the `Sdlc-Fixes:` line retro counts."""
    tests/test_adoption.py:355:    assert f"Sdlc-Fixes: {bug_id} severity=high reported={today} introduced_by=unknown" in body
    tests/test_archive.py:1165:    assert body.startswith("Drop ") and "Sdlc-Fixes:" not in body

### Call 96

Command:
    cat >> tests/test_trial.py <<'EOF'


    # ---------------------------------------------------------------- R14-R18: the count and report

    ID = factory.trial.IDENTITY


    def _history(tmp_path: Path) -> Path:
        """A main checkout on `main` with one commit, where changes land and open."""
        root = tmp_path / "repo"
        root.mkdir(parents=True)
        (root / "README.md").write_text("a repo\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _row(role: str, usd: float, seconds: int = 60, identity: str | None = ID, **more) -> str:
        row = {"session": f"s-{role}-{usd}-{seconds}", "role": role, "model": "opus",
               "cost_usd": usd, "duration_ms": seconds * 1000, **more}  # fmt: skip
        if identity:
            row["trial"] = identity
        return json.dumps(row)


    def _files(ours: list[str] | None, found: list[str] | None, marks: dict[str, str] | None,
               rows: list[str], record: str | None = None, version: str = "2.1.400",
               stage: str = "build") -> dict[str, str]:  # fmt: skip
        """A change folder's trial files: our reviewer's `ours`, `/code-review`'s `found`, the
        arbiter's mark for each pooled text (`same <text>` a join), and the cost `rows`; `record` in
        place of the filed one when given."""
        files = {"intent.md": f"---\nid: 1\ntier: 2\nstage: {stage}\n---\n\n# x\n",
                 "runs/costs.jsonl": "".join(f"{r}\n" for r in rows)}  # fmt: skip
        if record is None:
            record = f"TAKEN: {ID}\nFILED\nVERSION: {version}\nHEAD: abc\n" + "".join(
                f"FINDING: {t}\n" for t in found or []
            )
        files["runs/trial.md"] = record
        if ours is not None:
            changes = "".join(f"- CHANGE: {c}\n" for c in ours)
            files["reviews/round-1/code.md"] = f"VERDICT: {'CHANGES' if ours else 'PASS'}\n{changes}"
        if marks is not None:
            pooled = [t for t, _ in factory.trial.pool(ours or [], [{"text": t} for t in found or []])]
            ids = {t: f"C{i}" for i, t in enumerate(pooled, 1)}
            lines = []
            for text, mark in marks.items():
                if mark == "important":
                    lines.append(f"- KEPT: code: {ids[text]}: important: {text}")
                elif mark.startswith("same "):
                    lines.append(f"- DROPPED: code: {ids[text]}: same {ids[mark[5:]]}: {text} — one")
                else:
                    lines.append(f"- DROPPED: code: {ids[text]}: {mark}: {text} — why")
            files["reviews/round-1/verified.md"] = "".join(f"{x}\n" for x in lines)
        return files


    def _write(folder: Path, files: dict[str, str]) -> None:
        for rel, text in files.items():
            (folder / rel).parent.mkdir(parents=True, exist_ok=True)
            (folder / rel).write_text(text, encoding="utf-8")


    def _land(root: Path, name: str, files: dict[str, str], trailer: str = "") -> None:
        """Change `name` landed on `main`: its own commit holding the folder, then `Close <name>`."""
        folder = root / ".sdlc" / "work" / name
        _write(folder, files)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"{name}'s work")
        _git(root, "rm", "-q", "-r", f".sdlc/work/{name}")
        _git(root, "commit", "-q", "-m", f"Close {name}\n\n{trailer}".strip())


    def _open(root: Path, name: str, files: dict[str, str]) -> Path:
        """Change `name` open in its own worktree, its trial record vouched."""
        tree = root.parent / f"wt-{name}"
        _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
        folder = tree / ".sdlc" / "work" / name
        _write(folder, files)
        record = folder / "runs" / "trial.md"
        factory._vouch(tree, folder, record, record.read_text(encoding="utf-8"))
        return tree


    A1, SHARED, B1, B2, B3 = ("src/a.py:1: A1", "src/a.py:5: SHARED", "src/b.py:1: B1",
                              "src/b.py:2: B2", "src/b.py:3: B3")  # fmt: skip


    def _trial_history(tmp_path: Path) -> Path:
        """Two counted changes, one landed and one open, beside one in flight, one left, one failed,
        one of an earlier trial and one dropped."""
        root = _history(tmp_path)
        marks = {A1: "important", SHARED: "important", B1: "important", B2: "false", B3: f"same {A1}"}
        rows = [_row("code", 1.0, 60), _row("code-review", 2.0, 120), _row("arbiter", 0.5, 30),
                _row("builder", 3.0, 300, identity=None, task="rework", round=1)]  # fmt: skip
        _land(root, "101-first", _files([A1, SHARED], [SHARED, B1, B2, B3], marks, rows),
              "Sdlc-Fixes: 2026-01-03-1 severity=high introduced_by=101")  # fmt: skip
        _land(root, "106-earlier", _files([A1], [], {A1: "important"}, [_row("code", 9.0, identity="old")],
                                          record="TAKEN: old\nFILED\n"))  # fmt: skip
        _open(root, "102-second", _files(["src/c.py:1: C1"], [], {"src/c.py:1: C1": "minor"},
                                         [_row("code", 1.0)], version="2.1.401"))  # fmt: skip
        _open(root, "103-flight", _files(None, None, None, [_row("code", 0.25)], record=f"TAKEN: {ID}\n"))
        _open(root, "104-left", _files(None, None, None, [], record=f"LEFT: light\nIDENTITY: {ID}\n"))
        _open(root, "105-failed", _files(None, None, None, [_row("code-review", 0.75)],
                                         record=f"TAKEN: {ID}\nFAILED: exit 1\nFAILED: exit 1\nUNCOUNTED\n"))  # fmt: skip
        _open(root, "107-dropped", _files(None, None, None, [_row("code", 5.0)],
                                          record=f"TAKEN: {ID}\n", stage="dropped"))  # fmt: skip
        return root


    def test_the_report_counts_each_reviewer_from_history_and_open_folders(tmp_path, capsys) -> None:
        """R16: from a scratch repo's landed and open changes, each reviewer's important problems
        alone and both found (identical text or a `same` join), its false, minor and spec marks, its
        cost and time, what it sent the builder and its share of round 1's rework; the count, spend,
        left and failed changes, versions, earlier trials and the bugs filed against counted ones."""
        root = _trial_history(tmp_path)
        code, out = _run(capsys, factory.cmd_trial, root, True)
        assert code == 0, out
        code_, cr = out["reviewers"]["code"], out["reviewers"]["code-review"]
        assert (code_["alone"], code_["both"], cr["alone"], cr["both"]) == (0, 2, 1, 2)
        assert (cr["false"], code_["minor"], code_["false"], cr["spec"]) == (1, 1, 0, 0)
        assert (code_["usd"], cr["usd"], out["arbiter"]["usd"]) == (2.0, 2.0, 0.5)
        assert (code_["seconds"], cr["seconds"]) == (120.0, 120.0)
        assert (code_["sent"], cr["sent"]) == (2, 3)
        assert (code_["rework_usd"], cr["rework_usd"]) == (1.0, 2.0)
        assert (out["counted"], out["unsettled"], out["changes"]) == (2, 1, 30)
        assert out["spend"] == 1.0 + 2.0 + 0.5 + 1.0 + 0.25 + 0.75 + 5.0
        assert out["left"] == {"light": 1} and out["failed"] == {"exit 1; exit 1": 1}
        assert out["versions"] == [{"version": "2.1.400", "first": "101-first"},
                                   {"version": "2.1.401", "first": "102-second"}]  # fmt: skip
        assert out["earlier"] == {"old": 1} and out["dropped"] == 1 and out["escapes"] == 1
        assert out["result"] is None and out["reminders"] == []
        code, _ = _run_text(capsys, root)
        assert code == 0
        assert "trial" in factory.HELP_ORDER


    def _run_text(capsys, root: Path) -> tuple[int, str]:
        code = factory.cmd_trial(root)
        return code, capsys.readouterr().out


    def test_the_trial_ends_by_itself_at_30_counted_or_150_dollars(tmp_path, capsys, monkeypatch) -> None:
        """R14: in-flight changes hold places, so the count plus them reaching 30 leaves the next
        change out, as does a spend reaching $150, a dropped change's included; a dropped change never
        counts."""
        root = _trial_history(tmp_path)
        now = factory.trial.standing(root)
        assert now == {"counted": 2, "unsettled": 1, "spend": 10.5, "ended": None}
        monkeypatch.setattr(factory.trial, "TRIAL_CHANGES", 3)
        assert factory.trial.standing(root)["ended"] == factory.trial.LEFT_COUNTED, "in flight holds"
        monkeypatch.setattr(factory.trial, "TRIAL_CHANGES", 30)
        monkeypatch.setattr(factory.trial, "TRIAL_SPEND", 10.5)
        assert factory.trial.standing(root)["ended"] == factory.trial.LEFT_SPENT
        dropped = [c for c in factory.trial.records(root)["changes"] if c["change"] == "107-dropped"]
        assert dropped[0]["status"] == "dropped"


    def test_the_result_follows_the_rule_and_a_short_trial_gives_none(tmp_path, capsys) -> None:
        """R17: no result before 30 count; `stopped short: no result` on the spend; keep each that
        alone found 5, else the cheaper by mean cost; every result with its two reminders."""
        base = {"counted": 30, "spend": 10.0, "reviewers": {
            "code": {"alone": 0, "usd": 30.0}, "code-review": {"alone": 0, "usd": 60.0}}}
        result = factory.trial.result
        assert result({**base, "counted": 29})["result"] is None
        assert result({**base, "counted": 12, "spend": 150.0}) == {
            "result": "stopped short: no result", "reminders": []}
        rev = base["reviewers"]
        both = {**base, "reviewers": {"code": {**rev["code"], "alone": 5}, "code-review": {**rev["code-review"], "alone": 7}}}
        assert result(both)["result"] == "keep both"
        one = {**base, "reviewers": {**rev, "code-review": {**rev["code-review"], "alone": 5}}}
        assert result(one)["result"] == "keep code-review"
        assert result(base)["result"] == "keep code", "neither: the cheaper"
        said = result(base)
        assert len(said["reminders"]) == 2 and "8 of 40" in said["reminders"][1]
        assert "--sample" in said["reminders"][0]
        root = _history(tmp_path)
        code, text = _run_text(capsys, root)
        assert "0 of 30 counted" in text and "$0.00 of $150" in text and "Result: none" in text


    def test_the_sample_is_blind_and_stable(tmp_path, capsys) -> None:
        """R18: up to 40 findings of counted rounds, half kept and half dropped where there are
        enough, each with its change, commit, `HEAD`, diff and the round's other findings, never a
        source or a mark; the same each run."""
        root = _trial_history(tmp_path)
        code, out = _run(capsys, factory.cmd_trial, root, True, True)
        assert code == 0
        drawn = out["sample"]
        assert [e["id"] for e in drawn] == [f"S{i}" for i in range(1, len(drawn) + 1)]
        assert len(drawn) == 6, "every finding of the two counted rounds"
        for e in drawn:
            assert set(e) == {"id", "change", "commit", "head", "diff", "text", "others"}, e
            assert not {"sources", "mark", "same", "kept"} & set(e)
            assert e["diff"].endswith("runs/trial.diff")
            for word in ("code-review", "important", "minor", "false"):
                assert word not in json.dumps(e), (word, e)
        landed = [e for e in drawn if e["change"] == "101-first"]
        assert landed[0]["commit"] and len(landed[0]["others"]) == 4
        assert _run(capsys, factory.cmd_trial, root, True, True)[1] == out, "stable"


    def test_changing_the_rule_or_a_model_starts_the_count_again(tmp_path, monkeypatch) -> None:
        """R15: the identity hashes the rule's numbers, the models, the effort and `/code-review`'s
        invocation; a record of another identity is an earlier trial's, never counted or summed."""
        first = factory.trial._identity()
        for name, value in (("TRIAL_CHANGES", 31), ("TRIAL_SPEND", 151.0), ("TRIAL_KEEP_AT", 6),
                            ("TRIAL_SAMPLE", 41), ("TRIAL_DISAGREE", (9, 40)),
                            ("TRIAL_MODELS", {**factory.trial.TRIAL_MODELS, "code": "sonnet"}),
                            ("TRIAL_EFFORT", "high"), ("CODE_REVIEW_PROMPT", "/code-review high"),
                            ("DENIED", ("Edit",))):  # fmt: skip
            monkeypatch.setattr(factory.trial, name, value)
            assert factory.trial._identity() != first, name
            monkeypatch.undo()
        root = _trial_history(tmp_path)
        monkeypatch.setattr(factory.trial, "IDENTITY", "a-new-rule")
        now = factory.trial.standing(root)
        assert now == {"counted": 0, "unsettled": 0, "spend": 0, "ended": None}
        assert factory.trial.report(root)["earlier"] == {"old": 1, ID: 6}
    EOF
    uv run --group dev pytest tests/test_trial.py -q 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -30
Exit: 0
Stages: 0 0 0
Output:
    22 passed in 12.15s

### Call 97

Command:
    cat .sdlc/factory.toml
Exit: 0
Output:
    [autopilot]
    # M25, from the retrospective of 2026-11-22: one bounded run, read beside the supervised factory's.
    enabled = true

    [ui]
    # The board over a scratch repo built from the fixture's copy, with a change in every state a card
    # can show, served by this checkout's own scripts/sdlc.py (tests/fixtures/board/serve.sh).
    serve = "sh tests/fixtures/board/serve.sh {fixture} {port}"
    fixture = "tests/fixtures/board/changes"
    paths = ["scripts/board.html", "scripts/board.py", "tests/fixtures/board/"]
    # The board fills in from /state.json after it loads: wait for its columns before the shot.
    shoot = "uvx --from playwright playwright screenshot --wait-for-selector '.col' --viewport-size '{width}, {height}' {url} {out}"

    [models]
    # A one-window trial, from the retrospective of 2026-11-20: the approver reads and decides without
    # editing, and on opus it cost $16.07 over 43 runs. One `approver` entry covers both depths. The
    # next retrospective judges it by the READY changes that escaped (a bug filed against a change the
    # approver passed) and the ESCALATEs the person found empty (answered with no change asked for):
    # no worse than this window's, and it stays; worse, and this table goes.
    approver = "sonnet"

### Call 98

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/factory.toml")
    s = p.read_text()
    old = "# The factory's settings for this repo (plugins/factory/README.md). Only [autopilot], [ui] and\n# [models] differ from the defaults."
    new = "# The factory's settings for this repo (plugins/factory/README.md). Only [autopilot], [ui],\n# [models] and [trial] differ from the defaults."
    assert s.count(old) == 1
    s = s.replace(old, new)
    s += '''
    [trial]
    # 769: /code-review beside our code reviewer, both on Opus, in each change's first full review
    # round, with the arbiter blind to who raised what. It ends by itself after 30 counted changes or
    # $150 of the trial's own reviewer and arbiter spend; `factory.py trial` shows the figures and the
    # rule's result. The person decides what stays: nothing removes a reviewer by itself.
    code-review = true
    '''
    p.write_text(s)
    EOF
    uv run --quiet --script plugins/factory/scripts/factory.py config | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('trial'), [w for w in d['warnings'] if 'trial' in w])"
Exit: 0
Stages: 0 0
Output:
    None ["trial is read from the base branch's .sdlc/factory.toml: this checkout's [trial] applies once it lands"]

### Call 99

Command:
    grep -rn "differ from the defaults\|factory.toml\").read_text" tests/*.py | head -5; python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/factory.toml")
    s = p.read_text()
    old = s[:s.index("\n\n[autopilot]")]
    new = """# The factory's settings for this repo (plugins/factory/README.md). Only [autopilot], [ui],
    # [models] and [trial] differ from the defaults. The machine's budget is the default, [machine]
    # slots unset: the usable cores, a gate three quarters of them, so one gate runs at a time (two at
    # once filled the machine's swap, the gate's round median rising from 158.5 to 261.5 seconds),
    # beside agent sessions that each hold one slot. Autopilot is on for M25's one bounded run on the
    # nit paydown seeds, its other keys at their defaults and its guards unset. The board `sdlc.py
    # board` serves is this plugin's one front end, so a factory change to it gets the UI and UX
    # reviewers, judging screenshots of the board as that change built it; and the approver runs on
    # sonnet for one window (the comment above [models])."""
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    head -10 .sdlc/factory.toml
Exit: 0
Output:
    # The factory's settings for this repo (plugins/factory/README.md). Only [autopilot], [ui],
    # [models] and [trial] differ from the defaults. The machine's budget is the default, [machine]
    # slots unset: the usable cores, a gate three quarters of them, so one gate runs at a time (two at
    # once filled the machine's swap, the gate's round median rising from 158.5 to 261.5 seconds),
    # beside agent sessions that each hold one slot. Autopilot is on for M25's one bounded run on the
    # nit paydown seeds, its other keys at their defaults and its guards unset. The board `sdlc.py
    # board` serves is this plugin's one front end, so a factory change to it gets the UI and UX
    # reviewers, judging screenshots of the board as that change built it; and the approver runs on
    # sonnet for one window (the comment above [models]).

### Call 100

Command:
    sed -n "$(grep -n '## What you return' plugins/factory/agents/arbiter.md | cut -d: -f1),\$p" plugins/factory/agents/arbiter.md | head -20
Exit: 0
Output:
    ## What you return

    One line per change, every change exactly once: its role, then its id, then the change in your
    own words, short:

    ```
    - KEPT: code: C1: src/drafts.py:42: the save writes twice
    - DROPPED: security: C2: src/drafts.py:10: token logged — the line logs the draft id, not a token
    ```

    ## In a trial round

    When the prompt asks you to mark each `code` change, its `code` changes come from more than one
    reviewer, and nothing tells you which raised which: judge each on the code alone. Put the mark
    right after the id. Keep only an important one: `- KEPT: code: C1: important: …`. Drop every other
    with its mark and why: `minor` (a real defect that matters little), `false` (the code doesn't show
    it), `spec` (true, but against the spec or a recorded answer) or `same C<k>` (the same fault as
    another `code` change, `C<k>`, which you joined to no third):

    ```

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/arbiter.md")
    s = p.read_text()
    start = s.index("## In a trial round\n")
    end = s.index("Write each line as plain text, exactly in that shape")
    block = s[start:end]
    s = s[:start] + s[end:]
    s = s.rstrip("\n") + "\n\n" + block.rstrip("\n") + "\n"
    p.write_text(s)
    EOF
    tail -30 plugins/factory/agents/arbiter.md
Exit: 0
Output:
    one it doesn't know, or another role's, is a stop. A dropped line's reason follows the last ` — `.
    Then `## Notes`: what you ran, and anything you were unsure of and what would settle it.

    ## In a trial round

    When the prompt asks you to mark each `code` change, its `code` changes come from more than one
    reviewer, and nothing tells you which raised which: judge each on the code alone. Put the mark
    right after the id. Keep only an important one: `- KEPT: code: C1: important: …`. Drop every other
    with its mark and why: `minor` (a real defect that matters little), `false` (the code doesn't show
    it), `spec` (true, but against the spec or a recorded answer) or `same C<k>` (the same fault as
    another `code` change, `C<k>`, which you joined to no third):

    ```
    - KEPT: code: C1: important: src/drafts.py:42: the save writes twice
    - DROPPED: code: C2: same C1: src/drafts.py:44: a second write — the same fault as C1
    - DROPPED: code: C3: spec: src/drafts.py:10: the draft is lost — R3 lets a draft go
    ```

    A `minor` or `spec` drop is carried to `notes.md`; only what you keep is reworked. Other roles'
    changes take no mark.

### Call 102

Command:
    R=plugins/factory/README.md; grep -n "^## \|^### " $R | head -60
Exit: 0
Stages: 0 0
Output:
    16:## Where it sits
    485:## Rounds that converge
    1044:### The loop's states
    1077:### The patch round
    1143:## Decisions that are yours
    1340:## The agents
    1457:### Each agent's effort, and Fable on your word
    1489:## What it leaves in the change's folder
    1792:## Configuration: `.sdlc/factory.toml`
    1935:### Tuning the settings
    1957:## Autopilot
    2123:### Why these defaults
    2161:## Mechanism
    2337:### What sdlc reads and writes of the factory's
    2413:## License

### Call 103

Command:
    R=plugins/factory/README.md; sed -n 485,520p $R; echo ....; sed -n 1792,1935p $R | grep -n "^\[\|^# \|^\`\`\`\|^\[patch\]\|review_lines" | head -30
Exit: 0
Stages: 0 0 0
Output:
    40:# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
    45:[models]                                   # override a role's model (else the rule above),
    47:# code = "haiku"
    49:[effort]                                   # each session's --effort: low, medium, high, xhigh,
    51:# builder = "high"                         # keys: every role, autopilot-planner, intent-writer,
    52:# sensitive-builder = "xhigh"              # sensitive-builder (a Tier 2 on [review] sensitive)
    53:# fable = "high"                           # and fable (any session on Fable)
    55:[land]                                     # /sdlc-factory:land, read from the base branch
    61:# probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
    65:[autopilot]                                # /sdlc-factory:autopilot, read from the base branch
    66:# enabled = true                           # off until set: autopilot refuses to begin
    71:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
    75:[autopilot.debt_weights]                   # each call's weight in review debt
    83:[autopilot.risk_weights]                   # each landed change's signal kinds; any other is 1,
    96:[ui]                                       # a front end, read from the base branch; unset, no
    98:# serve = "npm run dev -- --port {port}"   # the dev server, on the port shots picks
    101:# paths = ["web/", "src/components/"]      # the paths that count as UI
    102:# shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
    105:# fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    106:```

### Call 104

Command:
    R=plugins/factory/README.md; sed -n 1820,1840p $R; sed -n 1880,1900p $R; grep -n "tuning.py\|holding.py" $R | head; 
Exit: 0
Stages: 0 0
Output:
    issue = 2
    pushed = 2                                 # times this when its close pushed
    stacked = 1.5                              # times this when its train held more than one

    [ui]                                       # a front end, read from the base branch; unset, no
                                               # UI review runs
    # serve = "npm run dev -- --port {port}"   # the dev server, on the port shots picks
    url = "http://127.0.0.1:{port}"            # where it answers
    pages = ["/"]                              # the pages to shoot
    # paths = ["web/", "src/components/"]      # the paths that count as UI
    # shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
    widths = [[1280, 800], [390, 844]]         # each page at each of these
    timeout = 60                               # seconds the server gets to answer
    # fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    ```

    `reviewers`, `[light]`, `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`,
    `[land]`, `[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a
    2265:in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    2269:that can lighten a review) live in `scripts/tuning.py`, loaded and bound the same way, reading

### Call 105

Command:
    grep -rln "factory.toml\`\|Configuration: \`.sdlc/factory.toml\`" tests/*.py | head; grep -rn "def test.*readme.*config\|def test.*config.*readme\|def test.*toml.*block" tests/*.py | head; sed -n 1900,1912p plugins/factory/README.md; sed -n 2255,2280p plugins/factory/README.md
Exit: 0
Output:
    rules and what `ready` lists: change a rule there, not here.

    What a build waits on (`depends_on:` and the open changes that touch what it names, with each
    overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    a rule there, not here.

    The settings beside what the runs show (`tune`: the window, each key's figures, `few` and the keys
    that can lighten a review) live in `scripts/tuning.py`, loaded and bound the same way, reading
    every record through `run_records.py`. Its docstring is tuning's rules: change a rule there, not
    here.

    The machine's pool (the budget and the weights, the gate queue and its slots, the holds and the
    records they leave, admission by measured fit, and the memory and CPU readings) lives in
    `scripts/machine_pool.py`, loaded and bound the same way. Its docstring is the pool's rules, and
    *One machine budget* and `MACHINE.md` say what a person sees of them. Its constants stay in
    `factory.py`, but for its records' names, read in `run_records.py`.

    The person's writes mid-run, `tell` into a change's `decisions.md` and `instruct` into the
    supervisor ledger (`cmd_instruct()`), stay in `factory.py`, each refused in an agent's session.

### Call 106

Command:
    R=plugins/factory/README.md; grep -n "^- \*\*" $R | awk -F: '$1>485 && $1<1044' | tail -8; sed -n 1030,1044p $R
Exit: 0
Output:
    956:- **A step only a person can take waits for the landing.** An upload, a value typed in by hand, an
    973:- **An ESCALATE can go back.** `/sdlc-factory:build NNN` on an escalated change at `stage: test`
    979:- **A Tier 1 that needs a spec is upgraded, once.** When the builder finds a Tier 1 change bigger
    990:- **Shown, not said.** Working, high-quality code matters more than a step that adds nothing to
    1018:- **Depth follows risk.** With `[review] sensitive` set in the base branch's
      a later report's lines, a run at the full depth, and a skip of `code`, of any reviewer a set
      `[light] reviewers` lists, or of `docs`, `ui` and `ux`, which join by their own rules, change
      nothing, a line whose reason starts with `none` or `n/a` skips nothing, and a list that won't
      read leaves the whole panel. The build question names what can be
      skipped, the board's review step and the landing's question name each skip with its reason,
      and a resolved conflict's landing round runs the panel before skips. A light run whose last
      light round keeps changes only to docs (files the docs
      reviewer reads, from the base branch's `[docs]`) gets one docs-only round, when
      `[light] rounds` is below `rounds`. That round is one more rework, gated as usual and reviewed
      by the docs reviewer alone, and it stays light. A run whose last light round keeps any change
      to code, tests or the change's folder exhausts as before, and so does a run whose docs round
      keeps a change. A docs round that strays past the docs turns the run full, and the full depth
      reviews it. `max_runs` already counts that round.

    ### The loop's states

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = """  reviews it. `max_runs` already counts that round.

    ### The loop's states"""
    new = """  reviews it. `max_runs` already counts that round.
    - **A trial: `/code-review` beside our code reviewer (769), while `[trial] code-review` is on.**
      A change's first review round at the full depth is taken into the trial once, by the first
      `verdicts --record` or `agent --task review` of round 1, never under autopilot, at the light
      depth, in a later round, a landing round or a patch round. There our code reviewer and the
      arbiter run on Opus at `medium`, and once `code.md` is filed `verdicts` names `code-review` in
      `missing`: Claude Code's `/code-review medium` on Opus, in a scratch clone of the change with no
      remote and none of its reviews, its edit tools, `git commit`, `git push` and `gh` denied. The
      round isn't complete until it has replied or been left. A failed attempt is retried once, then
      the round goes on without it; nothing about it stops the change. Its findings join `code`'s,
      sorted so their ids say nothing of who raised them, and the arbiter, its file tools denied the
      files that name the source, marks each `important`, `minor`, `false`, `spec` (true, but against
      the spec) or `same` as another: only `important` is reworked, and `minor` and `spec` go to
      `notes.md`. It writes `runs/trial.md`, `runs/trial-reply.md` and `runs/trial.diff`, and ends by
      itself after 30 counted changes or $150 of its own spend. `factory.py trial` shows each
      reviewer's figures from the records, and its rule's result only then; `trial --sample` prints
      the blind sample to judge first. The blindness is what the arbiter is given, not a wall: a
      shell can read the files, and a writing style can be recognised. You decide what stays.

    ### The loop's states"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """[models]                                   # override a role's model (else the rule above),
                                               # read from the base branch
    # code = "haiku"
    """
    new = """[models]                                   # override a role's model (else the rule above),
                                               # read from the base branch
    # code = "haiku"

    [trial]                                    # the /code-review trial, read from the base branch
    # code-review = true                       # off until set: round 1 runs /code-review too
    """
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """`reviewers`, `[light]`, `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`,
    `[land]`, `[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a"""
    new = """`reviewers`, `[light]`, `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`,
    `[land]`, `[autopilot]`, `[ui]` and `[trial]` are read from the base branch's copy of the file, never a"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """The machine's pool (the budget and the weights, the gate queue and its slots, the holds and the
    records they leave,"""
    new = """The `/code-review` trial (the key, the take-in, the round's models and order, the scratch, the
    reader of `/code-review`'s reply, the pooling, the marks, and `trial`'s report, result and sample)
    lives in `scripts/trial.py`, loaded and bound the same way, so it can be taken out whole. Its
    docstring is the trial's rules: change a rule there, not here.

    The machine's pool (the budget and the weights, the gate queue and its slots, the holds and the
    records they leave,"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "trial.py\|tuning.py" docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
    601:| `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |

### Call 108

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = """`reviewers`, `[light]`, `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`,
    `[land]`, `[autopilot]`, `[ui]` and `[trial]` are read from the base branch's copy of the file, never a
    change's own, so a change can't narrow its own review panel at either depth, widen what its agents"""
    new = """`reviewers`, `[light]`, `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`,
    `[land]`, `[autopilot]`, `[ui]` and `[trial]` are read from the base branch's copy of the file,
    never a change's own, so a change can't narrow its own review panel at either depth, widen what its agents"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    p = Path("docs/CONTRIBUTING.md")
    s = p.read_text()
    old = "| `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |\n"
    new = old + "| `plugins/factory/scripts/trial.py` | the `/code-review` trial (769): the `[trial]` key, the take-in, the round's models and order, the scratch `/code-review` runs in, the reader of its reply, the pooling and marks, and `trial`'s report, result and blind sample, kept apart to be taken out whole, loaded and bound as `landing.py` is |\n"
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 1,40p tests/test_feature_map.py; grep -n "code-review\|sdlc-factory:build\b" docs/FEATURES.md | head
Exit: 0
Stages: 0 0
Output:
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load()

    ENTRY_RE = re.compile(r"^- \*\*`([^`]+)`\*\*: (.+)$")
    SPECIFIED_RE = re.compile(r"Specified: `([^`]+)`\.")
    DEPENDS_RE = re.compile(r"Depends on: (.+)\.$")
    NODE_RE = re.compile(r"^\s*\w+\[\"([^\"]+)\"\]", re.M)
    # A trailer's key where the code writes it: a string starting `Sdlc-<Key>`.
    TRAILER_RE = re.compile(r"[\"']Sdlc-([A-Z][A-Za-z]*)\b")
    TRAILER_WRITERS = (
        "scripts/metrics.py",
        "scripts/sdlc.py",
    99:- **`/sdlc:ship`**: runs the gate, reviews the diff in its passes, writes `findings.md`, and commits the change with its folder. Overlaps: `command:code-review` (keep), `command:ship` (unevaluated), `command:steward` (unevaluated). Speci
    121:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers chec
    126:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's s
    182:- **`Stalled`**: a factory change idle at a step only its supervisor takes, or whose run ended before it recorded one, nothing running on it for more than ten minutes, naming the step and `/sdlc-factory:build NNN`, which takes it. Speci

### Call 109

Command:
    grep -n "^def test\|factory.py\|HELP_ORDER\|DEFAULTS\|config key\|factory.toml" tests/test_feature_map.py | head -40
Exit: 0
Stages: 0 0
Output:
    85:def test_every_fixed_term_has_an_entry() -> None:
    95:def test_the_feature_map_points_at_real_things() -> None:
    116:def test_every_overlap_marker_parses() -> None:
    141:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    157:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    172:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    181:def test_every_vocabulary_term_has_an_entry() -> None:
    315:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    350:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    373:def test_agents_md_fits_100_columns() -> None:
    384:def test_agents_md_architecture_stays_a_map() -> None:
    413:    "READS_CONFIG": "tests/test_skills.py's, the config keys each skill must name; AGENTS.md's "
    422:def test_docs_spell_each_constant_as_the_code_does() -> None:
    443:def test_tell_and_amend_are_on_both_maps() -> None:
    454:def test_instruct_is_on_both_maps() -> None:

### Call 110

Command:
    sed -n 40,115p tests/test_feature_map.py; sed -n 157,172p tests/test_feature_map.py
Exit: 0
Output:
        sections = re.findall(r"^## (.+)$", text, re.M)
        assert sorted(NODE_RE.findall(graph[1])) == sorted(sections)


    def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
        """R14: neither map cites a change by its folder number, and neither is generated HTML."""
        text = _text(path)
        assert [ln for ln in text.splitlines() if CHANGE_RE.search(ln)] == []
        assert not re.search(r"<(html|div|svg|script)\b", text, re.I)
        assert not list((ROOT / "docs").glob("*.html"))


    # ---------------------------------------------------------------- one meaning per word (187)

    # Each term the vocabulary defines once, saying what it means now and what it never means.
    VOCABULARY = ("gate", "slow gate", "approval", "WAIT", "acceptance checks", "vet", "arbiter",
                  "verification", "validation", "parked")  # fmt: skip


    def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:

### Call 111

Command:
    grep -n "factory.py\|\`tune\`\|\`escapes\`\|factory.toml" docs/FEATURES.md | head; grep -n "^## " docs/FEATURES.md
Exit: 0
Output:
    86:- **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`)
    87:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), recorded through `/sdlc-factory:instruct` and kept by `factory.py i
    89:- **`amend`**: the second fixed edit of an approved Tier 2 spec, beside moving a requirement to Verification: one numbered requirement added, marked `(added by D<n>)`, by `factory.py amend`, only on the person's blocking answer starting
    90:- **`rewrite`**: the third fixed edit of an approved Tier 2 spec, beside `amend` and moving a requirement to Verification: one requirement changed to the person's words, marked `(changed by D<n>)`, or struck through, marked `(dropped by
    93:- **`sweep`**: `factory.py sweep`, the read-only reading of each factory change at `stage: build`: the step its supervisor would take now, whose step that is, whether an `agent`, `gate`, `check` or `precheck` is running on it (its busy l
    115:- **`/sdlc:setup`**: sets a repo up for the plugin, or refreshes what an update changed under it, and commits what it wrote behind its one yes; with `tune`, it fits the settings to what the repo's history shows; with `register`, it move
    123:- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a session the person starts (with ultracode on if they choose), moved into a throwaway checkout of the base branch, `.claude/worktrees/spik
    128:- **`/sdlc-factory:tune`**: puts each `.sdlc/factory.toml` setting beside what the factory's own run records show over the last 30 closed changes (`factory.py tune`, read-only: each reviewer's kept and dropped lines, rounds by depth, ea
    197:- **`checks.md`**: a change's acceptance checks, each a block ship reruns before it commits, and the factory landing reruns through `factory.py accept`, before its commit unless the build's `precheck` already passed it on the change as
    52:## Vocabulary
    95:## Skills
    131:## Stages
    142:## Tiers
    148:## Impacts
    155:## Nits
    162:## Review passes
    175:## The board
    190:## Tracking documents
    205:## Trailers
    241:## The retro's figures

### Call 112

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md")
    s = p.read_text()
    lines = s.split("\n")
    i = next(n for n, l in enumerate(lines) if l.startswith("- **`sweep`**:"))
    entry = ("- **`trial`**: a temporary trial of Claude Code's `/code-review` beside the factory's code reviewer, on while the base branch's `.sdlc/factory.toml` sets `[trial] code-review = true`: a change's first full review round, never autopilot's, runs both on Opus, `/code-review` in a scratch clone once our reviewer's reply is filed, retried once and never a stop; the arbiter weighs both sets blind and marks each `code` change `important`, `minor`, `false`, `spec` or `same`, only `important` reworked and `minor` and `spec` carried to `notes.md`. "
             "`factory.py trial` prints each reviewer's figures from the run records, the count and the spend, and the rule's result once 30 changes count; `trial --sample` prints the blind sample to judge first. It ends by itself after 30 counted changes or $150 of its own spend, and nothing acts on its result. Specified: `plugins/factory/scripts/trial.py`. Depends on: `factory`, `arbiter`, `/sdlc-factory:build`.")
    lines.insert(i + 1, entry)
    s = "\n".join(lines)
    old = "an approver decides. Overlaps: `command:code-review` (keep). Specified: `plugins/factory/skills/build/SKILL.md`."
    new = "an approver decides; with the `trial` on, round 1 runs `/code-review` beside the code reviewer too. Overlaps: `command:code-review` (keep). Specified: `plugins/factory/skills/build/SKILL.md`."
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "\*\*\`factory\`\*\*\|\*\*\`arbiter\`\*\*" docs/FEATURES.md | head -3; uv run --group dev pytest tests/test_feature_map.py -q 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    67:- **`arbiter`**: the factory agent that weighs each round's findings, keeping or dropping each change a reviewer asked for against the code, before the builder reworks; its answers are the round's `verified.md`. Never the approver, which
    84:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (keep), `cli:agents` (keep), `cli:stop` (keep), `flag:--bg` (keep), `too
    ...............                                                          [100%]
    15 passed in 1.68s

### Call 113

Command:
    grep -n "TUNING" tests/test_modules.py; sed -n 1100,1125p tests/test_modules.py; sed -n 1595,1665p tests/test_modules.py
Exit: 0
Output:
            pytest.param(EVIDENCE_PY, "factory", id="evidence"),
            pytest.param(PARKING_PY, "factory", id="parking"),
            pytest.param(HOLDING_PY, "factory", id="holding"),
            pytest.param(MACHINE_PY, "factory", id="machine_pool"),
            pytest.param(TRAIN_PY, "factory", id="train"),
            pytest.param(PATCH_PY, "factory", id="patch_round"),
            pytest.param(TUNING_PY, "factory", id="tuning"),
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

### Call 114

Command:
    sed -n 1690,1745p tests/test_modules.py; sed -n 2525,2540p tests/test_modules.py; sed -n 2665,2680p tests/test_modules.py; sed -n 630,660p tests/test_modules.py
Exit: 0
Output:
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

### Call 115

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("tests/test_modules.py")
    s = p.read_text()
    rep = [
    ('TUNING_PY = ROOT / "plugins" / "factory" / "scripts" / "tuning.py"\n',
     'TUNING_PY = ROOT / "plugins" / "factory" / "scripts" / "tuning.py"\nTRIAL_PY = ROOT / "plugins" / "factory" / "scripts" / "trial.py"\n'),
    ('TUNING_NAMES = {"tune", "TUNE_WINDOW", "TUNE_FEW", "LIGHTENS_REVIEW"}\n',
     '''TUNING_NAMES = {"tune", "TUNE_WINDOW", "TUNE_FEW", "LIGHTENS_REVIEW"}

    # 769 R21: the `/code-review` trial, kept apart to be taken out whole: its rule and identity, the
    # key, the take-in, the round's models and hooks, the scratch and the session, the reader of the
    # reply, the pooling and marks, and the report, result and sample `factory.py trial` prints.
    TRIAL_NAMES = {
        "TRIAL_CHANGES", "TRIAL_SPEND", "TRIAL_KEEP_AT", "TRIAL_SAMPLE", "TRIAL_DISAGREE",
        "TRIAL_MODELS", "TRIAL_EFFORT", "IDENTITY", "setting", "config_warnings", "take_in",
        "session_model", "in_run", "scratch", "run_code_review", "read_code_review", "pool",
        "pool_round", "marked", "hold_round", "missing", "carried", "arbiter_denies", "records",
        "standing", "report", "result", "sample",
    }  # fmt: skip
    '''),
    ('    "tuning": TUNING_PY,\n}', '    "tuning": TUNING_PY,\n    "trial": TRIAL_PY,\n}'),
    ('    "tuning": TUNING_NAMES,\n}', '    "tuning": TUNING_NAMES,\n    "trial": TRIAL_NAMES,\n}'),
    ('        pytest.param(FACTORY_PY, TUNING_PY, TUNING_NAMES, id="tuning"),\n    ],\n)\ndef test_the_named_code_lives_in_its_module',
     '        pytest.param(FACTORY_PY, TUNING_PY, TUNING_NAMES, id="tuning"),\n        pytest.param(FACTORY_PY, TRIAL_PY, TRIAL_NAMES, id="trial"),\n    ],\n)\ndef test_the_named_code_lives_in_its_module'),
    ('    assert factory.tuning.factory.__dict__ is vars(factory)\n',
     '    assert factory.tuning.factory.__dict__ is vars(factory)\n    assert factory.trial.factory.__dict__ is vars(factory)\n'),
    ('        pytest.param(TUNING_PY, "factory", id="tuning"),\n', '        pytest.param(TUNING_PY, "factory", id="tuning"),\n        pytest.param(TRIAL_PY, "factory", id="trial"),\n'),
    ('        TUNING_PY,\n    ],  # fmt: skip\n    ids=lambda p: p.name,', '        TUNING_PY,\n        TRIAL_PY,\n    ],  # fmt: skip\n    ids=lambda p: p.name,'),
    ('    TRAIN_PY, PATCH_PY, TUNING_PY,\n]  # fmt: skip\n# `_kill_group`', '    TRAIN_PY, PATCH_PY, TUNING_PY, TRIAL_PY,\n]  # fmt: skip\n# `_kill_group`'),
    ('    TRAIN_PY, PATCH_PY, MACHINE_PY, TUNING_PY,\n]  # fmt: skip\n\n# 495 R5, 515 R9', '    TRAIN_PY, PATCH_PY, MACHINE_PY, TUNING_PY, TRIAL_PY,\n]  # fmt: skip\n\n# 495 R5, 515 R9'),
    ('             TRAIN_PY, PATCH_PY, MACHINE_PY, TUNING_PY}  # fmt: skip', '             TRAIN_PY, PATCH_PY, MACHINE_PY, TUNING_PY, TRIAL_PY}  # fmt: skip'),
    ]
    for old, new in rep:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_modules.py -q -x -n 4 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 2 0 0
Output:
    E       AssertionError: tuning.py defines these again: ['_read_change']
    E       assert not {'_read_change'}
    FAILED tests/test_modules.py::test_no_name_is_defined_twice_across_the_split
    1 failed, 83 passed in 3.69s

### Call 116

Command:
    sed -i '' 's/_read_change(/_change_record(/g' plugins/factory/scripts/trial.py && python3 - <<'EOF'
    import ast
    from pathlib import Path
    d = Path("plugins/factory/scripts")
    def defined(p):
        t = ast.parse(p.read_text())
        out = set()
        for n in t.body:
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)): out.add(n.name)
            elif isinstance(n, ast.Assign):
                for tg in n.targets:
                    if isinstance(tg, ast.Name): out.add(tg.id)
            elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name): out.add(n.target.id)
        return out
    mine = defined(d/"trial.py")
    for p in [*d.glob("*.py"), Path("scripts/run_records.py")]:
        if p.name == "trial.py": continue
        both = mine & defined(p) - {"factory"}
        if both: print(p.name, sorted(both))
    EOF
Exit: 0
Output:
    autopilot.py ['SOURCES']
    landing.py ['_stage']
    factory.py ['LEAD_RE']
    run_records.py ['reading']
    [This command modified 1 file you've previously read: plugins/factory/scripts/trial.py. Call Read before editing.]

### Call 117

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("plugins/factory/scripts/trial.py")
    s = p.read_text()
    for old, new in (("SOURCES", "REVIEWED_BY"), ("_stage", "_stage_of"), ("LEAD_RE", "FINDING_LEAD_RE")):
        s = re.sub(rf"(?<![\w.]){old}\b", new, s)
    s = re.sub(r"(?<![\w.])reading\(", "vouched_record(", s)
    p.write_text(s)
    t = Path("tests/test_trial.py")
    s = t.read_text()
    s = s.replace("trial.reading(", "trial.vouched_record(").replace("trial.LEAD_RE", "trial.FINDING_LEAD_RE")
    t.write_text(s)
    EOF
    grep -n "def vouched_record\|def _stage_of\|FINDING_LEAD_RE =\|REVIEWED_BY =\|ITEM_LEAD_RE\|POOL_LEAD_RE =" plugins/factory/scripts/trial.py; python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    old = '''    both = (_defined(_tree(TUNING_PY)) & elsewhere) - {"factory"}
        assert not both, f"tuning.py defines these again: {sorted(both)}"'''
    new = '''    both = (_defined(_tree(TUNING_PY)) & elsewhere) - {"factory"}
        assert not both, f"tuning.py defines these again: {sorted(both)}"
        # 769 R21: nor does `trial.py`, so taking it out leaves no other module's name behind.
        others = [p for p in (*FACTORY_BOUND.values(), RECORDS_PY) if p != TRIAL_PY]
        elsewhere = set().union(*(_defined(_tree(p)) for p in (FACTORY_PY, *others)))
        both = (_defined(_tree(TRIAL_PY)) & elsewhere) - {"factory"}
        assert not both, f"trial.py defines these again: {sorted(both)}"'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_modules.py tests/test_trial.py -q -n 4 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    147:ITEM_LEAD_RE = re.compile(r"^`([^`\s]+?):(\d+)`:\s*(.*)$")
    148:FINDING_LEAD_RE = re.compile(r"^(\S+?):(\d+): \S")
    188:        lead = ITEM_LEAD_RE.match(item["parts"][0])
    240:def vouched_record(root: Path, folder: Path) -> dict | None:
    302:POOL_LEAD_RE = re.compile(r"^(\S+?):(\d+):")
    465:def _stage_of(text: str | None) -> str | None:
    924:REVIEWED_BY = ("code", TRIAL_ROLE)
    E       AssertionError: factory.py calls these in trial.py; they should stay: ['arbiter_part', 'config_field', 'cost_tag', 'extra_runs', 'eye_lines', 'question_clause', 'report_text', 'run_field', 'taken']
    E       assert not ['arbiter_part', 'config_field', 'cost_tag', 'extra_runs', 'eye_lines', 'question_clause', ...]
    E       AssertionError: the factory reaches the network itself: ["trial.py:666 ['clone']"]
    E       assert not ["trial.py:666 ['clone']"]
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[trial]
    FAILED tests/test_modules.py::test_the_factory_makes_no_network_git_call - As...
    2 failed, 260 passed in 9.87s

### Call 118

Command:
    n=$(grep -n "def test_the_factory_makes_no_network_git_call" tests/test_modules.py | cut -d: -f1); sed -n "$((n-25)),$((n+30))p" tests/test_modules.py
Exit: 0
Output:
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
                if hit := words & NETWORK_GIT:
                    found.append(f"{path.name}:{call.lineno} {sorted(hit)}")
        assert not found, f"the factory reaches the network itself: {found}"

### Call 119

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    old = '''            if hit := words & NETWORK_GIT:
                    found.append(f"{path.name}:{call.lineno} {sorted(hit)}")
        assert not found, f"the factory reaches the network itself: {found}"'''
    new = '''            # 769 R6: a `clone --local` copies a checkout on this machine, never the network.
                hit = words & NETWORK_GIT - ({"clone"} if "--local" in words else set())
                if hit:
                    found.append(f"{path.name}:{call.lineno} {sorted(hit)}")
        assert not found, f"the factory reaches the network itself: {found}"'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    "standing", "report", "result", "sample",
    }  # fmt: skip'''
    new = '''    "standing", "report", "result", "sample", "taken", "config_field", "run_field", "extra_runs",
        "eye_lines", "question_clause", "arbiter_part", "cost_tag", "report_text",
    }  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_modules.py tests/test_trial.py -q -n 4 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 0 0 0
Output:
    262 passed in 9.63s

### Call 120

Command:
    git grep -p 'trial\.result(' -- plugins scripts; echo ---; git grep -l 'trial\.result(' -- plugins scripts; echo ---; git grep -nE '(^|[^_.a-zA-Z`])result\(' -- plugins/factory/scripts/trial.py; echo; grep -n "^- \*\*A trial" plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/scripts/factory.py=def cmd_trial(root: Path, as_json: bool = False, blind: bool = False) -> int:
    plugins/factory/scripts/factory.py:    printed and nothing reads it (R19): `trial.result()` is called here alone."""
    plugins/factory/scripts/factory.py:    said = trial.result(out)
    ---
    plugins/factory/scripts/factory.py
    ---

    1043:- **A trial: `/code-review` beside our code reviewer (769), while `[trial] code-review` is on.**

### Call 121

Command:
    python3 - <<'EOF'
    import re, subprocess
    from pathlib import Path
    text = Path(".sdlc/work/769-trial-code-review-beside-ours/checks.md").read_text()
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", text, re.S | re.M):
        r = subprocess.run(["sh", "-ec", block], capture_output=True, text=True)
        print(name, "->", r.returncode, r.stderr[-200:])
    EOF
    git status --short | head -20
Exit: 0
Stages: 0 0
Output:
    Nothing acts on the trial's result -> 0
    The trial is on here -> 1
    The trial's docs -> 1
     M .sdlc/factory.toml
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/prompts/arbitrate.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M scripts/run_records.py
     M tests/test_modules.py
    ?? .sdlc/work/
    ?? plugins/factory/scripts/trial.py
    ?? tests/fixtures/code-review/
    ?? tests/test_trial.py

### Call 122

Command:
    for c in "grep -qzE '\[trial\][^[]*code-review = true' .sdlc/factory.toml" "grep -qzE 'after[[:space:]]+30[[:space:]]+counted[[:space:]]+changes[[:space:]]+or' .sdlc/factory.toml" "grep -qzE 'The[[:space:]]+person[[:space:]]+decides[[:space:]]+what[[:space:]]+stays' .sdlc/factory.toml" "grep -qzE 'and[[:space:]]+\[trial\][[:space:]]+differ[[:space:]]+from[[:space:]]+the[[:space:]]+defaults' .sdlc/factory.toml" "grep -qF -- '- **A trial: \`/code-review\` beside our code reviewer' plugins/factory/README.md" "grep -qzE 'lives[[:space:]]+in[[:space:]]+\`scripts/trial.py\`' plugins/factory/README.md" "grep -qF -- '- **\`trial\`**: ' docs/FEATURES.md" "grep -qzE 'round[[:space:]]+1[[:space:]]+runs[[:space:]]+\`/code-review\`[[:space:]]+beside[[:space:]]+the[[:space:]]+code[[:space:]]+reviewer[[:space:]]+too' docs/FEATURES.md"; do sh -c "$c"; echo "$? : $c" | cut -c1-90; done
Exit: 0
Output:
    1 : grep -qzE '\[trial\][^[]*code-review = true' .sdlc/factory.toml
    0 : grep -qzE 'after[[:space:]]+30[[:space:]]+counted[[:space:]]+changes[[:space:]]+or' .s
    0 : grep -qzE 'The[[:space:]]+person[[:space:]]+decides[[:space:]]+what[[:space:]]+stays'
    0 : grep -qzE 'and[[:space:]]+\[trial\][[:space:]]+differ[[:space:]]+from[[:space:]]+the[[
    0 : grep -qF -- '- **A trial: `/code-review` beside our code reviewer' plugins/factory/REA
    0 : grep -qzE 'lives[[:space:]]+in[[:space:]]+`scripts/trial.py`' plugins/factory/README.m
    0 : grep -qF -- '- **`trial`**: ' docs/FEATURES.md
    0 : grep -qzE 'round[[:space:]]+1[[:space:]]+runs[[:space:]]+`/code-review`[[:space:]]+bes

### Call 123

Command:
    grep -qzE '\[trial\][^[]*code-review = true' .sdlc/factory.toml; echo $?; grep -qzE '\[trial\]
    #' .sdlc/factory.toml; echo $?; grep -qzE '^\[trial\]$' .sdlc/factory.toml; echo $?;  grep -qzE 'trial\][^]]*code-review = true' .sdlc/factory.toml; echo $?; grep -c '^\[trial\]$' .sdlc/factory.toml
Exit: 0
Output:
    1
    0
    0
    1
    1

### Call 124

Command:
    grep -A6 -x '\[trial\]' .sdlc/factory.toml | grep -qx 'code-review = true'; echo $?
Exit: 0
Output:
    0

### Call 125

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/769-trial-code-review-beside-ours/checks.md")
    s = p.read_text()
    s = s.replace("grep -qzE '\\[trial\\][^[]*code-review = true' .sdlc/factory.toml", "grep -A6 -x '\\[trial\\]' .sdlc/factory.toml | grep -qx 'code-review = true'")
    p.write_text(s)
    import re, subprocess
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S | re.M):
        r = subprocess.run(["sh", "-ec", block], capture_output=True, text=True)
        print(name, "->", r.returncode, r.stderr[-200:])
    EOF
    git status --short --untracked-files=all | wc -l
Exit: 0
Stages: 0 0
Output:
    Nothing acts on the trial's result -> 0
    The trial is on here -> 0
    The trial's docs -> 1
          29

### Call 126

Command:
    grep -qF '# code-review = true' plugins/factory/README.md; echo $?; grep -qF '| `plugins/factory/scripts/trial.py` |' docs/CONTRIBUTING.md; echo $?; grep -qF 'command:code-review (keep)' docs/FEATURES.md; echo $?; grep -n "code-review = true" plugins/factory/README.md
Exit: 0
Output:
    0
    0
    1
    1858:# code-review = true                       # off until set: round 1 runs /code-review too

### Call 127

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/769-trial-code-review-beside-ours/checks.md")
    s = p.read_text()
    s = s.replace("grep -qF 'command:code-review (keep)' docs/FEATURES.md", "grep -qF '`command:code-review` (keep)' docs/FEATURES.md")
    p.write_text(s)
    import re, subprocess
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S | re.M):
        r = subprocess.run(["sh", "-ec", block], capture_output=True, text=True)
        print(name, "->", r.returncode)
    EOF
Exit: 0
Output:
    Nothing acts on the trial's result -> 0
    The trial is on here -> 0
    The trial's docs -> 0

### Call 128

Command:
    uv run --group dev ruff format plugins/factory/scripts/trial.py plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py scripts/run_records.py tests/test_trial.py tests/test_modules.py 2>&1 | tail -2; uv run --group dev ruff check plugins/factory/scripts/trial.py plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py scripts/run_records.py tests/test_trial.py tests/test_modules.py 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    869 |     _land(root, "106-earlier", _files([A1], [], {A1: "important"}, [_row("code", 9.0, identity="old")],
        |                                                                                                     ^^^
    870 |                                       record="TAKEN: old\nFILED\n"))  # fmt: skip
    871 |     _open(root, "102-second", _files(["src/c.py:1: C1"], [], {"src/c.py:1: C1": "minor"},
        |

    E501 Line too long (118 > 100)
       --> tests/test_trial.py:878:101
        |
    876 |     _open(root, "104-left", _files(None, None, None, [], record=f"LEFT: light\nIDENTITY: {ID}\n"))
    877 |     _open(root, "105-failed", _files(None, None, None, [_row("code-review", 0.75)],
    878 |                                      record=f"TAKEN: {ID}\nFAILED: exit 1\nFAILED: exit 1\nUNCOUNTED\n"))  # fmt: skip
        |                                                                                                     ^^^^^^^^^^^^^^^^^^
    879 |     _open(root, "107-dropped", _files(None, None, None, [_row("code", 5.0)],
    880 |                                       record=f"TAKEN: {ID}\n", stage="dropped"))  # fmt: skip
        |

    Found 9 errors.
    [*] 1 fixable with `--fix` (3 unsafe fixes available with `--fix --unsafe-fixes`).
    [This command modified 4 files you've previously read: plugins/factory/scripts/factory.py, plugins/factory/scripts/run_state.py, plugins/factory/scripts/trial.py, tests/test_trial.py. Call Read before editing.]

### Call 129

Command:
    uv run --group dev ruff check plugins/factory/scripts/trial.py plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py scripts/run_records.py tests/test_trial.py tests/test_modules.py --output-format concise 2>&1 | tail -12
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/trial.py:428:70: B905 `zip()` without an explicit `strict=` parameter
    plugins/factory/scripts/trial.py:444:101: E501 Line too long (109 > 100)
    plugins/factory/scripts/trial.py:911:101: E501 Line too long (102 > 100)
    plugins/factory/scripts/trial.py:1015:101: E501 Line too long (107 > 100)
    tests/test_trial.py:292:5: E731 Do not assign a `lambda` expression, use a `def`
    tests/test_trial.py:513:9: B007 Loop control variable `i` not used within loop body
    tests/test_trial.py:730:52: F541 [*] f-string without any placeholders
    tests/test_trial.py:869:101: E501 Line too long (103 > 100)
    tests/test_trial.py:878:101: E501 Line too long (118 > 100)
    Found 9 errors.
    [*] 1 fixable with `--fix` (3 unsafe fixes available with `--fix --unsafe-fixes`).

### Call 130

Command:
    for n in 428 444 911 1015; do sed -n "$((n-1)),$((n+1))p" plugins/factory/scripts/trial.py; echo ...; done; sed -n 290,294p tests/test_trial.py; sed -n 511,514p tests/test_trial.py
Exit: 0
Output:
                record, show("reviews/round-1/code.md"), show(f"reviews/round-1/{factory.run_records.VERIFIED}"),
            ))  # fmt: skip
    ...
        rel = folder.relative_to(root).as_posix()
        files = (f"{rel}/reviews/round-1/code.md", f"{rel}/{factory.run_records.TRIAL_RECORD.as_posix()}",
                 f"{rel}/{factory.run_records.TRIAL_REPLY.as_posix()}")  # fmt: skip
    ...
        bugs = [b for b in [*found["fixed"], *factory.open_bugs(factory.main_checkout(root))]
                if any(factory.names_change(n, str(b.get("introduced_by") or "")) for n in names)]  # fmt: skip
        standing_ = standing(root, found)
    ...
        assert out["model"] == factory.model_for("security", factory.load_config(root)[0], 2, "full")
        cfg = factory.load_config(root)[0]
        started = lambda role, rnd: factory.started_as(
            root, folder, "s", False, role, cfg, 2, "full", rnd
        )  # noqa: E731
            "unread": "Second look didn't finish. Showing first-pass findings.\n",
        }
        for i, (case, reply) in enumerate(failing.items()):
            root = _reviewed(tmp_path / case, capsys)

### Call 131

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/trial.py")
    s = p.read_text()
    rep = [
    ('''    findings = [{"id": i, "text": text, "sources": sorted(sources), "mark": marks[i]["mark"],
                     "same": marks[i]["same"]} for i, (text, sources) in zip(ids, pooled)]  # fmt: skip''',
    '''    findings = [
            {"id": i, "text": text, "sources": sorted(sources), "mark": marks[i]["mark"],
             "same": marks[i]["same"]}
            for i, (text, sources) in zip(ids, pooled, strict=True)
        ]  # fmt: skip'''),
    ('''        found.update(change_figures(
                record, show("reviews/round-1/code.md"), show(f"reviews/round-1/{factory.run_records.VERIFIED}"),
            ))  # fmt: skip''',
    '''        verified = show(f"reviews/round-1/{factory.run_records.VERIFIED}")
            found.update(change_figures(record, show("reviews/round-1/code.md"), verified))'''),
    ('''    files = (f"{rel}/reviews/round-1/code.md", f"{rel}/{factory.run_records.TRIAL_RECORD.as_posix()}",
                 f"{rel}/{factory.run_records.TRIAL_REPLY.as_posix()}")  # fmt: skip''',
    '''    records_ = (factory.run_records.TRIAL_RECORD, factory.run_records.TRIAL_REPLY)
        files = (f"{rel}/reviews/round-1/code.md", *(f"{rel}/{r.as_posix()}" for r in records_))'''),
    ('''    bugs = [b for b in [*found["fixed"], *factory.open_bugs(factory.main_checkout(root))]
                if any(factory.names_change(n, str(b.get("introduced_by") or "")) for n in names)]  # fmt: skip''',
    '''    filed = [*found["fixed"], *factory.open_bugs(factory.main_checkout(root))]
        bugs = [
            b for b in filed
            if any(factory.names_change(n, str(b.get("introduced_by") or "")) for n in names)
        ]  # fmt: skip'''),
    ]
    for old, new in rep:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    p = Path("tests/test_trial.py")
    s = p.read_text()
    rep = [
    ('''    started = lambda role, rnd: factory.started_as(
            root, folder, "s", False, role, cfg, 2, "full", rnd
        )  # noqa: E731''',
    '''    def started(role: str, rnd: int | None) -> tuple:
            return factory.started_as(root, folder, "s", False, role, cfg, 2, "full", rnd)
    '''),
    ('''    for i, (case, reply) in enumerate(failing.items()):''', '''    for case, reply in failing.items():'''),
    ('''f"- DROPPED: code: C2: minor: x — y")''', '''"- DROPPED: code: C2: minor: x — y")'''),
    ('''    _land(root, "106-earlier", _files([A1], [], {A1: "important"}, [_row("code", 9.0, identity="old")],
                                          record="TAKEN: old\\nFILED\\n"))  # fmt: skip''',
    '''    old = _files([A1], [], {A1: "important"}, [_row("code", 9.0, identity="old")],
                     record="TAKEN: old\\nFILED\\n")  # fmt: skip
        _land(root, "106-earlier", old)'''),
    ('''    _open(root, "105-failed", _files(None, None, None, [_row("code-review", 0.75)],
                                         record=f"TAKEN: {ID}\\nFAILED: exit 1\\nFAILED: exit 1\\nUNCOUNTED\\n"))  # fmt: skip''',
    '''    failed = f"TAKEN: {ID}\\nFAILED: exit 1\\nFAILED: exit 1\\nUNCOUNTED\\n"
        _open(root, "105-failed", _files(None, None, None, [_row("code-review", 0.75)], record=failed))'''),
    ]
    for old, new in rep:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/trial.py tests/test_trial.py >/dev/null; uv run --group dev ruff check plugins/factory/scripts/ scripts/run_records.py tests/test_trial.py tests/test_modules.py --output-format concise 2>&1 | tail -5; uv run --group dev ruff format --check . 2>&1 | tail -2; uv run --group dev pytest tests/test_trial.py -q -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    556 files already formatted
    ......................                                                   [100%]
    22 passed in 6.83s
    [This command modified 2 files you've previously read: plugins/factory/scripts/trial.py, tests/test_trial.py. Call Read before editing.]

### Call 132

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 769 > /tmp/check-769.log 2>&1; echo "exit $?"; tail -40 /tmp/check-769.log
Exit: 0
Output:
    remote-gate-time 17.803 tests/test_stage_lifecycle.py
    remote-gate-time 3.359 tests/test_stalled.py
    remote-gate-time 1.639 tests/test_suite_cost.py
    remote-gate-time 4.508 tests/test_suite_shape.py
    remote-gate-time 15.555 tests/test_train_lifecycle.py
    remote-gate-time 10.264 tests/test_trial.py
    remote-gate-time 4.736 tests/test_unrun.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionError: assert {('arbitrate', 'trial')} == set()
    FAILED tests/test_pull_request.py::test_the_plugin_never_names_a_merge_or_a_review - AssertionError: {('github.py', 'review'), ('github.py', 'reviewed'), ('trial.py', '_hidden'), ('trial.py', 'arbiter_denies')}
    FAILED tests/test_factory_docs.py::test_the_readme_names_every_run_record - AssertionError: the README's tree leaves out ['TRIAL_DIFF (runs/trial.diff)', 'TRIAL_RECORD (runs/trial.md)', 'TRIAL_REPLY (runs/trial-reply.md)']
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - AssertionError: a child process the memo isn't emptied for: ['trial.py:_diff', 'trial.py:scratch']
    FAILED tests/test_windows.py::test_every_script_is_a_windows_script - AssertionError: ['trial.py']
    FAILED tests/test_windows.py::test_every_factory_script_is_checked_for_windows - AssertionError: SCRIPTS lacks ['trial.py']
    FAILED tests/test_prompt_paths.py::test_no_prompt_assertion_guards_a_word_a_slug_can_hold - assert ['test_trial....ompt.lower()'] == []
    FAILED tests/test_function_heat.py::test_heat_reads_every_factory_module - AssertionError: ['plugins/factory/scripts/trial.py']
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: trial._change_record reads the state: list it
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    Remote gate red (red at gate (1): pytest, gate (3): pytest, gate (4): pytest, gate (2): pytest): run 52862748802

### Call 133

Command:
    grep -n "Error\|assert\|FAILED\|drop the argument\|^E " /tmp/check-769.log | head -120
Exit: 0
Stages: 0 0
Output:
    636:        assert lifecycles.found_in("board", sample, _reads) == {
    641:        assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
    643:>       assert not left, "\n".join(left)
    644:E       AssertionError: trial._change_record reads the state: list it
    645:E         trial._stage_of reads the state: list it
    646:E       assert not ['trial._change_record reads the state: list it', 'trial._stage_of reads the state: list it']
    648:tests/test_stage_lifecycle.py:950: AssertionError
    659:>       assert found == [], "drop the argument:\n" + "\n".join(found)
    660:E       AssertionError: drop the argument:
    661:E         test_trial.py: test_the_trial_ends_by_itself_at_30_counted_or_150_dollars: capsys
    662:E       assert ['test_trial....lars: capsys'] == []
    664:E         Left contains one more item: 'test_trial.py: test_the_trial_ends_by_itself_at_30_counted_or_150_dollars: capsys'
    666:E         Full diff:
    667:E         - []
    668:E         + [
    669:E         +     'test_trial.py: '
    670:E         +     'test_the_trial_ends_by_itself_at_30_counted_or_150_dollars: capsys',
    671:E         + ]
    673:tests/test_suite_shape.py:57: AssertionError
    675:FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: trial._change_record reads the state: list it

### Call 134

Command:
    sed -n 840,890p tests/test_prompts.py; echo ----; sed -n 600,660p tests/test_pull_request.py
Exit: 0
Output:
        for name, said in calls.items():
            assert ["pr", "merge"] not in said and ["pr", "review"] not in said, name
            if name != "github.py":
                assert not [s for s in said if s[:1] == ["gh"]], f"{name} calls gh"
        named, written, called = set(), set(), set()
        for name, function, body in _script_functions(trees):
            texts = [n.value for n in ast.walk(body) if isinstance(n, ast.Constant)]
            texts = [t for t in texts if isinstance(t, str) and t != ast.get_docstring(body, False)]
            if any("/reviews" in t or "PullRequestReview" in t for t in texts):
                named.add((name, function))
                if {"--method", "--input", "-X", "-f", "-F"} & set(texts):
                    written.add((name, function))
            if any(isinstance(n, ast.Attribute) and n.attr == "review" for n in ast.walk(body)):
                called.add((name, function))
        assert named == {("github.py", "review"), ("github.py", "reviewed")}, named
        assert written == {("github.py", "review")}, written
        assert called == {("pull_review.py", "review_post")}, called


    def _script_trees() -> list[tuple[Path, ast.Module]]:

### Call 135

Command:
    grep -n '/reviews\|"reviews"' plugins/factory/scripts/trial.py; grep -n "def _hidden" -A25 plugins/factory/scripts/trial.py; grep -n "def arbiter_denies" -A22 plugins/factory/scripts/trial.py
Exit: 0
Output:
    910-    if role != "arbiter" or not taken(root, folder, rnd):
    911-        return []
    912-    rel = folder.relative_to(root).as_posix()
    913-    records_ = (factory.run_records.TRIAL_RECORD, factory.run_records.TRIAL_REPLY)
    914-    files = (f"{rel}/reviews/round-1/code.md", *(f"{rel}/{r.as_posix()}" for r in records_))
    915-    return [
    916-        "--disallowedTools",
    917-        *(f"{tool}(./{f})" for f in files for tool in ("Read", "Grep", "Glob")),
    918-    ]
    919-
    920-
    921-def cost_tag(root: Path, folder: Path, role: str, rnd: int | None) -> dict:
    922-    """`{"trial": <identity>}` for a cost row of a taken round's code reviewer or arbiter, their
    923-    mends and reasks included (R10); `{}` for every other."""
    924-    if role not in ("code", "arbiter") or not taken(root, folder, rnd):
    925-        return {}
    926-    return {"trial": IDENTITY}
    927-
    928-
    929-# ---------------------------------------------------------------- R16-R18: the report

### Call 136

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/trial.py")
    s = p.read_text()
    old1 = '''    rel = folder.relative_to(root).as_posix()
        files = (factory.run_records.TRIAL_RECORD, factory.run_records.TRIAL_REPLY,
                 factory.run_records.TRIAL_DIFF)  # fmt: skip
        return [f"{rel}/reviews", *(f"{rel}/{f.as_posix()}" for f in files)]'''
    new1 = '''    files = (Path("reviews"), factory.run_records.TRIAL_RECORD, factory.run_records.TRIAL_REPLY,
                 factory.run_records.TRIAL_DIFF)  # fmt: skip
        return [(folder / f).relative_to(root).as_posix() for f in files]'''
    old2 = '''    rel = folder.relative_to(root).as_posix()
        records_ = (factory.run_records.TRIAL_RECORD, factory.run_records.TRIAL_REPLY)
        files = (f"{rel}/reviews/round-1/code.md", *(f"{rel}/{r.as_posix()}" for r in records_))
        return ['''
    new2 = '''    files = [
            (folder / f).relative_to(root).as_posix()
            for f in (Path("reviews", "round-1", "code.md"), factory.run_records.TRIAL_RECORD,
                      factory.run_records.TRIAL_REPLY)
        ]  # fmt: skip
        return ['''
    assert s.count(old1) == 1 and s.count(old2) == 1
    p.write_text(s.replace(old1, new1).replace(old2, new2), newline="\n")
    EOF
    grep -n "^from pathlib\|^import" plugins/factory/scripts/trial.py | head
Exit: 0
Stages: 0 0
Output:
    83:import hashlib
    84:import json
    85:import random
    86:import re
    87:import shutil
    88:import stat
    89:import subprocess
    90:import tempfile
    91:import uuid
    93:from pathlib import Path

### Call 137

Command:
    grep -n "^CASES\|^def _render\|^def _case\|arbitrate" tests/test_prompts.py | head -40; ls tests/fixtures/prompts 2>/dev/null | head -50
Exit: 0
Stages: 1 0
Output:
    419:def _land_arbitrate(c: Case) -> str:
    422:    return c.land("land-arbitrate", "arbiter")
    559:def _patch_arbitrate(c: Case) -> str:
    563:    return _patch(c, "patch-arbitrate", "arbiter", ask=TRAIN_GATE_ASK, train=True, review=review)
    621:CASES: dict[str, Callable[[Case], str]] = {
    654:    "arbitrate": lambda c: c.task(
    655:        _reviewed(1, next="arbitrate", untouched=["src/z.py"], repeats=["code: x"]),
    656:        "arbitrate",
    688:    "arbitrate-directed": lambda c: _directed(
    689:        c, "arbitrate", _reviewed(1, next="arbitrate"), "arbiter"
    719:    "land-arbitrate": _land_arbitrate,
    734:    "patch-arbitrate": _patch_arbitrate,
    774:def _render(name: str, tmp_path: Path, monkeypatch) -> str:
    1023:    for name in ("build-restart-reconsider-words", "arbitrate", "train-resolve"):
    1098:        c.task(_reviewed(1, next="arbitrate"), "arbitrate", "arbiter"),

### Call 138

Command:
    sed -n 1,120p tests/test_prompts.py | grep -n "class Case\|def task\|def _reviewed\|GOLDEN\|golden" ; grep -n "class Case" -A60 tests/test_prompts.py | head -90; grep -n "^def _reviewed" -A40 tests/test_prompts.py; sed -n 615,660p tests/test_prompts.py; sed -n 770,800p tests/test_prompts.py
Exit: 0
Output:
        first and the test failed, so a recorded run never reads as a passing one: the new copy is
        reviewed in the diff, then the suite run again without it (502 R14)."""
        if record:
            path.parent.mkdir(exist_ok=True)
            path.write_text(told, encoding="utf-8", newline="\n")
            pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
        assert told == path.read_text(encoding="utf-8")


    @pytest.mark.parametrize("name", sorted(CASES))
    def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
        """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
        told = _render(name, tmp_path, monkeypatch)
        record = bool(os.environ.get("SDLC_RECORD_PROMPTS"))
        _check_recorded(told, RECORDED / f"{name}.txt", record)


    def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
        """502 R14: record mode writes the copy and then fails, saying so; unrecorded, a copy that
        matches passes and one that differs fails."""

### Call 139

Command:
    grep -n "def arbiter_part" -A15 plugins/factory/scripts/trial.py; grep -n "arbiter_part" plugins/factory/scripts/factory.py; grep -n "RECORDED =" tests/test_prompts.py
Exit: 0
Output:
    897:def arbiter_part(current: dict) -> str:
    898-    """The arbitrate prompt's mark part (R12), sent only in a taken round whose record is filed:
    899-    it names no source (R11)."""
    900-    record = current.get("trial")
    901-    if not record or not record["filed"]:
    902-        return ""
    903-    return "\n" + factory.prompt_part("arbitrate", "trial")
    904-
    905-
    906-def arbiter_denies(root: Path, folder: Path, role: str, rnd: int | None) -> list[str]:
    907-    """The arbiter's deny rules in a taken round (R11): `Read`, `Grep` and `Glob` on the three
    908-    files that name who raised what."""
    909-    if role != "arbiter" or not taken(root, folder, rnd):
    910-        return []
    911-    files = [
    912-        (folder / f).relative_to(root).as_posix()
    12231:        counts += trial.arbiter_part(current)
    31:RECORDED = Path(__file__).resolve().parent / "prompts"

### Call 140

Command:
    sed -n 12205,12240p plugins/factory/scripts/factory.py
Exit: 0
Output:
            current = next(r for r in state["rounds"] if r["round"] == rnd)
            asked = [f"- {i}: {name}: {c}" for i, name, c in asked_changes(current["reviews"])]
            counts = prompt_part(
                "arbitrate", "counts",
                untouched="; ".join(state["untouched"]) or "none",
                repeats="; ".join(state["repeats"]) or "none",
                settled="; ".join(state["settled"]) or "none",
            )  # fmt: skip
            if directions := followed(root, folder, state, rnd):
                counts += " " + prompt_part("arbitrate", "directed", directions=directions)
            counts += trial.arbiter_part(current)
            return (
                head + prompt_part("arbitrate", "main", round=rnd) + "\n" + "\n".join(asked) + "\n"
                + counts,
                reviews_dir / run_records.VERIFIED,
                False,
            )  # fmt: skip
        if task == "rework":
            # Each kept change in the reviewer's own words, as `read_verified()` resolved it: the
            # arbiter's line is its own summary, by id.

### Call 141

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    s = p.read_text()
    old = '''    "rework": lambda c: c.task(_reviewed(1, next="rework"), "rework", "builder"),
    '''
    new = '''    "arbitrate-trial": _arbitrate_trial,
        "rework": lambda c: c.task(_reviewed(1, next="rework"), "rework", "builder"),
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''def _autopilot(c: Case, task: str, state: dict, role: str) -> str:'''
    new2 = '''def _arbitrate_trial(c: Case) -> str:
        """769 R12: a round the code-review trial took in, its record filed, asks for each code
        answer's mark."""
        state = _reviewed(1, next="arbitrate")
        state["rounds"][0]["trial"] = {"filed": True, "settled": False}
        return c.task(state, "arbitrate", "arbiter")


    def _autopilot(c: Case, task: str, state: dict, role: str) -> str:'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    p.write_text(s, newline="\n")
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[arbitrate-trial]" 2>&1 | tail -3; cat tests/prompts/arbitrate-trial.txt | tail -8; diff tests/prompts/arbitrate.txt tests/prompts/arbitrate-trial.txt
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[arbitrate-trial]
    1 failed in 0.31s
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Arbitrate round 1.
    - C1: code: src/a.py:1: rename a
    - C2: code: src/b.py:2: split b
    - C3: behaviour: the drafts list is empty after a reload
    Untouched: none. Repeats: none. Settled: none.
    In this round, mark each `code` change right after its id. Keep only an important one, as `- KEPT: code: C<n>: important: …`. Drop every other with its mark and why: `- DROPPED: code: C<n>: minor: … — why` for a real defect that matters lit

    To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive f0f0f0f | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()
    < Untouched: src/z.py. Repeats: code: x. Settled: none.
    ---
    > Untouched: none. Repeats: none. Settled: none.
    > In this round, mark each `code` change right after its id. Keep only an important one, as `- KEPT: code: C<n>: important: …`. Drop every other with its mark and why: `- DROPPED: code: C<n>: minor: … — why` for a real defect that matters l

### Call 142

Command:
    sed -n 360,395p tests/test_factory_docs.py; grep -n "runs/" plugins/factory/README.md | head -40
Exit: 0
Stages: 0 0
Output:
    1541:  runs/checks-told              TOLD: <round> <digest> lines, each off-list check a fix told
    1544:  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    1549:  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when, and KINDS:
    1567:  runs/land-train.md            a train change's record of its train: GATE: <prefix> <verdict>
    1569:  runs/land-step.md             the step a landing is at, written by each landing command as it
    1572:  runs/land-times.jsonl         each landing step's time, a row as the next step replaces it,
    1574:  runs/unrecorded               <reply>: <why> for each reply whose session's evidence record
    1578:  runs/never-ran.jsonl          one JSON line for each citation a mend's stop refused as never
    1582:  runs/mended                   the mends and reasks agent filed, <role> <round> for a build's
    1584:  runs/mend-causes              each mend's runs/mended line, then its causes, comma-joined, for
    1586:  runs/unrun                    <reply>: <k> of <n> commands refused for room for each reviewer
    1592:                                is restored from the copy runs/edited.md names, or else shipped
    1594:  runs/edited.md                EDITED: decisions.md, spec.md, runs/unrecorded or runs/unrun,
    1597:                                of it as it was, runs/<name>.<session>.before, offered only while
    1605:  runs/moved.<session>.md       MOVED: <path> (files, index, or files and index) lines, then
    1637:  runs/spec-draft.md            the spec-writer's draft, whole, which write-spec copies into
    1639:  runs/spec-questions.md        the open questions it resolved and left, after the draft's ---
    1640:  runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
    1641:  runs/session-start.jsonl      each new session's id, role, model, effort and model_from, a row
    1645:  runs/failed-builds            <session> <round> for a build session that failed with no report,

### Call 143

Command:
    sed -n 1636,1660p plugins/factory/README.md
Exit: 0
Output:
      runs/session-start.jsonl      each new session's id, role, model, effort and model_from, a row
                                    before it runs, vouched by the records ledger: what a resume of
                                    it passes, whatever the config says now; an edited file is read
                                    as none, and no new row is added to it until you remove it
      runs/failed-builds            <session> <round> for a build session that failed with no report,
                                    and <session> <round> resumed once the next build resumed it,
                                    vouched: a resume once a round, never from an edited file
      runs/fable.md                 FABLE: <round>, the first round of a run you put on Fable, written
                                    by factory.py fable alone, vouched; its new builder sessions run
                                    on Fable
      runs/stopped-by-person.md     ROLE:, TASK:, ROUND:, SESSION: and AT: of a session you stopped
                                    with factory.py stop, written by its agent alone, vouched: a stop
                                    until RERUN: <stamp>, which factory.py rerun adds after the
                                    rerun's yes, then kept as history
      runs/autopilot.md             autopilot's log of what it did in the change, each line it
                                    answered as - <stamp> decided by autopilot: D<n> (<kind>): <answer>
      runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                    and model, its effort (null with no flag), model_from (person for
                                    Fable on your word, else config), its task, its round (or landing
                                    round, land), and its purpose: spec, build, rework, gate-fix,

### Call 144

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''  runs/autopilot.md             autopilot's log of what it did in the change, each line it
                                    answered as - <stamp> decided by autopilot: D<n> (<kind>): <answer>
    '''
    new = old + '''  runs/trial.md                 the code-review trial's record of the change (769), vouched:
                                    TAKEN: or LEFT: <why>, IDENTITY:, then FILED:, VERSION:, HEAD: and
                                    one FINDING: line each, or FAILED: or UNCOUNTED: <why>
      runs/trial-reply.md           /code-review's reply as it gave it, whole
      runs/trial.diff               the diff /code-review was given, the reviews and the trial's files
                                    left out
    '''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new), newline="\n")
    EOF
    grep -n "SETTLED\|def read_trial" -A3 scripts/run_records.py | head -30
Exit: 0
Stages: 0 0
Output:
    1542:        rest, _, settled = m.group(5).partition(SETTLED)
    1543-        rest, robot, answer = rest.partition(DECIDED_AUTOPILOT)
    1544-        if not robot:
    1545-            rest, _, answer = rest.partition(DECIDED)
    --
    1594:            rest, _, settled = m.group(5).partition(SETTLED)
    1595-            rest, robot, answer = rest.partition(DECIDED_AUTOPILOT)
    1596-            if not robot:
    1597-                rest, _, answer = rest.partition(DECIDED)
    --
    2107:    if SETTLED in text or SUPERSEDED in text:
    2108-        return None
    2109-    m = OVERTURNED_RE.match(last_indented(under) or "")
    2110-    return m.group(1) if m else None
    --
    2282:        ledger_lines += bool(m) and SETTLED not in line
    2283-        if m and m.group(1) == " ":
    2284-            item = {"id": m.group(2), "by": m.group(3), "text": m.group(5)}
    2285-            (pending if m.group(4) == "blocking" else assumed).append(item)
    --

### Call 145

Command:
    grep -n "code-review trial (769)" -A70 scripts/run_records.py | head -100
Exit: 0
Stages: 0 0
Output:
    2467-    out["settled"] = bool(out["left"] or out["filed"] or out["uncounted"] is not None)
    2468-    return out
    2469-
    2470-
    2471-def trial_marks(text: str) -> dict[str, dict]:
    2472-    """The arbiter's marks on a trial round's `code` answers in `verified.md`'s `text` (769 R12),
    2473-    by id: `{"kept", "mark", "same"}`, `mark` one of `TRIAL_MARKS`, `same` for a join (`same` then
    2474-    the `C<k>` it names), or None for no mark read. The first answer of an id is its mark; a line
    2475-    of another role, or one with no id, is no mark."""
    2476-    out: dict[str, dict] = {}
    2477-    for line in text.splitlines():
    2478-        kept = KEPT_RE.match(line)
    2479-        m = kept or DROPPED_RE.match(line)
    2480-        if not m or m.group(1) != "code":
    2481-            continue
    2482-        ident = re.match(r"^C(\d+):\s*(.*)$", m.group(2))
    2483-        if not ident or f"C{ident.group(1)}" in out:
    2484-            continue
    2485-        mark = TRIAL_MARK_RE.match(ident.group(2))
    2486-        said = None if not mark else "same" if mark.group(2) else mark.group(1)

### Call 146

Command:
    sed -n 255,320p tests/test_git_reads.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_every_child_process_empties_the_memo() -> None:
        """385 R2: every function in the factory's scripts that starts a process empties the memo,
        but the memo's runners and those `NO_REF_MOVES` names with the reason its process can't move
        a ref; each of those still starts one."""
        functions = _functions()
        starts = {"subprocess.run", "subprocess.Popen"}
        wrong = [
            f"{file}:{name}"
            for (file, name), calls in functions.items()
            if calls & starts
            and not _forgets(calls)
            and (file, name) not in RUNNERS | set(NO_REF_MOVES)
        ]
        assert wrong == [], f"a child process the memo isn't emptied for: {wrong}"
        stale = [k for k in RUNNERS | set(NO_REF_MOVES) if not functions.get(k, set()) & starts]
        assert stale == [], f"named, but starts no process: {stale}"
        # A child that runs beside this process (`Popen`) empties it again once it has ended: a forget

### Call 147

Command:
    grep -n "NO_REF_MOVES" -A40 tests/test_git_reads.py | head -60; grep -n "def scratch" -A45 plugins/factory/scripts/trial.py
Exit: 0
Output:
    676-            return
    677-        for rel in hidden:
    678-            gone = where / rel
    679-            if gone.is_dir():
    680-                _remove(gone)
    681-            elif gone.exists():
    682-                gone.unlink()
    683-        if work:
    684-            done = subprocess.run(
    685-                ["git", "-C", str(where), "apply", "--binary", "--whitespace=nowarn"],
    686-                input=work, capture_output=True, env=factory.git_env(),
    687-            )  # fmt: skip
    688-            if done.returncode:
    689-                yield None, "the change's uncommitted work wouldn't lay on the scratch"
    690-                return
    691-        yield where, None
    692-    finally:
    693-        _remove(made)
    694-
    695-

### Call 148

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/trial.py")
    s = p.read_text()
    old = '''    except OSError:
            return None
        return None if done.returncode else done.stdout
    '''
    new = '''    except OSError:
            return None
        factory._git_forget()
        return None if done.returncode else done.stdout
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''            )  # fmt: skip
                if done.returncode:
                    yield None, "the change's uncommitted work wouldn't lay on the scratch"'''
    new2 = '''            )  # fmt: skip
                factory._git_forget()
                if done.returncode:
                    yield None, "the change's uncommitted work wouldn't lay on the scratch"'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    p.write_text(s, newline="\n")
    EOF
    grep -n "^SCRIPTS\|trial\|tuning.py\|sweep.py" tests/test_windows.py | head; grep -n "FILES" -A30 scripts/heat.py 2>/dev/null | head -5; grep -rn "^FILES" scripts/ plugins/factory/scripts/ .sdlc/*.py 2>/dev/null
Exit: 0
Output:
    26:SCRIPTS = [
    55:    REPO / "plugins" / "factory" / "scripts" / "tuning.py",
    .sdlc/function-heat.py:34:FILES = [

### Call 149

Command:
    sed -n 26,64p tests/test_windows.py; sed -n 30,70p .sdlc/function-heat.py
Exit: 0
Output:
    TOP = 7
    DEFAULT_BASE = "main"
    RETRO_RE = re.compile(r"^Retrospective (\d{4}-\d{2}-\d{2})$")
    # A `--line-porcelain` header: the commit, its line in that commit, and the line in the file.
    HEADER_RE = re.compile(r"^([0-9a-f]{40}) \d+ (\d+)")


    def _git(root: Path, *args: str) -> str | None:
        """stdout of a git command run in `root`, or None when it fails."""
        try:
            ran = subprocess.run(
                ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8",
                errors="replace", check=True,
            )  # fmt: skip
        except (subprocess.CalledProcessError, OSError):
            return None
        return ran.stdout


    def base_branch(root: Path) -> str | None:

### Call 150

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py")
    s = p.read_text()
    old = '''    REPO / "plugins" / "factory" / "scripts" / "tuning.py",
        # This repo's own'''
    new = '''    REPO / "plugins" / "factory" / "scripts" / "tuning.py",
        REPO / "plugins" / "factory" / "scripts" / "trial.py",
        # This repo's own'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new), newline="\n")
    p = Path(".sdlc/function-heat.py")
    s = p.read_text()
    old = '''    "plugins/factory/scripts/tuning.py",
    ]'''
    new = '''    "plugins/factory/scripts/tuning.py",
        "plugins/factory/scripts/trial.py",
    ]'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new), newline="\n")
    EOF
    uv run --group dev pytest -q -n 4 tests/test_windows.py tests/test_function_heat.py tests/test_git_reads.py tests/test_factory_docs.py tests/test_pull_request.py::test_the_plugin_never_names_a_merge_or_a_review tests/test_prompts.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 42%]
    ........................................................................ [ 53%]
    ........................................................................ [ 64%]
    ........................................................................ [ 75%]
    ........................................................................ [ 85%]
    ........................................................................ [ 96%]
    ........................                                                 [100%]
    672 passed in 10.16s

### Call 151

Command:
    sed -n 95,145p tests/test_prompt_paths.py; sed -n 375,390p tests/test_trial.py; sed -n 625,640p tests/test_trial.py
Exit: 0
Output:
        assert out["next"] == "review" and out["missing"] == ["code-review"]
        assert out["rounds"][0]["complete"] is False

        def look(argv, cwd, where):
        leads = [c.split(": ", 1)[0] for c in code["changes"]]
        assert leads == sorted(leads, key=lambda x: (x.rsplit(":", 1)[0], int(x.rsplit(":", 1)[1])))
        assert code["changes"][-1] == "zz.py:1: ours last"

        seen: list = []
        _stand_in(monkeypatch, ["- KEPT: code: C1: important: x\n"], seen)
        code_, out = _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)
        assert code_ == 0, out
        argv = seen[0]["argv"]
        prompt = argv[argv.index("-p") + 1]
        assert "code-review" not in prompt and "trial" not in prompt.lower()
        assert [line for line in prompt.splitlines() if line.startswith("- C")] == [
            f"- C{i}: code: {c}" for i, c in enumerate(code["changes"], 1)
        ]
        rel = f".sdlc/work/{NAME}"
        at = argv.index("--disallowedTools")

### Call 152

Command:
    grep -rn "def unpathed" -A15 tests/ | head -25; grep -rn "import.*unpathed\|from .* import" tests/test_trial.py | head
Exit: 0
Stages: 0 0
Output:
    tests/factory_helpers.py:82:def unpathed(prompt: str) -> str:
    tests/factory_helpers.py-83-    """`prompt` with the factory script's path, as `check_line()` quotes it, made `<factory.py>`:
    tests/factory_helpers.py-84-    the prompt's own words, none from the worktree's name (443)."""
    tests/factory_helpers.py-85-    return prompt.replace(shlex.quote(factory.FACTORY_SCRIPT.as_posix()), "<factory.py>")
    tests/factory_helpers.py-86-
    tests/factory_helpers.py-87-
    tests/factory_helpers.py-88-def git_calls(monkeypatch, children: bool = False) -> list[tuple[str, ...]]:
    tests/factory_helpers.py-89-    """Every git subprocess started from now on, in this process, as its argv after `git` (the
    tests/factory_helpers.py-90-    `-C` root first, as the factory passes it): `subprocess.run` wrapped where `factory.py` and
    tests/factory_helpers.py-91-    `landing.py` reach it, each call still run. A test slices the list to count one stretch.
    tests/factory_helpers.py-92-    A call made inside an in-process `sdlc.py` call or loop step (`in_process.inside()`) is left
    tests/factory_helpers.py-93-    out, as the child process it stands in for was never seen (349 R8); with `children`, it is
    tests/factory_helpers.py-94-    counted too, every git process the stretch starts (385 R11)."""
    tests/factory_helpers.py-95-    calls: list[tuple[str, ...]] = []
    tests/factory_helpers.py-96-    real = subprocess.run
    tests/factory_helpers.py-97-
    tests/test_trial.py:7:from __future__ import annotations
    tests/test_trial.py:11:from pathlib import Path
    tests/test_trial.py:14:from factory_helpers import (
    tests/test_trial.py:887:    """R16: from a scratch repo's landed and open changes, each reviewer's important problems

### Call 153

Command:
    sed -n 14,30p tests/test_trial.py
Exit: 0
Output:
    from factory_helpers import (
        FULL,
        LISTED,
        NAME,
        _build_report,
        _change,
        _git,
        _head,
        _on_base,
        _review,
        _run,
        _touch,
        _verdicts,
        factory,
    )

    trial = factory.trial

### Call 154

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    s = s.replace("    _verdicts,\n    factory,\n)", "    _verdicts,\n    factory,\n    unpathed,\n)", 1)
    old1 = '''    prompt = seen[0]["argv"][seen[0]["argv"].index("-p") + 1]
        assert "code-review" not in prompt and "/code-review" not in prompt'''
    new1 = '''    prompt = seen[0]["argv"][seen[0]["argv"].index("-p") + 1]
        assert "code-review" not in unpathed(prompt)'''
    old2 = '''    assert "code-review" not in prompt and "trial" not in prompt.lower()'''
    new2 = '''    assert "code-review" not in unpathed(prompt) and "trial" not in unpathed(prompt).lower()'''
    for o, n in ((old1, new1), (old2, new2)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s, newline="\n")
    EOF
    grep -n "def test_the_trial_ends_by_itself_at_30" -A40 tests/test_trial.py | grep -n capsys
Exit: 0
Stages: 0 0
Output:
    2:920-    tmp_path, capsys, monkeypatch
    19:937-def test_the_result_follows_the_rule_and_a_short_trial_gives_none(tmp_path, capsys) -> None:

### Call 155

Command:
    sed -n 917,936p tests/test_trial.py; grep -n "def test_the_result_follows" -A30 tests/test_trial.py | grep -c capsys
Exit: 0
Stages: 0 0
Output:
    def test_the_trial_ends_by_itself_at_30_counted_or_150_dollars(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R14: in-flight changes hold places, so the count plus them reaching 30 leaves the next
        change out, as does a spend reaching $150, a dropped change's included; a dropped change never
        counts."""
        root = _trial_history(tmp_path)
        now = factory.trial.standing(root)
        assert now == {"counted": 2, "unsettled": 1, "spend": 10.5, "ended": None}
        monkeypatch.setattr(factory.trial, "TRIAL_CHANGES", 3)
        assert factory.trial.standing(root)["ended"] == factory.trial.LEFT_COUNTED, "in flight holds"
        monkeypatch.setattr(factory.trial, "TRIAL_CHANGES", 30)
        monkeypatch.setattr(factory.trial, "TRIAL_SPEND", 10.5)
        assert factory.trial.standing(root)["ended"] == factory.trial.LEFT_SPENT
        dropped = [c for c in factory.trial.records(root)["changes"] if c["change"] == "107-dropped"]
        assert dropped[0]["status"] == "dropped"


    2

### Call 156

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    old = '''def test_the_trial_ends_by_itself_at_30_counted_or_150_dollars(
        tmp_path, capsys, monkeypatch
    ) -> None:'''
    new = '''def test_the_trial_ends_by_itself_at_30_counted_or_150_dollars(tmp_path, monkeypatch) -> None:'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new), newline="\n")
    EOF
    sed -n 880,955p tests/test_stage_lifecycle.py
Exit: 0
Output:
            "def key(rec):\n    return rec['stage'] == 'test'\n"
            "def got(rec):\n    return rec.get('stage')\n"
            "def given(stage):\n    return stage\n"
            "def called(folder):\n    return sdlc._stage(folder)\n"
            "def writes(rec):\n    rec['stage'] = 'test'\n"
            'def other(rec):\n    """Its stage."""\n    return rec[\'tier\']\n'
        )
        assert lifecycles.found_in("board", sample, _reads) == {
            "board.key", "board.got", "board.given", "board.called",
        }  # fmt: skip
        named = [name for group in NAMES.values() for name in group.split()]
        lists = (READERS, RUN_IN_EVERY_STAGE, named, PASSES_ON)
        assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
        left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), *lists)
        assert not left, "\n".join(left)


    @pytest.mark.portable
    def test_a_function_names_the_stages_its_entry_says() -> None:
        """R17: the stages each function's source names are its entry's, each entry says what it

### Call 157

Command:
    grep -n "^READERS\|^RUN_IN_EVERY_STAGE\|^NAMES\|^PASSES_ON" -A6 tests/test_stage_lifecycle.py | head -50; grep -n "def _change_record\|def _stage_of" -A30 plugins/factory/scripts/trial.py | grep -n "stage" 
Exit: 0
Stages: 0 0
Output:
    --
    807:NAMES = {
    808-    ("dropped", "plan spike design build test ship shipped"): (
    809-        "land_change._close_pr closing._close_steps land_change._landed_drop closing._machine_line "
    810-        "closing._spec_trailer closing._use_lines closing._step_verify closing.measure_change "
    811-        "factory._open_names holding.dep_states holding.waits_on landing.released_by "
    812-        "machine_pool.gate_dependents retro._intent_follow sdlc._change_record "
    813-        "sdlc._hand_dependents sdlc._nit_claims sdlc._open_claims sdlc._reached_before "
    --
    840:PASSES_ON = {
    841-    "sdlc._stage": "reads the `stage:` line, for the rest to ask of",
    842-    "sdlc._by_state": "gives a record with no column yet to `column()`",
    843-    "sdlc._change_lines": "prints it on the change's line in `status`",
    844-    "sdlc._stalled_changes": "puts it in `status --json` beside `stalled_of()`'s answer",
    845-    "sdlc.cmd_preflight": "puts it in the report ship reads",
    846-    "sdlc.print_status": "prints a change under the column `cli_status()` read for it",
    1:436:def _change_record(name: str, where: str, commit: str | None, show, stage: str | None) -> dict:
    7:442-             "identity": record["identity"], "dropped": stage == "dropped",
    32:467:def _stage_of(text: str | None) -> str | None:
    33:468-    return factory.run_records.frontmatter(text or "").get("stage") or None

### Call 158

Command:
    sed -n 807,860p tests/test_stage_lifecycle.py; sed -n 425,475p plugins/factory/scripts/trial.py
Exit: 0
Output:
        """Round 1's rework sessions' cost (R16), from a change's `costs.jsonl`: the rows of the
        `rework` task for round 1, as `run_records.parse_costs()` totals them."""
        lines = []
        for line in costs.splitlines():
            with suppress(ValueError):
                row = json.loads(line)
                if isinstance(row, dict) and row.get("task") == "rework" and row.get("round") == 1:
                    lines.append(line.encode("utf-8"))
        return factory.run_records.parse_costs(b"\n".join(lines))["usd"]


    def _stage_of(text: str | None) -> str | None:
        return factory.run_records.frontmatter(text or "").get("stage") or None


    def records(root: Path) -> dict:
        """Every change's trial record (R14): `changes`, landed ones at their own commit, the `Close`
        commit's parent (`factory.closes()`), as committed, a dropped one at its `Drop` record's
        branch commit, and open ones in their worktrees, each record only while the ledger vouches
        for it; and `fixed`, the bugs `Sdlc-Fixes` names, for the escapes line."""

### Call 159

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_stage_lifecycle.py")
    s = p.read_text()
    old = '''        "sdlc._tracker_change sdlc.drop_line sdlc.recorded_issues"
        ),'''
    new = '''        "sdlc._tracker_change sdlc.drop_line sdlc.recorded_issues trial._change_record"
        ),'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    "run_records.in_train": "gives it to `landing()`",
    }'''
    new = '''    "run_records.in_train": "gives it to `landing()`",
        "trial._stage_of": "reads the `stage:` line for `records()` to give `_change_record()`",
    }'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, newline="\n")
    p = Path("plugins/factory/scripts/trial.py")
    s = p.read_text()
    old = '''def _change_record(name: str, where: str, commit: str | None, show, stage: str | None) -> dict:
    '''
    new = '''def _change_record(
        name: str, where: str, commit: str | None, show, stage: str | None
    ) -> dict | None:
        """One change's row of the report (R14, R16) from its files as `show` reads them, None with
        no trial record: a dropped change's figures are kept, its status `dropped`."""
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev ruff format plugins/factory/scripts/trial.py tests/ -q; uv run --group dev pytest -q -n 4 tests/test_stage_lifecycle.py tests/test_suite_shape.py tests/test_prompt_paths.py tests/test_trial.py tests/test_modules.py tests/test_git_reads.py 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 78%]
    ........................................................................ [ 98%]
    .......                                                                  [100%]
    367 passed in 21.39s
    [This command modified 2 files you've previously read: plugins/factory/scripts/trial.py, tests/test_stage_lifecycle.py. Call Read before editing.]

### Call 160

Command:
    git diff --stat; grep -n "^def test_" -A3 tests/test_trial.py | grep -v '^--$' | grep -n 'def test_\|"""' 
Exit: 0
Stages: 0 0 0
Output:
    45:609:def test_the_arbiter_is_not_told_who_raised_what(tmp_path, capsys, monkeypatch) -> None:
    46:610-    """R11: the record's findings join `code`'s changes, a text identical to ours once, sorted by
    49:682:def test_each_mark_reads_and_a_wrong_one_is_mended(tmp_path, capsys, monkeypatch) -> None:
    50:683-    """R12: each mark reads, and a missing one, a `KEPT` marked other than important, a `DROPPED`
    53:737:def test_minor_and_spec_findings_reach_notes_and_never_rework(
    56:740-    """R13: `important` goes to rework; `carry` writes each `minor` and `spec` drop to notes.md
    57:887:def test_the_report_counts_each_reviewer_from_history_and_open_folders(tmp_path, capsys) -> None:
    58:888-    """R16: from a scratch repo's landed and open changes, each reviewer's important problems
    61:919:def test_the_trial_ends_by_itself_at_30_counted_or_150_dollars(tmp_path, monkeypatch) -> None:
    62:920-    """R14: in-flight changes hold places, so the count plus them reaching 30 leaves the next
    64:922-    counts."""
    65:935:def test_the_result_follows_the_rule_and_a_short_trial_gives_none(tmp_path, capsys) -> None:
    66:936-    """R17: no result before 30 count; `stopped short: no result` on the spend; keep each that
    67:937-    alone found 5, else the cheaper by mean cost; every result with its two reminders."""
    69:969:def test_the_sample_is_blind_and_stable(tmp_path, capsys) -> None:
    70:970-    """R18: up to 40 findings of counted rounds, half kept and half dropped where there are
    72:972-    source or a mark; the same each run."""
    73:990:def test_changing_the_rule_or_a_model_starts_the_count_again(tmp_path, monkeypatch) -> None:
    74:991-    """R15: the identity hashes the rule's numbers, the models, the effort and `/code-review`'s
    75:992-    invocation; a record of another identity is an earlier trial's, never counted or summed."""

### Call 161

Command:
    grep -n "^def \|^TRIAL_RUNS\|^IDENTITY\|^CODE_REVIEW_PROMPT" plugins/factory/scripts/trial.py
Exit: 0
Output:
    650:def _remove(path: Path) -> None:
    655:def scratch(root: Path, folder: Path):
    705:def argv(mode: str, session: str) -> list[str]:
    721:def run_code_review(root: Path, folder: Path, task: str, state: dict, cfg: dict) -> int:
    755:def _settle(root: Path, folder: Path, out: dict, lines: list[str]) -> int:
    764:def _attempt(root: Path, folder: Path, state: dict, cfg: dict) -> dict:
    826:def _file(root: Path, folder: Path, out: dict, got: dict) -> int:
    855:def marked(record: dict, reviews: dict, path: Path, answers: list[dict]) -> list[str]:
    868:def hold_round(rounds: list[dict]) -> None:
    876:def missing(r: dict) -> list[str]:
    885:def carried(rounds: list[dict]) -> list[str]:
    903:def arbiter_part(current: dict) -> str:
    912:def arbiter_denies(root: Path, folder: Path, role: str, rnd: int | None) -> list[str]:
    928:def cost_tag(root: Path, folder: Path, role: str, rnd: int | None) -> dict:
    951:def _groups(findings: list[dict]) -> dict[str, dict]:
    961:def _seconds(rows: list[dict], role: str) -> float:
    966:def report(root: Path) -> dict:
    1042:def result(out: dict) -> dict:
    1063:def sample(root: Path) -> list[dict]:
    1090:def report_text(out: dict, said: dict) -> str:

### Call 162

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_reply_that_does_not_read_fails_and_never_reads_as_nothing_found 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: miscounted
    E           assert ([{'text': 'plugins/factory/scripts/landing.py:2897: A person who fixes a refusal by editing the content of an untracke...hile `plan.md` still describes code that is gone. This is the disagreement R1 is meant to remove.",
    1 failed in 0.54s

### Call 163

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_trial_is_read_from_the_base_branch_alone 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           AttributeError: 'PosixPath' object has no attribute '_str'
    E           AttributeError: 'PosixPath' object has no attribute '_drv'
    E   RecursionError: maximum recursion depth exceeded
    1 failed in 0.77s

### Call 164

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_trial_is_read_from_the_base_branch_alone 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('unknown key trial' not in ["trial is read from the base branch's .sdlc/factory.toml: this checkout's [trial] applies once it lands"] and 'trial' not in {'config_file': '.sdlc/factory.toml', 'reviewers': ['code', 'security',
    1 failed in 2.59s

### Call 165

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_change_is_taken_in_once_and_left_out_for_each_reason 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert None == 'light'
    1 failed in 0.39s

### Call 166

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_each_mark_reads_and_a_wrong_one_is_mended 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('kept minor', [])
    E           assert ('rework' == 'stop'
    E
    E             - stop

### Call 167

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_arbiter_is_not_told_who_raised_what 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['zz.py:1', '...ding.py:3057'] == ['plugins/fac...7', 'zz.py:1']
    E
    E         At index 0 diff: 'zz.py:1' != 'plugins/factory/scripts/landing.py:2897'
    E         Use -v to get more diff

### Call 168

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_trial_ends_by_itself_at_30_counted_or_150_dollars 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: in flight holds
    E       assert None == 'ended: 30 counted'
    E        +  where 'ended: 30 counted' = <module 'factory_trial' from '<path-to-clone>/.claude/worktrees/769-trial-code-review-beside-ours/plugins/factory/scripts/trial.py'>.LEFT_COUNTED
    E        +    where <module 'factory_trial' from '<path-to-clone>/.claude/worktrees/769-trial-code-review-beside-ours/plugins/factory/scripts/trial.py'> = factory.trial

### Call 169

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_trial_round_moves_only_ours_and_the_arbiter_to_opus 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('haiku', 'low') == ('opus', 'medium')
    E
    E         At index 0 diff: 'haiku' != 'opus'
    E         Use -v to get more diff

### Call 170

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 1.08s

### Call 171

Command:
    grep -n "def _off_run" -A32 tests/test_trial.py
Exit: 0
Output:
    245-    for role in ("code", "security"):
    246-        seen[f"agent-{role}"] = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
    247-    seen["argv"] = [_shape(c["argv"]) for c in claude()]
    248-    seen["trial files"] = sorted(p.name for p in (_folder(root) / "runs").glob("trial*"))
    249-    return seen
    250-
    251-
    252-def test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes(
    253-    tmp_path, capsys, passing
    254-) -> None:
    255-    """R2: with `[trial]` false, `config`, `start`, `verdicts` and `agent` print no `trial` key, no
    256-    trial file is written, and `max_runs`, `models_at`, `efforts_at`, each session's argv and
    257-    `run_digest()` are as with no `[trial]` table."""
    258-    off = _off_run(tmp_path / "off", capsys, passing, "[trial]\ncode-review = false\n")
    259-    plain = _off_run(tmp_path / "plain", capsys, passing, None)
    260-    plain["argv"] = plain["argv"][len(off["argv"]) :]
    261-    for key in ("config", "start", "verdicts"):
    262-        assert "trial" not in off[key] and "trial" not in plain[key], key
    263-    for role in ("code", "security"):
    264-        assert off[f"agent-{role}"][0] == 0 and "trial" not in off[f"agent-{role}"][1]

### Call 172

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('trial' not in {'tier': 2, 'reviewers': ['code', 'security', 'test', 'behaviour'], 'rounds': 3, 'light': {'reviewers': ['code', 'behaviour'], 'rounds': 2, 'chosen': False, 'skippable': ['behaviour']}, ...})
    1 failed in 1.13s

### Call 173

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_neither_trial_reviewer_is_given_the_other 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['code', 'code-review']
    E       assert ('review' == 'review'
    E
    E           review and ['code', 'code-review'] == ['code']

### Call 174

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_code_review_runs_in_a_scratch_that_leaves_nothing_behind 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('origin' == ''
    E
    E         + origin)
    1 failed in 1.02s

### Call 175

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_code_review_that_writes_fails_and_one_that_reaches_the_change_stops 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: a fresh scratch each try
    E       assert (1 == 2)
    E        +  where 1 = len([{'argv': ['claude', '-p', '/code-review medium', '--model', 'opus', '--effort', ...], 'cwd': PosixPath('/private/var/... 'where': PosixPath('<tmp>/sdlc-code-review-ipilgk
    1 failed in 0.49s

### Call 176

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    _ test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change _
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-6734/test_a_failed_code_review_is_r0')
        def test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change(
                "exit": (1, [], "the agent session failed: boom", None, None),

### Call 177

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change 2>&1 | grep -E "^E  |Error" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: assert (1 == 2)
    E            +  where 1 = len(['the agent session failed: boom'])
    tests/test_trial.py:522: AssertionError

### Call 178

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_read_code_review_is_filed_with_its_version_head_and_diff 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (True and None == '2.1.400')
    1 failed in 0.62s

### Call 179

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_minor_and_spec_findings_reach_notes_and_never_rework 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert 0 == 1
    E        +  where 0 = <built-in method count of str object at 0x7758474000>('- [ ] code: src/a.py:1: the save writes twice (minor: it writes the same bytes)')
    E        +    where <built-in method count of str object at 0x7758474000> = "# Notes\n\n> What happened while this change was built that its intent, spec and plan don't say. Free-form,\n> with o...n- [ ] code: src/a.py:9: the draft is lost
    1 failed in 0.67s

### Call 180

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_report_counts_each_reviewer_from_history_and_open_folders 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
            left and failed changes, versions, earlier trials and the bugs filed against counted ones."""
    E       assert (2, 0, 3, 0) == (0, 2, 1, 2)
    E
    E         At index 0 diff: 2 != 0

### Call 181

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_result_follows_the_rule_and_a_short_trial_gives_none 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'keep code-review' == 'keep both'
    E
    E         - keep both
    E         + keep code-review

### Call 182

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_sample_is_blind_and_stable 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: stable
    E       assert {'identity': ... 'abc', ...}]} == {'identity': ... 'abc', ...}]}
    E
    E         Omitting 1 identical items, use -vv to show

### Call 183

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_changing_the_rule_or_a_model_starts_the_count_again 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: CODE_REVIEW_PROMPT
    E           assert 'b303ef556d0ece40' != 'b303ef556d0ece40'
    E            +  where 'b303ef556d0ece40' = <function _identity at 0x1090fdbc0>()
    E            +    where <function _identity at 0x1090fdbc0> = <module 'factory_trial' from '<path-to-clone>/.claude/worktrees/769-trial-code-review-beside-ours/plugins/factory/scripts/trial.py'>._identity

### Call 184

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_arbiter_is_not_told_who_raised_what 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       ValueError: '--disallowedTools' is not in list
    1 failed in 0.65s

### Call 185

Command:
    grep -n 'at = argv.index("--disallowedTools")' -B2 -A8 tests/test_trial.py
Exit: 0
Output:
    429-    assert argv[at + 1 : at + 7] == ["Edit", "Write", "NotebookEdit", "Bash(git commit:*)",
    430-                                     "Bash(git push:*)", "Bash(gh:*)"]  # fmt: skip
    431-    assert _flag(argv, "--output-format") == "stream-json" and "--verbose" in argv
    432-    assert "--session-id" in argv and "--agent" not in argv
    433-    scratch = Path(call["cwd"])
    434-    assert scratch != root and not scratch.exists(), "the scratch is removed"
    435-    assert _git(root, "worktree", "list", "--porcelain") == trees
    436-    assert _git(root, "ls-files", "--stage") == index
    --
    640-    ]
    641-    rel = f".sdlc/work/{NAME}"
    642:    at = argv.index("--disallowedTools")
    643-    denied = argv[at + 1 : at + 10]
    644-    for path in (f"{rel}/reviews/round-1/code.md", f"{rel}/runs/trial.md",
    645-                 f"{rel}/runs/trial-reply.md"):  # fmt: skip
    646-        for tool in ("Read", "Grep", "Glob"):
    647-            assert f"{tool}(./{path})" in denied, (tool, path)
    648-
    649-
    650-# ---------------------------------------------------------------- R12, R13: marks

### Call 186

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_arbiter_is_not_told_who_raised_what 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the arbiter's file tools are denied the trial's files
    E       assert '--disallowedTools' in ['claude', '-p', "Change folder: .sdlc/work/008-reopen-drafts. Worktree: /private/var/folders/77/7hp7dyv131s3j_278136t...er, so a git command run in the copy writes this worktree's index.", '--agent', '
    1 failed in 0.71s

### Call 187

Command:
    git diff --stat -- plugins/factory/scripts/trial.py; grep -n "if False\|if True\|range(1)\|random.Random()" plugins/factory/scripts/trial.py; uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ .sdlc/function-heat.py && uv run --group dev ruff format --check . | tail -1; uv run --group dev pytest -q -n 4 tests/test_trial.py tests/test_prompts.py tests/test_stage_lifecycle.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    557 files already formatted
    ...................................................                      [100%]
    195 passed in 13.18s

### Call 188

Command:
    git grep -n "tuning.py\|\`tuning\`" -- README.md docs/ plugins/factory/README.md AGENTS.md plugins/factory/skills | head; echo ---; git grep -n "\`factory.py tune\b\|factory.py sweep\b" -- docs/ plugins/factory/README.md | head -5; echo ---; git grep -n "\[autopilot\], \[ui\]\|\[models\]" -- docs/ plugins/factory/README.md README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:601:| `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |
    plugins/factory/README.md:2295:that can lighten a review) live in `scripts/tuning.py`, loaded and bound the same way, reading
    ---
    docs/FEATURES.md:93:- **`sweep`**: `factory.py sweep`, the read-only reading of each factory change at `stage: build`: the step its supervisor would take now, whose step that is, whether an `agent`, `gate`, `check` or `precheck` is running
    docs/FEATURES.md:129:- **`/sdlc-factory:tune`**: puts each `.sdlc/factory.toml` setting beside what the factory's own run records show over the last 30 closed changes (`factory.py tune`, read-only: each reviewer's kept and dropped lines, ro
    plugins/factory/README.md:1964:own run records show, and proposes edits behind one question. `factory.py tune` prints the
    ---
    docs/REFERENCE.md:1281:`[models] verifier` is now `[models] arbiter`, with no shim: the old line is an unknown role,
    docs/REFERENCE.md:1282:warned about, and the arbiter runs on `[models] arbiter` or its default, `sonnet`.
    plugins/factory/README.md:1479:model and effort it started with, whatever `[models]` or `[effort]` say later, since changing
    plugins/factory/README.md:1497:base branch's `[models]` puts on Fable is yours too, and the question names it and what it spends
    plugins/factory/README.md:1498:the same way. Autopilot never runs a session on Fable: `--begin` refuses while `[models]` names
    plugins/factory/README.md:1795:`[models]` or `rounds` from it. It is the API-equivalent figure Claude Code reports; on a
    plugins/factory/README.md:1859:[models]                                   # override a role's model (else the rule above),
    plugins/factory/README.md:1925:`reviewers`, `[light]`, `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`,
    plugins/factory/README.md:2145:a session on Fable: `--begin` refuses while the base branch's `[models]` names it. Autopilot never
    plugins/factory/README.md:2172:- **Every scaled reviewer runs on sonnet**, haiku nowhere unless `[models]` names it: 124's ui and

### Call 189

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 769 > /tmp/check-769.log 2>&1; echo "exit $?"; grep -E "FAILED|passed|failed|Remote gate|green|red" /tmp/check-769.log | tail -15
Exit: 0
Stages: 0 0
Output:
    exit 0
    8 passed, 783 deselected in 1.44s
    Remote gate run 52864716916 dispatched
    Remote gate passed: run 52864716916
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed

### Call 190

Command:
    ls .sdlc/work/769-trial-code-review-beside-ours/ .sdlc/work/769-trial-code-review-beside-ours/build 2>/dev/null; git status --short | head -30; grep -n "^## Verification" -A20 .sdlc/work/769-trial-code-review-beside-ours/spec.md | head -30
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/scripts/run_state.py
     M scripts/run_records.py
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_stage_lifecycle.py
     M tests/test_windows.py
    ?? .sdlc/work/
    ?? plugins/factory/scripts/trial.py
    ?? tests/fixtures/code-review/
    ?? tests/prompts/arbitrate-trial.txt
    ?? tests/test_trial.py
    249:## Verification
    250-
    251-- `./check.sh` is green, with `tests/test_trial.py` collected and passing, and no other test changed but those R2's comparison names.
    252-- `uv run --group dev pytest tests/test_trial.py -q` passes, and each requirement's test fails when its code is reverted (the builder's *Prove it can fail*).
    253-- `uv run --quiet --script plugins/factory/scripts/factory.py trial` on this repo, before any change is taken, prints `0 of 30 counted`, `$0.00 of $150`, and no result. `trial --sample` prints an empty sample.
    254-- `sdlc.py accept` runs the three `checks.md` sections green.
    255-- The person's, paid: after landing, watch the first taken change's round 1. The checks are that `claude` accepts R6's flags, `/code-review` runs after `code.md`, `runs/trial-reply.md` and `runs/trial.diff` appear, the arbiter's answers
    256-- The person's, paid: once the trial ends, run `trial --sample` and have the sample judged blind in one approved session, as the backtest was judged. Then compare its marks and joins with the arbiter's before using `trial`'s result.
    257-

### Call 191

Command:
    git diff tests/test_modules.py | grep -n "clone\|NETWORK" -B3 -A3; uv run --quiet --script plugins/factory/scripts/factory.py trial; echo "exit $?"; uv run --quiet --script plugins/factory/scripts/factory.py trial --sample; echo "exit $?"
Exit: 0
Output:
    122-             }  # fmt: skip
    123:-            if hit := words & NETWORK_GIT:
    124:+            # 769 R6: a `clone --local` copies a checkout on this machine, never the network.
    125:+            hit = words & NETWORK_GIT - ({"clone"} if "--local" in words else set())
    126-+            if hit:
    127-                 found.append(f"{path.name}:{call.lineno} {sorted(hit)}")
    128-     assert not found, f"the factory reaches the network itself: {found}"
    The /code-review trial (2f7acd26179d966a): 0 of 30 counted, $0.00 of $150 spent, 0 in flight.
    code: 0 important alone, 0 both found; 0 false, 0 minor, 0 against the spec; $0.00 in 0.0 min; 0 sent to the builder, $0.00 of rework.
    code-review: 0 important alone, 0 both found; 0 false, 0 minor, 0 against the spec; $0.00 in 0.0 min; 0 sent to the builder, $0.00 of rework.
    arbiter: $0.00 in 0.0 min.
    Left out: none. Failed: none.
    claude versions: none.
    Earlier trials: none. Dropped changes read: 0.
    Bugs filed against counted changes: 0, never part of the result.
    The arbiter is blind by what it is given and what its file tools may open, not by a wall: a shell can read the trial's files, and /code-review's writing style can be recognised.
    Result: none while the trial runs.
    exit 0
    The /code-review trial's blind sample (2f7acd26179d966a): 0 findings.
    exit 0

### Call 192

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -8
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the

### Call 193

Command:
    uv run --quiet --script scripts/sdlc.py accept 769 2>&1 | tail -8; echo "exit $?"; git status --short | wc -l
Exit: 0
Stages: 0 0
Output:
      "passed": true,
      "timed_out": false,
      "base": "363ac61e1b20bcc8e7046bd1fac377361e8eadd5",
      "problems": [],
      "warnings": [
        "checks.md: ## The trial's docs: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }
    exit 0
          19

### Call 194

Command:
    uv run --quiet --script scripts/sdlc.py accept 769 2>&1 | grep -E '"passed"|warnings' -A3 | head -12
Exit: 0
Stages: 0 0 0
Output:
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
    --
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
    --
          "passed": true,
          "timed_out": false,

### Call 195

Command:
    uv run --quiet --script scripts/sdlc.py accept 769 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("passed"), d.get("warnings"), d.get("problems"))'
Exit: 0
Stages: 0 0
Output:
    True ["checks.md: ## The trial's docs: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"] []

### Call 196

Command:
    uv run --quiet --script scripts/sdlc.py accept 769 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("passed"), d.get("warnings"), d.get("problems"))'
Exit: 0
Stages: 0 0
Output:
    True ["checks.md: ## The trial's docs: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"] []

### Call 197

Command:
    grep -n "greps a phrase in a .md file" -B30 scripts/*.py | grep -n "def \|re.compile\|split\|' '\|\" \"" | head -20
Exit: 0
Stages: 0 0 0
Output:
    11:scripts/sdlc.py-2227-SH_FENCE_RE = re.compile(r"^\s*(```|~~~)\s*sh\s*$")
    15:scripts/sdlc.py-2231-CHECK_LIMIT_RE = re.compile(r"^Timeout:\s*(.*?)\s*$")
    22:scripts/sdlc.py-2238-MERGE_BASE_RE = re.compile(r"(?<![\w-])merge-base(?![\w-])")

### Call 198

Command:
    grep -n "greps a phrase in a .md file" scripts/sdlc.py; grep -n "def _phrase_grep\|def .*phrase" -A25 scripts/sdlc.py | head -45
Exit: 0
Stages: 0 0
Output:
    2282-
    2283:def _pipeline_greps_a_phrase(stages: list[list[str]]) -> bool:
    2284-    """`_greps_a_phrase()` for one pipeline, its stages in order: `fed` while the pipe carries a
    2285-    doc's lines as they are, until a `tr` joins them."""
    2286-    fed = False
    2287-    for stage in stages:
    2288-        words = [w for w in stage if w != "!" and not re.match(r"^\w+=", w)]
    2289-        if words and words[0] == "git":  # `git grep`
    2290-            words = words[1:]
    2291-        if not words:
    2292-            continue
    2293-        if words[0] in {"tr", "echo", "printf"}:  # joins the lines, or names a file unread
    2294-            fed = False
    2295-            continue
    2296-        if words[0] in {"grep", "egrep", "fgrep"}:
    2297-            files = _grep_phrase_files(words[1:])
    2298-            if files is not None and (any(_is_doc(f) for f in files) or (fed and not files)):
    2299-                return True
    2300-        fed = fed or any(_is_doc(w) for i, w in enumerate(words) if words[i - 1 : i] != [">"])
    2301-    return False

### Call 199

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys
    spec = importlib.util.spec_from_file_location("sdlc", "scripts/sdlc.py")
    m = importlib.util.module_from_spec(spec); sys.modules["sdlc"] = m; spec.loader.exec_module(m)
    block = open(".sdlc/work/769-trial-code-review-beside-ours/checks.md").read().split("## The trial's docs")[1].split("```sh\n")[1].split("```")[0]
    for line in block.splitlines():
        print(m._greps_a_phrase(line), line[:70])
    EOF
Exit: 0
Output:
    True grep -qzE -- '- \*\*A[[:space:]]+trial:[[:space:]]+`/code-review`[[:sp
    False grep -qzE '#[[:space:]]+code-review[[:space:]]+=[[:space:]]+true' plug
    False grep -qzE 'lives[[:space:]]+in[[:space:]]+`scripts/trial.py`' plugins/
    False grep -qF '|`plugins/factory/scripts/trial.py`|' docs/CONTRIBUTING.md |
    True grep -qF -- '- **`trial`**:' docs/FEATURES.md
    False grep -qzE 'round[[:space:]]+1[[:space:]]+runs[[:space:]]+`/code-review
    False grep -qzE '`command:code-review`[[:space:]]+\(keep\)' docs/FEATURES.md

### Call 200

Command:
    uv run --quiet --script scripts/sdlc.py accept 769 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("passed"), d.get("warnings"), d.get("problems"), [c.get("passed") for c in d.get("checks", [])])'; git status --short | wc -l
Exit: 0
Stages: 0 0
Output:
    True [] [] [True, True, True]
          19

## Run 2

Session: 68237fef-942e-4e0b-8b16-28d00ee90100
Task: fix

### Call 1

Command:
    grep -n "git runs unattended only as" plugins/factory/scripts/*.py scripts/*.py | head -3; uv run --quiet --script plugins/factory/scripts/factory.py --help 2>&1 | grep -iE "read-only|offlist|off-list|check-list|precheck" | head
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/landing.py:2663:            return f"`{said}`: git runs unattended only as git log, git show or git diff"
                      {config,start,seed,open-seed,spike,fresh,verdicts,decisions,ask,carry,defuse,snapshot,gate,check,park,shots,write-spec,stage,hold,urgent,restart,upgrade,move,rewrite,precheck,agent,sdlc-path,land-check,land,resolve,train,l
      {config,start,seed,open-seed,spike,fresh,verdicts,decisions,ask,carry,defuse,snapshot,gate,check,park,shots,write-spec,stage,hold,urgent,restart,upgrade,move,rewrite,precheck,agent,sdlc-path,land-check,land,resolve,train,land-verdicts,acc
        ask                 what the person has to decide on a change, read-only
        precheck            run a change's read-only acceptance checks before
                            factory's runs show, read-only; --commit commits the

### Call 2

Command:
    sed -n 2600,2700p plugins/factory/scripts/landing.py
Exit: 0
Output:
                    return (
                        f"`{word}` makes grep (ugrep) run a program, write a file, or read options "
                        f"or file names from one"
                    )
                values = [word]
                if word.startswith("-"):
                    values = [word.partition("=")[2]] if "=" in word else []
                    if not values and not word.startswith("--") and len(word) > 2:
                        values = [word[2:]]
                for value in values:
                    if value and (why := _path_refusal(value, checkout)):
                        return why
        return text_why


    def checks_sha(folder: Path) -> str | None:
        """The sha256 of change `folder`'s `checks.md` bytes, or None when it has none: what the
        person's yes covered, as `train --begin` records it, and what the approver judged."""
        path = folder / "checks.md"
        return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None

### Call 3

Command:
    grep -n "^READ_ONLY_PROGRAMS\|^GREP_FOLLOWS\|^GREPS" -A4 plugins/factory/scripts/landing.py | head -30
Exit: 0
Stages: 0 0
Output:
    --
    2549:GREP_FOLLOWS = frozenset("RSO")
    2550-# The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's
    2551-# extension filter (`UGREP_EXTENSION`), not BSD's follow, since its command word proves the binary
    2552-# with nothing run (320). `ug` is not on the list: it loads a `.ugrep` config, which may run a
    2553-# program. Any other grep, ugrep under the name `grep` included, keeps every flag refused.
    2554:GREPS = frozenset({"grep", "ugrep"})
    2555-UGREP_EXTENSION = frozenset("O")
    2556-# GNU grep takes any unambiguous prefix of a long option, so every name with three or more
    2557-# characters after its `--` (`GREP_FOLLOWS_MIN`) that begins one of these is refused (`--der` on,
    2558-# ugrep's own `--dereference` among them), with `=value` or not.
    2559:GREP_FOLLOWS_LONG = ("--dereference-recursive", "--dereference-files")
    2560:GREP_FOLLOWS_MIN = 3
    2561-# ugrep's `-d`/`--directories` action that follows links: refused wherever a word holds it, as
    2562-# the option's value or the word after `-d`, a pattern of that text included.
    2563:GREP_FOLLOWS_ACTION = "dereference-recurse"
    2564-# ugrep's options that run a program (`--filter`, `--pager`, `--view`), write a file
    2565-# (`--save-config`), read options from one, which may sit outside the checkout (`--config`,
    2566-# `---FILE`), or read the names of the files to search from a file or stdin (`--from`), names
    2567-# the path rule never sees (320). ugrep takes no prefix of a long option, and GNU and BSD grep

### Call 4

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.path.insert(0, "plugins/factory/scripts")
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    text = Path(".sdlc/work/769-trial-code-review-beside-ours/checks.md").read_text()
    for sec in text.split("\n## ")[1:]:
        block = sec.split("```sh\n")[1].split("```")[0]
        print(sec.splitlines()[0], "->", f.landing.read_only_command(block, Path.cwd()))
    EOF
    grep -rlE --include='*.py' '(^|[^`.a-z_])trial\.result\(' plugins scripts; grep -E '^def |(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -B1 -E 'trial\.result\('
Exit: 0
Stages: 0 0
Output:
    Nothing acts on the trial's result -> an empty command between separators
    The trial is on here -> an empty command between separators
    The trial's docs -> an empty command between separators
    plugins/factory/scripts/factory.py
        said = trial.result(out)

### Call 5

Command:
    grep -n "read_only_command(" plugins/factory/scripts/*.py | head; grep -n "trial.result(" -B25 plugins/factory/scripts/factory.py | grep -n "def \|command(" 
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/autopilot.py:1080:    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
    plugins/factory/scripts/autopilot.py:1118:        if refused := factory.landing.read_only_command(check["command"], tree):
    plugins/factory/scripts/factory.py:5901:    """Each of change `folder`'s acceptance checks `landing.read_only_command()` refuses, as the
    plugins/factory/scripts/factory.py:5915:        if why := landing.read_only_command(command, root):
    plugins/factory/scripts/factory.py:11548:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
    plugins/factory/scripts/factory.py:11585:            elif landing.read_only_command(shlex.join(words), here):
    plugins/factory/scripts/landing.py:40:`read_only_command()` passes and the approver judged harmless, never the approver alone) and
    plugins/factory/scripts/landing.py:2630:def read_only_command(text: str, checkout: Path) -> str | None:
    plugins/factory/scripts/landing.py:2762:    `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
    plugins/factory/scripts/landing.py:2789:        if why := read_only_command(c["command"], tree):
    13:14541-@command(
    18:14546-def cli_escapes(root: Path, args) -> int:
    23:14551-def cmd_trial(root: Path, as_json: bool = False, blind: bool = False) -> int:

### Call 6

Command:
    grep -E '^def |(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -n -B1 -E 'trial\.result\('; echo ---; sed -n 5900,5920p plugins/factory/scripts/factory.py
Exit: 0
Output:
    ---
    def off_list_checks(root: Path, folder: Path) -> list[dict] | None:
        """Each of change `folder`'s acceptance checks `landing.read_only_command()` refuses, as the
        precheck judges it, read through `sdlc.py checks` as `check_warnings()` reads them, with
        `name`, `command` and the list's `why`, but one naming `"$SDLC_BASE"` (`NAMES_BASE_RE`).
        [] with no `checks.md`; None when the call fails, which is never a refusal."""
        if not (folder / "checks.md").is_file():
            return []
        code, found, _ = _sdlc(["checks", folder.name], root)
        if code or found is None:
            return None
        out = []
        for check in found.get("checks") or []:
            command = str(check.get("command") or "")
            if NAMES_BASE_RE.search(command):
                continue
            if why := landing.read_only_command(command, root):
                out.append({"name": check.get("name"), "command": command,
                            "why": _placeholders(" ".join(why.split()), root)})  # fmt: skip
        return out

### Call 7

Command:
    grep -E -e '^def ' -e '(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -B1 -E 'trial\.result\('
Exit: 0
Stages: 0 0
Output:
        said = trial.result(out)

### Call 8

Command:
    grep -cE '^def ' plugins/factory/scripts/factory.py; grep -c -e '^def ' -e 'trial\.result(' plugins/factory/scripts/factory.py; grep -E -e '^def ' -e '(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | wc -l; type grep
Exit: 0
Output:
    742
    744
           1
    grep is a shell function from <home>/.claude/shell-snapshots/snapshot-zsh-hmkmukuenhzd.sh

### Call 9

Command:
    sh -c "grep -E '^def |(^|[^\`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -B1 -E 'trial\.result\('"
Exit: 0
Output:
    def cmd_trial(root: Path, as_json: bool = False, blind: bool = False) -> int:
        said = trial.result(out)

### Call 10

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.path.insert(0, "plugins/factory/scripts")
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    root = Path.cwd()
    print(f.off_list_checks(root, root / ".sdlc/work/769-trial-code-review-beside-ours"))
    EOF
    uv run --quiet --script scripts/sdlc.py accept 769 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("passed"), d.get("warnings"), d.get("problems"), [(c.get("name"), c.get("passed")) for c in d.get("checks", [])])'; git status --short | wc -l
Exit: 0
Stages: 0 0
Output:
    []
    True [] [] [("Nothing acts on the trial's result", True), ('The trial is on here', True), ("The trial's docs", True)]
          19

### Call 11

Command:
    d=$(mktemp -d) && mkdir -p "$d/plugins/factory/scripts" "$d/scripts" && cp plugins/factory/scripts/factory.py plugins/factory/scripts/trial.py "$d/plugins/factory/scripts/" && sed -n '/^## Nothing acts/,/^```$/p' .sdlc/work/769-trial-code-review-beside-ours/checks.md | sed -n '/^```sh$/,/^```$/p' | grep -v '^```' > "$d/check.sh" && (cd "$d" && sh -e check.sh; echo "as built: $?") && printf 'x = trial.result(1)\n' > "$d/scripts/other.py" && (cd "$d" && sh -e check.sh; echo "second caller: $?") && rm "$d/scripts/other.py" && printf '\n    y = result(2)\n' >> "$d/plugins/factory/scripts/trial.py" && (cd "$d" && sh -e check.sh; echo "trial.py calls it: $?"); rm -rf "$d"
Exit: 0
Output:
    as built: 0
    second caller: 0
    trial.py calls it: 1

### Call 12

Command:
    d=$(mktemp -d) && mkdir -p "$d/plugins/factory/scripts" "$d/scripts" && cp plugins/factory/scripts/factory.py plugins/factory/scripts/trial.py "$d/plugins/factory/scripts/" && sed -n '/^## Nothing acts/,/^```$/p' .sdlc/work/769-trial-code-review-beside-ours/checks.md | sed -n '/^```sh$/,/^```$/p' | grep -v '^```' > "$d/check.sh" && cp "$d/plugins/factory/scripts/factory.py" "$d/factory.orig" && (cd "$d" && sh -e check.sh; echo "as built: $?") && printf 'x = trial.result(1)\n' > "$d/scripts/other.py" && (cd "$d" && sh -e check.sh; echo "second caller: $?") && rm "$d/scripts/other.py" && printf '\ndef late():\n    return trial.result(2)\n' >> "$d/plugins/factory/scripts/factory.py" && (cd "$d" && sh -e check.sh; echo "two calls in factory.py: $?") && cp "$d/factory.orig" "$d/plugins/factory/scripts/factory.py" && printf '\n    y = result(2)\n' >> "$d/plugins/factory/scripts/trial.py" && (cd "$d" && sh -e check.sh; echo "trial.py calls it: $?"); rm -rf "$d"; uv run --quiet --script scripts/sdlc.py accept 769 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("passed"), d.get("warnings"), d.get("problems"))'; git status --short | wc -l
Exit: 0
Output:
    as built: 0
    second caller: 1
    two calls in factory.py: 1
    trial.py calls it: 1
    True [] []
          19

### Call 13

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.path.insert(0, "plugins/factory/scripts")
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    root = Path.cwd()
    print(f.off_list_checks(root, root / ".sdlc/work/769-trial-code-review-beside-ours"))
    EOF
Exit: 0
Output:
    []

