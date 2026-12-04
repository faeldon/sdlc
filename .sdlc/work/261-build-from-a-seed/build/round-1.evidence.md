# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4fb9a9ec-4bbc-4c44-96fa-ec99e34e0f9a
Task: build

### Call 1

Command:
    ls .sdlc/work/261-build-from-a-seed && cat .sdlc/work/261-build-from-a-seed/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Run by the factory, with no person present:

    - `./check.sh` ends green: ruff, the formatter, pytest across the cores, and `claude plugin validate --strict`.
    - `uv run --group dev pytest tests/test_factory_seed.py -q` passes every test named in R1–R16.
    - `uv run --group dev pytest tests/test_skills.py tests/test_feature_map.py tests/test_factory_agent.py -q` passes, with nothing skipped that passed before.

    The person's:

    - In a session started with `claude --plugin-dir .claude/worktrees/261-build-from-a-seed` in a scratch host with the factory enabled, run `/sdlc-factory:build <a seed id>` for a Tier 1 seed and then for a Tier 2 seed. Healthy looks like thi
      - Before the dialog, there is no new branch, worktree or issue, and `git status` is clean.
      - The dialog shows the intent, with `serves:` and `origin:`, then the spec's Requirements (Tier 2), then the run.
      - The yes opens the change, writes `intent.md` and `spec.md` as shown, with only the number filled, and the spec-writer appears.
      - A dismissed dialog leaves the seed in `/sdlc:status` and `.sdlc/reports/seeds/` empty.

      This is a paid run.
    - `sdlc.py run-cases` for any skill case this adds, which is paid.
    ?? .sdlc/work/261-build-from-a-seed/
    b34d2ff File 2026-12-04-34
    e56491c Update 2026-12-04-4, 2026-12-04-5, 2026-12-04-20, 2026-12-04-21, 2026-12-04-22
    05f6478 File 2026-12-04-33

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py plugins/factory/skills/build/*.md plugins/factory/README.md tests/test_factory_*.py && ls plugins/factory/scripts plugins/factory/prompts* 2>/dev/null; ls plugins/factory
Exit: 0
Output:
    land-fix.md
    land-review.md
    mend.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md

    plugins/factory/scripts:
    autopilot.py
    factory.py
    landing.py
    run_state.py
    agents
    NOTICE
    prompts
    README.md
    scripts
    skills

### Call 3

Command:
    grep -n "^def \|^@command\|^[A-Z_]* = " plugins/factory/scripts/factory.py | head -400
Exit: 0
Output:
    4570:def _pause(seconds: float) -> None:
    4575:def _stamp_time(stamp: str) -> datetime:
    4579:def _stamp_of(when: datetime) -> str:
    4583:def busy_of(code: int | None, output: str, cfg: dict, root: Path | None = None) -> dict | None:
    4606:def _until(text: str | None, now: datetime) -> datetime | None:
    4618:def park_fields(
    4647:def park_text(fields: dict, notes: list[str]) -> str:
    4659:def read_park(text: str) -> dict | None:
    4682:def capped_park(park: dict, cfg: dict) -> dict:
    4691:def park_now(root: Path, folder: Path, cfg: dict, now: datetime) -> dict | None:
    4708:def cmd_check(root: Path, ident: str) -> int:
    4753:@command(
    4758:def cli_check(root: Path, args) -> int:
    4762:def busy_line(busy: dict) -> str:
    4767:def _gate_busy(root: Path, folder: Path, n: int, busy: dict, cfg: dict, land: bool) -> int:
    4796:def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    4910:@command(
    4917:def cli_gate(root: Path, args) -> int:
    4922:PARK_POLL = 5
    4925:def cmd_park(root: Path, ident: str, wait: bool = False, clear: bool = False) -> int:

### Call 4

Command:
    grep -n "^def \|^@command\|^[A-Z_]* = " plugins/factory/scripts/factory.py | sed -n '400,800p'
Exit: 0
Output:
    7994:@command(
    8000:def cli_slice(root: Path, args) -> int:
    8013:def _load_landing():
    8029:def _load_run_state():
    8045:def _load_autopilot():
    8061:@command(
    8079:def cli_autopilot(root: Path, args) -> int:
    8085:@command(
    8090:def cli_land_check(root: Path, args) -> int:
    8094:@command(
    8101:def cli_land(root: Path, args) -> int:
    8109:@command(
    8119:def cli_resolve(root: Path, args) -> int:
    8123:@command(
    8134:def cli_train(root: Path, args) -> int:
    8140:@command(
    8146:def cli_land_verdicts(root: Path, args) -> int:
    8150:@command(
    8160:def cli_land_fix(root: Path, args) -> int:
    8164:def main() -> int:

### Call 5

Command:
    sed -n 1,145p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # `@command`, and `main` builds the parsers from it (`_parser()`) and runs the adapter it names, so
    # adding or changing a command never edits `main`. `HELP_ORDER` pins the order `--help` lists them
    # in; a command it doesn't name follows, in the order it registered. A copy of these is in each of
    # `sdlc.py` and `factory.py`, which never imports the other, pinned by a test.
    class UsageError(Exception):
        """A command line the parser took but an adapter refuses: `main` prints it as the parser's own
        usage error, and exits 2."""


    class Command:
        """One registered command: the adapter `main` runs, its help line, and its arguments."""

        def __init__(self, run, about: str, specs: tuple) -> None:
            self.run, self.about, self.specs = run, about, specs


    COMMANDS: dict[str, Command] = {}


    def arg(*names: str, **kwargs) -> tuple:

### Call 6

Command:
    sed -n 145,200p plugins/factory/scripts/factory.py && sed -n 540,700p plugins/factory/scripts/factory.py
Exit: 0
Output:
                f"park is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
                "[park] applies once it lands"
            )
        if "ui" in data and _ui_table(data.get("ui"))[0] != cfg["ui"]:
            warnings.append(
                f"ui is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's [ui] "
                "applies once it lands"
            )
        return cfg, warnings


    def _base_factory(root: Path) -> dict:
        """The base branch's `factory.toml`, never this checkout's: what a change may do unasked is
        set where the change can't edit it. Empty when there is none, or it won't parse."""
        base = _base(root)
        if not base:
            return {}
        try:
            return tomllib.loads(_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") or "")
        except tomllib.TOMLDecodeError:

### Call 7

Command:
    sed -n 920,1000p plugins/factory/scripts/factory.py && sed -n 1200,1445p plugins/factory/scripts/factory.py
Exit: 0
Output:
            try:
                record_closes(root, folder)
            except OSError as e:
                out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}")
        return emit(out, 1 if out["refusals"] else 0)


    @command(
        "start",
        "whether a factory step may start on the change",
        arg("id"),
        arg("--for", dest="purpose", choices=sorted(STARTS), required=True),
    )
    def cli_start(root: Path, args) -> int:
        return cmd_start(root, args.id, args.purpose)


    def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
        """A reply's answer line, `(index, match)`, or None: its first line when that matches;
        otherwise the first line that does, when every line that matches names the same answer, the

### Call 8

Command:
    cat plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check it
    argument-hint: "[NNN — the change to add]"
    allowed-tools:
      - Read
      - Write
      - Edit
      - AskUserQuestion
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py carry *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py snapshot *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec *)'
    ...
    </persisted-output>

### Call 9

Command:
    sed -n 5420,5530p plugins/factory/scripts/factory.py && sed -n 5777,5970p plugins/factory/scripts/factory.py
Exit: 0
Output:
        every builder report goes to `build/round-<R+1>.md`, `<R>` the highest review round so far,
        unless it answers a decision before its round's review.
        Every prompt the builder is sent ends with `check_line()`; the landing's add their own."""
        refusal = prompt_refusal(task)
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        builder = TASK_ROLE.get(task) == "builder" or (task == "mend" and role == "builder")
        if isinstance(planned, str) or task in LAND_TASKS or not builder:
            return planned
        prompt, target, append = planned
        return f"{prompt}\n\n{check_line(folder)}", target, append


    def _task_prompt(
        root: Path,
        folder: Path,
        state: dict,
        task: str,
        role: str,

### Call 10

Command:
    sed -n 5970,6020p plugins/factory/scripts/factory.py && sed -n 6375,6710p plugins/factory/scripts/factory.py && sed -n 5385,5420p plugins/factory/scripts/factory.py
Exit: 0
Output:
            "fix": {"main": "round rel"},
            "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",
                       "raise-again": "", "handed": "handed", "earlier": "before nits"},
            "arbitrate": {"main": "round", "counts": "untouched repeats settled"},
            "rework": {"main": "round rel verified", "handed": ""},
            "approve": {"main": "", "upgraded": "round decision", "stuck": "round before stuck",
                        "untestable": "untestable", "next-step": "reconsider", "exhausted": "",
                        "undone": "", "irreversible": "base touched", "autopilot": "policy"},
            "decided": {"main": "decided answer", "reviews": "round rel"},
            "mend": {"evidence": "problems", "verdict": "", "decision": "", "confirm": "problems",
                     "reason": "", "arbitrate": "problems"},
            "resolve": {"main": "files", "gone": "gone inbox"},
            "train-resolve": {"main": "count base change files",
                              "change": "name this title pre rel spec", "this": "",
                              "deleted": "path side commit base kept stage moved"},
            "land-fix": {"main": "ask"},
            "land-review": {"main": "round what diff", "rebased": "base why", "resolved": "round",
                            "clean": "", "asked": "round ask"},
            "land-arbitrate": {"main": "round diff"},
            "land-checks": {"main": "approved current changed removed"},

### Call 11

Command:
    cat plugins/factory/prompts/spec.md plugins/factory/prompts/common.md | head -80 && sed -n 6834,6890p plugins/factory/scripts/factory.py && sed -n 3925,3965p plugins/factory/scripts/factory.py && sed -n 5030,5080p plugins/factory/scripts/factory.py && sed -n 7060,7085p plugins/factory/scripts/factory.py && sed -n 7545,7565p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _reports(root: Path) -> Path:
        """`.sdlc/reports/`, made with the `.gitignore` that keeps everything in it out of git."""
        reports = root / REPORTS
        reports.mkdir(parents=True, exist_ok=True)
        ignore = reports / ".gitignore"
        if not ignore.is_file():
            ignore.write_text("*\n", encoding="utf-8", newline="\n")
        return reports


    # ---------------------------------------------------------------- the page a change shows
    #
    # The UI reviewers judge screenshots, never a browser of their own: `shots` starts the dev server
    # the base branch's `[ui]` names, takes each page at each width with its `shoot` command, and stops
    # the server it started, so no agent starts, drives or kills a process. The images go under
    # `.sdlc/reports/shots/`, which ignores itself, so none reaches a commit.

    SHOT_TIMEOUT = 120
    STOP_GRACE = 5

### Call 12

Command:
    grep -n "def \|NNN_HEADING_RE\|^[A-Z_]* = " plugins/factory/scripts/autopilot.py | head -120
Exit: 0
Output:
    1197:        body = NNN_HEADING_RE.sub(f"# {number}", body, count=1)
    1201:def open_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:
    1224:def near(mine: dict) -> bool:
    1233:def landing_due(state: dict, batch: int) -> list[str]:
    1250:def land_batch(main: Path, state: dict, names: list[str]) -> dict:
    1307:def pushed(main: Path, name: str) -> bool:
    1331:def deps_met(main: Path, state: dict, mine: dict) -> tuple[bool, str | None]:
    1348:def hold(main: Path, state: dict, name: str, why: str) -> None:
    1354:def note(main: Path, state: dict, name: str, line: str) -> None:
    1372:def record_calls(main: Path, state: dict, calls: list[dict]) -> None:
    1399:def apply_change(main: Path, state: dict, name: str, got: dict) -> None:
    1439:def apply_wave(main: Path, state: dict, got: dict) -> None:
    1466:def apply_landing(main: Path, state: dict, got: dict) -> None:
    1480:def starts(main: Path, state: dict, running: dict, items: list[dict]) -> list[tuple[str, object]]:
    1513:def state_copy(state: dict) -> dict:
    1517:def cancelled(main: Path) -> bool:
    1522:def run_loop(main: Path) -> int:
    1579:def end_reason(state: dict) -> str:
    1589:def end_run(main: Path, state: dict) -> int:
    1606:def register_moved(main: Path, state: dict) -> dict | None:

### Call 13

Command:
    sed -n 320,360p plugins/factory/scripts/autopilot.py && sed -n 1026,1200p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                  "opened_by": "autopilot"}  # fmt: skip
        if closes:
            values["closes"] = f"[{', '.join(str(n) for n in closes)}]"
        if serves is not None:
            values["serves"] = serves
        if origin is not None:
            values["origin"] = origin
        for key, value in values.items():
            line = f"{key}: {value}".rstrip() + "\n"
            at = next((i for i, ln in enumerate(head) if ln.startswith(f"{key}:")), None)
            if at is None:
                head.append(line)
            else:
                head[at] = line
        body_lines = draft.splitlines(keepends=True)
        end = next((i for i, ln in enumerate(body_lines) if i and ln.strip() == "---"), None)
        body = "".join(body_lines[end + 1 :] if end is not None else body_lines)
        if number:
            body = NNN_HEADING_RE.sub(f"# {number}", body, count=1)
        return "".join(["---\n", *head, "---\n", "\n" if not body.startswith("\n") else "", body])

### Call 14

Command:
    sed -n 370,390p plugins/factory/scripts/autopilot.py && grep -n '"new"\|def cmd_new\|def render_template\|"--title"\|def cmd_sync\|"sync"' scripts/sdlc.py | head -20
Exit: 0
Output:
            )
        direction = data.get("direction") if isinstance(data.get("direction"), dict) else {}
        outcomes = data.get("outcomes")
        return (list((data.get("next_up") or {}).get("items") or []),
                {**{k: list(direction.get(k) or []) for k in empty},
                 "outcomes": list(outcomes) if isinstance(outcomes, list) else None}, None)  # fmt: skip


    def _item_title(item: dict) -> str:
        return item.get("name") or GOAL_CITES_RE.sub("", item.get("title") or "")
    134:    "status", "new", "vet", "ship", "next", "undone", "bugs", "inbox-commit", "intake",
    137:    "close", "sync", "lookup", "config", "readiness", "drift", "record", "reset", "update",
    2258:def cmd_new(
    2360:    "new",
    2370:    arg("--title", help="H1 for the artifacts (default: the slug, de-hyphenated)"),
    2382:def render_template(
    2561:def cmd_sync(root: Path, ident: str | None) -> int:
    2595:    "sync",
    5765:    "ship", "drop", "base", "resolve", "sync", "preflight", "findings", "run-cases", "gate",
    9949:                            "class": "new",

### Call 15

Command:
    sed -n 2258,2420p scripts/sdlc.py && sed -n 2561,2600p scripts/sdlc.py
Exit: 0
Output:
            # Each issue the change takes on hears so now, not at the next marking, and one that left
            # its line, with nothing else recording it, goes back to triage; never fatal.
            closes = set(load_change(path, home).get("closes") or [])
            found, _ = _intake_tracker(home, cfg)
            if found is not None:
                marked = mark_issues(home, found, closes) if closes else {"done": [], "failed": []}
                sent = withdraw_issues(home, found, path.name, closes)
                report.setdefault("done", []).extend(marked["done"] + sent["done"])
                report.setdefault("skipped", []).extend(marked["failed"] + sent["failed"])
        print(json.dumps({"change": path.name, **report}, indent=2, ensure_ascii=False))
        return 1 if report.get("error") else 0


    @command(
        "sync",
        "rewrite the change's tracker issue from its artifacts as they are now",
        arg("id", nargs="?", help="the change, e.g. 023 (default: this checkout's)"),
    )
    def cli_sync(root: Path, home: Path, args) -> int:
        return cmd_sync(root, args.id)

### Call 16

Command:
    wc -l skills/intent/SKILL.md && grep -n "^## \|serves\|origin\|closes:\|fixes:\|worktree_setup\|work.ignored\|ignored" skills/intent/SKILL.md | head -80
Exit: 0
Output:
    189:`serves: [O1]` alone. Show the proposed `origin:` line the same way,
    190:`origin: host  # proposed from 2026-11-20-3`, `# proposed from your account` or `# inferred`;
    191:the line written is `origin: host` alone.
    193:change takes several seeds, `idea: [2026-10-24-4, 2026-11-12-2]`. When the seed or bug the change takes on has an `Issue:` line, show a `closes:` line with every
    194:number on it, bare: `Issue: #12, #15` becomes `closes: [12, 15]`. Those are the issues people
    201:## Step 4 — WAIT for explicit approval
    215:> `Create this as <tier> change NNN-<slug> (NNN if still free when created), serving <O1 (Unaided setup)>, <origin clause>, in a new worktree and branch NNN-<slug> off <git.base>? (yes / change the tier / edit a section)`
    219:below, and is left out without a product doc. The origin clause follows it, `found in a host` for
    220:`origin: host` or `found here` for `self`, so the yes covers the origin too; it keeps its place in
    245:For a batch, ask instead, every change in `order` named with its tier and what it serves:
    247:> `Create these <n> changes in this order, each in a new worktree and branch off <git.base>, <slug> (Tier <t>, serving <O1 (name)>, <origin clause>), …? (yes / leave one out / edit one / no)`
    265:## Step 5 — Create it
    282:`commands.worktree_setup`, run it from the **main checkout** next, in a subshell, `(<command>)`,
    284:worktree lacks every gitignored thing the repo's tools need, and that command is the repo's own
    298:the approved issue fields' lines, the `serves:` line, the `origin:` line and any `reworks:` line
    308:If the change fixes a `[bug]` entry, the one its argument named or any the human says it fixes:
    309:add `fixes: [<id>, <id>]` under `depends_on:`, each bug's id, and draft the Problem from the
    314:If a seed or bug it takes has an `Issue:` line, add the `closes:` line Step 3 showed under
    330:## Step 6 — Report and stop
    359:## Out of scope

### Call 17

Command:
    sed -n 37,330p skills/intent/SKILL.md
Exit: 0
Output:
    bug an open change fixes, `sdlc.py ship` deletes it with the fix, and `/sdlc:close` records it on
    the `Close` commit as an `Sdlc-Fixes:` trailer, which is how `/sdlc:retro` counts it fixed.

    If a seed or bug it takes has an `Issue:` line, add the `closes:` line Step 3 showed under
    `depends_on:`, every number of each, so the issues they were filed from close with the change. `/sdlc:ship`
    asks about each one before it does, and the `sync` below makes each a sub-issue of the change's
    issue and comments on it that the change took it on, so its filer follows the change from now.

    Then mirror the written intent to the change's issue, which until now says only that it was
    opened. With no tracker, or a change that gets its issue at close, it says there is nothing to
    sync, which is fine:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py sync <NNN>
    ```

    If it fails, say so in Step 6 with what it printed: the change is created either way, and
    `sdlc.py sync <NNN>` can be rerun.

    ## Step 6 — Report and stop

### Call 18

Command:
    ls tests | head -80 && sed -n 1,120p tests/test_factory_agent.py
Exit: 0
Output:
        cfg, warnings = factory.load_config(tree)
        assert not any("unknown role" in w for w in warnings), warnings
        assert factory.model_for("resolver", cfg, 1, "light") == "opus"
        _, out = _run(capsys, factory.cmd_start, tree, "008", "build")
        assert {out["models_at"][d]["resolver"] for d in ("light", "full")} == {"opus"}


    def test_the_agents_mode_is_the_base_branchs(tmp_path) -> None:
        root = _change(tmp_path)
        _git(root, "checkout", "-q", "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text('mode = "acceptEdits"\n', encoding="utf-8")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "mode")
        _git(root, "checkout", "-q", NAME)
        (root / ".sdlc" / "factory.toml").write_text('mode = "bypassPermissions"\n', encoding="utf-8")
        cfg, warnings = factory.load_config(root)
        assert cfg["mode"] == "acceptEdits", "a change can't widen what its own agents may do"
        assert any("read from the base branch" in w for w in warnings)
        (root / ".sdlc" / "factory.toml").write_text('mode = "acceptEdits"\n', encoding="utf-8")

### Call 19

Command:
    cat tests/factory_helpers.py | head -200 && grep -n "spec-writer\|_claude\b\|monkeypatch.setattr(factory, \"_claude\"" tests/test_factory_agent.py | head -30
Exit: 0
Output:
        _git(root, "add", ".sdlc/factory.toml")
    70:     ("arbiter", 1, "light", "sonnet"), ("spec-writer", 2, "full", "opus")],
    248:    """What `subprocess.run` returns, for `_claude()` read without a process."""
    279:    code, replies, problem, *_ = factory._claude(["claude"], tmp_path)
    284:    assert factory._claude(["claude"], tmp_path)[1] == ["one", "one\ntwo"]
    294:    code, replies, problem, figures, _ = factory._claude(["claude"], tmp_path)
    323:        code, replies, problem, got, _ = factory._claude(["claude"], tmp_path)
    395:    assert factory.holds("spec-writer", "---\nid: 008\n---\n# 008")
    396:    assert not factory.holds("spec-writer", "Here is my thinking.")
    658:    session is a stand-in for `_claude()`, never the `claude` fixture, whose shebang script
    669:        "_claude",
    700:    monkeypatch.setattr(factory, "_claude", session)
    726:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    748:# A spec-writer's reply as it comes: a sentence before the draft, the draft's frontmatter, a body
    820:    assert claude()[-1]["argv"][3] == "sdlc-factory:spec-writer"
    879:    """A change whose spec.md is the scaffold and whose spec-writer left a fenced draft."""
    939:    `decisions.md`, read by `agent`, and the spec-writer that drafted is resumed with them; a
    944:    assert code == 1 and "R1" in out["refusals"][0], "no spec-writer yet, and no R1 line"
    946:    session = (folder / "runs" / "spec-writer.sessions").read_text().split()
    981:        ("spec", "spec-writer", None, 1, "spec"), ("spec", "spec-writer", 3, 1, "spec"),

### Call 20

Command:
    sed -n 640,980p tests/test_factory_agent.py && sed -n 200,260p tests/factory_helpers.py
Exit: 0
Output:
    # ---------------------------------------------------------------- an escalated change sent back


    RECONSIDERED = (
        "DECISION: ESCALATE\n\nThe export kept failing review.\n\n"
        "## Reconsider the approach\n\nSplit the writer from the format.\nThen build the CSV first.\n\n"
        "## Notes\n\nNothing else.\n"
    )


    def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
        """A run whose rounds ran out with a change kept every round, escalated by the approver."""
        for n in range(1, rounds + 1):
            _round(root, n, code="CHANGES")
            _verified(root, n, kept=[f"code: code fix {n}"])
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text(decision, encoding="utf-8")
        return folder

### Call 21

Command:
    grep -n "def \|fake_gh\|FAKE_GH" tests/test_archive.py | head -40 && grep -n "^def _\|open_seed\|_sdlc\b\|monkeypatch.setattr(factory, \"_sdlc\"" tests/test_autopilot.py | head -60
Exit: 0
Output:
    967:def _named(argv: list[str]) -> bool:
    1004:def _landing_state(near_for: float | None, ready: int = 1, wait: int = 30) -> dict:
    1055:def _one_change(tmp_path, capsys, monkeypatch, readings, toml: str = ENABLED, draft=None) -> tuple:
    1064:def _only(root: Path) -> tuple[str, dict, Path]:
    1084:def _writes_ledger(text: str):
    1572:    """R10 through the real `sdlc.py` (no stand-in for `_sdlc`): `status --json` gives `next_up`'s
    1734:def _whole_host(tmp_path: Path) -> tuple[Path, Path]:
    1757:def _autopilot(root: Path, *args: str) -> subprocess.CompletedProcess:
    1864:    code, data, said = factory._sdlc(["status", "--json"], root)
    1870:    code, data, said = factory._sdlc(["status", "--json"], root)
    1904:    code, data, said = factory._sdlc(["status", "--json"], root)
    1910:    code, data, said = factory._sdlc(["status", "--json"], root)
    2040:    monkeypatch.setattr(factory, "_sdlc", run)
    2065:def _goal_state(goal: dict | None, level: int = 2) -> dict:
    2083:def _reply(tmp_path: Path, text: str) -> dict:
    2225:def _register(root: Path, *ids: str) -> None:
    2340:def _own_root(root: Path, monkeypatch) -> Path:
    2350:def _a_change_editing(tmp_path, monkeypatch, *edits: str) -> list[str]:
    2379:def _own_repo(tmp_path: Path, monkeypatch, toml: str = ENABLED) -> tuple[Path, Path]:
    2467:    tmp_path, capsys, fake_sdlc, no_env, monkeypatch

### Call 22

Command:
    sed -n 1560,1620p tests/test_autopilot.py && sed -n 1730,1790p tests/test_autopilot.py && grep -n "def gh\|def claude\|FAKE_GH\|fixture" tests/conftest.py | head -30
Exit: 0
Output:
    86:    who = os.environ.get("FAKE_GH_USER", "me")
    109:flag = os.environ.get("FAKE_GH_FAIL_FLAG", "")
    117:    # only the tip's own. FAKE_GH_SLEEP hangs first, as a slow network does.
    119:    time.sleep(float(os.environ.get("FAKE_GH_SLEEP") or 0))
    125:    done(1 if os.environ.get("FAKE_GH_NOAUTH") else 0, out="token")
    127:    done(out=os.environ.get("FAKE_GH_USER", "me"))
    139:        name = os.environ.get("FAKE_GH_DEFAULT", "main")
    227:@pytest.fixture
    228:def gh(tmp_path: Path, monkeypatch):
    232:    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8")
    236:    monkeypatch.setenv("FAKE_GH_STATE", str(state))
    237:    monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
    238:    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
    239:    monkeypatch.delenv("FAKE_GH_START", raising=False)
    240:    monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
    241:    monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
    242:    monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
    247:# (tests/test_factory_*.py) run an agent's session without a model: the `claude` fixture.
    292:@pytest.fixture
    293:def claude(tmp_path: Path, monkeypatch):

### Call 23

Command:
    sed -n 1,50p tests/conftest.py && sed -n 225,320p tests/conftest.py && sed -n 40,80p tests/test_archive.py && grep -n "needs_uv =" -A4 tests/test_autopilot.py && grep -n "^ONE_SEED\|^ENABLED\|^S1\|^def _draft" -A8 tests/test_autopilot.py | head -60
Exit: 1
Output:
            _config(root, ('[archive]\ntarget = "github"\n' if github else "") + named)
        _git(root, "init", "-q", "-b", trunk)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        if github:
            _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
        return root


    def _config(root: Path, text: str) -> None:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")


    def _state_dir(root: Path) -> Path:
        return root / ".sdlc"


    def _open(root: Path, slug: str = "thing") -> Path:
        """A change opened in its own worktree; its folder there."""

### Call 24

Command:
    grep -n "needs_uv\b" tests/*.py | head -3; grep -n "^ONE_SEED\|^ENABLED\|^S1 \|^S1=\|^S1:" tests/test_autopilot.py; grep -n "^ONE_SEED" -A6 tests/test_autopilot.py; grep -n "def gh_calls\|\"calls\"" tests/conftest.py | head
Exit: 0
Output:
    tests/factory_helpers.py:268:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/test_autopilot.py:28:    needs_uv,
    tests/test_autopilot.py:1570:@needs_uv
    386:ENABLED = "[autopilot]\nenabled = true\ndebt = 12\n"
    1717:ONE_SEED = (
    1717:ONE_SEED = (
    1718-    "# Inbox\n\n> The register.\n\n"
    1719-    f"## [{SEED}] [bug] The drafts list crashes\n\nSeverity: high\n\nIt crashes.\n"
    1720-)
    1721-PLAN = f"## Drafts crash\n\n- WAVE: {SEED} — tier 1 — it shares no file with the rest\n"
    1722-# The option the builder recommends, which autopilot answers on its own.
    1723-RECOMMENDED = "keep it"
    56:st = json.load(open(path)) if os.path.exists(path) else {"issues": [], "calls": []}
    58:st["calls"].append(args)
    243:    return lambda: json.loads(state.read_text()) if state.exists() else {"issues": [], "calls": []}

### Call 25

Command:
    uv run --quiet --script scripts/sdlc.py config | python3 -c "
    import json,sys; d=json.load(sys.stdin); print(list(d)); print(d.get('archive')); print(d.get('work')); print(d.get('commands')); print(json.dumps(d.get('templates'))[:400]); p=(d.get('docs') or {}).get('product'); print(json.dumps(p)[:600]); print(d.get('git'))"
Exit: 0
Output:
    ['config_file', 'work', 'commands', 'docs', 'archive', 'release', 'retro', 'metrics', 'review', 'git', 'factory', 'templates', 'warnings']
    {'target': 'github', 'command': None, 'unavailable': None, 'ids_from': 'github'}
    {'dir': '<path-to-clone>/.claude/worktrees/261-build-from-a-seed/.sdlc/work', 'rel': '.sdlc/work', 'ignored': False, 'register': '<path-to-clone>/.claude/worktrees/261-build-from-a-seed/.sdlc/
    {'check': './check.sh', 'build': None, 'build_when': None, 'scan': None, 'worktree_setup': None, 'close_list': None, 'close_cleanup': None, 'close_cleanup_runs': False}
    {"intent.md": {"path": "<path-to-clone>/.claude/worktrees/261-build-from-a-seed/templates/intent.md", "source": "plugin"}, "spec.md": {"path": "<path-to-clone>/.claude/worktrees/261-build-from
    {"path": ".sdlc/PRODUCT.md", "exists": true, "source": "host", "outcomes": [{"id": "O1", "name": "First closed change", "title": "A repo that has never seen the plugin gets from `/sdlc:setup` to its"}, {"id": "O2", "name": "Nothing lost", "
    {'base': 'main', 'attribution': False, 'push': ['close', 'release'], 'nudge_after_changes': 1, 'base_source': 'detected'}

### Call 26

Command:
    cd <path-to-clone> && time uv run --quiet --script .claude/worktrees/261-build-from-a-seed/scripts/sdlc.py status --json | python3 -c "
    import json,sys; d=json.load(sys.stdin); print(list(d)); n=d['next_up']; print(list(n)); print(json.dumps(n['items'][:3],indent=1)[:1500])"
Exit: 0
Output:
      "age_days": 0,
      "command": "/sdlc:intent 2026-12-04-13",
      "group": "ready"
     },
     {
      "rule": "priority",
      "label": "priority high \u00b7 idea",
      "title": "A decision approving an artifact records the version approved",
      "id": "2026-12-04-14",
      "kind": "idea",
      "theme": "factory",
      "issues": [],
      "age_days": 0,
      "command": "/sdlc:intent 2026-12-04-14",
      "group": "ready"
     }
    ]
    uv run --quiet --script  status --json  1.99s user 2.40s system 93% cpu 4.697 total
    python3 -c   0.01s user 0.00s system 0% cpu 4.699 total
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/261-build-from-a-seed

### Call 27

Command:
    grep -n "def cmd_status" -A40 scripts/sdlc.py | grep -n "json\|base_ci\|tracker" | head; grep -n "items_null\|\"issues\": None\|issues.*None" scripts/sdlc.py | head -5
Exit: 0
Output:
    1637:def entry_issues(entry: dict) -> list[int] | None:
    2028:        if issues is None:
    2869:            if issues is None:
    8404:    if issues is None:
    8968:def mark_issues(home: Path, found, only: set[int] | None = None) -> dict:

### Call 28

Command:
    grep -n "def cmd_status\|def cli_status" scripts/sdlc.py; grep -n '"--json"' scripts/sdlc.py | head
Exit: 0
Output:
    11542:def cli_status(root: Path, home: Path, args) -> int:
    4168:    return [*argv, "--json", str(run / "result.json")]
    10160:            [claude, "plugin", "list", "--json"],
    11540:    arg("--json", action="store_true", help="Next up's ranked items as JSON, for the factory"),

### Call 29

Command:
    sed -n 11530,11570p scripts/sdlc.py
Exit: 0
Output:
            found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
            product = product_doc(home, cfg)
            outcomes = None if product is None else [
                i["id"] for i in product["items"] if i["status"] == "open"
            ]  # fmt: skip
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes}))  # fmt: skip
            return 0
        a["ready"] = ready_to_close(root) + held_by_rebase(home)
        # Unconfigured, status shows only a count, so the intents behind it aren't read.
        cfg = load_config(home)[0]
        a["trunk"] = cfg["git"]["base"]
        # A problem here, not in `analyze()`: every change refuses to start without a base branch,
        # but `vet --strict` refuses on any problem, and a repo whose `main` has no commit yet has
        # none to name.
        if not a["trunk"]:
            a["problems"].append({"dir": "git.base", "detail": trunk_refusal(home, None)})
        # And a red CI on its tip, read through the tracker at most once in `CI_EVERY`.
        if ci := ci_problem(base_ci(home, cfg, CI_EVERY), cfg["release"]["remote"]):

### Call 30

Command:
    grep -n "^def next_up" -A40 scripts/sdlc.py | head -60
Exit: 0
Output:
    7687-    high = [e for e in every if entry_priority(e) == "high"]
    7688-    low = [e for e in every if entry_priority(e) == "low"]
    7689-    ready = [e for e in every if entry_priority(e) not in ("high", "low")]
    7690-    known = {e["title"] for e in ideas}
    7691-    milestones = [i for i in doc["items"] if i["kind"] == "milestone" and i["status"] == "open"]
    7692-    words = severities(home, cfg)
    7693-    # An `After:` title no seed and no shipped change answers to can never be met: warned about,
    7694-    # and never "next in series". History is read only when one dangles.
    7695-    dangling = {t for e in ideas for t in e["after"] if t not in known}
    7696-    walked: list[list[dict]] = []
    7697-
    7698-    def history() -> list[dict]:
    7699-        """Every closed change, walked once however many readers ask."""
    7700-        if not walked:
    7701-            walked.append(closed_changes(home, None, cfg["git"]["base"]))
    7702-        return walked[0]
    7703-
    7704-    unmet: set[str] = set()
    7705-    if dangling:
    7706-        shipped = [i for c in history() for i in ideas_of(c)]

### Call 31

Command:
    grep -n "^def archive_unavailable" -A25 scripts/sdlc.py; grep -n "^def template_path" -A15 scripts/sdlc.py
Exit: 0
Output:
    5892-# The issue's placeholders. A host template (`.sdlc/templates/issue.md`) may use any of them; the
    5893-# marker line is the script's, above the template, so no template can lose it.
    5894-ISSUE_FIELDS = (
    5895-    "title", "name", "tier", "stage", "impact", "branch", "commit", "depends_on", "updated",
    569:def template_path(root: Path, name: str) -> tuple[Path, str]:
    570-    """The template `new` scaffolds `name` from: the host's, else the plugin's."""
    571-    host = root / HOST_DIR / "templates" / name
    572-    return (host, "host") if host.is_file() else (TEMPLATE_DIR / name, "plugin")
    573-
    574-
    575-def register_path(work: Path) -> Path:
    576-    """The register in this change folder, the one file every reader and writer names."""
    577-    return work / INBOX
    578-
    579-
    580-def doc_path(root: Path, key: str, rel: str) -> dict:
    581-    """Where a host doc is, and whether it exists. The process, review and insights docs also name
    582-    the plugin's guide to read before them (`guide`) and their `layout`, always `answers`. Only
    583-    the review stands in for a missing doc, with the guide alone: a ship with no review passes to
    584-    work through isn't a ship, while a missing policy doc is a fact the skill should say out loud

### Call 32

Command:
    grep -n "def test" tests/test_prompts.py | head -30; sed -n 1,40p plugins/factory/agents/spec-writer.md
Exit: 0
Output:
    1. `.sdlc/work/NNN-slug/intent.md`: the Problem, Outcome, Affected, Constraints and Open questions, in
       a person's words. It is the brief. Don't re-argue it.
    2. `.sdlc/work/NNN-slug/spec.md`: the scaffold. Its section headings and their `<...>` prompts are the
       shape you return, in this repo's own template.
    3. The repo's policy doc (`docs.policy` in `.sdlc/config.toml`, else `CLAUDE.md`, or `AGENTS.md`
       where that's the only one): the invariants a design stays inside. Its review doc
       (`docs.review`, else `.sdlc/REVIEW.md`, if present): the failure classes this repo's review
       adds to the plugin's review guide, which the review will look for, so design for them now.
    4. The repo's process doc (`docs.process` in `.sdlc/config.toml`, else the plugin's process
       guide): its block *Checks only a person runs* says what can't run unattended in this repo.
    5. The code the change touches, and its tests. What it already promises is what its callers rely
       on.

    ## How to write it

    - **Surface assumptions first.** Before designing, list what you're taking as given (the stack,
      the boundary, which module owns what). Each one either goes into the spec as a stated fact you
      checked in the code, or into the intent's open questions as something only a person can settle.
    - **Requirements are the point.** Number them (`R1.`, `R2.`), each independently checkable, each

### Call 33

Command:
    sed -n 380,530p tests/test_prompts.py; ls tests/prompts | head
Exit: 0
Output:
        "name, old, new, why",
        [
            ("build", "## upgraded\n", "## upgrade\n", "part upgrade"),
            ("build", "## first\n", "## first\n\nx\n\n## extra\n", "part extra"),
            ("build", "build round ${round} to the spec", "build round ${rounds} to", "${rounds}"),
            ("common", "check ${ident}`", "check`", "${ident}"),
            ("build", "Build it: plan.md", "Build it: $5 plan.md", "$"),
        ],
        ids=["missing-part", "extra-part", "unfilled-placeholder", "unnamed-placeholder", "stray-$"],
    )
    approve-autopilot.txt
    approve-defaults-bare.txt
    approve-defaults-closes.txt
    approve-defaults-sensitive.txt
    approve-defaults.txt
    approve-exhausted.txt
    approve-irreversible.txt
    approve-stuck.txt
    approve-untestable.txt
    approve-upgraded.txt

### Call 34

Command:
    grep -n '"spec' tests/test_prompts.py; grep -n "^class Case" -A40 tests/test_prompts.py | head -60; cat tests/prompts/spec-draft.txt 2>/dev/null || ls tests/prompts | grep spec
Exit: 0
Output:
    110-        mp.setattr(factory, "deleted_sides", lambda root: [])
    111-        mp.setattr(factory.landing, "land_verdict", lambda root, folder, cfg, n: self.verdict)
    112-
    113-    def _git(self, root: Path, *args: str) -> str:
    114-        if args[0] == "merge-base":
    115-            return "f0f0f0f"
    116-        if args[0] == "show":
    117-            pre, _, path = args[1].partition(":")
    118-            name = next(n for n, sha in SHAS.items() if sha == pre)
    119-            tier = "1" if name.startswith("009") else "2"
    120-            title = {"007-keep-tabs": "Keep tabs", NAME: "Reopen saved drafts"}.get(name, "Trim")
    121-            return TRAIN_INTENT.format(n=name[:3], tier=tier, title=title)
    122-        raise AssertionError(args)
    123-
    124-    def _train_names(self, root: Path, folder: Path):
    spec-autopilot.txt
    spec-recheck.txt
    spec-revise.txt
    spec-upgraded.txt
    spec.txt

### Call 35

Command:
    grep -n "def unavailable" -A15 scripts/trackers/github.py; grep -n "RERUNNABLE = " -A3 plugins/factory/scripts/factory.py; grep -n "^def _section" -A10 plugins/factory/scripts/factory.py
Exit: 0
Output:
    108-
    109-    def ci(self, branch: str, sha: str, timeout: float) -> dict:
    110-        """CI on commit `sha` of `branch`: `{"state", "runs", "why"}`, each run `{name, status,
    111-        conclusion, url}`, by one `gh run list` given `timeout` seconds. Reads the network. A gh
    112-        that fails, hangs or prints no list is `unknown`, never red."""
    5235:RERUNNABLE = (
    5236-    "build", "rework", "review", "arbitrate", "approve", "mend", "land-review", "land-arbitrate",
    5237-    "land-mend",
    5238-)  # fmt: skip
    7032:def _section(text: str, heading: str) -> str:
    7033-    """The lines under `heading` in `text`, up to the next `## ` heading; empty when it has none."""
    7034-    found, inside = [], False
    7035-    for line in text.splitlines():
    7036-        if line.startswith("## "):
    7037-            inside = line.rstrip() == heading
    7038-        elif inside:
    7039-            found.append(line)
    7040-    return "\n".join(found)
    7041-
    7042-

### Call 36

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -x 2>&1 | tail -5
Exit: 0
Output:
    tests/test_factory_seed.py:108: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_prepares_a_private_folder_and_nothing_else
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed in 5.32s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | tail -30
Exit: 0
Output:
                ("batch", "", "/sdlc:intent"),
            ],
        )
        def test_seed_refuses_each_case_writing_nothing(tmp_path, capsys, case, config, why) -> None:
            """R2: each refusal exits 1, writes nothing, and names its way on."""
            root = _host(tmp_path, config)
            if case == "ignored":
                (root / ".gitignore").write_text(".claude/worktrees/\n.sdlc/work/\n", encoding="utf-8")
                _git(root, "commit", "-qam", "ignore the work folder")
            where, seed = _refusal_case(root, case)
            git, files = _git_state(root), _tree(root)
            code, out = _run(capsys, factory.cmd_seed, where, seed)
    >       assert code == 1 and out["refusals"], out
    E       AssertionError: {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'refusals': [], 'kind': 'idea', ...}
    E       assert (0 == 1)

    tests/test_factory_seed.py:182: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_refuses_each_case_writing_nothing[ignored--/sdlc:intent]
    1 failed, 9 passed in 2.45s

### Call 38

Command:
    grep -n "^def work_ignored" -A15 scripts/sdlc.py
Exit: 0
Output:
    842:def work_ignored(home: Path) -> bool | None:
    843-    """Whether git ignores the change folder here; None outside git. With the slash, because
    844-    `check-ignore` only matches a directory pattern against a path it is told is a directory, and
    845-    the folder needn't exist yet."""
    846-    try:
    847-        code = subprocess.run(
    848-            ["git", "-C", str(home), "check-ignore", "-q", f"{work_rel(home)}/"],
    849-            capture_output=True,
    850-        ).returncode
    851-    except FileNotFoundError:
    852-        return None
    853-    return {0: True, 1: False}.get(code)
    854-
    855-
    856-def _used(root: Path) -> list[tuple[str, str]]:
    857-    """(id, slug) of every change any checkout holds (`change_dirs`): what `new` checks a slug

### Call 39

Command:
    cd /tmp && rm -rf ci && mkdir ci && cd ci && git init -q -b main && mkdir -p .sdlc/work && echo x > .sdlc/work/inbox.md && printf '.sdlc/work/\n' > .gitignore && git add .gitignore && git add -f .sdlc/work/inbox.md && git -c user.name=t -c user.email=t@t commit -qm i && git check-ignore -q .sdlc/work/; echo $?; git rm -q --cached .sdlc/work/inbox.md; git check-ignore -q .sdlc/work/; echo $?
Exit: 0
Output:
    1
    0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/261-build-from-a-seed

### Call 40

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | tail -3
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed in 2.39s

### Call 41

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- R3: the seed's spec-writer


    def _draft(tier: int = 2, slug: str = "keep-drafts", serves: str = "none") -> str:
        """A draft intent as the supervisor writes it into the seed folder."""
        approach = "\n## Approach\n\nKeep them.\n" if tier == 1 else ""
        return (
            f"---\nid: NNN\nslug: {slug}\ntier: {tier}\nstage: plan\ndepends_on:\n"
            f"serves: {serves}\norigin: self\nidea: {IDEA}\n---\n\n"
            "# NNN — Keep reopened drafts\n\n## Problem\n\nReopened drafts vanish on reload.\n\n"
            f"## Outcome\n\n- A reopened draft survives a reload.\n{approach}"
        )


    SPEC_REPLY = (
        "Here is the draft.\n\n---\nid: NNN\nslug: keep-drafts\nkind: spec\n---\n\n"
        "# NNN — Keep reopened drafts · spec\n\n## Requirements\n\nR1. A reopened draft survives.\n\n"
        "## Design\n\nOne table.\n---\n\n- Resolved: none.\n"
    )


    def _seeded(tmp_path: Path, capsys, tier: int = 2, seed: str = IDEA) -> tuple[Path, Path]:
        """A host with `seed` prepared and its draft intent written; the host and the seed folder."""
        root = _host(tmp_path)
        code, out = _run(capsys, factory.cmd_seed, root, seed)
        assert code == 0, out
        folder = root / SEEDS / seed
        (folder / "intent.md").write_text(_draft(tier), encoding="utf-8", newline="\n")
        return root, folder


    class Session:
        """A stand-in for `_claude()`: records each call's argv and cwd, replies `reply`."""

        def __init__(self, reply: str = SPEC_REPLY) -> None:
            self.reply, self.calls = reply, []

        def __call__(self, argv, cwd):
            self.calls.append({"argv": argv, "cwd": cwd})
            return 0, [self.reply], None, {"cost_usd": 0.5, "input_tokens": <redacted>, []


    @needs_uv
    def test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R3: the spec-writer runs in the main checkout before any change exists, told the seed
        folder and that it isn't opened; its reply, session and figures go to the folder's `runs/`;
        `--revise` and `--recheck` resume it; a missing folder, draft or Tier 2 runs no agent."""
        root, folder = _seeded(tmp_path, capsys)
        session = Session()
        monkeypatch.setattr(factory, "_claude", session)
        git = _git_state(root)
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0, out
        [call] = session.calls
        assert Path(call["cwd"]).resolve() == root.resolve()
        argv = call["argv"]
        assert argv[3] == "sdlc-factory:spec-writer" and "--session-id" in argv
        assert argv[2] == factory.seed_spec_prompt(root, folder, None, False)
        assert f"{SEEDS}/{IDEA}" in argv[2] and factory.prompt_part("spec", "seed") in argv[2]
        assert out["to"] == f"{SEEDS}/{IDEA}/runs/spec-draft.md"
        assert out["questions"] == f"{SEEDS}/{IDEA}/runs/spec-questions.md"
        assert out["preamble"] == "Here is the draft."
        assert out["preview"] == "## Requirements\n\nR1. A reopened draft survives."
        draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
        assert draft.startswith("---\nid: NNN\n") and "One table." in draft
        sessions = (folder / "runs" / "spec-writer.sessions").read_text(encoding="utf-8").split()
        assert len(sessions) == 1
        [row] = factory.cost_rows(folder)
        assert (row["role"], row["purpose"], row["cost_usd"]) == ("spec-writer", "spec", 0.5)
        assert _git_state(root) == git, "no branch, worktree, commit or tracked change"

        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
        )
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
        assert code == 0, out
        argv = session.calls[-1]["argv"]
        assert argv[2] == factory.prompt_part("spec", "revise", words="drop the table")
        assert argv[-2:] == ["--resume", sessions[0]]
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
        assert code == 0 and session.calls[-1]["argv"][2] == factory.prompt_part("spec", "recheck")
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R2", False)
        assert code == 1 and "R2" in out["refusals"][0]

        calls = len(session.calls)
        _run(capsys, factory.cmd_seed, root, BUG)
        code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
        assert code == 1 and "intent.md" in out["refusals"][0], out
        (root / SEEDS / BUG / "intent.md").write_text(_draft(1), encoding="utf-8")
        code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
        assert code == 1 and "Tier 2" in out["refusals"][0], out
        code, out = _run(capsys, factory.cmd_seed_spec, root, FILED, None, False)
        assert code == 1 and "seed " + FILED in out["refusals"][0], out
        assert len(session.calls) == calls, "a refusal runs no agent"


    @needs_uv
    def test_seed_spec_scaffold_matches_render_template(tmp_path, capsys, monkeypatch) -> None:
        """R3: the scaffold the spec-writer fills is the spec template as `sdlc.py`'s
        `render_template()` renders it, `NNN` kept, with the draft's slug and title and today."""
        root, folder = _seeded(tmp_path, capsys)
        monkeypatch.setattr(factory, "_claude", Session())
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0, out
        stamp = date.today().isoformat()
        want, _ = sdlc.render_template(root, "spec.md", "NNN", "keep-drafts", stamp,
                                       "Keep reopened drafts")  # fmt: skip
        assert (folder / "spec.md").read_text(encoding="utf-8") == want


    def test_agent_takes_a_seed_only_for_the_spec(tmp_path, capsys, monkeypatch) -> None:
        """`agent <seed id>` reaches the seed form for `--task spec` alone."""
        seen = []
        monkeypatch.setattr(factory, "cmd_seed_spec", lambda *a: seen.append(a) or 0)
        args = factory.argparse.Namespace(
            id=IDEA, task="spec", seed=None, role=None, decision=None, revise="R1", recheck=False
        )
        assert factory.cli_agent(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "R1", False)]
        args.task = "build"
        with pytest.raises(factory.UsageError, match="only --task spec"):
            factory.cli_agent(tmp_path, args)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_agent_takes_a_seed_only_for_the_spec
    FAILED tests/test_factory_seed.py::test_seed_spec_scaffold_matches_render_template
    FAILED tests/test_factory_seed.py::test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder
    3 failed, 10 passed in 1.90s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/prompts/spec.md")
    t = p.read_text()
    old = "## revise\n"
    new = ("## seed\n\nThis change isn't opened yet: its folder is a private draft, and it gets its number and its worktree only when the person approves the intent and this spec together. Read the code in this checkout, the base branch the change will branch from. Keep the scaffold's frontmatter and its `# NNN` heading as they are; the number is filled in when the change is made.\n\n## revise\n")
    assert old in t
    p.write_text(t.replace(old, new, 1))
    s = Path("plugins/factory/scripts/factory.py")
    t = s.read_text()
    old = '"spec": {"draft": "", "upgraded": "round decision question answer before",'
    assert old in t
    s.write_text(t.replace(old, '"spec": {"draft": "", "seed": "", "upgraded": "round decision question answer before",', 1))
    EOF
    grep -n '"spec": {"draft"' -A2 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5397:        "spec": {"draft": "", "seed": "", "upgraded": "round decision question answer before",
    5398-                 "revise": "words", "recheck": "", "autopilot": "policy"},
    5399-        "build": {"first": "", "restart": "before rel archive round", "restart-words": "words",

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    s = Path("plugins/factory/scripts/factory.py")
    t = s.read_text()
    old = '''        "spec": {"draft": "", "seed": "", "upgraded": "round decision question answer before",
                     "revise": "words", "recheck": "", "autopilot": "policy"},'''
    new = '''        "spec": {"draft": "", "upgraded": "round decision question answer before",
                     "revise": "words", "recheck": "", "autopilot": "policy", "seed": ""},'''
    assert old in t
    s.write_text(t.replace(old, new, 1))
    EOF
    grep -n "line-length" pyproject.toml
Exit: 0
Output:
    27:line-length = 100

### Call 44

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | tail -15
Exit: 0
Output:
            code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
            assert code == 0, out
            [call] = session.calls
            assert Path(call["cwd"]).resolve() == root.resolve()
            argv = call["argv"]
    >       assert argv[3] == "sdlc-factory:spec-writer" and "--session-id" in argv
    E       AssertionError: assert ('--agent' == 'sdlc-factory:spec-writer'
    E
    E         - sdlc-factory:spec-writer
    E         + --agent)

    tests/test_factory_seed.py:275: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder
    1 failed, 12 passed in 2.04s

### Call 45

Command:
    sed -i '' 's/assert argv\[3\] == "sdlc-factory:spec-writer" and "--session-id" in argv/assert argv[4] == "sdlc-factory:spec-writer" and "--session-id" in argv/' tests/test_factory_seed.py && uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 2.49s
    [This command modified 1 file you've previously read: tests/test_factory_seed.py. Call Read before editing.]

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    t = p.read_text()
    old = '    "spec-recheck": lambda c: c.task(_state(next="spec"), "spec", "spec-writer", recheck=True),\n'
    new = old + ('    "spec-seed": lambda c: factory.seed_spec_prompt(\n'
                 '        c.root, c.root / ".sdlc" / "reports" / "seeds" / "2026-12-04-34", None, False\n'
                 '    ),\n')
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_prompts.py -k "spec-seed and recorded" 2>&1 | tail -3; SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "spec-seed" 2>&1 | tail -2; cat tests/prompts/spec-seed.txt; uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -2
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-seed]
    1 failed, 74 deselected in 14.59s
    .                                                                        [100%]
    1 passed, 74 deselected in 1.18s
    Change folder: .sdlc/reports/seeds/2026-12-04-34. Worktree: <root>. Draft spec.md for this change. Every nit it takes in becomes a requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an id written an
    75 passed in 1.27s

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    s = Path("plugins/factory/scripts/factory.py")
    t = s.read_text()
    old_start = '''    change, restart, upgraded = start["change"], start.get("restart"), start.get("upgraded")
        more = " more" if restart or upgraded else ""
    '''
    new_start = '''    change, restart, upgraded = start["change"], start.get("restart"), start.get("upgraded")
        if restart:
            archive = restart["archive"]
            opening = (
                f"Send {change} back to the factory: decision.md kept as {archive}, the builder "
                f"rebuilds from round {restart['round']} with the approver's reasons"
            )
        elif upgraded:
            opening = (
                f"Write this spec and carry on {change}'s factory run as Tier 2: the builder, "
                f"resumed, rewrites plan.md against it and builds round {upgraded['round']}"
            )
        elif start.get("spec"):
            opening = (
                f"Write this spec and run the factory on {change}: the builder plans and builds it"
            )
        else:
            opening = f"Run the factory on {change}: the builder plans and builds it"
        revise = "revise a requirement / " if upgraded or start.get("spec") else ""
        clauses = run_clauses(start, check, sensitive)
        return f"{opening}{clauses} (yes / {revise}change the reviewers or rounds / no)"


    def run_clauses(start: dict, check: str | None, sensitive: list[str]) -> str:
        """The build gate's run clauses, from the gate to `stage: test`, as `build_question()` and
        `seed_question()` both ask them: each starts `, `, and the last ends with the `?`."""
        restart, upgraded = start.get("restart"), start.get("upgraded")
        more = " more" if restart or upgraded else ""
    '''
    assert old_start in t
    t = t.replace(old_start, new_start, 1)
    old_end = '''        f"in {start['mode']}, all left uncommitted at stage: test?"
        )
        if restart:
            archive = restart["archive"]
            opening = (
                f"Send {change} back to the factory: decision.md kept as {archive}, the builder "
                f"rebuilds from round {restart['round']} with the approver's reasons"
            )
        elif upgraded:
            opening = (
                f"Write this spec and carry on {change}'s factory run as Tier 2: the builder, "
                f"resumed, rewrites plan.md against it and builds round {upgraded['round']}"
            )
        elif start.get("spec"):
            opening = (
                f"Write this spec and run the factory on {change}: the builder plans and builds it"
            )
        else:
            opening = f"Run the factory on {change}: the builder plans and builds it"
        revise = "revise a requirement / " if upgraded or start.get("spec") else ""
        return f"{opening}{gate}{review}{tail} (yes / {revise}change the reviewers or rounds / no)"
    '''
    new_end = '''        f"in {start['mode']}, all left uncommitted at stage: test?"
        )
        return f"{gate}{review}{tail}"
    '''
    assert old_end in t
    t = t.replace(old_end, new_end, 1)
    s.write_text(t)
    EOF
    sed -n '/^def build_question/,/^def build_preview/p' plugins/factory/scripts/factory.py | head -90 | tail -50; uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_ui.py tests/test_factory_gate.py 2>&1 | tail -2
Exit: 0
Output:
                "when the diff touches no sensitive path)"
            )
        ui = start["ui"]
        if ui.get("serve") and ui.get("shoot") and ui.get("paths"):
            review += (
                f", and, on a diff touching {', '.join(ui['paths'])}, the ui and ux reviewers, "
                f"which start {ui['serve']}"
            )
        again = " again" if restart else ""
        runs = f"at most {start['max_runs']}{' more' if upgraded else ''} agent runs"
        tail = (
            f", an arbiter weighs each round's findings, the approver decides{again}, {runs}, agents "
            f"in {start['mode']}, all left uncommitted at stage: test?"
        )
        return f"{gate}{review}{tail}"


    def build_preview(start: dict, check: str | None, spec: str | None = None) -> str:
    ........................................................                 [100%]
    272 passed in 19.75s

### Call 48

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- R4, R5, R13: start


    def _start(tier: int = 2) -> dict:
        """`start`'s run fields, as the seed form gives them, without a repo."""
        cfg, _ = factory.load_config(Path("/nonexistent"))
        light = {**cfg["light"], "reviewers": factory.light_reviewers(cfg, tier)}
        return {**cfg, "light": light, "max_runs": factory.max_runs(cfg), "seed": IDEA,
                "tier": tier, "slug": "keep-drafts", "spec": tier == 2, "base": "main"}  # fmt: skip


    OUTCOMES = [{"id": "O1", "name": "First closed change"}, {"id": "O3", "name": "Few stops"}]


    @pytest.mark.portable
    def test_seed_question_names_tier_serving_origin_issue_and_spend() -> None:
        """R4: the question opens the seed as a change of its tier, names what it serves and where it
        came from, the issue with GitHub numbering, the worktree, a Tier 2's spec and its spend, and
        then asks `build_question()`'s run clauses, unchanged."""
        start, check, sensitive = _start(2), "./check.sh", ["src/secret/"]
        serving = factory.serving_clause("[O3]", OUTCOMES)
        q = factory.seed_question(start, check, sensitive, serving, "self", "github")
        assert q.startswith(
            f"Open {IDEA} as Tier 2 change NNN-keep-drafts (NNN if still free when created), "
            "serving O3 (Few stops), found here, opening its GitHub issue with this title and "
            "intent, in a new worktree and branch off main, write this spec (the spec-writer's draft "
            "run already spent), and run the factory on it: the builder plans and builds it, the "
            "base branch's gate ./check.sh runs"
        ), q
        clauses = factory.run_clauses(start, check, sensitive)
        assert clauses in q and q.endswith(
            f"{clauses} (yes / edit the intent / revise a requirement / change the tier)"
        )
        assert clauses == factory.build_question(
            {**start, "change": "008-x"}, check, sensitive
        ).split("plans and builds it", 1)[1].rsplit(" (yes", 1)[0], "the run clauses, unchanged"

        start = _start(1)
        q = factory.seed_question(start, None, [], None, "host", "local")
        assert q.startswith(
            f"Open {IDEA} as Tier 1 change NNN-keep-drafts (NNN if still free when created), "
            "found in a host, in a new worktree and branch off main, and run the factory on it"
        ), q
        assert "GitHub" not in q and "spec" not in q.split("run the factory")[0]
        assert q.endswith("(yes / edit the intent / change the tier / no)")
        assert factory.serving_clause("none", OUTCOMES) == "serving no outcome"
        assert factory.serving_clause("[O1, O3]", OUTCOMES) == (
            "serving O1 (First closed change) and O3 (Few stops)"
        )
        assert factory.serving_clause("[O3]", None) is None, "no product doc: no clause"


    @pytest.mark.portable
    @pytest.mark.parametrize("tier", [1, 2])
    def test_seed_question_offers_two_to_four_answers(tier) -> None:
        q = factory.seed_question(_start(tier), "./check.sh", [], "serving no outcome", "self", "local")
        answers = q.rsplit(" (", 1)[1].rstrip(")").split(" / ")
        assert 2 <= len(answers) <= 4 and answers[0] == "yes", answers


    DRAFTED_SPEC = (
        "---\nid: NNN\nslug: keep-drafts\nkind: spec\n---\n\n# NNN — Keep reopened drafts · spec\n\n"
        "## Requirements\n\nR1. A reopened draft survives.\n\n## Design\n\nOne table.\n"
    )


    @needs_uv
    def test_seed_start_writes_only_shown(tmp_path, capsys) -> None:
        """R5: `start` in the seed form writes only `shown`, the hashes of what it showed; R4: its
        JSON holds the run's fields, the seed's, and the question and preview the script words."""
        root, folder = _seeded(tmp_path, capsys)
        (folder / "runs").mkdir()
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 1 and "--task spec" in out["refusals"][0], "a Tier 2 needs its spec draft"
        assert not (folder / "shown").exists()
        (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8", newline="\n")
        git, files = _git_state(root), _tree(root)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["refusals"] == [], out
        after = _tree(root)
        assert {k for k in after if files.get(k) != after[k]} == {f"{SEEDS}/{IDEA}/shown"}
        assert set(files) <= set(after) and _git_state(root) == git
        shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
        sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
        assert shown == {"intent": sha(folder / "intent.md"), "spec": sha(folder / "runs" / "spec-draft.md")}
        assert (out["seed"], out["tier"], out["slug"], out["spec"]) == (IDEA, 2, "keep-drafts", True)
        for key in ("reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui", "base"):
            assert key in out, key
        assert "change" not in out or out["change"] is None
        assert out["question"] == factory.seed_question(out, None, [], None, "self", "local")
        preview = out["preview"]
        assert preview.startswith("id: NNN\nslug: keep-drafts\ntier: 2\n"), preview
        for part in ("## Problem\n\nReopened drafts", "## Outcome\n\n- A reopened",
                     "## Requirements\n\nR1. A reopened draft survives.", "Gate: no gate configured"):
            assert part in preview, part  # fmt: skip
        assert "One table." not in preview, "the Requirements alone of the spec"

        (folder / "intent.md").write_text(_draft(1), encoding="utf-8", newline="\n")
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["spec"] is False and "Requirements" not in out["preview"], out
        assert json.loads((folder / "shown").read_text(encoding="utf-8"))["spec"] is None
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "spec")
        assert code == 1 and out["refusals"], "a seed starts only a build"


    def test_start_routes_a_seed_to_its_form(tmp_path, monkeypatch) -> None:
        seen = []
        monkeypatch.setattr(factory, "cmd_seed_start", lambda *a: seen.append(a) or 0)
        args = factory.argparse.Namespace(id=IDEA, purpose="build")
        assert factory.cli_start(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "build")]


    def test_start_by_number_has_no_seed_clause(tmp_path, capsys) -> None:
        """R13: a change by number starts exactly as before: no `seed` key, `build_question()`'s
        question."""
        from factory_helpers import _change

        root = _change(tmp_path, tier=2, stage="design")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 0 and "seed" not in out, out
        assert out["question"] == factory.build_question(out, None, [])
        assert out["question"].startswith("Run the factory on 008-reopen-drafts: the builder plans")
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | tail -8
Exit: 0
Output:
    tests/test_factory_seed.py:449: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_question_offers_two_to_four_answers[1]
    FAILED tests/test_factory_seed.py::test_seed_question_offers_two_to_four_answers[2]
    FAILED tests/test_factory_seed.py::test_seed_question_names_tier_serving_origin_issue_and_spend
    FAILED tests/test_factory_seed.py::test_seed_start_writes_only_shown - Attrib...
    FAILED tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form - Att...
    5 failed, 14 passed in 7.38s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | tail -25
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 5.16s

### Call 50

Command:
    sed -n '/^def cmd_stage/,/^@command/p' plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cmd_stage(root: Path, ident: str, stage: str) -> int:
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if stage not in STAGES:
            return emit({"refusals": [f"a factory step sets one of {', '.join(STAGES)}"]}, 1)
        intent = folder / "intent.md"
        text, unplaced = set_stage(intent.read_text(encoding="utf-8"), stage, date.today().isoformat())
        if unplaced:
            return emit({"refusals": [f"intent.md has no {', '.join(unplaced)} line"]}, 1)
        intent.write_text(text, encoding="utf-8", newline="\n")
        out = {"change": folder.name, "stage": stage}
        if stage == "test":
            out["cost"] = run_cost(folder)
        return emit(out)


    @command(

### Call 51

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- R7 to R11: open-seed


    SCAFFOLD = (
        "---\nid: 012\nslug: keep-drafts\ntier: 1\nimpact:\nstage: plan\ncreated: 2026-12-04\n"
        "opened: 2026-12-04T09:38Z\nupdated: 2026-12-04\nidea:\ndepends_on:\n---\n\n"
        "# 012 — Keep reopened drafts\n\n## Problem\n\n<what is wrong>\n\n## Outcome\n\n<what is true>\n"
    )


    def _body(text: str) -> str:
        """Everything after a file's frontmatter, byte for byte."""
        lines = text.splitlines(keepends=True)
        end = next(i for i, ln in enumerate(lines) if i and ln.strip() == "---")
        return "".join(lines[end + 1 :])


    @pytest.mark.portable
    def test_seeded_intent_sets_lines_in_place_and_keeps_the_body() -> None:
        """R7: the scaffold's frontmatter line for line (`id: 012` as written), the approved lines
        set in place, no `opened_by:`, then the draft's body with its heading numbered."""
        values = {"idea": IDEA, "serves": "[O3]", "origin": "host", "depends_on": "[009]",
                  "closes": "[12, 15]", "fixes": f"[{IDEA}]"}  # fmt: skip
        text = factory.seeded_intent(SCAFFOLD, _draft(1, serves="[O3]"), values, "012")
        head = text.split("\n---\n", 1)[0].splitlines()
        assert head[:9] == SCAFFOLD.splitlines()[:9], "the scaffold's lines kept, in order"
        assert head[1] == "id: 012"
        for key, value in values.items():
            assert f"{key}: {value}" in head, key
        assert not any(line.startswith("opened_by:") for line in head)
        assert _body(text) == _body(_draft(1)).replace("# NNN — ", "# 012 — ", 1)
        assert _body(text).count("# 012") == 1


    def _opened(tmp_path: Path, capsys, monkeypatch, tier: int = 1, seed: str = IDEA) -> tuple:
        """A seed drafted, its spec drafted for a Tier 2 (a stand-in session), shown by `start`."""
        root, folder = _seeded(tmp_path, capsys, tier, seed)
        if tier == 2:
            monkeypatch.setattr(factory, "_claude", Session())
            code, out = _run(capsys, factory.cmd_seed_spec, root, seed, None, False)
            assert code == 0, out
        code, out = _run(capsys, factory.cmd_seed_start, root, seed, "build")
        assert code == 0, out
        return root, folder


    def _change_of(root: Path, name: str) -> tuple[Path, Path]:
        tree = next(p for p, b in factory.worktrees(root) if b == name)
        return tree, tree / ".sdlc" / "work" / name


    @needs_uv
    def test_open_seed_writes_the_approved_intent(tmp_path, capsys, monkeypatch) -> None:
        """R7: `open-seed` runs `new` and writes the draft as the change's `intent.md`: `new`'s
        frontmatter with the approved lines set, the body byte for byte, the heading numbered."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1, FILED)
        draft = (folder / "intent.md").read_text(encoding="utf-8")
        code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
        assert code == 0 and out["refusals"] == [], out
        name = out["change"]
        number = name.split("-")[0]
        assert name.endswith("-keep-drafts")
        tree, change = _change_of(root, name)
        assert Path(out["worktree"]).resolve() == tree.resolve()
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert text.startswith(f"---\nid: {number}\nslug: keep-drafts\ntier: 1\n"), text
        meta = factory.frontmatter(text)
        assert (meta["idea"], meta["closes"], meta["serves"], meta["origin"]) == (
            FILED, "[12, 15]", "none", "self"
        )
        assert "fixes" not in meta and "opened_by" not in meta, "an idea fixes nothing"
        assert meta["stage"] == "plan" and meta["opened"], "new's own lines kept"
        assert _body(text) == _body(draft).replace("# NNN — ", f"# {number} — ", 1)


    @needs_uv
    def test_open_seed_refuses_a_draft_changed_since_shown(tmp_path, capsys, monkeypatch) -> None:
        """R7: a draft edited after `start` showed it, or never shown, makes no change."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
        git = _git_state(root)
        spec = folder / "runs" / "spec-draft.md"
        spec.write_text(spec.read_text(encoding="utf-8") + "R9. Unseen.\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and "spec" in out["refusals"][0] and "changed" in out["refusals"][0], out
        intent = folder / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8") + "\nMore.\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and any("intent.md" in r for r in out["refusals"]), out
        (folder / "shown").unlink()
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and "start" in out["refusals"][0], out
        assert _git_state(root) == git and not (folder / "opened").exists()


    @needs_uv
    def test_seeded_spec_differs_from_the_shown_draft_only_in_frontmatter_and_number(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R8: the moved spec draft is the shown one with the change's scaffold frontmatter and its
        number, and the unchanged `write-spec` copies it into `spec.md`."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
        shown = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0, out
        name = out["change"]
        number = name.split("-")[0]
        tree, change = _change_of(root, name)
        scaffold = (change / "spec.md").read_text(encoding="utf-8")
        code, wrote = _run(capsys, factory.cmd_write_spec, tree, number)
        assert code == 0, wrote
        spec = (change / "spec.md").read_text(encoding="utf-8")
        assert factory._frontmatter_lines(spec) == factory._frontmatter_lines(scaffold)
        assert _body(spec) == _body(shown).replace("# NNN — ", f"# {number} — ", 1)
        assert not (change / "runs" / "spec-draft.md").read_text(encoding="utf-8").count("# NNN")


    @needs_uv
    def test_seed_spend_is_counted_in_the_change(tmp_path, capsys, monkeypatch) -> None:
        """R9: the spec-writer's session, figures, questions and the revisions' words move into the
        change, so its cost counts the run and a later `--revise` id follows on."""
        root, folder = _seeded(tmp_path, capsys)
        monkeypatch.setattr(factory, "_claude", Session())
        _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
        )
        _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
        moved = {rel: (folder / rel).read_bytes() for rel in
                 ("runs/spec-writer.sessions", "runs/costs.jsonl", "runs/spec-questions.md",
                  "decisions.md")}  # fmt: skip
        _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0, out
        tree, change = _change_of(root, out["change"])
        assert {rel: (change / rel).read_bytes() for rel in moved} == moved
        _run(capsys, factory.cmd_write_spec, tree, out["change"][:3])
        _run(capsys, factory.cmd_stage, tree, out["change"][:3], "design")
        code, staged = _run(capsys, factory.cmd_stage, tree, out["change"][:3], "test")
        assert code == 0 and staged["cost"]["runs"] == 2, staged
        assert staged["cost"]["by_role"] == {"spec-writer": 0.5}


    @needs_uv
    def test_open_seed_reports_head_and_removes_the_seed_folder_last(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R10: the closes are recorded in the ledger, `sync` runs and is reported, `head` is the new
        worktree's, and the seed folder is gone."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1, FILED)
        order = []
        real_sdlc, real_rm = factory._sdlc, factory.shutil.rmtree

        def sdlc_spy(args, cwd):
            order.append(args[0])
            return real_sdlc(args, cwd)

        monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
        monkeypatch.setattr(factory.shutil, "rmtree", lambda p, *a, **k: order.append("rm") or real_rm(p))
        code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
        assert code == 0, out
        tree, change = _change_of(root, out["change"])
        assert out["head"] == _git(tree, "rev-parse", "--short", "HEAD")
        assert out["issue"] is None and out["sync"] is not None
        assert factory.recorded_closes(change) == ["[12, 15]"]
        assert order[-3:] == ["new", "sync", "rm"], order
        assert not folder.exists()


    @needs_uv
    def test_open_seed_rerun_never_runs_new_twice(tmp_path, capsys, monkeypatch) -> None:
        """R11: a stop after `new` leaves `opened`; a rerun skips `new` and finishes the opening."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
        news = []
        real_sdlc, real_seeded = factory._sdlc, factory.seeded_intent

        def sdlc_spy(args, cwd):
            news.extend(args[:1] if args[0] == "new" else [])
            return real_sdlc(args, cwd)

        def stop(*a, **k):
            raise KeyboardInterrupt("stopped after new")

        monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
        monkeypatch.setattr(factory, "seeded_intent", stop)
        with pytest.raises(KeyboardInterrupt):
            factory.cmd_open_seed(root, IDEA)
        capsys.readouterr()
        name = (folder / "opened").read_text(encoding="utf-8").split()[0]
        assert news == ["new"] and (folder / "intent.md").is_file()
        code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
        assert code == 1, "an opened seed is never discarded"
        monkeypatch.setattr(factory, "seeded_intent", real_seeded)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0 and out["change"] == name, out
        assert news == ["new"], "new ran once"
        _, change = _change_of(root, name)
        assert "# NNN" not in (change / "intent.md").read_text(encoding="utf-8")
        assert (change / "runs" / "spec-draft.md").is_file() and not folder.exists()
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | tail -10
Exit: 0
Output:
    tests/test_factory_seed.py:639: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seeded_intent_sets_lines_in_place_and_keeps_the_body
    FAILED tests/test_factory_seed.py::test_open_seed_refuses_a_draft_changed_since_shown
    FAILED tests/test_factory_seed.py::test_seed_spend_is_counted_in_the_change
    FAILED tests/test_factory_seed.py::test_open_seed_reports_head_and_removes_the_seed_folder_last
    FAILED tests/test_factory_seed.py::test_open_seed_writes_the_approved_intent
    FAILED tests/test_factory_seed.py::test_seeded_spec_differs_from_the_shown_draft_only_in_frontmatter_and_number
    FAILED tests/test_factory_seed.py::test_open_seed_rerun_never_runs_new_twice
    7 failed, 19 passed in 8.88s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | grep -E "^E |Error|passed|failed" | head -30
Exit: 0
Output:
    26 passed in 11.03s

### Call 53

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- R6: nothing public before the yes


    GITHUB = '[archive]\ntarget = "github"\n\n[git]\npush = []\n'


    @needs_uv
    def test_nothing_public_before_the_yes(tmp_path, capsys, monkeypatch, gh) -> None:
        """R6: in a host numbered by GitHub issues, `seed`, the spec-writer and `start` call no `gh`,
        make no branch, worktree or commit, write no `.sdlc/last-id` and leave the register as it
        was; the question says the yes opens the issue, and only `open-seed` opens it."""
        root = _host(tmp_path, GITHUB)
        _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
        register = (root / ".sdlc" / "work" / "inbox.md").read_bytes()
        git = _git_state(root)
        code, out = _run(capsys, factory.cmd_seed, root, IDEA)
        assert code == 0 and out["ids_from"] == "github", out
        folder = root / SEEDS / IDEA
        (folder / "intent.md").write_text(_draft(2), encoding="utf-8", newline="\n")
        monkeypatch.setattr(factory, "_claude", Session())
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0, out
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and "opening its GitHub issue with this title and intent" in out["question"]
        assert gh()["calls"] == [], "no gh before the yes"
        assert _git_state(root) == git
        assert not (root / ".sdlc" / "last-id").exists()
        assert (root / ".sdlc" / "work" / "inbox.md").read_bytes() == register

        monkeypatch.setenv("FAKE_GH_START", "41")
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0 and out["change"] == "041-keep-drafts", out
        assert out["issue"] and gh()["issues"], "the yes opens the issue"
        assert (root / ".sdlc" / "work" / "inbox.md").read_bytes() == register
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 -k public 2>&1 | grep -E "^E |passed|failed" | head -30
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'change': '042-keep-drafts', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr00.../pytest-1424/popen-gw0/test_nothing_public_before_the0/host/.claude/worktrees/042-keep-drafts',
    E       assert (0 == 0 and '042-keep-drafts' == '041-keep-drafts'
    E
    E         - 041-keep-drafts
    E         ?   ^
    E         + 042-keep-drafts
    E         ?   ^)
    1 failed in 2.86s

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    old = '''    assert code == 0 and out["change"] == "041-keep-drafts", out
        assert out["issue"] and gh()["issues"], "the yes opens the issue"
    '''
    new = '''    assert code == 0 and out["change"].endswith("-keep-drafts"), out
        [issue] = gh()["issues"]
        assert out["issue"] and int(out["change"].split("-")[0]) == issue["number"] > 41, out
    '''
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 -k public 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed in 2.64s

### Call 55

Command:
    grep -n "^ap = \|ap = factory" tests/test_autopilot.py | head -3 && cat >> tests/test_factory_seed.py <<'EOF'


    @pytest.mark.portable
    def test_seed_copies_are_autopilots(tmp_path) -> None:
        """The seed path's copies of autopilot's readings: the `# NNN` heading, `new`'s closing line
        and a register entry's text."""
        ap = factory._load_autopilot()
        assert factory.NNN_HEADING_RE.pattern == ap.NNN_HEADING_RE.pattern
        assert factory.CREATED_RE.pattern == ap.CREATED_RE.pattern
        assert factory.ORIGIN_LINE_RE.pattern == ap.ORIGIN_LINE_RE.pattern
        (tmp_path / ".sdlc" / "work").mkdir(parents=True)
        (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
        for seed in (IDEA, BUG, FILED, "2026-01-01-1"):
            assert factory.entry_text(tmp_path, seed) == ap.seed_text(tmp_path, seed), seed
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 -k copies 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    34:ap = factory.autopilot
    1 passed in 0.30s

### Call 56

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- R14, R16: the skill and docs


    SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
    RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'


    def _bash_commands(text: str) -> list[tuple[int, str]]:
        """Each line of each ```bash block, with its offset in `text`."""
        found, at, inside = [], 0, False
        for line in text.splitlines(keepends=True):
            if line.strip().startswith("```"):
                inside = line.strip() == "```bash" if not inside else False
            elif inside:
                found.append((at, line.strip()))
            at += len(line)
        return found


    @pytest.mark.portable
    def test_build_skill_opens_a_seed_behind_its_one_wait() -> None:
        """R14: the build skill takes a register id, runs `seed` (and its `--discard`) only before its
        one WAIT heading and `open-seed` only after it, with a rule for each."""
        text = SKILL.read_text(encoding="utf-8")
        waits = [m for m in factory.re.finditer(r"^#+ .*WAIT.*$", text, factory.re.M)]
        assert len(waits) == 1
        wait = waits[0].start()
        runs = _bash_commands(text)
        seeds = [at for at, cmd in runs if cmd.startswith(f"{RUN} seed ")]
        opens = [at for at, cmd in runs if cmd.startswith(f"{RUN} open-seed ")]
        assert seeds and all(at < wait for at in seeds), "seed runs before the WAIT alone"
        assert any(f"{RUN} seed <id> --discard" in cmd for _, cmd in runs)
        assert opens and all(at > wait for at in opens), "open-seed runs after the WAIT alone"
        head = text.split("\n---\n", 1)[0]
        assert "register id" in head.split("argument-hint:", 1)[1].splitlines()[0]
        for name in ("seed", "open-seed"):
            assert f"'Bash({RUN} {name} *)'" in head, name
        assert "seed" in factory.re.search(r"^description: (.*)$", head, factory.re.M).group(1)


    @pytest.mark.portable
    def test_seed_commands_are_documented() -> None:
        """R16: AGENTS.md names the seed draft folder among the writes before a WAIT, and the factory
        README names both commands and the folder."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        assert ".sdlc/reports/seeds/" in agents and "open-seed" in agents
        for word in ("`seed`", "`open-seed`", ".sdlc/reports/seeds/"):
            assert word in readme, word
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 -k "skill or documented" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: seed runs before the WAIT alone
    E       assert ([])
    E       AssertionError: assert ('.sdlc/reports/seeds/' in '# AGENTS.md\n\nThis file provides guidance to coding agents, Claude Code included, when working with code in this\nre...  matching `LICENSE`.\n\nTests load `scripts/sdlc.py` by path
    2 failed in 0.28s

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()

    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)

    rep("ready for the person to ship. Use from the main checkout",
        "ready for the person to ship. Given a register id instead of a change, it also opens that seed as a change behind the same one question, drafting the intent (and a Tier 2's spec) privately first, so nothing is created, filed or committed before the yes. Use from the main checkout")
    rep('argument-hint: "[NNN — the change to add]"',
        'argument-hint: "[NNN — the change to add, or a register id (YYYY-MM-DD-N) — the seed to open and build]"')
    rep("""  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
    """, """  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed *)'
    """)

    SEED = r'''## A seed — opened and built behind the one question

    **The argument's shape picks the path.** A register id (`2026-12-04-34`, as `/sdlc:status` prints
    it) is a seed: follow this section up to Step 2's question, then Step 3 from its seed paragraph.
    Anything else is a change, and this section doesn't apply: start at Step 0. A seed's path drafts
    everything privately in its folder, `.sdlc/reports/seeds/<id>/`, which ignores itself, and makes no
    worktree, branch, issue, commit or number before the yes: `open-seed` does all of that after it.
    There is no `fresh`: the spec is drafted in the main checkout, on the base branch `new` branches
    the change from.

    **S1. Prepare it** (mechanical, no confirmation needed):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id>
    ```

    `seed` writes the entry's text to `<folder>/entry.md` and gives what the intent is drafted from:
    `kind`, `title`, `closes` (the entry's `Issue:` numbers), `fixes` (the id, for a `[bug]`), `origin`
    (`host` only on `Origin: host`), `intent_template`, `outcomes` (each open outcome's `id` and `name`,
    null with no product doc), `ids_from` and `base`. **If there are refusals, show them and stop.**
    It refuses from anywhere but the main checkout on the base branch, for an id that isn't an open
    seed, an `Issue:` line that isn't `#N`, a repo whose `.sdlc/work/` is ignored or that names a
    `commands.worktree_setup` (which only `/sdlc:intent` runs), and a batch: those go through
    `/sdlc:intent <id>` and its `yes, for the factory`.

    **S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read `entry.md` and
    the code it names, the process doc's tier table (`/sdlc:intent`'s Step 2: propose the tier, and say
    why in a sentence), and, with `outcomes`, the product doc, to propose `serves:` as its Step 1 does,
    `- **Moves O<n>:**` lines included. Take in no nit unasked. `Write` it to `<folder>/intent.md`, in
    the intent template's shape (`intent_template`): frontmatter with `id: NNN`, `slug:`, `tier:`,
    `stage: plan`, `depends_on:`, `serves:` (only with a product doc), `origin:` (`seed`'s), `idea: <id>`,
    and `closes:` and `fixes:` from `seed`'s fields when they have any; then `# NNN — <title>`,
    `## Problem`, `## Outcome`, and for a Tier 1 `## Approach`, every section filled. Keep `NNN` as it
    is: the number exists only once `new` claims it.

    **S3. For a Tier 2, draft the spec**, in the background, and end the turn
    (`<id>: spec-writer started`):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <id> --task spec
    ```

    It writes the spec template's scaffold to `<folder>/spec.md` and runs the spec-writer in the main
    checkout, told the change isn't opened yet; its reply goes to `<folder>/runs/`, as Step 1 says of
    a change's. When it exits, check the draft as Step 1 does, with `--recheck` once.

    **S4. Ask for the run:**

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <id> --for build
    ```

    `start` gives what it gives for a change (the run's reviewers, rounds, light depth, `models_at` for
    the draft's tier, `max_runs`, mode, `ui`, `base`), with `seed`, `tier`, `slug` and `spec` (true
    for a Tier 2), `question` and `preview` in the seed's form, and refusals (no draft, a Tier 2 with
    no spec draft, no base): show them and stop. Its one write is `<folder>/shown`, the hashes of the
    drafts it showed: `open-seed` refuses a draft that changed after it. Then show, naming the seed:
    the draft intent, its `serves:` and `origin:` lines each with where it came from in a comment,
    as `/sdlc:intent`'s Step 3 shows them (`serves: [O3]  # proposed from <id>: O3 (Few stops)`,
    `origin: self  # proposed from <id>` or `# inferred`); for a Tier 2 the spec draft and its
    questions; then the run, as Step 1 shows it for a change. Say that the only spend so far is the
    spec-writer's run, and that nothing exists yet but the seed folder. Then ask Step 2's question.

    **The seed's answers.** `edit the intent`: take the person's words, rewrite `<folder>/intent.md`,
    and for a Tier 2 also send the spec-writer the change, as a revision, with the words `the intent
    was edited: <their words>` (one more run, which the question says again); then run S4 again.
    `revise a requirement`: as Step 2 says, with the line in `<folder>/decisions.md`. `change the
    tier`: edit `tier:`, adding or removing the Approach; going to Tier 2 runs S3, going to Tier 1
    leaves the spec draft unused; then S4 again. The draft `intent.md` and `<folder>/decisions.md`
    are the only files this session writes before the yes, both in the seed folder, both deciding
    nothing. **A no** (a dismissed dialog, a typed no, or `no` on a Tier 1) removes the seed folder
    and nothing else; the seed stays in the register:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> --discard
    ```

    ## Step 0'''
    rep("## Step 0", SEED)

    rep("""With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
    requirement` too; with a `restart`, it sends the change back and names the archive and the round.
    """, """With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
    requirement` too; with a `restart`, it sends the change back and names the archive and the round.
    For a seed it opens the change first, its tier, what it serves and where it came from, the GitHub
    issue a yes opens with `ids_from: github`, the worktree, and a Tier 2's spec, then asks the same
    run:

    > `Open <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <O3 (Few stops)>, found here, opening its GitHub issue with this title and intent, in a new worktree and branch off <base>, write this spec (the spec-writer's draft run already spent), and run the factory on it: the builder plans and builds it, <the run, as above> (yes / edit the intent / revise a requirement / change the tier)`

    A Tier 1 seed's ends `(yes / edit the intent / change the tier / no)`; a Tier 2's leaves its no to
    a dismissed dialog or a typed no. Its answers are *The seed's answers*, above.
    """)

    rep("""an option in that order, labelled as written, `header` the skill's name, and `agent`'s `preview`
    then `start`'s `preview` with a spec draft, or `start`'s `preview` alone without one, each exactly
    as printed, as the `preview` of each yes option.""",
    """an option in that order, labelled as written, `header` the skill's name, and `agent`'s `preview`
    then `start`'s `preview` with a spec draft, or `start`'s `preview` alone without one or for a seed
    (whose own holds the intent and the spec's Requirements), each exactly as printed, as the
    `preview` of each yes option.""")

    rep("""## Step 3 — Run it

    """, """## Step 3 — Run it

    **For a seed, first open the change** the yes approved:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    ```

    It refuses, running nothing, when a draft changed after `start` showed it, or the seed is no
    longer open: show the refusal and stop. Otherwise it runs `sdlc.py new` (the worktree, the branch
    and, with GitHub numbering, the issue), writes the approved intent as the change's `intent.md`
    with its number, moves a Tier 2's spec draft into the change's `runs/` with the scaffold's
    frontmatter, and the spec-writer's run records and `decisions.md` with it, records its `closes:`,
    syncs the issue and removes the seed folder. It gives `change`, its `worktree`, `head` and the
    `issue` it opened; a failed `sync` is reported, not a stop. A stop part way is finished by running
    it again, which never runs `new` twice. From here the change is `<NNN>`, `change`'s number: carry on
    below as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s `head`
    as every `verdicts`'s `--head`, and with the yes's words, if any, written into the change's
    `decisions.md` now.

    """)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_factory_seed.py tests/test_skills.py 2>&1 | grep -E "^E |passed|failed|FAILED" | head -20
Exit: 0
Output:
    E       AssertionError: sdlc-factory:build names ['entry.md'], which no file is
    E       assert not {'entry.md'}
    E       assert (13951 < 5924)
    E        +  where 5924 = <built-in method index of str object at 0xa70948000>('--task spec')
    E        +    where <built-in method index of str object at 0xa70948000> = "# Factory build — the supervisor runs a change's agents\n\nStages 2 to 4 of the change loop, handed to the factory's ...s in its own.\n- Editing a review, verificat
    E       AssertionError: assert ('.sdlc/reports/seeds/' in '# AGENTS.md\n\nThis file provides guidance to coding agents, Claude Code included, when working with code in this\nre...  matching `LICENSE`.\n\nTests load `scripts/sdlc.py` by path
    FAILED tests/test_skills.py::test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate[sdlc-factory:build]
    FAILED tests/test_skills.py::test_build_brings_the_change_up_to_date_before_its_spec_writer
    FAILED tests/test_factory_seed.py::test_seed_commands_are_documented - Assert...
    3 failed, 531 passed in 43.57s

### Call 58

Command:
    grep -n "def test_build_brings_the_change_up_to_date_before_its_spec_writer" -A22 tests/test_skills.py; grep -n "def test_a_skill_s_side_files_are_named_by_it" -B5 -A30 tests/test_skills.py | grep -n "md\b\|re\.\|names" | head
Exit: 0
Output:
    2311-
    2312-def test_the_build_skill_handles_every_step_verdicts_names() -> None:
    2313-    """112 R14: every step `loop_state()` (in `run_state.py`, 171) can name has a bullet in the
    2314-    build skill's loop, saying what the supervisor does there: a step with none is one it has no
    2315-    move for, which is how a hand step creeps in."""
    2316-    source = (FACTORY / "scripts" / "run_state.py").read_text(encoding="utf-8")
    2317-    body = source.split("def loop_state(", 1)[1].split("\ndef ", 1)[0]
    2318-    steps = set(re.findall(r'out\["next"\](?:, [^=]+)? = "([a-z]+)"', body))
    2319-    assert {"build", "decide", "upgrade", "spec", "stop", "done"} <= steps, steps
    2320-    skill = (FACTORY / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
    2:1297-WRITTEN_ELSEWHERE = {"decision.md", "decisions.md", "conflicts.md", "entries.md", "escalations.md"}
    7:1302-    """A file beside a skill is read only where its `SKILL.md` names it, so one it never names is
    8:1303-    never read, and one it names must exist. A side file only adds to a step: the skill's gate,
    9:1304-    its commit and its `ship` stay in `SKILL.md`, where the one-WAIT test reads them."""
    12:1307-    bare = set(re.findall(r"`([a-z][a-z-]*\.md)`", text))
    14:1309-    pointed = set(re.findall(rf"skills/{skill.parent.name}/([a-z-]+\.md)", text))
    15:1310-    assert side <= named, f"{_id(skill)} never names {sorted(side - named)}"
    17:1312-    # A bare pointer left naming a side file that was renamed names nothing the repo holds
    18:1313-    # (nit 2026-11-13-2); every other `x.md` a skill cites is a file somewhere, or one it writes.
    20:1315-    assert not stale, f"{_id(skill)} names {sorted(stale)}, which no file is"

### Call 59

Command:
    grep -n '`entry.md`\|`intent.md`' plugins/factory/skills/build/SKILL.md | head; python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    start = t.index("## A seed — opened and built behind the one question")
    end = t.index("## Step 0")
    section = t[start:end]
    t = t[:start] + t[end:]
    section = section.replace("""it) is a seed: follow this section up to Step 2's question, then Step 3 from its seed paragraph.
    Anything else is a change, and this section doesn't apply: start at Step 0.""",
    """it) is a seed: follow this section instead of Steps 0 and 1, then Step 2's question, then Step 3
    from its seed paragraph. Anything else is a change, and this section doesn't apply.""")
    assert "instead of Steps 0 and 1" in section
    pointer = ("**Given a register id rather than a change**, skip Steps 0 and 1: *A seed — opened and built behind\n"
               "the one question*, after Step 1, says what runs before the question.\n\n## Step 0")
    t = t.replace("## Step 0", pointer, 1)
    i = t.index("## Step 2 — WAIT")
    t = t[:i] + section + t[i:]
    t = t.replace("`seed` writes the entry's text to `<folder>/entry.md`", "`seed` writes the entry's text to `<folder>/entry.md`")
    p.write_text(t)
    EOF
    grep -n '`entry.md`' plugins/factory/skills/build/SKILL.md; grep -n "^## " plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    102:**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read `entry.md` and
    145:leaves the spec draft unused; then S4 again. The draft `intent.md` and `<folder>/decisions.md`
    246:the run, open with the change's own words, quoted from its `intent.md`, never summarised or
    263:against `intent.md` before showing it: every `<...>` prompt replaced, requirements numbered and
    377:and, with GitHub numbering, the issue), writes the approved intent as the change's `intent.md`
    400:`intent.md` with `Edit` (`- ~~Question?~~ Resolved: ...`). Without a spec draft, run only the
    265:**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read `entry.md` and
    79:## Step 0 — The change and the run (mechanical, no confirmation needed)
    168:## Step 1 — Show it
    239:## A seed — opened and built behind the one question
    317:## Step 2 — WAIT for explicit approval
    370:## Step 3 — Run it
    640:## Step 4 — Report it ready to ship
    670:## Out of scope

### Call 60

Command:
    sed -i '' 's/as `\/sdlc:intent` drafts one: read `entry.md` and/as `\/sdlc:intent` drafts one: read `<folder>\/entry.md` and/' plugins/factory/skills/build/SKILL.md && sed -n 72,80p plugins/factory/skills/build/SKILL.md && uv run --group dev pytest -q -n 4 tests/test_factory_seed.py tests/test_skills.py 2>&1 | grep -E "^E |passed|failed|FAILED" | head -20
Exit: 0
Output:
    start read-only `Explore` and `Plan` sub-agents of its own to read the code while it plans. That
    is the trade this layer makes, and the reviewers check the build against the plan as well as the
    spec.

    **Given a register id rather than a change**, skip Steps 0 and 1: *A seed — opened and built behind
    the one question*, after Step 1, says what runs before the question.

    ## Step 0 — The change and the run (mechanical, no confirmation needed)

    E       AssertionError: assert ('.sdlc/reports/seeds/' in '# AGENTS.md\n\nThis file provides guidance to coding agents, Claude Code included, when working with code in this\nre...  matching `LICENSE`.\n\nTests load `scripts/sdlc.py` by path
    FAILED tests/test_factory_seed.py::test_seed_commands_are_documented - Assert...
    1 failed, 533 passed in 33.59s
    [This command modified 1 file you've previously read: plugins/factory/skills/build/SKILL.md. Call Read before editing.]

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("**Writes before a WAIT.** Six, each a named exception", "**Writes before a WAIT.** Seven, each a named exception")
    rep("""checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
    enters the host's issue records (`upstream_send()`). Never a stash""",
    """checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
    enters the host's issue records (`upstream_send()`). And the factory's seed path,
    `/sdlc-factory:build <register id>`, which drafts a seed's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<id>/`, which
    ignores itself, and makes no branch, worktree, issue, commit or number until `open-seed` runs
    after the yes, refusing a draft that changed since it was shown (`cmd_seed()`,
    `cmd_open_seed()`). Never a stash""")
    rep("are the three writes made with no WAIT outside the six above", "are the three writes made with no WAIT outside the seven above")
    p.write_text(t)
    EOF
    grep -n "Writes before a WAIT\|seven above" AGENTS.md docs/*.md plugins/factory/README.md README.md 2>/dev/null | head; grep -rn "Six, each\|six above\|[Ss]ix named\|six exceptions" --include=*.md . 2>/dev/null | grep -v "^./.sdlc/work\|^./.claude" | head
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 18, in <module>
      File "<stdin>", line 6, in rep
    AssertionError: are the three writes made with no WAIT outside the six above
    AGENTS.md:116:**Writes before a WAIT.** Six, each a named exception to confirm-before-writing: ship's `base` and
    (eval):22: no matches found: --include=*.md

### Call 62

Command:
    grep -n "outside the six\|six above" AGENTS.md; grep -n "made with no WAIT" -B1 -A1 AGENTS.md
Exit: 0
Output:
    249:WAIT outside the six above, since each is state like the main lock, not an artifact, and dirties

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("**Writes before a WAIT.** Six, each a named exception", "**Writes before a WAIT.** Seven, each a named exception")
    rep("""checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
    enters the host's issue records (`upstream_send()`). Never a stash""",
    """checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
    enters the host's issue records (`upstream_send()`). And the factory's seed path,
    `/sdlc-factory:build <register id>`, which drafts a seed's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<id>/`, which
    ignores itself, and makes no branch, worktree, issue, commit or number until `open-seed` runs
    after the yes, refusing a draft that changed since it was shown (`cmd_seed()`,
    `cmd_open_seed()`). Never a stash""")
    rep("WAIT outside the six above", "WAIT outside the seven above")
    p.write_text(t)
    EOF
    sed -n 114,135p AGENTS.md
Exit: 0
Output:
    **Writes before a WAIT.** Seven, each a named exception to confirm-before-writing: ship's `base` and
    `resolve`, which move only the change's own branch and print the undo; the factory's `fresh`, which
    is those two, run through `sdlc.py` by its build and spec skills before the spec-writer drafts, and
    leaves the worktree as it found it on a conflict; ship's `findings.md`, which decides nothing; the
    factory's `cases` (and `cases --skip`), which writes the same `Skill evals:` line of it before
    `land`'s WAIT, so the yes approves a failed case it has seen (`cmd_cases()`); and `/sdlc:bug`'s
    input file for a bug in the plugin, `UPSTREAM_INPUT` in the git common dir, which `upstream
    --render` turns into the exact body the WAIT shows, and which decides nothing and dirties no
    checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
    enters the host's issue records (`upstream_send()`). And the factory's seed path,
    `/sdlc-factory:build <register id>`, which drafts a seed's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<id>/`, which
    ignores itself, and makes no branch, worktree, issue, commit or number until `open-seed` runs
    after the yes, refusing a draft that changed since it was shown (`cmd_seed()`,
    `cmd_open_seed()`). Never a stash (the stack is shared across
    worktrees), and never a merge of `main` into the branch, which close would put on `main`'s
    first-parent line, where `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.

    **Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Every
    git step is one git refuses when something would be lost, and a rerun resumes where a failed

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text()
    old = """`cmd_open_seed()`). Never a stash (the stack is shared across
    worktrees), and never a merge of `main` into the branch, which close would put on `main`'s
    first-parent line, where `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`."""
    new = """`cmd_open_seed()`). Never a stash (the stack is shared across worktrees), and never a merge of
    `main` into the branch, which close would put on `main`'s first-parent line, where
    `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`."""
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    grep -n "^## \|^### \|^- \`\|^| \`" plugins/factory/README.md | head -80
Exit: 0
Output:
    347:## Decisions that are yours
    383:## The agents
    387:| `spec-writer` | drafts `spec.md`, filed in `runs/` for you to approve, copied after your yes | no |
    388:| `builder` | writes `plan.md` and the code, test first, in slices; reworks | yes |
    389:| `reviewer-code` | correctness against the spec, contract, readability, cost | no |
    390:| `reviewer-security` | trust boundaries, injection, authz, secrets, dependencies | no |
    391:| `reviewer-test` | every requirement proven by a test that can fail; reads `checks.md`, never runs it | no |
    392:| `reviewer-behaviour` | runs the spec's end-to-end path on a gated build; reads `checks.md`, never runs it | no |
    393:| `reviewer-ui` | how the change looks: theme fit, spacing, contrast, overflow at phone width, from screenshots | no |
    394:| `reviewer-ux` | how it works for a person: the task, empty, loading and error states, labels, reach | no |
    395:| `reviewer-docs` | whether the docs still tell the truth after the diff, on sonnet; joins on its own when the diff could make a doc false | no |
    396:| `arbiter` | keeps or drops each requested change, checked against the code | no |
    397:| `resolver` | resolves a landing train's conflicted files, keeping every change's intent | only those files |
    398:| `approver` | READY or ESCALATE, for the person at ship | no |
    434:## What it leaves in the change's folder
    513:## Configuration: `.sdlc/factory.toml`
    616:## Autopilot
    709:### Why these defaults
    736:## Mechanism
    781:## License

### Call 65

Command:
    sed -n 16,60p plugins/factory/README.md; sed -n 434,470p plugins/factory/README.md; sed -n 736,781p plugins/factory/README.md
Exit: 0
Output:
    approver's judgement of changed checks, `agent --task land-checks`); for the eval and the review, which bugs escaped and through which diff
    (`escapes`), the slice of code to look at (`slice`), a report folder (`report-dir`) and the eval's
    scores (`score`). It never imports `sdlc.py`: installed from the marketplace, each plugin is cached
    on its own, so it reads the register and the `Close` commits' trailers with copies of `sdlc.py`'s
    parsing, pinned by tests. For `fresh`, `upgrade`, landing and autopilot (`new`, `status --json`,
    `config`) alone it runs the `sdlc.py` of its own version, beside it (`sdlc-path`: the clone's, or
    the cache's), so ship, base, upgrade, new and close have one implementation; another version is
    refused.

    Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
    `scripts/autopilot.py`, loaded and bound the same way, so `[review] sensitive` can name it too.

    The landing's own code (`land`, `land-check`, `train`, `resolve` and `land-verdicts`, the one place
    the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    binds to a live view of its own names; its docstring says where the line between the two falls.
    It is apart so a repo's `[review] sensitive` can name it, as this one's does, without naming the
    whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`
    needn't be.

    ## License

### Call 66

Command:
    grep -n "^## What it leaves" -A60 plugins/factory/README.md | sed -n 40,62p
Exit: 0
Output:
    475-                                retrospective counts that landing's runs as waste, and its
    476-                                ejections and stops as overrides; a row that can't be written
    477-                                is a problem in the eject's or stop's output, never a refusal
    478-  runs/stopped.md               while the run is stopped: STOPPED: ship, mend or rerun, the NEXT:
    479-                                step in a few words, a longer sentence saying why, each
    480-                                - PROBLEM: as verdicts worded it, and, for a run that had
    481-                                stopped early, its - STUCK: and - UNTESTABLE: lines; removed by
    482-                                the first reading that finds the cause gone
    483-  runs/step.md                  the step the supervisor's last reading named, for the board's
    484-                                track, the depth it reviews at (DEPTH: full or light), and
    485-                                - STUCK: and - UNTESTABLE: lines when the run stopped early;
    486-                                STEP: mend and its ROLE: while agent --task mend runs
    487-```
    488-
    489-**What a run cost, while it runs.** Every agent run's result reports its cost and tokens, and
    490-`factory.py agent` keeps those figures in `runs/costs.jsonl`: numbers and names only, never a
    491-prompt or a reply. The hand-back to `stage: test` and `factory.py ready` give each change's total,
    492-split by role and by model, so you can see where the spend goes before you ship and tune
    493-`[models]` or `rounds` from it. It is the API-equivalent figure Claude Code reports; on a
    494-subscription it shows where the spend went, not a bill. A resumed builder's session reports its

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep("""groups separated by `;`) always does the same, and its report gives each change's
    `/sdlc-factory:build NNN`.
    """, """groups separated by `;`) always does the same, and its report gives each change's
    `/sdlc-factory:build NNN`.

    Or skip `/sdlc:intent`: `/sdlc-factory:build <register id>` opens a seed and builds it behind the
    supervisor's one question. `seed` prepares a private folder for it, `.sdlc/reports/seeds/<id>/`,
    which ignores itself; the supervisor drafts the intent there, as `/sdlc:intent` would, the
    spec-writer drafts a Tier 2's spec there, and `start <id> --for build` asks one question showing
    the intent (its tier, `serves:` and `origin:`), the spec and the run. Nothing is created, filed or
    committed before the yes: then `open-seed` makes the change through `sdlc.py new` (its worktree,
    branch and issue), writes the intent and the spec draft as they were shown, with the number
    filled, and the run starts. A no removes the folder (`seed <id> --discard`) and leaves the seed in
    the register. A batch, or a repo that names a `commands.worktree_setup`, goes through
    `/sdlc:intent`.
    """)
    rep("""                                STEP: mend and its ROLE: while agent --task mend runs
    ```
    """, """                                STEP: mend and its ROLE: while agent --task mend runs
    ```

    Before a seed's yes, its drafts live in the main checkout, never in a change's folder, ignored by
    git, and `open-seed` moves what the change keeps into it:

    ```
    .sdlc/reports/seeds/<id>/
      entry.md                      the register entry, as seed read it
      intent.md                     the supervisor's draft intent, NNN for its number
      decisions.md                  - [x] R<n> (person, revise): lines, the words of a revision
      spec.md                       the spec template's scaffold, NNN kept, which the spec-writer fills
      runs/spec-draft.md            the spec-writer's draft; moved into the change's runs/ with the
                                    change's spec.md frontmatter and its number
      runs/spec-questions.md        its questions; runs/spec-writer.sessions and runs/costs.jsonl,
                                    its session and figures; each moved into the change as it is
      shown                         the hashes of the drafts start showed, which open-seed checks
      opened                        the change open-seed made, written as soon as new made it, so a
                                    rerun finishes the opening and never runs new twice
    ```
    """)
    rep("""the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); each agent""",
    """the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); a seed's private
    draft folder before its yes (`seed`, and `seed --discard`), and the change opened from it after
    (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent""")
    rep("""parsing, pinned by tests. For `fresh`, `upgrade`, landing and autopilot (`new`, `status --json`,
    `config`) alone it runs""", """parsing, pinned by tests. For `fresh`, `upgrade`, landing, the seed path (`config`, `status
    --json`, `new` and `sync`) and autopilot (`new`, `status --json`, `config`) alone it runs""")
    p.write_text(t)
    EOF
    grep -n "sdlc-factory:build\|factory.py" docs/PROCESS.md | head -20
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 47, in <module>
      File "<stdin>", line 6, in rep
    AssertionError: the change brought up to the base before a run (`fresh`, through `sdlc
    6:skill, the `sdlc.py` (or `factory.py`) commands the skill runs, what it checks, and what it writes.
    36:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, agent, gate, verdicts, carry, decisions, stage<br/>builder, reviewers, arbiter and approver in rounds"]
    37:  fbuild --> wfbuild["WAIT: /sdlc-factory:build"]

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep("""groups separated by `;`) always does the same, and its report gives each change's
    `/sdlc-factory:build NNN`.
    """, """groups separated by `;`) always does the same, and its report gives each change's
    `/sdlc-factory:build NNN`.

    Or skip `/sdlc:intent`: `/sdlc-factory:build <register id>` opens a seed and builds it behind the
    supervisor's one question. `seed` prepares a private folder for it, `.sdlc/reports/seeds/<id>/`,
    which ignores itself; the supervisor drafts the intent there, as `/sdlc:intent` would, the
    spec-writer drafts a Tier 2's spec there, and `start <id> --for build` asks one question showing
    the intent (its tier, `serves:` and `origin:`), the spec and the run. Nothing is created, filed or
    committed before the yes: then `open-seed` makes the change through `sdlc.py new` (its worktree,
    branch and issue), writes the intent and the spec draft as they were shown, with the number
    filled, and the run starts. A no removes the folder (`seed <id> --discard`) and leaves the seed in
    the register. A batch, or a repo that names a `commands.worktree_setup`, goes through
    `/sdlc:intent`.
    """)
    rep("""                                STEP: mend and its ROLE: while agent --task mend runs
    ```
    """, """                                STEP: mend and its ROLE: while agent --task mend runs
    ```

    Before a seed's yes, its drafts live in the main checkout, never in a change's folder, ignored by
    git, and `open-seed` moves what the change keeps into it:

    ```
    .sdlc/reports/seeds/<id>/
      entry.md                      the register entry, as seed read it
      intent.md                     the supervisor's draft intent, NNN for its number
      decisions.md                  - [x] R<n> (person, revise): lines, the words of a revision
      spec.md                       the spec template's scaffold, NNN kept, which the spec-writer fills
      runs/spec-draft.md            the spec-writer's draft; moved into the change's runs/ with the
                                    change's spec.md frontmatter and its number
      runs/spec-questions.md        its questions; runs/spec-writer.sessions and runs/costs.jsonl,
                                    its session and figures; each moved into the change as it is
      shown                         the hashes of the drafts start showed, which open-seed checks
      opened                        the change open-seed made, written as soon as new made it, so a
                                    rerun finishes the opening and never runs new twice
    ```
    """)
    rep("""`resolve`); each agent
    session""", """`resolve`); a seed's private draft
    folder before its yes (`seed`, and `seed --discard`), and the change opened from it after
    (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session""")
    rep("""parsing, pinned by tests. For `fresh`, `upgrade`, landing and autopilot (`new`, `status --json`,
    `config`) alone it runs""", """parsing, pinned by tests. For `fresh`, `upgrade`, landing, the seed path (`config`, `status
    --json`, `new` and `sync`) and autopilot (`new`, `status --json`, `config`) alone it runs""")
    p.write_text(t)
    p = Path("docs/PROCESS.md")
    t = p.read_text()
    old = 'fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, agent, gate, verdicts, carry, decisions, stage<br/>'
    assert old in t
    t = t.replace(old, 'fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage<br/>')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_factory_seed.py tests/test_feature_map.py tests/test_skills.py tests/test_prompts.py tests/test_factory_docs.py tests/test_surface.py tests/test_registry.py tests/test_modules.py tests/test_nothing_local.py 2>&1 | grep -E "^E |passed|failed|FAILED" | head -20
Exit: 0
Output:
    750 passed in 57.39s

### Call 69

Command:
    grep -n "fresh\|write-spec" docs/FEATURES.md | head; grep -n "def test" tests/test_feature_map.py | head
Exit: 0
Output:
    68:- **`drift`**: what a newer plugin changed in a doc setup copied, told apart from what the host changed, so setup can propose a refresh. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`.
    89:- **`/sdlc:setup`**: sets a repo up for the plugin, or refreshes what an update changed under it. Specified: `skills/setup/SKILL.md`. Depends on: `drift`, `process doc`.
    79:def test_every_fixed_term_has_an_entry() -> None:
    89:def test_the_feature_map_points_at_real_things() -> None:
    110:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    126:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    141:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    150:def test_every_vocabulary_term_has_an_entry() -> None:
    279:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    313:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    334:def test_agents_md_fits_100_columns() -> None:

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep("""    uv run --script factory.py start 008 --for build
    """, """    uv run --script factory.py start 008 --for build
        uv run --script factory.py seed 2026-12-04-34
        uv run --script factory.py start 2026-12-04-34 --for build
        uv run --script factory.py open-seed 2026-12-04-34
    """)
    rep("""`agent` the reply an agent session returned (a spec draft to `runs/spec-draft.md` and its
    questions to `runs/spec-questions.md`, never to `spec.md`), and its id and figures under `runs/`.
    """, """`agent` the reply an agent session returned (a spec draft to `runs/spec-draft.md` and its
    questions to `runs/spec-questions.md`, never to `spec.md`), and its id and figures under `runs/`.
    A seed's commands write only its private folder, `.sdlc/reports/seeds/<id>/`, before the yes:
    `seed` its `entry.md` (`--discard` removes the folder), `agent <id> --task spec` the scaffold
    `spec.md` and the spec-writer's run under `runs/`, and `start <id> --for build` the hashes of what
    it showed, `shown`; after the yes, `open-seed` runs `sdlc.py new` and `sync`, writes the change's
    `intent.md` and `runs/spec-draft.md`, moves the run's records into its folder and removes the
    seed's (261).
    """)
    rep('''    "config", "start", "fresh", "verdicts",''', '''    "config", "start", "seed", "open-seed", "fresh", "verdicts",''')
    p.write_text(t)
    EOF
    sed -n '/^HELP_ORDER = (/,/fmt: skip/p' plugins/factory/scripts/factory.py; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py; uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py
Exit: 1
Output:
    450 +     ):
    451 |         assert part in preview, part  # fmt: skip
    --------------------------------------------------------------------------------
    548 |     assert (meta["idea"], meta["closes"], meta["serves"], meta["origin"]) == (
        -         FILED, "[12, 15]", "none", "self"
    549 +         FILED,
    550 +         "[12, 15]",
    551 +         "none",
    552 +         "self",
    553 |     )
    --------------------------------------------------------------------------------
    640 |     monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
        -     monkeypatch.setattr(factory.shutil, "rmtree", lambda p, *a, **k: order.append("rm") or real_rm(p))
    641 +     monkeypatch.setattr(
    642 +         factory.shutil, "rmtree", lambda p, *a, **k: order.append("rm") or real_rm(p)
    643 +     )
    644 |     code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
        |

    2 files would be reformatted, 1 file already formatted

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''HELP_ORDER = (
        "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry", "defuse", "snapshot",
        "gate", "check", "park", "shots", "write-spec", "stage", "restart", "upgrade", "move",'''
    new = '''HELP_ORDER = (
        "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry",
        "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "restart",
        "upgrade", "move",'''
    assert old in t
    p.write_text(t.replace(old, new))
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    old = '''    "# 012 — Keep reopened drafts\\n\\n## Problem\\n\\n<what is wrong>\\n\\n## Outcome\\n\\n<what is true>\\n"
    )'''
    new = '''    "# 012 — Keep reopened drafts\\n\\n## Problem\\n\\n<what is wrong>\\n\\n"
        "## Outcome\\n\\n<what is true>\\n"
    )'''
    assert old in t, "scaffold"
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev ruff check --fix -q plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py; uv run --group dev ruff format -q plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py 2>&1 | tail -2; uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py 2>&1 | tail -1
Exit: 0
Output:
        |                                                                                                     ^^^^^
    425 |     assert (out["seed"], out["tier"], out["slug"], out["spec"]) == (IDEA, 2, "keep-drafts", True)
    426 |     for key in ("reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui", "base"):
        |

    E501 Line too long (102 > 100)
       --> tests/test_factory_seed.py:622:101
        |
    621 |     monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    622 |     monkeypatch.setattr(factory.shutil, "rmtree", lambda p, *a, **k: order.append("rm") or real_rm(p))
        |                                                                                                     ^^
    623 |     code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    624 |     assert code == 0, out
        |

    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    3 files already formatted
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_factory_seed.py. Call Read before editing.]

### Call 72

Command:
    uv run --group dev pytest -q -n 8 tests/test_factory_seed.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_factory_ui.py tests/test_factory_park.py tests/test_autopilot.py tests/test_skills.py tests/test_prompts.py tests/test_windows.py tests/test_modules.py tests/test_registry.py tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 97%]
    ...............................                                          [100%]
    1471 passed in 119.40s (0:01:59)

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/261-build-from-a-seed/plan.md")
    t = p.read_text()
    old = "## Rollback"
    new = """## Where the build departed from this plan

    - The skill's seed section sits after Step 1, not before Step 0, with a pointer above Step 0:
      `test_build_brings_the_change_up_to_date_before_its_spec_writer` wants `fresh <NNN>` before the
      skill's first `--task spec`, and the section still precedes the one WAIT, as R14's test needs.
    - `seed_question()` adds `, and run the factory on it: the builder plans and builds it` before
      `run_clauses()`, so the question says the yes starts a build (raised as a default decision).
    - `_reports()`'s `.sdlc/reports/.gitignore` is the one file the seed path writes outside the
      seed's folder, on a host's first use; the R1 test excepts it by name (raised as a default).
    - `opened` holds the issue `new` opened on a second line, so a rerun still reports it.

    ## Rollback"""
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 74

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 261
Exit: 1
Output:
        @pytest.mark.portable
        def test_no_test_takes_a_fixture_it_never_uses() -> None:
            found = [
                f"{path.name}: {each}"
                for path in sorted(TESTS.glob("test_*.py"))
                for each in unused_fixtures(path.read_text(encoding="utf-8"))
            ]
    >       assert found == [], "drop the argument:\n" + "\n".join(found)
    E       AssertionError: drop the argument:
    E         test_factory_seed.py: test_agent_takes_a_seed_only_for_the_spec: capsys
    E       assert ['test_factor...spec: capsys'] == []
    E
    E         Left contains one more item: 'test_factory_seed.py: test_agent_takes_a_seed_only_for_the_spec: capsys'
    E         Use -v to get more diff

    tests/test_suite_shape.py:55: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    1 failed, 4440 passed, 30 skipped in 363.32s (0:06:03)

### Call 75

Command:
    sed -i '' 's/def test_agent_takes_a_seed_only_for_the_spec(tmp_path, capsys, monkeypatch)/def test_agent_takes_a_seed_only_for_the_spec(tmp_path, monkeypatch)/' tests/test_factory_seed.py && grep -n "def test_agent_takes_a_seed_only_for_the_spec" tests/test_factory_seed.py
Exit: 0
Output:
    332:def test_agent_takes_a_seed_only_for_the_spec(tmp_path, monkeypatch) -> None:
    [This command modified 1 file you've previously read: tests/test_factory_seed.py. Call Read before editing.]

### Call 76

Command:
    uv run --group dev pytest -q -n 4 tests/test_suite_shape.py tests/test_factory_seed.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ................................                                         [100%]
    32 passed in 60.18s (0:01:00)

### Call 77

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 78

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

### Call 79

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M docs/PROCESS.md
     M plugins/factory/README.md
     M plugins/factory/prompts/spec.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_prompts.py
    ?? .sdlc/work/261-build-from-a-seed/
    ?? tests/prompts/spec-seed.txt
    ?? tests/test_factory_seed.py
    b34d2ff File 2026-12-04-34

## Run 2

Session: 4fb9a9ec-4bbc-4c44-96fa-ec99e34e0f9a
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q -n 8 tests/test_factory_seed.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_factory_ui.py tests/test_factory_park.py tests/test_autopilot.py tests/test_skills.py tests/test_prompts.py tests/test_windows.py tests/test_modules.py tests/test_registry.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 19%]
    ........................................................................ [ 24%]
    ........................................................................ [ 29%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ........................................................................ [ 44%]
    ........................................................................ [ 48%]
    ........................................................................ [ 53%]
    ........................................................................ [ 58%]
    ........................................................................ [ 63%]
    ........................................................................ [ 68%]
    ........................................................................ [ 73%]
    ........................................................................ [ 78%]
    ........................................................................ [ 83%]
    ........................................................................ [ 88%]
    ........................................................................ [ 92%]
    ........................................................................ [ 97%]
    ...............................                                          [100%]
    1471 passed in 165.57s (0:02:45)

