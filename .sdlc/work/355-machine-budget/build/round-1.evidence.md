# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4da979a8-ef95-487b-96a3-4658c96dc6ad
Task: build

### Call 1

Command:
    ls .sdlc/work/355-machine-budget/ && cat .sdlc/work/355-machine-budget/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Verification

    - `./check.sh` passes: ruff, the format check, the suite and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto` passes. Every test named in R1 to R15 is in its output.
    - `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.
    - `uv run --quiet --script plugins/factory/scripts/factory.py config` in this checkout prints `machine` with `slots` equal to the machine's usable cores, and no warning about `gate_jobs` once `.sdlc/factory.toml` drops it.
    - `uv run --quiet --script scripts/sdlc.py vet --strict` reports no problem, and `sdlc.py release`'s dry reading lists the `gate-jobs` shim as due only at its `remove_in`.
    - The `checks.md` section *The docs name the machine budget* exits 0.
    - The person's, not a requirement's check: run three builds and a landing in parallel on one machine. Watch that the load average stays near the core count and not several times over it, that `status` lists agents and gates waiting under `G

    Boundaries:
    - **Always:** take weight before any heavy step starts, wait and never fail for want of slots, and read `[machine]` and `gate_jobs` from the base branch.
    - **Ask first:** the default share (three quarters of the pool for a gate), and holding an agent's slot for its whole session.
    - **Never:** OS-level limits, a host key per weight, a new lock name, or any change to `[park]`.

    ?? .sdlc/work/355-machine-budget/
    d9f37a6a Close 354-evidence-redact-host-patterns
    cc6ad9c5 A host can name what evidence records redact, so its own content check never ejects a change for a command the builder ran
    c02ef28b Close 352-evidence-heredoc-parts

### Call 2

Command:
    ls .sdlc/work/355-machine-budget/runs && wc -l plugins/factory/scripts/*.py scripts/sdlc.py scripts/factory_records.py && grep -n "gate_slot\|def _gate_jobs\|def cpu_share\|def child_env\|def queue_order\|def gate_queue_at\|def _take_place\|def read_ticket\|TICKET_NAME\|SLOT_WAIT\|MEMORY_POLL\|def _try_lock\|def _unlock\|gate_jobs\|def _claude\|def cmd_agent\|def cmd_check\|def cmd_gate\|def _gate_step\|def _accept_attempt\|def cmd_precheck\|def cmd_accept\|def _sdlc\b\|def _sdlc(\|def shots\|def load_config\|DEFAULTS =" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5273:# first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and
    plugins/factory/scripts/factory.py:5294:# What a slot wait past `SLOT_WAIT` parks on, with or without `[park] exit` (R12).
    plugins/factory/scripts/factory.py:5296:# What a memory wait past `SLOT_WAIT` parks on, which a landing's gate names in its `problem`
    plugins/factory/scripts/factory.py:5314:def cmd_check(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:5316:    one of the same `gate_jobs` slots while it runs, its output straight through and its exit code
    plugins/factory/scripts/factory.py:5321:    `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12)."""
    plugins/factory/scripts/factory.py:5335:        with gate_slot(root, cfg["gate_jobs"], folder.name, "normal"):
    plugins/factory/scripts/factory.py:5338:                done = _run_check(root, command, catch, cfg["gate_jobs"])
    plugins/factory/scripts/factory.py:5370:def _gate_step(root: Path, ident: str, land: bool, build: bool) -> int:
    plugins/factory/scripts/factory.py:5416:        with gate_slot(root, cfg["gate_jobs"], folder.name, level) as (slot, waited):
    plugins/factory/scripts/factory.py:5422:                done = _run_check(root, command, True, cfg["gate_jobs"], extra)
    plugins/factory/scripts/factory.py:5493:def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    plugins/factory/scripts/factory.py:6422:def _claude(
    plugins/factory/scripts/factory.py:6430:    environment is `child_env()` with the share of the base branch's `gate_jobs`, so a builder's
    plugins/factory/scripts/factory.py:6437:            env=child_env(load_config(cwd)[0]["gate_jobs"]),
    plugins/factory/scripts/factory.py:7251:def cmd_agent(
    plugins/factory/scripts/factory.py:7715:def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False) -> tuple[int, dict | None, str]:
    plugins/factory/scripts/factory.py:7986:def cmd_accept(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:8020:def _accept_attempt(
    plugins/factory/scripts/factory.py:9648:def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:

### Call 3

Command:
    sed -n 4675,5320p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return Path(common) if common else None


    def _try_lock(fd: int) -> bool:
        """Take an exclusive lock on `fd` without waiting: True when taken, False when another holds
        it. Each platform's module is imported here only, never at the top: neither exists on both."""
        if os.name == "nt":
            import errno
            import msvcrt

            os.lseek(fd, 0, os.SEEK_SET)
            try:
                msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
            except OSError as e:
                if e.errno in (errno.EACCES, getattr(errno, "EDEADLOCK", 36)):
                    return False
                raise
            return True
    ...
    </persisted-output>

### Call 4

Command:
    cd .sdlc/work/355-machine-budget/runs && cat held.md spec-questions.md; head -c 3000 spec-draft.md; cat builder.sessions
Exit: 0
Output:
    - Today's pool is `gate_jobs` lock files, `sdlc-factory-gate-<k>.lock`, in the git common dir. `gate_slot()` takes one of them, as does `sdlc.py`'s copy `_hand_slot()`.
    - The queue is the ticket files beside those locks, ordered by `queue_order()`. Its copies live in `factory_records.py`, pinned by `tests/test_gate_queue.py`.
    - `SDLC_CPUS` is `cpu_share(gate_jobs)`, the usable cores divided by `gate_jobs`. `child_env(jobs)` gives it to the check, the landing build and every agent session (`_claude()` passes `cfg["gate_jobs"]`).
    - `sdlc.py accept`, and so `precheck` and `accept`, run with no slot and no `SDLC_CPUS` of their own.
    - A UI reviewer's `shots()` runs inside `cmd_agent()`, before its session.
    - The hand gate already takes a factory slot while the factory is enabled (`cmd_gate()` in `sdlc.py`).

    R1. `[machine] slots`, in the base branch's `.sdlc/factory.toml`, sets the pool. It is read from the base branch alone, as `gate_jobs` is now. Unset, the pool is the usable cores, the count `cpu_share()` reads today, and never below 1. A va

    R2. `gate_jobs` keeps working, with the same meaning: the most gates at once. A gate's weight becomes `max(1, (slots * 3 // 4) // gate_jobs)`, so `gate_jobs = N` gates still fit side by side. When `gate_jobs` is set, `config` warns that it

    R3. A step's weight comes from one pure function, `step_weight(kind, slots, gate_jobs)`, in `factory.py`:
    - `gate` and `accept` weigh the gate weight from R2.
    - `agent` weighs 1.
    - `ui-agent` (a UI reviewer, whose hold covers its screenshot run) weighs 2.
    - Every weight is clamped to between 1 and `slots`.

    No host key sets a weight. Test: `test_step_weights_are_the_plugins`, a table over pool sizes 1, 2, 10 and 64.

    R4. Every heavy step the factory starts takes its4da979a8-ef95-487b-96a3-4658c96dc6ad

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget && sed -n 255,300p plugins/factory/scripts/factory.py && sed -n 380,420p plugins/factory/scripts/factory.py && sed -n 770,960p plugins/factory/scripts/factory.py
Exit: 0
Output:
        redaction off, or name what its own records hide."""
        return _evidence_table(_base_factory(root).get("evidence", {}))


    def _evidence_table(table: object) -> tuple[dict, list[str]]:
        """An `[evidence]` table over the defaults: `redact`, a list of regular expressions. A pattern
        that won't compile, or that matches the empty string (it would mark every gap in a record), is
        a warning naming it and is left out, the rest kept, so a bad one never stops a run part way."""
        out = {"redact": list(DEFAULTS["evidence"]["redact"])}
        if not isinstance(table, dict):
            return out, ["evidence must be a table holding redact, a list of regular expressions"]
        warnings = [f"unknown key evidence.{key}" for key in table if key != "redact"]
        patterns = table.get("redact", [])
        if not isinstance(patterns, list) or not all(isinstance(p, str) for p in patterns):
            return out, [*warnings, "evidence.redact must be a list of regular expressions"]
        for pattern in patterns:
            try:
                empty = re.compile(pattern).search("") is not None
            except re.error as e:
                warnings.append(f"evidence.redact {pattern!r} isn't a regular expression ({e}), so "

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget && sed -n 5320,5520p plugins/factory/scripts/factory.py
Exit: 0
Output:
        `check`). PASS only on exit 0, within `GATE_TIMEOUT`, with
        the tree as it found it. Writes only that file, its copy of the output holding no path of
        this machine's (`_placeholders()`): the record is committed with the change. With `land`,
        git's answers are kept for this call alone (`git_memo()`, 326)."""
        with git_memo() if land else nullcontext():
            return _gate_step(root, ident, land, build)


    @command(
        "gate",
        "run the base branch's gate on the newest build",
        arg("id"),
        arg("--land", action="store_true", help="on the change as a landing rebased it"),
        arg("--build", action="store_true", help="with --land: [commands] build, at a train's tip"),
    )
    def cli_gate(root: Path, args) -> int:
        return cmd_gate(root, args.id, args.land, args.build)


    # How often `park --wait` reads the record again, in seconds.

### Call 7

Command:
    sed -n 6415,6460p plugins/factory/scripts/factory.py && grep -n "_claude(" plugins/factory/scripts/*.py
Exit: 0
Output:
            tail = (done.stderr or done.stdout or "").strip()[-500:]
            why = f"the agent session failed: {tail or 'no reply'}"
            return done.returncode or 1, [], why, figures, calls
        return 0, replies, None, figures, calls


    def holds(role: str, reply: str, task: str | None = None) -> bool:
        """Whether a reply holds what `role` is asked to give: a reviewer's `VERDICT:` line, the
        approver's `DECISION:` line (its `CHECKS:` line for `land-checks`), the arbiter's `- KEPT:`
        or `- DROPPED:` line, the builder's `## Evidence`, or the spec-writer's draft (a bare `---`,
        its frontmatter's opening, as `split_draft()` finds it). It only picks which of a session's
        replies `agent` files, never what the reply says: `verdicts` and `land-verdicts` still read
        the file."""
        lines = reply.splitlines()
    plugins/factory/scripts/factory.py:6422:def _claude(
    plugins/factory/scripts/factory.py:7415:    # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
    plugins/factory/scripts/factory.py:7416:    code, replies, problem, figures, *streamed = _claude(argv, root)
    plugins/factory/scripts/factory.py:7429:    # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
    plugins/factory/scripts/factory.py:7580:    code, replies, problem, figures, *_ = _claude(argv, main)
    plugins/factory/scripts/factory.py:8946:    code, replies, problem, figures, *_ = _claude(argv, main)

### Call 8

Command:
    sed -n 8880,8960p plugins/factory/scripts/factory.py && sed -n 7715,7760p plugins/factory/scripts/factory.py && sed -n 7986,8110p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _before_commit(folder: Path) -> bool:
        """Whether the landing hasn't committed the change yet: it is still at `stage: test`."""
        meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        return meta.get("stage") == "test"


    def _note_line(folder: Path, line_re: re.Pattern, line: str) -> None:
        """Set `line` in `findings.md`'s note, by line: in place of the one `line_re` reads, else after
        the note's last line, before the first finding. A missing file is started from
        `FINDINGS_HEAD`."""
        path = folder / "findings.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else FINDINGS_HEAD
        lines = text.splitlines()
        end = next((i for i, ln in enumerate(lines) if ln.startswith("## ")), len(lines))
        at = next((i for i in range(end) if line_re.match(lines[i].strip())), None)
        if at is not None:
            lines[at] = line
        else:
            at = end
            while at > 0 and not lines[at - 1].strip():

### Call 9

Command:
    sed -n 1380,1560p plugins/factory/scripts/landing.py
Exit: 0
Output:
        paragraphs = [title, body]
        notes = folder / "notes.md"
        ticked = [m for line in (notes.read_text(encoding="utf-8").splitlines() if notes.is_file()
                                 else []) if (m := factory.TICKED_RE.match(line))]  # fmt: skip
        carried = [f"- {m.group(1)} → {m.group(3)}" for m in ticked if m.group(2) == "seed"]
        dropped = [f"- {m.group(1)}: {m.group(3)}" for m in ticked if m.group(2) == "dropped"]
        recover = [f"- {recover_item(subject, way)}" for subject, way in read_proposals(folder)[1]]
        retired = [f"- {n}: taken in by {folder.name}" for n in nits]
        for head, lines in (("Retired nits:", retired), ("Carried forward:", carried),
                            ("Dropped:", dropped), ("How to recover:", recover)):  # fmt: skip
            if lines:
                paragraphs.append("\n".join([head, *lines]))
        landed = f"{factory.LANDED}: by={by}"
        if persons:
            landed += f" impact={persons} proposed={proposed or 'unset'}"
        if unreviewed is None:
            paragraphs.append("No snapshot of its last review.")
            landed += " unreviewed=unknown"
        elif unreviewed:
            paragraphs.append(f"Changed since its last review: {', '.join(unreviewed)}")

### Call 10

Command:
    grep -n "_hand_slot\|_gate_jobs_at\|def cpu_share\|def gate_queue\|_take_place\|SLOT_NAME\|read_ticket\|queue_order\|SDLC_CPUS\|gate_jobs" scripts/sdlc.py scripts/factory_records.py scripts/board.py scripts/board.html 2>/dev/null | head -80; ls scripts
Exit: 0
Output:
    scripts/sdlc.py:3874:def _take_place(fds: list[int], place: int) -> tuple[int | None, int]:
    scripts/sdlc.py:3875:    """`factory.py`'s `_take_place()`: one slot when at least `place + 1` are free now, and how
    scripts/sdlc.py:3891:def _hand_slot(
    scripts/sdlc.py:3913:            fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
    scripts/sdlc.py:3920:            held, free = _take_place(fds, place)
    scripts/sdlc.py:4059:    jobs = _gate_jobs_at(home, trunk) if factory_enabled(home)[0] else None
    scripts/sdlc.py:4060:    slot = _hand_slot(home, jobs, folder.name, SLOT_WAIT) if jobs else nullcontext((None, 0.0))
    scripts/sdlc.py:4071:                    env={**host_env(), SDLC_CPUS: str(cpu_share(jobs or 1))},
    board.html
    board.py
    ci_reading.py
    closing.py
    factory_records.py
    indicators.py
    metrics.py
    retro.py
    sdlc.py
    trackers
    updates.py
    upstream.py

### Call 11

Command:
    sed -n 3440,3480p scripts/sdlc.py && sed -n 3580,3600p scripts/sdlc.py && sed -n 3770,3990p scripts/sdlc.py && sed -n 4040,4090p scripts/sdlc.py
Exit: 0
Output:
                        env={**host_env(), SDLC_CPUS: str(cpu_share(jobs or 1))},
                    )  # fmt: skip
                    code, output = done.returncode, done.stdout + done.stderr
                    exit_text = str(code)
                except subprocess.TimeoutExpired as e:
                    # A timeout's partial output is bytes even in text mode.
                    partial = [o.decode("utf-8", "replace") if isinstance(o, bytes) else o or ""
                               for o in (e.stdout, e.stderr)]  # fmt: skip
                    code, output = None, "".join(partial) + f"\ntimed out after {GATE_TIMEOUT}s"
                    exit_text = "timeout"
                except OSError as e:
                    code, output, exit_text = None, f"didn't run: {e}", "didn't run"
                seconds = round(time.monotonic() - start, 1)
                after = _hand_digests(checkout, _hand_paths(checkout, trunk)[1])
        except MemoryTimeout:
            return _refused(
                f"the machine stayed short of memory for {_wait_text(SLOT_WAIT)}: nothing was "
                "judged, run it again"
            )
        except SlotTimeout:

### Call 12

Command:
    wc -l tests/test_gate_queue.py tests/test_hand_gate.py && grep -n "^def test_\|^@pytest\|getsource\|^def \|^import\|^from" tests/test_gate_queue.py tests/test_hand_gate.py | head -150
Exit: 0
Output:
    tests/test_hand_gate.py:599:import importlib.util, sys, time
    tests/test_hand_gate.py:600:from pathlib import Path
    tests/test_hand_gate.py:611:import importlib.util, sys, time
    tests/test_hand_gate.py:612:from pathlib import Path
    tests/test_hand_gate.py:624:@pytest.fixture(autouse=True)
    tests/test_hand_gate.py:625:def _no_factory(monkeypatch) -> None:
    tests/test_hand_gate.py:631:def _factory_on(monkeypatch) -> None:
    tests/test_hand_gate.py:635:def _on_main(root: Path, factory_toml: str | None) -> None:
    tests/test_hand_gate.py:648:def _common(root: Path) -> Path:
    tests/test_hand_gate.py:652:def _hold(script: str, *args: str) -> subprocess.Popen:
    tests/test_hand_gate.py:660:def _stamp_check(root: Path, log: Path) -> None:
    tests/test_hand_gate.py:667:@pytest.mark.parametrize("jobs", [1, 2])
    tests/test_hand_gate.py:668:def test_a_hand_gate_waits_for_a_factory_gates_slot(repo, capsys, monkeypatch, tmp_path, jobs):
    tests/test_hand_gate.py:696:@pytest.mark.portable
    tests/test_hand_gate.py:697:def test_the_slot_copies_are_the_factorys() -> None:
    tests/test_hand_gate.py:722:@pytest.mark.portable
    tests/test_hand_gate.py:723:@pytest.mark.parametrize("text", UI_TABLES)
    tests/test_hand_gate.py:724:def test_the_ui_copies_are_the_factorys(repo, text) -> None:
    tests/test_hand_gate.py:739:def test_the_hand_gate_reads_gate_jobs_as_the_factory_does(repo) -> None:
    tests/test_hand_gate.py:754:def test_the_park_deadline_is_read_as_the_factory_does(repo) -> None:

### Call 13

Command:
    sed -n 590,760p tests/test_hand_gate.py && grep -n "cpu_share\|SDLC_CPUS\|_gate_jobs\|gate_jobs" tests/*.py | grep -v "^tests/test_hand_gate.py" | head -60
Exit: 0
Output:
    tests/test_factory_seed.py:1097:    command = f'printf "%s %s" "${{{name}-unset}}" "${{SDLC_CPUS-unset}}"'
    tests/test_factory_agent.py:165:def test_gate_jobs_is_read_from_the_base_branch_and_checked(tmp_path, capsys, bad) -> None:
    tests/test_factory_agent.py:169:    _on_main(root, "gate_jobs = 3\n")
    tests/test_factory_agent.py:170:    (root / ".sdlc" / "factory.toml").write_text("gate_jobs = 8\n", encoding="utf-8")
    tests/test_factory_agent.py:172:    assert cfg["gate_jobs"] == 3, "a change can't give itself more gates"
    tests/test_factory_agent.py:173:    assert any("gate_jobs is read from the base branch" in w for w in warnings), warnings
    tests/test_factory_agent.py:175:    assert out["gate_jobs"] == 3
    tests/test_factory_agent.py:176:    (root / ".sdlc" / "factory.toml").write_text("gate_jobs = 3\n", encoding="utf-8")
    tests/test_factory_agent.py:179:    _on_main(root, f"gate_jobs = {bad}\n")
    tests/test_factory_agent.py:181:    assert cfg["gate_jobs"] == 1 and any("gate_jobs must be" in w for w in warnings), warnings
    tests/test_modules.py:912:# and `claude` with the share of `gate_jobs` (one argument), the setup and the UI commands with no
    tests/test_modules.py:971:    `gate_jobs`, one argument; the setup and the UI commands pass none, so they are never given an
    tests/test_modules.py:972:    `SDLC_CPUS` of the script's."""
    tests/test_modules.py:987:    assert not unshared, f"child_env() is given jobs in {unshared}: they take no SDLC_CPUS"
    tests/test_modules.py:1412:    "SLOT_NAME", "_try_lock", "_gate_jobs_at", "FACTORY_CONFIG", "_ui_at", "_current_shots",
    tests/test_round_tests.py:1195:           "SDLC_FORK": "abc", "SDLC_CPUS": "3"}  # fmt: skip
    tests/test_round_tests.py:1227:    code, log = _run(here, {**env, "SDLC_CHANGED": "", "SDLC_FORK": "abc", "SDLC_CPUS": "2"})
    tests/test_windows.py:641:        "SDLC_CPUS": "3",
    tests/test_windows.py:646:    assert {k: out[k] for k in ("UV_CACHE_DIR", "PYTHONPATH", "SDLC_CPUS")} == {
    tests/test_windows.py:647:        "UV_CACHE_DIR": "/c", "PYTHONPATH": "/p", "SDLC_CPUS": "3"}  # fmt: skip

### Call 14

Command:
    grep -rn "gate_slot\|_hand_slot\|_take_place\|child_env(\|cpu_share\|waiting for a gate slot\|in line for a gate slot\|gate_queue\b\|\"gate_jobs\"\]\|cfg\[.gate_jobs.\]\|_run_check(" --include=*.py --include=*.md --include=*.html . | grep -v "^./.sdlc/work/\|^./.claude/" | grep -v "def \(gate_slot\|_hand_slot\|_take_place\|cpu_share\|child_env\|_run_check\)" | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 15

Command:
    git grep -n -E "gate_slot|_hand_slot|_take_place|child_env\(|cpu_share|waiting for a gate slot|in line for a gate slot|gate_queue|gate_jobs|_run_check\(" -- ':!.sdlc/work' | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Output:
       4 docs/REFERENCE.md
      10 plugins/factory/README.md
      49 plugins/factory/scripts/factory.py
       1 plugins/factory/scripts/landing.py
       1 plugins/factory/skills/build/SKILL.md
       2 scripts/board.html
       3 scripts/board.py
       2 scripts/factory_records.py
      23 scripts/sdlc.py
       5 tests/fixtures/evidence-327-behaviour.evidence.md
      11 tests/test_autopilot.py
       6 tests/test_board.py
       9 tests/test_factory_agent.py
      26 tests/test_factory_gate.py
       1 tests/test_factory_loop.py
      10 tests/test_factory_park.py
      24 tests/test_gate_queue.py
      40 tests/test_hand_gate.py
      18 tests/test_modules.py
       5 tests/test_train.py

### Call 16

Command:
    sed -n 905,995p tests/test_modules.py; sed -n 1400,1420p tests/test_modules.py; git grep -n -E "gate_slot|gate_jobs|_take_place|in line for a gate|waiting for a gate" tests/test_factory_park.py tests/test_train.py tests/test_board.py tests/test_factory_loop.py tests/test_factory_agent.py
Exit: 0
Output:
    tests/test_factory_agent.py:172:    assert cfg["gate_jobs"] == 3, "a change can't give itself more gates"
    tests/test_factory_agent.py:173:    assert any("gate_jobs is read from the base branch" in w for w in warnings), warnings
    tests/test_factory_agent.py:175:    assert out["gate_jobs"] == 3
    tests/test_factory_agent.py:176:    (root / ".sdlc" / "factory.toml").write_text("gate_jobs = 3\n", encoding="utf-8")
    tests/test_factory_agent.py:179:    _on_main(root, f"gate_jobs = {bad}\n")
    tests/test_factory_agent.py:181:    assert cfg["gate_jobs"] == 1 and any("gate_jobs must be" in w for w in warnings), warnings
    tests/test_factory_loop.py:67:        "gate_jobs": 1,
    tests/test_factory_park.py:381:def test_a_gate_slot_wait_ends(tmp_path, monkeypatch) -> None:
    tests/test_factory_park.py:382:    """R12: with every slot held, `gate_slot()` gives up at `SLOT_WAIT`, holding nothing."""
    tests/test_factory_park.py:386:    with factory.gate_slot(root, 1, "009-other") as (slot, _):
    tests/test_factory_park.py:388:        with pytest.raises(factory.SlotWaitExpired) as e, factory.gate_slot(root, 1, NAME):
    tests/test_factory_park.py:391:    with factory.gate_slot(root, 1, NAME) as (slot, _):
    tests/test_factory_park.py:401:    with factory.gate_slot(root, 1, "009-other"):
    tests/test_factory_park.py:547:    with factory.gate_slot(root, 1, NAME) as (slot, waited):
    tests/test_factory_park.py:571:    with factory.gate_slot(root, 1, "009-other") as (slot, _):
    tests/test_factory_park.py:584:    with pytest.raises(factory.SlotWaitExpired) as e, factory.gate_slot(root, 1, NAME):
    tests/test_factory_park.py:599:    with factory.gate_slot(root, 1, "009-other") as (slot, _):
    tests/test_train.py:4451:    entered `gate_slot()` is still there when the host's check starts."""
    tests/test_train.py:4456:    real_slot, real_check = factory.gate_slot, factory._run_check
    tests/test_train.py:4471:    monkeypatch.setattr(factory, "gate_slot", slot)

### Call 17

Command:
    git grep -n -E "waiting for (a gate slot|memory)|in line for|place [0-9]" tests/ | head -30; grep -n "UNSET_FOR_SDLC =" -A5 plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_gate_queue.py:473:SLOT_LINE = f"{NAME}: waiting for a gate slot (1 of 1 in use)"
    tests/test_gate_queue.py:474:MEMORY_LINE = f"{NAME}: waiting for memory (the machine reports memory pressure)"
    tests/test_gate_queue.py:508:    rf"^{NAME}: place (\d+) in line for a gate slot \((\w+); (\d+) open changes wait on it; "
    tests/test_gate_queue.py:543:    assert err[0] == f"{NAME}: waiting for a gate slot (1 of 1 in use)", err
    tests/test_gate_queue.py:546:    # Back at place 1 with the slot free, it takes the slot on that same poll: no wait to say.
    tests/test_gate_queue.py:645:    assert not any("Gate queue" in line for line in _status(root, capsys, monkeypatch))
    tests/test_hand_gate.py:685:    waiting = f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 30 minutes"
    tests/test_hand_gate.py:851:        assert "waiting for a gate slot" in line, line
    tests/test_hand_gate.py:1084:HAND_MEMORY_LINE = f"{NAME}: waiting for memory (the machine reports memory pressure), up to "
    tests/test_hand_gate.py:1259:        f"{NAME}: place {place} in line for a gate slot (normal; 1 open changes wait on it;"
    tests/test_hand_gate.py:1372:    slot_line = f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 0.5 seconds"
    tests/test_hand_gate.py:1388:        assert err[0] == slot_line and not any("memory" in line for line in err), err
    tests/test_metrics.py:840:    assert not any("permission=" in line for line in lines)
    tests/test_metrics.py:1503:    assert not any(line.startswith("Sdlc-Tool:") or "tools=" in line for line in lines)
    7630:UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV")
    7631-# What the approver proposes as the change's release impact, read by land.
    7632-# The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    7633-# person may give a change at the landing (`train --begin --impact`, 275).
    7634-IMPACTS = ("major", "minor", "patch", "none")
    7635-IMPACT_RE = re.compile(r"^\s*- IMPACT:\s*(major|minor|patch|none)\b")

### Call 18

Command:
    git grep -n -E "gate_queue|Gate queue|gateQueue" scripts/ && sed -n 1795,1860p scripts/factory_records.py && sed -n 625,667p tests/test_gate_queue.py && sed -n 100,165p tests/test_gate_queue.py
Exit: 0
Output:
        print(f"held {slot}", flush=True)
        time.sleep(float(sys.argv[3]))
        Path(sys.argv[4]).write_text(repr(time.time()), encoding="utf-8")
    """
    # A child that waits for one slot as change `argv[3]` at level `argv[4]`, with `argv[5]`
    # dependents, says when it got it, and holds it `argv[6]` seconds.
    WAIT = """\
    import importlib.util, sys, time
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    factory.gate_dependents = lambda root, change: int(sys.argv[5])
    with factory.gate_slot(Path(sys.argv[2]), 1, sys.argv[3], sys.argv[4]) as (slot, waited):
        print(f"got {sys.argv[3]} {time.time()!r}", flush=True)
        time.sleep(float(sys.argv[6]))
    """


    def _repo(tmp_path: Path) -> Path:

### Call 19

Command:
    sed -n 12128,12145p scripts/sdlc.py && sed -n 725,765p scripts/board.html && git grep -n "gate_queue" tests/test_board.py && cat .sdlc/factory.toml && head -40 .sdlc/deprecations.toml
Exit: 0
Output:
    shoot = "uvx --from playwright playwright screenshot --wait-for-selector '.col' --viewport-size '{width}, {height}' {url} {out}"

    [models]
    # A one-window trial, from the retrospective of 2026-11-20: the approver reads and decides without
    # editing, and on opus it cost $16.07 over 43 runs. One `approver` entry covers both depths. The
    # next retrospective judges it by the READY changes that escaped (a bug filed against a change the
    # approver passed) and the ESCALATEs the person found empty (answered with no change asked for):
    # no worse than this window's, and it stays; worse, and this table goes.
    approver = "sonnet"
    # The plugin's shims: code kept working for something older, and the version that removes each.
    # `release.deprecations` names this file; `/sdlc:release` refuses to cut a version that would still
    # carry one, and `/sdlc:status` lists those due. A path kept for good is not a shim and has no
    # entry here: the no-manifest drift, and whatever reads what history holds, which never migrates.
    # A RETIRED_KEYS entry is a shim, its drift note removed with the rest.
    #
    # [[shim]]
    # name = "old-flag"                       # unique
    # remove_in = "2.0.0"                     # quoted X.Y.Z: the release that no longer carries it
    # where = "scripts/sdlc.py load_config"   # where the shim is
    # test = "tests/test_sdlc.py::test_old_flag_still_reads"   # optional: the test that goes with it

### Call 20

Command:
    grep version .claude-plugin/plugin.json; sed -n 40,80p .sdlc/deprecations.toml; grep -n "def host_env" -A15 scripts/sdlc.py | head -25
Exit: 0
Output:
      "version": "1.14.1",
    847:def host_env(
    848-    env: dict[str, str] | None = None,
    849-    prefix: str | None = None,
    850-    base_prefix: str | None = None,
    851-    platform: str | None = None,
    852-) -> dict[str, str]:
    853-    """A copy of `env` (`os.environ`) for a host's command, without the plugin's own environment
    854-    (332): when this interpreter runs in a virtual environment, as `uv run --script` starts it,
    855-    every `PATH` entry inside that environment's folder (`prefix`, `sys.prefix`) and a
    856-    `VIRTUAL_ENV` naming it are left out, so a bare `python` is the person's. Everything else is
    857-    kept as it was: the other entries in their order, empty ones too, a `VIRTUAL_ENV` naming
    858-    anything else, and every other variable. Paths are compared whole, after `normpath` and
    859-    `normcase` for `platform` (`os.name`), so on Windows in any case or slash direction, and a
    860-    variable's name in any case. Every git call takes it too, through `git_env()` (333), so a
    861-    hook git fires finds the same `python`. `factory.py` and `trackers/command.py` keep copies,
    862-    pinned."""

### Call 21

Command:
    grep -n "^def \|^[A-Z_]* = " tests/factory_helpers.py | head -60 && sed -n 150,185p tests/test_factory_agent.py && sed -n 20,70p tests/test_gate_queue.py && sed -n 160,230p tests/test_gate_queue.py
Exit: 0
Output:
        child.kill()
        child.wait()


    def _first_to_get(waiters: list[subprocess.Popen]) -> str:
        got = []
        for w in waiters:
            out, err = w.communicate(timeout=60)
            assert w.returncode == 0, (out, err)
            _, change, when = out.split()
            got.append((float(when), change))
        return min(got)[1]


    def test_a_waiting_gate_leaves_a_ticket_and_takes_it_away(tmp_path, monkeypatch) -> None:
        """R1: a ticket while a gate waits, with its fields; none once it takes a slot, nor after a
        slot wait expires, a memory wait expires, or an exception."""
        root = _repo(tmp_path)
        holder = _holder(root, tmp_path)
        try:

### Call 22

Command:
    grep -n "gate_jobs" plugins/factory/scripts/*.py plugins/factory/skills/build/SKILL.md scripts/board.py; sed -n 253,266p tests/factory_helpers.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5335:        with gate_slot(root, cfg["gate_jobs"], folder.name, "normal"):
    plugins/factory/scripts/factory.py:5338:                done = _run_check(root, command, catch, cfg["gate_jobs"])
    plugins/factory/scripts/factory.py:5416:        with gate_slot(root, cfg["gate_jobs"], folder.name, level) as (slot, waited):
    plugins/factory/scripts/factory.py:5422:                done = _run_check(root, command, True, cfg["gate_jobs"], extra)
    plugins/factory/scripts/factory.py:6430:    environment is `child_env()` with the share of the base branch's `gate_jobs`, so a builder's
    plugins/factory/scripts/factory.py:6437:            env=child_env(load_config(cwd)[0]["gate_jobs"]),
    def _on_main(root: Path, factory_toml: str) -> None:
        """Commit `factory_toml` as the base branch's `.sdlc/factory.toml`, back on the change after."""
        _git(root, "checkout", "-q", "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "factory")
        _git(root, "checkout", "-q", NAME)


    # ---------------------------------------------------------------- the gate


    def _gate_config(root: Path, command: str, extra: str = "") -> None:

### Call 23

Command:
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_bad_machine_slots_warns_and_keeps_the_default[-2]
    FAILED tests/test_machine.py::test_a_bad_machine_slots_warns_and_keeps_the_default[true]
    FAILED tests/test_machine.py::test_a_bad_machine_slots_warns_and_keeps_the_default["8"]
    FAILED tests/test_machine.py::test_a_bad_machine_slots_warns_and_keeps_the_default[2.5]
    FAILED tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read - A...
    FAILED tests/test_machine.py::test_gate_jobs_has_a_deprecation_entry - StopIt...
    FAILED tests/test_machine.py::test_step_weights_are_the_plugins[1-1-1-1-1] - ...
    FAILED tests/test_machine.py::test_step_weights_are_the_plugins[1-2-1-1-1] - ...
    FAILED tests/test_machine.py::test_step_weights_are_the_plugins[2-1-1-1-2] - ...
    FAILED tests/test_machine.py::test_step_weights_are_the_plugins[2-2-1-1-2] - ...
    FAILED tests/test_machine.py::test_step_weights_are_the_plugins[10-1-7-1-2]
    FAILED tests/test_machine.py::test_step_weights_are_the_plugins[10-2-3-1-2]
    FAILED tests/test_machine.py::test_step_weights_are_the_plugins[64-1-48-1-2]
    FAILED tests/test_machine.py::test_step_weights_are_the_plugins[64-2-24-1-2]
    17 failed in 25.32s

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    # The most `factory.py gate` runs at once across every worktree of the repo: one by default,
        # so parallel runs' gates never fight each other for every core.
        "gate_jobs": 1,
    '''
    new = '''    # The machine's budget (355), the base branch's alone (`_machine()`): `slots`, the pool every
        # heavy step takes its weight from (`step_weight()`). Unset, the usable cores.
        "machine": {"slots": None},
        # The most `factory.py gate` runs at once, inside the pool: one by default. Deprecated in
        # favour of `[machine] slots` (`.sdlc/deprecations.toml`'s `gate-jobs`), still read.
        "gate_jobs": 1,
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''    cfg["gate_jobs"], jobs_warnings = _gate_jobs(root)
        warnings += jobs_warnings
    '''
    new = '''    cfg["gate_jobs"], jobs_warnings = _gate_jobs(root)
        warnings += jobs_warnings
        cfg["machine"], machine_warnings = _machine(root, cfg["gate_jobs"])
        warnings += machine_warnings
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''    if "park" in data and data.get("park") != _base_factory(root).get("park"):'''
    new = '''    if "machine" in data and data.get("machine") != _base_factory(root).get("machine"):
            warnings.append(
                f"machine is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
                "[machine] applies once it lands"
            )
        if "park" in data and data.get("park") != _base_factory(root).get("park"):'''
    assert old in s
    s = s.replace(old, new)
    old = '''def _evidence(root: Path) -> tuple[dict, list[str]]:'''
    new = '''def _machine(root: Path, gate_jobs: int) -> tuple[dict, list[str]]:
        """The machine's budget as the base branch holds it (355 R1, R2): `machine_of()` its
        `[machine] slots`, else the usable cores, with `gate_jobs`, read by `_gate_jobs()`. A change
        can't give its own steps more of the machine. A bad value or key is a warning that leaves the
        default; a `gate_jobs` the base branch sets is warned of as deprecated."""
        base = _base_factory(root)
        table, warnings = base.get("machine", {}), []
        slots = None
        if not isinstance(table, dict):
            warnings.append("machine must be a table holding slots, a whole number of 1 or more")
            table = {}
        warnings += [f"unknown key machine.{key}" for key in table if key not in DEFAULTS["machine"]]
        if "slots" in table:
            value = table["slots"]
            if isinstance(value, int) and not isinstance(value, bool) and value >= 1:
                slots = value
            else:
                warnings.append(
                    "machine.slots must be a whole number of 1 or more, so the usable cores run"
                )
        if "gate_jobs" in base:
            warnings.append(
                "gate_jobs is deprecated: [machine] slots sets the machine's budget, and a gate's "
                "weight in it is the plugin's; gate_jobs still bounds the gates at once"
            )
        return machine_of(slots or usable_cores(), gate_jobs), warnings


    def machine_of(slots: int, gate_jobs: int = 1) -> dict:
        """The machine's budget a step reads: `slots`, `gate_jobs` and a gate's weight in the pool."""
        slots = max(1, slots)
        return {"slots": slots, "gate_jobs": gate_jobs,
                "gate_weight": step_weight("gate", slots, gate_jobs)}  # fmt: skip


    # What a gate (or an accept) weighs: three quarters of the pool, shared by `gate_jobs` (355 R2).
    GATE_SHARE = (3, 4)
    STEP_KINDS = ("gate", "accept", "agent", "ui-agent")


    def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
        """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
        pool's `GATE_SHARE` divided by `gate_jobs`, an agent session 1, a UI reviewer's (whose hold
        covers its screenshots) 2; each between 1 and `slots`. The plugin's alone: no host key sets
        one. Pure; `factory_records.py` keeps a copy, pinned."""
        if kind in ("gate", "accept"):
            weight = max(1, (slots * GATE_SHARE[0] // GATE_SHARE[1]) // max(1, gate_jobs))
        elif kind == "agent":
            weight = 1
        elif kind == "ui-agent":
            weight = 2
        else:
            raise ValueError(f"no weight for a step of kind {kind!r}: one of {', '.join(STEP_KINDS)}")
        return max(1, min(weight, slots))


    def _evidence(root: Path) -> tuple[dict, list[str]]:'''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''def cpu_share(jobs: int) -> int:
        """The usable cores divided by `jobs`, rounded down, never below 1: `process_cpu_count()` where
        Python has it (affinity and limits), else the affinity's size where the platform has one, else
        `cpu_count()`, else 1."""
        count = getattr(os, "process_cpu_count", None)
        cores = count() if count else None
        if not cores and hasattr(os, "sched_getaffinity"):
            cores = len(os.sched_getaffinity(0))
        cores = cores or os.cpu_count() or 1
        return max(1, cores // max(1, jobs))
    '''
    new = '''def usable_cores() -> int:
        """The cores this process may use: `process_cpu_count()` where Python has it (affinity and
        limits), else the affinity's size where the platform has one, else `cpu_count()`, else 1."""
        count = getattr(os, "process_cpu_count", None)
        cores = count() if count else None
        if not cores and hasattr(os, "sched_getaffinity"):
            cores = len(os.sched_getaffinity(0))
        return cores or os.cpu_count() or 1


    def cpu_share(jobs: int) -> int:
        """The usable cores divided by `jobs`, rounded down, never below 1."""
        return max(1, usable_cores() // max(1, jobs))
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    tail -5 .sdlc/deprecations.toml && cat >> .sdlc/deprecations.toml <<'EOF'

    [[shim]]
    name = "gate-jobs"
    remove_in = "2.0.0"
    where = "plugins/factory/scripts/factory.py _gate_jobs, _machine; scripts/sdlc.py _machine_at"
    test = "tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read"
    EOF
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | tail -5
Exit: 0
Output:
    # [[shim]]
    # name = "old-flag"                       # unique
    # remove_in = "2.0.0"                     # quoted X.Y.Z: the release that no longer carries it
    # where = "scripts/sdlc.py load_config"   # where the shim is
    # test = "tests/test_sdlc.py::test_old_flag_still_reads"   # optional: the test that goes with it

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_machine_slots_are_read_from_the_base_branch
    1 failed, 16 passed in 1.14s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_machine.py -k base_branch 2>&1 | grep -E "Error|error:|stderr" | head
Exit: 0
Output:
    kwargs = {'text': True, 'stdout': -1, 'stderr': -1}
            stderr. By default, stdout and stderr are not captured, and those attributes
            will be None. Pass stdout=PIPE and/or stderr=PIPE in order to capture them,
            CalledProcessError. The CalledProcessError object will have the return code
            in the returncode attribute, and output & stderr attributes if those streams
            be bytes, and the stdout and stderr will be bytes. If in text mode, any
            "input" should be a string, and stdout and stderr will be strings decoded
                    raise ValueError('stdin and input arguments may not both be used.')
                if kwargs.get('stdout') is not None or kwargs.get('stderr') is not None:
                    raise ValueError('stdout and stderr arguments may not be used '

### Call 27

Command:
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_machine_slots_are_read_from_the_base_branch
    1 failed, 16 passed in 1.00s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_machine.py -k base_branch 2>&1 | grep -E "^E |test_machine.py:[0-9]+" | head
Exit: 0
Output:
    tests/test_machine.py:40:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-318/test_machine_slots_are_read_fr0/repo/.sdlc/factory.toml'

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    s=s.replace('''    _on_main(root, "[machine]\\nslots = 6\\ncores = 2\\n")
        (root / ".sdlc" / "factory.toml").unlink()
    ''','''    _on_main(root, "[machine]\\nslots = 6\\ncores = 2\\n")
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | tail -2
Exit: 0
Output:
    .................                                                        [100%]
    17 passed in 0.90s

### Call 30

Command:
    sed -n 266,300p tests/factory_helpers.py && sed -n 1190,1260p tests/test_factory_gate.py && sed -n 376,410p tests/test_factory_park.py && git grep -n "no gate slot came free\|came free" tests/ | head
Exit: 0
Output:
    def test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1(tmp_path, capfd, monkeypatch) -> None:
        """R12: a gate past `SLOT_WAIT` records no attempt and parks on `gate slot`, with no `[park]`
        set at all; a check past it exits 1 and says so."""
        root = _busy_change(tmp_path, "true", park="")
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
        _at(monkeypatch, T0)
        with factory.gate_slot(root, 1, "009-other"):
            capfd.readouterr()
            code = factory.cmd_gate(root, "008")
            out = json.loads(capfd.readouterr().out)
            assert code == 1 and out["verdict"] == "BUSY", out
            assert (out["parked"]["resource"], out["parked"]["holder"]) == ("gate slot", "another gate")
            assert not _gate_file(root).exists() and _parked(root).is_file()
            capfd.readouterr()
            assert factory.cmd_check(root, "008") == 1
            err = capfd.readouterr().err
    tests/test_factory_park.py:411:        assert "no gate slot came free" in err and "didn't run" in err, err
    tests/test_factory_park.py:597:    assert "no memory came free in" in err and "so the check didn't run" in err, err
    tests/test_hand_gate.py:788:        "no gate slot came free in 0.5 seconds (1 of 1 in use): nothing was judged, run it again"

### Call 31

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- R13: the ticket's two fields

    RECORDS = _load("factory_records_machine", ROOT / "scripts" / "factory_records.py")
    OLD_TICKET = '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12}'


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    def test_a_ticket_without_a_weight_reads_as_one_gate_slot(mod) -> None:
        """R13: an older writer's ticket is one gate slot; a new one reads its kind and weight."""
        assert mod.read_ticket(OLD_TICKET) == {
            "change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12,
            "kind": "gate", "weight": 1,
        }  # fmt: skip
        new = OLD_TICKET[:-1] + ', "kind": "agent", "weight": 2}'
        assert (mod.read_ticket(new)["kind"], mod.read_ticket(new)["weight"]) == ("agent", 2)


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    @pytest.mark.parametrize(
        "extra",
        ['"weight": 0', '"weight": -1', '"weight": true', '"weight": 1.5', '"weight": "2"',
         '"kind": "build"', '"kind": 3', '"kind": "ui-agent"'],
    )  # fmt: skip
    def test_a_ticket_with_a_bad_weight_is_refused(mod, extra) -> None:
        """R13: a bad kind or weight reads as no ticket, as any other bad field does."""
        assert mod.read_ticket(OLD_TICKET[:-1] + f", {extra}}}") is None


    # ---------------------------------------------------------------- R5, R6: which slots a step takes


    def _t(token: <redacted>, kind: str, weight: int) -> dict:
        return {"token": <redacted>, "change": f"00{token}-x", "kind": kind, "weight": weight}


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    def test_a_heavy_step_is_not_starved_by_light_ones(mod) -> None:
        """R5: a gate ahead needing more than is free claims what it may take, so an agent behind it
        gets nothing until the gate has started; with the gate gone, the agent starts."""
        queue = [_t("g", "gate", 7), _t("a", "agent", 1)]
        # A pool of 10, a gate weighing 7: three slots free, all of them a gate's to take.
        free = {7, 8, 9}
        assert mod.take_plan(queue, "a", free, 10, 1) is None
        assert mod.take_plan(queue, "g", free, 10, 1) is None
        assert mod.take_plan(queue[1:], "a", free, 10, 1) == [9], "agents take from the top"
        assert mod.take_plan(queue, "g", set(range(10)), 10, 1) == list(range(7))


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    def test_a_step_does_not_wait_behind_one_that_cannot_start(mod) -> None:
        """R5: an agent ahead whose room is full claims nothing, so a gate behind it starts on the
        slots below the agents' room."""
        # A pool of 10: the gate weighs 7, the agents' room is slots 6 to 9, all held.
        queue = [_t("a", "agent", 1), _t("g", "gate", 7)]
        free = set(range(7))
        assert mod.take_plan(queue, "g", free, 10, 1) is None, "slot 6 is the agent's to take"
        assert mod.take_plan(queue, "g", set(range(6)) | {5}, 10, 1) is None
        free = set(range(6))
        assert mod.take_plan(queue, "g", free | {6}, 10, 1) is None
        queue = [_t("a", "agent", 1), _t("g", "gate", 6)]
        assert mod.take_plan(queue, "g", free, 10, 1) == list(range(6))


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    def test_a_nested_check_counts_only_what_could_start(mod) -> None:
        """A check inside an agent (`strict`) leaves out a ticket ahead whose whole weight doesn't fit
        now: never a deadlock behind a gate that waits on the agent running it."""
        queue = [_t("g", "gate", 7), _t("c", "gate", 6)]
        free = set(range(6))
        assert mod.take_plan(queue, "c", free, 10, 1) is None
        assert mod.take_plan(queue, "c", free, 10, 1, strict=True) == list(range(6))


    @pytest.mark.portable
    @pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (2, 1), (4, 1), (10, 1), (10, 2), (64, 3)])
    def test_the_slot_ranges_keep_room_for_a_check(slots, jobs) -> None:
        """R2, R6: a gate locks only the slots `gate_jobs` gates fill; agents only the top
        `slots - gate_weight + 1`; so with every agent's slot held, a check inside one (needing the
        gate's weight less one) still finds its slots below them."""
        gate = factory.step_weight("gate", slots, jobs)
        gates = factory.slot_range("gate", slots, jobs)
        agents = factory.slot_range("agent", slots, jobs)
        assert len(gates) == min(slots, gate * jobs) and gates.start == 0
        assert len(agents) == slots - gate + 1 and agents.stop == slots
        below = [k for k in gates if k not in agents]
        assert len(below) >= gate - 1
        assert factory.slot_range("accept", slots, jobs) == range(slots)
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    s=s.replace('''import tomllib

    import pytest
    from factory_helpers import ROOT, _change, _on_main, factory
    ''','''import importlib.util
    import tomllib
    from pathlib import Path

    import pytest
    from factory_helpers import ROOT, _change, _on_main, factory


    def _load(name: str, path: Path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    ''')
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    old='''    queue = [_t("g", "gate", 7), _t("a", "agent", 1)]
        # A pool of 10, a gate weighing 7: three slots free, all of them a gate's to take.
        free = {7, 8, 9}
        assert mod.take_plan(queue, "a", free, 10, 1) is None
        assert mod.take_plan(queue, "g", free, 10, 1) is None
        assert mod.take_plan(queue[1:], "a", free, 10, 1) == [9], "agents take from the top"
        assert mod.take_plan(queue, "g", set(range(10)), 10, 1) == list(range(7))
    '''
    new='''    # A pool of 10, a gate weighing 7 on slots 0 to 6, the agents' room 6 to 9: three free.
        queue = [_t("g", "gate", 7), _t("a", "agent", 1)]
        free = {4, 5, 6}
        assert mod.take_plan(queue, "a", free, 10, 1) is None, "slot 6 is the gate's, ahead"
        assert mod.take_plan(queue, "g", free, 10, 1) is None
        assert mod.take_plan(queue[1:], "a", free, 10, 1) == [6]
        assert mod.take_plan(queue, "g", set(range(10)), 10, 1) == list(range(7))
        # An accept may take any slot, so it holds back agents anywhere in the pool.
        queue = [_t("c", "accept", 7), _t("a", "agent", 1)]
        assert mod.take_plan(queue, "a", {7, 8, 9}, 10, 1) is None
        assert mod.take_plan(queue[1:], "a", {7, 8, 9}, 10, 1) == [9], "agents take from the top"
    '''
    assert old in s
    s=s.replace(old,new); p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old[:80])
        s = s.replace(old, new)

    rep('''# Each of `gate_jobs` slots is a lock on a file of its own in the git common dir, which every
    # worktree shares and no `git status` shows; never `sdlc.py`'s `sdlc.lock`, which `new` claims
    # numbers under. A lock held on an open descriptor, never a file whose existence is the lock, so
    # the OS frees it when its gate ends, however it ends. The files stay. `sdlc.py gate`, the gate
    # run by hand, takes the same slots through copies of these, pinned by `tests/test_hand_gate.py`.''',
    '''# The machine's pool (355): each of `[machine] slots` is a lock on a file of its own in the git
    # common dir, which every worktree shares and no `git status` shows; never `sdlc.py`'s
    # `sdlc.lock`, which `new` claims numbers under. A lock held on an open descriptor, never a file
    # whose existence is the lock, so the OS frees it when its step ends, however it ends. The files
    # stay, under the names `gate_jobs` slots had, so a process of the older version shares the pool.
    # `sdlc.py gate`, the gate run by hand, takes the same slots through copies of these, pinned by
    # `tests/test_hand_gate.py`.''')

    rep('''# The queue for the slots (309). A gate that waits leaves a ticket beside the slot locks: its
    # content in `TICKET_NAME` (change, level, dependents, pid, since) and its liveness in''',
    '''# The queue for the slots (309). A step that waits leaves a ticket beside the slot locks: its
    # content in `TICKET_NAME` (change, level, dependents, pid, since, and its `kind` and `weight`, the
    # slots it waits to take, 355 R13) and its liveness in''')

    rep('''QUEUE_LEVELS = ("land", "urgent", "normal")


    def read_ticket(text: str) -> dict | None:
        """A ticket's fields from its JSON, or None for one that won't read: `change` a string,
        `level` `land` or `normal`, `dependents` and `pid` whole numbers, `dependents` never below 0,
        and `since` a number of seconds."""''',
    '''QUEUE_LEVELS = ("land", "urgent", "normal")
    # What a ticket waits for: a UI reviewer's is an `agent` ticket, its weight 2.
    TICKET_KINDS = ("gate", "accept", "agent")


    def read_ticket(text: str) -> dict | None:
        """A ticket's fields from its JSON, or None for one that won't read: `change` a string,
        `level` `land` or `normal`, `dependents` and `pid` whole numbers, `dependents` never below 0,
        `since` a number of seconds, `kind` one of `TICKET_KINDS` and `weight` a whole number of 1 or
        more; a ticket without the last two, an older writer's, is `kind: gate` with `weight: 1`."""''')

    rep('''    whole = [data.get(k) for k in ("dependents", "pid")]
        if (
            not isinstance(data.get("change"), str)
            or data.get("level") not in ("land", "normal")
            or any(isinstance(v, bool) or not isinstance(v, int) for v in whole)
            or data["dependents"] < 0
            or isinstance(data.get("since"), bool)
            or not isinstance(data.get("since"), int | float)
        ):
            return None
        return {k: data[k] for k in ("change", "level", "dependents", "pid", "since")}


    def read_urgent(text: str) -> set[str]:
        """The changes `URGENT_FILE` marks urgent: the keys of its `changes` object. A file that
        won't read marks none: never an error a gate stops on."""''',
    '''    data = {"kind": "gate", "weight": 1, **data}
        whole = [data.get(k) for k in ("dependents", "pid", "weight")]
        if (
            not isinstance(data.get("change"), str)
            or data.get("level") not in ("land", "normal")
            or any(isinstance(v, bool) or not isinstance(v, int) for v in whole)
            or data["dependents"] < 0
            or data["weight"] < 1
            or data["kind"] not in TICKET_KINDS
            or isinstance(data.get("since"), bool)
            or not isinstance(data.get("since"), int | float)
        ):
            return None
        return {k: data[k] for k in ("change", "level", "dependents", "pid", "since", "kind", "weight")}


    def read_urgent(text: str) -> set[str]:
        """The changes `URGENT_FILE` marks urgent: the keys of its `changes` object. A file that
        won't read marks none: never an error a gate stops on."""''')

    # take_plan & slot_range after queue_order
    rep('''def gate_dependents(root: Path, change: str) -> int:''',
    '''def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
        """The slots a ticket of `kind` may lock in a pool of `slots` (355 R2, R6): a gate only the
        first `gate_jobs` gates' worth, so one more never fits; an agent only the top `slots -
        gate_weight + 1`, so a check inside one always finds the rest; an accept any. Pure;
        `factory_records.py` keeps a copy, pinned."""
        gate = step_weight("gate", slots, gate_jobs)
        if kind == "gate":
            return range(0, min(slots, gate * max(1, gate_jobs)))
        if kind == "agent":
            return range(gate - 1, slots)
        return range(0, slots)


    def take_plan(
        queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    ) -> list[int] | None:
        """The slots ticket `mine` takes now, or None while it waits (355 R5): `queue` in
        `queue_order()`'s order, each ticket with its `kind` and `weight`; `free`, the slots free now.
        Each ticket ahead claims, from the free slots it may take (`slot_range()`), as many as its
        weight, so a light step behind never starves a heavy one; one that may take none of them
        claims nothing, so no step waits behind one that couldn't start. With `strict`, a check
        inside an agent's session, a ticket ahead claims only when its whole weight fits now: the
        agent waiting on the check holds slots a gate ahead may wait for. Gates and accepts take the
        lowest slots, agents the highest. Pure; `factory_records.py` keeps a copy, pinned."""
        left = set(free)
        for ticket in queue:
            span = slot_range(ticket["kind"], slots, gate_jobs)
            order = reversed(span) if ticket["kind"] == "agent" else span
            avail = [k for k in order if k in left]
            if ticket["token"] == mine:
                return avail[: ticket["weight"]] if len(avail) >= ticket["weight"] else None
            if strict and len(avail) < ticket["weight"]:
                continue
            left -= set(avail[: ticket["weight"]])
        return None


    def gate_dependents(root: Path, change: str) -> int:''')

    rep('''def _take_ticket(where: Path, change: str, level: str, dependents: int) -> tuple[str, int]:
        """Put a ticket in line: its lock taken first, then its content written, so a ticket is never
        readable without a live holder. Returns its token and the lock's descriptor."""
        token = <redacted>
        fd = os.open(where / TICKET_LOCK.format(token), os.O_RDWR | os.O_CREAT, 0o644)
        try:
            _try_lock(fd)
            ticket = {"change": change, "level": level, "dependents": dependents,
                      "pid": os.getpid(), "since": time.time()}  # fmt: skip''',
    '''def _take_ticket(
        where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1
    ) -> tuple[str, int]:
        """Put a ticket in line: its lock taken first, then its content written, so a ticket is never
        readable without a live holder. Returns its token and the lock's descriptor."""
        token = <redacted>
        fd = os.open(where / TICKET_LOCK.format(token), os.O_RDWR | os.O_CREAT, 0o644)
        try:
            _try_lock(fd)
            ticket = {"change": change, "level": level, "dependents": dependents,
                      "pid": os.getpid(), "since": time.time(), "kind": kind, "weight": weight}  # fmt: skip''')
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    start = s.index("class SlotWaitExpired(Exception):")
    end = s.index("# The machine's share the check, the build and each agent session are given (237)")
    new = '''class SlotWaitExpired(Exception):
        """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
        seconds, and `what`, the slots it waited for (`_slots_text()`)."""

        def __init__(self, waited: float, what: str = "a gate slot") -> None:
            super().__init__(f"no {what} came free in {waited:g}s")
            self.waited = waited


    class MemoryWaitExpired(SlotWaitExpired):
        """`machine_slots()` found its weight free but the machine still short of memory at
        `SLOT_WAIT` (237 R9): a `SlotWaitExpired`, so every handler of one catches it, naming
        memory."""

        def __init__(self, waited: float) -> None:
            super().__init__(waited)
            self.args = (f"no memory came free in {waited:g}s",)


    def _short_of_memory() -> bool:
        """Whether the machine reports memory pressure now: a reading that is missing, or that fails
        in any way, is no pressure (237 R7)."""
        try:
            return memory_pressure() is True
        except Exception:  # any failure to read is no reading, never a failed gate
            return False


    def _slots_text(kind: str, need: int) -> str:
        """What a step of `kind` waits for, in words: `a gate slot`, `7 gate slots`, `an agent slot`."""
        if need == 1:
            return f"{'an' if kind[0] in 'aeiou' else 'a'} {kind} slot"
        return f"{need} {kind} slots"


    def _place_line(change: str, place: int, ticket: dict, waited: float, what: str) -> str:
        """What a waiting step says of its place in line (309 R13), counted from 1."""
        return (
            f"{change}: place {place + 1} in line for {what} ({ticket['effective']}; "
            f"{ticket['dependents']} open changes wait on it; waited {int(waited)}s)"
        )


    def _take_place(
        fds: list[int], queue: list[dict], mine: str, slots: int, gate_jobs: int, strict: bool
    ) -> tuple[list[int] | None, list[int]]:
        """The slots `take_plan()` gives ticket `mine` now, held, and every slot found free: each slot
        is tried in turn, the free ones held for a moment while the plan is made, then all but the
        plan's let go. None while it waits: a ticket ahead of this one is owed them."""
        free = [k for k, fd in enumerate(fds) if _try_lock(fd)]
        plan = take_plan(queue, mine, set(free), slots, gate_jobs, strict)
        for k in free:
            if k not in (plan or []):
                _unlock(fds[k])
        return plan, free


    @contextmanager
    def machine_slots(
        root: Path, machine: dict, change: str, kind: str = "gate", level: str = "normal",
        held: int = 0,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """Hold a step's weight in the machine's pool for the `with` block (355 R4), waiting its turn
        in the queue (309) and until the machine reports no memory pressure, and yield the first slot
        held (`k`) and how many seconds the wait took (0.0 for none). `machine` is `_machine()`'s;
        the weight `step_weight(kind, ...)`, less `held`, what the step's caller already holds (an
        agent's, for a check inside its session, R7): a need of 0 takes nothing and doesn't wait.
        While it waits it keeps a ticket at `level` (`land` or `normal`), of its kind and need, with
        the dependents `gate_dependents()` counts once, and takes its slots only when `take_plan()`
        gives them; the ticket goes once it holds them, and on every other way out. Slots found free
        under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
        the head and by a step behind it alike (317): with none of its slots free, memory is not read.
        Each wait says so once, on stderr, and the place line again when the place or the level
        changes; the waits share one clock of at most `SLOT_WAIT` seconds: past it, `SlotWaitExpired`
        (`MemoryWaitExpired` when its slots were free but memory short) is raised as the block is
        entered, holding nothing. Outside a git repo there is no pool: `(None, 0.0)`, and the step
        runs unlimited, with no memory wait."""
        where = _slot_dir(root)
        slots, jobs = machine["slots"], machine["gate_jobs"]
        need = max(0, step_weight(kind, slots, jobs) - held)
        if where is None or need == 0:
            yield None, 0.0
            return
        kind = "agent" if kind == "ui-agent" else kind
        what = _slots_text(kind, need)
        mine = set(slot_range(kind, slots, jobs))
        start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
        try:
            for k in range(slots):
                fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
            dependents = gate_dependents(root, change)
            token, ticket_fd = _take_ticket(where, change, level, dependents, kind, need)
            said = short_said = False
            told = None
            while taken is None:
                queue = gate_queue_at(where, token)
                place = next(i for i, t in enumerate(queue) if t["token"] == token)
                taken, free = _take_place(fds, queue, token, slots, jobs, held > 0)
                if taken is None and not said and time.monotonic() - start < SLOT_GRACE:
                    time.sleep(SLOT_GRACE_POLL)
                    continue
                # A step behind the head reads memory too while a slot of its own is free (317):
                # under pressure the head lets its slots go, and the true reason to wait is memory.
                if (taken is not None or mine & set(free)) and _short_of_memory():
                    for k in taken or []:
                        _unlock(fds[k])
                    taken = None
                    if not short_said:
                        print(f"{change}: waiting for memory (the machine reports memory pressure)",
                              file=sys.stderr, flush=True)  # fmt: skip
                        short_said = True
                    if time.monotonic() - start >= SLOT_WAIT:
                        raise MemoryWaitExpired(round(time.monotonic() - start, 1))
                    time.sleep(MEMORY_POLL)
                    continue
                if taken is None:
                    if not said:
                        print(f"{change}: waiting for {what} ({slots - len(free)} of {slots} in use)",
                              file=sys.stderr, flush=True)  # fmt: skip
                        said = True
                    if (place, queue[place]["effective"]) != told:
                        told = (place, queue[place]["effective"])
                        waited = time.monotonic() - start
                        line = _place_line(change, place, queue[place], waited, what)
                        print(line, file=sys.stderr, flush=True)
                    if time.monotonic() - start >= SLOT_WAIT:
                        raise SlotWaitExpired(round(time.monotonic() - start, 1), what)
                    time.sleep(SLOT_POLL)
            _drop_ticket(where, token, ticket_fd)
            token = <redacted>
            waited = round(time.monotonic() - start, 1) if said or short_said else 0.0
            try:
                yield taken[0], waited
            finally:
                for k in taken:
                    _unlock(fds[k])
        finally:
            if token is not None:
                _drop_ticket(where, token, ticket_fd)
            for fd in fds:
                os.close(fd)


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old[:90])
        s = s.replace(old, new)

    rep('''# The machine's share the check, the build and each agent session are given (237), by
    # `child_env()`: `SDLC_CPUS`, the usable cores divided by the base branch's `gate_jobs`, so
    # `gate_jobs` checks at once, each running one worker per core it is given, fill the machine once
    # rather than `gate_jobs` times. A host's check may read it (`pytest -n "${SDLC_CPUS:-auto}"`) or
    # ignore it. Set by the script over any value already in the environment. `sdlc.py`'s hand gate
    # keeps copies, pinned by `tests/test_hand_gate.py`.
    SDLC_CPUS = "SDLC_CPUS"
    ''', '''# The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the
    # usable cores times the step's weight over the pool (`machine_share()`), so the steps holding the
    # pool, each running one worker per core it is given, fill the machine once. A host's check may
    # read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it; an agent is asked to keep within it.
    # Set by the script over any value already in the environment. `sdlc.py`'s hand gate keeps
    # copies, pinned by `tests/test_hand_gate.py`.
    SDLC_CPUS = "SDLC_CPUS"
    # The weight an agent session holds (355 R7), in its environment alone: a `factory.py check` it
    # runs waits only for the gate's weight less this. A scheduling hint, not a boundary: an agent
    # that forged it would only jump its own check's wait. `child_env()` strips it from every host
    # command.
    MACHINE_HELD = "SDLC_MACHINE_HELD"
    ''')

    rep('''def cpu_share(jobs: int) -> int:
        """The usable cores divided by `jobs`, rounded down, never below 1."""
        return max(1, usable_cores() // max(1, jobs))
    ''', '''def machine_share(weight: int, slots: int) -> int:
        """A step's share of the machine (355 R11): the usable cores times its `weight` over the
        pool's `slots`, rounded down, never below 1."""
        return max(1, usable_cores() * weight // max(1, slots))


    def held_weight() -> int:
        """The weight this process's agent session holds, from `MACHINE_HELD`: 0 when unset or not a
        whole number of 1 or more."""
        said = os.environ.get(MACHINE_HELD, "")
        return int(said) if said.isdigit() and int(said) > 0 else 0
    ''')

    rep('''def child_env(jobs: int | None = None) -> dict[str, str]:''', '''def child_env(cpus: int | None = None) -> dict[str, str]:''')
    rep('''    own children (216 R2); with `jobs`, `SDLC_CPUS` set to its share over any value already set
        (237 R3), and without, `SDLC_CPUS` as this process has it. `take_markers()` still guards what''',
    '''    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7); with `cpus`,
        `SDLC_CPUS` set to it over any value already set (237 R3, 355 R11), and without, `SDLC_CPUS`
        as this process has it. `take_markers()` still guards what''')
    rep('''    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV)
        env = {k: v for k, v in host_env().items() if k not in markers}
        if jobs is not None:
            env[SDLC_CPUS] = str(cpu_share(jobs))
        return env''', '''    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD)
        env = {k: v for k, v in host_env().items() if k not in markers}
        if cpus is not None:
            env[SDLC_CPUS] = str(cpus)
        return env''')

    rep('''def _run_check(
        root: Path, command: str, capture: bool, jobs: int, extra: dict[str, str] | None = None
    ) -> subprocess.CompletedProcess:
        """Run the base branch's `[commands] check` in `root`, within `GATE_TIMEOUT`, with the share of
        `jobs` in `SDLC_CPUS`: the one function''', '''def _run_check(
        root: Path, command: str, capture: bool, cpus: int, extra: dict[str, str] | None = None
    ) -> subprocess.CompletedProcess:
        """Run the base branch's `[commands] check` in `root`, within `GATE_TIMEOUT`, with `cpus`, the
        gate's share, in `SDLC_CPUS`: the one function''')
    rep('''`[ui] shoot`. A check's environment is `child_env(jobs)`, with `extra` over it''', '''`[ui] shoot`. A check's environment is `child_env(cpus)`, with `extra` over it''')
    rep('''            env={**child_env(jobs), **(extra or {})},
            )  # fmt: skip
        return subprocess.run(
            _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
            env={**child_env(jobs), **(extra or {})},''', '''            env={**child_env(cpus), **(extra or {})},
            )  # fmt: skip
        return subprocess.run(
            _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
            env={**child_env(cpus), **(extra or {})},''')

    # cmd_check
    rep('''    one of the same `gate_jobs` slots while it runs, its output straight through and its exit code
        the command's: an agent's full run of the suite, waiting its turn with the gates. Writes''',
    '''    a gate's weight in the machine's pool while it runs, less what the agent session that runs it
        already holds (`MACHINE_HELD`, 355 R7), its output straight through and its exit code
        the command's: an agent's full run of the suite, waiting its turn with the gates. Writes''')
    rep('''    cfg = load_config(root)[0]
        catch = cfg["park"]["exit"] is not None
        try:
            with gate_slot(root, cfg["gate_jobs"], folder.name, "normal"):
                sys.stdout.flush()
                try:
                    done = _run_check(root, command, catch, cfg["gate_jobs"])''', '''    cfg = load_config(root)[0]
        catch = cfg["park"]["exit"] is not None
        machine = cfg["machine"]
        cpus = machine_share(machine["gate_weight"], machine["slots"])
        try:
            with machine_slots(root, machine, folder.name, "gate", "normal", held_weight()):
                sys.stdout.flush()
                try:
                    done = _run_check(root, command, catch, cpus)''')

    rep('''    cfg = load_config(root)[0]
        # A landing's gate goes ahead of every build round's (309 R5).
        level = "land" if land else "normal"
        try:
            with gate_slot(root, cfg["gate_jobs"], folder.name, level) as (slot, waited):''', '''    cfg = load_config(root)[0]
        # A landing's gate goes ahead of every build round's (309 R5).
        level = "land" if land else "normal"
        machine = cfg["machine"]
        cpus = machine_share(machine["gate_weight"], machine["slots"])
        try:
            with machine_slots(root, machine, folder.name, "gate", level) as (slot, waited):''')
    rep('''                done = _run_check(root, command, True, cfg["gate_jobs"], extra)''', '''                done = _run_check(root, command, True, cpus, extra)''')
    p.write_text(s)
    EOF
    grep -n "gate_slot\|cpu_share\|gate_jobs\"\]" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:417:# How long it waited for a gate slot first (`gate_slot()`'s `waited`, 0.0 for none), for the
    plugins/factory/scripts/factory.py:806:    cfg["gate_jobs"], jobs_warnings = _gate_jobs(root)
    plugins/factory/scripts/factory.py:808:    cfg["machine"], machine_warnings = _machine(root, cfg["gate_jobs"])
    plugins/factory/scripts/factory.py:844:    if "gate_jobs" in data and data.get("gate_jobs") != cfg["gate_jobs"]:
    plugins/factory/scripts/factory.py:941:    jobs = _base_factory(root).get("gate_jobs", DEFAULTS["gate_jobs"])
    plugins/factory/scripts/factory.py:943:        return DEFAULTS["gate_jobs"], [
    plugins/factory/scripts/factory.py:5185:    slots, jobs = machine["slots"], machine["gate_jobs"]
    plugins/factory/scripts/factory.py:6590:            env=child_env(load_config(cwd)[0]["gate_jobs"]),

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old[:90])
        s = s.replace(old, new)
    rep("# How long it waited for a gate slot first (`gate_slot()`'s `waited`", "# How long it waited for its slots first (`machine_slots()`'s `waited`")
    rep('''def _claude(
        argv: list[str], cwd: Path
    ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:''', '''def _claude(
        argv: list[str], cwd: Path, weight: int = 1
    ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:''')
    rep('''    reply. Text mode in UTF-8 whatever the locale, no shell, nothing read from stdin. Its
        environment is `child_env()` with the share of the base branch's `gate_jobs`, so a builder's
        own runs leave room for the gates beside it, and `--by autopilot` and a train's in-loop steps
        stay the loops' alone, whatever a session runs with its `Bash`."""
        try:
            done = subprocess.run(
                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT,
                env=child_env(load_config(cwd)[0]["gate_jobs"]),
            )  # fmt: skip''', '''    reply. Text mode in UTF-8 whatever the locale, no shell, nothing read from stdin. Its
        environment is `child_env()` with the share of the `weight` its caller holds in the machine's
        pool (355 R11), so a builder's own runs leave room for the steps beside it, and that weight in
        `MACHINE_HELD` (R7), so a `check` it runs counts it; `--by autopilot` and a train's in-loop
        steps stay the loops' alone, whatever a session runs with its `Bash`."""
        slots = load_config(cwd)[0]["machine"]["slots"]
        try:
            done = subprocess.run(
                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT,
                env={**child_env(machine_share(weight, slots)), MACHINE_HELD: str(weight)},
            )  # fmt: skip''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_step_does_not_wait_behind_one_that_cannot_start[records]
    FAILED tests/test_machine.py::test_a_nested_check_counts_only_what_could_start[records]
    12 failed, 35 passed in 1.31s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old[:90])
        s = s.replace(old, new)
    rep('''# locks, under `factory.py`'s names; `read_ticket()`, `read_urgent()` and `queue_order()` are
    # copies of its own, pinned by `tests/test_gate_queue.py`.''', '''# locks, under `factory.py`'s names; `read_ticket()`, `read_urgent()` and `queue_order()` are
    # copies of its own, pinned by `tests/test_gate_queue.py`, and `step_weight()`, `slot_range()` and
    # `take_plan()`, which slots a step takes from the machine's pool (355), by `tests/test_machine.py`.''')
    rep('''QUEUE_LEVELS = ("land", "urgent", "normal")


    def read_ticket(text: str) -> dict | None:
        """`factory.py`'s `read_ticket()`: a ticket's fields, or None for one that won't read."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        if not isinstance(data, dict):
            return None
        whole = [data.get(k) for k in ("dependents", "pid")]
        if (
            not isinstance(data.get("change"), str)
            or data.get("level") not in ("land", "normal")
            or any(isinstance(v, bool) or not isinstance(v, int) for v in whole)
            or data["dependents"] < 0
            or isinstance(data.get("since"), bool)
            or not isinstance(data.get("since"), int | float)
        ):
            return None
        return {k: data[k] for k in ("change", "level", "dependents", "pid", "since")}
    ''', '''QUEUE_LEVELS = ("land", "urgent", "normal")
    TICKET_KINDS = ("gate", "accept", "agent")
    GATE_SHARE = (3, 4)
    STEP_KINDS = ("gate", "accept", "agent", "ui-agent")


    def read_ticket(text: str) -> dict | None:
        """`factory.py`'s `read_ticket()`: a ticket's fields, or None for one that won't read; one
        without `kind` and `weight` is one gate slot."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        if not isinstance(data, dict):
            return None
        data = {"kind": "gate", "weight": 1, **data}
        whole = [data.get(k) for k in ("dependents", "pid", "weight")]
        if (
            not isinstance(data.get("change"), str)
            or data.get("level") not in ("land", "normal")
            or any(isinstance(v, bool) or not isinstance(v, int) for v in whole)
            or data["dependents"] < 0
            or data["weight"] < 1
            or data["kind"] not in TICKET_KINDS
            or isinstance(data.get("since"), bool)
            or not isinstance(data.get("since"), int | float)
        ):
            return None
        return {k: data[k] for k in ("change", "level", "dependents", "pid", "since", "kind", "weight")}


    def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
        """`factory.py`'s `step_weight()`: the slots a step of `kind` takes from a pool of `slots`."""
        if kind in ("gate", "accept"):
            weight = max(1, (slots * GATE_SHARE[0] // GATE_SHARE[1]) // max(1, gate_jobs))
        elif kind == "agent":
            weight = 1
        elif kind == "ui-agent":
            weight = 2
        else:
            raise ValueError(f"no weight for a step of kind {kind!r}: one of {', '.join(STEP_KINDS)}")
        return max(1, min(weight, slots))


    def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
        """`factory.py`'s `slot_range()`: the slots a ticket of `kind` may lock."""
        gate = step_weight("gate", slots, gate_jobs)
        if kind == "gate":
            return range(0, min(slots, gate * max(1, gate_jobs)))
        if kind == "agent":
            return range(gate - 1, slots)
        return range(0, slots)


    def take_plan(
        queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    ) -> list[int] | None:
        """`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits."""
        left = set(free)
        for ticket in queue:
            span = slot_range(ticket["kind"], slots, gate_jobs)
            order = reversed(span) if ticket["kind"] == "agent" else span
            avail = [k for k in order if k in left]
            if ticket["token"] == mine:
                return avail[: ticket["weight"]] if len(avail) >= ticket["weight"] else None
            if strict and len(avail) < ticket["weight"]:
                continue
            left -= set(avail[: ticket["weight"]])
        return None
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | tail -3
Exit: 0
Output:
    ...............................................                          [100%]
    47 passed in 0.93s

### Call 38

Command:
    cat >> tests/test_machine.py <<'EOF'


    @pytest.mark.portable
    @pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (3, 1), (10, 1), (10, 2), (64, 3)])
    def test_the_weight_copies_are_the_factorys(slots, jobs) -> None:
        """R3, R13: core's copies of the weights and the ranges are the factory's."""
        for name in ("TICKET_KINDS", "GATE_SHARE", "STEP_KINDS"):
            assert getattr(RECORDS, name) == getattr(factory, name), name
        for kind in factory.STEP_KINDS:
            assert RECORDS.step_weight(kind, slots, jobs) == factory.step_weight(kind, slots, jobs)
        for kind in factory.TICKET_KINDS:
            assert RECORDS.slot_range(kind, slots, jobs) == factory.slot_range(kind, slots, jobs)


    # ---------------------------------------------------------------- the pool, held (R2, R6, R10)


    def _repo(tmp_path: Path) -> Path:
        root = tmp_path / "repo"
        root.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
        return root


    def _full(root: Path, machine: dict, kind: str, change: str) -> None:
        """Assert that a step of `kind` finds no room now: it gives up at the (short) `SLOT_WAIT`."""
        with pytest.raises(factory.SlotWaitExpired), factory.machine_slots(root, machine, change, kind):
            raise AssertionError(f"a {kind} found room")


    @pytest.mark.parametrize(("slots", "jobs"), [(4, 1), (8, 2), (10, 3)])
    def test_gate_jobs_still_bounds_the_gates_at_once(tmp_path, monkeypatch, slots, jobs) -> None:
        """R2: `gate_jobs` gates run side by side in the pool, and one more waits, though the pool
        has slots to spare beyond the gates' range."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(slots, jobs)
        with ExitStack() as stack:
            for n in range(jobs):
                slot, waited = stack.enter_context(
                    factory.machine_slots(root, machine, f"00{n}-gate", "gate")
                )
                assert waited == 0.0 and slot == n * machine["gate_weight"]
            _full(root, machine, "gate", "009-one-more")
            # An agent still finds room: the gates never fill the whole pool.
            with factory.machine_slots(root, machine, "010-agent", "agent") as (slot, waited):
                assert waited == 0.0 and slot == slots - 1


    @pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (4, 1), (10, 1), (10, 2), (16, 1)])
    def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots, jobs) -> None:
        """R6, R7: agent sessions together hold at most `slots - gate_weight + 1` slots; with them
        all held and no gate, a check inside one of them starts at once."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(slots, jobs)
        room = slots - machine["gate_weight"] + 1
        with ExitStack() as stack:
            for n in range(room):
                stack.enter_context(factory.machine_slots(root, machine, f"0{n:02}-agent", "agent"))
            _full(root, machine, "agent", "099-agent")
            with factory.machine_slots(root, machine, "001-agent", "gate", held=1) as (_, waited):
                assert waited == 0.0, "a check inside an agent waited behind the agents"


    KINDS = ["gate", "accept", "agent", "ui-agent"]


    @pytest.mark.parametrize("kind", KINDS)
    def test_memory_pressure_holds_every_kind(tmp_path, monkeypatch, capsys, kind) -> None:
        """R10: a step of any kind that finds its weight free under pressure lets it go and waits on
        memory, past the wait `MemoryWaitExpired`, holding nothing; with nothing free, memory is
        never read, and the wait is a slot wait."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        reads = []
        monkeypatch.setattr(factory, "_short_of_memory", lambda: reads.append(1) or True)
        machine = factory.machine_of(4)
        with pytest.raises(factory.MemoryWaitExpired), factory.machine_slots(root, machine, "008-x",
                                                                             kind):  # fmt: skip
            raise AssertionError("it ran under memory pressure")
        assert reads and "008-x: waiting for memory" in capsys.readouterr().err
        reads.clear()
        with ExitStack() as stack:
            for k in range(4):
                fd = os.open(_common(root) / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
                stack.callback(os.close, fd)
                assert factory._try_lock(fd)
            with pytest.raises(factory.SlotWaitExpired) as e:
                with factory.machine_slots(root, machine, "008-x", kind):
                    raise AssertionError("it ran on a full pool")
        assert not isinstance(e.value, factory.MemoryWaitExpired) and not reads


    def _common(root: Path) -> Path:
        out = subprocess.run(
            ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root,
            capture_output=True, encoding="utf-8", check=True,
        )  # fmt: skip
        return Path(out.stdout.strip())
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    s=s.replace('''import importlib.util
    import tomllib
    from pathlib import Path
    ''','''import importlib.util
    import os
    import subprocess
    import tomllib
    from contextlib import ExitStack
    from pathlib import Path
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | tail -8
Exit: 0
Output:
    ................................................................         [100%]
    64 passed in 9.34s

### Call 39

Command:
    uv run --group dev pytest -q -n 4 tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py 2>&1 | grep -E "^FAILED|passed|failed" | head -40
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_the_share_falls_back_to_the_affinity_then_the_count
    FAILED tests/test_factory_gate.py::test_the_gate_gives_its_check_the_share[gate]
    FAILED tests/test_factory_gate.py::test_the_gate_gives_its_check_the_share[check]
    FAILED tests/test_factory_gate.py::test_the_gate_gives_its_check_the_share[gate --land --build]
    FAILED tests/test_factory_gate.py::test_check_sees_no_marker - AssertionError...
    FAILED tests/test_factory_gate.py::test_two_checks_with_one_slot_run_one_after_the_other
    FAILED tests/test_factory_gate.py::test_a_check_waits_for_a_gates_slot - Asse...
    FAILED tests/test_factory_gate.py::test_a_killed_check_frees_its_slot - Attri...
    FAILED tests/test_factory_park.py::test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1
    FAILED tests/test_factory_park.py::test_a_gate_slot_wait_ends - AttributeErro...
    FAILED tests/test_factory_park.py::test_no_memory_reading_never_waits[none]
    FAILED tests/test_factory_park.py::test_no_memory_reading_never_waits[raises]
    FAILED tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other[1]
    FAILED tests/test_factory_park.py::test_a_gate_waits_while_memory_is_short - ...
    FAILED tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory
    FAILED tests/test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue
    FAILED tests/test_gate_queue.py::test_an_uncontested_gate_starts_as_before - ...
    FAILED tests/test_gate_queue.py::test_the_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait
    FAILED tests/test_gate_queue.py::test_a_gate_behind_the_head_waits_on_memory
    36 failed, 125 passed, 2 warnings in 44.43s

### Call 40

Command:
    grep -n "gate_slot\|gate_jobs\|_take_ticket\|usable\|_cores" tests/test_gate_queue.py tests/test_factory_park.py tests/test_factory_gate.py
Exit: 0
Output:
    tests/test_gate_queue.py:648:    tickets = [factory._take_ticket(where, "010-build", "normal", 0),
    tests/test_gate_queue.py:649:               factory._take_ticket(where, NAME, "land", 2)]  # fmt: skip
    tests/test_factory_gate.py:280:    """175 R3: each attempt carries `Waited:` right after `Seconds:`, the wait `gate_slot()`
    tests/test_factory_gate.py:856:    """101 R8, R9: two changes' gates started at once in two worktrees. With `gate_jobs = 1` the
    tests/test_factory_gate.py:865:    _on_main(root, f"gate_jobs = {jobs}\n")
    tests/test_factory_gate.py:900:with factory.gate_slot(Path(sys.argv[2]), 1, "008-reopen-drafts") as (slot, waited):
    tests/test_factory_gate.py:932:    with factory.gate_slot(root, 1, NAME) as (slot, waited):
    tests/test_factory_gate.py:1016:    """155 R3: two `check` runs at once in two worktrees, with `gate_jobs = 1`: the second waits
    tests/test_factory_gate.py:1024:    _on_main(root, "gate_jobs = 1\n")
    tests/test_factory_gate.py:1092:        with factory.gate_slot(root, 1, NAME) as (slot, _):
    tests/test_factory_gate.py:1185:def _cores(monkeypatch, count: int | None) -> None:
    tests/test_factory_gate.py:1186:    """Stand in `count` usable cores, whichever way the running Python would count them."""
    tests/test_factory_gate.py:1196:def test_the_share_divides_the_cores(monkeypatch, cores, jobs, share) -> None:
    tests/test_factory_gate.py:1197:    """237 R1: the usable cores divided by `jobs`, rounded down, never below 1; an unknown count
    tests/test_factory_gate.py:1199:    _cores(monkeypatch, cores)
    tests/test_factory_gate.py:1217:    branch's `gate_jobs`, over any `SDLC_CPUS` already in the environment."""
    tests/test_factory_gate.py:1225:    _on_main(root, "gate_jobs = 2\n")
    tests/test_factory_gate.py:1226:    _cores(monkeypatch, 18)
    tests/test_factory_gate.py:1243:    and with the share of `gate_jobs` in `SDLC_CPUS`."""
    tests/test_factory_gate.py:1246:    _cores(monkeypatch, 18)

### Call 41

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    for f in ["tests/test_gate_queue.py","tests/test_factory_park.py","tests/test_factory_gate.py"]:
        p=Path(f); s=p.read_text()
        s=re.sub(r'factory\.gate_slot\(([^,()]+(?:\([^()]*\))?), (\d), ([^,()]+(?:\[\d\])?), ([^,()]+(?:\[\d\])?)\)',
                 r'factory.machine_slots(\1, factory.machine_of(\2, \2), \3, "gate", \4)', s)
        s=re.sub(r'factory\.gate_slot\(([^,()]+(?:\([^()]*\))?), (\d), ([^,()]+)\)',
                 r'factory.machine_slots(\1, factory.machine_of(\2, \2), \3)', s)
        s=s.replace('_on_main(root, f"gate_jobs = {jobs}\\n")','_on_main(root, f"gate_jobs = {jobs}\\n[machine]\\nslots = {jobs}\\n")')
        s=s.replace('_on_main(root, "gate_jobs = 1\\n")','_on_main(root, "gate_jobs = 1\\n[machine]\\nslots = 1\\n")')
        p.write_text(s)
    EOF
    grep -n "gate_slot\|machine_slots\|machine_of" tests/test_gate_queue.py tests/test_factory_park.py tests/test_factory_gate.py | head -40
Exit: 0
Output:
    tests/test_gate_queue.py:137:# A child that holds slot 0 through `gate_slot()`, says so, and holds it `argv[3]` seconds (or
    tests/test_gate_queue.py:145:with factory.machine_slots(Path(sys.argv[2]), factory.machine_of(1, 1), "001-holder") as (slot, waited):
    tests/test_gate_queue.py:159:with factory.machine_slots(Path(sys.argv[2]), factory.machine_of(1, 1), sys.argv[3], "gate", sys.argv[4]) as (slot, waited):
    tests/test_gate_queue.py:248:        with pytest.raises(factory.SlotWaitExpired), factory.machine_slots(root, factory.machine_of(1, 1), NAME):
    tests/test_gate_queue.py:256:    with pytest.raises(factory.MemoryWaitExpired), factory.machine_slots(root, factory.machine_of(1, 1), NAME):
    tests/test_gate_queue.py:264:    with pytest.raises(RuntimeError), factory.machine_slots(root, factory.machine_of(1, 1), NAME):
    tests/test_gate_queue.py:318:    monkeypatch.setattr(factory, "gate_slot", slot)
    tests/test_gate_queue.py:383:    with factory.machine_slots(root, factory.machine_of(1, 1), NAME) as (slot, waited):
    tests/test_gate_queue.py:393:    with factory.machine_slots(root, factory.machine_of(1, 1), NAME, "gate", "land") as (slot, waited):
    tests/test_gate_queue.py:411:            with factory.machine_slots(root, factory.machine_of(1, 1), NAME, "gate", "land"):
    tests/test_gate_queue.py:430:    with factory.machine_slots(root, factory.machine_of(1, 1), NAME) as (slot, waited):
    tests/test_gate_queue.py:435:        with factory.machine_slots(root, factory.machine_of(2, 2), NAME) as (slot, waited):
    tests/test_gate_queue.py:464:        with factory.machine_slots(root, factory.machine_of(2, 2), NAME) as (slot, waited):
    tests/test_gate_queue.py:488:        with pytest.raises(factory.MemoryWaitExpired), factory.machine_slots(root, factory.machine_of(1, 1), NAME):
    tests/test_gate_queue.py:495:            with pytest.raises(factory.SlotWaitExpired) as raised, factory.machine_slots(root, factory.machine_of(1, 1), NAME):
    tests/test_gate_queue.py:522:        with factory.machine_slots(root, factory.machine_of(1, 1), NAME) as got:
    tests/test_factory_gate.py:280:    """175 R3: each attempt carries `Waited:` right after `Seconds:`, the wait `gate_slot()`
    tests/test_factory_gate.py:900:with factory.machine_slots(Path(sys.argv[2]), factory.machine_of(1, 1), "008-reopen-drafts") as (slot, waited):
    tests/test_factory_gate.py:932:    with factory.machine_slots(root, factory.machine_of(1, 1), NAME) as (slot, waited):
    tests/test_factory_gate.py:1092:        with factory.machine_slots(root, factory.machine_of(1, 1), NAME) as (slot, _):

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    fixture = '''

    @pytest.fixture(autouse=True)
    def _one_slot(monkeypatch) -> None:
        """A pool of one slot unless a test sets `[machine] slots` (355): every gate here weighs 1, as
        under `gate_jobs = 1` before the machine's budget, whatever this machine's cores."""
        monkeypatch.setattr(factory, "usable_cores", lambda: 1)
    '''
    for f, anchor in [("tests/test_gate_queue.py", 'records = _load("factory_records_queue", RECORDS_PY)\n'),]:
        p=Path(f); s=p.read_text()
        assert anchor in s
        s=s.replace(anchor, anchor+fixture,1)
        p.write_text(s)
    EOF
    grep -n "^from factory_helpers\|^import pytest\|^)$" tests/test_factory_park.py | head -5; sed -n 1,60p tests/test_factory_park.py | grep -n "^[A-Z_]* = \|^def " | head
Exit: 0
Output:
    18:import pytest
    19:from factory_helpers import (
    29:)
    32:BUSY = 'printf "SDLC-BUSY-RESOURCE: staging db\\nSDLC-BUSY-HOLDER: 219-other\\n"; exit 75'
    33:PARK = "[park]\nexit = 75\n"
    36:def _stamp(when: datetime) -> str:
    40:def _at(monkeypatch, when: datetime) -> None:
    44:def _parked(root: Path) -> Path:
    48:def _gate_file(root: Path, n: int = 1) -> Path:
    52:def _busy_change(tmp_path: Path, command: str = BUSY, park: str = PARK) -> Path:

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    fixture = '''

    @pytest.fixture(autouse=True)
    def _one_slot(monkeypatch) -> None:
        """A pool of one slot unless a test sets `[machine] slots` (355): every gate here weighs 1, as
        under `gate_jobs = 1` before the machine's budget, whatever this machine's cores."""
        monkeypatch.setattr(factory, "usable_cores", lambda: 1)
    '''
    p=Path("tests/test_factory_park.py"); s=p.read_text()
    anchor='PARK = "[park]\\nexit = 75\\n"\n'
    assert anchor in s
    s=s.replace(anchor, anchor+fixture,1); p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_gate_queue.py tests/test_factory_park.py 2>&1 | grep -E "^FAILED|passed|failed" | head -40
Exit: 0
Output:
    FAILED tests/test_gate_queue.py::test_each_gate_asks_its_level[land-land] - A...
    FAILED tests/test_gate_queue.py::test_each_gate_asks_its_level[land-build-land]
    FAILED tests/test_gate_queue.py::test_each_gate_asks_its_level[gate-normal]
    FAILED tests/test_gate_queue.py::test_each_gate_asks_its_level[check-normal]
    FAILED tests/test_factory_park.py::test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1
    5 failed, 60 passed in 8.36s

### Call 44

Command:
    sed -n 305,340p tests/test_gate_queue.py; uv run --group dev pytest -q tests/test_factory_park.py -k past_the_slot_wait 2>&1 | grep -E "^E " | head
Exit: 0
Output:
        if how.startswith("land"):
            monkeypatch.setattr(factory, "land_round", lambda folder: 1)
            monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
            monkeypatch.setattr(factory, "_record_land", lambda *a: None)
        with pytest.raises(_Asked):
            if how == "check":
                factory.cmd_check(root, "008")
            else:
                factory.cmd_gate(root, "008", how.startswith("land"), build=how == "land-build")
        assert asked == [level]


    def _worktree(root: Path, name: str, front: str, held: str | None = None) -> None:
        """A change worktree `name`, its intent's frontmatter holding `front`, and `held` as its
        `runs/held.md`'s ids."""
    E           AssertionError: 008-reopen-drafts: waiting for a gate slot (1 of 1 in use)
    E             008-reopen-drafts: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    E             008-reopen-drafts: no a gate slot came free in 0.3s, so the check didn't run
    E
    E           assert ('no gate slot came free' in "008-reopen-drafts: waiting for a gate slot (1 of 1 in use)\n008-reopen-drafts: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)\n008-reopen-drafts: no a gate slo

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    old='''                    raise SlotWaitExpired(round(time.monotonic() - start, 1), what)'''
    new='''                    bare = what.split(" ", 1)[1] if need == 1 else what
                        raise SlotWaitExpired(round(time.monotonic() - start, 1), bare)'''
    assert old in s; s=s.replace(old,new)
    old='''    def __init__(self, waited: float, what: str = "a gate slot") -> None:'''
    new='''    def __init__(self, waited: float, what: str = "gate slot") -> None:'''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    p=Path("tests/test_gate_queue.py"); s=p.read_text()
    old='''    def slot(root, jobs, change, level="normal"):
            asked.append(level)
            raise _Asked

        monkeypatch.setattr(factory, "gate_slot", slot)'''
    new='''    def slot(root, machine, change, kind="gate", level="normal", held=0):
            asked.append((kind, level))
            raise _Asked

        monkeypatch.setattr(factory, "machine_slots", slot)'''
    assert old in s; s=s.replace(old,new)
    s=s.replace('''    assert asked == [level]


    def _worktree(''','''    assert asked == [("gate", level)]


    def _worktree(''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_gate_queue.py tests/test_factory_park.py 2>&1 | tail -2
Exit: 0
Output:
    .................................................................        [100%]
    65 passed in 9.05s

### Call 46

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py 2>&1 | grep -E "^FAILED|passed|failed"; sed -n 1060,1110p tests/test_factory_gate.py; sed -n 1180,1192p tests/test_factory_gate.py
Exit: 0
Output:
        """155 R4: past `GATE_TIMEOUT` the command is killed, said on stderr, and `check` fails. Not
        portable: what is killed is an `sh` that `exec`s `sleep`, whose kill CI's Windows job, where
        Git for Windows' `sh` starts `sleep` as a process of its own, can't show."""
        root = _change(tmp_path)
        _gate_config(root, "exec sleep 5")
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
        code = factory.cmd_check(root, "008")


    # ---------------------------------------------------------- the machine's share (237)


    def _cores(monkeypatch, count: int | None) -> None:
        """Stand in `count` usable cores, whichever way the running Python would count them."""
        monkeypatch.setattr(os, "process_cpu_count", lambda: count, raising=False)
        monkeypatch.delattr(os, "sched_getaffinity", raising=False)
        monkeypatch.setattr(os, "cpu_count", lambda: count)


    @pytest.mark.portable

### Call 47

Command:
    sed -n 1036,1060p tests/test_factory_gate.py; sed -n 925,1000p tests/test_factory_gate.py
Exit: 0
Output:
    # ---------------------------------------------------- agents' full runs take a slot too (155)


    def test_check_runs_the_base_branchs_command_and_exits_with_its_code(tmp_path, capfd) -> None:
        """155 R1: the base branch's `[commands] check`, never the checkout's, its output straight
        through and its exit code the command's."""
        root = _change(tmp_path)
        _gate_config(root, "echo base-ran; exit 3")
        (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "echo mine"\n')
        code = factory.cmd_check(root, "008")
        out = capfd.readouterr().out
        assert code == 3 and "base-ran" in out and "mine" not in out, out


    @pytest.mark.parametrize("case", ["no base", "no check", "no change"])
    def test_check_refuses_and_runs_nothing(tmp_path, capfd, case) -> None:
        """155 R2: no base branch, no `[commands] check` on it, or no such change: a refusal, in
        `gate`'s words, and the command never runs."""
        root = _change(tmp_path)
        stamp = tmp_path / "ran"

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_gate.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''    root = _change(tmp_path)
        _gate_config(root, "echo checked")
        child = subprocess.Popen(
            [sys.executable, "-c", HOLD, str(FACTORY_PY), str(root)],''','''    root = _change(tmp_path)
        _gate_config(root, "echo checked")
        _on_main(root, "[machine]\\nslots = 1\\n")
        child = subprocess.Popen(
            [sys.executable, "-c", HOLD, str(FACTORY_PY), str(root)],''')
    rep('''@pytest.mark.portable
    @pytest.mark.parametrize(
        ("cores", "jobs", "share"), [(18, 2, 9), (18, 1, 18), (3, 4, 1), (None, 1, 1), (None, 3, 1)]
    )
    def test_the_share_divides_the_cores(monkeypatch, cores, jobs, share) -> None:
        """237 R1: the usable cores divided by `jobs`, rounded down, never below 1; an unknown count
        is 1."""
        _cores(monkeypatch, cores)
        assert factory.cpu_share(jobs) == share
    ''','''@pytest.mark.portable
    @pytest.mark.parametrize(
        ("cores", "weight", "slots", "share"),
        [(18, 9, 18, 9), (18, 1, 1, 18), (18, 4, 6, 12), (3, 1, 4, 1), (None, 1, 1, 1), (None, 3, 4, 1)],
    )  # fmt: skip
    def test_the_share_divides_the_cores(monkeypatch, cores, weight, slots, share) -> None:
        """237 R1, 355 R11: the usable cores times the step's weight over the pool, rounded down,
        never below 1; an unknown count is 1."""
        _cores(monkeypatch, cores)
        assert factory.machine_share(weight, slots) == share
    ''')
    rep('''    assert factory.cpu_share(2) == 2
        monkeypatch.delattr(os, "sched_getaffinity")
        assert factory.cpu_share(2) == 32''','''    assert factory.usable_cores() == 4
        monkeypatch.delattr(os, "sched_getaffinity")
        assert factory.usable_cores() == 64''')
    rep('''    """237 R2: the check (or a landing's build) runs with `SDLC_CPUS` set to the share of the base
        branch's `gate_jobs`, over any `SDLC_CPUS` already in the environment."""''','''    """237 R2, 355 R11: the check (or a landing's build) runs with `SDLC_CPUS` set to a gate's
        share of the base branch's pool, over any `SDLC_CPUS` already in the environment: a pool of
        6 on 18 cores, a gate weighing 4 of it, is told 12."""''')
    rep('''    _on_main(root, "gate_jobs = 2\\n")
        _cores(monkeypatch, 18)
        monkeypatch.setenv("SDLC_CPUS", "77")
        folder = root / ".sdlc" / "work" / NAME''','''    _on_main(root, "[machine]\\nslots = 6\\n")
        _cores(monkeypatch, 18)
        monkeypatch.setenv("SDLC_CPUS", "77")
        folder = root / ".sdlc" / "work" / NAME''')
    rep('''    assert code == 0, capfd.readouterr()
        assert seen.read_text(encoding="utf-8") == "9"''','''    assert code == 0, capfd.readouterr()
        assert seen.read_text(encoding="utf-8") == "12"''')
    rep('''    and with the share of `gate_jobs` in `SDLC_CPUS`."""''','''    and with the share it is given in `SDLC_CPUS`."""''')
    rep('''    done = factory._run_check(tmp_path, f'printf "%s %s" "${{{name}-unset}}" "$SDLC_CPUS"', True, 2)''','''    done = factory._run_check(tmp_path, f'printf "%s %s" "${{{name}-unset}}" "$SDLC_CPUS"', True, 9)''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_a_factory_gate_waits_for_a_hand_gates_slot
    1 failed, 96 passed in 9.24s

### Call 49

Command:
    grep -n "def _fake\|def _stub\|monkeypatch.setattr(factory, \"_claude\"" tests/test_factory_agent.py | head -10; grep -n "^def \(_fake_claude\|_claude_stub\|_reply\|_agent\)" tests/*.py | head; sed -n 1,80p tests/test_factory_agent.py | grep -n "def \|import" 
Exit: 0
Output:
    1939:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    1944:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [again], None, None, []))
    1982:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [cites], None, None, []))
    tests/test_autopilot.py:2537:def _reply(tmp_path: Path, text: str) -> dict:
    tests/test_land.py:4146:def _agents_sections(text: str) -> list[str]:
    tests/test_retro.py:2754:def _agent_closed(root: Path, name: str, closed: str, *roles: str) -> None:
    8:from __future__ import annotations
    10:import json
    11:import os
    12:import re
    13:import subprocess
    14:import sys
    15:from datetime import datetime
    16:from pathlib import Path
    18:import pytest
    19:from factory_helpers import (
    47:def test_a_change_is_found_in_its_worktree_from_the_main_checkout(tmp_path, capsys) -> None:
    56:def test_the_worktree_lister_is_sdlc_s_own(tmp_path) -> None:
    61:def test_a_tier_two_at_plan_starts_with_a_spec_draft_and_shows_its_models(tmp_path, capsys):
    79:def test_each_role_runs_on_its_model(role, tier, level, model) -> None:

### Call 50

Command:
    git grep -c '"_claude"' tests/ ; sed -n 755,800p tests/test_factory_agent.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_failed_mend_puts_the_step_record_back(tmp_path, capsys, monkeypatch):
        """233: a mend whose session fails files nothing and leaves `runs/step.md` as the last
        reading wrote it, so no card says `mending` while no session runs."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _report(root, 1, "Built it. The gate passed.\n")
        (folder / "runs").mkdir()
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        text = factory.step_text({"next": "stop", "round": None, "limit": 3}, "2020-01-01T00:00:00Z")
        (folder / factory.STEP).write_text(text, encoding="utf-8")
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 1 and out["problem"] == "the session failed"
        assert (folder / factory.STEP).read_text(encoding="utf-8") == text
        (folder / factory.STEP).unlink()
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 1 and not (folder / factory.STEP).exists()

### Call 51

Command:
    git grep -n -E "lambda argv, cwd:|def \w+\(argv, cwd\)|def \w+\(argv: list\[str\], cwd: Path\)|lambda \*a" tests/ | grep -v "^tests/test_machine" | wc -l; git grep -n '"_claude"' tests/ | grep -v -E "lambda argv, cwd:" 
Exit: 0
Output:
    tests/test_autopilot.py:1760:    monkeypatch.setattr(factory, "_claude", claude)
    tests/test_evidence_record.py:203:    monkeypatch.setattr(factory, "_claude", run)
    tests/test_factory_agent.py:737:        "_claude",
    tests/test_factory_agent.py:768:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py:1563:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py:1684:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py:1793:            factory, "_claude",
    tests/test_factory_edits.py:28:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_loop.py:2287:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_seed.py:415:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_seed.py:467:    monkeypatch.setattr(factory, "_claude", Session())
    tests/test_factory_seed.py:735:        monkeypatch.setattr(factory, "_claude", Session())
    tests/test_factory_seed.py:841:    monkeypatch.setattr(factory, "_claude", Session())
    tests/test_factory_seed.py:1137:    monkeypatch.setattr(factory, "_claude", Session())
    tests/test_factory_seed.py:1185:    monkeypatch.setattr(factory, "_claude", Session())
    tests/test_land.py:3750:    monkeypatch.setattr(factory, "_claude", fake)
    tests/test_land.py:4498:    monkeypatch.setattr(factory, "_claude", _builder_edits(tree, captured))
    tests/test_land.py:4559:    monkeypatch.setattr(factory, "_claude", fake)
    tests/test_modules.py:914:SHARED_CHILDREN = {"_run_check", "_claude"}
    tests/test_train.py:1289:    monkeypatch.setattr(factory, "_claude", fake)

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''def _claude(
        argv: list[str], cwd: Path, weight: int = 1
    ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:''','''def _claude(
        argv: list[str], cwd: Path
    ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:''')
    rep('''    environment is `child_env()` with the share of the `weight` its caller holds in the machine's
        pool (355 R11), so a builder's own runs leave room for the steps beside it, and that weight in
        `MACHINE_HELD` (R7), so a `check` it runs counts it; `--by autopilot` and a train's in-loop
        steps stay the loops' alone, whatever a session runs with its `Bash`."""
        slots = load_config(cwd)[0]["machine"]["slots"]''','''    environment is `child_env()` with the share of the weight `agent_hold()` holds for it in the
        machine's pool (355 R11), so a builder's own runs leave room for the steps beside it, and
        that weight in `MACHINE_HELD` (R7), so a `check` it runs counts it; `--by autopilot` and a
        train's in-loop steps stay the loops' alone, whatever a session runs with its `Bash`."""
        slots = load_config(cwd)[0]["machine"]["slots"]
        weight = AGENT_HOLD["weight"] or 1''')
    rep('''def holds(role: str, reply: str, task: str | None = None) -> bool:''','''# The weight this process's agent session holds in the machine's pool while `agent_hold()`'s block
    # runs, 0 outside it: what `_claude()` tells the session it may use.
    AGENT_HOLD = {"weight": 0}


    @contextmanager
    def agent_hold(
        root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal"
    ) -> Iterator[tuple[int | None, float]]:
        """`machine_slots()` for an agent session (355 R4): `kind` `agent`, or `ui-agent` for a UI
        reviewer whose hold covers its screenshots, its weight in `AGENT_HOLD` for the block."""
        with machine_slots(root, machine, change, kind, level) as got:
            AGENT_HOLD["weight"] = step_weight(kind, machine["slots"], machine["gate_jobs"])
            try:
                yield got
            finally:
                AGENT_HOLD["weight"] = 0


    def _agent_wait_problem(e: SlotWaitExpired) -> str:
        """What an agent past the machine's wait reports (355 R8): the slots or the memory."""
        what = "memory" if isinstance(e, MemoryWaitExpired) else "the machine's slots"
        return f"no agent session ran: {e}, so {what} stayed short past the wait"


    def holds(role: str, reply: str, task: str | None = None) -> bool:''')
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    grep -n "    judged = landing.checks_sha(folder)\[:16\] if task == \"land-checks\" else None\|    code, replies, problem, figures, \*streamed = _claude(argv, root)\|    edited = session_edits(root, folder, role, task, session, watched) if watched else None" plugins/factory/scripts/factory.py
Exit: 0
Output:
    7514:    judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None
    7598:    code, replies, problem, figures, *streamed = _claude(argv, root)
    7599:    edited = session_edits(root, folder, role, task, session, watched) if watched else None

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    a = s.index('    judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None\n')
    a = s.index('\n', a) + 1
    b = s.index('    code, replies, problem, figures, *streamed = _claude(argv, root)\n')
    b = s.index('\n', b) + 1
    mid = s[a:b]
    # pieces
    ui_start = mid.index('    if role in UI_REVIEWERS and task in ("review", "land-review", REASK, "land-reask"):\n')
    docs_start = mid.index('    # The docs reviewer reads the base branch\'s list')
    sess_start = mid.index('    sessions = folder / "runs" / f"{agent_name(role)}.sessions"\n')
    closes_start = mid.index('    # Autopilot never runs `start`, so the first agent of a run records `closes:`')
    ui = mid[ui_start:docs_start]
    docs = mid[docs_start:sess_start]
    sess = mid[sess_start:closes_start]
    rest = mid[closes_start:]
    assert mid[:ui_start] == ""
    # split ui block: refusal part stays before the hold
    ui_old_head = '''    if role in UI_REVIEWERS and task in ("review", "land-review", REASK, "land-reask"):
            if not ui_complete(cfg["ui"]):
                return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)
    '''
    assert ui.startswith(ui_old_head)
    ui_body = ui[len(ui_old_head):]
    pre = '''    shooting = role in UI_REVIEWERS and task in ("review", "land-review", REASK, "land-reask")
        if shooting and not ui_complete(cfg["ui"]):
            return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)
    '''
    shots = '    if shooting:\n' + ui_body
    def indent(t):
        return "".join(("    " + l if l.strip() else l) for l in t.splitlines(True))
    hold = '''    # The session's weight in the machine's pool (355 R4), taken once nothing that needs no hold
        # is left to refuse it, before the screenshots and anything the run records, and held until
        # the session ends; past the wait, a problem, the folder as it was (R8).
        level = "land" if task in LAND_TASKS else "normal"
        hold = ExitStack()
        try:
            hold.enter_context(
                agent_hold(root, cfg["machine"], folder.name, "ui-agent" if shooting else "agent", level)
            )
        except SlotWaitExpired as e:
            out = {"change": folder.name, "task": task, "role": role}
            return emit({**out, "problem": _agent_wait_problem(e)}, 1)
        with hold:
    '''
    new_mid = pre + docs + sess + hold + indent(shots + rest)
    s = s[:a] + new_mid + s[b:]
    p.write_text(s)
    EOF
    grep -n "^from contextlib\|^import contextlib" plugins/factory/scripts/factory.py
Exit: 0
Output:
    128:from contextlib import contextmanager, nullcontext, suppress

### Call 55

Command:
    sed -i '' 's/^from contextlib import contextmanager, nullcontext, suppress$/from contextlib import ExitStack, contextmanager, nullcontext, suppress/' plugins/factory/scripts/factory.py && grep -n "^from contextlib" plugins/factory/scripts/factory.py && sed -n '/    shooting = role in UI_REVIEWERS/,/    edited = session_edits(root, folder/p' plugins/factory/scripts/factory.py
Exit: 0
Output:
            if task in LAND_TASKS:
                where = {"land": land_round(folder)}
            elif task in ("mend", REASK):
                where = {"round": mend_round(state, role)}
            elif task in ("decided", "direct"):
                where = {"round": state["round"] or state["built"]}
            else:
                where = {"round": state["round"]}
            first = state.get("first") or 1
            rnd, land = where.get("round"), where.get("land")
            purpose = purpose_of(task, role, rnd, first, land, cost_rows(folder))
            tagged = {"purpose": purpose, "task": task, **where}
            # What the person and the script alone write, as the session finds it, for an agent that
            # can edit: read again the moment it ends, before the script writes anything (276).
            watched = watched_texts(folder) if role in EDITS_ROLES else None
            started = _utc_now()
            # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
            code, replies, problem, figures, *streamed = _claude(argv, root)
        edited = session_edits(root, folder, role, task, session, watched) if watched else None
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    # autopilot agent
    rep('''    session = str(uuid.uuid4())
        sessions = run / "runs" / f"{role}.sessions"
        sessions.parent.mkdir(parents=True, exist_ok=True)
        with sessions.open("a", encoding="utf-8", newline="\\n") as f:
            f.write(session + "\\n")
        cfg, _ = load_config(main)
        argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{role}", "--model", AUTOPILOT_MODEL]
        argv += ["--permission-mode", cfg["mode"], "--output-format", "stream-json", "--verbose"]
        argv += ["--session-id", session]
        started = _utc_now()
        code, replies, problem, figures, *_ = _claude(argv, main)
    ''','''    cfg, _ = load_config(main)
        # Its weight in the machine's pool (355 R4), before anything is written; past the wait, a
        # problem with nothing recorded (R8).
        try:
            with agent_hold(main, cfg["machine"], f"autopilot-{task}"):
                session = str(uuid.uuid4())
                sessions = run / "runs" / f"{role}.sessions"
                sessions.parent.mkdir(parents=True, exist_ok=True)
                with sessions.open("a", encoding="utf-8", newline="\\n") as f:
                    f.write(session + "\\n")
                argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{role}"]
                argv += ["--model", AUTOPILOT_MODEL, "--permission-mode", cfg["mode"]]
                argv += ["--output-format", "stream-json", "--verbose", "--session-id", session]
                started = _utc_now()
                code, replies, problem, figures, *_ = _claude(argv, main)
        except SlotWaitExpired as e:
            return emit({"task": task, "role": role, "problem": _agent_wait_problem(e)}, 1)
    ''')
    rep('''    if refusals:
            return emit({"seed": seed, "refusals": refusals}, 1)
        (folder / "runs").mkdir(parents=True, exist_ok=True)
        if scaffold is not None:
            (folder / "spec.md").write_text(scaffold, encoding="utf-8", newline="\\n")
        if resumed:
            session, how = ids[-1], "--resume"
        else:
            session, how = str(uuid.uuid4()), "--session-id"
            with sessions.open("a", encoding="utf-8", newline="\\n") as f:
                f.write(session + "\\n")
        cfg, _ = load_config(main)
        role = "spec-writer"
        model = model_for(role, cfg, 2, "full")
        argv = ["claude", "-p", seed_spec_prompt(main, folder, words, recheck)]
        argv += ["--agent", f"sdlc-factory:{role}", "--model", model, "--permission-mode", cfg["mode"]]
        argv += ["--output-format", "stream-json", "--verbose", how, session]
        tagged = {"purpose": purpose_of("spec", role, None, 1, None, cost_rows(folder)),
                  "task": "spec", "round": None}  # fmt: skip
        started = _utc_now()
        code, replies, problem, figures, *_ = _claude(argv, main)
    ''','''    if refusals:
            return emit({"seed": seed, "refusals": refusals}, 1)
        cfg, _ = load_config(main)
        role = "spec-writer"
        hold = ExitStack()
        # Its weight in the machine's pool (355 R4), before anything is written (R8).
        try:
            hold.enter_context(agent_hold(main, cfg["machine"], f"seed-{seed}"))
        except SlotWaitExpired as e:
            return emit({"seed": seed, "task": "spec", "role": role,
                         "problem": _agent_wait_problem(e)}, 1)  # fmt: skip
        with hold:
            (folder / "runs").mkdir(parents=True, exist_ok=True)
            if scaffold is not None:
                (folder / "spec.md").write_text(scaffold, encoding="utf-8", newline="\\n")
            if resumed:
                session, how = ids[-1], "--resume"
            else:
                session, how = str(uuid.uuid4()), "--session-id"
                with sessions.open("a", encoding="utf-8", newline="\\n") as f:
                    f.write(session + "\\n")
            model = model_for(role, cfg, 2, "full")
            argv = ["claude", "-p", seed_spec_prompt(main, folder, words, recheck)]
            argv += ["--agent", f"sdlc-factory:{role}", "--model", model]
            argv += ["--permission-mode", cfg["mode"], "--output-format", "stream-json", "--verbose"]
            argv += [how, session]
            tagged = {"purpose": purpose_of("spec", role, None, 1, None, cost_rows(folder)),
                      "task": "spec", "round": None}  # fmt: skip
            started = _utc_now()
            code, replies, problem, figures, *_ = _claude(argv, main)
    ''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py 2>&1 | tail -20
Exit: 0
Output:
    1797 | …ine's pool (355), by `tests/test_machine.py`. `sdlc.py` tries the ticket locks itself
         |                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1798 | …l opens no lock and runs no process.
    1799 | …
         |

    SIM117 Use a single `with` statement with multiple contexts instead of nested `with` statements
       --> tests/test_machine.py:303:9
        |
    301 |               stack.callback(os.close, fd)
    302 |               assert factory._try_lock(fd)
    303 | /         with pytest.raises(factory.SlotWaitExpired) as e:
    304 | |             with factory.machine_slots(root, machine, "008-x", kind):
        | |_____________________________________________________________________^
    305 |                   raise AssertionError("it ran on a full pool")
    306 |       assert not isinstance(e.value, factory.MemoryWaitExpired) and not reads
        |
    help: Combine `with` statements

    Found 6 errors.

### Call 57

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_factory_park.py tests/test_factory_gate.py >/dev/null; uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/ 2>&1 | grep -E "^[A-Z]+[0-9]+ |-->" 
Exit: 0
Output:
    E501 Line too long (104 > 100)
        --> plugins/factory/scripts/factory.py:4968:101
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/factory.py:7573:101
    E501 Line too long (140 > 100)
        --> scripts/factory_records.py:1797:101
    E501 Line too long (111 > 100)
       --> tests/test_factory_gate.py:900:101
    E501 Line too long (101 > 100)
        --> tests/test_factory_gate.py:1196:101
    E501 Line too long (104 > 100)
       --> tests/test_gate_queue.py:153:101
    E501 Line too long (124 > 100)
       --> tests/test_gate_queue.py:167:101
    SIM117 Use a single `with` statement with multiple contexts instead of nested `with` statements
       --> tests/test_machine.py:303:9
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 58

Command:
    sed -n 1793,1800p scripts/factory_records.py; sed -n 4966,4970p plugins/factory/scripts/factory.py; sed -n 7571,7575p plugins/factory/scripts/factory.py
Exit: 0
Output:
    #
    # A waiting gate's ticket and the person's urgent marks, in the git common dir beside the slot
    # locks, under `factory.py`'s names; `read_ticket()`, `read_urgent()` and `queue_order()` are
    # copies of its own, pinned by `tests/test_gate_queue.py`, and `step_weight()`, `slot_range()` and
    # `take_plan()`, which slots a step takes from the machine's pool (355), by `tests/test_machine.py`. `sdlc.py` tries the ticket locks itself
    # (`gate_queue()`, `_hand_slot()`), so this module still opens no lock and runs no process.
    TICKET_NAME = "sdlc-factory-gate-ticket-{}.json"
    TICKET_LOCK = "sdlc-factory-gate-ticket-{}.lock"
            _try_lock(fd)
            ticket = {"change": change, "level": level, "dependents": dependents,
                      "pid": os.getpid(), "since": time.time(), "kind": kind, "weight": weight}  # fmt: skip
            _write_atomic(where / TICKET_NAME.format(token), json.dumps(ticket))
        except BaseException:
                    f"Changed: {', '.join(changed) or 'nothing'}."
                )
            # Autopilot never runs `start`, so the first agent of a run records `closes:` (219): the last
            # check that can refuse, so a refused agent leaves no session and no landing step (228 R6).
            try:

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(f, pairs):
        p=Path(f); s=p.read_text()
        for o,n in pairs:
            assert s.count(o)==1,(f,o[:60]); s=s.replace(o,n)
        p.write_text(s)
    fix("scripts/factory_records.py",[('''# copies of its own, pinned by `tests/test_gate_queue.py`, and `step_weight()`, `slot_range()` and
    # `take_plan()`, which slots a step takes from the machine's pool (355), by `tests/test_machine.py`. `sdlc.py` tries the ticket locks itself
    # (`gate_queue()`, `_hand_slot()`), so this module still opens no lock and runs no process.''','''# copies of its own, pinned by `tests/test_gate_queue.py`, and `step_weight()`, `slot_range()` and
    # `take_plan()`, which slots a step takes from the machine's pool (355), by
    # `tests/test_machine.py`. `sdlc.py` tries the ticket locks itself (`gate_queue()`,
    # `_hand_slot()`), so this module still opens no lock and runs no process.''')])
    fix("plugins/factory/scripts/factory.py",[('''        ticket = {"change": change, "level": level, "dependents": dependents,
                      "pid": os.getpid(), "since": time.time(), "kind": kind, "weight": weight}  # fmt: skip''','''        ticket = {"change": change, "level": level, "dependents": dependents,
                      "pid": os.getpid(), "since": time.time(), "kind": kind,
                      "weight": weight}  # fmt: skip'''),('''        # Autopilot never runs `start`, so the first agent of a run records `closes:` (219): the last
            # check that can refuse, so a refused agent leaves no session and no landing step (228 R6).''','''        # Autopilot never runs `start`, so the first agent of a run records `closes:` (219): the
            # last check that can refuse, so a refused agent leaves no session and no landing step
            # (228 R6).''')])
    fix("tests/test_machine.py",[('''        with pytest.raises(factory.SlotWaitExpired) as e:
                with factory.machine_slots(root, machine, "008-x", kind):
                    raise AssertionError("it ran on a full pool")''','''        with (
                pytest.raises(factory.SlotWaitExpired) as e,
                factory.machine_slots(root, machine, "008-x", kind),
            ):
                raise AssertionError("it ran on a full pool")''')])
    EOF
    sed -n 150,170p tests/test_gate_queue.py; sed -n 895,905p tests/test_factory_gate.py; sed -n 1192,1198p tests/test_factory_gate.py
Exit: 0
Output:
        time.sleep(float(sys.argv[6]))
    """
    import importlib.util, sys, time
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    with factory.machine_slots(Path(sys.argv[2]), factory.machine_of(1, 1), "008-reopen-drafts") as (slot, waited):
        print(f"held {slot}", flush=True)
        time.sleep(60)
    """



    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("cores", "weight", "slots", "share"),
        [(18, 9, 18, 9), (18, 1, 1, 18), (18, 4, 6, 12), (3, 1, 4, 1), (None, 1, 1, 1), (None, 3, 4, 1)],
    )  # fmt: skip
    def test_the_share_divides_the_cores(monkeypatch, cores, weight, slots, share) -> None:

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(f, pairs):
        p=Path(f); s=p.read_text()
        for o,n in pairs:
            assert s.count(o)==1,(f,o[:60]); s=s.replace(o,n)
        p.write_text(s)
    fix("tests/test_gate_queue.py",[
    ('''with factory.machine_slots(Path(sys.argv[2]), factory.machine_of(1, 1), "001-holder") as (slot, waited):''',
    '''one = factory.machine_of(1, 1)
    with factory.machine_slots(Path(sys.argv[2]), one, "001-holder") as (slot, waited):'''),
    ('''with factory.machine_slots(Path(sys.argv[2]), factory.machine_of(1, 1), sys.argv[3], "gate", sys.argv[4]) as (slot, waited):''',
    '''one = factory.machine_of(1, 1)
    with factory.machine_slots(Path(sys.argv[2]), one, sys.argv[3], "gate", sys.argv[4]) as (slot, _):''')])
    fix("tests/test_factory_gate.py",[
    ('''with factory.machine_slots(Path(sys.argv[2]), factory.machine_of(1, 1), "008-reopen-drafts") as (slot, waited):''',
    '''one = factory.machine_of(1, 1)
    with factory.machine_slots(Path(sys.argv[2]), one, "008-reopen-drafts") as (slot, waited):'''),
    ('''    [(18, 9, 18, 9), (18, 1, 1, 18), (18, 4, 6, 12), (3, 1, 4, 1), (None, 1, 1, 1), (None, 3, 4, 1)],
    )  # fmt: skip''','''    [(18, 9, 18, 9), (18, 1, 1, 18), (18, 4, 6, 12), (3, 1, 4, 1), (None, 1, 1, 1),
         (None, 3, 4, 1)],
    )  # fmt: skip''')])
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/factory_records.py tests/ >/dev/null; uv run --group dev ruff check plugins/ scripts/ tests/ 2>&1 | tail -3
Exit: 0
Output:
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_factory_gate.py. Call Read before editing.]

### Call 61

Command:
    sed -n 425,470p tests/factory_helpers.py; git grep -n 'cmd_agent, root, "008", "build"' tests/ | head -5
Exit: 0
Output:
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
    tests/test_autopilot.py:1763:    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    tests/test_autopilot.py:1769:        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    tests/test_autopilot.py:1797:        _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    tests/test_autopilot.py:1933:    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    tests/test_evidence_record.py:223:    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)

### Call 62

Command:
    sed -n 1740,1800p tests/test_autopilot.py; sed -n 1895,1940p tests/test_autopilot.py
Exit: 0
Output:
    def test_an_agent_run_reads_the_closes_once(tmp_path, capsys, monkeypatch) -> None:
        """228 R7: one `agent` run reads the ledger's `closes:` rows twice (`recorded_closes()`): once
        for its reading (`loop_state()`'s `intent_closes()`), once to record them (`record_closes()`),
        a small file read twice a session, which a cache would hardly save; never once a line."""
        root = _change(tmp_path)
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        text = intent.read_text(encoding="utf-8")
        intent.write_text(text.replace("\nidea:", "\ncloses: [12]\nidea:"), encoding="utf-8")
        real, reads = factory.recorded_closes, []
        monkeypatch.setattr(factory, "recorded_closes", lambda f: reads.append(f) or real(f))
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Done.\n"], None, None))
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        assert len(reads) == 2, reads
        assert factory.recorded_closes(root / ".sdlc" / "work" / NAME) == ["[12]"], "it was recorded"


    def test_a_real_step_passes_by_autopilot_and_an_agents_env_never_does(
        tmp_path, monkeypatch

### Call 63

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- agents (R4, R7, R8, R9, R11)


    def _hold_all(stack: ExitStack, root: Path, slots: int) -> None:
        """Hold every slot of a pool of `slots` from this process, as steps elsewhere would."""
        for k in range(slots):
            fd = os.open(_common(root) / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
            stack.callback(factory._unlock, fd)


    def _files(folder: Path) -> dict[str, bytes]:
        return {p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(folder.rglob("*"))
                if p.is_file()}  # fmt: skip


    BUILT = "Built it.\n\n## Evidence\n\n$ true\n"


    def _agent_change(tmp_path: Path, monkeypatch, slots: int = 4) -> Path:
        root = _change(tmp_path)
        _on_main(root, f"[machine]\nslots = {slots}\n")
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        return root


    def test_an_agent_past_the_wait_leaves_the_folder_as_it_was(tmp_path, capsys, monkeypatch):
        """R4, R8: with the pool full, no session starts; past the wait the agent reports a problem
        naming the machine's slots and leaves the change's folder as it found it: no sessions line, no
        landing or mend record, no cost row."""
        root = _agent_change(tmp_path, monkeypatch)
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        ran = []
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: ran.append(argv) or (0, [BUILT]))
        before = _files(folder)
        with ExitStack() as stack:
            _hold_all(stack, root, 4)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 1 and "the machine's slots" in out["problem"], out
        assert not ran and _files(folder) == before
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and ran, out


    def test_an_agents_wait_is_not_in_its_time(tmp_path, capsys, monkeypatch) -> None:
        """R9: an agent's cost row starts its clock once its hold is taken, never while it waited."""
        root = _agent_change(tmp_path, monkeypatch)
        folder = root / ".sdlc" / "work" / NAME
        taken = []
        real = factory.machine_slots

        @contextmanager
        def slots(*a, **k):
            with real(*a, **k) as got:
                taken.append(factory._utc_now())
                yield got

        def session(argv, cwd):
            return 0, [BUILT], None, {"cost": 0.1, "turns": 1, "tokens": {}}

        monkeypatch.setattr(factory, "machine_slots", slots)
        monkeypatch.setattr(factory, "_claude", session)
        with ExitStack() as stack:
            _hold_all(stack, root, 4)
            stack.pop_all().close()
        monkeypatch.setattr(factory, "_utc_now", _ticking(factory._utc_now))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and taken, out
        rows = factory.cost_rows(folder)
        assert rows and rows[-1]["started"] >= taken[0], (rows, taken)


    def _ticking(real):
        """`_utc_now()` a second later at each call, so an order of stamps can be read."""
        calls = []

        def now() -> str:
            calls.append(1)
            when = datetime.strptime(real(), "%Y-%m-%dT%H:%M:%SZ") + timedelta(seconds=len(calls))
            return when.strftime("%Y-%m-%dT%H:%M:%SZ")

        return now


    def test_a_check_inside_an_agent_counts_the_agents_hold(tmp_path, capfd, monkeypatch) -> None:
        """R7: a `check` started with `SDLC_MACHINE_HELD` waits only for the gate's weight less what
        its agent holds; without it, the whole gate's weight."""
        root = _agent_change(tmp_path, monkeypatch)
        _gate_config(root, "echo checked")
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(4)
        # A pool of 4: the gate weighs 3 on slots 0 to 2, the agents' room is 2 and 3, both held.
        with ExitStack() as stack:
            for n in range(2):
                stack.enter_context(factory.machine_slots(root, machine, f"00{n}-agent", "agent"))
            monkeypatch.delenv(factory.MACHINE_HELD, raising=False)
            assert factory.cmd_check(root, "008") == 1
            assert "no 3 gate slots came free" in capfd.readouterr().err
            monkeypatch.setenv(factory.MACHINE_HELD, "1")
            assert factory.cmd_check(root, "008") == 0
            assert "checked" in capfd.readouterr().out


    def test_no_host_command_sees_the_agents_hold(tmp_path, monkeypatch) -> None:
        """R7: the agent's session is told the weight it holds; `child_env()`, every host command's
        environment, never carries it, even when this process has it."""
        root = _agent_change(tmp_path, monkeypatch)
        monkeypatch.setenv(factory.MACHINE_HELD, "2")
        assert factory.MACHINE_HELD not in factory.child_env()
        assert factory.MACHINE_HELD not in factory.child_env(3)
        name = factory.MACHINE_HELD
        done = factory._run_check(tmp_path, f'printf %s "${{{name}-unset}}"', True, 1)
        assert done.stdout == "unset", done
        seen = []

        def run(argv, *a, **k):
            seen.append(k.get("env"))
            return subprocess.CompletedProcess(argv, 0, "", "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        with factory.agent_hold(root, factory.machine_of(4), NAME, "ui-agent"):
            factory._claude(["claude"], root)
        assert seen[-1][factory.MACHINE_HELD] == "2"
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    s=s.replace('''from contextlib import ExitStack
    from pathlib import Path

    import pytest
    from factory_helpers import ROOT, _change, _on_main, factory
    ''','''from contextlib import ExitStack, contextmanager
    from datetime import datetime, timedelta
    from pathlib import Path

    import pytest
    from factory_helpers import NAME, ROOT, _change, _gate_config, _on_main, _run, factory
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -20
Exit: 0
Output:
            line. A failed session files no reply, only its figures when it reported any, and is
                        why = f"the screenshots failed, so the {role} review doesn't run blind: "
    E           ValueError: not enough values to unpack (expected at least 4, got 2)
    FAILED tests/test_machine.py::test_an_agent_past_the_wait_leaves_the_folder_as_it_was
    1 failed, 67 passed in 12.05s

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    for o,n in [('''lambda argv, cwd: ran.append(argv) or (0, [BUILT]))''','''lambda argv, cwd: ran.append(argv) or (0, [BUILT], None, None))'''),
    ('''    with ExitStack() as stack:
            _hold_all(stack, root, 4)
            stack.pop_all().close()
        monkeypatch.setattr(factory, "_utc_now"''','''    monkeypatch.setattr(factory, "_utc_now"''')]:
        assert s.count(o)==1; s=s.replace(o,n)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -20
Exit: 0
Output:
    68 passed in 12.00s

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False) -> tuple[int, dict | None, str]:
        """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
        JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin.
        `pinned` stops `sdlc.py` handing the command to a change's own `scripts/` (`OWN_SCRIPT_ENV`),
        so this version answers it too."""''','''def _sdlc(
        args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None
    ) -> tuple[int, dict | None, str]:
        """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
        JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin.
        `pinned` stops `sdlc.py` handing the command to a change's own `scripts/` (`OWN_SCRIPT_ENV`),
        so this version answers it too; `cpus`, a step's share of the machine, is set as `SDLC_CPUS`
        over any value already there, for the acceptance checks `accept` runs (355 R11)."""''')
    rep('''    if pinned:
            env[OWN_SCRIPT_ENV] = "factory"
        try:
            done = subprocess.run(
                [*argv, str(path), *args]''','''    if pinned:
            env[OWN_SCRIPT_ENV] = "factory"
        if cpus is not None:
            env[SDLC_CPUS] = str(cpus)
        try:
            done = subprocess.run(
                [*argv, str(path), *args]''')
    rep('''UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV")''','''UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)''')
    rep('''    as a stop. Before
        the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
        after, `recheck`, its own step after the gate."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        path = accept_path(folder)
        if why := _unvouched_refusal(root, folder, path):
            return emit({"change": folder.name, "refusals": [why]}, 1)
        build = accept_build(root, folder)
        _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
        out, why = _accept_attempt(root, folder, build, _accept_by())
        if why:''','''    as a stop. Before
        the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
        after, `recheck`, its own step after the gate. Both after it holds an accept's weight in the
        machine's pool at `land` (355 R4): past the wait, a refusal with nothing recorded (R8)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        path = accept_path(folder)
        if why := _unvouched_refusal(root, folder, path):
            return emit({"change": folder.name, "refusals": [why]}, 1)
        build = accept_build(root, folder)
        machine = load_config(root)[0]["machine"]
        try:
            with machine_slots(root, machine, folder.name, "accept", "land"):
                _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
                cpus = accept_share(machine)
                out, why = _accept_attempt(root, folder, build, _accept_by(), cpus)
        except SlotWaitExpired as e:
            why = f"{e}, so no check ran and nothing was recorded"
        if why:''')
    rep('''def _accept_attempt(
        root: Path, folder: Path, build: str, by: str | None = None
    ) -> tuple[dict, str | None]:
        """Run change `folder`'s acceptance checks through `sdlc.py accept` and add the attempt on
        `build` to `build/land-accept.md`, vouched: what `cmd_accept()` and `cmd_precheck()` both run.
        `sdlc.py accept`'s JSON with the `verdict`, `attempt` and `to`; or why nothing was recorded."""
        path = accept_path(folder)
        code, found, said = _sdlc(["accept", folder.name], root)''','''def accept_share(machine: dict) -> int:
        """An accept's share of the machine, for its acceptance checks' `SDLC_CPUS` (355 R11)."""
        weight = step_weight("accept", machine["slots"], machine["gate_jobs"])
        return machine_share(weight, machine["slots"])


    def _accept_attempt(
        root: Path, folder: Path, build: str, by: str | None = None, cpus: int | None = None
    ) -> tuple[dict, str | None]:
        """Run change `folder`'s acceptance checks through `sdlc.py accept`, told `cpus` as their
        `SDLC_CPUS`, and add the attempt on `build` to `build/land-accept.md`, vouched: what
        `cmd_accept()` and `cmd_precheck()` both run, each holding its weight in the machine's pool.
        `sdlc.py accept`'s JSON with the `verdict`, `attempt` and `to`; or why nothing was recorded."""
        path = accept_path(folder)
        code, found, said = _sdlc(["accept", folder.name], root, cpus=cpus)''')
    p.write_text(s)

    p=Path("plugins/factory/scripts/landing.py"); s=p.read_text()
    rep('''    since = factory._utc_now()
        found, why = factory._accept_attempt(root, folder, build, factory.PRECHECK_BY)
        if why:''','''    # An accept's weight in the machine's pool (355 R4), its wait never in `since` (R9); past
        # the wait, a refusal with nothing recorded (R8).
        machine = factory.load_config(root)[0]["machine"]
        try:
            with factory.machine_slots(root, machine, folder.name, "accept", "normal"):
                since = factory._utc_now()
                cpus = factory.accept_share(machine)
                found, why = factory._accept_attempt(root, folder, build, factory.PRECHECK_BY, cpus)
        except factory.SlotWaitExpired as e:
            why = f"{e}, so no check ran and nothing was recorded"
        if why:''')
    rep('''    `factory.accept_build()`, adding the run's `since` and `until` to `runs/ready-waits.jsonl`''','''    `factory.accept_build()`, holding an accept's weight in the machine's pool while they run
        (355), adding the run's `since` and `until` to `runs/ready-waits.jsonl`''')
    p.write_text(s)
    EOF
    grep -n "^MACHINE_HELD\|^UNSET_FOR_SDLC" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5263:MACHINE_HELD = "SDLC_MACHINE_HELD"
    7838:UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)

### Call 66

Command:
    git grep -n "def test.*precheck" tests/ | head -5; git grep -n "def _prechecked\|def _precheck" tests/ | head
Exit: 0
Output:
    tests/test_autopilot.py:390:def test_autopilot_takes_precheck(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_depth.py:384:def test_build_question_names_the_precheck(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:285:def test_verdicts_names_precheck_before_handback(tmp_path, capsys) -> None:
    tests/test_land.py:2240:def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
    tests/test_land.py:2263:def test_precheck_holds_a_check_off_the_list(tmp_path, capsys) -> None:

### Call 67

Command:
    sed -n 2195,2262p tests/test_land.py; git grep -n "def test.*accept" tests/test_land.py | head -5
Exit: 0
Output:
        (folder / "checks.md").write_text(CHECKS.replace("true", "grep -q three README.md"), "utf-8")
        code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
        assert (code, out["verdict"]) == (0, "PASS"), out
        record = folder / "build" / "land-accept.md"
        attempts = factory.read_gate_file(record)["attempts"]
        assert [a["verdict"] for a in attempts] == ["FAIL", "PASS"]
        assert attempts[-1]["build"] == factory.accept_build(tree, folder)
        assert factory.vouched(tree, folder, record)
        assert not (folder / factory.LAND_STEP).exists() and not (folder / factory.LAND_TIMES).exists()
        rows = [json.loads(line) for line in (folder / factory.READY_WAITS).read_text().splitlines()]
        assert len(rows) == 2 and {r["cause"] for r in rows} == {"checks"}
        assert all(r["since"] <= r["until"] for r in rows)


    @needs_uv
    tests/test_land.py:768:def test_a_change_with_acceptance_checks_or_undone_items_is_in_the_batch_behind_the_persons_yes(
    tests/test_land.py:1156:def test_a_person_step_is_never_an_acceptance_check(tmp_path, capsys) -> None:
    tests/test_land.py:2161:def test_factory_accept_records_sdlc_accepts_verdict(tmp_path, capsys) -> None:
    tests/test_land.py:2350:def test_a_precheck_attempt_is_no_accept_stop(tmp_path, capsys, checks) -> None:
    tests/test_land.py:2378:def test_only_a_persons_accept_is_a_stop(tmp_path, capsys, monkeypatch) -> None:

### Call 68

Command:
    grep -n "def read_decision" -A12 plugins/factory/scripts/factory.py | head -20; grep -n "def _build_report" -A8 tests/factory_helpers.py
Exit: 0
Output:
    2528-    changes still kept, or that stopped early (`early_stop()`), only an ESCALATE that asks the
    2529-    person to reconsider the approach will do."""
    2530-    path = folder / "decision.md"
    2531-    if not path.is_file():
    2532-        return None, None
    2533-    text = path.read_text(encoding="utf-8")
    2534-    lines = text.splitlines()
    2535-    found = opening(lines, DECISION_RE)
    2536-    if not found:
    2537-        return None, NO_DECISION
    2538-    m = found[1]
    125:def _build_report(root: Path, n: int, *lines: str) -> None:
    126-    folder = root / ".sdlc" / "work" / NAME / "build"
    127-    folder.mkdir(parents=True, exist_ok=True)
    128-    text = "Built slice 1.\n" + "".join(lines) + EVIDENCE
    129-    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    130-    _recorded(folder / f"round-{n}.md")
    131-
    132-
    133-def said_calls(text: str) -> list[dict]:

### Call 69

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- every kind of step (R4, R8, R9, R11)

    CHECKS = "# Checks\n\n## It holds\n\nWhy.\n\n```sh\ntrue\n```\n"
    PASSED = {"passed": True, "checks": [{"name": "It holds", "exit": 0, "passed": True}]}


    def _stage(folder: Path, stage: str) -> None:
        intent = folder / "intent.md"
        text = intent.read_text(encoding="utf-8")
        now = next(ln for ln in text.splitlines() if ln.startswith("stage: "))
        intent.write_text(text.replace(now, f"stage: {stage}", 1), encoding="utf-8")


    def _step_change(tmp_path: Path, monkeypatch, kind: str, slots: int = 6) -> tuple[Path, list]:
        """A change ready for a step of `kind`, its pool `slots`, and what each run of the step's
        command, session or `sdlc.py accept` told it of its share (`SDLC_CPUS`), one item a run."""
        root = _agent_change(tmp_path, monkeypatch, slots)
        folder = root / ".sdlc" / "work" / NAME
        told: list = []
        seen = tmp_path / "cpus"
        write = f'printf %s "$SDLC_CPUS" >> "{seen.as_posix()}"; printf " " >> "{seen.as_posix()}"'
        _gate_config(root, write, f"build = {json.dumps(write)}\n")
        _build_report(root, 1)
        (folder / "reviews" / "land-1").mkdir(parents=True)
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        (folder / "decision.md").write_text("DECISION: READY\n\nIt holds.\n", encoding="utf-8")
        _stage(folder, "test" if kind == "accept" else "build")

        def sdlc(args, cwd, *, pinned=False, cpus=None):
            told.append(str(cpus))
            return 0, dict(PASSED), ""

        def run(argv, *a, **k):
            told.append(k["env"]["SDLC_CPUS"])
            return subprocess.CompletedProcess(argv, 0, json.dumps({"type": "result"}), "")

        monkeypatch.setattr(factory, "_sdlc", sdlc)
        monkeypatch.setattr(factory, "_claude", _claude_told(told))
        monkeypatch.setattr(factory, "_told_file", seen, raising=False)
        return root, told


    def _claude_told(told: list):
        """A stand-in for `_claude()` that notes the share the real one would give its session."""

        def session(argv, cwd):
            slots = factory.load_config(cwd)[0]["machine"]["slots"]
            told.append(str(factory.machine_share(factory.AGENT_HOLD["weight"] or 1, slots)))
            return 0, [BUILT], None, None

        return session


    STEPS = {
        "gate": lambda root: factory.cmd_gate(root, "008"),
        "land": lambda root: factory.cmd_gate(root, "008", True),
        "land-build": lambda root: factory.cmd_gate(root, "008", True, build=True),
        "check": lambda root: factory.cmd_check(root, "008"),
        "accept": lambda root: factory.cmd_accept(root, "008"),
        "precheck": lambda root: factory.landing.cmd_precheck(root, "008"),
        "agent": lambda root: factory.cmd_agent(root, "008", "build", None, None),
    }


    def _ran(root: Path, told: list) -> list[str]:
        """Every share a step was told: from its command's file, or from the stand-ins."""
        seen = factory._told_file
        return told + (seen.read_text(encoding="utf-8").split() if seen.is_file() else [])


    @pytest.mark.parametrize("kind", list(STEPS))
    def test_each_kind_of_step_waits_for_its_weight(tmp_path, capfd, monkeypatch, kind) -> None:
        """R4, R8: with the pool full, no step starts its command, session or checks; past the wait
        it runs nothing and fails or refuses, as its kind does; once the pool is free it runs."""
        root, told = _step_change(tmp_path, monkeypatch, kind)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        with ExitStack() as stack:
            _hold_all(stack, root, 6)
            assert STEPS[kind](root) == 1
            assert _ran(root, told) == [], "it started on a full pool"
        capfd.readouterr()
        STEPS[kind](root)
        assert _ran(root, told), capfd.readouterr()


    # A pool of 6 on 18 cores: a gate and an accept weigh 4 of it (12 cores), an agent 1 (3 cores).
    SHARES = {"gate": "12", "land": "12", "land-build": "12", "check": "12", "accept": "12",
              "precheck": "12", "agent": "3"}  # fmt: skip


    @pytest.mark.parametrize("kind", list(STEPS))
    def test_each_step_is_told_its_share(tmp_path, capfd, monkeypatch, kind) -> None:
        """R11: each step's `SDLC_CPUS` is the usable cores times its weight over the pool, over any
        value already set."""
        root, told = _step_change(tmp_path, monkeypatch, kind)
        monkeypatch.setattr(factory, "usable_cores", lambda: 18)
        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        monkeypatch.setenv("SDLC_CPUS", "77")
        STEPS[kind](root)
        assert _ran(root, told) == [SHARES[kind]], capfd.readouterr()


    def test_the_agents_session_is_told_its_share(tmp_path, monkeypatch) -> None:
        """R11: the real `_claude()` sets `SDLC_CPUS` from the weight its hold took: 3 for an agent
        and 6 for a UI reviewer, on 18 cores in a pool of 6."""
        root = _agent_change(tmp_path, monkeypatch, 6)
        monkeypatch.setattr(factory, "usable_cores", lambda: 18)
        monkeypatch.setenv("SDLC_CPUS", "77")
        seen = []

        def run(argv, *a, **k):
            seen.append(k["env"]["SDLC_CPUS"])
            return subprocess.CompletedProcess(argv, 0, "", "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        for kind in ("agent", "ui-agent"):
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME, kind):
                factory._claude(["claude"], root)
        assert seen == ["3", "6"]


    def test_an_accept_past_the_wait_records_nothing(tmp_path, capfd, monkeypatch) -> None:
        """R8: `accept` and `precheck` past the wait refuse, with no attempt, landing step or ready
        wait recorded."""
        for kind in ("accept", "precheck"):
            root, told = _step_change(tmp_path / kind, monkeypatch, kind)
            folder = root / ".sdlc" / "work" / NAME
            monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
            before = _files(folder)
            with ExitStack() as stack:
                _hold_all(stack, root, 6)
                capfd.readouterr()
                assert STEPS[kind](root) == 1
            out = json.loads(capfd.readouterr().out)
            assert "nothing was recorded" in out["refusals"][0], out
            assert _files(folder) == before and not told


    def test_a_prechecks_wait_is_not_in_its_ready_wait(tmp_path, capfd, monkeypatch) -> None:
        """R9: the ready wait `precheck` records starts once its hold is taken."""
        root, _ = _step_change(tmp_path, monkeypatch, "precheck")
        folder = root / ".sdlc" / "work" / NAME
        taken = []
        real = factory.machine_slots

        @contextmanager
        def slots(*a, **k):
            with real(*a, **k) as got:
                taken.append(factory._utc_now())
                yield got

        monkeypatch.setattr(factory, "machine_slots", slots)
        monkeypatch.setattr(factory, "_utc_now", _ticking(factory._utc_now))
        assert factory.landing.cmd_precheck(root, "008") == 0, capfd.readouterr()
        [row] = [json.loads(line) for line in (folder / factory.READY_WAITS).read_text().splitlines()]
        assert row["since"] >= taken[0], (row, taken)
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    s=s.replace('''import importlib.util
    import os
    ''','''import importlib.util
    import json
    import os
    ''')
    s=s.replace("from factory_helpers import NAME, ROOT, _change, _gate_config, _on_main, _run, factory\n",
    "from factory_helpers import (\n    NAME,\n    ROOT,\n    _build_report,\n    _change,\n    _gate_config,\n    _on_main,\n    _run,\n    factory,\n)\n")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_machine.py 2>&1 | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Output:
    FAILED tests/test_machine.py::test_each_kind_of_step_waits_for_its_weight[precheck]
    FAILED tests/test_machine.py::test_each_kind_of_step_waits_for_its_weight[agent]
    FAILED tests/test_machine.py::test_each_step_is_told_its_share[precheck] - At...
    FAILED tests/test_machine.py::test_the_agents_session_is_told_its_share - Ass...
    FAILED tests/test_machine.py::test_each_step_is_told_its_share[agent] - Asser...
    FAILED tests/test_machine.py::test_a_prechecks_wait_is_not_in_its_ready_wait
    FAILED tests/test_machine.py::test_an_accept_past_the_wait_records_nothing - ...
    7 failed, 78 passed in 6.89s

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    pairs=[
    ('''    monkeypatch.setattr(factory, "_claude", _claude_told(told))
        monkeypatch.setattr(factory, "_told_file", seen, raising=False)
        return root, told
    ''','''    monkeypatch.setattr(factory, "_claude", _claude_told(told))
        return root, told, seen
    '''),
    ('''def _step_change(tmp_path: Path, monkeypatch, kind: str, slots: int = 6) -> tuple[Path, list]:
        """A change ready for a step of `kind`, its pool `slots`, and what each run of the step's
        command, session or `sdlc.py accept` told it of its share (`SDLC_CPUS`), one item a run."""''',
    '''def _step_change(
        tmp_path: Path, monkeypatch, kind: str, slots: int = 6
    ) -> tuple[Path, list, Path]:
        """A change ready for a step of `kind`, its pool `slots`; what each run of its session or
        `sdlc.py accept` told it of its share (`SDLC_CPUS`), one item a run; and the file its check
        or build command adds what it was told to."""'''),
    ('''    def run(argv, *a, **k):
            told.append(k["env"]["SDLC_CPUS"])
            return subprocess.CompletedProcess(argv, 0, json.dumps({"type": "result"}), "")

        monkeypatch.setattr(factory, "_sdlc", sdlc)''','''    monkeypatch.setattr(factory, "_sdlc", sdlc)'''),
    ('''def _ran(root: Path, told: list) -> list[str]:
        """Every share a step was told: from its command's file, or from the stand-ins."""
        seen = factory._told_file
        return told + (seen.read_text(encoding="utf-8").split() if seen.is_file() else [])''',
    '''def _ran(told: list, seen: Path) -> list[str]:
        """Every share a step was told: from the stand-ins, or from its command's file."""
        return told + (seen.read_text(encoding="utf-8").split() if seen.is_file() else [])'''),
    ]
    for o,n in pairs:
        assert s.count(o)==1,o[:60]; s=s.replace(o,n)
    s=s.replace("root, told = _step_change(","root, told, seen = _step_change(")
    s=s.replace("root, _ = _step_change(","root, _, _ = _step_change(")
    s=s.replace("_ran(root, told)","_ran(told, seen)")
    p.write_text(s)
    EOF
    grep -n "_told_file\|root, told = " tests/test_machine.py; uv run --group dev pytest -q tests/test_machine.py -k "precheck or agent" 2>&1 | grep -E "^E  " | head -20
Exit: 0
Output:
    E       AttributeError: 'list' object has no attribute 'get'
    E       AssertionError: CaptureResult(out='{
    E           "refusals": [
    E             "verdicts says \'precheck\', not \'build\'"
    E           ]
    E         }
    E         ', err='')
    E       assert []
    E        +  where [] = _ran([], PosixPath('<tmp>/pytest-of-<user>/pytest-332/test_each_kind_of_step_waits_f1/cpus'))
    E       AttributeError: 'list' object has no attribute 'get'
    E       AssertionError: CaptureResult(out='{
    E           "refusals": [
    E             "verdicts says \'precheck\', not \'build\'"
    E           ]
    E         }
    E         ', err='')
    E       assert [] == ['3']
    E
    E         Right contains one more item: '3'
    E         Use -v to get more diff

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    pairs=[
    ('''    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        (folder / "decision.md").write_text("DECISION: READY\\n\\nIt holds.\\n", encoding="utf-8")
        _stage(folder, "test" if kind == "accept" else "build")''','''    if kind in ("accept", "precheck"):
            (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
            (folder / "decision.md").write_text("DECISION: READY\\n\\nIt holds.\\n", encoding="utf-8")
        _stage(folder, "test" if kind == "accept" else "build")'''),
    ('''    seen = []

        def run(argv, *a, **k):
            seen.append(k["env"]["SDLC_CPUS"])
            return subprocess.CompletedProcess(argv, 0, "", "")
    ''','''    seen, real = [], factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            seen.append(k["env"]["SDLC_CPUS"])
            return subprocess.CompletedProcess(argv, 0, "", "")
    '''),
    ('''    seen = []

        def run(argv, *a, **k):
            seen.append(k.get("env"))
            return subprocess.CompletedProcess(argv, 0, "", "")
    ''','''    seen, real = [], factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            seen.append(k.get("env"))
            return subprocess.CompletedProcess(argv, 0, "", "")
    '''),
    ]
    for o,n in pairs:
        assert s.count(o)==1,o[:60]; s=s.replace(o,n)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_machine.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Output:
    E       AttributeError: 'list' object has no attribute 'get'
    E       AssertionError: CaptureResult(out='{
    E           "refusals": [
    E             "verdicts says \'gate\', not \'build\'"
    E           ]
    E         }
    E         ', err='')
    E       assert [] == ['3']
    E
    E         Right contains one more item: '3'
    E         Use -v to get more diff
    E       AttributeError: 'list' object has no attribute 'get'
    E       AttributeError: 'list' object has no attribute 'get'
    FAILED tests/test_machine.py::test_each_kind_of_step_waits_for_its_weight[precheck]
    FAILED tests/test_machine.py::test_each_kind_of_step_waits_for_its_weight[agent]
    FAILED tests/test_machine.py::test_each_step_is_told_its_share[precheck] - At...
    FAILED tests/test_machine.py::test_each_step_is_told_its_share[agent] - Asser...
    FAILED tests/test_machine.py::test_a_prechecks_wait_is_not_in_its_ready_wait
    FAILED tests/test_machine.py::test_an_accept_past_the_wait_records_nothing - ...
    6 failed, 79 passed in 6.34s

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    o='''    _build_report(root, 1)
        (folder / "reviews" / "land-1").mkdir(parents=True)
    '''
    n='''    if kind != "agent":
            _build_report(root, 1)
            (folder / "reviews" / "land-1").mkdir(parents=True)
    '''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "test_a_prechecks_wait" 2>&1 | grep -B5 "AttributeError" | head -30
Exit: 0
Output:
            if pre is None:
                return [], f"preflight couldn't be read: {said.strip()[-300:]}"
            part = pre.get("checks") or {}
    >       if part.get("problems"):
               ^^^^^^^^
    E       AttributeError: 'list' object has no attribute 'get'

    plugins/factory/scripts/landing.py:1345: AttributeError

### Call 73

Command:
    sed -n 1330,1360p plugins/factory/scripts/landing.py
Exit: 0
Output:
        pre, said = _preflight(folder, tree)
        if pre is None:
            return [], f"preflight couldn't be read: {said.strip()[-300:]}"
        part = pre.get("checks") or {}
        if part.get("problems"):
            return [], "; ".join(part["problems"])
        return [{"name": c["name"], "command": c["command"]} for c in part.get("checks") or []], None


    # The approver's judgement of a changed `checks.md`, `build/land-<n>.checks.md`: the first line,
    # which the script writes, is the hash of the file it judged; the reply under it opens with its
    # answer (`factory.CHECKS_RE`).
    JUDGED_RE = re.compile(r"^Judged: ([0-9a-f]{16})\s*$")


    def read_checks_record(path: Path) -> dict | None:
        """The approver's judgement in `path`: `judged`, the hash it judged (None when the first line
        isn't one), `answer`, `HARMLESS` or `ESCALATE` when `opening()` reads it and every `CHECKS:`
        line agrees, else None, and `said`, the reply's words after its answer; None with no file."""
        if not path.is_file():

### Call 74

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_machine.py"); s=p.read_text()
    o='''    def sdlc(args, cwd, *, pinned=False, cpus=None):
            told.append(str(cpus))
            return 0, dict(PASSED), ""
    '''
    n='''    def sdlc(args, cwd, *, pinned=False, cpus=None):
            if args[0] == "preflight":
                return 0, {"checks": {"checks": [{"name": "It holds", "command": "true"}]}}, ""
            told.append(str(cpus))
            return 0, dict(PASSED), ""
    '''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_machine.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Output:
    85 passed in 6.92s

### Call 75

Command:
    sed -n 3570,3586p scripts/sdlc.py; grep -n "class SlotTimeout" -A4 scripts/sdlc.py; grep -n "except SlotTimeout" -A8 scripts/sdlc.py; grep -n "_try_lock\b\|def _slot_unlock\|def _ticket_alive\|def _short_of_memory\|def _wait_text" scripts/sdlc.py | head
Exit: 0
Output:
    3582-class MemoryTimeout(SlotTimeout):
    4090:    except SlotTimeout:
    4091-        return _refused(
    4092-            f"no gate slot came free in {_wait_text(SLOT_WAIT)} ({jobs} of {jobs} in use): "
    4093-            "nothing was judged, run it again"
    4094-        )
    4095-    changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
    4096-    verdict = "PASS" if code == 0 and not changed else "FAIL"
    4097-    # Checked again after the slot wait and the run, before the earlier record is read: one
    4098-    # rewritten by hand meanwhile would be vouched along with this attempt.
    3450:# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    3569:def _short_of_memory() -> bool:
    3711:def _try_lock(fd: int) -> bool:
    3734:def _wait_text(seconds: float) -> str:
    3738:def _slot_unlock(fd: int) -> None:
    3749:def _ticket_alive(lock: Path) -> bool:
    3757:        if _try_lock(fd):
    3856:        _try_lock(fd)
    3881:        if _try_lock(fd):
    3990:        # try without waiting is this module's `_try_lock()`; releasing is the same either way,

### Call 76

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/sdlc.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''# The factory's gate slots, which a hand gate shares while `sdlc-factory` is enabled, so the two
    # never run more gates at once than the base branch's `gate_jobs`: a lock on each of
    # `sdlc-factory-gate-<k>.lock` in the git common dir, never `sdlc.lock`. Copies of `factory.py`'s
    # (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    # `_gate_jobs()`, `gate_slot()`, and for the machine's share `SDLC_CPUS` and `cpu_share()`), pinned
    # to it by `tests/test_hand_gate.py`, the lock functions by behaviour. The wait's limit is the hand
    # gate's own: the factory waits for as long as it takes. The hand gate waits its turn in the
    # factory's gate queue (309) as a `normal` ticket, through `factory_records`' copies of its names,
    # parser and order (`tests/test_gate_queue.py`), and `gate_queue()` shows that queue to `status` and
    # the board.''','''# The factory's pool of machine slots (355), which a hand gate shares while `sdlc-factory` is
    # enabled, taking a gate's weight as the factory's gate does: a lock on each of
    # `sdlc-factory-gate-<k>.lock` in the git common dir, never `sdlc.lock`. Copies of `factory.py`'s
    # (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    # `_gate_jobs()` and `_machine()`, `machine_slots()`, and for the machine's share `SDLC_CPUS`,
    # `usable_cores()` and `machine_share()`), pinned to it by `tests/test_hand_gate.py`, the lock
    # functions by behaviour; the weights and which slots a step takes are `factory_records`' copies
    # (`step_weight()`, `slot_range()`, `take_plan()`). The wait's limit is the hand gate's own: the
    # factory waits for as long as it takes. The hand gate waits its turn in the factory's gate queue
    # (309) as a `normal` ticket, through `factory_records`' copies of its names, parser and order
    # (`tests/test_gate_queue.py`), and `gate_queue()` shows that queue to `status` and the board.''')
    rep('''# The share of the machine the hand gate's check is given (237 R4): the usable cores divided by
    # the base branch's `gate_jobs` while the factory is enabled, every usable core without it.
    SDLC_CPUS = "SDLC_CPUS"


    def cpu_share(jobs: int) -> int:
        """The usable cores divided by `jobs`, rounded down, never below 1: `process_cpu_count()` where
        Python has it (affinity and limits), else the affinity's size where the platform has one, else
        `cpu_count()`, else 1."""
        count = getattr(os, "process_cpu_count", None)
        cores = count() if count else None
        if not cores and hasattr(os, "sched_getaffinity"):
            cores = len(os.sched_getaffinity(0))
        cores = cores or os.cpu_count() or 1
        return max(1, cores // max(1, jobs))
    ''','''# The share of the machine the hand gate's check is given (237 R4, 355 R14): a gate's share of the
    # base branch's pool while the factory is enabled, every usable core without it.
    SDLC_CPUS = "SDLC_CPUS"


    def usable_cores() -> int:
        """`factory.py`'s `usable_cores()`: `process_cpu_count()` where Python has it, else the
        affinity's size where the platform has one, else `cpu_count()`, else 1."""
        count = getattr(os, "process_cpu_count", None)
        cores = count() if count else None
        if not cores and hasattr(os, "sched_getaffinity"):
            cores = len(os.sched_getaffinity(0))
        return cores or os.cpu_count() or 1


    def machine_share(weight: int, slots: int) -> int:
        """`factory.py`'s `machine_share()`: the usable cores times `weight` over `slots`, never
        below 1."""
        return max(1, usable_cores() * weight // max(1, slots))
    ''')
    rep('''class SlotTimeout(Exception):
        """No gate slot came free within the hand gate's wait."""''','''class SlotTimeout(Exception):
        """A gate's weight never came free within the hand gate's wait."""''')
    rep('''def _gate_jobs_at(home: Path, trunk: str) -> int:
        """`gate_jobs` as the base branch's `factory.toml` holds it, never the checkout's: a change
        can't give its own gate more room. Anything the factory would refuse, a missing file or one
        that won't parse is `GATE_JOBS_DEFAULT`; `factory.py config` is what warns of a bad value."""
        text = _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""
        try:
            jobs = tomllib.loads(text).get("gate_jobs", GATE_JOBS_DEFAULT)
        except tomllib.TOMLDecodeError:
            return GATE_JOBS_DEFAULT
        if not isinstance(jobs, int) or isinstance(jobs, bool) or jobs < 1:
            return GATE_JOBS_DEFAULT
        return jobs
    ''','''def _machine_at(home: Path, trunk: str) -> dict:
        """The machine's budget as the base branch's `factory.toml` holds it, never the checkout's, as
        `factory.py`'s `_machine()` reads it (355 R14): `slots`, `[machine] slots` else the usable
        cores; `gate_jobs`; and `gate_weight`. A change can't give its own gate more room. Anything the
        factory would refuse, a missing file or one that won't parse is the default; `factory.py
        config` is what warns of a bad value."""
        text = _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""
        try:
            data = tomllib.loads(text)
        except tomllib.TOMLDecodeError:
            data = {}
        jobs = data.get("gate_jobs", GATE_JOBS_DEFAULT)
        if not isinstance(jobs, int) or isinstance(jobs, bool) or jobs < 1:
            jobs = GATE_JOBS_DEFAULT
        table = data.get("machine")
        slots = table.get("slots") if isinstance(table, dict) else None
        if not isinstance(slots, int) or isinstance(slots, bool) or slots < 1:
            slots = usable_cores()
        slots = max(1, slots)
        weight = factory_records.step_weight("gate", slots, jobs)
        return {"slots": slots, "gate_jobs": jobs, "gate_weight": weight}
    ''')
    rep('''def gate_queue(home: Path) -> list[dict]:
        """The gate queue as `status` and the board show it (309 R15, R16): each live ticket in order,
        its `change`, effective `level`, `dependents` and `waited` seconds. Read-only: each ticket
        lock is opened read-only and none is created or removed. Empty outside git."""''','''def gate_queue(home: Path) -> list[dict]:
        """The gate queue as `status` and the board show it (309 R15, R16, 355 R15): each live ticket
        in order, its `change`, effective `level`, `dependents`, `waited` seconds, and the `kind` of
        step and the `weight` it waits to take. Read-only: each ticket lock is opened read-only and
        none is created or removed. Empty outside git."""''')
    rep('''        {"change": t["change"], "level": t["effective"], "dependents": t["dependents"],
             "waited": max(0, int(now - t["since"]))}''','''        {"change": t["change"], "level": t["effective"], "dependents": t["dependents"],
             "waited": max(0, int(now - t["since"])), "kind": t["kind"], "weight": t["weight"]}''')
    rep('''def _take_ticket(common: Path, change: str, dependents: int) -> tuple[str, int]:
        """`factory.py`'s `_take_ticket()` at `normal`: the lock taken first, then the content written
        by temp file and `os.replace()`. Returns the token and the lock's descriptor."""''','''def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
        """`factory.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
        then the content written by temp file and `os.replace()`. Returns the token and the lock's
        descriptor."""''')
    rep('''        ticket = {"change": change, "level": "normal", "dependents": dependents,
                      "pid": os.getpid(), "since": time.time()}  # fmt: skip
            tmp_fd, tmp = tempfile.mkstemp''','''        ticket = {"change": change, "level": "normal", "dependents": dependents,
                      "pid": os.getpid(), "since": time.time(), "kind": "gate",
                      "weight": weight}  # fmt: skip
            tmp_fd, tmp = tempfile.mkstemp''')
    rep('''def _take_place(fds: list[int], place: int) -> tuple[int | None, int]:
        """`factory.py`'s `_take_place()`: one slot when at least `place + 1` are free now, and how
        many it found free, up to `place + 1`."""
        got = []
        for k, fd in enumerate(fds):
            if len(got) > place:
                break
            if _try_lock(fd):
                got.append(k)
        keep = got[0] if len(got) > place else None
        for k in got:
            if k != keep:
                _slot_unlock(fds[k])
        return keep, len(got)
    ''','''def _take_place(
        fds: list[int], queue: list[dict], mine: str, machine: dict
    ) -> tuple[list[int] | None, list[int]]:
        """`factory.py`'s `_take_place()`: the slots `factory_records.take_plan()` gives ticket `mine`
        now, held, and every slot found free; the rest let go."""
        free = [k for k, fd in enumerate(fds) if _try_lock(fd)]
        plan = factory_records.take_plan(queue, mine, set(free), machine["slots"], machine["gate_jobs"])
        for k in free:
            if k not in (plan or []):
                _slot_unlock(fds[k])
        return plan, free
    ''')
    # _hand_slot
    a = s.index("@contextmanager\ndef _hand_slot(")
    b = s.index("def _refused(why: str) -> int:")
    s = s[:a] + '''@contextmanager
    def _hand_slot(
        home: Path, machine: dict, change: str, wait: float
    ) -> Iterator[tuple[int | None, float]]:
        """Hold a gate's weight in the machine's pool (`machine`, `_machine_at()`'s) for the `with`
        block, as `factory.py`'s `machine_slots()` does for a gate, and yield the first slot held (`k`)
        and the seconds waited (0.0 for none). It waits its turn in the gate queue (309 R14): a
        `normal` gate ticket of its weight with its dependents (`_hand_dependents()`), its slots taken
        only when `factory_records.take_plan()` gives them, its ticket gone once it holds them and on
        every other way out, and a dead ticket ahead removed. Slots found free while the machine
        reports memory pressure are let go and memory read again every `MEMORY_POLL`, behind the head
        as at it (317); with none of its slots free, memory is not read. Each wait says so once on
        stderr, naming its limit, and its place again when it changes; the two share one clock: past
        `wait` without its weight, `SlotTimeout`, or `MemoryTimeout` when its slots were free but
        memory short, every descriptor closed. Outside a git repo there are no slots: `(None, 0.0)`."""
        common = _git(home, "rev-parse", "--path-format=absolute", "--git-common-dir")
        if not common:
            yield None, 0.0
            return
        where = Path(common)
        slots, need = machine["slots"], machine["gate_weight"]
        what = "a gate slot" if need == 1 else f"{need} gate slots"
        mine = set(factory_records.slot_range("gate", slots, machine["gate_jobs"]))
        start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
        try:
            for k in range(slots):
                fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
            token, ticket_fd = _take_ticket(where, change, _hand_dependents(home, change), need)
            said = short_said = False
            told = None
            while taken is None:
                queue = _queue_at(where, token, clear=True)
                place = next(i for i, t in enumerate(queue) if t["token"] == token)
                taken, free = _take_place(fds, queue, token, machine)
                if taken is None and not said and time.monotonic() - start < SLOT_GRACE:
                    time.sleep(SLOT_GRACE_POLL)
                    continue
                # Behind the head, a free slot means memory is read too (317), as `machine_slots()`.
                if (taken is not None or mine & set(free)) and _short_of_memory():
                    for k in taken or []:
                        _slot_unlock(fds[k])
                    taken = None
                    if time.monotonic() - start >= wait:
                        raise MemoryTimeout
                    if not short_said:
                        print(f"{change}: waiting for memory (the machine reports memory pressure), "
                              f"up to {_wait_text(wait)}", file=sys.stderr, flush=True)  # fmt: skip
                        short_said = True
                    time.sleep(MEMORY_POLL)
                    continue
                if taken is None:
                    if time.monotonic() - start >= wait:
                        raise SlotTimeout
                    if not said:
                        print(f"{change}: waiting for {what} ({slots - len(free)} of {slots} in use), "
                              f"up to {_wait_text(wait)}", file=sys.stderr, flush=True)  # fmt: skip
                        said = True
                    ticket = queue[place]
                    if (place, ticket["effective"]) != told:
                        told = (place, ticket["effective"])
                        print(f"{change}: place {place + 1} in line for {what} "
                              f"({ticket['effective']}; {ticket['dependents']} open changes wait on "
                              f"it; waited {int(time.monotonic() - start)}s)", file=sys.stderr,
                              flush=True)  # fmt: skip
                    time.sleep(SLOT_POLL)
            _drop_ticket(where, token, ticket_fd)
            token = <redacted>
            waited = round(time.monotonic() - start, 1) if said or short_said else 0.0
            try:
                yield taken[0], waited
            finally:
                for k in taken:
                    _slot_unlock(fds[k])
        finally:
            if token is not None:
                _drop_ticket(where, token, ticket_fd)
            for fd in fds:
                os.close(fd)


    ''' + s[b:]
    rep('''    # With the factory, the hand gate takes one of its slots; without it, none, as before 113.
        jobs = _gate_jobs_at(home, trunk) if factory_enabled(home)[0] else None
        slot = _hand_slot(home, jobs, folder.name, SLOT_WAIT) if jobs else nullcontext((None, 0.0))''','''    # With the factory, the hand gate takes a gate's weight in its pool (355 R14); without it,
        # none, and every core, as before 113.
        machine = _machine_at(home, trunk) if factory_enabled(home)[0] else None
        if machine:
            slot = _hand_slot(home, machine, folder.name, SLOT_WAIT)
            cpus = machine_share(machine["gate_weight"], machine["slots"])
        else:
            slot, cpus = nullcontext((None, 0.0)), usable_cores()''')
    rep('''                    env={**host_env(), SDLC_CPUS: str(cpu_share(jobs or 1))},''','''                    env={**host_env(), SDLC_CPUS: str(cpus)},''')
    rep('''    except SlotTimeout:
            return _refused(
                f"no gate slot came free in {_wait_text(SLOT_WAIT)} ({jobs} of {jobs} in use): "
                "nothing was judged, run it again"
            )''','''    except SlotTimeout:
            slots, need = machine["slots"], machine["gate_weight"]
            what = "gate slot" if need == 1 else f"{need} gate slots"
            return _refused(
                f"no {what} came free in {_wait_text(SLOT_WAIT)} (a pool of {slots}): "
                "nothing was judged, run it again"
            )''')
    rep('''            print(f"    {i}. {q['change']}  {q['level']}  {q['dependents']} open changes wait on "
                      f"it  waited {q['waited']}s")  # fmt: skip''','''            print(f"    {i}. {q['change']}  {q['kind']} ({q['weight']})  {q['level']}  "
                      f"{q['dependents']} open changes wait on it  waited {q['waited']}s")  # fmt: skip''')
    p.write_text(s)
    EOF
    grep -n "_gate_jobs_at\|cpu_share\|jobs" scripts/sdlc.py | grep -v gate_jobs | head; sed -n '/# The gates waiting for a slot (309 R15)/,+3p' scripts/sdlc.py
Exit: 0
Output:
    3603:    if not isinstance(jobs, int) or isinstance(jobs, bool) or jobs < 1:
    3604:        jobs = GATE_JOBS_DEFAULT
    3610:    weight = factory_records.step_weight("gate", slots, jobs)
        # The gates waiting for a slot (309 R15), in the order a freed slot goes to them; left out
        # with none waiting, which is most of the time.
        if queue := a.get("gate_queue"):
            print(f"\n■ Gate queue: {len(queue)}")

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/sdlc.py"); s=p.read_text()
    o='''    # The gates waiting for a slot (309 R15), in the order a freed slot goes to them; left out
        # with none waiting, which is most of the time.'''
    n='''    # The steps waiting for the machine's slots (309 R15, 355 R15), each with its kind and weight,
        # in the order freed slots go to them; left out with none waiting, which is most of the time.'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    p=Path("scripts/board.html"); s=p.read_text()
    o='''// The gate queue's strip (309), from `st.gate_queue` alone: each waiting gate in the order a freed
    // slot goes to it, its level, the open changes waiting on it, and its wait. Every node by h().
    function gateQueue(q) {
      if (!q || !q.length) return null;
      return h("div", { class: "queue-strip" }, h("strong", {}, `gate queue: ${q.length}`),
        ...q.map((g, i) => h("span", {},
          `${i + 1}. ${g.change} · ${g.level} · ${plural(g.dependents, "change")} waiting on it · waited ${dur(g.waited)}`)));
    }'''
    n='''// The gate queue's strip (309, 355), from `st.gate_queue` alone: each step waiting for the
    // machine's slots in the order freed slots go to it, its kind and weight, its level, the open
    // changes waiting on it, and its wait. Every node by h().
    function gateQueue(q) {
      if (!q || !q.length) return null;
      return h("div", { class: "queue-strip" }, h("strong", {}, `gate queue: ${q.length}`),
        ...q.map((g, i) => h("span", {},
          `${i + 1}. ${g.change} · ${g.kind} (${plural(g.weight, "slot")}) · ${g.level} · ${plural(g.dependents, "change")} waiting on it · waited ${dur(g.waited)}`)));
    }'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    grep -n "^function plural\|const plural" -A3 scripts/board.html | head
Exit: 0
Output:
    555:const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;
    556-
    557-function card(c) {
    558-  const have = c.artifacts.map((a) => a.replace(/\.md$/, "") + (c.unfilled.includes(a) ? "~" : ""));

### Call 78

Command:
    sed -n 766,870p tests/test_hand_gate.py
Exit: 0
Output:
            assert "waiting for a gate slot" in line, line
            took = threading.Event()

            def claim() -> None:
                with sdlc.closing._main_lock(repo):
                    took.set()

            threading.Thread(target=claim, daemon=True).start()
            assert took.wait(2), "a waiting hand gate blocked `new`"
        finally:
            child.kill()
            child.wait()
            out, err = gate.communicate(timeout=30)
        assert gate.returncode == 0 and json.loads(out)["slot"] == 0, (out, err)


    # ---------------------------------------------------------------- a factory run at test (145 R7)


    def _factory_at(root: Path, stage: str) -> None:

### Call 79

Command:
    grep -n "_hand_slot\|gate_slot\|gate_jobs\|in use\|cpu_share\|usable_cores" tests/test_hand_gate.py
Exit: 0
Output:
    797:    _on_main(repo, "gate_jobs = 2\n")
    829:    with factory.gate_slot(repo, 1, NAME) as (slot, _):
    1056:    `gate_jobs` while the factory is enabled, every usable core without it."""
    1059:    _on_main(repo, "gate_jobs = 2\n")
    1076:            assert sdlc.cpu_share(jobs) == factory.cpu_share(jobs), (cores, jobs)
    1079:    assert sdlc.cpu_share(2) == factory.cpu_share(2) == 2
    1107:    _on_main(repo, "gate_jobs = 1\n")
    1129:    _on_main(repo, "gate_jobs = 1\n")
    1191:# A child waiting for one slot as `factory.gate_slot()` does at `argv[3]`'s level, or through
    1192:# `sdlc._hand_slot()` when `argv[3]` is `hand`, saying when it got it and holding it a moment.
    1200:    slot = mod._hand_slot(Path(sys.argv[2]), 1, "008-reopen-drafts", 60)
    1202:    slot = mod.gate_slot(Path(sys.argv[2]), 1, "009-landing", sys.argv[3])
    1323:        with pytest.raises(sdlc.SlotTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):
    1332:    with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):
    1340:    """317, for 309 R12: `_hand_slot()` as `gate_slot()`: two slots, one held, a live ticket ahead
    1356:        with sdlc._hand_slot(repo, 2, NAME, 60) as (slot, waited):
    1366:    """317: `_hand_slot()` as `gate_slot()`: under pressure, behind the head with a slot free, it
    1372:    slot_line = f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 0.5 seconds"
    1375:        with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):
    1382:            with pytest.raises(sdlc.SlotTimeout) as raised, sdlc._hand_slot(repo, 1, NAME, 0.5):

### Call 80

Command:
    sed -n 1050,1135p tests/test_hand_gate.py
Exit: 0
Output:
        assert code == 0 and out["verdict"] == "PASS", got
        if not factory_on:
            assert not taken and "waiting" not in got.err and out["waited"] == 0.0, got
            return
        assert got.err.count(HAND_MEMORY_LINE + "30 minutes") == 1, got.err
        assert len(taken) == 4 and float(started.read_text()) >= taken[-1]
        assert out["waited"] >= 0.5, out


    def test_a_hand_gate_past_its_memory_wait_refuses(repo, capsys, monkeypatch, tmp_path) -> None:
        """237 R10: still short of memory at `SLOT_WAIT`, the hand gate refuses, runs nothing, and
        leaves the record untouched."""
        _factory_on(monkeypatch)
        _on_main(repo, "gate_jobs = 1\n")
        stamp = tmp_path / "ran"
        _base_check(repo, f'touch "{stamp.as_posix()}"')
        monkeypatch.setattr(sdlc, "SLOT_WAIT", 0.3)
        monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
        _readings(monkeypatch, True)
        capsys.readouterr()

### Call 81

Command:
    sed -n 1188,1300p tests/test_hand_gate.py
Exit: 0
Output:
    def _ticket_count(repo: Path) -> int:
        return len(list(_common(repo).glob("sdlc-factory-gate-ticket-*")))


    def test_the_hand_gate_honours_the_urgent_file(repo) -> None:
        """309 R14, C2: a change the person marked urgent ranks `urgent` in the queue the hand gate,
        `status` and the board read, ahead of an older `normal` ticket with more dependents."""
        common = _common(repo)
        older = sdlc._take_ticket(common, "009-older", 3)
        mine = sdlc._take_ticket(common, NAME, 0)
        try:
            assert [q["change"] for q in sdlc.gate_queue(repo)] == ["009-older", NAME]
            (common / sdlc.factory_records.URGENT_FILE).write_text(
                json.dumps({"changes": {NAME: "2026-12-08T10:00:00Z"}}), encoding="utf-8"
            )
            queue = sdlc.gate_queue(repo)
            assert [(q["change"], q["level"]) for q in queue] == [
                (NAME, "urgent"), ("009-older", "normal")
            ], queue  # fmt: skip

### Call 82

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    ONE = '{"slots": 1, "gate_jobs": 1, "gate_weight": 1}'
    TWO = '{"slots": 2, "gate_jobs": 2, "gate_weight": 1}'
    for f in ["tests/test_hand_gate.py", "tests/test_factory_gate.py"]:
        p=Path(f); s=p.read_text()
        s=re.sub(r'(factory|mod)\.gate_slot\(([^,()]+(?:\([^()]*\))?), (\d), ([^,()]+(?:\[\d\])?), ([^,()]+(?:\[\d\])?)\)',
                 r'\1.machine_slots(\2, \1.machine_of(\3, \3), \4, "gate", \5)', s)
        s=re.sub(r'(factory|mod)\.gate_slot\(([^,()]+(?:\([^()]*\))?), (\d), ([^,()]+)\)',
                 r'\1.machine_slots(\2, \1.machine_of(\3, \3), \4)', s)
        s=re.sub(r'(sdlc|mod)\._hand_slot\(([^,()]+(?:\([^()]*\))?), 1, ', r'\1._hand_slot(\2, ' + ONE.replace('\\','\\\\') + ', ', s)
        s=re.sub(r'(sdlc|mod)\._hand_slot\(([^,()]+(?:\([^()]*\))?), 2, ', r'\1._hand_slot(\2, ' + TWO + ', ', s)
        p.write_text(s)
    p=Path("tests/test_hand_gate.py"); s=p.read_text()
    def rep(o,n):
        global s
        assert s.count(o)==1, o[:70]; s=s.replace(o,n)
    rep('''    _on_main(repo, f"gate_jobs = {jobs}\\n")''','''    _on_main(repo, f"gate_jobs = {jobs}\\n[machine]\\nslots = {jobs}\\n")''')
    rep('''    _factory_on(monkeypatch)
        _gate(repo, capsys)
        before = (_folder(repo) / sdlc.factory_records.HAND_GATE).read_bytes()''','''    _factory_on(monkeypatch)
        _on_main(repo, "[machine]\\nslots = 1\\n")
        _gate(repo, capsys)
        before = (_folder(repo) / sdlc.factory_records.HAND_GATE).read_bytes()''')
    rep('''        "no gate slot came free in 0.5 seconds (1 of 1 in use): nothing was judged, run it again"''','''        "no gate slot came free in 0.5 seconds (a pool of 1): nothing was judged, run it again"''')
    rep('''    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | {"HOME": str(home)}
        child = _hold(HOLD_FACTORY''','''    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | {"HOME": str(home)}
        _on_main(repo, "[machine]\\nslots = 1\\n")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "--allow-empty", "-m", "on the branch")
        child = _hold(HOLD_FACTORY''')
    p.write_text(s)
    EOF
    grep -n "gate_slot\|_hand_slot(" tests/test_hand_gate.py tests/test_factory_gate.py | head -20
Exit: 0
Output:
    tests/test_hand_gate.py:596:# A child that holds slot 0 through `factory.gate_slot()`, says so, holds it `argv[3]` seconds,
    tests/test_hand_gate.py:609:# The same through `sdlc._hand_slot()`, holding slot 0 for 60 seconds.
    tests/test_hand_gate.py:616:with sdlc._hand_slot(Path(sys.argv[2]), {"slots": 1, "gate_jobs": 1, "gate_weight": 1}, "008-reopen-drafts", 60) as (slot, waited):
    tests/test_hand_gate.py:1195:# A child waiting for one slot as `factory.gate_slot()` does at `argv[3]`'s level, or through
    tests/test_hand_gate.py:1196:# `sdlc._hand_slot()` when `argv[3]` is `hand`, saying when it got it and holding it a moment.
    tests/test_hand_gate.py:1204:    slot = mod._hand_slot(Path(sys.argv[2]), {"slots": 1, "gate_jobs": 1, "gate_weight": 1}, "008-reopen-drafts", 60)
    tests/test_hand_gate.py:1327:        with pytest.raises(sdlc.SlotTimeout), sdlc._hand_slot(repo, {"slots": 1, "gate_jobs": 1, "gate_weight": 1}, NAME, 0.5):
    tests/test_hand_gate.py:1336:    with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, {"slots": 1, "gate_jobs": 1, "gate_weight": 1}, NAME, 0.5):
    tests/test_hand_gate.py:1344:    """317, for 309 R12: `_hand_slot()` as `gate_slot()`: two slots, one held, a live ticket ahead
    tests/test_hand_gate.py:1360:        with sdlc._hand_slot(repo, {"slots": 2, "gate_jobs": 2, "gate_weight": 1}, NAME, 60) as (slot, waited):
    tests/test_hand_gate.py:1370:    """317: `_hand_slot()` as `gate_slot()`: under pressure, behind the head with a slot free, it
    tests/test_hand_gate.py:1379:        with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, {"slots": 1, "gate_jobs": 1, "gate_weight": 1}, NAME, 0.5):
    tests/test_hand_gate.py:1386:            with pytest.raises(sdlc.SlotTimeout) as raised, sdlc._hand_slot(repo, {"slots": 1, "gate_jobs": 1, "gate_weight": 1}, NAME, 0.5):
    tests/test_factory_gate.py:280:    """175 R3: each attempt carries `Waited:` right after `Seconds:`, the wait `gate_slot()`
    tests/test_factory_gate.py:939:# A child that holds slot 0 through `sdlc.py`'s `_hand_slot()`, the hand gate's, until killed.
    tests/test_factory_gate.py:946:with sdlc._hand_slot(Path(sys.argv[2]), {"slots": 1, "gate_jobs": 1, "gate_weight": 1}, "009-other", 60) as (slot, waited):

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    ONE = '{"slots": 1, "gate_jobs": 1, "gate_weight": 1}'
    TWO = '{"slots": 2, "gate_jobs": 2, "gate_weight": 1}'
    p=Path("tests/test_hand_gate.py"); s=p.read_text()
    s=s.replace(f'with sdlc._hand_slot(Path(sys.argv[2]), {ONE}, "008-reopen-drafts", 60) as (slot, waited):',
                f'one = {ONE}\nwith sdlc._hand_slot(Path(sys.argv[2]), one, "008-reopen-drafts", 60) as (slot, waited):')
    s=s.replace(f'    slot = mod._hand_slot(Path(sys.argv[2]), {ONE}, "008-reopen-drafts", 60)',
                f'    one = {ONE}\n    slot = mod._hand_slot(Path(sys.argv[2]), one, "008-reopen-drafts", 60)')
    s=s.replace(ONE, "HAND_ONE").replace(TWO, "HAND_TWO")
    s=s.replace("one = HAND_ONE", f"one = {ONE}")
    s=s.replace('''SLOT_FILES = "sdlc-factory-gate-*.lock"''', f'''SLOT_FILES = "sdlc-factory-gate-*.lock"
    # A pool of one slot, or of two with two gates at once, each gate weighing one, as
    # `sdlc._machine_at()` gives it.
    HAND_ONE = {ONE}
    HAND_TWO = {TWO}''')
    p.write_text(s)
    p=Path("tests/test_factory_gate.py"); s=p.read_text()
    s=s.replace(f'with sdlc._hand_slot(Path(sys.argv[2]), {ONE}, "009-other", 60) as (slot, waited):',
                f'one = {ONE}\nwith sdlc._hand_slot(Path(sys.argv[2]), one, "009-other", 60) as (slot, waited):')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/ scripts/ plugins/ > /dev/null; uv run --group dev ruff check tests/ scripts/ plugins/ | grep -E "^[A-Z]+[0-9]+|-->"
Exit: 0
Output:
    E501 Line too long (103 > 100)
       --> tests/test_hand_gate.py:608:101
    E501 Line too long (105 > 100)
        --> tests/test_hand_gate.py:1212:101
    E501 Line too long (103 > 100)
       --> tests/test_machine.py:458:101
    [This command modified 3 files you've previously read: tests/test_machine.py, tests/test_factory_gate.py, tests/test_hand_gate.py. Call Read before editing.]

### Call 84

Command:
    sed -n 608p tests/test_hand_gate.py; sed -n 1212p tests/test_hand_gate.py; sed -n 458p tests/test_machine.py
Exit: 0
Output:
    with factory.machine_slots(Path(sys.argv[2]), factory.machine_of(1, 1), "009-other") as (slot, waited):
        slot = mod.machine_slots(Path(sys.argv[2]), mod.machine_of(1, 1), "009-landing", "gate", sys.argv[3])
    # ---------------------------------------------------------------- every kind of step (R4, R8, R9, R11)

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_hand_gate.py"); s=p.read_text()
    for o,n in [('with factory.machine_slots(Path(sys.argv[2]), factory.machine_of(1, 1), "009-other") as (slot, waited):',
     'one = factory.machine_of(1, 1)\nwith factory.machine_slots(Path(sys.argv[2]), one, "009-other") as (slot, waited):'),
     ('    slot = mod.machine_slots(Path(sys.argv[2]), mod.machine_of(1, 1), "009-landing", "gate", sys.argv[3])',
      '    one = mod.machine_of(1, 1)\n    slot = mod.machine_slots(Path(sys.argv[2]), one, "009-landing", "gate", sys.argv[3])'),
     ("# A child that holds slot 0 through `factory.gate_slot()`","# A child that holds slot 0 through `factory.machine_slots()`"),
     ("# A child waiting for one slot as `factory.gate_slot()` does","# A child waiting for one slot as `factory.machine_slots()` does")]:
        assert s.count(o)==1, o[:50]; s=s.replace(o,n)
    s=s.replace("`_hand_slot()` as `gate_slot()`","`_hand_slot()` as `machine_slots()`")
    p.write_text(s)
    p=Path("tests/test_machine.py"); s=p.read_text()
    s=s.replace("# ---------------------------------------------------------------- every kind of step (R4, R8, R9, R11)","# ---------------------------------------------------------------- each kind (R4, R8, R9, R11)")
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests/ scripts/ plugins/ | tail -1; uv run --group dev pytest -q -n 4 tests/test_hand_gate.py tests/test_factory_gate.py tests/test_gate_queue.py tests/test_board.py tests/test_modules.py 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    Found 2 errors.
    FAILED tests/test_hand_gate.py::test_the_hand_gate_gives_its_check_the_share[factory]
    FAILED tests/test_hand_gate.py::test_the_share_copies_are_the_factorys - Attr...
    FAILED tests/test_hand_gate.py::test_the_hand_gate_honours_the_urgent_file - ...
    FAILED tests/test_gate_queue.py::test_status_shows_the_gate_queue - Assertion...
    FAILED tests/test_factory_gate.py::test_a_factory_gate_waits_for_a_hand_gates_slot
    FAILED tests/test_hand_gate.py::test_the_hand_gate_reads_gate_jobs_as_the_factory_does
    FAILED tests/test_modules.py::test_the_record_readers_live_in_factory_records
    7 failed, 768 passed, 54 skipped in 71.78s (0:01:11)

### Call 86

Command:
    uv run --group dev ruff check tests/ scripts/ plugins/ | grep -A3 -E "^[A-Z]+[0-9]+"; uv run --group dev pytest -q tests/test_factory_gate.py -k hand_gates_slot tests/test_modules.py -k "hand_gates_slot or record_readers" 2>&1 | grep -E "^E  " | head
Exit: 0
Output:
    E501 Line too long (102 > 100)
        --> tests/test_hand_gate.py:1352:101
         |
    1350 |     repo, capsys, monkeypatch
    --
    E501 Line too long (101 > 100)
        --> tests/test_hand_gate.py:1378:101
         |
    1377 | def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch) -> None:
    E           AssertionError: 008-reopen-drafts: waiting for 7 gate slots (1 of 10 in use)
    E
    E           assert '008-reopen-drafts: waiting for a gate slot (1 of 1 in use)' in '008-reopen-drafts: waiting for 7 gate slots (1 of 10 in use)\n'
    E       AssertionError: sdlc.py lacks ['_gate_jobs_at']
    E       assert not ({'BY_STAGE', 'FACTORY_CONFIG', 'FACTORY_STOP_NEEDS', 'GATE_TAIL', 'GATE_TIMEOUT', 'SLOT_NAME', ...} - {'AFTER_BUMP_TIMEOUT', 'AGENT_ROLES', 'ALLOW_RULES', 'ARCHIVE_TARGETS', 'ARTIFACT_ORDER', 'ASIDE_MESSAGE', ...})

### Call 87

Command:
    sed -n 1348,1354p tests/test_hand_gate.py; sed -n 1376,1380p tests/test_hand_gate.py; grep -n "_take_ticket(" tests/test_hand_gate.py tests/test_board.py tests/test_gate_queue.py
Exit: 0
Output:
        dropped just after the hand gate's own appears. Within `SLOT_GRACE` it takes the free slot
        with no wait and says nothing; with no grace it would say it waits."""

    def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch) -> None:
        """317: `_hand_slot()` as `machine_slots()`: under pressure, behind the head with a slot free, it
        says, and gives up on, memory (`MemoryTimeout`), never a busy slot; with every slot held it
        still waits on the slot."""
    tests/test_board.py:4469:    tickets = [factory._take_ticket(common, "001-reopen-drafts", "normal", 1),
    tests/test_board.py:4470:               factory._take_ticket(common, "002-draft-history", "land", 0)]  # fmt: skip
    tests/test_gate_queue.py:452:    token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
    tests/test_gate_queue.py:473:    token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
    tests/test_gate_queue.py:505:    token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
    tests/test_gate_queue.py:555:        token, fd = factory._take_ticket(where, "009-land", "land", 0)
    tests/test_gate_queue.py:607:    token, fd = factory._take_ticket(where, NAME, "normal", 0)
    tests/test_gate_queue.py:673:    tickets = [factory._take_ticket(where, "010-build", "normal", 0),
    tests/test_gate_queue.py:674:               factory._take_ticket(where, NAME, "land", 2)]  # fmt: skip
    tests/test_hand_gate.py:1302:    older = sdlc._take_ticket(common, "009-older", 3)
    tests/test_hand_gate.py:1303:    mine = sdlc._take_ticket(common, NAME, 0)
    tests/test_hand_gate.py:1358:    token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
    tests/test_hand_gate.py:1385:    token, fd = factory._take_ticket(where, "009-ahead", "land", 0)

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(f, pairs):
        p=Path(f); s=p.read_text()
        for o,n in pairs:
            assert s.count(o)==1,(f,o[:70]); s=s.replace(o,n)
        p.write_text(s)
    fix("tests/test_modules.py",[('"SLOT_NAME", "_try_lock", "_gate_jobs_at", "FACTORY_CONFIG"','"SLOT_NAME", "_try_lock", "_machine_at", "FACTORY_CONFIG"')])
    fix("tests/test_factory_gate.py",[('''    root = _change(tmp_path)
        _gate_config(root, "true")
        _build_report(root, 1)
        child = subprocess.Popen(
            [sys.executable, "-c", HOLD_HAND''','''    root = _change(tmp_path)
        _gate_config(root, "true")
        _on_main(root, "[machine]\\nslots = 1\\n")
        _build_report(root, 1)
        child = subprocess.Popen(
            [sys.executable, "-c", HOLD_HAND''')])
    fix("tests/test_hand_gate.py",[
    ('''    """317, for 309 R12: `_hand_slot()` as `machine_slots()`: two slots, one held, a live ticket ahead
        dropped just after the hand gate's own appears.''','''    """317, for 309 R12: `_hand_slot()` as `machine_slots()`: two slots, one held, a live ticket
        ahead dropped just after the hand gate's own appears.'''),
    ('''    """317: `_hand_slot()` as `machine_slots()`: under pressure, behind the head with a slot free, it
        says, and gives up on, memory''','''    """317: `_hand_slot()` as `machine_slots()`: under pressure, behind the head with a slot free,
        it says, and gives up on, memory'''),
    ('''    older = sdlc._take_ticket(common, "009-older", 3)
        mine = sdlc._take_ticket(common, NAME, 0)''','''    older = sdlc._take_ticket(common, "009-older", 3, 1)
        mine = sdlc._take_ticket(common, NAME, 0, 1)'''),
    ('''    """237 R4: the hand gate's check runs with `SDLC_CPUS`: the share of the base branch's
        `gate_jobs` while the factory is enabled, every usable core without it."""
        if factory_on:
            _factory_on(monkeypatch)
        _on_main(repo, "gate_jobs = 2\\n")''','''    """237 R4, 355 R14: the hand gate's check runs with `SDLC_CPUS`: a gate's share of the base
        branch's pool while the factory is enabled (a pool of 6 on 18 cores, a gate weighing 4: 12),
        every usable core without it."""
        if factory_on:
            _factory_on(monkeypatch)
        _on_main(repo, "[machine]\\nslots = 6\\n")'''),
    ('''    assert seen.read_text(encoding="utf-8") == ("9" if factory_on else "18")''','''    assert seen.read_text(encoding="utf-8") == ("12" if factory_on else "18")'''),
    ('''    """237 R5: the variable's name, and the share for the same cores and jobs."""
        assert sdlc.SDLC_CPUS == factory.SDLC_CPUS == "SDLC_CPUS"
        for cores in (None, 1, 3, 18, 64):
            _cores(monkeypatch, cores)
            for jobs in (1, 2, 3, 4, 100):
                assert sdlc.cpu_share(jobs) == factory.cpu_share(jobs), (cores, jobs)
        monkeypatch.delattr(os, "process_cpu_count", raising=False)
        monkeypatch.setattr(os, "sched_getaffinity", lambda pid: {0, 1, 2, 3}, raising=False)
        assert sdlc.cpu_share(2) == factory.cpu_share(2) == 2''','''    """237 R5, 355 R11: the variable's name, the usable cores, and the share for the same cores,
        weight and pool."""
        assert sdlc.SDLC_CPUS == factory.SDLC_CPUS == "SDLC_CPUS"
        for cores in (None, 1, 3, 18, 64):
            _cores(monkeypatch, cores)
            assert sdlc.usable_cores() == factory.usable_cores(), cores
            for weight, slots in ((1, 1), (1, 4), (3, 4), (7, 10), (48, 64), (2, 100)):
                ours, theirs = sdlc.machine_share(weight, slots), factory.machine_share(weight, slots)
                assert ours == theirs, (cores, weight, slots)
        monkeypatch.delattr(os, "process_cpu_count", raising=False)
        monkeypatch.setattr(os, "sched_getaffinity", lambda pid: {0, 1, 2, 3}, raising=False)
        assert sdlc.usable_cores() == factory.usable_cores() == 4'''),
    ('''def test_the_hand_gate_reads_gate_jobs_as_the_factory_does(repo) -> None:
        """R3: from the base branch, never the checkout, a value the factory refuses giving 1."""
        seen = []
        for text in [None, "gate_jobs = 3\\n", "gate_jobs = 0\\n", "gate_jobs = -1\\n",
                     'gate_jobs = "2"\\n', "gate_jobs = true\\n", "gate_jobs = 2.5\\n",
                     'mode = "auto"\\n', "gate_jobs = [\\n"]:  # fmt: skip
            (repo / ".sdlc" / "factory.toml").unlink(missing_ok=True)
            _on_main(repo, text)
            _write(repo / ".sdlc" / "factory.toml", "gate_jobs = 8\\n")
            ours = sdlc._gate_jobs_at(repo, "main")
            assert ours == factory._gate_jobs(repo)[0], text
            seen.append(ours)
        assert seen == [1, 3, 1, 1, 1, 1, 1, 1, 1]''','''def test_the_hand_gate_reads_the_machine_as_the_factory_does(repo, monkeypatch) -> None:
        """R3, 355 R14: `[machine] slots` and `gate_jobs` from the base branch, never the checkout, a
        value the factory refuses giving its default, and the same gate weight."""
        monkeypatch.setattr(sdlc, "usable_cores", lambda: 12)
        monkeypatch.setattr(factory, "usable_cores", lambda: 12)
        seen = []
        for text in [None, "gate_jobs = 3\\n", "gate_jobs = 0\\n", "gate_jobs = -1\\n",
                     'gate_jobs = "2"\\n', "gate_jobs = true\\n", "gate_jobs = 2.5\\n",
                     'mode = "auto"\\n', "gate_jobs = [\\n", "[machine]\\nslots = 4\\n",
                     "gate_jobs = 2\\n[machine]\\nslots = 20\\n", "[machine]\\nslots = 0\\n",
                     '[machine]\\nslots = "4"\\n', "[machine]\\nslots = true\\n", "machine = 3\\n",
                     "[machine]\\nslots = 2.5\\n"]:  # fmt: skip
            (repo / ".sdlc" / "factory.toml").unlink(missing_ok=True)
            _on_main(repo, text)
            _write(repo / ".sdlc" / "factory.toml", "gate_jobs = 8\\n[machine]\\nslots = 99\\n")
            ours = sdlc._machine_at(repo, "main")
            assert ours == factory.load_config(repo)[0]["machine"], text
            seen.append((ours["slots"], ours["gate_jobs"], ours["gate_weight"]))
        assert seen == [(12, 1, 9), (12, 3, 3), *[(12, 1, 9)] * 7, (4, 1, 3), (20, 2, 7),
                        *[(12, 1, 9)] * 5]  # fmt: skip'''),
    ])
    EOF
    grep -n "def test_the_slot_copies_are_the_factorys" -A10 tests/test_hand_gate.py
Exit: 0
Output:
    703:def test_the_slot_copies_are_the_factorys() -> None:
    704-    """R8: the lock files' name, the poll, where `gate_jobs` lives and its default."""
    705-    assert sdlc.SLOT_NAME == factory.SLOT_NAME
    706-    assert sdlc.SLOT_POLL == factory.SLOT_POLL
    707-    assert (sdlc.SLOT_GRACE, sdlc.SLOT_GRACE_POLL) == (factory.SLOT_GRACE, factory.SLOT_GRACE_POLL)
    708-    assert sdlc.FACTORY_CONFIG == factory.CONFIG_FILE
    709-    assert factory.DEFAULTS["gate_jobs"] == sdlc.GATE_JOBS_DEFAULT
    710-    assert sdlc.SLOT_WAIT == sdlc.GATE_TIMEOUT
    711-
    712-
    713-UI_TABLES = [

### Call 89

Command:
    sed -n 4455,4495p tests/test_board.py
Exit: 0
Output:
        dead[1].write_text("", encoding="utf-8")
        tickets = [factory._take_ticket(common, "001-reopen-drafts", "normal", 1),
                   factory._take_ticket(common, "002-draft-history", "land", 0)]  # fmt: skip
        try:
            before = sorted(p.name for p in common.glob("sdlc-factory-gate-*"))
            queue = board.state(repo)["gate_queue"]
            assert [(q["change"], q["level"], q["dependents"]) for q in queue] == [
                ("002-draft-history", "land", 0),
                ("001-reopen-drafts", "normal", 1),
            ], queue
            shown = [(q["change"], q["level"]) for q in sdlc.gate_queue(repo)]
            assert [(q["change"], q["level"]) for q in queue] == shown, "the list status shows"
            assert sorted(p.name for p in common.glob("sdlc-factory-gate-*")) == before
        finally:
            for token, fd in tickets:
                factory._drop_ticket(common, token, fd)
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        strip = re.search(r"function gateQueue\(q\) \{(.*?)\n\}", page, re.S)
        assert strip and "h(" in strip.group(1) and "HTML" not in strip.group(1), "drawn by h()"
        assert "st.gate_queue" in page

### Call 90

Command:
    cat >> tests/test_board.py <<'EOF'


    @pytest.mark.portable
    def test_the_board_strip_names_each_kind(repo) -> None:
        """355 R15: `/state.json`'s `gate_queue` carries each waiting step's `kind` and `weight`, and
        the page's `gateQueue()` draws both, with `h()`."""
        common = _common(repo)
        tickets = [factory._take_ticket(common, "001-reopen-drafts", "normal", 0, "agent", 2),
                   factory._take_ticket(common, "002-draft-history", "land", 0, "accept", 7)]  # fmt: skip
        try:
            queue = board.state(repo)["gate_queue"]
            assert [(q["change"], q["kind"], q["weight"]) for q in queue] == [
                ("002-draft-history", "accept", 7),
                ("001-reopen-drafts", "agent", 2),
            ], queue
        finally:
            for token, fd in tickets:
                factory._drop_ticket(common, token, fd)
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        strip = re.search(r"function gateQueue\(q\) \{(.*?)\n\}", page, re.S).group(1)
        assert "${g.kind}" in strip and "g.weight" in strip and "h(" in strip, strip
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_gate_queue.py"); s=p.read_text()
    o='''def test_status_shows_the_gate_queue(tmp_path, capsys, monkeypatch) -> None:
        """R15, R9: `status` lists each live ticket in order, with its effective level, dependents
        and wait; no section with none; a dead ticket is left out and left in place, and no file is
        made or removed."""
        root = _change(tmp_path)
        assert not any("Gate queue" in line for line in _status(root, capsys, monkeypatch))
        where = _common(root)
        dead = _dead_ticket(root)
        tickets = [factory._take_ticket(where, "010-build", "normal", 0),
                   factory._take_ticket(where, NAME, "land", 2)]  # fmt: skip'''
    n='''def test_status_shows_each_kind_waiting(tmp_path, capsys, monkeypatch) -> None:
        """R15, R9, 355 R15: `status` lists each live ticket in order, with its kind and weight,
        effective level, dependents and wait; no section with none; a dead ticket is left out and
        left in place, and no file is made or removed."""
        root = _change(tmp_path)
        assert not any("Gate queue" in line for line in _status(root, capsys, monkeypatch))
        where = _common(root)
        dead = _dead_ticket(root)
        tickets = [factory._take_ticket(where, "010-build", "normal", 0, "agent", 1),
                   factory._take_ticket(where, NAME, "land", 2, "gate", 7)]  # fmt: skip'''
    assert s.count(o)==1; s=s.replace(o,n)
    o='''        assert lines[at + 1].split()[:3] == ["1.", NAME, "land"], lines[at + 1]
            assert "2 open changes wait on it" in lines[at + 1] and re.search(
                r"waited \\d+s", lines[at + 1]
            )
            assert lines[at + 2].split()[:3] == ["2.", "010-build", "normal"], lines[at + 2]'''
    n='''        assert lines[at + 1].split()[:5] == ["1.", NAME, "gate", "(7)", "land"], lines[at + 1]
            assert "2 open changes wait on it" in lines[at + 1] and re.search(
                r"waited \\d+s", lines[at + 1]
            )
            assert lines[at + 2].split()[:5] == ["2.", "010-build", "agent", "(1)", "normal"]
            assert [(q["kind"], q["weight"]) for q in sdlc.gate_queue(root)] == [
                ("gate", 7), ("agent", 1)
            ]  # fmt: skip'''
    assert s.count(o)==1, "x"; s=s.replace(o,n)
    p.write_text(s)
    p=Path("tests/test_hand_gate.py"); s=p.read_text()
    o='''UI_TABLES = [
    '''
    n='''@pytest.mark.portable
    def test_the_machine_copies_are_the_factorys(monkeypatch) -> None:
        """355 R14: the hand gate's reading of the machine has the factory's keys and default, and
        the weight it takes is `factory_records`' copy of `step_weight()`, pinned to the factory's in
        `tests/test_machine.py`."""
        monkeypatch.setattr(factory, "usable_cores", lambda: 10)
        assert set(sdlc._machine_at(ROOT, "no-such-branch")) == set(factory.machine_of(10))
        assert factory.DEFAULTS["machine"] == {"slots": None}
        for slots, jobs in ((1, 1), (10, 1), (10, 3)):
            theirs = factory.machine_of(slots, jobs)["gate_weight"]
            assert sdlc.factory_records.step_weight("gate", slots, jobs) == theirs


    def test_the_hand_gate_takes_a_gates_weight(repo, capsys, monkeypatch) -> None:
        """355 R14: with the factory, the hand gate needs a gate's weight of the pool: in a pool of 4
        (a gate weighing 3 on slots 0 to 2), with slots 1 and 2 held, it waits and gives up; with
        only slot 3 held it runs, on slots 0 to 2."""
        _factory_on(monkeypatch)
        _on_main(repo, "[machine]\\nslots = 4\\n")
        monkeypatch.setattr(sdlc, "SLOT_WAIT", 0.3)
        common = _common(repo)
        fds = [os.open(common / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT) for k in (1, 2, 3)]
        try:
            assert all(factory._try_lock(fd) for fd in fds)
            code = sdlc.cmd_gate(repo, "008")
            got = capsys.readouterr()
            assert code == 1 and "no 3 gate slots came free" in got.out, got
            assert "waiting for 3 gate slots" in got.err, got.err
            for fd in fds[:2]:
                factory._unlock(fd)
            code = sdlc.cmd_gate(repo, "008")
            out = json.loads(capsys.readouterr().out)
            assert code == 0 and out["slot"] == 0 and out["waited"] == 0.0, out
        finally:
            for fd in fds:
                os.close(fd)


    UI_TABLES = [
    '''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    uv run --group dev ruff format tests/ >/dev/null; uv run --group dev ruff check tests/ scripts/ plugins/ | tail -1; uv run --group dev pytest -q -n 4 tests/test_hand_gate.py tests/test_factory_gate.py tests/test_gate_queue.py tests/test_board.py tests/test_modules.py tests/test_machine.py 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    Found 1 error.
    863 passed, 54 skipped in 75.05s (0:01:15)
    [This command modified 2 files you've previously read: tests/test_hand_gate.py, tests/test_board.py. Call Read before editing.]

### Call 91

Command:
    uv run --group dev ruff check tests/ scripts/ plugins/ | grep -A2 -E "^[A-Z]+[0-9]+"
Exit: 0
Output:
    E501 Line too long (102 > 100)
        --> tests/test_board.py:4496:101
         |

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_board.py"); s=p.read_text()
    o='''    tickets = [factory._take_ticket(common, "001-reopen-drafts", "normal", 0, "agent", 2),
                   factory._take_ticket(common, "002-draft-history", "land", 0, "accept", 7)]  # fmt: skip'''
    n='''    tickets = [factory._take_ticket(common, "001-reopen-drafts", "normal", 0, "agent", 2),
                   factory._take_ticket(common, "002-draft-history", "land", 0, "accept",
                                        7)]  # fmt: skip'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    uv run --group dev ruff check tests/ scripts/ plugins/ | tail -1
Exit: 0
Output:
    All checks passed!

### Call 93

Command:
    sed -n 1828,1880p tests/test_autopilot.py; sed -n 4445,4480p tests/test_train.py; sed -n 55,75p tests/test_factory_loop.py
Exit: 0
Output:
    def test_config_defaults_and_its_warnings(tmp_path: Path) -> None:
        cfg, warnings = factory.load_config(tmp_path)
        assert cfg == {
            "reviewers": FULL,
            "rounds": 3,
            "light": {"reviewers": ["code"], "rounds": 2, "chosen": False},
            "models": {},
            "mode": "auto",
            "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20},
            "ui": factory.DEFAULTS["ui"],
            "gate_jobs": 1,
            "park": {"exit": None, "deadline": 60, "retry": 5},
            "evidence": {"redact": []},
        }
        assert warnings == []
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        (tmp_path / ".sdlc" / "factory.toml").write_text(
            'reviewers = ["code", "secruity"]\nrounds = 9\nloops = 1\n'
            '[models]\nbuilder = "sonnet"\ndesigner = "opus"\n',

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(f, pairs):
        p=Path(f); s=p.read_text()
        for o,n in pairs:
            assert s.count(o)==1,(f,o[:70]); s=s.replace(o,n)
        p.write_text(s)
    fix("tests/test_autopilot.py",[
    ('''    are set there, sets `SDLC_CPUS` to the share of `jobs` over any value already set, and with no
        `jobs` leaves `SDLC_CPUS` as this process has it."""''','''    are set there, sets `SDLC_CPUS` to the share it is given over any value already set, and with
        none leaves `SDLC_CPUS` as this process has it."""'''),
    ('''    monkeypatch.setattr(factory.os, "process_cpu_count", lambda: 18, raising=False)
        shared, plain = factory.child_env(2), factory.child_env()''','''    shared, plain = factory.child_env(9), factory.child_env()'''),
    ('''    monkeypatch.setattr(factory.os, "process_cpu_count", lambda: 18, raising=False)
        for env in (factory.child_env(), factory.child_env(2)):
            assert env["PATH"] == person and "VIRTUAL_ENV" not in env, env
            assert not [n for n in MARKERS if n in env], env
        assert factory.child_env(2)["SDLC_CPUS"] == "9"''','''    for env in (factory.child_env(), factory.child_env(9)):
            assert env["PATH"] == person and "VIRTUAL_ENV" not in env, env
            assert not [n for n in MARKERS if n in env], env
        assert factory.child_env(9)["SDLC_CPUS"] == "9"'''),
    ('''    """237 R3: an agent session runs with `SDLC_CPUS` set to the share of the base branch's
        `gate_jobs`, over any value already set, the loops' markers still left out."""
        root = _change(tmp_path)
        _on_main(root, "gate_jobs = 2\\n")
        monkeypatch.setattr(factory.os, "process_cpu_count", lambda: 18, raising=False)
        monkeypatch.setenv("SDLC_CPUS", "77")
        monkeypatch.setenv(factory.landing.TRAIN_RUN_ENV, "held")
        env = factory.child_env(factory.load_config(root)[0]["gate_jobs"])
        assert env["SDLC_CPUS"] == "9" and factory.landing.TRAIN_RUN_ENV not in env''','''    """237 R3, 355 R11: an agent session runs with `SDLC_CPUS` set to an agent's share of the base
        branch's pool, over any value already set, the loops' markers still left out: a pool of 6 on
        18 cores, an agent weighing 1 of it, is told 3."""
        root = _change(tmp_path)
        _on_main(root, "[machine]\\nslots = 6\\n")
        monkeypatch.setattr(factory.os, "process_cpu_count", lambda: 18, raising=False)
        monkeypatch.setenv("SDLC_CPUS", "77")
        monkeypatch.setenv(factory.landing.TRAIN_RUN_ENV, "held")'''),
    ('''    assert seen and seen[-1]["SDLC_CPUS"] == "9", seen''','''    assert seen and seen[-1]["SDLC_CPUS"] == "3", seen
        assert factory.landing.TRAIN_RUN_ENV not in seen[-1]'''),
    ])
    fix("tests/test_train.py",[
    ('''    entered `gate_slot()` is still there when the host's check starts."""''','''    entered `machine_slots()` is still there when the host's check starts."""'''),
    ('''    real_slot, real_check = factory.gate_slot, factory._run_check''','''    real_slot, real_check = factory.machine_slots, factory._run_check'''),
    ('''    monkeypatch.setattr(factory, "gate_slot", slot)''','''    monkeypatch.setattr(factory, "machine_slots", slot)'''),
    ])
    fix("tests/test_factory_loop.py",[
    ('''def test_config_defaults_and_its_warnings(tmp_path: Path) -> None:
        cfg, warnings = factory.load_config(tmp_path)''','''def test_config_defaults_and_its_warnings(tmp_path: Path, monkeypatch) -> None:
        monkeypatch.setattr(factory, "usable_cores", lambda: 8)
        cfg, warnings = factory.load_config(tmp_path)'''),
    ('''        "gate_jobs": 1,
            "park": {"exit": None, "deadline": 60, "retry": 5},''','''        "gate_jobs": 1,
            "machine": {"slots": 8, "gate_jobs": 1, "gate_weight": 6},
            "park": {"exit": None, "deadline": 60, "retry": 5},'''),
    ])
    fix("tests/test_factory_agent.py",[
    ('''    (root / ".sdlc" / "factory.toml").write_text("gate_jobs = 3\\n", encoding="utf-8")
        assert factory.load_config(root)[1] == []''','''    (root / ".sdlc" / "factory.toml").write_text("gate_jobs = 3\\n", encoding="utf-8")
        assert [w for w in factory.load_config(root)[1] if "deprecated" not in w] == []'''),
    ])
    EOF
    grep -n "gate_jobs\|machine" tests/test_factory_loop.py | head; git grep -n "_claude\b" tests/test_modules.py | head -3
Exit: 0
Output:
    68:        "gate_jobs": 1,
    69:        "machine": {"slots": 8, "gate_jobs": 1, "gate_weight": 6},
    tests/test_modules.py:914:SHARED_CHILDREN = {"_run_check", "_claude"}

### Call 95

Command:
    for f in plugins/factory/agents/*.md; do echo "== $f: $(sed -n '/^---$/,/^---$/p' $f | grep -E '^tools:')"; done; grep -n "SDLC_CPUS\|factory.py check\|check\` command\|gate slot" plugins/factory/agents/*.md | head -20
Exit: 0
Output:
    == plugins/factory/agents/approver.md: tools: Read, Grep, Glob
    == plugins/factory/agents/arbiter.md: tools: Read, Grep, Glob, Bash, PowerShell
    == plugins/factory/agents/autopilot-planner.md: tools: Read, Grep, Glob
    == plugins/factory/agents/builder.md: tools: Read, Grep, Glob, Edit, Write, Bash, PowerShell, Agent(Explore, Plan)
    == plugins/factory/agents/intent-writer.md: tools: Read, Grep, Glob
    == plugins/factory/agents/resolver.md: tools: Read, Grep, Glob, Edit, Bash, PowerShell
    == plugins/factory/agents/reviewer-behaviour.md: tools: Read, Grep, Glob, Bash, PowerShell
    == plugins/factory/agents/reviewer-code.md: tools: Read, Grep, Glob, Bash, PowerShell
    == plugins/factory/agents/reviewer-docs.md: tools: Read, Grep, Glob, Bash, PowerShell
    == plugins/factory/agents/reviewer-security.md: tools: Read, Grep, Glob, Bash, PowerShell
    == plugins/factory/agents/reviewer-test.md: tools: Read, Grep, Glob, Bash, PowerShell
    == plugins/factory/agents/reviewer-ui.md: tools: Read, Grep, Glob
    == plugins/factory/agents/reviewer-ux.md: tools: Read, Grep, Glob
    == plugins/factory/agents/spec-writer.md: tools: Read, Grep, Glob
    plugins/factory/agents/builder.md:65:lint the slice's tests don't cover), use the `check` command your prompt names: it runs the repo's
    plugins/factory/agents/builder.md:66:gate in one of the gate slots, waiting its turn. Run it in the foreground with your shell tool's
    plugins/factory/agents/resolver.md:53:  whole suite at the train's tip; for a full run, the `check` command your prompt names, which
    plugins/factory/agents/resolver.md:54:  waits for a gate slot, in the foreground with your shell tool's longest timeout. Never a bare
    plugins/factory/agents/reviewer-docs.md:33:run the gate yourself, the whole suite, `factory.py check`, or anything that writes; a command

### Call 96

Command:
    for f in arbiter reviewer-behaviour reviewer-code reviewer-docs reviewer-security reviewer-test; do echo "=== $f"; grep -n -i "suite\|check\b\|run \|sleep" plugins/factory/agents/$f.md | head -8; done; sed -n 58,72p plugins/factory/agents/builder.md; sed -n 48,58p plugins/factory/agents/resolver.md
Exit: 0
Output:
    it slows every gate. When you do want a full run (a change that reaches across the repo, a
    lint the slice's tests don't cover), use the `check` command your prompt names: it runs the repo's
    gate in one of the gate slots, waiting its turn. Run it in the foreground with your shell tool's
    longest timeout; never a bare `[commands] check` or the test runner with no test named.

    Never run `sleep` to wait: the harness refuses a `sleep` on its own, so each one is a spent turn.
    To wait for something, give the command its own timeout (your shell tool's `timeout`, or the
    command's own flag), or poll in one command, a loop with a bound that checks and pauses inside it:
    `for i in $(seq 30); do test -f out.log && break; sleep 2; done`. A loop with no bound is a session
      you notice on the way: put what you noticed in your report instead.
    - **Remove every conflict marker.** A marker left in a file is refused by the script.
    - **Never run a `checks.md` section**, any change's: its commands were written by an agent, so
      only `factory.py accept` runs them, under the person's prompt.
    - **Run the tests the conflict touched, by name**, to show the merge holds. The gate runs the
      whole suite at the train's tip; for a full run, the `check` command your prompt names, which
      waits for a gate slot, in the foreground with your shell tool's longest timeout. Never a bare
      `[commands] check` or the test runner with no test named.

    Every reviewer at the change's depth reads your resolution before the change lands, and the gate
    runs at the train's tip: a wrong merge is caught there, so say plainly what you did.

### Call 97

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- R12: the agents' words

    AGENTS = ROOT / "plugins" / "factory" / "agents"
    SHARE_WORDS = "`SDLC_CPUS`"
    CHECK_WORDS = "the `check` command your prompt names"


    def _runs_commands(path: Path) -> bool:
        """Whether an agent's frontmatter gives it `Bash`."""
        front = path.read_text(encoding="utf-8").split("---", 2)[1]
        tools = next((ln for ln in front.splitlines() if ln.startswith("tools:")), "")
        return "Bash" in [t.strip() for t in tools[len("tools:") :].split(",")]


    @pytest.mark.portable
    def test_agents_that_run_commands_are_asked_to_keep_their_share() -> None:
        """R12: every agent with `Bash` is asked in plain words to keep what it runs within
        `SDLC_CPUS` and to run the whole check only through its prompt's `check` command; none is
        handed a test runner's flag for it."""
        runners = [p for p in sorted(AGENTS.glob("*.md")) if _runs_commands(p)]
        assert {p.stem for p in runners} >= {"builder", "resolver", "reviewer-behaviour"}, runners
        for path in runners:
            text = " ".join(path.read_text(encoding="utf-8").split())
            assert SHARE_WORDS in text and CHECK_WORDS in text, path.name
        for path in AGENTS.glob("*.md"):
            assert '-n "${SDLC_CPUS' not in path.read_text(encoding="utf-8"), path.name
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k keep_their_share 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: arbiter.md
    E           assert ('`SDLC_CPUS`' in '--- name: arbiter description: Weighs each CHANGE line one review round of a factory build asked for against the code...eason follows the last ` — `. Then `## Notes`: what you ran, and anything you were
    1 failed, 85 deselected in 2.42s

### Call 98

Command:
    for f in arbiter reviewer-code reviewer-docs reviewer-security reviewer-test reviewer-behaviour; do echo "=== $f"; grep -n -B1 -A1 "^Run nothing in the background" plugins/factory/agents/$f.md; done
Exit: 0
Output:
    === reviewer-code
    47-
    48:Run nothing in the background. A background task's notice wakes your session after your
    49-reply, to answer it again. A test you run to check a claim is a named one, run in the foreground.
    === reviewer-docs
    35-
    36:Run nothing in the background. A background task's notice wakes your session after your reply,
    37-to answer it again.
    === reviewer-security
    34-
    35:Run nothing in the background. A background task's notice wakes your session after your
    36-reply, to answer it again. A test you run to check a claim is a named one, run in the foreground.
    === reviewer-test
    38-
    39:Run nothing in the background. A background task's notice wakes your session after your
    40-reply, to answer it again. A test you run to check a claim is a named one, run in the foreground.
    === reviewer-behaviour
    37-
    38:Run nothing in the background. A background task's notice wakes your session after your
    39-reply, to answer it again. Everything you run, you run in the foreground.

### Call 99

Command:
    python3 - <<'EOF'
    from pathlib import Path
    para = '''Other builds share this machine. Keep what you run within your share of it, the number of cores
    your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    that. The whole check runs only through the `check` command your prompt names, which waits its
    turn for the machine; never another way.

    '''
    for f in ["arbiter","reviewer-code","reviewer-docs","reviewer-security","reviewer-test","reviewer-behaviour"]:
        p=Path(f"plugins/factory/agents/{f}.md"); s=p.read_text()
        anchor="\nRun nothing in the background."
        assert s.count(anchor)==1, f
        s=s.replace(anchor, "\n"+para+"Run nothing in the background.",1)
        p.write_text(s)
    p=Path("plugins/factory/agents/builder.md"); s=p.read_text()
    o='''lint the slice's tests don't cover), use the `check` command your prompt names: it runs the repo's
    gate in one of the gate slots, waiting its turn. Run it in the foreground with your shell tool's
    longest timeout; never a bare `[commands] check` or the test runner with no test named.
    '''
    n='''lint the slice's tests don't cover), use the `check` command your prompt names: it runs the repo's
    gate with a gate's share of the machine, waiting its turn, and counts the share your own session
    already holds. Run it in the foreground with your shell tool's longest timeout; never a bare
    `[commands] check` or the test runner with no test named.

    Other builds share this machine. Keep what you run within your share of it, the number of cores
    your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    that. The whole check runs only through the `check` command your prompt names.
    '''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    p=Path("plugins/factory/agents/resolver.md"); s=p.read_text()
    o='''- **Run the tests the conflict touched, by name**, to show the merge holds. The gate runs the
      whole suite at the train's tip; for a full run, the `check` command your prompt names, which
      waits for a gate slot, in the foreground with your shell tool's longest timeout. Never a bare
      `[commands] check` or the test runner with no test named.
    '''
    n='''- **Run the tests the conflict touched, by name**, to show the merge holds. The gate runs the
      whole suite at the train's tip; for a full run, the `check` command your prompt names, which
      waits its turn for the machine, in the foreground with your shell tool's longest timeout. Never
      a bare `[commands] check` or the test runner with no test named.
    - **Keep within your share of the machine**, the number of cores your session is told in
      `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than that. Other builds share
      the machine.
    '''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k keep_their_share 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 85 deselected in 0.05s

### Call 100

Command:
    git grep -n -E "gate_jobs|SDLC_CPUS|gate slot|gate queue|machine's share" -- plugins/factory/README.md docs/REFERENCE.md docs/CONTRIBUTING.md AGENTS.md plugins/factory/skills/
Exit: 0
Output:
    docs/REFERENCE.md:1024:was. Its check runs with `SDLC_CPUS`, its share of the machine. Without the factory it takes no
    docs/REFERENCE.md:1025:slot and reads no memory. With it, the hand gate waits its turn in the factory's gate queue as a
    docs/REFERENCE.md:1028:for a gate slot (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    docs/REFERENCE.md:1029:whole line under `Gate queue` while any gate waits (`plugins/factory/README.md`, *The gate queue*).
    plugins/factory/README.md:295:  `gate_jobs` slots (1 unless the base branch's `factory.toml` says more), so parallel runs'
    plugins/factory/README.md:296:  checks don't fight over every core. A gate that waits prints `NNN-slug: waiting for a gate slot (1
    plugins/factory/README.md:299:  a slot: past it, it parks the change on `gate slot` (below), and a `check` exits 1. A gate run
    plugins/factory/README.md:301:  each landing build and each agent session runs with `SDLC_CPUS`, its share of the machine: the
    plugins/factory/README.md:302:  usable cores divided by `gate_jobs`, at least 1, which a check may read (`pytest -n
    plugins/factory/README.md:303:  "${SDLC_CPUS:-auto}"`, `make -j`, `--jobs`) or ignore. A gate also waits out memory pressure
    plugins/factory/README.md:307:  never waits. `docs/REFERENCE.md`, *The machine's share*.
    plugins/factory/README.md:308:- **The gate queue.** A freed slot goes to the waiting gate first in line, never to whichever
    plugins/factory/README.md:319:  changes: `NNN-slug: place 2 in line for a gate slot (normal; 1 open changes wait on it; waited
    plugins/factory/README.md:350:  check` in the change's worktree, in a gate slot, its output and exit the command's. It records
    plugins/factory/README.md:743:gate_jobs = 1                              # the most gates running at once across every
    plugins/factory/README.md:745:                                           # and agent gets cores / gate_jobs in SDLC_CPUS
    plugins/factory/README.md:814:`mode`, `gate_jobs`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and `[ui]` are
    plugins/factory/README.md:983:`[ui] shoot` for a UI reviewer's screenshots, `shots()`), each gate holding one of `gate_jobs`
    plugins/factory/README.md:1035:`child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    plugins/factory/skills/build/SKILL.md:127:stops the change. Gates from every worktree share the base branch's `gate_jobs` slots (`config`

### Call 101

Command:
    sed -n 290,325p plugins/factory/README.md; sed -n 345,352p plugins/factory/README.md; sed -n 735,750p plugins/factory/README.md; sed -n 810,818p plugins/factory/README.md; sed -n 978,990p plugins/factory/README.md; sed -n 1030,1040p plugins/factory/README.md
Exit: 0
Output:
    and never under autopilot, `_run_setup()`, and `shots`, which starts `[ui] serve` and runs
    `[ui] shoot` for a UI reviewer's screenshots, `shots()`), each gate holding one of `gate_jobs`
    slots, an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees
    however the gate ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned
    copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    `resolve`); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
    change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    a rule there, not here.

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, and `claude`) gets its environment from one helper,
    `child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual
    environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` in a host's command is
    the person's; each gate attempt's `Python:` line names the one its `PATH` finds first.

    The landing's own code (`land`, `land-check`, `train`, `resolve` and `land-verdicts`, the one place

### Call 102

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/README.md"); s=p.read_text()
    def rep(o,n):
        global s
        assert s.count(o)==1, o[:70]; s=s.replace(o,n)
    rep('''- **One gate at a time, by default.** Gates and `check` runs from every worktree share
      `gate_jobs` slots (1 unless the base branch's `factory.toml` says more), so parallel runs'
      checks don't fight over every core. A gate that waits prints `NNN-slug: waiting for a gate slot (1
      of 1 in use)`, and its wait is not in its `Seconds:`: each attempt records it apart, as
      `Waited:`, for the retrospective's gate figures. A gate waits at most `SLOT_WAIT` (an hour) for
      a slot: past it, it parks the change on `gate slot` (below), and a `check` exits 1. A gate run
      by hand (`sdlc.py gate`) shares the same slots, waiting at most 30 minutes for one. Each check,
      each landing build and each agent session runs with `SDLC_CPUS`, its share of the machine: the
      usable cores divided by `gate_jobs`, at least 1, which a check may read (`pytest -n
      "${SDLC_CPUS:-auto}"`, `make -j`, `--jobs`) or ignore. A gate also waits out memory pressure
      before it takes a free slot, printing `NNN-slug: waiting for memory (the machine reports memory
      pressure)` once, on the same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's
      gate parks on `memory` and a landing's stops the train naming memory. A machine with no reading
      never waits. `docs/REFERENCE.md`, *The machine's share*.''','''- **One machine budget.** Every heavy step the factory starts, from every worktree, takes a
      weight from one pool of machine slots, the base branch's `[machine] slots` (unset, the usable
      cores), before it starts: a gate (a build round's, a landing's, with or without `--build`) and
      a `check` three quarters of the pool, divided by `gate_jobs` when the base branch still sets it
      (one gate at a time by default); a `precheck` or `accept` the same; an agent session one slot
      (a UI reviewer two, its screenshots included), held for its whole session. The weights are the
      plugin's; no key sets one. Agent sessions together never hold more than the pool less a gate's
      weight plus one, so a `check` an agent runs from its session, which counts the slot that
      session holds, always finds room. A full pool never fails a step: it waits its turn, printing
      `NNN-slug: waiting for 7 gate slots (9 of 10 in use)`, and its wait is not in its time: a gate's
      `Seconds:` leaves it out and records it apart as `Waited:`, for the retrospective's gate
      figures, and an agent's cost row and a precheck's ready wait start once it holds its slots. A
      step waits at most `SLOT_WAIT` (an hour): past it, a gate parks the change on `gate slot`
      (below), a `check` exits 1, an agent reports a problem naming the machine's slots, and a
      `precheck` or `accept` refuses; none records anything. A gate run by hand (`sdlc.py gate`)
      takes a gate's weight from the same pool, waiting at most 30 minutes. Each step runs with
      `SDLC_CPUS`, its share of the machine: the usable cores times its weight over the pool, at
      least 1, which a check may read (`pytest -n "${SDLC_CPUS:-auto}"`, `make -j`, `--jobs`) or
      ignore, and which the agents that run commands are asked to keep within. A step also waits out
      memory pressure before it takes its slots, printing `NNN-slug: waiting for memory (the machine
      reports memory pressure)` once, on the same `SLOT_WAIT` clock, which `Waited:` counts: past it,
      a build round's gate parks on `memory` and a landing's stops the train naming memory. A machine
      with no reading never waits. `docs/REFERENCE.md`, *The machine's share*.''')
    rep('''- **The gate queue.** A freed slot goes to the waiting gate first in line, never to whichever
      poller wins it. A waiting gate leaves a ticket beside the slot locks in the git common dir, and
      the line is ordered by level first: `land` (every `gate --land`, with or without `--build`),
      then `urgent`, then `normal` (a build round's gate, a `check`, a hand gate).''','''- **The gate queue.** Freed slots go to the waiting step first in line, never to whichever
      poller wins them. A waiting step (a gate, a `check`, a `precheck` or `accept`, an agent session)
      leaves a ticket beside the slot locks in the git common dir, naming its kind and the slots it
      waits for, and the line is ordered by level first: `land` (every `gate --land`, with or without
      `--build`, a landing's `accept`, and an agent's landing task), then `urgent`, then `normal` (a
      build round's gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the
      free slots it may take, up to its weight, so light steps never starve a heavy one, and one that
      could take none of them claims nothing, so no step waits behind one that couldn't start.''')
    rep('''gate behind the head that finds a slot free reads memory too, and waits on memory, not on a
      slot, while the machine reports pressure.''','''step behind the head that finds a slot of its own free reads memory too, and waits on memory,
      not on a slot, while the machine reports pressure.''')
    rep('''changes: `NNN-slug: place 2 in line for a gate slot (normal; 1 open changes wait on it; waited
      40s)`. `sdlc.py status` lists the line under `Gate queue`, and the board shows it as a strip.''','''changes: `NNN-slug: place 2 in line for an agent slot (normal; 1 open changes wait on it; waited
      40s)`. `sdlc.py status` lists the line under `Gate queue`, each step's kind and weight with it,
      and the board shows it as a strip.''')
    rep('''  check` in the change's worktree, in a gate slot, its output and exit the command's. It records
      nothing, so it never stands in for the gate.''','''  check` in the change's worktree, holding a gate's weight in the machine's pool less what the
      agent's own session holds, its output and exit the command's. It records nothing, so it never
      stands in for the gate.''')
    rep('''gate_jobs = 1                              # the most gates running at once across every
                                               # worktree, read from the base branch; each check
                                               # and agent gets cores / gate_jobs in SDLC_CPUS
    ''','''[machine]                                  # the machine's budget, read from the base branch
    # slots = 10                               # the pool every heavy step takes its weight from:
                                               # unset, the usable cores; each step gets
                                               # cores * weight / slots in SDLC_CPUS
    # gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
                                               # still read, a top-level key above [machine]
    ''')
    rep('''`mode`, `gate_jobs`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and `[ui]` are
    read from the base branch's copy of the file, never a change's own, so a change can't widen what
    its agents may do unasked, give its own park a longer deadline,''','''`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and
    `[ui]` are read from the base branch's copy of the file, never a change's own, so a change can't
    widen what its agents may do unasked, give its own steps more of the machine, give its own park a
    longer deadline,''')
    rep('''`[ui] shoot` for a UI reviewer's screenshots, `shots()`), each gate holding one of `gate_jobs`
    slots, an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees
    however the gate ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned
    copies;''','''`[ui] shoot` for a UI reviewer's screenshots, `shots()`), each heavy step holding its weight of
    `[machine] slots` (`machine_slots()`), OS locks on `sdlc-factory-gate-<k>.lock` in the git common
    dir that the OS frees however the step ends, and that `sdlc.py gate`, the gate run by hand, takes
    too, through pinned copies;''')
    rep('''`child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    and `claude` alone.''','''`child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    `SDLC_CPUS` for the check, the build and `claude` alone.''')
    p.write_text(s)
    EOF
    sed -n 295,330p docs/REFERENCE.md; sed -n 1010,1032p docs/REFERENCE.md; sed -n 85,93p docs/CONTRIBUTING.md
Exit: 0
Output:
    clock as its slot wait: still short of memory at its end, it refuses with `the machine stayed short
    of memory for 30 minutes: nothing was judged, run it again`, exits 1, and leaves the record as it
    was. Its check runs with `SDLC_CPUS`, its share of the machine. Without the factory it takes no
    slot and reads no memory. With it, the hand gate waits its turn in the factory's gate queue as a
    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for a gate slot (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue` while any gate waits (`plugins/factory/README.md`, *The gate queue*).

    A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a
    deliberate revert could break, which the suite shouldn't carry forever. Each `## ` section is one
    It's offline: GitHub is driven through a fake `gh` on `PATH` (`tests/conftest.py`), and
    `tests/test_adoption.py` runs a change from `new` to `close` in a bare scratch repo through
    `uv run --script`, which is the test that the plugin works in a repo that isn't the one it came
    from. A run that collects no tests is a failure. The tests run in parallel (`pytest-xdist`), so
    none may depend on running alone or in order. `check.sh` runs as many workers as `SDLC_CPUS` when
    a gate gives it one (the factory's gate, `factory.py check`, `sdlc.py gate`: the machine's cores
    divided by `gate_jobs`), else one per core. No test reads this machine's memory pressure:
    `conftest.py` stands in a reading of none for every copy of the scripts a test module loaded,
    and sets `SDLC_NO_MEMORY_READING=1`, which turns the reading off in any gate a test starts as a

### Call 103

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("docs/REFERENCE.md"); s=p.read_text()
    def rep(o,n):
        global s
        assert s.count(o)==1, o[:70]; s=s.replace(o,n)
    rep('''### The machine's share: `SDLC_CPUS`

    The host's check and build as the factory runs them (the gate's `[commands] check`, or
    `round_check` in a build round, `factory.py check`, a landing's `[commands] build`), every agent
    session it starts, and the hand gate's check
    (`sdlc.py gate`) run with `SDLC_CPUS` set to their share of the machine: the usable cores divided
    by the base branch's `gate_jobs` (`.sdlc/factory.toml`, 1 by default), rounded down and never
    below 1. With
    `gate_jobs = 2` on 18 cores it is 9; with `gate_jobs = 1`, and for a hand gate without the
    factory, it is every core. The script sets it over any value already in the environment, and
    nothing else the plugin runs is given it: not the factory's other host commands (`open-seed`'s
    `[commands] worktree_setup`, and `shots`' `[ui] serve` and `[ui] shoot`, which see `SDLC_CPUS` only
    as the factory's own environment has it), and not ship's commands, `accept` or the
    retrospective's.''','''### The machine's share: `SDLC_CPUS`

    With `sdlc-factory`, one budget covers the machine: the base branch's `[machine] slots` in
    `.sdlc/factory.toml`, a pool of slots that every heavy step the factory starts takes a weight from
    before it starts, waiting its turn when the pool is full (`plugins/factory/README.md`, *One
    machine budget*). Unset, the pool is the usable cores. A gate and an acceptance run weigh three
    quarters of the pool (divided by `gate_jobs` when the base branch still sets it, a key now
    deprecated), an agent session one slot, a UI reviewer two.

    The host's check and build as the factory runs them (the gate's `[commands] check`, or
    `round_check` in a build round, `factory.py check`, a landing's `[commands] build`), the
    acceptance checks `factory.py precheck` and `accept` run, every agent session it starts, and the
    hand gate's check (`sdlc.py gate`) run with `SDLC_CPUS` set to their share of the machine: the
    usable cores times the step's weight over the pool, rounded down and never below 1. With the
    default pool of 18 on 18 cores a gate is told 13 and an agent session 1; for a hand gate without
    the factory it is every core. This changed with the machine budget: under `gate_jobs = 1` a gate
    and every agent session were told every core. The script sets it over any value already in the
    environment, and nothing else the plugin runs is given it: not the factory's other host commands
    (`open-seed`'s `[commands] worktree_setup`, and `shots`' `[ui] serve` and `[ui] shoot`, which see
    `SDLC_CPUS` only as the factory's own environment has it), and not ship's commands, a hand
    `sdlc.py accept`, or the retrospective's.''')
    rep('''So `gate_jobs` gates at once fill the machine once, not `gate_jobs` times. Before a factory gate
    takes a free slot it also reads the machine's memory pressure''','''So the steps holding the pool fill the machine once, not once each. Before a factory step takes
    its free slots it also reads the machine's memory pressure''')
    rep('''`MemTotal`, Windows' memory load of 90% or more): while the machine reports pressure it lets the
    slot go, prints `NNN-slug: waiting for memory (the machine reports memory pressure)` once, and
    reads again every 5 seconds. A gate behind the head of the gate queue that finds a slot free
    reads it too, and waits on memory rather than on a slot.''','''`MemTotal`, Windows' memory load of 90% or more): while the machine reports pressure it lets the
    slots go, prints `NNN-slug: waiting for memory (the machine reports memory pressure)` once, and
    reads again every 5 seconds. A step behind the head of the gate queue that finds a slot of its own
    free reads it too, and waits on memory rather than on a slot.''')
    rep('''the hand gate shares the factory's gate slots (`gate_jobs`, read from the base branch's
    `.sdlc/factory.toml`, 1 by default), so a hand gate and the factory's gates never run more checks
    at once than that. A hand gate that finds every slot taken prints `NNN-slug: waiting for a gate
    slot (1 of 1 in use), up to 30 minutes`, and its wait is not in its `Seconds:`; when no slot comes
    free in 30 minutes it refuses with `no gate slot came free in 30 minutes (…): nothing was judged,
    run it again`, exits 1, and leaves the record as it was.''','''the hand gate takes a gate's weight from the factory's pool of machine slots (`[machine] slots`
    and `gate_jobs`, read from the base branch's `.sdlc/factory.toml`, *The machine's share*), as the
    factory's own gate does. A hand gate that finds too few slots free prints `NNN-slug: waiting for 7
    gate slots (9 of 10 in use), up to 30 minutes`, and its wait is not in its `Seconds:`; when its
    weight doesn't come free in 30 minutes it refuses with `no 7 gate slots came free in 30 minutes
    (a pool of 10): nothing was judged, run it again`, exits 1, and leaves the record as it was.''')
    rep('''was. Its check runs with `SDLC_CPUS`, its share of the machine. Without the factory it takes no
    slot and reads no memory.''','''was. Its check runs with `SDLC_CPUS`, a gate's share of the machine. Without the factory it takes
    no slot, reads no memory and is told every core.''')
    rep('''behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for a gate slot (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue` while any gate waits''','''behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, while any step waits''')
    p.write_text(s)
    p=Path("docs/CONTRIBUTING.md"); s=p.read_text()
    rep('''a gate gives it one (the factory's gate, `factory.py check`, `sdlc.py gate`: the machine's cores
    divided by `gate_jobs`), else one per core.''','''a gate gives it one (the factory's gate, `factory.py check`, `sdlc.py gate`: a gate's share of
    the machine's pool, `[machine] slots`), else one per core.''')
    p.write_text(s)
    EOF
    sed -n 26,32p AGENTS.md; sed -n 305,315p AGENTS.md; sed -n 358,364p AGENTS.md; sed -n 122,132p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    person's urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and, at ship's
    yes alone, ticks a run's
    restart's (`read_upgrade()`); `move` moves a Tier 2 requirement to the spec's Verification by one
    fixed edit of `spec.md`, only on the person's blocking answer starting `move R<n> to Verification`,
    the spec itself its record (`move_spec()`), so no agent edits an approved spec; a gate holds one
    of `gate_jobs` slots, locks in the git common dir, never `sdlc.lock`, given in the gate queue's
    order (`queue_order()`: landings, then urgent, then dependents and the longest wait); a gate,
    build or accept
    record is read as a verdict only while the records ledger in the git common dir vouches for it

    **The gate is the script's, at either depth.** Before any reviewer reads a build, `factory.py gate`
    runs the base branch's `[commands] check` (never the change's own copy of the config) in the
    change's worktree, or its `commands.round_check` when it names one, a check of what the round
    changed (the landing's gate still runs `check`), and a red one sends the builder back, at most twice a round; a third red gate
    stops the change. Gates from every worktree share the base branch's `gate_jobs` slots (`config`
    and `start` show it, default 1), so a gate may print that it is waiting for one; its wait is not
    in its time. `verdicts` reports it (`gate`: its command, this round's fails, and the verdict on
    the build as it stands; null, with `gate_why`, when the base branch names no check, and then no
    build is gated). `start` also gives `head`, the commit
    the run starts from, `spec`, true for a Tier 2 at `stage: plan`, whose spec the spec-writer drafts

### Call 104

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(f, pairs):
        p=Path(f); s=p.read_text()
        for o,n in pairs:
            assert s.count(o)==1,(f,o[:70]); s=s.replace(o,n)
        p.write_text(s)
    fix("AGENTS.md",[
    ('''reads the files a run leaves in a change's folder, the base branch's `gate_jobs` and the gate slots'
    lock files, for the hand gate (`_hand_slot()`),''','''reads the files a run leaves in a change's folder, the base branch's `[machine] slots` and
    `gate_jobs` and the machine slots' lock files, for the hand gate (`_machine_at()`, `_hand_slot()`),'''),
    ('''the spec itself its record (`move_spec()`), so no agent edits an approved spec; a gate holds one
    of `gate_jobs` slots, locks in the git common dir, never `sdlc.lock`, given in the gate queue's
    order (`queue_order()`: landings, then urgent, then dependents and the longest wait); a gate,''','''the spec itself its record (`move_spec()`), so no agent edits an approved spec; every heavy step
    (a gate, `check`, `precheck`, `accept`, an agent session) holds its plugin-defined weight of the
    base branch's `[machine] slots` (`step_weight()`, `machine_slots()`), locks in the git common dir,
    never `sdlc.lock`, given in the gate queue's order (`queue_order()`: landings, then urgent, then
    dependents and the longest wait; `take_plan()`), and is told its share in `SDLC_CPUS`; a gate,'''),
    ])
    fix("plugins/factory/skills/build/SKILL.md",[
    ('''stops the change. Gates from every worktree share the base branch's `gate_jobs` slots (`config`
    and `start` show it, default 1), so a gate may print that it is waiting for one; its wait is not
    in its time.''','''stops the change. Every heavy step from every worktree, gates and agent sessions alike, takes its
    weight from the base branch's pool of machine slots (`config` and `start` show it as `machine`,
    by default the usable cores), so a step may print that it is waiting for slots; its wait is not
    in its time.'''),
    ])
    EOF
    git grep -n "gate_jobs" -- AGENTS.md plugins/factory/README.md docs/ plugins/factory/skills | head
Exit: 0
Output:
    AGENTS.md:310:`gate_jobs` and the machine slots' lock files, for the hand gate (`_machine_at()`, `_hand_slot()`), and appends the hand gate's line to the
    docs/REFERENCE.md:303:quarters of the pool (divided by `gate_jobs` when the base branch still sets it, a key now
    docs/REFERENCE.md:312:the factory it is every core. This changed with the machine budget: under `gate_jobs = 1` a gate
    docs/REFERENCE.md:1022:and `gate_jobs`, read from the base branch's `.sdlc/factory.toml`, *The machine's share*), as the
    plugins/factory/README.md:297:  a `check` three quarters of the pool, divided by `gate_jobs` when the base branch still sets it
    plugins/factory/README.md:762:# gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
    plugins/factory/README.md:832:`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and

### Call 105

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    o='''reads the files a run leaves in a change's folder, the base branch's `[machine] slots` and
    `gate_jobs` and the machine slots' lock files, for the hand gate (`_machine_at()`, `_hand_slot()`), and appends the hand gate's line to the
    factory's records ledger'''
    n='''reads the files a run leaves in a change's folder, the base branch's `[machine] slots` and
    `gate_jobs` and the machine slots' lock files, for the hand gate (`_machine_at()`,
    `_hand_slot()`), and appends the hand gate's line to the factory's records ledger'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    sed -n 306,314p AGENTS.md
Exit: 0
Output:
    (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    `yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, and `sdlc` only
    reads the files a run leaves in a change's folder, the base branch's `[machine] slots` and
    `gate_jobs` and the machine slots' lock files, for the hand gate (`_machine_at()`,
    `_hand_slot()`), and appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`, its line `factory_records.py`'s copy,
    pinned), and writes the hand gate's ticket in the gate queue there while it waits (`_hand_slot()`,
    309), the two files core writes for the factory to read, and reads the queue's tickets and the
    person's urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and, at ship's

### Call 106

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    o='''`_hand_slot()`), and appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`, its line `factory_records.py`'s copy,
    pinned), and writes'''
    n='''`_hand_slot()`), and appends the hand gate's line to the factory's records ledger in the git
    common dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), and writes'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/factory.toml"); s=p.read_text()
    o='''# The factory's settings for this repo (plugins/factory/README.md). Only gate_jobs, [autopilot],
    # [ui] and [models] differ from the defaults. One gate at a time: two at once filled the machine's
    # swap, the gate's round median rising from 158.5 to 261.5 seconds, so a batch queues behind one
    # slot again until M24's 2026-11-22-38 removes the wait. Autopilot is on for M25's one bounded run
    # on the nit paydown seeds, its other keys at their defaults and its guards unset; gate_jobs = 1 is
    # for that run too, which gates unattended. The board `sdlc.py board` serves is this plugin's one
    # front end, so a factory change to it gets the UI and UX reviewers, judging screenshots of the
    # board as that change built it; and the approver runs on sonnet for one window (the comment above
    # [models]).

    gate_jobs = 1
    '''
    n='''# The factory's settings for this repo (plugins/factory/README.md). Only [autopilot], [ui] and
    # [models] differ from the defaults. The machine's budget is the default, [machine] slots unset:
    # the usable cores, a gate three quarters of them, so one gate runs at a time (two at once filled
    # the machine's swap, the gate's round median rising from 158.5 to 261.5 seconds), beside agent
    # sessions that each hold one slot. Autopilot is on for M25's one bounded run on the nit paydown
    # seeds, its other keys at their defaults and its guards unset. The board `sdlc.py board` serves
    # is this plugin's one front end, so a factory change to it gets the UI and UX reviewers, judging
    # screenshots of the board as that change built it; and the approver runs on sonnet for one
    # window (the comment above [models]).
    '''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    cat > .sdlc/work/355-machine-budget/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. The landing reruns every one from the checkout root before
    > it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    > and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The docs name the machine budget

    The factory's README and the reference name `[machine] slots`, and this repo's own config no
    longer sets `gate_jobs`: only an edit undoing this change could fail it.

    ```sh
    grep -qF '[machine] slots' plugins/factory/README.md && grep -qF '[machine] slots' docs/REFERENCE.md && ! grep -q '^gate_jobs' .sdlc/factory.toml
    ```
    EOF
    sh -c "grep -qF '[machine] slots' plugins/factory/README.md && grep -qF '[machine] slots' docs/REFERENCE.md && ! grep -q '^gate_jobs' .sdlc/factory.toml" && echo check-ok
Exit: 0
Output:
    check-ok

### Call 108

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 355 > /tmp/check-355.log 2>&1; echo "exit $?"; grep -E "^FAILED|passed|failed|error" /tmp/check-355.log | tail -30
Exit: 0
Output:
    FAILED tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today[failed]
    FAILED tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today[stale]
    FAILED tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today[edited]
    FAILED tests/test_land.py::test_accept_vouches_for_its_record_and_refuses_one_it_didnt_write
    FAILED tests/test_land.py::test_a_record_forged_while_accept_ran_is_never_appended_to
    FAILED tests/test_land.py::test_accept_and_cases_record_their_landing_step - ...
    FAILED tests/test_land.py::test_land_refuses_a_change_whose_checks_or_cases_havent_run
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[_resolve_trunk-38]
    FAILED tests/test_land.py::test_a_rebased_change_runs_its_checks_again_before_its_review
    FAILED tests/test_land.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone
    FAILED tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    FAILED tests/test_train.py::test_checks_failing_as_stacked_pause_as_a_review_ejection
    FAILED tests/test_train.py::test_a_changed_check_off_the_list_stops_before_the_approver
    FAILED tests/test_train.py::test_the_loop_rechecks_before_it_runs_accept - Ty...
    FAILED tests/test_train.py::test_changed_read_only_checks_go_to_the_approver
    FAILED tests/test_train.py::test_a_train_fix_that_removes_a_check_reaches_the_gate
    FAILED tests/test_train.py::test_land_checks_refuses_outside_a_changed_train_change
    FAILED tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    FAILED tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together
    34 failed, 5651 passed, 61 skipped in 579.27s (0:09:39)

### Call 109

Command:
    grep -E "^FAILED" /tmp/check-355.log | head -6; grep -E "TypeError" /tmp/check-355.log | sort | uniq -c | head; grep -n "def _sdlc\|_sdlc\b.*lambda\|\"_sdlc\"" tests/*.py | head -20
Exit: 0
Output:
    tests/in_process.py:177:    def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False):
    tests/in_process.py:233:    monkeypatch.setattr(factory, "_sdlc", sdlc_stand_in(factory, sdlc))
    tests/test_autopilot.py:477:    monkeypatch.setattr(factory, "_sdlc", run)
    tests/test_autopilot.py:792:        monkeypatch.setattr(factory, "_sdlc", self.sdlc)
    tests/test_autopilot.py:2487:    monkeypatch.setattr(factory, "_sdlc", run)
    tests/test_factory_decisions.py:203:    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (0, {}, ""))
    tests/test_factory_decisions.py:1478:    monkeypatch.setattr(factory, "_sdlc", lambda *a: pytest.fail("held: nothing to run"))
    tests/test_factory_gate.py:759:    monkeypatch.setattr(factory, "_sdlc", lambda *a: pytest.fail("held: nothing to run"))
    tests/test_factory_gate.py:769:    monkeypatch.setattr(factory, "_sdlc", lambda *a: pytest.fail("refused: nothing to run"))
    tests/test_factory_gate.py:778:    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd: ran.append(args) or (
    tests/test_factory_seed.py:807:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:876:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:904:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:987:    monkeypatch.setattr(factory, "_sdlc", spy)
    tests/test_factory_seed.py:1011:    monkeypatch.setattr(factory, "_sdlc", spy)
    tests/test_factory_seed.py:1109:    monkeypatch.setattr(factory, "_sdlc", spy)
    tests/test_land.py:764:    monkeypatch.setattr(factory, "_sdlc", fake)
    tests/test_land.py:1641:    monkeypatch.setattr(factory, "_sdlc", recording)
    tests/test_land.py:1661:    monkeypatch.setattr(factory, "_sdlc", recording)
    tests/test_land.py:1719:        if node.func.attr != "_sdlc" or not node.args or not isinstance(node.args[0], ast.List):

### Call 110

Command:
    sed -n 170,200p tests/in_process.py; grep -n "test_accept_and_cases_record_their_landing_step" -A25 tests/test_land.py | grep -n "lambda" ; grep -E "agents_md_fits|resolve_trunk-38" -A12 /tmp/check-355.log | grep -E "^E " | head -12
Exit: 0
Output:
                    (
                        f"in-process sdlc.py refused: sdlc_path() names {path}, the loaded module is "
                        f"{loaded}"
                    ),
                )
            factory._git_forget()
            env = {k: v for k, v in factory.host_env().items() if k not in factory.UNSET_FOR_SDLC}
            if pinned:
                env[factory.OWN_SCRIPT_ENV] = "factory"
            with _as_a_child(factory, sdlc, [str(path), *args], cwd, env, step=False) as (out, err):
                code = _exit(sdlc.main)
            return code, _json(out.getvalue()), out.getvalue() + err.getvalue()

        _sdlc.__wrapped__ = real
        return _sdlc
    10:2861-    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd: (reply["code"], reply["data"], ""))
    E       assert [312] == []
    E
    E         Left contains one more item: 312
    E         Use -v to get more diff

### Call 111

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(f, pairs):
        p=Path(f); s=p.read_text()
        for o,n in pairs:
            assert s.count(o)==1,(f,o[:70]); s=s.replace(o,n)
        p.write_text(s)
    fix("tests/in_process.py",[
    ('''    def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False):''','''    def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None):'''),
    ('''        if pinned:
                env[factory.OWN_SCRIPT_ENV] = "factory"
            with _as_a_child(''','''        if pinned:
                env[factory.OWN_SCRIPT_ENV] = "factory"
            if cpus is not None:
                env[factory.SDLC_CPUS] = str(cpus)
            with _as_a_child('''),
    ])
    fix("tests/test_land.py",[
    ('''    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd: (reply["code"], reply["data"], ""))''','''    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **_: (reply["code"], reply["data"], ""))'''),
    ])
    EOF
    sed -n 310,314p AGENTS.md | awk '{print length": "$0}'; grep -n "resolve_trunk-38" -B2 -A30 /tmp/check-355.log | grep -E "^[0-9]+-E " | head -15
Exit: 0
Output:
    82: `gate_jobs` and the machine slots' lock files, for the hand gate (`_machine_at()`,
    92: `_hand_slot()`), and appends the hand gate's line to the factory's records ledger in the git
    160: common dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), and writes the hand gate's ticket in the gate queue there while it waits (`_hand_slot()`,
    94: 309), the two files core writes for the factory to read, and reads the queue's tickets and the
    97: person's urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and, at ship's
    1079-E       AssertionError: ['tests/test_archive.py', 'tests/test_base_ci.py', 'tests/test_board.py', 'tests/test_bugs.py', 'tests/test_cleanup.py', 'tests/test_config_resolution.py', ...]
    1080-E       assert 39 <= 38
    1081-E        +  where 39 = len({'tests/test_archive.py', 'tests/test_base_ci.py', 'tests/test_board.py', 'tests/test_bugs.py', 'tests/test_cleanup.py', 'tests/test_config_resolution.py', ...})

### Call 112

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    o='''common dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), and writes the hand gate's ticket in the gate queue there while it waits (`_hand_slot()`,
    309), the two files'''
    n='''common dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), and writes the hand
    gate's ticket in the gate queue there while it waits (`_hand_slot()`, 309), the two files'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    grep -n "def test_the_selection_on_this_repo_is_bounded" -B25 tests/test_round_tests.py | grep -n "_resolve_trunk\|38\|BOUND\|parametrize" 
Exit: 0
Output:
    3:948-@pytest.mark.parametrize("case", CORPUS, ids=lambda c: f"{c[0]}-{Path(c[2]).stem}")
    21:966-@pytest.mark.parametrize(
    24:969-     ("folder_ignores", 61), ("_resolve_trunk", 38)],

### Call 113

Command:
    sed -n 960,1000p tests/test_round_tests.py
Exit: 0
Output:
        "tests/test_list_part.py": (
            HEAD + 'def test_it(name):\n    assert list((ROOT / "skills" / name).glob("*.md"))\n'
        ),
        "tests/test_list_tuple.py": (
            HEAD + 'def test_it():\n    for d in (ROOT / "skills", ROOT / "docs"):\n'
            '        assert list(d.rglob("*.md"))\n'
        ),
        "tests/test_list_listed.py": (
            HEAD + 'def test_it():\n    for d in (ROOT / "skills").iterdir():\n'
            '        assert list(d.glob("*.md"))\n'
        ),
        "tests/test_list_sorted.py": (
            HEAD + 'def test_it():\n    for d in sorted((ROOT / "skills").iterdir()):\n'
            '        assert list(d.glob("*.md"))\n'
        ),
        # Round 2: a function's parameter passed a local, a loop's name or an alias of `ROOT`.
        "tests/test_list_passed_local.py": (
            HEAD + 'def _all(d):\n    return list(d.rglob("*.md"))\n\n\n'
            'def test_it():\n    d = ROOT / "skills"\n    assert _all(d)\n'
        ),

### Call 114

Command:
    grep -n "^rounds = \|rounds = _load\|import.*rounds" tests/test_round_tests.py | head -3
Exit: 0
Output:
    24:rounds = importlib.util.module_from_spec(_spec)

### Call 115

Command:
    sed -n 18,26p tests/test_round_tests.py; cat > /tmp/sel355.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    root = Path.cwd()
    spec = importlib.util.spec_from_file_location("rounds", root / sys.argv[1])
    rounds = importlib.util.module_from_spec(spec); spec.loader.exec_module(rounds)
    picked = sorted(set(rounds.select_names(root, {"_resolve_trunk"})))
    print(len(picked), "tests/test_machine.py" in picked)
    EOF
    echo
Exit: 0
Output:
    import pytest

    ROOT = Path(__file__).resolve().parents[1]
    SELECTOR = ROOT / ".sdlc" / "round-tests.py"
    ROUND_CHECK = ROOT / "round-check.sh"
    _spec = importlib.util.spec_from_file_location("sdlc_round_tests_test", SELECTOR)
    rounds = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(rounds)

### Call 116

Command:
    uv run --group dev python /tmp/sel355.py .sdlc/round-tests.py
Exit: 0
Output:
    40 True

### Call 117

Command:
    sed -i '' 's/print(len(picked), "tests\/test_machine.py" in picked)/print(len(picked), [p for p in picked if "gate" in p or "machine" in p or "factory" in p])/' /tmp/sel355.py && uv run --group dev python /tmp/sel355.py .sdlc/round-tests.py; grep -n "_resolve_trunk" .sdlc/round-tests.py | head -3
Exit: 0
Output:
    40 ['tests/test_factory_agent.py', 'tests/test_factory_decisions.py', 'tests/test_factory_depth.py', 'tests/test_factory_docs.py', 'tests/test_factory_loop.py', 'tests/test_factory_park.py', 'tests/test_factory_seed.py', 'tests/test_factory

### Call 118

Command:
    sed -n 1,60p .sdlc/round-tests.py | head -70
Exit: 0
Output:
      script change when `main()` or a command is in a changed definition's bounded reach (within
      `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, a
      deleted definition, no top-level `main()` unless a loader binds it (a bound module,
      `bound_modules()`: `retro = _load_retro()`, whose definitions reach the loader's commands
      through `retro.<name>`), or that won't parse (`starts_script()`): it
      imports `uv_run`, or a `subprocess` call in it, or in a function of the tests' own helpers it
      reads, has an argv naming `--script` or a script's path, through the values its scope, the
      module or the helpers assign a name, or a loaded module's own path (`<module>.__file__`, or a
      name a script assigns its own file, `FACTORY_SCRIPT`). A test that won't parse counts; a
      docstring, a comment or an asserted string never does. An argv it can't read (a parameter, an
      unknown call's result, an alias of `subprocess.run`) starts nothing here; the name graph still
      reaches what the test calls.
    - Any other path (a skill, an agent, a doc) runs the tests naming the path, its file name, or a
      folder name below its top level (`ship` in `skills/ship/SKILL.md`; `plugins/factory/` removed
      first), never the top-level folder's (`docs`); and the tests whose code lists a checkout folder
      holding it (`lists()`: `glob`, `rglob`, `iterdir`, `os.walk`, …, the folder read as an argv
      is, a module function's parameter as what the module's calls pass it, a scratch folder such
      as `tmp_path` listing nothing, and a part, a pattern or a listed name it can't read any
      folders or files under what it can).
    - `ALWAYS` runs every time.

### Call 119

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_round_tests.py"); s=p.read_text()
    o='''     ("folder_ignores", 61), ("_resolve_trunk", 38)],'''
    n='''     ("folder_ignores", 61), ("_resolve_trunk", 39)],'''
    assert s.count(o)==1; s=s.replace(o,n)
    o='''    count on this checkout, `ALWAYS` included (the intent's before: 42, 57, 24, 29, 63, 68). This
        file names each one as this test's own data, so it picks itself, and isn't counted."""'''
    n='''    count on this checkout, `ALWAYS` included (the intent's before: 42, 57, 24, 29, 63, 68). This
        file names each one as this test's own data, so it picks itself, and isn't counted.
        `_resolve_trunk`'s rose by one with 355's `tests/test_machine.py`, which calls the factory's
        `cmd_gate` and `cmd_accept`, names `sdlc.py` defines too."""'''
    assert s.count(o)==1; s=s.replace(o,n)
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/ >/dev/null; uv run --group dev ruff check . | tail -1
Exit: 0
Output:
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_round_tests.py. Call Read before editing.]

### Call 120

Command:
    uv run --group dev pytest -q -n 6 tests/test_land.py tests/test_train.py tests/test_feature_map.py tests/test_round_tests.py 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    FAILED tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together
    2 failed, 537 passed, 1 skipped in 229.84s (0:03:49)

### Call 121

Command:
    awk 'length > 100 {print NR": "length}' AGENTS.md; uv run --group dev pytest -q tests/test_train.py -k starts_a_rounds_reviewers_together 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    12: 103
    313: 164
    E       AssertionError: together
    E       assert 1797146903.789354 < 1797146903.703906
    E        +  where 1797146903.789354 = max(<generator object test_train_run_starts_a_rounds_reviewers_together.<locals>.<genexpr> at 0x10808fd30>)
    E        +  and   1797146903.703906 = min(<generator object test_train_run_starts_a_rounds_reviewers_together.<locals>.<genexpr> at 0x10808f370>)
    1 failed, 265 deselected in 12.82s

### Call 122

Command:
    sed -n 311,315p AGENTS.md; git diff HEAD -- AGENTS.md | sed -n 1,10p | head -3; grep -n "def test_train_run_starts_a_rounds_reviewers_together" -A40 tests/test_train.py | head -50
Exit: 0
Output:
    3041-# loop's startup takes a minute or more on a loaded machine; one bound for every kill test.
    3042-STARTED_WITHIN = 120
    3043-
    3044-
    3045-@needs_uv
    3046-@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    3047-@pytest.mark.real_processes
    3048-def test_a_killed_train_run_resumes(tmp_path, capsys, monkeypatch) -> None:
    3049-    """147 R8: a loop killed while a stand-in reviewer blocks leaves state a second `train --run`
    3050-    resumes from: every change closed once, and no branch carries another change's commit.
    3051-    147 R1: that `train --run`, its agents stood in for by a fake `claude`, ends `done` with three
    3052-    `Close` commits on the base branch's first-parent line, in order, gated once."""
    3053-    root, trees = _three(tmp_path, check="true")
    3054-    flag = tmp_path / "blocked"
    3055-    calls = fake_claude(
    3056-        tmp_path,
    3057-        monkeypatch,
    3058-        {
    3059-            f"{trees[1].name}:reviewer-behaviour": {"block": str(flag)},
    3060-        },

### Call 123

Command:
    python3 -c "import os; print(os.cpu_count(), getattr(os,'process_cpu_count',lambda:None)())"; grep -n "^REVIEWED" tests/test_train.py
Exit: 0
Output:
    10 None
    48:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]

### Call 124

Command:
    grep -n "def _conflicting" -A25 tests/test_train.py | head -40; grep -n "factory.toml" tests/test_train.py | head
Exit: 0
Output:
    998-        root,
    999-        "second",
    1000-        {"README.md": "second's one\ntwo\nthree\n", **(extra or {})},
    1001-        tier=2 if tier2 else 1,
    1002-    )
    1003-    return root, [first, second]
    1004-
    1005-
    1006-def _resolving(tree: Path, files: list[str]) -> None:
    1007-    assert files == ["README.md"], files
    1008-    (tree / "README.md").write_text("first's one, and second's\ntwo\nthree\n", encoding="utf-8")
    1009-
    1010-
    1011-@needs_uv
    1012-def test_a_train_resolution_is_reviewed_before_it_closes(tmp_path, capsys) -> None:
    1013-    """R4: a stack conflict resolved in change 2 is reviewed by every reviewer at its depth after
    1014-    the tip's gate passes; `land --close` refuses it while that review is missing."""
    1015-    root, trees = _conflicting(tmp_path)
    1967:    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")
    2063:    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")

### Call 125

Command:
    sed -n 1960,1975p tests/test_train.py; grep -n "^def _repo" -A30 tests/test_train.py | head -40
Exit: 0
Output:
    355-        )
    356-    _git(root, "init", "-q", "-b", "main")
    357-    _git(root, "add", "-A")
    358-    _git(root, "commit", "-q", "-m", "init")
    359-    return root
    360-
    361-
    362-def _ready(
    363-    root: Path, slug: str, edit: dict[str, str], tier: int = 1, gone: tuple[str, ...] = ()
    364-) -> Path:
    365-    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
    366-    `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
    367-    test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
    368-    factory run leaves one. Returns its worktree."""
    369-    assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    370-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    371-    folder = tree / ".sdlc" / "work" / tree.name
    372-    intent = folder / "intent.md"
    373-    text = intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test")
    374-    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8", newline="\n")

### Call 126

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); s=p.read_text()
    o='''    """147 R10: a resolved conflict's landing round needs every reviewer at the run's depth; the
        loop starts their sessions together, so each starts before any ends."""
        root, trees = _conflicting(tmp_path)'''
    n='''    """147 R10: a resolved conflict's landing round needs every reviewer at the run's depth; the
        loop starts their sessions together, so each starts before any ends. Its pool fits them all
        (355: a pool of 24 keeps 7 slots for agents), whatever this machine's cores."""
        root = _repo(tmp_path, "true")
        (root / ".sdlc" / "factory.toml").write_text("[machine]\\nslots = 24\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "machine.slots = 24")
        trees = [_ready(root, "first", {"README.md": "first's one\\ntwo\\nthree\\n"}),
                 _ready(root, "second", {"README.md": "second's one\\ntwo\\nthree\\n"})]  # fmt: skip'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    p=Path("AGENTS.md"); s=p.read_text()
    o='''gate's ticket in the gate queue there while it waits (`_hand_slot()`, 309), the two files core writes for the factory to read, and reads the queue's tickets and the
    person's urgent marks,'''
    n='''gate's ticket in the gate queue there while it waits (`_hand_slot()`, 309), the two files core
    writes for the factory to read, and reads the queue's tickets and the person's urgent marks,'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    awk 'length > 100 {print FILENAME": "NR": "length}' AGENTS.md; git diff HEAD -- AGENTS.md | grep "^-" | awk 'length > 101' | head -2
Exit: 0
Output:
    AGENTS.md: 12: 103
    AGENTS.md: 314: 167

### Call 127

Command:
    sed -n 12p AGENTS.md; git show HEAD:AGENTS.md | awk 'length > 100 {print NR": "length}'; sed -n 312,316p AGENTS.md
Exit: 0
Output:
    stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    12: 103
    common dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), and writes the hand
    gate's ticket in the gate queue there while it waits (`_hand_slot()`, 309), the two files core
    writes for the factory to read, and reads the queue's tickets and the person's urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and, at ship's
    yes alone, ticks a run's
    open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and

### Call 128

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    o='''writes for the factory to read, and reads the queue's tickets and the person's urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and, at ship's
    yes alone, ticks a run's
    open defaults'''
    n='''writes for the factory to read, and reads the queue's tickets and the person's urgent marks,
    for the hand gate, `status` and the board (`gate_queue()`), and, at ship's yes alone, ticks a
    run's open defaults'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    python3 -c "
    for i,l in enumerate(open('AGENTS.md',encoding='utf-8'),1):
        if len(l.rstrip('\n'))>100: print(i,len(l))"
Exit: 0
Output:
    316 105

### Call 129

Command:
    sed -n 314,320p AGENTS.md
Exit: 0
Output:
    writes for the factory to read, and reads the queue's tickets and the person's urgent marks,
    for the hand gate, `status` and the board (`gate_queue()`), and, at ship's yes alone, ticks a
    run's open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and
    reads the train's run lock, for the board
    (`train_run_held()`), the train log in the git common dir (`TRAIN_LOG`), for close's split of
    `ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in the git common
    dir (`AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`) and its run's report folder,

### Call 130

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    o='''run's open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and
    reads the train's run lock, for the board
    (`train_run_held()`),'''
    n='''run's open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`,
    254), and reads the train's run lock, for the board (`train_run_held()`),'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    python3 -c "
    for i,l in enumerate(open('AGENTS.md',encoding='utf-8'),1):
        if len(l.rstrip('\n'))>100: print(i,len(l))"; echo done
Exit: 0
Output:
    317 146
    done

### Call 131

Command:
    sed -n 315,320p AGENTS.md
Exit: 0
Output:
    for the hand gate, `status` and the board (`gate_queue()`), and, at ship's yes alone, ticks a
    run's open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`,
    254), and reads the train's run lock, for the board (`train_run_held()`), the train log in the git common dir (`TRAIN_LOG`), for close's split of
    `ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in the git common
    dir (`AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`) and its run's report folder,
    `.sdlc/reports/autopilot/<id>/` (its costs,

### Call 132

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    o='''254), and reads the train's run lock, for the board (`train_run_held()`), the train log in the git common dir (`TRAIN_LOG`), for close's split of
    `ready_wait` by cause'''
    n='''254), and reads the train's run lock, for the board (`train_run_held()`), the train log in the
    git common dir (`TRAIN_LOG`), for close's split of `ready_wait` by cause'''
    assert s.count(o)==1; s=s.replace(o,n); p.write_text(s)
    EOF
    python3 -c "
    for i,l in enumerate(open('AGENTS.md',encoding='utf-8'),1):
        if len(l.rstrip('\n'))>100: print(i,len(l))"; echo done
Exit: 0
Output:
    318 147
    done

### Call 133

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    p=Path("AGENTS.md"); lines=p.read_text().split("\n")
    # find paragraph containing line 318 (index 317): from previous blank line to next blank line
    i=317
    a=i
    while lines[a-1].strip(): a-=1
    b=i
    while lines[b].strip(): b+=1
    para=lines[a:b]
    start=next(k for k,l in enumerate(para) if "`_hand_slot()`), and appends" in l)
    end=next(k for k,l in enumerate(para) if "ready_wait" in l and k>start)
    # rewrap only the span from start to the line after end (keeping the rest)
    chunk=" ".join(para[start:end+2])
    wrapped=textwrap.wrap(chunk, width=100, break_long_words=False, break_on_hyphens=False)
    new=para[:start]+wrapped+para[end+2:]
    lines[a:b]=new
    p.write_text("\n".join(lines))
    EOF
    python3 -c "
    for i,l in enumerate(open('AGENTS.md',encoding='utf-8'),1):
        if len(l.rstrip('\n'))>100: print(i,len(l))"; git diff HEAD -- AGENTS.md | head -60
Exit: 0
Output:
    +close's split of `ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in
    +the git common dir (`AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`) and its run's report folder,
     `.sdlc/reports/autopilot/<id>/` (its costs,
     `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), a seed group's
     private folder, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards (`seed_drafts()`), and
    @@ -357,9 +356,11 @@ steps; `fresh` moves a change's branch onto the base before a build or a spec, t
     answer starting `upgrade to Tier 2`, through `sdlc`'s own `upgrade`, once, its round counted as a
     restart's (`read_upgrade()`); `move` moves a Tier 2 requirement to the spec's Verification by one
     fixed edit of `spec.md`, only on the person's blocking answer starting `move R<n> to Verification`,
    -the spec itself its record (`move_spec()`), so no agent edits an approved spec; a gate holds one
    -of `gate_jobs` slots, locks in the git common dir, never `sdlc.lock`, given in the gate queue's
    -order (`queue_order()`: landings, then urgent, then dependents and the longest wait); a gate,
    +the spec itself its record (`move_spec()`), so no agent edits an approved spec; every heavy step
    +(a gate, `check`, `precheck`, `accept`, an agent session) holds its plugin-defined weight of the
    +base branch's `[machine] slots` (`step_weight()`, `machine_slots()`), locks in the git common dir,
    +never `sdlc.lock`, given in the gate queue's order (`queue_order()`: landings, then urgent, then
    +dependents and the longest wait; `take_plan()`), and is told its share in `SDLC_CPUS`; a gate,
     build or accept
     record is read as a verdict only while the records ledger in the git common dir vouches for it
     (`vouched()`, `RECORDS_LEDGER`), which its writer

### Call 134

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_fits_100_columns tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed in 67.72s (0:01:07)

### Call 135

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 355
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/355-machine-budget/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 136

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 35%]
    ........................................................................ [ 70%]
    ............................................................             [100%]
    204 passed in 10.11s

### Call 137

Command:
    grep -qF '[machine] slots' plugins/factory/README.md && grep -qF '[machine] slots' docs/REFERENCE.md && ! grep -q '^gate_jobs' .sdlc/factory.toml
Exit: 0
Output:
    (Bash completed with no output)

### Call 138

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_round_tests.py
     M tests/test_train.py
    ?? .sdlc/work/355-machine-budget/
    ?? tests/test_machine.py
    d9f37a6a Close 354-evidence-redact-host-patterns

