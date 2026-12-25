# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d9e0bd1c-e4ee-491c-9280-54a1d15db714
Task: build

### Call 1

Command:
    cd .sdlc/work/560-read-only-commands-hold-no-slot && ls -la && cat intent.md spec.md; cat plan.md decisions.md notes.md 2>/dev/null; git status --short; git log --oneline | head -3
Exit: 0
Output:
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    ?? ./
    ccb47a13 File 2026-12-24-27, 2026-12-24-28, 2026-12-24-29, 2026-12-24-30
    55ddb6e0 Close 556-task-box-closing-reference
    066cc788 A closing keyword before a task-list box still has its reference quoted

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py; cat plugins/factory/scripts/machine_pool.py; grep -rn "slot" plugins/factory/scripts/*.py | grep -v machine_pool.py | head -120
Exit: 0
Output:
    (eval):1: no matches found: plugins/factory/scripts/*.py
    cat: plugins/factory/scripts/machine_pool.py: No such file or directory
    (eval):1: no matches found: plugins/factory/scripts/*.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot && grep -n "command_run\|command_hold\|_run_unheld\|COMMAND_LOG\|BASH_TOOL_RE\|command_audit\|COMMAND_SLOTS_OFF\|COMMAND_WAIT\|command-run\|BashTool\|_simple_commands\|_path_refusal\|read_only_command" -r plugins scripts tests docs .sdlc/*.md AGENTS.md; ls tests/fixtures/shell-prefix; ls .sdlc/work/560-read-only-commands-hold-no-slot/runs
Exit: 0
Output:
    tests/test_unrun.py:481:    code = factory.cmd_command_run(root, NAME, "normal", None, script)
    tests/test_autopilot.py:2321:    """R21: acceptance checks every one of which `read_only_command()` passes run through
    docs/FEATURES.md:89:- **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent
    docs/FEATURES.md:90:- **`command-timeout`**: the `PreToolUse` hook a per-command session is given, which raises a Bash call's own `timeout` by its wait for a slot, changing nothing else and deciding no permission. Specified: `plugins/factor
    tests/test_modules.py:384:    "_busy", "SlotWaitExpired", "MemoryWaitExpired", "agent_hold", "command_hold",
    tests/test_modules.py:1399:# promises. An agent's own command under `command-run` (363) takes an agent's share too.
    tests/test_modules.py:1400:SHARED_CHILDREN = {"_run_check", "_claude", "cmd_command_run"}
    captured.json
    heredoc.txt
    permissions.json
    plain.txt
    redirect.txt
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 4

Command:
    sed -n 8700,8800p plugins/factory/scripts/factory.py; echo -----; sed -n 9000,9320p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cli_command_run(root: Path, args) -> int:
        record = Path(args.record) if args.record else None
        log = Path(args.log) if args.log else None
        script = args.command[0] if len(args.command) == 1 else shlex.join(args.command)
        return cmd_command_run(Path(args.root), args.change, args.level, record, script, log)


    def holds(role: str, reply: str, task: str | None = None) -> bool:
        """Whether a reply holds what `role` is asked to give: a reviewer's `VERDICT:` line, the
        approver's `DECISION:` line (its `CHECKS:` line for `land-checks`), the arbiter's `- KEPT:`
        or `- DROPPED:` line, the builder's `## Evidence`, or the spec-writer's draft (a bare `---`,
        its frontmatter's opening, as `split_draft()` finds it). It only picks which of a session's
        replies `agent` files, never what the reply says: `verdicts` and `land-verdicts` still read
        the file."""
        lines = reply.splitlines()
        if role in run_records.REVIEWERS:
            return any(map(run_records.VERDICT_RE.match, lines)) or unrun_said(reply)
        if role == "approver":
            return any(
                map(CHECKS_RE.match if task == "land-checks" else run_records.DECISION_RE.match, lines)

### Call 5

Command:
    sed -n 2040,2285p plugins/factory/scripts/landing.py; grep -n "sys.platform\|def child_env" plugins/factory/scripts/factory.py | head -40; grep -n "READ_ONLY_PROGRAMS\|READ_ONLY_GIT" -r plugins scripts tests
Exit: 0
Output:
    CHANGED = "checks.md changed since the yes"


    def checks_clearance(tree: Path, folder: Path, mine: dict) -> dict:
        """Whether a train may run change `folder`'s acceptance checks as stacked without the person
        (185 R2–R8), from its entry `mine` in the train: `clear`, the `step` to name (`accept`, or
    2724:        note = shell_note(sys.platform)
    6560:def child_env(cpus: int | None = None) -> dict[str, str]:
    8861:    managed = MANAGED_SETTINGS.get("linux" if sys.platform.startswith("linux") else sys.platform)
    plugins/factory/scripts/landing.py:2079:# `git` only with `READ_ONLY_GIT`'s subcommands as its very next word, never with an option that
    plugins/factory/scripts/landing.py:2080:# writes a file or runs a program (`READ_ONLY_GIT_REFUSED`). Everything else stops the train.
    plugins/factory/scripts/landing.py:2081:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    plugins/factory/scripts/landing.py:2083:READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    plugins/factory/scripts/landing.py:2084:READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    plugins/factory/scripts/landing.py:2164:    one of `READ_ONLY_PROGRAMS`, named bare, with no `VAR=value` before it; `git` takes one of
    plugins/factory/scripts/landing.py:2165:    `READ_ONLY_GIT` as its very next word and none of `READ_ONLY_GIT_REFUSED`; each of `GREPS`
    plugins/factory/scripts/landing.py:2187:        if program not in READ_ONLY_PROGRAMS:
    plugins/factory/scripts/landing.py:2189:        if program == "git" and (len(words) < 2 or words[1] not in READ_ONLY_GIT):
    plugins/factory/scripts/landing.py:2194:            if program == "git" and word.startswith(READ_ONLY_GIT_REFUSED):

### Call 6

Command:
    sed -n 1690,2130p tests/test_machine.py; for f in tests/fixtures/shell-prefix/*; do echo "== $f"; cat $f; done
Exit: 0
Output:
            "refused": false
          },
          "denied": {
            "ran": false,
            "refused": true
          },
          "asked": {
            "ran": false,
            "refused": true
          },
          "plain": {
            "ran": true,
            "refused": false
          }
        }
      }
    }
    == tests/fixtures/shell-prefix/plain.txt
    source @SNAPSHOT@ 2>/dev/null || true && { \builtin shopt -u extglob failglob || \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_QUOTES NO_EQUALS; } >/dev/null 2>&1 || true && { \builtin unalias --
    source @SNAPSHOT@ 2>/dev/null || true && { \builtin shopt -u extglob failglob || \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_QUOTES NO_EQUALS; } >/dev/null 2>&1 || true && { \builtin unalias --

### Call 7

Command:
    sed -n 2940,3050p tests/test_machine.py; sed -n 4040,4130p tests/test_machine.py; sed -n 4060,4175p tests/test_train.py; sed -n 110,160p tests/test_unrun.py; sed -n 460,500p tests/test_unrun.py; sed -n 1390,1440p tests/test_modules.py; sed -n 2595,2640p tests/test_factory_agent.py
Exit: 0
Output:
        folder = root / ".sdlc" / "work" / NAME
        words = folder / "runs" / "tell.md"
        words.parent.mkdir(parents=True)
        words.write_text("Keep the screen.\n", encoding="utf-8")
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        assert code == 1 and "agent" in out["refusals"][0], out
        assert words.exists() and not (folder / "decisions.md").exists()


    def test_the_shell_note_follows_the_cut_of_a_long_upgraded_preview() -> None:
        """378 R19 (nit 2026-12-10-14): an upgraded `start` whose spec runs past `PREVIEW_LINES` is
        cut, and the shell note is still the preview's last line, after the cut's closing line."""
        start = {
            "light": {"rounds": 1, "reviewers": ["code"]}, "rounds": 3, "reviewers": ["code", "test"],
            "max_runs": 12, "models_at": {"full": {"builder": "opus"}, "light": {"builder": "sonnet"}},
            "upgraded": {"round": 2, "decision": "D1", "answer": "upgrade to Tier 2"},
        }  # fmt: skip
        spec = "\n".join(f"R{n}. It holds {n}." for n in range(1, factory.PREVIEW_LINES + 10))
        text = factory.build_preview(start, "./check.sh", spec, note=factory.SHELL_UNKNOWN)

### Call 8

Command:
    grep -n -i "per-command\|each Bash call\|Bash call\|SDLC_MACHINE_HELD\|each command\|shell command" plugins/factory/README.md plugins/factory/MACHINE.md docs/*.md README.md AGENTS.md plugins/factory/prompts/* plugins/factory/skills -r; echo; grep -n -i "Sdlc-Use" docs/*.md plugins/factory/*.md; echo; grep -n -i "Bash call\|per command\|each command\|held call" plugins/factory/scripts/*.py scripts/*.py scripts/trackers/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:8627:    each shell command it runs goes through `command-run`, and each Bash call takes an agent's
    plugins/factory/scripts/factory.py:8705:# session through `command-run`: a Bash call's script holds an agent's weight for as long as it
    plugins/factory/scripts/factory.py:8715:# host's `allow` rules leave holds per command; its `deny` and `ask` rules still fall back
    plugins/factory/scripts/factory.py:8748:# Each session's held calls, one line each, in the git common dir: written by `command-run`, read
    plugins/factory/scripts/factory.py:9039:    """What `command-timeout` prints for the hook's JSON `text` (374 R8): for a Bash call with a
    plugins/factory/scripts/factory.py:9070:    "raise a per-command session's Bash call's own timeout by its wait for a slot (a hook)",
    plugins/factory/scripts/factory.py:9230:    """A script the harness runs through the prefix that is no Bash call (a host's hook, an MCP
    plugins/factory/scripts/factory.py:9293:    "run a factory session's shell command, a Bash call holding its slot in the machine's pool",
    plugins/factory/scripts/factory.py:9298:    arg("--log", help="the session's log of held calls, which the audit reads"),
    plugins/factory/scripts/machine_pool.py:4:each command it runs) holds a share of one pool, the base branch's `[machine] slots` (else the
    plugins/factory/scripts/train.py:1836:    """`_run_group()`, then each command that failed on git's lock run again on its own, after
    scripts/retro.py:130:        "needs": "a mark each command leaves on the records it writes, so an edit without one "
    scripts/retro.py:283:    """The suite's run times, from `retro.test_times`: each command's JUnit XML report through
    scripts/retro.py:287:    the median and `SLOW_LEAST` seconds. Each command's row says what it gave, never its output."""
    scripts/retro.py:4383:    """Each skill's runs and each command's calls across `changes`: a command's from `Sdlc-Tool`
    scripts/run_records.py:3240:    taken by each command its session runs (`command-run`, 363) or, under the fallback, by the
    scripts/sdlc.py:78:# The registry: each command declares its own parser and its adapter, beside its handler, with
    scripts/sdlc.py:5970:# What a Bash call runs when it is the skill's own flow: a call of it that comes back without an
    scripts/sdlc.py:6052:    blocks), never in the agent's own words or the prompt, and no later Bash call naming
    scripts/sdlc.py:13681:    """For each command key setup asks about, the repo's tasks whose names suggest it."""

### Call 9

Command:
    sed -n 395,530p plugins/factory/README.md; echo ----; sed -n 565,592p plugins/factory/README.md; echo ---; sed -n 1705,1730p plugins/factory/README.md; echo ==== ; sed -n 1,80p plugins/factory/MACHINE.md; echo ===; sed -n 550,585p docs/REFERENCE.md; echo; sed -n 3140,3185p docs/REFERENCE.md; grep -n "A hold lasts" -r plugins docs
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 10

Command:
    sed -n 6460,6475p plugins/factory/scripts/factory.py; sed -n 6555,6625p plugins/factory/scripts/factory.py; sed -n 8615,8700p plugins/factory/scripts/factory.py; sed -n 4020,4060p tests/test_train.py; sed -n 1440,1500p tests/test_modules.py; sed -n 1,75p tests/test_machine.py; sed -n 180,200p docs/REFERENCE.md; grep -n "dequote\|ANSI\|\$'" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
      `sdlc-deploy.<NNN-slug>.lock` in the git common dir. `status` and the board try it read-only,
      never creating it: held is a deploy still running; free, with no outcome written, is a close that
      stopped before its deploy finished, and the way on is to rerun `/sdlc:close <NNN>`. No clock
      decides which.
    - `stopped`: it ended any way but exit 0, or never ran. It keeps its `command`, its `exit` (null
      when there is none: a timeout, or a deploy that never ran), its last line (`line`: the last
      non-empty line of stderr, else of stdout) and the tail of what it printed: the last 20
      non-empty lines of stdout and of stderr, kept apart, each cut to 300 characters, exactly as
      printed. One that never ran says `why` instead: a refused push, a base config from before the
      merge that can't be read, a command that can't start.
    - `waiting`: it exited with a code `land_deploy_handover` lists. It keeps what a stopped deploy
      keeps, and, when its kept output holds one, `person_command`: the newest line of stdout's kept
      tail, then of stderr's, that parses as a JSON object whose `command` is a non-empty string
      (`{"command": "! make deploy -- 7"}`), stripped. No other key, and no line outside the kept
      tails, is read, and only a `waiting` deploy reads anything. The command is shown, never run.
      A timeout, or a deploy that never ran, is `stopped` whatever the list holds.

    Exit 0 removes the entry, and close reports `deploy: {state: done}`. Either way the change has
    landed and close exits 0. A deploy past thirty minutes is killed with its whole process group,
    never its shell alone, and is stopped. A host's `SDLC-OWED:` lines are no longer read; they show as printed, like any other line.

### Call 11

Command:
    grep -rn -i "slots-off\|slots_off\|without its slot\|without taking\|its slot whole\|holds are off" plugins scripts docs skills AGENTS.md tests | cut -c1-220; echo; grep -n "landing\.[_a-z]*(" plugins/factory/scripts/factory.py | head -5; sed -n 1,30p plugins/factory/scripts/machine_pool.py; sed -n 3230,3250p scripts/run_records.py; grep -n "MACHINE_HISTORY\|TICKET_GLOB\|HOLD_GLOB" scripts/run_records.py plugins/factory/scripts/factory.py | head; for f in $(git rev-parse --git-common-dir)/sdlc-factory-command-run-*.sh; do tail -1 $f; done; tail -5 .sdlc/work/560-read-only-commands-hold-no-slot/runs/machine-waits.jsonl; grep -n "def _change" -A25 tests/factory_helpers.py
Exit: 0
Output:
    110-) -> Path:
    111-    root = tmp_path / "repo"
    112-    root.mkdir(parents=True)
    113-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    114-    if config is not None:
    115-        (root / ".sdlc").mkdir()
    116-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    117-    _git(root, "init", "-q", "-b", "main")
    118-    _git(root, "add", "-A")
    119-    _git(root, "commit", "-q", "-m", "init")
    120-    _git(root, "checkout", "-q", "-b", branch)
    121-    folder = root / ".sdlc" / "work" / NAME
    122-    folder.mkdir(parents=True)
    123-    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    124-    # Each as its writer leaves it, so the output checks (428) pass: a spec holds a requirement.
    125-    (folder / "spec.md").write_text(
    126-        "# 008 — spec.md\n\nWritten.\n\n## Requirements\n\nR1. It holds.\n", encoding="utf-8"
    127-    )
    128-    (folder / "plan.md").write_text("# 008 — plan.md\n\nWritten.\n", encoding="utf-8")
    129-    return root

### Call 12

Command:
    sed -n 8968,8998p plugins/factory/scripts/factory.py; grep -n "status.*slots\|ls .*cat\|slot-free" -r docs plugins README.md | head; ls .sdlc/work/; cat .sdlc/config.toml | head -60; git log --stat -3 --format=%s | head -40
Exit: 0
Output:
     .../reviews/round-1/docs.md                        |  21 --
     .../reviews/round-1/security.md                    |  25 ---
     .../reviews/round-1/test.md                        |  21 --
     .../runs/approver.sessions                         |   1 -
     .../runs/builder.sessions                          |   1 -
     .../runs/costs.jsonl                               |   9 -
     .../runs/land-step.md                              |   6 -
     .../runs/land-times.jsonl                          |   5 -
     .../runs/land-train.md                             |   7 -
     .../runs/machine-use.jsonl                         |  51 -----
     .../runs/machine-waits.jsonl                       |  34 ---
     .../runs/mend-causes                               |   1 -
     .../556-task-box-closing-reference/runs/mended     |   1 -
     .../runs/never-ran.jsonl                           |   1 -
     .../556-task-box-closing-reference/runs/owed.md    |   5 -
     .../runs/ready-waits.jsonl                         |   1 -
     .../runs/reviewer-behaviour.sessions               |   3 -
     .../runs/reviewer-code.sessions                    |   1 -
     .../runs/reviewer-docs.sessions                    |   1 -
     .../runs/reviewer-security.sessions                |   1 -

### Call 13

Command:
    cat > /tmp/560_tests.py <<'PY'
    # ---------------------------------------------------------------- 560: a slot-free read


    @pytest.fixture
    def outcome(tmp_path, monkeypatch):
        """How `command-run` takes a call, `free` or `held`, with nothing run: the checkout it judges
        from is `tmp_path / "checkout"`, holding a README, a `src/`, a link out and a link in, beside
        an `outside/`."""
        checkout = tmp_path / "checkout"
        (checkout / "src").mkdir(parents=True)
        (tmp_path / "outside").mkdir()
        for path in ("checkout/README.md", "checkout/src/a.py", "outside/secret"):
            (tmp_path / path).write_text("one\n", encoding="utf-8")
        (checkout / "out-link").symlink_to(tmp_path / "outside", target_is_directory=True)
        (checkout / "in-link").symlink_to(checkout / "src", target_is_directory=True)
        monkeypatch.setattr(factory, "_run_unheld", lambda command: 0)

        def held(*a, **k):
            raise factory.SlotWaitExpired(0)

        monkeypatch.setattr(factory, "command_hold", held)

        def take(command: str, here: Path | None = None, script: str | None = None) -> str:
            monkeypatch.chdir(here or checkout)
            code = factory.cmd_command_run(
                checkout, NAME, "normal", None, _tool(command) if script is None else script
            )
            return {0: "free", factory.COMMAND_BUSY_EXIT: "held"}[code]

        return take


    def _pool_files(root: Path) -> list[str]:
        """What the pool left in the git common dir (a hold, a ticket, its history, a slot's file)
        and in the change's `runs/`."""
        runs = root / ".sdlc" / "work" / NAME / "runs"
        return sorted(p.name for p in [*_common(root).glob("sdlc-factory-*"), *runs.iterdir()])


    def test_a_slot_free_read_never_enters_the_pool(tmp_path, capfd, monkeypatch) -> None:
        """560 R1: `machine_slots()` is never entered for a slot-free read."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.chdir(root)

        def entered(*a, **k):
            raise AssertionError("a slot-free read reached the pool")

        monkeypatch.setattr(factory.machine_pool, "machine_slots", entered)
        assert _command_run(root, "cat README.md | head -n 5") == 0
        assert capfd.readouterr().out == "a repo\n"
        assert _pool_files(root) == []


    def test_a_slot_free_read_runs_with_the_agents_room_full(tmp_path, capfd, monkeypatch) -> None:
        """560 R1: with every slot agents may hold taken and the machine short of memory, a slot-free
        read runs at once, leaving no hold, ticket, wait row, use row or history."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.chdir(root)
        monkeypatch.setattr(factory, "COMMAND_WAIT", 0.3)
        monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: True)
        with ExitStack() as stack:
            _hold_slots(stack, root, [2, 3])
            before = _pool_files(root)
            assert _command_run(root, "grep -c repo README.md") == 0
            assert _pool_files(root) == before
            assert _command_run(root, "wc -l README.md; pytest -q") == factory.COMMAND_BUSY_EXIT
        assert capfd.readouterr().out == "1\n"


    @pytest.mark.parametrize(
        "command",
        [
            "grep -rn keep src",
            "cat README.md | head -n 5",
            "git diff --stat",
            "grep -q a README.md && tail -n 2 README.md",
            "cat README.md\nwc -l README.md",
            "grep -n 'a > b; c' README.md",
            "true",
        ],
    )
    def test_a_listed_read_is_slot_free(outcome, command) -> None:
        """560 R2: a call whose every simple command the acceptance checks' list passes."""
        assert outcome(command) == "free"


    @pytest.mark.parametrize(
        "command",
        [
            "cat README.md; pytest -q",
            "cat README.md | python3",
            "cat README.md && make",
            "cat README.md || make",
            "cat README.md\npytest -q",
            "pytest -q & cat README.md",
            "cat README.md > out.txt",
            "cat < README.md",
            "cat $(make)",
            "cat `make`",
            "cat *.md",
            "git status",
            "git -C . log",
            "git push",
            "grep -R keep .",
            "grep -rS keep .",
            "grep --dereference-recursive keep .",
            "find . -name a.py",
            "rg keep",
            "awk '{print}' README.md",
            "/bin/cat README.md",
            "FOO=1 cat README.md",
            "cat 'open",
        ],
    )
    def test_a_call_off_the_list_holds_its_slot(outcome, command) -> None:
        """560 R2: one command off the list, or anything the list refuses, holds the whole call."""
        assert outcome(command) == "held"


    @pytest.mark.parametrize(
        "command",
        [
            "sed -n 5p README.md",
            "sed -n 1,40p README.md src/a.py",
            "sed -n '10,$p' README.md",
            "sed -n '1,5p;9p;20,$p' README.md",
            "cat README.md | sed -n 1,5p",
            "ls",
            "ls -la src",
            "ls -R --color=never src README.md",
            "ls src; sed -n 1p README.md | wc -l",
        ],
    )
    def test_sed_by_line_number_and_ls_are_slot_free(outcome, command) -> None:
        """560 R3: the two reads added for slots alone."""
        assert outcome(command) == "free"


    @pytest.mark.parametrize(
        "command",
        [
            "sed 5p README.md",
            "sed",
            "sed -n",
            "sed -i 5p README.md",
            "sed -i -n 5p README.md",
            "sed -n -i 5p README.md",
            "sed -n 5p -i README.md",
            "sed -n 5p README.md -i",
            "sed -n 5p --in-place README.md",
            "sed -n 'w out' README.md",
            "sed -n '5p;w out' README.md",
            "sed -n '5p\nw out' README.md",
            "sed -n '1e date' README.md",
            "sed -n 's/a/b/p' README.md",
            "sed -n '/x/p' README.md",
            "sed -n 5p ../outside/secret",
            "sed -n 5p /etc/passwd",
            "sed -n 5p out-link/secret",
            "ls ..",
            "ls /",
            "ls ~",
            "ls -la out-link",
            "ls -- -d/../../outside",
            "/bin/ls src",
        ],
    )
    def test_any_other_sed_or_ls_holds_its_slot(outcome, command) -> None:
        """560 R3: `sed` that isn't printing lines by number, any option after its script, and
        either naming a file that reaches outside the working directory."""
        assert outcome(command) == "held"


    def test_paths_are_judged_from_where_the_command_runs(tmp_path, outcome) -> None:
        """560 R4: relative paths from the working directory, the checkout or a folder in it; an
        absolute one passes only when it resolves inside that directory; `..` and a link out never."""
        checkout, src = tmp_path / "checkout", tmp_path / "checkout" / "src"
        for program in ("cat", "sed -n 1p", "ls", "grep -n one"):
            assert outcome(f"{program} {checkout}/src/a.py") == "free", program
            assert outcome(f"{program} {checkout}/in-link/a.py") == "free", program
            assert outcome(f"{program} src/a.py") == "free", program
            assert outcome(f"{program} {tmp_path}/outside/secret") == "held", program
            assert outcome(f"{program} {checkout}/out-link/secret") == "held", program
            assert outcome(f"{program} {checkout}/src/../README.md") == "held", program
            assert outcome(f"{program} src/../README.md") == "held", program
            assert outcome(f"{program} out-link/secret") == "held", program
            assert outcome(f"{program} a.py", here=src) == "free", program
            assert outcome(f"{program} {src}/a.py", here=src) == "free", program
            assert outcome(f"{program} {checkout}/README.md", here=src) == "held", program


    def test_a_read_from_outside_the_checkout_holds_its_slot(tmp_path, outcome) -> None:
        """560 R4: the working directory must be the session's checkout or inside it."""
        assert outcome("cat secret", here=tmp_path / "outside") == "held"
        assert outcome("ls", here=tmp_path) == "held", "the checkout's parent"
        assert outcome("ls", here=tmp_path / "checkout" / "out-link") == "held", "a link out"


    @pytest.mark.parametrize(
        "script",
        [
            "eval 'cat README.md' 'src/a.py' < /dev/null && pwd -P >| /dev/null",
            "eval 'cat README.md' < /dev/null && make && pwd -P >| /dev/null",
            "eval 'cat README.md' < /dev/null ; make && pwd -P >| /dev/null",
            "eval 'cat README.md' < README.md && pwd -P >| /dev/null",
            "eval 'cat README.md' < /dev/null && pwd -P >| /dev/null;make",
            "eval 'cat README.md' < /dev/null && pwd -P >| $(make)",
            "eval 'true' && eval 'make' < /dev/null && pwd -P >| /dev/null",
            "eval 'cat README.md < /dev/null && pwd -P >| /dev/null",
        ],
    )
    def test_a_script_that_cant_be_read_for_certain_holds_its_slot(outcome, script) -> None:
        """560 R5: the text after `eval` must be one command and the Bash tool's own ending."""
        assert factory.BASH_TOOL_RE.search(script), "a Bash call, so it is judged"
        assert outcome("", script=script) == "held"


    @pytest.mark.parametrize(
        "command",
        ["true # it's\npytest\n# '", "true;# it's\npytest\n# '", "true #it's\npytest\n# '", "cat '#x'"],
    )
    def test_a_comment_holds_its_slot(outcome, command) -> None:
        """560 R5: a comment's apostrophe can hide a later command, so a word starting `#` holds."""
        assert outcome(command) == "held"


    @pytest.mark.parametrize("error", [OSError, ValueError, RuntimeError])
    def test_an_error_while_judging_holds_the_slot(outcome, monkeypatch, error) -> None:
        """560 R5: a call the script fails to judge is held, never refused or run unheld."""

        def fail(*a):
            raise error("no")

        monkeypatch.setattr(factory.landing, "read_only_command", fail)
        assert outcome("cat README.md") == "held"


    @pytest.mark.parametrize(
        ("command", "code"),
        [("cat README.md", 0), ("grep -q nothing README.md", 1), ("cat README.md gone.txt", 1)],
    )
    def test_a_slot_free_read_comes_through_as_the_bare_command(
        tmp_path, capfd, monkeypatch, command, code
    ) -> None:
        """560 R6: its stdout, stderr and exit are the bare command's, and so is the directory it
        leaves for the next call."""
        root = _pool(tmp_path, monkeypatch)
        (root / "src").mkdir()
        (root / "src" / "README.md").write_text("in src\n", encoding="utf-8")
        monkeypatch.chdir(root / "src")
        seen = []
        for name in ("bare", "free"):
            where = tmp_path / f"{name}-cwd"
            script = _tool(command, str(where))
            if name == "bare":
                done = subprocess.run(factory._agent_shell(script)).returncode
            else:
                assert factory.slot_free(script, root, Path())
                done = factory.cmd_command_run(root, NAME, "normal", None, script)
            got = capfd.readouterr()
            seen.append((done, got.out, got.err, where.exists() and where.read_text(encoding="utf-8")))
        assert seen[0] == seen[1] and seen[0][0] == code, seen
        assert seen[1][3] == (False if code else f"{(root / 'src').resolve()}\n")


    def test_a_slot_free_reads_environment(tmp_path, capfd, monkeypatch) -> None:
        """560 R6: it keeps the agent-session marker and the session's `SDLC_CPUS`, as a bare run
        would, and is told of no weight held, since it holds none."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.chdir(root)
        told, shell = tmp_path / "env.txt", tmp_path / "bin" / "bash"
        shell.parent.mkdir()
        shell.write_text(
            f'#!/bin/sh\nenv > {shlex.quote(str(told))}\nexec {shutil.which("bash")} "$@"\n',
            encoding="utf-8",
        )
        shell.chmod(0o755)
        monkeypatch.setenv("CLAUDE_CODE_SHELL", str(shell))
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        monkeypatch.setenv("SDLC_CPUS", "77")
        monkeypatch.setenv(factory.MACHINE_HELD, "1")

        def env() -> dict[str, str]:
            lines = told.read_text(encoding="utf-8").splitlines()
            told.unlink()
            return dict(line.split("=", 1) for line in lines if "=" in line)

        subprocess.run(factory._agent_shell(_tool("cat README.md")), check=True)
        bare = env()
        assert _command_run(root, "cat README.md") == 0
        free = env()
        for name in (factory.AGENT_SESSION_ENV, "SDLC_CPUS"):
            assert free[name] == bare[name], name
        assert free["SDLC_CPUS"] == "77" and factory.MACHINE_HELD not in free


    def test_the_audit_counts_a_slot_free_read(tmp_path, monkeypatch) -> None:
        """560 R7: a slot-free read is noted in the session's log as a held call is, so a session of
        both isn't taken for one whose wrapper stopped working."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.chdir(root)
        log = tmp_path / "log.txt"
        for command in ("cat README.md", "ls", "true > /dev/null"):
            assert _command_run(root, command, log=log) == 0
        use = root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_USE
        assert len(use.read_text(encoding="utf-8").splitlines()) == 1, "one of the three held"
        stream = "\n".join(line for i in "abc" for line in (_call(i), _result(i, "ok", False)))
        plan = {"where": _common(root), "version": factory._version_text(NEW)}
        done = subprocess.CompletedProcess([], 0, stream)
        assert factory.command_audit(plan, log, done) is None
        assert not (_common(root) / factory.COMMAND_SLOTS_OFF).exists()


    PY
    python3 - <<'PY'
    p='tests/test_machine.py'
    s=open(p,encoding='utf-8').read()
    m="# ---------------------------------------------------------------- R9: a check inside a command\n"
    assert s.count(m)==1
    s=s.replace(m,open('/tmp/560_tests.py',encoding='utf-8').read()+m)
    a='''    assert "per-command holds are off" in out["note"] and out["to"], out
    '''
    assert s.count(a)==1
    s=s.replace(a,a+'''    assert "ran outside the command wrapper" in out["note"], out
        assert "slot" not in out["note"], "a slot-free read takes none either (560 R7)"
    ''')
    s=s.replace("3 of the session's 4 commands ran without taking their slot","3 of the session's 4 commands ran outside the command wrapper")
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    p='tests/test_train.py'
    s=open(p,encoding='utf-8').read()
    a='    ("sed -n 1p README.md", "sed"),\n'
    assert s.count(a)==1
    s=s.replace(a,a+'    # 560 R9: `ls`, as `sed -n` above, is slot-free under `command-run` alone, never run here.\n    ("ls src", "`ls`"),\n')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    PY
    uv run --group dev pytest -q tests/test_machine.py -k "slot_free or off_the_list or slot_and or holds_its_slot or holds_the_slot or judged_from or turns_command_slots_off or audit" 2>&1 | tail -70
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_listed_read_is_slot_free[grep -n 'a > b; c' README.md]
    FAILED tests/test_machine.py::test_a_listed_read_is_slot_free[true] - Asserti...
    FAILED tests/test_machine.py::test_sed_by_line_number_and_ls_are_slot_free[sed -n 5p README.md]
    FAILED tests/test_machine.py::test_sed_by_line_number_and_ls_are_slot_free[sed -n 1,40p README.md src/a.py]
    FAILED tests/test_machine.py::test_sed_by_line_number_and_ls_are_slot_free[sed -n '10,$p' README.md]
    FAILED tests/test_machine.py::test_sed_by_line_number_and_ls_are_slot_free[sed -n '1,5p;9p;20,$p' README.md]
    FAILED tests/test_machine.py::test_sed_by_line_number_and_ls_are_slot_free[cat README.md | sed -n 1,5p]
    FAILED tests/test_machine.py::test_sed_by_line_number_and_ls_are_slot_free[ls]
    FAILED tests/test_machine.py::test_sed_by_line_number_and_ls_are_slot_free[ls -la src]
    FAILED tests/test_machine.py::test_sed_by_line_number_and_ls_are_slot_free[ls -R --color=never src README.md]
    FAILED tests/test_machine.py::test_sed_by_line_number_and_ls_are_slot_free[ls src; sed -n 1p README.md | wc -l]
    FAILED tests/test_machine.py::test_paths_are_judged_from_where_the_command_runs
    FAILED tests/test_machine.py::test_a_slot_free_read_comes_through_as_the_bare_command[cat README.md-0]
    FAILED tests/test_machine.py::test_a_slot_free_read_comes_through_as_the_bare_command[grep -q nothing README.md-1]
    FAILED tests/test_machine.py::test_a_slot_free_read_comes_through_as_the_bare_command[cat README.md gone.txt-1]
    FAILED tests/test_machine.py::test_a_slot_free_reads_environment - AssertionE...
    FAILED tests/test_machine.py::test_the_audit_counts_a_slot_free_read - Assert...
    FAILED tests/test_machine.py::test_an_unheld_command_turns_command_slots_off
    25 failed, 69 passed, 397 deselected in 39.19s
    [This command modified 2 files you've previously read: tests/test_machine.py, tests/test_train.py. Call Read before editing.]

### Call 14

Command:
    python3 - <<'PY'
    p='plugins/factory/scripts/factory.py'
    s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a)
        s=s.replace(a,b)
    r('''def _run_unheld(command: str) -> int:
        """A script the harness runs through the prefix that is no Bash call (a host's hook, an MCP
        server), run as it would run without the prefix, holding nothing: the session holds
        nothing either (R2)."""
    ''','''# `sed -n`'s script when all it does is print lines by number (560 R3): `5p`, `1,40p`, `10,$p`, or
    # several joined by `;`.
    SED_LINES_RE = re.compile(r"[0-9]+(?:,(?:[0-9]+|\\$))?p(?:;[0-9]+(?:,(?:[0-9]+|\\$))?p)*")


    def tool_command(script: str) -> str | None:
        """The agent's own command in a Bash tool's `script` (`BASH_TOOL_RE`), or None unless what
        follows its first `eval` is exactly one word, an optional `< /dev/null` and
        `&& pwd -P >| <file>`, the file one plain path the shell expands nothing in (560 R5). A
        `ValueError` for a quote left open. Pure."""
        at = re.search(r"(?:^|\\s)(eval\\s.*)", script, re.S)
        text = at.group(1).rstrip() if at else ""
        words = shlex.split(text)
        if words[2:4] == ["<", "/dev/null"]:
            del words[2:4]
        if len(words) != 7 or [words[0], *words[2:6]] != ["eval", "&&", "pwd", "-P", ">|"]:
            return None
        return words[1] if text.endswith(f" {shlex.quote(words[6])}") else None


    def slot_free(script: str, root: Path, cwd: Path) -> bool:
        """Whether a Bash tool's `script` is a slot-free read, which takes no slot of the pool (560):
        run from checkout `root` or a folder in it, each simple command in it on the acceptance
        checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
        (`SED_LINES_RE`), or `ls`, the two added for slots alone. Paths are judged from `cwd`, an
        absolute one that resolves inside it as the relative path it names. False for whatever can't
        be read for certain: another script around the command (`tool_command()`), a word starting
        `#` (a comment's apostrophe can hide a later command from the split), or an error. It bounds
        the machine's load and grants nothing: the permission rules have already decided the call."""
        try:
            here = cwd.resolve()
            if not here.is_relative_to(root.resolve()):
                return False
            command = tool_command(script)
            parts, why = landing._simple_commands(command or "")
            if why:
                return False
            for part in parts:
                words = shlex.split(part)
                if not words or any(word.startswith("#") for word in words):
                    return False
                for i, word in enumerate(words[1:], 1):
                    # One with a `..` is left absolute, for the list to refuse.
                    if word.startswith("/") and ".." not in word.split("/"):
                        path = Path(word).resolve()
                        if path.is_relative_to(here):
                            words[i] = f"./{path.relative_to(here).as_posix()}"
                if words[0] == "ls":
                    paths = words[1:]
                elif words[0] == "sed":
                    if len(words) < 3 or words[1] != "-n" or not SED_LINES_RE.fullmatch(words[2]):
                        return False
                    paths = words[3:]
                    if any(word.startswith("-") for word in paths):
                        return False
                elif landing.read_only_command(shlex.join(words), here):
                    return False
                else:
                    continue
                if any(landing._path_refusal(word, here) for word in paths):
                    return False
        except (OSError, ValueError, RuntimeError):
            return False
        return True


    def _run_unheld(command: str) -> int:
        """A script run as it would run without the prefix, holding nothing, as the session holds
        nothing either (R2): one the harness runs through the prefix that is no Bash call (a host's
        hook, an MCP server), or a Bash call that is a slot-free read (`slot_free()`, 560)."""
    ''')
    r('''    (`BASH_TOOL_RE`) is noted in the session's `log` and run holding an agent's weight of the
        machine's pool: in this''','''    (`BASH_TOOL_RE`) is noted in the session's `log`. A slot-free read (`slot_free()`, 560) then
        runs at once, outside the pool; any other runs holding an agent's weight of the
        machine's pool: in this''')
    r('''`COMMAND_BUSY_EXIT` (R7). Any other script runs unheld (`_run_unheld()`)."""
        try:
            if not BASH_TOOL_RE.search(command):
                return _run_unheld(command)
        except OSError as e:
            print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)
            return 127
        if log is not None:
            with suppress(OSError), log.open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"{_utc_now()}\\n")
    ''','''`COMMAND_BUSY_EXIT` (R7). A script that is no Bash call runs unheld and unnoted
        (`_run_unheld()`)."""
        bash = BASH_TOOL_RE.search(command) is not None
        if bash and log is not None:
            with suppress(OSError), log.open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"{_utc_now()}\\n")
        if not bash or slot_free(command, root, Path()):
            try:
                return _run_unheld(command)
            except OSError as e:
                print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)
                return 127
    ''')
    r('''        f"{missed} of the session's {ran} commands ran without taking their slot, so "
    ''','''        f"{missed} of the session's {ran} commands ran outside the command wrapper, so "
    ''')
    r('''    """Whether every shell call of a per-command session that ran was held (R11): the calls its
        stream shows ran (`ran_shell_calls()`) against the lines `command-run` wrote in its `log`.
        Fewer''','''    """Whether every shell call of a per-command session that ran went through its wrapper (R11):
        the calls its stream shows ran (`ran_shell_calls()`) against the lines `command-run` wrote in
        its `log`, one for each call, a slot-free read's included (560 R7). Fewer''')
    r('''# Written only by the audit (`command_audit()`, R11) when a session's command ran unheld: the
    ''','''# Written only by the audit (`command_audit()`, R11) when a session's command ran outside its
    # wrapper: the
    ''')
    r('''# Each session's held calls, one line each, in the git common dir: written by `command-run`, read
    # and removed by the audit once the session ends.
    ''','''# Each session's Bash calls, one line each, held or slot-free (560), in the git common dir: written
    # by `command-run`, read and removed by the audit once the session ends.
    ''')
    r('''the shell's directory written for the next call. Only such a script takes a slot. The
    ''','''the shell's directory written for the next call. Only such a script is noted in the log, and
    # takes a slot unless it is a slot-free read (`slot_free()`, 560). The
    ''')
    r('''the session's log of held calls, which the audit reads''','''the session's log of its Bash calls, which the audit reads''')
    r('''"run a factory session's shell command, a Bash call holding its slot in the machine's pool",''','''"run a factory session's shell command, a Bash call but a slot-free read holding its slot",''')
    r('''# session through `command-run`: a Bash call's script holds an agent's weight for as long as it
    # runs, and anything''','''# session through `command-run`: a Bash call's script holds an agent's weight for as long as it
    # runs, but for a slot-free read (`slot_free()`, 560), and anything''')
    r('''goes through `command-run`, and each Bash call takes an agent's
        weight for as long as it runs;''','''goes through `command-run`, and each Bash call but a slot-free
        read (560) takes an agent's weight for as long as it runs;''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    PY
    uv run --group dev ruff format . ; uv run --group dev ruff check .; git diff plugins/factory/scripts/factory.py | head -120
    uv run --group dev pytest -q tests/test_machine.py -k "slot_free or off_the_list or slot_and or holds_its_slot or holds_the_slot or judged_from or turns_command_slots_off or audit or sed or captured" 2>&1 | tail -40
Exit: 0
Output:
    +    the machine's load and grants nothing: the permission rules have already decided the call."""
    +    try:
    +        here = cwd.resolve()
    +        if not here.is_relative_to(root.resolve()):
    +            return False
    +        command = tool_command(script)
    +        parts, why = landing._simple_commands(command or "")
    +        if why:
    +            return False
    +        for part in parts:
    +            words = shlex.split(part)
    +            if not words or any(word.startswith("#") for word in words):
    +                return False
    +            for i, word in enumerate(words[1:], 1):
    +                # One with a `..` is left absolute, for the list to refuse.
    +                if word.startswith("/") and ".." not in word.split("/"):
    ........................................................................ [ 67%]
    ..................................                                       [100%]
    106 passed, 385 deselected in 4.95s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 15

Command:
    python3 - <<'PY'
    p='plugins/factory/scripts/factory.py'
    s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a)
        s=s.replace(a,b)
    r('''    read (560) takes an agent's weight for as long as it runs; its environment is `child_env()` with an agent's share, no
        `MACHINE_HELD`, and the Bash tool's timeouts raised by `COMMAND_WAIT` (`bash_timeouts()`); a
        call's own''','''    read (560) takes an agent's weight for as long as it runs; its environment is `child_env()`
        with an agent's share, no `MACHINE_HELD`, and the Bash tool's timeouts raised by
        `COMMAND_WAIT` (`bash_timeouts()`); a call's own''')
    r('''# runs, but for a slot-free read (`slot_free()`, 560), and anything else the harness runs that way (a host's hook, an MCP server) runs as it
    # would, holding nothing, as the session itself holds nothing. Where''','''# runs, but for a slot-free read (`slot_free()`, 560), and anything else the harness runs that way
    # (a host's hook, an MCP server) runs as it would, holding nothing, as the session itself holds
    # nothing. Where''')
    r('''# wrapper: the
    # `claude` version it ran under, so a newer one tries again; a person may delete it.''','''# wrapper: the `claude` version it ran under, so a newer one tries again; a person may delete it.''')
    r('''included (560 R7). Fewer lines writes `COMMAND_SLOTS_OFF`, naming the `claude` version and how many were
        missed, and returns the note saying so; never a problem. The log is removed either way; no
        stream (`done` None, or no event in it) is no audit."""''','''included (560 R7). Fewer
        lines writes `COMMAND_SLOTS_OFF`, naming the `claude` version and how many were missed, and
        returns the note saying so; never a problem. The log is removed either way; no stream (`done`
        None, or no event in it) is no audit."""''')
    r('''# The Bash tool's script as Claude Code hands it to the prefix: the agent's command `eval`'d, then
    # the shell's directory written for the next call. Only such a script is noted in the log, and
    # takes a slot unless it is a slot-free read (`slot_free()`, 560). The
    # ` < /dev/null` is left out for a command with a heredoc or a `<` of its own (374 R5).''','''# The Bash tool's script as Claude Code hands it to the prefix: the agent's command `eval`'d, then
    # the shell's directory written for the next call. Only such a script is noted in the log, and it
    # takes a slot unless it is a slot-free read (`slot_free()`, 560). The ` < /dev/null` is left out
    # for a command with a heredoc or a `<` of its own (374 R5).''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)

    p='plugins/factory/scripts/machine_pool.py'
    s=open(p,encoding='utf-8').read()
    r('''Every heavy step the factory starts (a gate, `check`, `precheck`, `accept`, an agent's session or
    each command it runs) holds''','''Every heavy step the factory starts (a gate, `check`, `precheck`, `accept`, an agent's session or
    each command it runs but a slot-free read, `slot_free()`) holds''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    p='scripts/run_records.py'
    s=open(p,encoding='utf-8').read()
    r('''    pool's `GATE_SHARE`, an agent 1,
        taken by each command its session runs (`command-run`, 363) or, under the fallback, by the
        whole session,''','''    pool's `GATE_SHARE`, an agent 1, taken by each command its session runs but a slot-free read
        (`command-run`, 363, 560) or, under the fallback, by the whole session,''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)

    p='plugins/factory/README.md'
    s=open(p,encoding='utf-8').read()
    r('''an agent's slot is taken by each Bash
      call its session runs, for as long as it runs, not by the session while it thinks (*Per-command
      slots*, below);''','''an agent's slot is taken by each Bash
      call its session runs, but for a slot-free read, for as long as it runs, not by the session while
      it thinks (*Per-command slots*, below);''')
    r('''  to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints
      nothing of its wait, its output and exit pass through unchanged, and it runs in the shell the
      Bash tool uses, so a `cd` still carries to the next call. Anything''','''  to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints
      nothing of its wait, its output and exit pass through unchanged, and it runs in the shell the
      Bash tool uses, so a `cd` still carries to the next call. A **slot-free read** is the exception: it
      runs at once, taking no slot and waiting on neither slots nor memory (`slot_free()`). It is a
      call whose every simple command is on the read-only list a landing keeps for acceptance checks
      (`grep`, `cat`, `head`, `tail`, `wc`, `test`, `git log`, `git show`, `git diff` and the rest of
      `read_only_command()`'s), or `sed -n` printing lines by number (`sed -n '10,40p' <file>`), or
      `ls`, run in the session's checkout and naming no path outside the folder it runs in. One command
      off the list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole
      call holds its slot. It changes no permission: the rules have already decided the call. Anything''')
    r('''or once a session's audit found a Bash call
      that ran without its slot. That audit''','''or once a session's audit found a Bash call
      that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit''')
    r('''Per command, each Bash call adds a `command` row and a UI review's screenshots a
      `shots` row''','''Per command, each Bash call but a slot-free read adds a `command` row and a UI review's screenshots a
      `shots` row''')
    r('''and for each Bash call `command-run`
    runs, which is also told the weight it holds in `SDLC_MACHINE_HELD`; a session's own''','''and for each Bash call `command-run`
    holds a slot for, which is also told the weight it holds in `SDLC_MACHINE_HELD` (a slot-free read
    keeps the session's `SDLC_CPUS` and is told of no weight); a session's own''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)

    p='plugins/factory/MACHINE.md'
    s=open(p,encoding='utf-8').read()
    r('''call returns. While the session is thinking''','''call returns. A **slot-free read** books nothing and never waits: a call that only reads files in
    the checkout, with `grep`, `cat`, `sed -n`, `ls`, `git diff` and the like, uses too little of the
    machine to be worth queueing for. While the session is thinking''')
    r('''run. The README's *Per-command slots* lists those cases.''','''run. The README's *Per-command slots* lists those cases, and says exactly what a slot-free read
    is.''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)

    p='docs/REFERENCE.md'
    s=open(p,encoding='utf-8').read()
    r('''agent's slot is taken by each Bash call its session runs, for as long as that call runs, never by
    the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. Bash''','''agent's slot is taken by each Bash call its session runs, for as long as that call runs, never by
    the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. A slot-free read, a
    call that only reads inside the checkout with the commands a landing may run unattended, `sed -n`
    by line number or `ls`, takes no slot and never waits. Bash''')
    r('''one a session's audit found a
    call running without its slot under), the''','''one a session's audit found a
    call running outside its wrapper under), the''')
    r('''and per command each Bash call an agent runs and a UI
    review's''','''and per command each Bash call an agent runs but a slot-free read and a UI
    review's''')
    r('''Per command, each Bash call adds a `command` row
    (`Sdlc-Use: command`) and''','''Per command, each Bash call but a slot-free read adds a `command` row
    (`Sdlc-Use: command`) and''')
    r('''from the `command` line, not the `agent` one. A step''','''from the `command` line, not the `agent` one. A `Close` commit made before slot-free reads were
    left out counts them in its `command` line, so its `runs` is higher for the same work: a drop
    since then isn't agents running fewer commands. A step''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)

    p='docs/FEATURES.md'
    s=open(p,encoding='utf-8').read()
    r('''and past its wait never runs; anything else runs unheld.''','''and past its wait never runs; a slot-free read (a call that only reads inside the checkout, by the acceptance checks' read-only list, `sed -n` by line number or `ls`) runs at once and takes no slot, and anything that is no Bash call runs unheld.''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    PY
    cat > .sdlc/work/560-read-only-commands-hold-no-slot/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs say what a slot-free read is

    R10: only rewriting one of the four pages could drop the term.

    ```sh
    grep -q slot-free plugins/factory/README.md && grep -q slot-free plugins/factory/MACHINE.md && grep -q slot-free docs/REFERENCE.md && grep -q slot-free docs/FEATURES.md
    ```
    EOF
    sh -c 'grep -q slot-free plugins/factory/README.md && grep -q slot-free plugins/factory/MACHINE.md && grep -q slot-free docs/REFERENCE.md && grep -q slot-free docs/FEATURES.md'; echo exit $?
    uv run --group dev ruff format --check . ; uv run --group dev ruff check .; git status --short; git diff docs plugins/factory/*.md | grep '^[+-]'
    grep -rn -i "every command an agent\|each .*command.* slot\|agent's command" plugins docs AGENTS.md README.md --include=*.md | cut -c1-200; wc -L plugins/factory/README.md
Exit: 0
Output:
    +  it thinks (*Per-command slots*, below); only where that can't be relied on does the session hold its slot whole. The weights are the plugin's; no key sets one. A gate on its fixed weight holds
    -  Bash tool uses, so a `cd` still carries to the next call. Anything else the harness runs that way
    +  Bash tool uses, so a `cd` still carries to the next call. A **slot-free read** is the exception: it
    +  runs at once, taking no slot and waiting on neither slots nor memory (`slot_free()`). It is a
    +  call whose every simple command is on the read-only list a landing keeps for acceptance checks
    +  (`grep`, `cat`, `head`, `tail`, `wc`, `test`, `git log`, `git show`, `git diff` and the rest of
    +  `read_only_command()`'s), or `sed -n` printing lines by number (`sed -n '10,40p' <file>`), or
    +  `ls`, run in the session's checkout and naming no path outside the folder it runs in. One command
    +  off the list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole
    +  call holds its slot. It changes no permission: the rules have already decided the call. Anything else the harness runs that way
    -  that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
    +  that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
    -  commands it ran. Per command, each Bash call adds a `command` row and a UI review's screenshots a
    +  commands it ran. Per command, each Bash call but a slot-free read adds a `command` row and a UI review's screenshots a
    -runs, which is also told the weight it holds in `SDLC_MACHINE_HELD`; a session's own
    +holds a slot for, which is also told the weight it holds in `SDLC_MACHINE_HELD` (a slot-free read
    +keeps the session's `SDLC_CPUS` and is told of no weight); a session's own
    (eval):136: no matches found: --include=*.md
         570 plugins/factory/README.md
    [This command modified 4 files you've previously read: docs/REFERENCE.md, plugins/factory/MACHINE.md, plugins/factory/scripts/factory.py, plugins/factory/README.md. Call Read before editing.]

### Call 16

Command:
    python3 - <<'PY'
    def edit(p, pairs):
        s=open(p,encoding='utf-8').read()
        for a,b in pairs:
            assert s.count(a)==1,(s.count(a),a)
            s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    edit('plugins/factory/scripts/factory.py',[('''    `COMMAND_WAIT` (`bash_timeouts()`); a call's own `timeout` is raised as much by a `PreToolUse` hook of its own, given in
        `--settings` (''','''    `COMMAND_WAIT` (`bash_timeouts()`); a call's own `timeout` is raised as much by a
        `PreToolUse` hook of its own, given in `--settings` (''')])
    edit('plugins/factory/scripts/machine_pool.py',[('''each command it runs but a slot-free read, `slot_free()`) holds a share of one pool, the base branch's `[machine] slots` (else the
    usable cores), each slot''','''each command it runs but a slot-free read, `slot_free()`) holds a share of one pool, the base
    branch's `[machine] slots` (else the usable cores), each slot''')])
    edit('scripts/run_records.py',[('''by the whole session, a UI reviewer's (whose hold covers its screenshots) 2; each between 1 and
        `slots`.''','''by the whole session, a UI
        reviewer's (whose hold covers its screenshots) 2; each between 1 and `slots`.''')])
    edit('docs/REFERENCE.md',[('''and per command each Bash call an agent runs but a slot-free read and a UI
    review's screenshots)''','''and per command each Bash call an agent runs but
    a slot-free read and a UI review's screenshots)'''),
    ('''Per command, each Bash call but a slot-free read adds a `command` row
    (`Sdlc-Use: command`)''','''Per command, each Bash call but a
    slot-free read adds a `command` row (`Sdlc-Use: command`)''')])
    edit('plugins/factory/MACHINE.md',[('''While the session is thinking (waiting on the model), it holds nothing. So a long
    agent session''','''While the session is thinking (waiting on the
    model), it holds nothing. So a long agent session''')])
    edit('plugins/factory/README.md',[('''already decided the call. Anything else the harness runs that way
    ''','''already decided the call. Anything
      else the harness runs that way
    '''),('''each Bash call but a slot-free read adds a `command` row and a UI review's screenshots a
    ''','''each Bash call but a slot-free read adds a `command` row
      and a UI review's screenshots a
    ''')])
    PY
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
    cat > /tmp/560_mut.py <<'PY'
    """Break one place at a time in a scratch copy of the scripts; report what goes red."""
    import pathlib, re, shutil, subprocess, sys
    root = pathlib.Path.cwd(); copy = pathlib.Path("/tmp/560-mut")
    shutil.rmtree(copy, ignore_errors=True)
    subprocess.run(["rsync","-a","--exclude",".git","--exclude",".venv",f"{root}/",f"{copy}/"],check=True)
    F="plugins/factory/scripts/factory.py"; L="plugins/factory/scripts/landing.py"
    M=[
    ("R1 never freed",F,"if not bash or slot_free(command, root, Path()):","if not bash:"),
    ("R2 list skipped",F,"elif landing.read_only_command(shlex.join(words), here):","elif False:"),
    ("R2 split refusal ignored",F,"        if why:\n            return False\n        for part in parts:","        for part in parts:"),
    ("R3 any sed script",F," or not SED_LINES_RE.fullmatch(words[2])",""),
    ("R3 match not fullmatch",F,"SED_LINES_RE.fullmatch","SED_LINES_RE.match"),
    ("R3 no -n",F,' or words[1] != "-n"',""),
    ("R3 option after script",F,'if any(word.startswith("-") for word in paths):',"if False:"),
    ("R3 ls dropped",F,'if words[0] == "ls":','if words[0] == "lsx":'),
    ("R3/4 paths unjudged",F,"if any(landing._path_refusal(word, here) for word in paths):","if False:"),
    ("R4 cwd unchecked",F,"if not here.is_relative_to(root.resolve()):","if False:"),
    ("R4 judged from root",F,"        here = cwd.resolve()\n","        here = root.resolve()\n"),
    ("R4 absolute not rewritten",F,"if path.is_relative_to(here):","if False:"),
    ("R4 .. rewritten",F,' and ".." not in word.split("/")',""),
    ("R5 script shape",F,'if len(words) != 7 or [words[0], *words[2:6]] != ["eval", "&&", "pwd", "-P", ">|"]:',"if len(words) < 7:"),
    ("R5 file unchecked",F,'return words[1] if text.endswith(f" {shlex.quote(words[6])}") else None',"return words[1]"),
    ("R5 comment",F,' or any(word.startswith("#") for word in words)',""),
    ("R5 error",F,"except (OSError, ValueError, RuntimeError):\n        return False\n    return True","except (OSError, ValueError, RuntimeError):\n        return True\n    return True"),
    ("R6 exit",F,"done = subprocess.run(_agent_shell(command), env={**child_env(), **session_marker()})\n    return","done = subprocess.run(_agent_shell(command), env={**child_env(), **session_marker()})\n    return 0 and"),
    ("R6 marker",F,"env={**child_env(), **session_marker()})","env={**child_env()})"),
    ("R6 cpus",F,"env={**child_env(), **session_marker()})","env={**child_env(1), **session_marker()})"),
    ("R6 held told",F,"env={**child_env(), **session_marker()})",'env={**child_env(), MACHINE_HELD: "1", **session_marker()})'),
    ("R7 not logged",F,"if bash and log is not None:","if bash and log is not None and not slot_free(command, root, Path()):"),
    ("R7 note",F,"ran outside the command wrapper, so","ran without taking their slot, so"),
    ("R9 ls listed",L,'"grep", "ugrep", "cat",','"grep", "ugrep", "ls", "cat",'),
    ("R9 sed listed",L,'"grep", "ugrep", "cat",','"grep", "ugrep", "sed", "cat",'),
    ]
    for name,f,a,b in M:
        p=copy/f; s=p.read_text()
        assert s.count(a)==1,(name,s.count(a))
        p.write_text(s.replace(a,b))
        try:
            r=subprocess.run([sys.executable,"-m","pytest","-q","-x" if False else "-q","-p","no:cacheprovider","tests/test_machine.py","tests/test_train.py","-k","slot_free or off_the_list or holds_its_slot or holds_the_slot or judged_from or turns_command_slots_off or audit_counts or test_read_only_command"],cwd=copy,capture_output=True,text=True)
        finally: p.write_text(s)
        red=[re.sub(r" - .*","",l.split("::")[1]) for l in r.stdout.splitlines() if l.startswith("FAILED")]
        errs=[l for l in r.stdout.splitlines() if l.startswith("ERROR")]
        print(name,"->",len(red),red[:3],errs[:2],flush=True)
        kinds={l[4:60] for l in r.stdout.splitlines() if l.startswith("E   ") and "Error" in l}
        print("     ",sorted(kinds)[:3],flush=True)
    PY
    uv run --group dev python /tmp/560_mut.py
Exit: 0
Output:
          ["    AssertionError: assert 'free' == 'held'"]
    R5 error -> 4 ["test_a_script_that_cant_be_read_for_certain_holds_its_slot[eval 'cat README.md < /dev/null && pwd -P >| /dev/null]", 'test_an_error_while_judging_holds_the_slot[OSError]', 'test_an_error_while_judging_holds_the_slot[ValueErr
          ["    AssertionError: assert 'free' == 'held'"]
    R6 exit -> 0 [] []
          []
    R6 marker -> 1 ['test_a_slot_free_reads_environment'] []
          ["        KeyError: 'SDLC_FACTORY_AGENT_SESSION'"]
    R6 cpus -> 1 ['test_a_slot_free_reads_environment'] []
          ['        AssertionError: SDLC_CPUS']
    R6 held told -> 1 ['test_a_slot_free_reads_environment'] []
          ["    AssertionError: assert ('77' == '77'"]
    R7 not logged -> 1 ['test_the_audit_counts_a_slot_free_read'] []
          []
    R7 note -> 1 ['test_an_unheld_command_turns_command_slots_off'] []
          ["    AssertionError: {'change': '008-reopen-drafts', 'tas"]
    R9 ls listed -> 1 ['test_read_only_command[ls src-`ls`]'] []
          ["    AssertionError: ('ls src', None)"]
    R9 sed listed -> 1 ['test_read_only_command[sed -n 1p README.md-sed]'] []
          ["    AssertionError: ('sed -n 1p README.md', None)"]
    [This command modified 4 files you've previously read: plugins/factory/scripts/factory.py, plugins/factory/MACHINE.md, plugins/factory/README.md, docs/REFERENCE.md. Call Read before editing.]

### Call 17

Command:
    python3 - <<'PY'
    def edit(p, pairs):
        s=open(p,encoding='utf-8').read()
        for a,b in pairs:
            assert s.count(a)==1,(s.count(a),a)
            s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    edit('plugins/factory/scripts/factory.py',[('''(`command_timeout_hook()`, 374 R7). Once it ends, its stream is audited
        (`command_audit()`, R11), the note left in `AGENT_HOLD["note"]`, and its wrappers and log are
        removed. Under the fallback, its
        environment is''','''(`command_timeout_hook()`, 374 R7).
        Once it ends, its stream is audited (`command_audit()`, R11), the note left in
        `AGENT_HOLD["note"]`, and its wrappers and log are removed. Under the fallback, its
        environment is''')])
    edit('plugins/factory/scripts/machine_pool.py',[('''each slot a lock on a file of its own in the git common dir, held on an open
    descriptor the OS frees however the step ends (`_machine()`, `machine_slots()`).''','''each slot a lock on a file of its own in the
    git common dir, held on an open descriptor the OS frees however the step ends (`_machine()`,
    `machine_slots()`).''')])
    edit('scripts/run_records.py',[('''each between 1 and `slots`. The plugin's alone: no host key sets one. The fixed weight: a step admitted by
        measured fit''','''each between 1 and `slots`. The
        plugin's alone: no host key sets one. The fixed weight: a step admitted by measured fit''')])
    edit('tests/test_machine.py',[("assert free[name] == bare[name], name","assert free.get(name) == bare[name], name")])
    s=open('/tmp/560_mut.py').read()
    i=s.index("M=["); j=s.index("\n]\n",i)
    s=s[:i]+'''M=[
    ("R6 exit",F,"env={**child_env(), **session_marker()})\\n    return","env={**child_env(), **session_marker()})\\n    return 0\\n    return"),
    ("R6 stderr",F,"env={**child_env(), **session_marker()})","env={**child_env(), **session_marker()}, stderr=subprocess.DEVNULL)"),
    ("R6 marker",F,"env={**child_env(), **session_marker()})","env={**child_env()})"),'''+s[j:]
    open('/tmp/560_mut.py','w').write(s)
    PY
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev python /tmp/560_mut.py
    sed -n 3236,3250p scripts/run_records.py; git diff plugins/factory/scripts/machine_pool.py scripts/run_records.py
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_machine.py tests/test_train.py tests/test_unrun.py tests/test_modules.py tests/test_factory_agent.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_windows.py 2>&1 | tail -15; rm -rf /tmp/560-mut /tmp/560_mut.py /tmp/560_tests.py; git status --short; grep -rn "ran without taking\|without its slot" plugins docs scripts tests
Exit: 0
Output:
    index 9045a01a..143431a0 100644
    --- a/scripts/run_records.py
    +++ b/scripts/run_records.py
    @@ -3236,11 +3236,10 @@ def read_ticket(text: str) -> dict | None:

     def step_weight(kind: str, slots: int) -> int:
         """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
    -    pool's `GATE_SHARE`, an agent 1,
    -    taken by each command its session runs (`command-run`, 363) or, under the fallback, by the
    -    whole session, a UI reviewer's (whose hold covers its screenshots) 2; each between 1 and
    -    `slots`. The plugin's alone: no host key sets one. The fixed weight: a step admitted by
    -    measured fit takes `fit_weight()`, never more than this, and falls back to this with no
    +    pool's `GATE_SHARE`, an agent 1, taken by each command its session runs but a slot-free read
    +    (`command-run`, 363, 560) or, under the fallback, by the whole session, a UI
    +    reviewer's (whose hold covers its screenshots) 2; each between 1 and `slots`. The
    +    plugin's alone: no host key sets one. The fixed weight: a step admitted by measured fit takes `fit_weight()`, never more than this, and falls back to this with no
         history or CPU reading (366). Pure."""
         if kind in ("gate", "accept"):
             weight = max(1, slots * GATE_SHARE[0] // GATE_SHARE[1])
    Command did not complete within its 900s timeout and was moved to the background (ID: b7qxr6skc). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-560-read-only-commands-hold-no-s

### Call 18

Command:
    O=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-560-read-only-commands-hold-no-slot/d9e0bd1c-e4ee-491c-9280-54a1d15db714/tasks/b7qxr6skc.output; for i in $(seq 200); do grep -qE "passed|failed" $O && break; sleep 3; done; tail -22 $O; ps aux | grep -c "[p]ytest"
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: the machine's slots stayed short for 303.8s, so the command didn't run

### Call 19

Command:
    grep -n "return 128 - done.returncode if done.returncode < 0 else done.returncode" -B3 plugins/factory/scripts/factory.py
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 20

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "comes_through or reads_environment" 2>&1 | grep -E "^E  |FAILED|passed|failed"
Exit: 0
Output:
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff)
    E       AssertionError: [(1, 'in src
    E         ', 'cat: gone.txt: No such file or directory
    E         ', False), (0, 'in src
    E         ', 'cat: gone.txt: No such file or directory
    E         ', False)]
    E       assert ((1, 'in src\n...ory\n', False) == (0, 'in src\n...ory\n', False)
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff)
    E           AssertionError: SDLC_FACTORY_AGENT_SESSION
    E           assert None == '1'
    E            +  where None = <built-in method get of dict object at 0x10a921040>('SDLC_FACTORY_AGENT_SESSION')
    E            +    where <built-in method get of dict object at 0x10a921040> = {'NVM_INC': '<home>/.nvm/versions/node/v20.0.0/include/node', 'ZELLIJ_SESSION_ID': 'b119ad46c84d', 'MANPATH'...Ghostty.app/Contents/Resources/ghostty/..
    FAILED tests/test_machine.py::test_a_slot_free_read_comes_through_as_the_bare_command[grep -q nothing README.md-1]
    FAILED tests/test_machine.py::test_a_slot_free_read_comes_through_as_the_bare_command[cat README.md gone.txt-1]
    FAILED tests/test_machine.py::test_a_slot_free_reads_environment - AssertionE...
    3 failed, 1 passed, 487 deselected in 1.36s

### Call 21

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_machine.py tests/test_unrun.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 29%]
    ........................................................................ [ 39%]
    ........................................................................ [ 49%]
    ........................................................................ [ 59%]
    ........................................................................ [ 69%]
    ........................................................................ [ 79%]
    ........................................................................ [ 89%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    721 passed in 132.75s (0:02:12)

### Call 22

Command:
    uv run --group dev pytest -q tests/test_train.py -k test_read_only_command
Exit: 0
Output:
    ........................................................................ [ 76%]
    ......................                                                   [100%]
    94 passed, 250 deselected in 1.55s

### Call 23

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests -k "docs or reference or readme or docstring or feature_map or nothing_local"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 26%]
    ........................................................................ [ 52%]
    ........................................................................ [ 78%]
    ...........................................................              [100%]
    275 passed in 58.19s

### Call 24

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 25

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    463 files already formatted

### Call 26

Command:
    grep -q slot-free plugins/factory/README.md && grep -q slot-free plugins/factory/MACHINE.md && grep -q slot-free docs/REFERENCE.md && grep -q slot-free docs/FEATURES.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    git diff --quiet HEAD -- plugins/factory/scripts/landing.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 28

Command:
    ! git grep -n -i "each Bash call adds\|without its slot\|without taking their slot\|log of held calls" -- docs plugins scripts tests README.md AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    git status --short; git log --oneline -1; ls /tmp/560* 2>&1; git diff HEAD --stat
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M scripts/run_records.py
     M tests/test_machine.py
     M tests/test_modules.py
     M tests/test_train.py
    ?? .sdlc/work/560-read-only-commands-hold-no-slot/
    ccb47a13 File 2026-12-24-27, 2026-12-24-28, 2026-12-24-29, 2026-12-24-30
    (eval):1: no matches found: /tmp/560*
     docs/FEATURES.md                        |   2 +-
     docs/REFERENCE.md                       |  18 +-
     plugins/factory/MACHINE.md              |   9 +-
     plugins/factory/README.md               |  22 ++-
     plugins/factory/scripts/factory.py      | 142 ++++++++++----
     plugins/factory/scripts/machine_pool.py |   7 +-
     scripts/run_records.py                  |  11 +-
     tests/test_machine.py                   | 317 +++++++++++++++++++++++++++++++-
     tests/test_modules.py                   |   5 +
     tests/test_train.py                     |   2 +
     10 files changed, 473 insertions(+), 62 deletions(-)

## Run 2

Session: d9e0bd1c-e4ee-491c-9280-54a1d15db714
Task: fix

### Call 1

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_machine.py -k "suite_shape or slot_free"
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: memory held outside the factory stayed short for 304.3s, so the command didn't run

### Call 2

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: memory held outside the factory stayed short for 302.2s, so the command didn't run

### Call 3

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_machine.py -k "suite_shape or slot_free"
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: memory held outside the factory stayed short for 302.1s, so the command didn't run

### Call 4

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: memory held outside the factory stayed short for 301.7s, so the command didn't run

### Call 5

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_machine.py -k "suite_shape or slot_free"
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: memory held outside the factory stayed short for 302.7s, so the command didn't run

### Call 6

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: memory held outside the factory stayed short for 303.3s, so the command didn't run

### Call 7

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_machine.py -k "suite_shape or slot_free"
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: memory held outside the factory stayed short for 300.7s, so the command didn't run

### Call 8

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    560-read-only-commands-hold-no-slot: memory held outside the factory stayed short for 304.7s, so the command didn't run

### Call 9

Command:
    grep -n "def test_a_slot_free_reads_environment" -A40 tests/test_machine.py
Exit: 0
Output:
    2377-
    2378-    subprocess.run(factory._agent_shell(_tool("cat README.md")), check=True)
    2379-    bare = env()
    2380-    assert _command_run(root, "cat README.md") == 0
    2381-    free = env()
    2382-    for name in (factory.AGENT_SESSION_ENV, "SDLC_CPUS"):
    2383-        assert free.get(name) == bare[name], name
    2384-    assert free["SDLC_CPUS"] == "77" and factory.MACHINE_HELD not in free
    2385-
    2386-
    2387-def test_the_audit_counts_a_slot_free_read(tmp_path, monkeypatch) -> None:
    2388-    """560 R7: a slot-free read is noted in the session's log as a held call is, so a session of
    2389-    both isn't taken for one whose wrapper stopped working."""
    2390-    root = _pool(tmp_path, monkeypatch)
    2391-    monkeypatch.chdir(root)
    2392-    log = tmp_path / "log.txt"
    2393-    for command in ("cat README.md", "ls", "true > /dev/null"):
    2394-        assert _command_run(root, command, log=log) == 0
    2395-    use = root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_USE
    2396-    assert len(use.read_text(encoding="utf-8").splitlines()) == 1, "one of the three held"

### Call 10

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_machine.py -k "suite_shape or slot_free"
Exit: 0
Output:
    .............................                                            [100%]
    29 passed, 468 deselected in 68.07s (0:01:08)

### Call 11

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    468 files already formatted

