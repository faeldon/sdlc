# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3a80a0c3-c308-49c5-805c-c992ad5be386
Task: build

### Call 1

Command:
    ls .sdlc/work/698-workflow-tool-weighed/ && cat .sdlc/work/698-workflow-tool-weighed/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    **Steps:**

    1. Read the factory's side: `verdicts` and the step it names, `cmd_agent()`, `vouched()`,
       `child_env()` and `machine_pool.py`, then `cmd_spike()` and `skills/spike/SKILL.md`.
    2. Write the factory's half as a table, one row a part: how the factory does it, by function; what
       the tool gives; covers, partly or no; what moving it would lose. Weigh the review round on its
       own, the part nearest to what the tool does: parallel agents of a known type whose replies must
       hold to a shape.
    3. Write the spike's half. The spike already lets its session use workflows, so ask what is left
       that the tool doesn't do: the checkout, the findings filed behind one question, the recorded
       cost, the cleanup. Say too that no spike runs while the register is on GitHub issues
       (`cmd_seed()`), as in this repo now, and what a person has instead.
    4. Write cost, behaviour, availability and a verdict for each half.
    5. Set the two markers, write the README paragraph beside 624's, put any part worth moving in
       `notes.md`, and add a `checks.md` section for each marker and each verdict.
    6. Run `./check.sh`.
    ?? .sdlc/work/
    4bb6f11d Close 714-pr-landings-run-the-suite-once
    3c758e44 This repo's pull-request landings run the suite once, in CI
    fdb960b3 Close 708-pr-landing-remote-check-is-the-gate

### Call 2

Command:
    grep -n "tool:" docs/FEATURES.md | head -50; grep -n -i "workflow" plugins/factory/README.md; git log --oneline --all | grep -i "624" | head; ls .sdlc/work/
Exit: 0
Output:
    83:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated), `cli:agents` (keep), `cli:stop` (keep), `flag:--bg` (keep
    122:- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a session the person starts (with ultracode on if they choose), moved into a throwaway checkout of the base branch, `.claude/worktrees/spik
    191:  own that you start (with `claude --effort ultracode` when you want its workflows; nothing in the
    1441:`CLAUDE_CODE_DISABLE_WORKFLOWS=1`, so an ultracode setting of yours starts no workflow agents the
    2201:`CLAUDE_CODE_EFFORT_LEVEL`, and it sets `CLAUDE_CODE_DISABLE_WORKFLOWS=1`. It starts from `host_env()`, which leaves out the plugin's own virtual
    60709a67 Close 624-agent-sessions-weighed
    a887624c pr-check covers a switch from solo: the issue register, and numbers GitHub won't reuse
    62449782 File 2026-12-12-1
    49624213 A person's step a build meets doesn't end the run; it goes to the landing's checks
    624fd110 Close 069-intent-proposes-serves
    698-workflow-tool-weighed

### Call 3

Command:
    git show 60709a67 --stat; git show 60709a67^2 --stat 2>/dev/null | head -30; sed -n 1,40p docs/FEATURES.md; grep -n "unevaluated\|(keep)\|(wrap)\|(adopt)" docs/FEATURES.md | head; grep -rn "unevaluated" scripts/*.py tests/test_feature_map.py | head -20
Exit: 0
Stages: 0 0
Output:
      tiers --> docs
      passes --> nits
      passes --> docs
      impacts --> stages
      nits --> docs
    15:`command` or `agent`, the state `unevaluated`, `keep` or `wrap`. `sdlc.py retro`'s `harness`
    17:`unevaluated` one the snapshot shows (`docs/REFERENCE.md`, *Retrospectives*).
    82:- **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--worktree` (unevaluated). Specified: `guide/process.md`. Depends on: `change`.
    83:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated), `cli:agents` (keep), `cli:stop` (keep), `flag:--bg` (keep
    98:- **`/sdlc:ship`**: runs the gate, reviews the diff in its passes, writes `findings.md`, and commits the change with its folder. Overlaps: `command:code-review` (unevaluated), `command:ship` (unevaluated), `command:steward` (unevaluated)
    99:- **`/sdlc:close`**: lands a shipped change on the base branch, mirrors it to the tracker, removes its folder in a `Close` commit with its measured trailers, and cleans up. Overlaps: `command:ship` (unevaluated), `command:steward` (uneva
    120:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers chec
    122:- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a session the person starts (with ultracode on if they choose), moved into a throwaway checkout of the base branch, `.claude/worktrees/spik
    124:- **`/sdlc-factory:land`**: lands a batch of ready changes as one train: each shipped and closed in order, the gate run at the tip. Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `plugins/factory/ski
    125:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's s
    scripts/retro.py:7429:MARKER_STATES = ("unevaluated", "keep", "wrap")
    scripts/retro.py:7697:    `unevaluated` one present and not already seeded, and each `wrap` with `elsewhere`
    scripts/retro.py:7712:        if state == "unevaluated" and present and f"{built_in} against {feature}" not in seeded:
    tests/test_feature_map.py:117:    assert len(rows) == text.count("` (unevaluated)") + text.count("` (keep)") + text.count(
    tests/test_feature_map.py:123:    for bad in ("`skill:x` (unevaluated)", "`command:x` (adopted)", "command:x (keep)",

### Call 4

Command:
    P=.sdlc/work/624-agent-sessions-weighed; for f in evaluation.md checks.md notes.md build/round-1.md; do echo "=== $f"; git show c14a8c9c:$P/$f; done; sed -n 7690,7730p scripts/retro.py
Exit: 0
Output:
            row = {"feature": feature, "built_in": built_in, "state": state, "present": present}
            if state == "unevaluated" and present and f"{built_in} against {feature}" not in seeded:
                row["propose"] = f"Evaluate {built_in} against {feature}"
            overlaps.append(row)
            if state == "wrap":
                wraps.append({"feature": feature, "built_in": built_in, "present": present,
                              "elsewhere": "unmeasured"})  # fmt: skip
        return overlaps, wraps, problems


    def harness_figures(home: Path) -> tuple[dict, list[str]]:
        """(`retro()`'s `harness`, problems) (431): the newest snapshot against the one before it, the
        names that appeared and disappeared per kind, the session kinds compared between the two
        newest snapshots that have a `session`, a kind null on either side `unmeasured`; in the
        plugin's own repo, the overlap markers and wraps. Reads files alone, never runs `claude`."""
        snaps, problems = _snapshots(home)
        if not snaps:
            why = UNREADABLE_SNAPSHOTS_WHY if problems else NO_SNAPSHOT_WHY
            return {"state": "unmeasured", "why": why}, problems
        (newest_day, newest), before = snaps[-1], (snaps[-2] if len(snaps) > 1 else None)

### Call 5

Command:
    R=plugins/factory/README.md; grep -n "^#\|624" $R | head -80; sed -n 180,200p $R; sed -n 1430,1450p $R
Exit: 0
Output:
    recommends, naming why, when the approver wrote `## Reconsider the approach`, the rounds ran out,
    the run stopped as stuck or untestable, or it would be a second restart, and offers without a
    recommendation otherwise. After that yes, the person-only `factory.py fable NNN` (refused in an
    agent's session and under autopilot) records it, and only that run's new builder sessions start on
    Fable; a resumed builder never switches. Only the builder runs on Fable by your word; a role the
    base branch's `[models]` puts on Fable is yours too, and the question names it and what it spends
    the same way. Autopilot never runs a session on Fable: `--begin` refuses while `[models]` names
    it, and `agent` refuses one under autopilot.

    **Nothing of yours fans out.** Every session's environment comes from `child_env()`, which sets
    `CLAUDE_CODE_DISABLE_WORKFLOWS=1`, so an ultracode setting of yours starts no workflow agents the
    factory neither sees nor counts, and leaves out your `CLAUDE_CODE_EFFORT_LEVEL`, so the flag alone
    sets a session's effort.

    ## What it leaves in the change's folder

    ```
    .sdlc/work/NNN-slug/
      build/round-<N>.md            the builder's reports, each ending with its ## Evidence
      build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run

### Call 6

Command:
    R=plugins/factory/README.md; sed -n 1323,1370p $R
Exit: 0
Output:
    round report again from the worktree as it stands; that clean reply is filed as any build's is.
    It resumes once a round, recorded in `runs/failed-builds`: if the resumed session fails too, the
    next build starts a fresh session.

    **Why each agent is a `claude -p` of the factory's own** (624). Claude Code's background sessions
    (`claude --bg`, `claude agents`, `stop`, and a session's `SendMessage`, `ListAgents`, `TaskStop`
    and `Monitor`) were weighed against `factory.py agent`, and the factory keeps its own call. A
    background session starts and resumes one as the call does, but hands back neither the reply nor
    the `stream-json` events that the evidence, the cost and the command audit are read from, nor an
    exit to wake on. A spike on claude 2.1.352 (2026-12-27) measured it: `--bg` refuses `--print`
    (`--bg and --print conflict`), and without it takes `--output-format stream-json` silently and
    prints no stream, `claude logs` giving the terminal's screen; it ignores `--session-id` and picks
    its own, so the factory couldn't choose the id it resumes; and its `cost-state` reaches the
    transcript only once `claude stop` runs, the session sitting idle or done with a live process
    until then. On a short prompt asking for a one-word reply, in the same checkout on the same model,
    a `--bg` session read 26% more input tokens and cost 7.6% more than `claude -p`, a single sample,
    in which the working directory moved the cost more than `--bg` did. The spike's session ran in the
    directory it was started in, with no worktree of its own; `claude rm` deletes a session's worktree
    when it has one. The guards around the call (the records ledger, the `HEAD` stop, the machine's
    slots, the busy lock) have no counterpart either way.

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed/plugins/factory && F=scripts/factory.py; wc -l $F scripts/*.py | tail -1; grep -n "^def cmd_verdicts\|^def verdicts\|^def cmd_agent\|^def vouched\|^def child_env\|^def cmd_spike\|^def cmd_seed\b\|^def cmd_seed(\|^def _claude\|^def record_cost\|^def agent_hold\|^def _vouch\|^def next_step\|^def cmd_next\|^def cmd_ask\|^def cmd_sweep\|^def cmd_fresh" $F; ls skills; wc -l skills/spike/SKILL.md
Exit: 0
Output:
    7552:def child_env(cpus: int | None = None) -> dict[str, str]:
    10305:def _claude(
    10540:def _claude_version() -> tuple[int, ...] | None:
    10873:def agent_hold(
    11492:def record_cost(
    12298:def cmd_agent(
    13006:def cmd_sweep(root: Path, now: datetime | None = None) -> int:
    13234:def cmd_fresh(root: Path, ident: str) -> int:
    14497:def cmd_seed(
    16010:def cmd_spike(root: Path, seed: str, mode: str | None, discard: bool = False) -> int:
    autopilot
    build
    decide
    eval
    instruct
    land
    review
    spike
    tune
         160 skills/spike/SKILL.md

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed/plugins/factory && F=scripts/factory.py; sed -n 6260,6330p $F; echo ----; sed -n 2655,2700p $F; echo ---; sed -n 1785,1810p $F
Exit: 0
Output:
    def _patch_command(
        root: Path, base: str, check: str, base_tree: str
    ) -> tuple[str, str, str | None, dict | None]:
        """`_round_command()` for a patch round (456 R12): `round_check`, told in `ROUND_ENV` the paths
        that differ from the round's `base_tree` and the change's fork, else `check`."""
        fast = _base_command(root, base, "round_check")
        if fast is None:
            return check, "full", None, None
        fork = _git(root, "merge-base", base, "HEAD")
        _, paths = patch_round._patch_diff(root, base_tree)
        joined = "\n".join(paths or [])
        if fork is None or paths is None:
            why = "no merge base with the base branch, or no diff git could read"
        elif any("\n" in p for p in paths):
            why = "a changed path holds a newline"
        elif len(joined.encode("utf-8")) > CHANGED_MAX:
            why = f"the changed paths are longer than {CHANGED_MAX} bytes"
        else:
            return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
        return check, "full", f"ran [commands] check: {why}", None

### Call 9

Command:
    F=scripts/factory.py; sed -n 5234,5300p $F; echo ----; sed -n 5985,5996p $F; echo ---; sed -n 7552,7600p $F
Exit: 0
Output:
        return env


    def _kill_group(proc: subprocess.Popen) -> tuple | None:
        """End a timed-out host command and everything it started (458): its process group, by
        `killpg` on POSIX, by `taskkill /T` on Windows, then a bounded wait for its output, returned as
        `(stdout, stderr)`, or None when the wait ran out. A copy of `sdlc.py`'s, pinned by a test."""
        if os.name == "nt":
            with suppress(OSError, subprocess.SubprocessError):
                subprocess.run(
                    ["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True,
                    encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                    timeout=CASE_KILL_GRACE,
                )  # fmt: skip
        else:
            import signal

            with suppress(OSError):
                os.killpg(proc.pid, signal.SIGKILL)
        with suppress(OSError):

### Call 10

Command:
    F=scripts/factory.py; sed -n 12298,12360p $F; echo ----; sed -n 1,40p scripts/machine_pool.py; echo ---; sed -n 16010,16060p $F
Exit: 0
Output:
        state = _spike_state(main, seed)
        out = {"seed": seed, "state": "none", "refusals": []}
        if state is not None:
            ending = state.get("ending") or {}
            worktree, branch = _spike_names(seed)
            out.update(
                state="ending" if ending else "open", worktree=(main / worktree).as_posix(),
                worktree_stands=_spike_listed(main, seed) is not None, branch=branch,
                base=state.get("base"), started=state.get("started"), answer=ending.get("answer"),
            )  # fmt: skip
        return emit(out)


    @command(
        "spike",
        "a spike on an open seed in a throwaway checkout of the base branch: its state, or --begin, "
        "--check, --question, --end",
        arg("id", help="the register id, YYYY-MM-DD-N"),
        exclusive(
            arg("--begin", action="store_true", help="make the spike's checkout and print the brief"),

### Call 11

Command:
    F=scripts/factory.py; grep -n "^def _spike_begin\|^def _spike_end\|^def _spike_check" $F; grep -n "github\|issues\|backend" $F | sed -n 1,400p | awk -F: '$1>14497 && $1<14700 || $1>15700 && $1<16300' ; cat ../../.sdlc/config.toml | grep -n -A3 "register\|\[git\]"
Exit: 0
Stages: 0 0
Output:
    26-# can't run.
    --
    51:[git]
    52-# Nothing public names the agent (AGENTS.md): .claude/settings.json hides the harness's lines.
    53-attribution = false
    54-# Asked at setup on 2026-12-28 (local), and changed on 2026-12-30 to pr, to try landing through
    --
    68:# with no question before it. Close, the push, the main lock, the register's own code (which close
    69-# files through) and the factory's landing are where a mistake costs a host's work or history.
    70-sensitive = [
    71-  ".claude-plugin/",
    --
    79:  "scripts/register_file.py",
    80:  "scripts/register_github.py",
    81-  "plugins/factory/scripts/landing.py",
    82-  "plugins/factory/scripts/autopilot.py",
    83-  "plugins/factory/scripts/train.py",
    --
    128:[register]
    129-backend = "issues"

### Call 12

Command:
    F=scripts/factory.py; sed -n 14505,14525p $F; sed -n 14605,14625p $F; sed -n 15683,15730p $F; grep -n "register_on_issues\|issues" $F | awk -F: '$1>15600 && $1<16100'
Exit: 0
Stages: 0 0
Output:
            _spike_write_state(main, seed, state)
        if _spike_listed(main, seed) is None:
            worktree, branch = _spike_names(seed)
            tree = main / worktree
            if _git(main, "rev-parse", "--verify", "--quiet", f"refs/heads/{branch}") is None:
                made = _git(main, "worktree", "add", "-q", "-b", branch, str(tree), state["base"])
            else:
                made = _git(main, "worktree", "add", "-q", str(tree), branch)
            if made is None:
                why = (
                    f"git worktree add refused {tree.as_posix()}: remove what stands there, then rerun"
                )
                return emit({**out, "refusals": [why]}, 1)
        return emit(_spike_brief(main, seed, state, resumed))


    def _spike_check(main: Path, seed: str) -> int:
        """`--check` (R7): the base branch's `[commands] check` in the spike's checkout through
    15657:    if register_on_issues(main):
    15659:            "the register is on GitHub issues, where a seed's notes live on its issue: a spike "

### Call 13

Command:
    F=scripts/factory.py; sed -n 15650,15665p $F; sed -n 15929,15950p $F; grep -n -i "workflow\|ultracode\|EnterWorktree\|branch-figures" skills/spike/SKILL.md
Exit: 0
Output:
            return emit({**out, "refusals": [f"no spike on {seed}: nothing to end"]}, 1)
        worktree, branch = _spike_names(seed)
        tree = (main / worktree).resolve()
        if root.resolve() == tree or tree in root.resolve().parents:
            why = "run it from the main checkout: leave the spike's with ExitWorktree first"
            return emit({**out, "refusals": [why]}, 1)
        if not state.get("ending"):
            folder = spike_folder(main, seed)
            raw = folder / SPIKE_FINDINGS
            shown = folder / SPIKE_SHOWN
            digest = hashlib.sha256(raw.read_bytes() if raw.is_file() else b"").hexdigest()
            if not shown.is_file() or shown.read_text(encoding="utf-8").strip() != digest:
    3:description: Settle an open seed's question by trying, just before its spec — in this session, moved into a throwaway checkout of the base branch, it experiments (with ultracode's workflows when the person started the session with them),
    9:  - EnterWorktree
    24:This session is the spike's own. The person may have started it with `claude --effort ultracode`
    25:to use workflows; that is their choice, and nothing here turns it on. Never run a spike from the
    69:Then `EnterWorktree` with `path` set to the printed `worktree`. Read the seed's notes when they
    76:workflows as the question needs. The skill prescribes no method. Four rules hold:
    129:- `not yet, keep working`: `EnterWorktree` with the same `path`, and go back to Step 2.
    158:- Starting a session, or turning ultracode on: the person starts this one.

### Call 14

Command:
    cd <path-to-clone> && ls .sdlc/reports/ | grep harness; for f in .sdlc/reports/harness-*.json; do python3 -c "import json,sys;d=json.load(open('$f'));s=d.get('session') or {};print('$f',d.get('version'),[k for k in s], 'Workflow' in json.dumps(s))"; done 2>&1 | tail -5; claude --version
Exit: 0
Output:
    harness-2026-12-27.json
    harness-audit-2026-12-07.md
    .sdlc/reports/harness-2026-12-27.json None ['probed', 'tools', 'commands', 'agents'] True
    2.1.352 (Claude Code)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed

### Call 15

Command:
    cd <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed/plugins/factory && grep -n -i "run_in_background\|parallel\|at once\|resume\|another session\|new session\|AskUserQuestion" skills/build/SKILL.md skills/build/*.md | head -30; grep -n "^REVIEWERS\|^AGENT_TIMEOUT" ../../scripts/run_records.py; grep -n "def holds\b\|^def holds(" scripts/factory.py ../../scripts/run_records.py
Exit: 0
Output:
    skills/build/SKILL.md:270:Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each
    skills/build/SKILL.md:317:Run every `agent`, `gate` and `precheck` call below with `run_in_background`; when it exits, read
    skills/build/SKILL.md:375:     `AskUserQuestion`, one question per pending decision (up to four at once, all of one change:
    skills/build/SKILL.md:408:   - **`review`**: start every reviewer in `missing` **in one message**, so they run in parallel,
    skills/build/answers.md:11:clarified text* in `words.md` says), offer a clarified text in a second `AskUserQuestion` dialog:
    skills/build/hold.md:65:for them, with `run_in_background` and `timeout: 7200000` (a background command is otherwise stopped
    skills/build/park.md:20:  wait for the retry, with `run_in_background`, then go back to step 2.
    skills/build/seed.md:118:**For a seed, first open the change** the yes approved, with `run_in_background`, since the repo's
    skills/build/SKILL.md:9:  - AskUserQuestion
    skills/build/SKILL.md:52:by `factory.py agent` with `run_in_background`, which files the agent's reply in the change's
    skills/build/SKILL.md:182:`from` → `head`, its `undo` and any `pull` not `current`, or, when it `held`, that the run resumes `<behind>` (`behind`)
    skills/build/SKILL.md:270:Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each
    skills/build/SKILL.md:317:Run every `agent`, `gate` and `precheck` call below with `run_in_background`; when it exits, read
    skills/build/SKILL.md:375:     `AskUserQuestion`, one question per pending decision (up to four at once, all of one change:
    skills/build/SKILL.md:408:   - **`review`**: start every reviewer in `missing` **in one message**, so they run in parallel,
    skills/build/words.md:30:refers to looks like. Ask in an `AskUserQuestion` dialog whose options record either text, each
    196:REVIEWERS = ("code", "security", "test", "behaviour", "ui", "ux", "docs")
    218:REVIEWERS_RE = re.compile(r"^REVIEWERS: ?(.*?)\s*$")
    233:AGENT_TIMEOUT = 3 * 3600
    scripts/factory.py:11361:def holds(role: str, reply: str, task: str | None = None) -> bool:

### Call 16

Command:
    cd <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed && grep -n "def cmd_branch_figures" -A25 scripts/sdlc.py | head -40; grep -n "subagents" scripts/sdlc.py | head
Exit: 0
Stages: 1 0
Output:
    12645-    out = {"branch": branch, "since": since, "figures": None, "why": None}
    12646-    try:
    12647-        datetime.fromisoformat(since.replace("Z", "+00:00"))
    12648-    except ValueError:
    12649-        out["why"] = f"--since {since!r} isn't an ISO time, as 2026-12-26T01:48:00Z"
    12650-        print(json.dumps(out, indent=2, ensure_ascii=False))
    12651-        return 1
    12652-    if not load_config(root)[0]["metrics"]["transcripts"]:
    12653-        out["why"] = "metrics.transcripts is off"
    12654-    else:
    12655-        out["figures"] = metrics.branch_figures(_project_dirs(main_root(root)), branch, since)
    12656-        if out["figures"] is None:
    12657-            out["why"] = f"no transcript entry is on {branch} since {since}"
    12658-    print(json.dumps(out, indent=2, ensure_ascii=False))
    12659-    return 0
    12660-
    12661-
    12662-@command(
    12663-    "branch-figures",
    12664-    "the tokens and minutes this repo's transcripts spent on a branch since a time, as JSON; "

### Call 17

Command:
    grep -n "def branch_figures" -A30 scripts/metrics.py | head -45; grep -n "rglob\|glob(" scripts/metrics.py | head
Exit: 0
Stages: 0 0
Output:
    1851-                tokens[k] += v
    1852-
    1853-    for folder in dirs:
    1854-        for path in sorted(folder.glob("*.jsonl")):
    1855-            counted = [
    1856-                e for e in _lines(path) or []
    1857-                if e.get("gitBranch") == branch and (ts := _ts(e)) is not None and ts >= start
    1858-            ]  # fmt: skip
    1859-            if not counted:
    1860-                continue
    1861-            sessions += 1
    1862-            stamps = [_ts(e) for e in counted]
    1863-            elapsed += (stamps[-1] - stamps[0]).total_seconds()
    1864-            seen: set = set()
    1865-            started: set[str] = set()
    1090:        for path in sorted(folder.glob("*.jsonl")):
    1103:                    for sub in sorted((folder / path.stem / "subagents").glob("agent-*.jsonl")):
    1247:            for sub in sorted((folder / path.stem / "subagents").glob("agent-*.jsonl")):
    1854:        for path in sorted(folder.glob("*.jsonl")):
    1878:            for sub in sorted((folder / path.stem / "subagents").glob("agent-*.jsonl")):

### Call 18

Command:
    cd ~/.claude/projects/-Users-<term>-<term>-sdlc 2>/dev/null && f=$(grep -l '"name":"Workflow"' *.jsonl 2>/dev/null | head -1); echo "session: $f"; s=${f%.jsonl}; ls "$s" 2>/dev/null; ls "$s"/subagents 2>/dev/null | head -3; m=$(ls "$s"/subagents/*.meta.json 2>/dev/null | head -1); [ -n "$m" ] && cat "$m"; echo; ls "$s"/workflows 2>/dev/null | head
Exit: 0
Output:
    session: 0659b61c-0d4b-4ee2-8897-0fb03b70160f.jsonl
    custom-title.json
    subagents
    tool-results
    agent-a10a899771c47731a.jsonl
    agent-a10a899771c47731a.meta.json
    agent-a2b2be7b2515e0bc7.jsonl
    {"agentType":"sdlc:reviewer","isBuiltIn":false,"launchedWithDefaults":true,"description":"Fresh review of 327's diff","toolUseId":"toolu_018jACG1awQR4Z7Zg9W1wiAs","spawnDepth":1,"requestShape":"background","requestNonInteractive":true,"mode
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed

### Call 19

Command:
    cd ~/.claude/projects/-Users-<term>-<term>-sdlc && python3 - <<'EOF'
    import json,glob,os
    n=0
    for f in sorted(glob.glob('*.jsonl')):
        ids=set()
        for line in open(f,errors='replace'):
            if '"Workflow"' not in line: continue
            try: e=json.loads(line)
            except: continue
            for c in (e.get('message') or {}).get('content') or []:
                if isinstance(c,dict) and c.get('type')=='tool_use' and c.get('name')=='Workflow': ids.add(c['id'])
        if not ids: continue
        s=f[:-6]
        metas=glob.glob(s+'/**/*.meta.json',recursive=True)
        hit=[m for m in metas if json.load(open(m)).get('toolUseId') in ids]
        dirs=sorted({os.path.relpath(os.path.dirname(m),s) for m in metas})
        print(f, 'workflow calls',len(ids),'metas',len(metas),'metas naming a workflow call',len(hit),'dirs',dirs[:4])
        n+=1
        if n>=4: break
    EOF
Exit: 0
Output:
    5a12ee18-9094-4ef2-a25c-8e0943740f40.jsonl workflow calls 2 metas 5 metas naming a workflow call 0 dirs ['subagents/workflows/wf_b5ba8619-47d']
    752843da-508a-49b9-a2e2-f4622b7a3b2a.jsonl workflow calls 3 metas 18 metas naming a workflow call 0 dirs ['subagents', 'subagents/workflows/wf_803b1a9e-798', 'subagents/workflows/wf_b96f37f8-ef9', 'subagents/workflows/wf_bacb3897-e5c']
    d5ae1c33-d2ce-4077-b61c-e2726ed68c34.jsonl workflow calls 31 metas 228 metas naming a workflow call 0 dirs ['subagents', 'subagents/workflows/wf_0757ee2f-c2d', 'subagents/workflows/wf_0980e367-7ed', 'subagents/workflows/wf_0d68b32e-f2d']
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed

### Call 20

Command:
    sed -n 1866,1900p scripts/metrics.py; m=$(ls ~/.claude/projects/-Users-<term>-<term>-sdlc/5a12ee18-9094-4ef2-a25c-8e0943740f40/subagents/workflows/*/*.meta.json | head -1); cat "$m"; echo; ls $(dirname "$m") | head
Exit: 0
Output:
                            add(e["message"], inner)
        if not sessions:
            return None
        return {"sessions": sessions, "elapsed": _minutes(elapsed), "agent": _minutes(agent), **tokens}


    # ---------------------------------------------------------------- trailers


    {"agentType":"workflow-subagent","isBuiltIn":true,"description":"verify:12-23-19,12-24-6,12-24-19,12-24-25,12-25-2","workflowPhase":"Verify","spawnDepth":1,"requestShape":"foreground","requestNonInteractive":false,"model":"claude-opus-5-5",
    agent-a0e0d32ec859c4272.jsonl
    agent-a0e0d32ec859c4272.meta.json
    agent-a303e75b120798f66.jsonl
    agent-a303e75b120798f66.meta.json
    agent-a43a90c245deea8b9.jsonl
    agent-a43a90c245deea8b9.meta.json
    agent-a454a1982f5efce90.jsonl
    agent-a454a1982f5efce90.meta.json
    agent-ad747ffecf5bf76f6.jsonl
    agent-ad747ffecf5bf76f6.meta.json

### Call 21

Command:
    cd ~/.claude/projects/-Users-<term>-<term>-sdlc && grep -c "wf_b5ba8619-47d" 5a12ee18-9094-4ef2-a25c-8e0943740f40.jsonl; grep -o '"toolUseResult":{[^}]\{0,200\}wf_b5ba8619[^}]\{0,80\}' 5a12ee18-9094-4ef2-a25c-8e0943740f40.jsonl | head -2
Exit: 0
Stages: 2 0
Output:
    4
    ugrep: error: error at position 640
    f][\x80-\xbf]){0,80}
                        \___exceeds complexity limits
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed

### Call 22

Command:
    grep -n -i "\`wrap\`\|wrap:" docs/REFERENCE.md guide/process.md | head; grep -n -i "What Claude Code adds" -A25 guide/process.md | head -50
Exit: 0
Stages: 0 0
Output:
    551-skills rely on: evidence, verdict and decision lines, worktrees) and availability. It ends one of
    552-three ways. **Adopt** when the built-in passes and is available wherever hosts run: ours is
    553-removed and the minimum Claude Code version pinned. **Wrap** when it passes but availability
    554-varies: the built-in where the install's snapshot shows it present, ours as the fallback, chosen
    555-by presence and never by guessing plan or region, both paths tested, and the feature's marker set
    556-to `wrap`. **Keep** when it doesn't earn the switch: the marker set to `keep`. The retrospective
    557-revisits each wrap, and it becomes an adopt once every host's snapshot shows the built-in.
    558-
    559-## Confirm before write
    560-
    561-Every skill that writes something real drafts the exact content, shows it, asks a literal yes/no
    562-question, **waits**, and only then writes. Approval is **per-invocation, never standing**. Each one
    563-has exactly one step headed **WAIT**: one rather than zero because approval is never standing, one
    564-rather than several because a skill with two gates has an unclear boundary and the second gets
    565-skipped.
    566-
    567-A plain request is the person's consent to the step it names: asked in plain words to open a
    568-change or land one, a model may run that step without the skill. What it can skip is what the
    569-skill would have written, so the script checks what each step publishes or commits, wherever it
    570-was written, and refuses before writing anything, naming the field missing and the skill step

### Call 23

Command:
    awk 'NR<=1247 && /^def /{d=$0; n=NR} NR==1103||NR==1247{print NR": "d" @"n}' scripts/metrics.py
Exit: 0
Output:
    1103: def read_events( @1074
    1247: def read_events( @1074

### Call 24

Command:
    uv run --quiet --script scripts/sdlc.py accept 698 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
        },
        {
          "name": "The evaluation ends the spike's half with a keep verdict",
          "command": "tr -s '[:space:]' ' ' < .sdlc/work/698-workflow-tool-weighed/evaluation.md | grep -qF '## Verdict: the spike **Keep.**'",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "timed_out": false,
      "base": "4bb6f11d3fbd18dc99850864d61a47a1b10f2d25",
      "problems": [],
      "warnings": []
    }

### Call 25

Command:
    uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']]"
Exit: 0
Stages: 1 0
Output:
    False The factory entry marks the Workflow tool keep
    False The spike entry marks the Workflow tool keep
    False No Workflow marker is left unevaluated
    False The factory README says why the loop is its own and what a spike's workflow is for
    True The evaluation ends the factory's half with a keep verdict
    True The evaluation ends the spike's half with a keep verdict

### Call 26

Command:
    grep -c '`tool:Workflow` (unevaluated)' docs/FEATURES.md
Exit: 0
Output:
    2

### Call 27

Command:
    uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']]"
Exit: 0
Stages: 1 0
Output:
    True The factory entry marks the Workflow tool keep
    False The spike entry marks the Workflow tool keep
    False No Workflow marker is left unevaluated
    True The factory README says why the loop is its own and what a spike's workflow is for
    True The evaluation ends the factory's half with a keep verdict
    True The evaluation ends the spike's half with a keep verdict

### Call 28

Command:
    uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']];print('all',d['passed'],d['problems'],d['warnings'])"; uv run --group dev pytest -q tests/test_feature_map.py -n 2 2>&1 | tail -2; git grep -n "tool:Workflow\|Workflow\` tool\|unevaluated" -- README.md docs/ plugins/factory/README.md | grep -v "^docs/FEATURES.md:8[23]\|^docs/FEATURES.md:1[0-9][0-9]:" | head
Exit: 0
Stages: 0 0 0
Output:
    True The factory entry marks the Workflow tool keep
    True The spike entry marks the Workflow tool keep
    True No Workflow marker is left unevaluated
    True The factory README says why the loop is its own and what a spike's workflow is for
    True The evaluation ends the factory's half with a keep verdict
    True The evaluation ends the spike's half with a keep verdict
    all True [] []
    ...............                                                          [100%]
    15 passed in 1.99s
    docs/FEATURES.md:15:`command` or `agent`, the state `unevaluated`, `keep` or `wrap`. `sdlc.py retro`'s `harness`
    docs/FEATURES.md:17:`unevaluated` one the snapshot shows (`docs/REFERENCE.md`, *Retrospectives*).
    docs/FEATURES.md:98:- **`/sdlc:ship`**: runs the gate, reviews the diff in its passes, writes `findings.md`, and commits the change with its folder. Overlaps: `command:code-review` (unevaluated), `command:ship` (unevaluated), `command:stewa
    docs/FEATURES.md:99:- **`/sdlc:close`**: lands a shipped change on the base branch, mirrors it to the tracker, removes its folder in a `Close` commit with its measured trailers, and cleans up. Overlaps: `command:ship` (unevaluated), `comman
    docs/FEATURES.md:251:- **`overlap marker`**: an entry's clause here in the grammar this map's introduction gives, naming a Claude Code built-in that overlaps it and whether it was evaluated (`unevaluated`, `keep`, `wrap`); in the plugin's o
    docs/REFERENCE.md:3362:`Specified:` (kind `cli`, `flag`, `tool`, `command` or `agent`; state `unevaluated`, `keep` or
    docs/REFERENCE.md:3364:no such kind), and `propose: "Evaluate <kind>:<name> against <feature>"` for each `unevaluated`
    plugins/factory/README.md:1371:**Why the loop is a script of the factory's own** (698). Claude Code's `Workflow` tool, a script

### Call 29

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 698 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 4.730 tests/test_register_edits.py
    remote-gate-time 25.290 tests/test_register_github.py
    remote-gate-time 8.639 tests/test_release_lifecycle.py
    remote-gate-time 20.088 tests/test_retro_hosts.py
    remote-gate-time 0.313 tests/test_session_temp.py
    remote-gate-time 3.744 tests/test_ship_rounds.py
    remote-gate-time 3.573 tests/test_status.py
    remote-gate-time 1.596 tests/test_suite_cost.py
    remote-gate-time 6.864 tests/test_supervisor.py
    remote-gate-time 4.430 tests/test_unrun.py
    remote-gate-time 21.474 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing - assert 'up to 0.5 seconds' in ''
    Remote gate red (red at gate (2): pytest): run 52745261164

### Call 30

Command:
    uv run --group dev pytest -q "tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing" 2>&1 | tail -3; git status --short
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.09s
     M docs/FEATURES.md
     M plugins/factory/README.md
    ?? .sdlc/work/

## Run 2

Session: 3a80a0c3-c308-49c5-805c-c992ad5be386
Task: fix

### Call 1

Command:
    grep -c 'Overlaps: `tool:Workflow` (keep), `cli:agents` (keep),' docs/FEATURES.md; grep -c "\*\*Why the loop is a script of the factory's own\*\* (698)" plugins/factory/README.md
Exit: 0
Output:
    1
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed/.sdlc/work/698-workflow-tool-weighed && python3 - <<'EOF'
    import pathlib
    p=pathlib.Path('checks.md'); t=p.read_text()
    rep={
    "tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'Overlaps: `tool:Workflow` (keep), `cli:agents` (keep),'":
    "grep -qF 'Overlaps: `tool:Workflow` (keep), `cli:agents` (keep),' docs/FEATURES.md",
    "tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'where `stage: spike` serves. Overlaps: `tool:Workflow` (keep). Specified: `plugins/factory/skills/spike/SKILL.md`.'":
    "grep -qF 'where `stage: spike` serves. Overlaps: `tool:Workflow` (keep). Specified: `plugins/factory/skills/spike/SKILL.md`.' docs/FEATURES.md",
    "tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -cF '`tool:Workflow` (unevaluated)' | grep -qx 0":
    "grep -cF '`tool:Workflow` (unevaluated)' docs/FEATURES.md | grep -qx 0",
    "tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF \"**Why the loop is a script of the factory's own** (698)\"":
    "grep -qF \"**Why the loop is a script of the factory's own** (698)\" plugins/factory/README.md",
    "tr -s '[:space:]' ' ' < .sdlc/work/698-workflow-tool-weighed/evaluation.md | grep -qF \"## Verdict: the factory's loop **Keep.**\"":
    "grep -qzE \"## Verdict: the factory's loop[[:space:]]+\\*\\*Keep\\.\\*\\*\" .sdlc/work/698-workflow-tool-weighed/evaluation.md",
    "tr -s '[:space:]' ' ' < .sdlc/work/698-workflow-tool-weighed/evaluation.md | grep -qF '## Verdict: the spike **Keep.**'":
    "grep -qzE '## Verdict: the spike[[:space:]]+\\*\\*Keep\\.\\*\\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md",
    }
    for a,b in rep.items():
        assert t.count(a)==1,a; t=t.replace(a,b)
    p.write_text(t)
    EOF
    grep -n "^grep\|<" checks.md | grep -v "^[0-9]*:>" 
Exit: 0
Stages: 0 0
Output:
    18:grep -qF 'Overlaps: `tool:Workflow` (keep), `cli:agents` (keep),' docs/FEATURES.md
    26:grep -qF 'where `stage: spike` serves. Overlaps: `tool:Workflow` (keep). Specified: `plugins/factory/skills/spike/SKILL.md`.' docs/FEATURES.md
    34:grep -cF '`tool:Workflow` (unevaluated)' docs/FEATURES.md | grep -qx 0
    42:grep -qF "**Why the loop is a script of the factory's own** (698)" plugins/factory/README.md
    50:grep -qzE "## Verdict: the factory's loop[[:space:]]+\*\*Keep\.\*\*" .sdlc/work/698-workflow-tool-weighed/evaluation.md
    58:grep -qzE '## Verdict: the spike[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed && uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']];print('all',d['passed'],d['problems'],d['warnings'])"
Exit: 0
Stages: 0 0
Output:
    True The factory entry marks the Workflow tool keep
    True The spike entry marks the Workflow tool keep
    True No Workflow marker is left unevaluated
    True The factory README says why the loop is its own and what a spike's workflow is for
    True The evaluation ends the factory's half with a keep verdict
    True The evaluation ends the spike's half with a keep verdict
    all True [] ["checks.md: ## The factory entry marks the Workflow tool keep: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed/.sdlc/work/698-workflow-tool-weighed && python3 - <<'EOF'
    import pathlib
    p=pathlib.Path('checks.md'); t=p.read_text()
    S='[[:space:]]+'
    rep={
    "grep -qF 'Overlaps: `tool:Workflow` (keep), `cli:agents` (keep),' docs/FEATURES.md":
    f"grep -qzE 'Overlaps:{S}`tool:Workflow`{S}\\(keep\\),{S}`cli:agents`{S}\\(keep\\),' docs/FEATURES.md",
    "grep -qF 'where `stage: spike` serves. Overlaps: `tool:Workflow` (keep). Specified: `plugins/factory/skills/spike/SKILL.md`.' docs/FEATURES.md":
    f"grep -qzE 'serves\\.{S}Overlaps:{S}`tool:Workflow`{S}\\(keep\\)\\.{S}Specified:{S}`plugins/factory/skills/spike/SKILL\\.md`' docs/FEATURES.md",
    "grep -cF '`tool:Workflow` (unevaluated)' docs/FEATURES.md | grep -qx 0":
    f"grep -czE '`tool:Workflow`{S}\\(unevaluated\\)' docs/FEATURES.md | grep -qx 0",
    "grep -qF \"**Why the loop is a script of the factory's own** (698)\" plugins/factory/README.md":
    "grep -qzE \"\\*\\*Why"+S+"the"+S+"loop"+S+"is"+S+"a"+S+"script"+S+"of"+S+"the"+S+"factory's"+S+"own\\*\\*"+S+"\\(698\\)\" plugins/factory/README.md",
    "grep -qzE \"## Verdict: the factory's loop[[:space:]]+\\*\\*Keep\\.\\*\\*\" .sdlc/work/698-workflow-tool-weighed/evaluation.md":
    "grep -qzE \"##"+S+"Verdict:"+S+"the"+S+"factory's"+S+"loop"+S+"\\*\\*Keep\\.\\*\\*\" .sdlc/work/698-workflow-tool-weighed/evaluation.md",
    "grep -qzE '## Verdict: the spike[[:space:]]+\\*\\*Keep\\.\\*\\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md":
    f"grep -qzE '##{S}Verdict:{S}the{S}spike{S}\\*\\*Keep\\.\\*\\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md",
    }
    for a,b in rep.items():
        assert t.count(a)==1,a; t=t.replace(a,b)
    p.write_text(t)
    EOF
    cd ../../.. && grep -n "^grep" .sdlc/work/698-workflow-tool-weighed/checks.md; uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']];print('all',d['passed'],d['problems'],d['warnings'])"
Exit: 0
Stages: 0 0
Output:
    18:grep -qzE 'Overlaps:[[:space:]]+`tool:Workflow`[[:space:]]+\(keep\),[[:space:]]+`cli:agents`[[:space:]]+\(keep\),' docs/FEATURES.md
    26:grep -qzE 'serves\.[[:space:]]+Overlaps:[[:space:]]+`tool:Workflow`[[:space:]]+\(keep\)\.[[:space:]]+Specified:[[:space:]]+`plugins/factory/skills/spike/SKILL\.md`' docs/FEATURES.md
    34:grep -czE '`tool:Workflow`[[:space:]]+\(unevaluated\)' docs/FEATURES.md | grep -qx 0
    42:grep -qzE "\*\*Why[[:space:]]+the[[:space:]]+loop[[:space:]]+is[[:space:]]+a[[:space:]]+script[[:space:]]+of[[:space:]]+the[[:space:]]+factory's[[:space:]]+own\*\*[[:space:]]+\(698\)" plugins/factory/README.md
    50:grep -qzE "##[[:space:]]+Verdict:[[:space:]]+the[[:space:]]+factory's[[:space:]]+loop[[:space:]]+\*\*Keep\.\*\*" .sdlc/work/698-workflow-tool-weighed/evaluation.md
    58:grep -qzE '##[[:space:]]+Verdict:[[:space:]]+the[[:space:]]+spike[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md
    True The factory entry marks the Workflow tool keep
    True The spike entry marks the Workflow tool keep
    True No Workflow marker is left unevaluated
    True The factory README says why the loop is its own and what a spike's workflow is for
    True The evaluation ends the factory's half with a keep verdict
    True The evaluation ends the spike's half with a keep verdict
    all True [] []

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']]"
Exit: 0
Stages: 1 0
Output:
    True The factory entry marks the Workflow tool keep
    False The spike entry marks the Workflow tool keep
    False No Workflow marker is left unevaluated
    True The factory README says why the loop is its own and what a spike's workflow is for
    True The evaluation ends the factory's half with a keep verdict
    False The evaluation ends the spike's half with a keep verdict

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']];print('all',d['passed'],d['problems'],d['warnings'])"; git status --short
Exit: 0
Output:
    True The factory entry marks the Workflow tool keep
    True The spike entry marks the Workflow tool keep
    True No Workflow marker is left unevaluated
    True The factory README says why the loop is its own and what a spike's workflow is for
    True The evaluation ends the factory's half with a keep verdict
    True The evaluation ends the spike's half with a keep verdict
    all True [] []
     M docs/FEATURES.md
     M plugins/factory/README.md
    ?? .sdlc/work/

## Run 3

Session: 3a80a0c3-c308-49c5-805c-c992ad5be386
Task: fix

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/698-workflow-tool-weighed/.sdlc/work/698-workflow-tool-weighed && python3 - <<'EOF'
    import pathlib
    p=pathlib.Path('checks.md'); t=p.read_text()
    S='[[:space:]]+'
    old1=next(l for l in t.splitlines() if l.startswith('grep -qzE "\\*\\*Why'))
    old2=next(l for l in t.splitlines() if l.startswith('grep -qzE "##'))
    new1="grep -qzE '\\*\\*Why"+S+"the"+S+"loop"+S+"is"+S+"a"+S+"script"+S+"of"+S+"the"+S+"factory.s"+S+"own\\*\\*"+S+"\\(698\\)' plugins/factory/README.md"
    new2="grep -qzE '##"+S+"Verdict:"+S+"the"+S+"factory.s"+S+"loop"+S+"\\*\\*Keep\\.\\*\\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md"
    t=t.replace(old1,new1).replace(old2,new2); p.write_text(t)
    EOF
    cd ../../.. && grep -n '^grep' .sdlc/work/698-workflow-tool-weighed/checks.md | grep -c '"'; uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']];print('all',d['passed'],d['problems'],d['warnings'])"
Exit: 0
Stages: 0 0
Output:
    0
    True The factory entry marks the Workflow tool keep
    True The spike entry marks the Workflow tool keep
    True No Workflow marker is left unevaluated
    True The factory README says why the loop is its own and what a spike's workflow is for
    True The evaluation ends the factory's half with a keep verdict
    True The evaluation ends the spike's half with a keep verdict
    all True [] []

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']]"
Exit: 0
Stages: 1 0
Output:
    True The factory entry marks the Workflow tool keep
    True The spike entry marks the Workflow tool keep
    True No Workflow marker is left unevaluated
    False The factory README says why the loop is its own and what a spike's workflow is for
    False The evaluation ends the factory's half with a keep verdict
    True The evaluation ends the spike's half with a keep verdict

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py accept 698 | python3 -c "import json,sys;d=json.load(sys.stdin);[print(c['passed'],c['name']) for c in d['checks']];print('all',d['passed'],d['problems'],d['warnings'])"; git diff --stat
Exit: 0
Output:
    True The factory entry marks the Workflow tool keep
    True The spike entry marks the Workflow tool keep
    True No Workflow marker is left unevaluated
    True The factory README says why the loop is its own and what a spike's workflow is for
    True The evaluation ends the factory's half with a keep verdict
    True The evaluation ends the spike's half with a keep verdict
    all True [] []
     docs/FEATURES.md          |  4 ++--
     plugins/factory/README.md | 13 +++++++++++++
     2 files changed, 15 insertions(+), 2 deletions(-)

