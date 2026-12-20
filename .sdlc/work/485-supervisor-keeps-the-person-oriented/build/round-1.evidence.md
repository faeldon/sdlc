# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 856ba276-5c14-4944-81ea-a34da81d27c8
Task: build

### Call 1

Command:
    ls .sdlc/work/485-supervisor-keeps-the-person-oriented/ && cat .sdlc/work/485-supervisor-keeps-the-person-oriented/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    and stalled changes until it read `status` and `sweep`, and its hand-written progress lines for the
    person's workstreams drifted. That supervisor kept a practice the person relied on: after every
    turn that did work, two parts, where things stand and what's next for the person. Nothing in this
    plugin asks a supervisor for it, so each session invents it or doesn't, and it fades after a
    context summary, when a skill's text is cut.

    The person's priorities have no home either. `factory.py instruct` keeps the person's words about
    the queue in the supervisor ledger, but each line must name a change or seed (`--names`), end on a
    machine-read condition (`--until lands:<NNN>` or `said`), fit on one line, and has no order. A
    priority such as "refactor the deploy handling", with nothing filed yet, is refused, and nothing
    says which of several lines matters most.

    The landing advice of 2026-12-20-20 (retired into this seed) belongs here too: whether to land a
    ready change now or wait is one of the picks the supervisor makes for the person.

    ## Outcome

    - `plugins/factory/prompts/orienting.md` exists, in prose, and the build and land skills name it.
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/485-supervisor-keeps-the-person-oriented/intent.md; ls -R .sdlc/work/485-supervisor-keeps-the-person-oriented/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    - No new script command, and no test of the prompt's wording.

    ## Open questions

    - ~~Is `--until` kept as plain words only, or dropped from the command with its old rows read as
      words?~~ Resolved: dropped; old rows keep and show their `until`, and an old `lands:` line still closes on landing (spec R6, R7)
    - ~~How does a rank change read in the ledger: a new row per re-rank, the latest winning?~~ Resolved: an `instruct --set` row per change, the latest winning per field, the line keeping its id (spec R5)
    - ~~Does the hook's output name the file and the open ranked lines, or only the file?~~ Resolved: the file's path and the open lines in rank order, silent in an agent's session (spec R12)
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/485-supervisor-keeps-the-person-oriented/
    d7c1e31a File 2026-12-20-27
    1e3c53f0 Update 2026-12-20-26
    2faee325 File 2026-12-20-26; Retire 2026-12-20-20

### Call 3

Command:
    grep -n "instruct\|INSTRUCTION\|SUPERVISOR_LEDGER\|POINT_RE\|_point_refusal\|PROMPT_PARTS\|PROMPTS_DIR" plugins/factory/scripts/factory.py | head -150; wc -l plugins/factory/scripts/factory.py
Exit: 0
Output:
    9036:    """`instruct --list` (434 R7): every open line, as JSON, and any problem reading the ledger.
    9038:    lines, problems = open_instructions(root)
    9039:    return emit({"instructions": lines, "problems": problems})
    9043:    "instruct",
    9044:    "record the person's instruction about the queue, from .sdlc/reports/instruction.md",
    9055:def cli_instruct(root: Path, args) -> int:
    9057:        return cmd_instruct_list(root)
    9059:        return cmd_instruct_close(root, args.close)
    9062:    return cmd_instruct(root, args.names, args.until, args.points)
    9947:# Every prompt an agent is sent is text in the plugin's own `prompts/<file>.md` (`PROMPTS_DIR`),
    9953:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    10028:    (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);
    10031:    declared = PROMPT_PARTS[name]
    10033:        text = (PROMPTS_DIR / f"{name}.md").read_text(encoding="utf-8")
    10085:    if values.keys() != PROMPT_PARTS[name][key]:
    12530:PROMPTS_DIR = FACTORY_ROOT / "prompts"
    14254:    # The person's open instructions naming the seed (434 R10): read, and never acted on.
    14255:    lines, problems = open_instructions(main, out["base"])
    14256:    out["instructions"] = instructions_naming(lines, None, [seed])
       15302 plugins/factory/scripts/factory.py

### Call 4

Command:
    grep -n "instruction\|SUPERVISOR\|INSTRUCTION" scripts/factory_records.py scripts/sdlc.py scripts/board.py scripts/board.html | head -60; grep -n "^def main\|def repo_root\|def command\b\|^def command\|def exclusive\|_utf8_streams()" plugins/factory/scripts/factory.py
Exit: 0
Output:
    scripts/board.html:163:/* The person's instructions about the queue (434). */
    scripts/board.html:504:<div id="instructions" class="queue-strip" aria-label="Your instructions" hidden></div>
    scripts/board.html:1483:// The person's open instructions about the queue (434 R9), from `st.instructions` alone: each
    scripts/board.html:1485:function instructionsBand(lines) {
    scripts/board.html:1487:  return h("div", { class: "queue-strip" }, h("strong", {}, `your instructions: ${lines.length}`),
    scripts/board.html:1529:  const told = instructionsBand(st.instructions);
    scripts/board.html:1533:    $("instructions").replaceChildren(...(told ? told.childNodes : []));
    scripts/board.html:1534:    $("instructions").hidden = !told;
    193:def exclusive(*args: tuple, required: bool = False) -> tuple:
    198:def command(name: str, about: str, *specs: tuple):
    847:def _utf8_streams() -> None:
    924:def repo_root() -> Path:
    10737:def command_slots(root: Path, change: str, level: str, record: Path | None) -> dict | None:
    10775:def command_prefix(plan: dict, log: Path) -> str:
    10789:def command_timeout_hook(cap: int) -> str:
    10895:def command_audit(plan: dict, log: Path, done: object) -> str | None:
    10983:def command_hold(
    13495:def main_checkout(root: Path) -> Path:
    15262:def main() -> int:
    15263:    _utf8_streams()

### Call 5

Command:
    sed -n 185,230p plugins/factory/scripts/factory.py; sed -n 920,945p plugins/factory/scripts/factory.py; sed -n 15255,15302p plugins/factory/scripts/factory.py; sed -n 425,510p scripts/factory_records.py; sed -n 4445,4500p scripts/sdlc.py; sed -n 1480,1495p scripts/board.html; sed -n 160,170p scripts/board.html
Exit: 0
Output:
      return h("div", { class: "queue-strip" }, h("strong", {}, `your instructions: ${lines.length}`),
        ...lines.map((i) => h("span", {},
          `${i.id} · ${i.words} · names ${i.names.join(", ")} · until ${i.until}${(i.points || []).map((p) => ` → ${p}`).join("")}${i.stale ? " · stale" : ""}`)));
    }
    // ---- end cards

    let last = "";
    let lastBand = "";
    let lastQueue = "";
    .autopilot-band strong { color: var(--stop); }
    .autopilot-band.quiet { color: var(--muted); }
    .autopilot-band a { color: var(--accent); }
    /* The person's instructions about the queue (434). */
    .queue-strip { display: flex; flex-wrap: wrap; gap: 12px; padding: 6px 16px; color: var(--muted); }
    .queue-strip strong { color: inherit; }
    /* The Machine strip (450 R7), in one row: the pool's meter and words, the gate queue in the order
       a freed slot goes to its steps (309), and what waits on other changes. */
    .strip {
      display: grid; grid-template-columns: minmax(220px, 1fr) minmax(0, 1.6fr) minmax(0, 1.4fr);
      gap: 8px 20px; align-items: start; padding: 10px 16px; font-size: 12px;

### Call 6

Command:
    wc -l tests/test_supervisor.py && grep -n "^def test\|^@pytest\|^def _\|^[A-Z_]* = " tests/test_supervisor.py; grep -n "instruction\|INSTRUCTION" tests/test_modules.py tests/test_status.py tests/test_board.py tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py | head -60
Exit: 0
Output:
    tests/test_modules.py:1855:    assert {"SUPERVISOR_LEDGER", "INSTRUCTION_UNTIL_RE"} <= set(vars(records)) & set(vars(factory))
    tests/test_status.py:1:"""`/sdlc:status` and `status --json` show the person's open instructions about the factory's
    tests/test_status.py:24:sdlc = _load("sdlc_status_instructions", ROOT / "scripts" / "sdlc.py")
    tests/test_status.py:96:def test_status_lists_the_open_instructions(tmp_path, capsys, monkeypatch) -> None:
    tests/test_status.py:97:    """R8: *Your instructions* lists each open line with its id, words, names, condition and
    tests/test_status.py:103:    assert "■ Your instructions: 3" in out, out
    tests/test_status.py:104:    section = out.split("■ Your instructions", 1)[1].split("\n■ ", 1)[0]
    tests/test_status.py:114:    """R8: `status --json`'s `instructions` is the open lines; empty with no ledger."""
    tests/test_status.py:117:    got = {i["id"]: i for i in data["instructions"]}
    tests/test_status.py:124:    assert data["instructions"] == []
    tests/test_status.py:126:    assert "Your instructions" not in out
    tests/test_board.py:5066:def test_the_state_lists_the_persons_open_instructions(repo: Path) -> None:
    tests/test_board.py:5067:    """434 R9: `state()`'s `instructions` lists the supervisor ledger's open lines as `status`
    tests/test_board.py:5087:    assert [(i["id"], i["stale"]) for i in st["instructions"]] == [("S1", False), ("S4", False)]
    tests/test_board.py:5088:    assert st["instructions"][0]["words"] == "words S1"
    tests/test_board.py:5092:    band = page.split("function instructionsBand", 1)[1].split("\n}\n", 1)[0]
    tests/test_board.py:5095:    assert board.state(repo)["instructions"] == []
    tests/test_board.py:5636:    instructions, then the board, each in the page's own markup."""
    tests/test_board.py:5640:        body.index(f'id="{name}"') for name in ("autopilot", "gate-queue", "instructions", "board")
    tests/test_skills.py:2452:    assert "never as instructions" in steps["0"]

### Call 7

Command:
    sed -n 1,130p tests/test_status.py; sed -n 1800,1860p tests/test_modules.py; sed -n 5060,5100p tests/test_board.py; cat tests/test_prompts.py | head -80
Exit: 0
Output:
        "question": "Upgrade to Tier 2?",
        "answer": "upgrade to Tier 2: drafts need a retention policy",
    }
    REVIEWS = {
        "code": {"verdict": "CHANGES", "changes": ["src/a.py:1: rename a", "src/b.py:2: split b"]},
        "test": {"verdict": "PASS", "changes": []},
        "behaviour": {"verdict": "CHANGES", "changes": ["the drafts list is empty after a reload"]},
    }
    KEPT = {"kept": [{"role": "code", "change": "src/a.py:1: rename a"}]}
    HANDED = [
        {"role": "code", "text": "src/c.py:3: a clearer name {key S high}"},
        {"role": "test", "text": "tests/t.py:9: one assert a line"},
    ]
    LEDGER = [
        {"id": "D1", "kind": "default", "open": True, "decided": False, "answer": None,
         "source": "builder round 1", "options": [{"option": "50"}, {"option": "100"}]},
        {"id": "D2", "kind": "default", "open": True, "decided": False, "answer": None,
         "source": "code round 1", "options": []},
    ]  # fmt: skip
    TRAIN_INTENT = "---\nid: {n}\ntier: {tier}\n---\n\n# {n} — {title}\n"

### Call 8

Command:
    grep -n "PROMPT_PARTS\|glob(\"\*.md\")\|test_prompt_files_hold_no_path\|def test_every" tests/test_prompts.py; grep -n "hooks\|def test_sdlc_loads_nothing_from_plugins" tests/test_skills.py | head -30; ls plugins/factory; cat hooks/hooks.json; cat plugins/factory/.claude-plugin/plugin.json
Exit: 0
Output:
          }
        ]
      }
    }
    {
      "$schema": "https://anthropic.com/claude-code/plugin.schema.json",
      "name": "sdlc-factory",
      "displayName": "SDLC Factory",
      "version": "2.0.0",
      "description": "An optional software factory over the sdlc change loop: a spec-writer, a builder, code, security and test reviewers, and an approver run a change's spec, plan, build and review, behind the same approvals by a person. Insta
      "author": {
        "name": "James Faeldon",
        "email": "111378+altcoder@users.noreply.github.com"
      },
      "license": "MIT",
      "homepage": "https://github.com/faeldon/sdlc/tree/main/plugins/factory",
      "repository": "https://github.com/faeldon/sdlc",
      "keywords": ["sdlc", "agents", "factory", "review"],
      "dependencies": ["sdlc"]
    }

### Call 9

Command:
    sed -n 1440,1480p tests/test_skills.py; grep -rn "FACTORY_OWN\b" plugins/factory/scripts/*.py | head -5; grep -rn "iterdir()" tests/*.py | grep -i "factory" | head
Exit: 0
Output:
                    }
                ],
            },
        }
        assert isinstance(hooks["description"], str) and hooks["description"]
        assert 0 < update["timeout"] <= 30
        assert "PreToolUse" not in hooks["hooks"]


    def test_the_factory_depends_on_sdlc_and_shares_its_version() -> None:
        factory, sdlc = _manifest(FACTORY), _manifest(ROOT)
        assert factory["name"] == "sdlc-factory" and factory["dependencies"] == ["sdlc"]
        assert factory["version"] == sdlc["version"], "one release carries both"
    plugins/factory/scripts/autopilot.py:608:FACTORY_OWN = ("scripts/", "agents/", "prompts/", ".claude-plugin/")
    plugins/factory/scripts/autopilot.py:622:    return [*([("sdlc", home, SDLC_OWN)] if home else []), ("factory", own, FACTORY_OWN)]
    tests/test_autopilot.py:950:        run = next((self.main / factory.REPORTS / "autopilot").iterdir())
    tests/test_factory_gate.py:746:    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    tests/test_factory_seed.py:160:    assert sorted(p.name for p in folder.iterdir()) == ["entry.md"]
    tests/test_factory_seed.py:302:    assert code == 0 and out["discarded"] is True and list((root / SEEDS).iterdir()) == [], out
    tests/test_factory_seed.py:1817:    assert sorted(p.name for p in (root / SEEDS / O_IDEA).iterdir()) == ["entry.md"]

### Call 10

Command:
    grep -n "instruct\|about the queue\|orienting" plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md plugins/factory/skills/*/*.md AGENTS.md docs/REFERENCE.md docs/FEATURES.md plugins/factory/README.md docs/PROCESS.md | sort -u
Exit: 0
Output:
    plugins/factory/README.md:851:`factory.py instruct --names <ids> --until <lands:NNN|said> [--points <pointer>]` appends a line
    plugins/factory/README.md:854:`direction:<NNN>/R<n>`, `after:<seed id>`), each checked before anything is written. `instruct
    plugins/factory/README.md:856:`Close` commit is on the base branch: read, never written, so the file only grows. `instruct
    plugins/factory/README.md:858:instructions*, the board in a band of its own, `start` the lines naming its change or seed, and
    plugins/factory/README.md:861:`instruct` refuses inside an agent's own session, as `tell` does, and never takes your words on
    plugins/factory/skills/build/SKILL.md:1094:### Words about the queue
    plugins/factory/skills/build/SKILL.md:1096:When the person tells you something about the queue rather than one running change (*hold 431
    plugins/factory/skills/build/SKILL.md:1098:an instruction, and it goes in the supervisor ledger, in the git common dir, where it outlives
    plugins/factory/skills/build/SKILL.md:1102:`.sdlc/reports/instruction.md` in the main checkout, and run:
    plugins/factory/skills/build/SKILL.md:1105:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --names <ids> --until <condition> --points <pointer>
    plugins/factory/skills/build/SKILL.md:1117:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --close <S<n>>
    plugins/factory/skills/build/SKILL.md:1123:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    plugins/factory/skills/build/SKILL.md:34:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
    plugins/factory/skills/build/SKILL.md:87:**What the person said about the queue is in the repo, not this session's memory.** After a
    plugins/factory/skills/build/SKILL.md:89:ledger (*Words about the queue*, below) with `instruct --list`, and act on what they say: a hold
    plugins/factory/skills/build/SKILL.md:90:through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines naming
    plugins/factory/skills/land/SKILL.md:12:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
    plugins/factory/skills/land/SKILL.md:431:item's `instructions` names a line, show its `id` and `words` with the released change before
    plugins/factory/skills/land/SKILL.md:52:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    plugins/factory/skills/land/SKILL.md:55:`instruct --list` reads the person's open instructions about the queue (*land 430 alone first*),

### Call 11

Command:
    sed -n 80,95p plugins/factory/skills/build/SKILL.md; echo ----; sed -n 1090,1130p plugins/factory/skills/build/SKILL.md; echo ----; sed -n 40,65p plugins/factory/skills/land/SKILL.md; echo ----; sed -n 840,866p plugins/factory/README.md; echo ---; sed -n 880,890p docs/REFERENCE.md; sed -n 2438,2460p docs/REFERENCE.md; echo ---; sed -n 418,430p AGENTS.md
Exit: 0
Output:
      `stale`. The ledger records and never acts. `instruct` refuses inside an agent's session, as
      `tell` does.
    - **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`
      line in its reply. Any of the builder, a reviewer, the behaviour check or the arbiter may write
      one, and `decisions` files each once by its text (a `- FINDING: none.` line, or an empty one,
      says there is none and files nothing) as `- [ ] D<n> (<source>, finding): <text>`,
    ---
    requirement, only on the person's blocking answer starting `add a requirement:`, marked `(added by
    D<n>)` (`amend_spec()`), so no agent edits an approved spec; `tell` is the person's write of
    `decisions.md` mid-run (a direction, or a finding's answer), which records a person's-write row in
    the records ledger first, so `session_edits()` reads a change chaining through those rows as the
    person's, never the agent's, and refuses inside an agent's session (`AGENT_SESSION_ENV`);
    `instruct` is the person's write about the queue, their words from a file as a line of the
    supervisor ledger in the git common dir (`SUPERVISOR_LEDGER`, `cmd_instruct()`, 434), refused
    there too, a record that never acts and decides nothing, so no write before a WAIT; every
    heavy step (a gate, `check`, `precheck`, `accept`, or an agent's each Bash call, per command by
    default, through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and
    `command-run`, a call's own timeout raised by its wait by a `PreToolUse` hook, `command-timeout`,
    the session whole wherever that can't be relied on, `command_slots()`, 363, 374) holds
    its measured fit weight, capped by its plugin-defined weight and falling back to that weight with

### Call 12

Command:
    grep -n "hook" tests/test_feature_map.py | head; grep -n "prompts/" plugins/factory/README.md | head -20; grep -rn "hooks" tests/test_plugin*.py tests/test_factory*.py 2>/dev/null | head; ls tests | head -100 | tr '\n' ' '
Exit: 0
Output:
    915:**What each agent is told** for each step is text in `plugins/factory/prompts/`, one file per task
    1364:`scripts/`, `agents/`, `prompts/` and `.claude-plugin/`), so no run lands, unseen, the code its
    (eval):1: no matches found: tests/test_plugin*.py
    conftest.py factory_helpers.py fixtures in_process.py intents.py orphans.py prompts round_gate.py test_acceptance.py test_adoption.py test_archive.py test_autopilot.py test_base_ci.py test_board_browser.py test_board.py test_bugs.py test_ci

### Call 13

Command:
    grep -rln "prompts\"\|\"prompts\|/ \"prompts\"" tests/*.py; sed -n 1,40p tests/test_prompt_paths.py; sed -n 640,680p tests/test_prompts.py; sed -n 800,830p tests/test_prompts.py; sed -n 9940,9960p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The names a record from before the verifier became the arbiter holds, each read as the name it
    # has now: a role (`costs.jsonl`'s `role`, `runs/<role>.sessions`, `runs/mended`), a build step
    # (`STEP:`) or a landing step. It reads history, so it stays for good, and only readers apply it;
    # never to `verified.md`, a reviewer's role or `[models]`. `sdlc`'s `factory_records.py` keeps a
    # copy, pinned by a test.
    RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    # Every prompt an agent is sent is text in the plugin's own `prompts/<file>.md` (`PROMPTS_DIR`),
    # never a host's: a `# ` title, a `>` note, then one `## <part>` section per piece of text, its
    # placeholders `string.Template`'s (`${name}`, `$$` a literal `$`), so a filled value is never read
    # as one. The script picks the parts a prompt needs, as its `if`s always did, and joins them. This
    # table is what each file must hold: its parts, and exactly the placeholders the script fills in
    # each; `_prompt_file()` refuses a file that differs, before any session starts.
    PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
        name: {key: frozenset(names.split()) for key, names in parts.items()}
        for name, parts in {
            "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
                       "direction": "ids words",
                       "weigh": "ids", "weigh-no-confirm": "ids why", "weigh-bare": "ids",
                       "versions": "versions"},
            "spec": {"draft": "", "upgraded": "round decision question answer before",

### Call 14

Command:
    grep -n "prompts" tests/test_defaults.py tests/test_factory_depth.py tests/test_feature_map.py tests/test_metrics.py tests/test_retro.py tests/test_retro_hosts.py tests/test_evidence_record.py tests/test_skills.py | grep -v "^.*#" | head -30
Exit: 0
Output:
    tests/test_metrics.py:156:    assert summary["stages"]["ship"]["prompts"] == 1
    tests/test_metrics.py:731:def test_tool_prompts_and_gate_runs_are_counted(tmp_path: Path) -> None:
    tests/test_metrics.py:743:    assert (ship["checks"], ship["checks_failed"], ship["prompts"]) == (2, 1, 1)
    tests/test_metrics.py:744:    assert summary["prompts"] == {"Bash:check.sh": {"asked": 1, "rejected": 0}}
    tests/test_metrics.py:791:    prompts = [(e["name"], e["rejected"]) for e in events if e["kind"] == "permission"]
    tests/test_metrics.py:792:    assert prompts == [
    tests/test_metrics.py:798:    assert summary["totals"]["prompts"] == 3
    tests/test_metrics.py:799:    assert summary["prompts"]["Bash:sdlc.py:accept"] == {"asked": 1, "rejected": 1}
    tests/test_metrics.py:833:def test_the_modes_a_change_ran_in_are_kept_beside_its_prompts(tmp_path: Path) -> None:
    tests/test_metrics.py:834:    """R4: `auto` decides without asking, so a reader needs the mode to read zero prompts."""
    tests/test_metrics.py:848:def test_prompts_round_trip_through_the_trailers(tmp_path: Path) -> None:
    tests/test_metrics.py:849:    """R3: `Sdlc-Prompt` lines and `prompts=` back out as written; no `permission=` any more."""
    tests/test_metrics.py:860:    assert back["prompts"] == {"Bash:git:push": {"asked": 1, "rejected": 1}}
    tests/test_metrics.py:861:    assert (back["totals"]["prompts"], back["totals"]["prompt_modes"]) == (1, "default")
    tests/test_metrics.py:862:    assert back["stages"]["ship"]["prompts"] == 1
    tests/test_metrics.py:1515:    old = "Sdlc-Mode: manual\nSdlc-Totals: elapsed=10 agent=5 prompts=0 out=7"
    tests/test_retro.py:1592:    assert sdlc.is_unfilled(path), "its `<` prompts are what setup fills"
    tests/test_retro.py:2392:def test_retro_compares_tool_prompts_only_where_close_recorded_them(tmp_path: Path) -> None:
    tests/test_retro.py:2393:    """A `Close` commit from before prompts were named carries `permission=`, which counted
    tests/test_retro.py:2394:    questions and plan approvals: it is unrecorded for prompts, never zero, and never summed in."""

### Call 15

Command:
    sed -n 195,240p tests/test_feature_map.py; grep -n "factory/hooks\|hooks/" tests/test_feature_map.py docs/FEATURES.md | head
Exit: 0
Output:
        "agents/*.md",
        ".sdlc/SDLC.md",
        ".sdlc/REVIEW.md",
        ".sdlc/PRODUCT.md",
        "plugins/factory/README.md",
        "plugins/factory/agents/**/*.md",
        "plugins/factory/prompts/**/*.md",
        "plugins/factory/skills/**/*.md",
    )
    MANIFESTS = (
        ".claude-plugin/plugin.json",
        ".claude-plugin/marketplace.json",
        "plugins/factory/.claude-plugin/plugin.json",
    )


    def _prose_files(root: Path) -> list[Path]:
        return sorted({p for pattern in PROSE for p in root.glob(pattern) if p.is_file()})

    docs/FEATURES.md:108:- **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, checks at most once a

### Call 16

Command:
    sed -n 150,197p tests/test_feature_map.py
Exit: 0
Output:
        assert [t for t in VOCABULARY if t not in entries] == []
        assert "approval at a WAIT" not in entries["gate"]
        for term in ("stop", "Sdlc-Stage", "Sdlc-AfterGate", "Sdlc-Landed"):
            assert "approval" in entries[term], term


    # A phrasing that no longer means what it once did, and the word to write instead. Matched in
    # prose only, inline code and fenced blocks stripped, case-insensitively.
    RETIRED_PHRASINGS = (
        (r"\bverifier\b", "arbiter"),
        (r"\bhuman gates?\b", "approval"),
        (r"\bWAIT gates?\b", "approval"),
        (r"\bapproval gates?\b", "approval"),
        (r"\bgates? at (a|the|every|each) (WAIT|stage)\b", "approval"),
        (r"\bgated (skill|span)s?\b", "a skill with a WAIT, the WAIT's span"),
        (r"\bslower (check|gate)\b", "slow gate"),
        (r"\baccepted as shown\b", "approved"),
        (r"\byes accepts\b", "approved"),
        (r"\b(the|its|a change's|the change's|own) checks\b", "acceptance checks, or acceptance"),
    )

### Call 17

Command:
    cat check.sh; grep -n "\[commands\]" -A6 .sdlc/config.toml; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    uv run --quiet --group dev ruff format --check .
    # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
    # tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
    # the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
    # worker that runs out takes queued tests from a busy one. The summary's `skipped` count is
    # expected: the pairs of board states that can't overlap, and the `browser` tests on a machine
    # without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
    4:[commands]
    5-# The whole gate: ruff, the formatter check, pytest (test_adoption's bare-repo run and
    6-# test_archive's fake `gh` included, so it stays offline) and `claude plugin validate --strict`.
    7-check = "./check.sh"
    8-# A factory build round's gate: the same steps, leaving out the slow scratch-repo tests of
    9-# test_train.py, test_land.py and test_retro.py unless the round touches their code
    10-# (tests/round_gate.py). The landing still runs `check`, so nothing lands less checked.
    SDLC_CPUS=1

### Call 18

Command:
    grep -rn "\-\-until\|\-\-points\|POINT_RE\|_point_refusal\|cmd_instruct\b\|cmd_instruct(" tests/ scripts/ plugins/ --include=*.py | grep -v "^tests/test_supervisor.py" | head -20; grep -n "PROMPTS_DIR" plugins/factory/scripts/*.py | head; sed -n 1455,1475p tests/test_modules.py; grep -n "^function h\b\|^function h(" -A15 scripts/board.html | head -25
Exit: 0
Output:
    OLD_NAMES = {
        *(f"FACTORY_{n}" for n in (
            "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
            "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
    538:function h(tag, attrs, ...children) {
    539-  const el = document.createElement(tag);
    540-  for (const [k, v] of Object.entries(attrs || {})) {
    541-    if (v === null || v === undefined || v === false) continue;
    542-    if (k === "class") el.className = v;
    543-    else el.setAttribute(k, v === true ? "" : String(v));
    544-  }
    545-  for (const c of children.flat()) {
    546-    if (c === null || c === undefined || c === false) continue;
    547-    el.append(c instanceof Node ? c : document.createTextNode(String(c)));
    548-  }
    549-  return el;
    550-}
    551-
    552-// The one maker of SVG nodes (455 R14): each by name in the SVG namespace, each attribute set
    553-// alone. It parses no markup; its children are nodes it made.

### Call 19

Command:
    grep -n "^[A-Z_]* = {$" tests/test_modules.py | head; grep -n "def test_.*copies\|def test_every_name\|COPIED\b" tests/test_modules.py | head
Exit: 0
Output:
    35:CLOSING_NAMES = {
    85:UPDATES_NAMES = {
    90:SHARED_UPDATE_NAMES = {
    97:CI_READING_NAMES = {
    103:UPSTREAM_NAMES = {
    116:SDLC_BOUND = {
    132:LANDING_NAMES = {
    196:RUN_STATE_NAMES = {
    209:AUTOPILOT_NAMES = {
    228:EVIDENCE_NAMES = {
    243:    "CITED_REFUSED", "CITED_COPIED", "REFUSED_BEFORE_RUN", "NOT_EXECUTED", "_refused",
    2604:def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:

### Call 20

Command:
    grep -n "RECORDS_NAMES\|^RECORDS_\w* = " tests/test_modules.py | head; grep -n "def test_the_records_module" -A25 tests/test_modules.py | head -60
Exit: 0
Output:
    1389:RECORDS_PY = ROOT / "scripts" / "factory_records.py"

### Call 21

Command:
    sed -n 1386,1400p tests/test_modules.py; grep -n "RECORDS_COPIES\|FACTORY_COPIES" tests/test_modules.py | head
Exit: 0
Output:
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

### Call 22

Command:
    grep -n "RECORD_NAMES" tests/test_modules.py; grep -n "def test_the_module_holds_every_copy\|def test_every_record_name" -A20 tests/test_modules.py | head -40
Exit: 0
Output:
    1394:RECORD_NAMES = {
    1627:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    1629:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))

### Call 23

Command:
    grep -n "^def _base\b\|^def _base(" -A15 plugins/factory/scripts/factory.py | head -25; grep -n "^def _slot_dir" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1586-    (388 R5); `(None, None)` when there is no base branch."""
    1587-    try:
    1588-        data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
    1589-    except (OSError, tomllib.TOMLDecodeError):
    1590-        data = {}
    1591-    git = data.get("git")
    1592-    named = git.get("base") if isinstance(git, dict) else None
    6333:def _slot_dir(root: Path) -> Path | None:
    6334-    """`root`'s git common dir, where the slot locks, the queue and the ledgers live; None outside
    6335-    git. Kept in `_COMMON_DIRS` once read."""
    6336-    key = root.resolve()
    6337-    if key in _COMMON_DIRS:
    6338-        return _COMMON_DIRS[key]
    6339-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    6340-    if not common:
    6341-        return None
    6342-    _COMMON_DIRS[key] = Path(common)
    6343-    return _COMMON_DIRS[key]
    6344-
    6345-

### Call 24

Command:
    grep -n "^RECORDS_PY\|^FACTORY_PY" tests/test_modules.py
Exit: 0
Output:
    26:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    1389:RECORDS_PY = ROOT / "scripts" / "factory_records.py"

### Call 25

Command:
    sed -n 1,60p tests/factory_helpers.py | grep -n "def _run" ; grep -n "def _run" -A12 tests/factory_helpers.py; grep -n "def _write\|def _close\|def _open\b\|def _open(" -A6 tests/test_holding.py | head -40
Exit: 0
Output:
    42-
    43-
    44-def _host(tmp_path: Path) -> Path:
    45-    """A host on `main` holding the factory's script, two READMEs (one basename twice) and a
    --
    57:def _open(
    58-    root: Path, name: str, stage: str = "build", tier: int = 1, depends: str = "",
    59-    problem: str = "Real prose.", edits: tuple[str, ...] = (),
    60-) -> Path:  # fmt: skip
    61-    """Change `name` in a worktree of its own, its intent committed on its branch, then `edits`
    62-    written uncommitted. Its checkout."""
    63-    tree = root / ".claude" / "worktrees" / name
    --
    78:def _close(root: Path, name: str) -> None:
    79-    _git(root, "commit", "-q", "--allow-empty", "-m", f"Close {name}")
    80-
    81-
    82-# ---------------------------------------------------------------- R1, R9: depends_on
    83-
    84-

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_supervisor.py")
    t = p.read_text()
    start = t.index("def _instruct(capsys")
    end = t.index("# ---------------------------------------------------------------- R5: closing by the person")
    new = '''def _check(root: Path, text: str) -> Path:
        path = factory.main_checkout(root) / factory.INSTRUCTION_CHECK_FILE
        _write(path, text)
        return path


    def _instruct(capsys, tree: Path, names: str | None = "288", rank: str | None = None) -> tuple:
        return _run(capsys, factory.cmd_instruct, tree, names, rank)


    def _set(capsys, tree: Path, ident: str, rank: str | None = None) -> tuple:
        return _run(capsys, factory.cmd_instruct_set, tree, ident, rank)


    def _old_line(root: Path, ident: str, words: str, names: list[str], until: str,
                  points: list[str] = ()) -> None:  # fmt: skip
        """A `line` row as `instruct` wrote it before 485: `until` and `points`, no `rank` or
        `check`; `instruct` no longer writes one."""
        row = {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
               "words": words, "names": names, "until": until, "points": list(points)}  # fmt: skip
        path = _ledger(root)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8", newline="\\n") as f:
            f.write(json.dumps(row) + "\\n")


    def _scene(tmp_path: Path) -> tuple[Path, Path]:
        """A host with 288 and 290 open, and 008 at design: the host and 008's checkout."""
        root = _host(tmp_path)
        _open(root, "288-open-one")
        _open(root, "290-open-two")
        return root, _open(root, "008-reopen-drafts", "design", 2)


    # ---------------------------------------------------------------- R1: a line from the words file


    def test_instruct_writes_a_line_from_the_words_file(tmp_path, capsys) -> None:
        """R1: one `line` row, its fields as given, the words from the file, stripped, and the file
        removed; ids count on from the highest."""
        root, tree = _scene(tmp_path)
        path = _words(root, f"  {WORDS}  \\n")
        code, out = _instruct(capsys, tree, "288,2026-12-18-3")
        assert code == 0 and out["id"] == "S1" and out["words"] == WORDS, out
        assert not path.exists(), "the words file is removed"
        (row,) = _rows(root)
        assert row["kind"] == "line" and row["id"] == "S1" and row["by"] == "person", row
        assert row["words"] == WORDS and row["names"] == ["288", "2026-12-18-3"], row
        assert row["until"] is None and row["points"] == [], row
        assert row["at"].endswith("Z") and len(row["at"]) == 20, row
        _words(root, "and another")
        code, out = _instruct(capsys, tree)
        assert code == 0 and out["id"] == "S2" and out["words"] == "and another", out


    def test_instruct_takes_words_of_any_length_with_no_names(tmp_path, capsys) -> None:
        """485 R1: words over several lines, and a call with no `--names`, are taken; the words are
        stripped at both ends and kept byte for byte otherwise, and a line with no names gets
        `names: []`."""
        root, tree = _scene(tmp_path)
        words = "refactor the deploy handling\\r\\n  first the admin step,\\n\\nthen the rest\\t"
        path = factory.main_checkout(root) / factory.INSTRUCTION_FILE
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(f"\\n  {words}  \\n\\n".encode())
        code, out = _instruct(capsys, tree, None)
        assert code == 0 and out["words"] == words.strip() and out["names"] == [], out
        (row,) = _rows(root)
        assert row["words"] == words.strip() and row["names"] == [], row
        assert not path.exists()


    def test_a_new_line_reads_under_the_old_keys(tmp_path, capsys) -> None:
        """485 R2: a line written now carries every key the earlier reader required, of its type, and
        `rank` and `check`; `read_instructions()` reports no problem."""
        root, tree = _scene(tmp_path)
        _words(root)
        assert _instruct(capsys, tree, None, "2")[0] == 0
        (row,) = _rows(root)
        assert set(factory.INSTRUCTION_LINE_KEYS) <= set(row), row
        assert isinstance(row["names"], list) and row["until"] is None and row["points"] == [], row
        assert row["rank"] == 2 and type(row["rank"]) is int and row["check"] is None, row
        rows, problems = factory.read_instructions(_ledger(root).read_text(encoding="utf-8"))
        assert problems == [] and [r["id"] for r in rows] == ["S1"]
        _words(root)
        assert _instruct(capsys, tree)[0] == 0
        assert _rows(root)[1]["rank"] is None


    def test_instruct_keeps_its_line_when_the_words_file_cannot_be_removed(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """438 (nit 2026-12-18-7): the line is written, so a words file that can't be removed after
        it is left behind, never a crash that would have the person send it twice."""
        root, tree = _scene(tmp_path)
        path = _words(root)
        real = Path.unlink

        def unlink(self, *args, **kwargs):
            if self.name == path.name:
                raise PermissionError("held open")
            return real(self, *args, **kwargs)

        monkeypatch.setattr(Path, "unlink", unlink)
        code, out = _instruct(capsys, tree)
        assert code == 0 and out["id"] == "S1", out
        assert [r["words"] for r in _rows(root)] == [WORDS]


    def test_no_flag_takes_the_persons_words() -> None:
        """R2, 485 R6: the parser has no option that takes the words: only ids, a rank, a line's id
        and the list, close and hook forms. `--until` and `--points` are gone."""
        ap = factory._parser("x", True)
        sub = next(a for a in ap._actions if a.dest == "cmd").choices["instruct"]
        flags = sorted(o for a in sub._actions for o in a.option_strings if o not in ("-h", "--help"))
        assert flags == ["--close", "--hook", "--list", "--names", "--rank", "--set"], flags
        assert not hasattr(factory, "POINT_RE") and not hasattr(factory, "_point_refusal")


    # ---------------------------------------------------------------- R2, R3: refusals


    @pytest.mark.parametrize("case", [
        "no file", "empty", "bad name", "rank 0", "rank -1", "rank words", "rank 1.5", "rank none",
        "agent session",
    ])  # fmt: skip
    def test_instruct_refuses_and_writes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
        """R2, R3, 485 R3: each case refuses, exit 1 with `refusals`, the ledger, the words file and
        the check file unchanged."""
        root, tree = _scene(tmp_path)
        _words(root, "first")
        assert _instruct(capsys, tree)[0] == 0
        names, rank = "288", None
        text = {"empty": "  \\n"}.get(case, WORDS)
        path = _words(root, text)
        check = _check(root, "count the seeds")
        if case == "no file":
            path.unlink()
        elif case == "bad name":
            names = "288,not an id"
        elif case.startswith("rank "):
            rank = case.split(" ", 1)[1]
        elif case == "agent session":
            monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        before = _bytes(root)
        code, out = _instruct(capsys, tree, names, rank)
        assert code == 1 and out["refusals"], out
        assert _bytes(root) == before, "a refusal writes nothing"
        if case != "no file":
            assert path.read_text(encoding="utf-8") == text, "the words file is left"
        assert check.read_text(encoding="utf-8") == "count the seeds", "the check file is left"
        if case == "agent session":
            assert factory.AGENT_SESSION_ENV in out["refusals"][0], out
            assert "the person's write, never an agent's" in out["refusals"][0], out


    def test_instruct_refuses_through_an_agents_child_env(tmp_path, capsys, monkeypatch) -> None:
        """R3: run with the environment an agent's own command gets (`child_env()` with the session's
        marker given back), `instruct` refuses as it does with the marker set."""
        root, tree = _scene(tmp_path)
        _words(root)
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        env = {**factory.child_env(), **factory.session_marker()}
        assert env.get(factory.AGENT_SESSION_ENV) == "1"
        monkeypatch.setattr(factory.os, "environ", env)
        code, out = _instruct(capsys, tree)
        assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
        assert _bytes(root) is None


    # ---------------------------------------------------------------- 485 R4: how to check


    def test_instruct_keeps_the_how_to_check_words_as_given(tmp_path, capsys) -> None:
        """485 R4: the check words are read from their file, stripped, kept as given though they name
        a path outside the repo and a command it doesn't have, and the file removed; with none, or an
        empty one, `check` is null. The output gives `id`, `words`, `rank`, `check` and `names`."""
        root, tree = _scene(tmp_path)
        said = "read ../other-repo/plan.md, then run `count-seeds --open` from there"
        _words(root)
        path = _check(root, f"\\n {said} \\n")
        code, out = _instruct(capsys, tree, "288", "1")
        assert code == 0, out
        assert {k: out[k] for k in ("id", "words", "rank", "check", "names")} == {
            "id": "S1", "words": WORDS, "rank": 1, "check": said, "names": ["288"]}, out  # fmt: skip
        assert _rows(root)[0]["check"] == said and not path.exists()
        for text in (None, "  \\n"):
            _words(root)
            if text is not None:
                _check(root, text)
            code, out = _instruct(capsys, tree)
            assert code == 0 and out["check"] is None and _rows(root)[-1]["check"] is None, out
        assert not path.exists()


    # ---------------------------------------------------------------- 485 R5: --set


    def test_set_reranks_and_never_rewrites(tmp_path, capsys, monkeypatch) -> None:
        """485 R5: `--set` appends a `set` row holding only what was given, the earlier bytes a prefix
        of the new file, the latest of each field the one read; each refusal leaves the bytes as they
        were."""
        root, tree = _scene(tmp_path)
        for _ in range(3):
            _words(root)
            assert _instruct(capsys, tree, None)[0] == 0
        first = _bytes(root)
        code, out = _set(capsys, tree, "S2", "1")
        assert code == 0, out
        row = _rows(root)[-1]
        assert row["kind"] == "set" and row["id"] == "S2" and row["by"] == "person", row
        assert row["rank"] == 1 and "check" not in row and row["at"].endswith("Z"), row
        path = _check(root, "count what landed")
        code, out = _set(capsys, tree, "S3")
        assert code == 0 and "rank" not in _rows(root)[-1] and not path.exists(), out
        _check(root, "count it again")
        assert _set(capsys, tree, "S2", "3")[0] == 0
        assert _set(capsys, tree, "S3", "2")[0] == 0
        assert _set(capsys, tree, "S2", "none")[0] == 0
        assert _bytes(root).startswith(first), "the ledger only grows"
        code, out = _run(capsys, factory.cmd_instruct_list, tree)
        got = {i["id"]: (i["rank"], i["check"]) for i in out["instructions"]}
        assert got == {"S1": (None, None), "S2": (None, "count it again"),
                       "S3": (2, "count what landed")}, got  # fmt: skip
        assert [i["id"] for i in out["instructions"]] == ["S3", "S1", "S2"]
        assert _run(capsys, factory.cmd_instruct_close, tree, "S1")[0] == 0
        for ident, rank, why in (
            ("S9", "1", "no line"), ("S1", "1", "closed"), ("S2", None, "nothing"),
            ("S2", "0", "bad rank"), ("S2", "two", "bad rank"), ("S2", "1", "agent"),
        ):  # fmt: skip
            if why == "agent":
                monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
            before = _bytes(root)
            code, out = _set(capsys, tree, ident, rank)
            assert code == 1 and out["refusals"], (why, out)
            assert _bytes(root) == before, why


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_supervisor.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old, t.count(old))
        t = t.replace(old, new)

    rep('''    root, tree = _scene(tmp_path)
        _open(root, "291-later-dropped")
        for until in ("lands:290", "lands:291", "said"):
            _words(root)
            assert _instruct(capsys, tree, "008", until)[0] == 0
        before = _bytes(root)''', '''    root, tree = _scene(tmp_path)
        _open(root, "291-later-dropped")
        for n, until in enumerate(("lands:290", "lands:291", "said"), 1):
            _old_line(root, f"S{n}", WORDS, ["008"], until)
        before = _bytes(root)''')
    rep('''    for _ in range(2):
            _words(root)
            assert _instruct(capsys, tree, "288", "said", ["after:2026-12-18-3"])[0] == 0
        assert _run(capsys, factory.cmd_instruct_close, tree, "S1")[0] == 0''', '''    _old_line(root, "S1", WORDS, ["288"], "said", ["after:2026-12-18-3"])
        _old_line(root, "S2", WORDS, ["288"], "said", ["after:2026-12-18-3"])
        assert _run(capsys, factory.cmd_instruct_close, tree, "S1")[0] == 0''')
    rep('''    assert set(line) == {"id", "at", "words", "names", "until", "points", "stale"}, line''',
        '''    assert set(line) == {"id", "at", "words", "names", "until", "points", "stale", "rank",
                             "check"}, line  # fmt: skip''')
    rep('''    _words(root, "keep 008 held until we've read 288")
        assert _instruct(capsys, tree, "008", "lands:288", ["hold:008"])[0] == 0
        assert {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()} == files''', '''    _words(root, "keep 008 held until we've read 288")
        _check(root, "read 288's design doc")
        assert _instruct(capsys, tree, "008", "1")[0] == 0
        _words(root, "ranked first, naming nothing")
        assert _instruct(capsys, tree, None, "1")[0] == 0
        assert {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()} == files''')
    rep('''    _words(root, "start 008 only after the design read")
        assert _instruct(capsys, tree, "008", "said", ["hold:008"])[0] == 0''', '''    _words(root, "start 008 only after the design read")
        assert _instruct(capsys, tree, "008")[0] == 0''')
    rep('''    """R12: `start --for build` on a held change reads the same with an open line naming it as
        without, but for `instructions`; `instruct` writes no change folder and makes no commit."""''',
    '''    """R12, 485 R15: `start --for build` on a held change reads the same with an open line naming
        it as without, but for `instructions`, which a ranked line naming nothing never joins;
        `instruct` writes no change folder and makes no commit."""''')
    p.write_text(t)
    EOF
    grep -n "_instruct(capsys, tree, \"" tests/test_supervisor.py
Exit: 0
Output:
    90:    code, out = _instruct(capsys, tree, "288,2026-12-18-3")
    228:    code, out = _instruct(capsys, tree, "288", "1")
    405:    assert _instruct(capsys, tree, "8")[0] == 0
    407:    assert _instruct(capsys, tree, "288")[0] == 0
    418:    assert _instruct(capsys, tree, "2026-12-18-3")[0] == 0
    420:    assert _instruct(capsys, tree, "2026-12-18-4")[0] == 0
    442:    assert _instruct(capsys, tree, "008", "1")[0] == 0
    465:    assert _instruct(capsys, tree, "008")[0] == 0
    467:    assert _instruct(capsys, tree, "290")[0] == 0

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_supervisor.py")
    t = p.read_text()
    anchor = "# ---------------------------------------------------------------- R10, R12: start"
    assert t.count(anchor) == 1
    new = '''# ---------------------------------------------------------------- 485 R7, R8, R9: rank and order


    def test_an_old_ledger_reads_unranked(tmp_path, capsys) -> None:
        """485 R7: lines written before 485 read with their words unchanged, `rank: null` and
        `check: null`, in the order they were written; an old `lands:` line still closes on landing."""
        root, tree = _scene(tmp_path)
        _old_line(root, "S1", "land 288 alone first", ["288"], "said", ["hold:008"])
        _old_line(root, "S2", "wait for 290", ["008"], "lands:290")
        _old_line(root, "S3", "then the rest", ["2026-12-18-3"], "said")
        before = _bytes(root)
        _close(root, "290-open-two")
        code, out = _run(capsys, factory.cmd_instruct_list, tree)
        assert code == 0 and out["problems"] == [], out
        got = [(i["id"], i["words"], i["rank"], i["check"]) for i in out["instructions"]]
        assert got == [("S1", "land 288 alone first", None, None),
                       ("S3", "then the rest", None, None)], got  # fmt: skip
        assert out["instructions"][0]["points"] == ["hold:008"]
        assert _bytes(root) == before


    def test_list_puts_ranked_lines_first(tmp_path, capsys) -> None:
        """485 R8: `--list` gives the ranked lines first, by rank and then by id, the unranked after
        them by id; two lines of one rank sort by id, and nothing is renumbered."""
        root, tree = _scene(tmp_path)
        for rank in (None, "2", None, "1", "2"):
            _words(root, f"rank {rank}")
            assert _instruct(capsys, tree, None, rank)[0] == 0
        code, out = _run(capsys, factory.cmd_instruct_list, tree)
        assert [(i["id"], i["rank"]) for i in out["instructions"]] == [
            ("S4", 1), ("S2", 2), ("S5", 2), ("S1", None), ("S3", None)], out  # fmt: skip


    SET_TEXT = "".join(json.dumps(r) + "\\n" for r in [
        {"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "one\\ntwo", "names": [],
         "until": None, "points": [], "rank": None, "check": None},
        {"kind": "line", "id": "S2", "at": "a", "by": "person", "words": "x", "names": [],
         "until": None, "points": [], "rank": 2, "check": "c"},
        {"kind": "line", "id": "S3", "at": "a", "by": "person", "words": "r", "names": [],
         "until": None, "points": [], "rank": 0, "check": None},
        {"kind": "line", "id": "S4", "at": "a", "by": "person", "words": "r", "names": [],
         "until": None, "points": [], "rank": True, "check": None},
        {"kind": "line", "id": "S5", "at": "a", "by": "person", "words": "r", "names": [],
         "until": None, "points": [], "rank": None, "check": 3},
        {"kind": "set", "id": "S1", "at": "b", "by": "person", "rank": 3},
        {"kind": "set", "id": "S1", "at": "b", "by": "person", "check": "count"},
        {"kind": "set", "id": "S2", "at": "b", "by": "person", "rank": "1"},
        {"kind": "set", "id": "S2", "at": "b", "by": "person", "check": ["x"]},
        {"kind": "set", "id": "S2", "at": "b", "by": "person"},
        {"kind": "set", "id": "S2", "by": "person", "rank": 1},
        {"kind": "set", "id": "S9", "at": "b", "by": "person", "rank": 1},
        {"kind": "set", "id": "S1", "at": "c", "by": "person", "rank": 1},
    ])  # fmt: skip


    def test_set_rows_apply_and_bad_ones_are_problems() -> None:
        """485 R9: a `set` row applies, the latest per field winning; one with a rank that isn't a
        whole number of at least 1 or null, a check that isn't text, nothing to set or a field
        missing is a problem and skipped, as is a `line` row of such a rank or check; a `set` row
        naming no line is ignored, no problem."""
        rows, problems = factory.read_instructions(SET_TEXT)
        assert problems == [f"line {n}: not a line, close or set row" for n in (3, 4, 5, 8, 9, 10, 11)]
        states = factory.instruction_state(rows, [], None)
        assert [(s["id"], s["rank"], s["check"]) for s in states] == [
            ("S1", 1, "count"), ("S2", 2, "c")], states  # fmt: skip
        assert states[0]["words"] == "one\\ntwo"


    # ---------------------------------------------------------------- 485 R12: the hook


    def _hook(capsys, monkeypatch, where: Path) -> tuple[int, str]:
        monkeypatch.chdir(where)
        monkeypatch.setattr(factory.sys, "argv", ["factory.py", "instruct", "--hook"])
        factory._COMMON_DIRS.clear()
        capsys.readouterr()
        code = factory.main()
        return code, capsys.readouterr().out


    def _common(root: Path) -> dict[str, bytes]:
        common = factory._slot_dir(root)
        return {p.name: p.read_bytes() for p in common.iterdir() if p.is_file()}


    def test_the_hook_points_back_and_is_silent_in_an_agents_session(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """485 R12: outside an agent's session `instruct --hook` prints the path of `orienting.md` in
        the running plugin, then the open lines in rank order, or that none is open, then any problem;
        exit 0 with no ledger, an unreadable one and outside git (the pointer alone); inside an
        agent's session nothing; and it writes nothing to the git common dir, no lock included."""
        root, tree = _scene(tmp_path)
        prompt = (factory.PROMPTS_DIR / "orienting.md").as_posix()
        before = _common(root)
        code, out = _hook(capsys, monkeypatch, root)
        assert code == 0 and prompt in out and "none" in out.lower(), out
        assert _common(root) == before
        _words(root, "second, unranked\\nover two lines")
        assert _instruct(capsys, tree, None)[0] == 0
        _words(root, "first, ranked")
        assert _instruct(capsys, tree, None, "1")[0] == 0
        (factory._slot_dir(root) / factory.SUPERVISOR_LOCK).unlink()
        with _ledger(root).open("a", encoding="utf-8", newline="\\n") as f:
            f.write("not json\\n")
        before = _common(root)
        code, out = _hook(capsys, monkeypatch, root)
        assert code == 0 and out.startswith(f"After a context summary, read {prompt}"), out
        assert out.index("S2") < out.index("first, ranked") < out.index("S1"), out
        assert "#1" in out and "not JSON" in out, out
        assert _common(root) == before, "the hook writes nothing and opens no lock"
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        assert _hook(capsys, monkeypatch, root) == (0, "")
        monkeypatch.delenv(factory.AGENT_SESSION_ENV)
        _ledger(root).unlink()
        _ledger(root).mkdir()
        code, out = _hook(capsys, monkeypatch, root)
        assert code == 0 and prompt in out and "couldn't read" in out, out
        outside = tmp_path / "outside"
        outside.mkdir()
        monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
        code, out = _hook(capsys, monkeypatch, outside)
        assert code == 0 and out.strip() == f"After a context summary, read {prompt} again.", out


    '''
    t = t.replace(anchor, new + anchor)
    # wrong types for rank/check too
    old = '''WRONG_TYPES = [{"words": 3}, {"names": "8"}, {"names": [8]}, {"points": None},
                   {"points": ["x", 1]}]  # fmt: skip'''
    assert old in t
    t = t.replace(old, '''WRONG_TYPES = [{"words": 3}, {"names": "8"}, {"names": [8]}, {"points": None},
                   {"points": ["x", 1]}, {"rank": 0}, {"rank": "1"}, {"rank": False},
                   {"check": 3}]  # fmt: skip''')
    t = t.replace('''        assert problems == ["line 2: not a line or close row"], (wrong, problems)''',
     '''        assert problems == ["line 2: not a line, close or set row"], (wrong, problems)''')
    p.write_text(t)
    EOF
    grep -n "not a line or close row" tests/*.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    uv run --quiet --group dev pytest -q tests/test_supervisor.py -p no:randomly 2>&1 | tail -40
Exit: 0
Output:
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[rank -1]
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[rank words]
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[rank 1.5]
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[rank none]
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[agent session]
    FAILED tests/test_supervisor.py::test_instruct_refuses_through_an_agents_child_env
    FAILED tests/test_supervisor.py::test_instruct_keeps_the_how_to_check_words_as_given
    FAILED tests/test_supervisor.py::test_set_reranks_and_never_rewrites - TypeEr...
    FAILED tests/test_supervisor.py::test_close_appends_and_never_rewrites - Type...
    FAILED tests/test_supervisor.py::test_a_row_of_the_wrong_types_is_a_problem
    FAILED tests/test_supervisor.py::test_list_prints_open_lines_and_writes_nothing
    FAILED tests/test_supervisor.py::test_an_old_ledger_reads_unranked - KeyError...
    FAILED tests/test_supervisor.py::test_list_puts_ranked_lines_first - TypeErro...
    FAILED tests/test_supervisor.py::test_set_rows_apply_and_bad_ones_are_problems
    FAILED tests/test_supervisor.py::test_the_hook_points_back_and_is_silent_in_an_agents_session
    FAILED tests/test_supervisor.py::test_start_names_the_lines_about_the_change
    FAILED tests/test_supervisor.py::test_the_seed_start_names_the_lines_about_the_seed
    FAILED tests/test_supervisor.py::test_a_line_changes_nothing_start_decides - ...
    FAILED tests/test_supervisor.py::test_released_names_the_open_lines_on_the_change
    28 failed, 6 passed in 11.51s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new)

    rep('''# The person's instructions about the queue, across changes or before a change exists (`hold B
    # until we've read A`, `land A alone first`): one append-only JSON line a row, in the git common
    # dir beside the train's state, so it never rides a change's branch. A `line` row holds the
    # person's words, read from `INSTRUCTION_FILE` alone, the ids it names, the condition that ends
    # it (`until`: `lands:<NNN>` or `said`) and its pointers at the mechanism that carries its effect;
    # a `close` row ends one when the person says so. A line's state is read, never stored
    # (`instruction_state()`), and nothing is rewritten. It records and reminds, and never acts:
    # `start`, the hold and the landing decide the same whatever it holds. `factory_records.py`'s
    # copies of `SUPERVISOR_LEDGER`, `read_instructions()` and `instruction_state()` are pinned.''',
    '''# The person's instructions about the queue, across changes or before a change exists (`hold B
    # until we've read A`, `land A alone first`, `refactor the deploy handling`): one append-only JSON
    # line a row, in the git common dir beside the train's state, so it never rides a change's branch.
    # A `line` row holds the person's words, of any length, read from `INSTRUCTION_FILE` alone, the
    # ids it names (none, maybe), an optional `rank` (1 at the top: a focus item; none: a standing
    # instruction) and optional how-to-check words (`check`, from `INSTRUCTION_CHECK_FILE`, stored
    # unread). It still carries the keys an older reader needs: `until` (null now; a row from before
    # 485 holds `lands:<NNN>` or `said`, and an old `lands:` line still closes on landing) and
    # `points` (empty now). A `set` row gives a line a new rank or check, the latest winning per
    # field; a `close` row ends one when the person says so. A line's state is read, never stored
    # (`instruction_state()`), and nothing is rewritten. It records and reminds, and never acts:
    # `start`, the hold and the landing decide the same whatever it holds. `factory_records.py`'s
    # copies of `SUPERVISOR_LEDGER`, `read_instructions()` and `instruction_state()` are pinned.''')
    rep('''INSTRUCTION_FILE = Path(".sdlc") / "reports" / "instruction.md"
    INSTRUCTION_UNTIL_RE = re.compile(r"^(?:lands:(\\d+)|said)$")
    # A pointer at the mechanism that carries an instruction's effect.
    POINT_RE = re.compile(
        r"^(?:(hold|depends_on):(\\d+)|direction:(\\d+)/(R\\d+)|after:(\\d{4}-\\d{2}-\\d{2}-\\d+))$"
    )
    INSTRUCTION_LINE_KEYS''', '''INSTRUCTION_FILE = Path(".sdlc") / "reports" / "instruction.md"
    # And the how-to-check words the supervisor drafted and showed the person, beside it (485 R4).
    INSTRUCTION_CHECK_FILE = Path(".sdlc") / "reports" / "instruction-check.md"
    INSTRUCTION_UNTIL_RE = re.compile(r"^(?:lands:(\\d+)|said)$")
    INSTRUCTION_RANK_RE = re.compile(r"^[1-9][0-9]*$")
    INSTRUCTION_LINE_KEYS''')

    rep('''def read_instructions(text: str) -> tuple[list[dict], list[str]]:
        """The supervisor ledger's rows, in order, and a problem for each line that won't read: not
        JSON, not an object, a `line` or `close` row missing a field, or a `line` row whose `words`
        isn't text or whose `names` or `points` isn't a list of text (442 R13). Pure."""
        rows, problems = [], []
        for n, raw in enumerate(text.splitlines(), 1):
            if not raw.strip():
                continue
            try:
                row = json.loads(raw)
            except ValueError:
                problems.append(f"line {n}: not JSON")
                continue
            kind = row.get("kind") if isinstance(row, dict) else None
            need = {"line": INSTRUCTION_LINE_KEYS, "close": ("id", "at", "by", "why")}.get(kind)
            if need is None or any(k not in row for k in need) or not (
                isinstance(row["id"], str) and INSTRUCTION_ID_RE.match(row["id"])
            ) or kind == "line" and not (
                isinstance(row["words"], str)
                and all(isinstance(row[k], list) and all(isinstance(x, str) for x in row[k])
                        for k in ("names", "points"))
            ):  # fmt: skip
                problems.append(f"line {n}: not a line or close row")
                continue
            rows.append(row)
        return rows, problems
    ''', '''def read_instructions(text: str) -> tuple[list[dict], list[str]]:
        """The supervisor ledger's rows, in order, and a problem for each line that won't read: not
        JSON, not an object, a `line`, `close` or `set` row missing a field, a `line` row whose
        `words` isn't text or whose `names` or `points` isn't a list of text (442 R13), a `set` row
        setting nothing, or a `line` or `set` row whose `rank` is neither a whole number of at least 1
        nor null, or whose `check` is neither text nor null (485 R9). Pure."""
        rows, problems = [], []
        for n, raw in enumerate(text.splitlines(), 1):
            if not raw.strip():
                continue
            try:
                row = json.loads(raw)
            except ValueError:
                problems.append(f"line {n}: not JSON")
                continue
            kind = row.get("kind") if isinstance(row, dict) else None
            need = {"line": INSTRUCTION_LINE_KEYS, "close": ("id", "at", "by", "why"),
                    "set": ("id", "at", "by")}.get(kind)  # fmt: skip
            if need is None or any(k not in row for k in need) or not (
                isinstance(row["id"], str) and INSTRUCTION_ID_RE.match(row["id"])
            ) or kind == "line" and not (
                isinstance(row["words"], str)
                and all(isinstance(row[k], list) and all(isinstance(x, str) for x in row[k])
                        for k in ("names", "points"))
            ) or kind == "set" and "rank" not in row and "check" not in row or not (
                _rank_ok(row.get("rank")) and (row.get("check") is None
                                               or isinstance(row["check"], str))
            ):  # fmt: skip
                problems.append(f"line {n}: not a line, close or set row")
                continue
            rows.append(row)
        return rows, problems


    def _rank_ok(rank: object) -> bool:
        """Whether `rank` is a line's rank as the ledger keeps it: null, or a whole number of at least
        1, never a `bool`."""
        return rank is None or (type(rank) is int and rank >= 1)
    ''')

    rep('''    """Each `line` row in order, with its state: `open`, `why` (`said` for a `close` row, `landed`
        once its `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an
        open `lands:` line whose change is neither closed nor among `open_names` (with `open_names`
        given). Pure: the caller reads the closed and open changes."""
        closes = {}
        for row in rows:
            if row["kind"] == "close":
                closes.setdefault(row["id"], row)
        out = []
        for row in rows:
            if row["kind"] != "line":
                continue
            line = {k: row[k] for k in INSTRUCTION_LINE_KEYS}
            m = INSTRUCTION_UNTIL_RE.match(str(row["until"]))''', '''    """Each `line` row with its state: `rank` and `check`, as the line gave them and each `set`
        row since changed them, in file order, the latest winning per field (a `set` row naming no
        line changes nothing); `open`, `why` (`said` for a `close` row, `landed` once its
        `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open
        `lands:` line whose change is neither closed nor among `open_names` (with `open_names`
        given). The ranked lines first, by rank then by the number of `S<n>`, then the unranked by
        `S<n>` (485 R8). Pure: the caller reads the closed and open changes."""
        closes, sets = {}, {}
        for row in rows:
            if row["kind"] == "close":
                closes.setdefault(row["id"], row)
            elif row["kind"] == "set":
                given = sets.setdefault(row["id"], {})
                given.update({k: row[k] for k in ("rank", "check") if k in row})
        out = []
        for row in rows:
            if row["kind"] != "line":
                continue
            line = {k: row[k] for k in INSTRUCTION_LINE_KEYS}
            line |= {"rank": row.get("rank"), "check": row.get("check")} | sets.get(row["id"], {})
            m = INSTRUCTION_UNTIL_RE.match(str(row["until"]))''')
    rep('''        out.append({**line, "open": why is None, "why": why,
                        "closed_at": close["at"] if close else None, "stale": bool(stale)})  # fmt: skip
        return out


    def _open_names''', '''        out.append({**line, "open": why is None, "why": why,
                        "closed_at": close["at"] if close else None, "stale": bool(stale)})  # fmt: skip
        return sorted(out, key=_instruction_order)


    def _instruction_order(line: dict) -> tuple[int, int, int]:
        """A line's place: the ranked first, by rank, then by the number of its `S<n>`."""
        n = int(INSTRUCTION_ID_RE.match(line["id"]).group(1))
        return (0, line["rank"], n) if line["rank"] is not None else (1, 0, n)


    def _open_names''')
    rep('''    keys = ("id", "at", "words", "names", "until", "points", "stale")
        lines = [
            {k: s[k] for k in keys}
            for s in instruction_state(rows, closed, _open_names(root))''', '''    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check")
        lines = [
            {k: s[k] for k in keys}
            for s in instruction_state(rows, closed, _open_names(root))''')
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    start = t.index("def _point_refusal(root: Path, point: str)")
    end = t.index("@memo_call\ndef cmd_instruct_close(")
    new = '''def _rank_refusal(rank: str | None, clear: bool = False) -> tuple[int | None, str | None]:
        """`--rank` as given: (the rank, None), a whole number of at least 1, or None left out (or
        `none`, with `clear`, as `--set` takes it); else (None, why not)."""
        if rank is None or (clear and rank == "none"):
            return None, None
        if INSTRUCTION_RANK_RE.match(rank):
            return int(rank), None
        takes = "a whole number of at least 1" + (", or none" if clear else "")
        return None, f"--rank takes {takes}, not {rank!r}"


    def _instruction_text(root: Path, rel: Path) -> tuple[str | None, str | None]:
        """The text of `rel` in the main checkout, stripped at both ends and kept byte for byte
        otherwise (no newline translated): (text, None), `None` text with no file; (None, why) when
        it can't be read."""
        try:
            return (main_checkout(root) / rel).read_bytes().decode("utf-8").strip(), None
        except FileNotFoundError:
            return None, None
        except (OSError, UnicodeDecodeError) as e:
            return None, f"couldn't read {rel.as_posix()}: {e}"


    def _remove_read(root: Path, *rels: Path) -> None:
        """Remove the files `instruct` read, once its row is written: one left behind is no reason to
        send it twice (438)."""
        for rel in rels:
            with suppress(OSError):
                (main_checkout(root) / rel).unlink()


    @memo_call
    def cmd_instruct(root: Path, names: str | None, rank: str | None) -> int:
        """Write the person's words from `INSTRUCTION_FILE`, in the main checkout, as a `line` row of
        the supervisor ledger (434 R1, 485 R1): words of any length, stripped at both ends and kept
        byte for byte otherwise; `names` (change numbers or seed ids, comma-separated, or none);
        `rank` (a whole number of at least 1, or none); and the how-to-check words from
        `INSTRUCTION_CHECK_FILE` when it holds any, stored as given and never read for what they name
        (485 R4). Then remove both files; its output gives the `id`, `words`, `rank`, `check` and
        `names`. Refused, writing nothing and leaving both files, inside an agent's session
        (`AGENT_SESSION_ENV`), with no words, a name that is no id or a rank that is none (485 R3).
        The person's own write: it holds, starts and commits nothing."""
        if why := _agent_refusal("instruct"):
            return emit({"refusals": [why]}, 1)
        shown = INSTRUCTION_FILE.as_posix()
        words, why = _instruction_text(root, INSTRUCTION_FILE)
        if why or words is None:
            return emit({"refusals": [why or f"there is no {shown} to read"]}, 1)
        if not words:
            return emit({"refusals": [f"{shown} is empty"]}, 1)
        named = [n.strip() for n in (names or "").split(",") if n.strip()]
        if bad := [n for n in named if not (n.isdigit() or ENTRY_ID_RE.match(n))]:
            why = f"--names takes change numbers or seed ids: {', '.join(bad)}"
            return emit({"refusals": [why]}, 1)
        ranked, why = _rank_refusal(rank)
        if why:
            return emit({"refusals": [why]}, 1)
        check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
        if why:
            return emit({"refusals": [why]}, 1)
        row = {"by": "person", "words": words, "names": named, "until": None, "points": [],
               "rank": ranked, "check": check or None}  # fmt: skip
        try:
            row = append_instruction(root, {"kind": "line", **row})
        except OSError as e:
            return emit({"refusals": [f"the supervisor ledger couldn't take the line: {e}"]}, 1)
        _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE)
        return emit({"id": row["id"], "words": words, "rank": ranked, "check": check or None,
                     "names": named, "refusals": []})  # fmt: skip


    @memo_call
    def cmd_instruct_set(root: Path, ident: str, rank: str | None) -> int:
        """`instruct --set S<n>` (485 R5): append a `set` row holding only what was given, `--rank
        <n>` or `--rank none`, the how-to-check words from `INSTRUCTION_CHECK_FILE`, or both, then
        remove the check file; the latest `set` row wins per field and nothing earlier is rewritten.
        Refused, writing nothing, in an agent's session, with nothing to set or a bad rank, and,
        under the ledger's lock, for an id with no line or a closed one."""
        if why := _agent_refusal("instruct --set"):
            return emit({"refusals": [why]}, 1)
        ranked, why = _rank_refusal(rank, clear=True)
        if why:
            return emit({"refusals": [why]}, 1)
        check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
        if why:
            return emit({"refusals": [why]}, 1)
        given = ({"rank": ranked} if rank is not None else {}) | ({"check": check} if check else {})
        if not given:
            why = f"nothing to set: give --rank, or write {INSTRUCTION_CHECK_FILE.as_posix()}"
            return emit({"refusals": [why]}, 1)

        def refuse(rows: list[dict]) -> str | None:
            state = next((s for s in instruction_state(rows, []) if s["id"] == ident), None)
            if state is None:
                return f"{ident} is no line in the supervisor ledger"
            return None if state["open"] else f"{ident} is closed"

        try:
            append_instruction(root, {"kind": "set", "id": ident, "by": "person", **given}, refuse)
        except ValueError as e:
            return emit({"refusals": [str(e)]}, 1)
        except OSError as e:
            return emit({"refusals": [f"the supervisor ledger couldn't take the set: {e}"]}, 1)
        if "check" in given:
            _remove_read(root, INSTRUCTION_CHECK_FILE)
        return emit({"set": ident, **given, "refusals": []})


    def cmd_instruct_hook(root: Path) -> int:
        """`instruct --hook` (485 R12), the factory's `SessionStart` hook after a context summary:
        plain text, never JSON, for the session's context. In an agent's session
        (`AGENT_SESSION_ENV`) nothing. Else a line telling the session to read `orienting.md` again,
        by its path in the running plugin; then, inside git, the open lines in rank order, or that
        none is open, and any problem reading the ledger. Writes nothing, opens no lock, and exits 0
        whatever it meets."""
        if os.environ.get(AGENT_SESSION_ENV):
            return 0
        out = [f"After a context summary, read {(PROMPTS_DIR / 'orienting.md').as_posix()} again."]
        try:
            if _slot_dir(root) is not None:
                lines, problems = open_instructions(root)
                out.append("Your open instructions, ranked first:" if lines else
                           "No open instructions.")  # fmt: skip
                for line in lines:
                    rank = f" #{line['rank']}" if line["rank"] is not None else ""
                    out.append(f"- {line['id']}{rank}: {line['words']}")
                out += [f"- problem: {p}" for p in problems]
        except Exception as e:  # noqa: BLE001 - a hook never fails the session it starts
            out.append(f"- problem: couldn't read the supervisor ledger: {e}")
        with suppress(OSError, ValueError):
            print("\\n".join(out))
        return 0


    '''
    t = t[:start] + new + t[end:]

    old_start = t.index("@memo_call\ndef cmd_instruct(root: Path, names: str, until: str")
    old_end = t.index("@memo_call\ndef cmd_instruct_close(")
    t = t[:old_start] + t[old_end:]

    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new)
    rep('''        return None if state["open"] else f"{ident} is closed already"''',
        '''        return None if state["open"] else f"{ident} is closed already"''')
    rep('''@command(
        "instruct",
        "record the person's instruction about the queue, from .sdlc/reports/instruction.md",
        exclusive(
            arg("--names", help="the change numbers or seed ids it names, comma-separated"),
            arg("--close", metavar="S<n>", help="close an open line, as the person says"),
            arg("--list", action="store_true", help="print the open lines, writing nothing"),
            required=True,
        ),
        arg("--until", help="lands:<NNN> or said (with --names)"),
        arg("--points", action="append", default=[], help="hold:<NNN>, depends_on:<NNN>, "
            "direction:<NNN>/R<n> or after:<seed id>, repeatable (with --names)"),
    )  # fmt: skip
    def cli_instruct(root: Path, args) -> int:
        if args.list:
            return cmd_instruct_list(root)
        if args.close:
            return cmd_instruct_close(root, args.close)
        if not args.until:
            return emit({"refusals": ["--names needs --until: lands:<NNN> or said"]}, 1)
        return cmd_instruct(root, args.names, args.until, args.points)''', '''@command(
        "instruct",
        "record the person's instruction about the queue, from .sdlc/reports/instruction.md",
        exclusive(
            arg("--close", metavar="S<n>", help="close an open line, as the person says"),
            arg("--list", action="store_true", help="print the open lines, writing nothing"),
            arg("--set", metavar="S<n>", help="re-rank a line, or give it new how-to-check words"),
            arg("--hook", action="store_true", help="after a context summary: point the session "
                "back to prompts/orienting.md and the open lines, writing nothing"),
        ),
        arg("--names", help="the change numbers or seed ids it names, comma-separated (optional)"),
        arg("--rank", help="1 at the top; with --set, `none` unranks it"),
    )  # fmt: skip
    def cli_instruct(root: Path, args) -> int:
        if args.hook:
            return cmd_instruct_hook(root)
        alone = args.list or args.close
        if alone and (args.names is not None or args.rank is not None) or (
            args.set and args.names is not None
        ):  # fmt: skip
            why = "--names and --rank go with a new line; --set takes --rank alone"
            return emit({"refusals": [why]}, 1)
        if args.list:
            return cmd_instruct_list(root)
        if args.close:
            return cmd_instruct_close(root, args.close)
        if args.set:
            return cmd_instruct_set(root, args.set, args.rank)
        return cmd_instruct(root, args.names, args.rank)''')
    p.write_text(t)
    EOF
    grep -n "POINT_RE\|_point_refusal\|holding.dep_states\|R_LINE_RE\|depends_ids" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 143, in <module>
    ValueError: substring not found
    2470:def depends_ids(text: str) -> list[str]:
    2653:        deps = depends_ids((folder / "intent.md").read_text(encoding="utf-8"))
    6566:        ids = [*depends_ids(text), *(holding.held(folder) or [])]
    8670:R_LINE_RE = re.compile(r"^- \[[ x]\] R(\d+) \(")
    8711:        n = 1 + max((int(m.group(1)) for m in map(R_LINE_RE.match, lines) if m), default=0)
    8964:def _point_refusal(root: Path, point: str) -> str | None:
    8966:    m = POINT_RE.match(point)
    8980:        return None if depends_ids(text) else f"{point}: {folder.name}'s depends_on: is empty"
    8985:        (r := R_LINE_RE.match(line)) and f"R{r.group(1)}" == rid for line in text.splitlines()
    9021:        state = holding.dep_states(root, base, [m.group(1)])[0][1] if base else "unknown"

### Call 32

Command:
    cat > /tmp/485_edit.py <<'EOF'
    import sys
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    new = Path("/tmp/485_new.txt").read_text()
    start = t.index("def _point_refusal(root: Path, point: str)")
    end = t.index("@memo_call\ndef cmd_instruct_close(")
    t = t[:start] + new + t[end:]
    old = Path("/tmp/485_old_cli.txt").read_text()
    newcli = Path("/tmp/485_new_cli.txt").read_text()
    assert t.count(old) == 1
    t = t.replace(old, newcli)
    p.write_text(t)
    EOF
    echo ok
Exit: 75
Output:
    485-supervisor-keeps-the-person-oriented: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 33

Command:
    grep -c "def cmd_instruct(root: Path, names: str, until" plugins/factory/scripts/factory.py
Exit: 0
Output:
    1

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    start = t.index("def _point_refusal(root: Path, point: str)")
    end = t.index("@memo_call\ndef cmd_instruct_close(")
    new = '''def _rank_refusal(rank: str | None, clear: bool = False) -> tuple[int | None, str | None]:
        """`--rank` as given: (the rank, None), a whole number of at least 1, or None left out (or
        `none`, with `clear`, as `--set` takes it); else (None, why not)."""
        if rank is None or (clear and rank == "none"):
            return None, None
        if INSTRUCTION_RANK_RE.match(rank):
            return int(rank), None
        takes = "a whole number of at least 1" + (", or none" if clear else "")
        return None, f"--rank takes {takes}, not {rank!r}"


    def _instruction_text(root: Path, rel: Path) -> tuple[str | None, str | None]:
        """The text of `rel` in the main checkout, stripped at both ends and kept byte for byte
        otherwise (no newline translated): (text, None), `None` text with no file; (None, why) when
        it can't be read."""
        try:
            return (main_checkout(root) / rel).read_bytes().decode("utf-8").strip(), None
        except FileNotFoundError:
            return None, None
        except (OSError, UnicodeDecodeError) as e:
            return None, f"couldn't read {rel.as_posix()}: {e}"


    def _remove_read(root: Path, *rels: Path) -> None:
        """Remove the files `instruct` read, once its row is written: one left behind is no reason to
        send it twice (438)."""
        for rel in rels:
            with suppress(OSError):
                (main_checkout(root) / rel).unlink()


    @memo_call
    def cmd_instruct(root: Path, names: str | None, rank: str | None) -> int:
        """Write the person's words from `INSTRUCTION_FILE`, in the main checkout, as a `line` row of
        the supervisor ledger (434 R1, 485 R1): words of any length, stripped at both ends and kept
        byte for byte otherwise; `names` (change numbers or seed ids, comma-separated, or none);
        `rank` (a whole number of at least 1, or none); and the how-to-check words from
        `INSTRUCTION_CHECK_FILE` when it holds any, stored as given and never read for what they name
        (485 R4). Then remove both files; its output gives the `id`, `words`, `rank`, `check` and
        `names`. Refused, writing nothing and leaving both files, inside an agent's session
        (`AGENT_SESSION_ENV`), with no words, a name that is no id or a rank that is none (485 R3).
        The person's own write: it holds, starts and commits nothing."""
        if why := _agent_refusal("instruct"):
            return emit({"refusals": [why]}, 1)
        shown = INSTRUCTION_FILE.as_posix()
        words, why = _instruction_text(root, INSTRUCTION_FILE)
        if why or words is None:
            return emit({"refusals": [why or f"there is no {shown} to read"]}, 1)
        if not words:
            return emit({"refusals": [f"{shown} is empty"]}, 1)
        named = [n.strip() for n in (names or "").split(",") if n.strip()]
        if bad := [n for n in named if not (n.isdigit() or ENTRY_ID_RE.match(n))]:
            why = f"--names takes change numbers or seed ids: {', '.join(bad)}"
            return emit({"refusals": [why]}, 1)
        ranked, why = _rank_refusal(rank)
        if why:
            return emit({"refusals": [why]}, 1)
        check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
        if why:
            return emit({"refusals": [why]}, 1)
        row = {"by": "person", "words": words, "names": named, "until": None, "points": [],
               "rank": ranked, "check": check or None}  # fmt: skip
        try:
            row = append_instruction(root, {"kind": "line", **row})
        except OSError as e:
            return emit({"refusals": [f"the supervisor ledger couldn't take the line: {e}"]}, 1)
        _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE)
        return emit({"id": row["id"], "words": words, "rank": ranked, "check": check or None,
                     "names": named, "refusals": []})  # fmt: skip


    @memo_call
    def cmd_instruct_set(root: Path, ident: str, rank: str | None) -> int:
        """`instruct --set S<n>` (485 R5): append a `set` row holding only what was given, `--rank
        <n>` or `--rank none`, the how-to-check words from `INSTRUCTION_CHECK_FILE`, or both, then
        remove the check file; the latest `set` row wins per field and nothing earlier is rewritten.
        Refused, writing nothing, in an agent's session, with nothing to set or a bad rank, and,
        under the ledger's lock, for an id with no line or a closed one."""
        if why := _agent_refusal("instruct --set"):
            return emit({"refusals": [why]}, 1)
        ranked, why = _rank_refusal(rank, clear=True)
        if why:
            return emit({"refusals": [why]}, 1)
        check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
        if why:
            return emit({"refusals": [why]}, 1)
        given = ({"rank": ranked} if rank is not None else {}) | ({"check": check} if check else {})
        if not given:
            why = f"nothing to set: give --rank, or write {INSTRUCTION_CHECK_FILE.as_posix()}"
            return emit({"refusals": [why]}, 1)

        def refuse(rows: list[dict]) -> str | None:
            state = next((s for s in instruction_state(rows, []) if s["id"] == ident), None)
            if state is None:
                return f"{ident} is no line in the supervisor ledger"
            return None if state["open"] else f"{ident} is closed"

        try:
            append_instruction(root, {"kind": "set", "id": ident, "by": "person", **given}, refuse)
        except ValueError as e:
            return emit({"refusals": [str(e)]}, 1)
        except OSError as e:
            return emit({"refusals": [f"the supervisor ledger couldn't take the set: {e}"]}, 1)
        if "check" in given:
            _remove_read(root, INSTRUCTION_CHECK_FILE)
        return emit({"set": ident, **given, "refusals": []})


    def cmd_instruct_hook(root: Path) -> int:
        """`instruct --hook` (485 R12), the factory's `SessionStart` hook after a context summary:
        plain text, never JSON, for the session's context. In an agent's session
        (`AGENT_SESSION_ENV`) nothing. Else a line telling the session to read `orienting.md` again,
        by its path in the running plugin; then, inside git, the open lines in rank order, or that
        none is open, and any problem reading the ledger. Writes nothing, opens no lock, and exits 0
        whatever it meets."""
        if os.environ.get(AGENT_SESSION_ENV):
            return 0
        out = [f"After a context summary, read {(PROMPTS_DIR / 'orienting.md').as_posix()} again."]
        try:
            if _slot_dir(root) is not None:
                lines, problems = open_instructions(root)
                out.append("Your open instructions, ranked first:" if lines else
                           "No open instructions.")  # fmt: skip
                for line in lines:
                    rank = f" #{line['rank']}" if line["rank"] is not None else ""
                    out.append(f"- {line['id']}{rank}: {line['words']}")
                out += [f"- problem: {p}" for p in problems]
        except Exception as e:  # noqa: BLE001 - a hook never fails the session it starts
            out.append(f"- problem: couldn't read the supervisor ledger: {e}")
        with suppress(OSError, ValueError):
            print("\\n".join(out))
        return 0


    '''
    t = t[:start] + new + t[end:]
    old = '''@command(
        "instruct",
        "record the person's instruction about the queue, from .sdlc/reports/instruction.md",
        exclusive(
            arg("--names", help="the change numbers or seed ids it names, comma-separated"),
            arg("--close", metavar="S<n>", help="close an open line, as the person says"),
            arg("--list", action="store_true", help="print the open lines, writing nothing"),
            required=True,
        ),
        arg("--until", help="lands:<NNN> or said (with --names)"),
        arg("--points", action="append", default=[], help="hold:<NNN>, depends_on:<NNN>, "
            "direction:<NNN>/R<n> or after:<seed id>, repeatable (with --names)"),
    )  # fmt: skip
    def cli_instruct(root: Path, args) -> int:
        if args.list:
            return cmd_instruct_list(root)
        if args.close:
            return cmd_instruct_close(root, args.close)
        if not args.until:
            return emit({"refusals": ["--names needs --until: lands:<NNN> or said"]}, 1)
        return cmd_instruct(root, args.names, args.until, args.points)'''
    assert t.count(old) == 1
    t = t.replace(old, '''@command(
        "instruct",
        "record the person's instruction about the queue, from .sdlc/reports/instruction.md",
        exclusive(
            arg("--close", metavar="S<n>", help="close an open line, as the person says"),
            arg("--list", action="store_true", help="print the open lines, writing nothing"),
            arg("--set", metavar="S<n>", help="re-rank a line, or give it new how-to-check words"),
            arg("--hook", action="store_true", help="after a context summary: point the session "
                "back to prompts/orienting.md and the open lines, writing nothing"),
        ),
        arg("--names", help="the change numbers or seed ids it names, comma-separated (optional)"),
        arg("--rank", help="1 at the top; with --set, `none` unranks it"),
    )  # fmt: skip
    def cli_instruct(root: Path, args) -> int:
        if args.hook:
            return cmd_instruct_hook(root)
        alone = args.list or args.close
        if alone and (args.names is not None or args.rank is not None) or (
            args.set and args.names is not None
        ):  # fmt: skip
            why = "--names and --rank go with a new line; --set takes --rank alone"
            return emit({"refusals": [why]}, 1)
        if args.list:
            return cmd_instruct_list(root)
        if args.close:
            return cmd_instruct_close(root, args.close)
        if args.set:
            return cmd_instruct_set(root, args.set, args.rank)
        return cmd_instruct(root, args.names, args.rank)''')
    p.write_text(t)
    EOF
    grep -n "POINT_RE\|_point_refusal" plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 35

Command:
    uv run --quiet --group dev pytest -q tests/test_supervisor.py -p no:randomly 2>&1 | tail -30
Exit: 0
Output:
            """485 R12: outside an agent's session `instruct --hook` prints the path of `orienting.md` in
            the running plugin, then the open lines in rank order, or that none is open, then any problem;
            exit 0 with no ledger, an unreadable one and outside git (the pointer alone); inside an
            agent's session nothing; and it writes nothing to the git common dir, no lock included."""
            root, tree = _scene(tmp_path)
            prompt = (factory.PROMPTS_DIR / "orienting.md").as_posix()
            before = _common(root)
            code, out = _hook(capsys, monkeypatch, root)
    >       assert code == 0 and prompt in out and "none" in out.lower(), out
    E       AssertionError: After a context summary, read <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented/plugins/factory/prompts/orienting.md again.
    E         No open instructions.
    E
    E       assert (0 == 0 and '<path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented/plugins/factory/prompts/orienting.md' in 'After a context summary, read <path-to-clone>/.
    E        +  where 'after a context summary, read /Users/<name>/projects-personal/sdlc/.claude/worktrees/485-supervisor-keeps-the-person-oriented/plugins/factory/prompts/orienting.md again.\nno open instructions.\n' = <built-in method low
    E        +    where <built-in method lower of str object at 0x10b58a5b0> = 'After a context summary, read <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented/plugins/factory/prompts/orienting.m

    <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented/tests/test_supervisor.py:495: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_supervisor.py::test_the_hook_points_back_and_is_silent_in_an_agents_session
    1 failed, 33 passed in 6.89s

### Call 36

Command:
    uv run --quiet --group dev pytest -q tests/test_supervisor.py -p no:randomly 2>&1 | tail -30
Exit: 0
Output:
    ..................................                                       [100%]
    34 passed in 37.82s

### Call 37

Command:
    uv run --quiet --group dev pytest -q tests/test_modules.py -k test_the_instruction_readers_are_the_factorys 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[{"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "w", "names": ["8"], "until": "said", "points": ["hold:8"]}\n{"kind": "line", "id": "S2", "at": "a"
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[{"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "w", "names": ["8"], "until": "said", "points": []}\n{"kind": "line", "id": "S2", "at": "a", "by":
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[{"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "one\\n  two", "names": [], "until": null, "points": [], "rank": null, "check": null}\n{"kind": "li
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[{"kind": "set", "id": "S1", "at": "b", "by": "person", "rank": 1}\n{"kind": "set", "id": "S2", "at": "b", "by": "person", "check": "c"}\n]
    5 failed, 1 passed, 170 deselected in 0.50s

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    f = Path("plugins/factory/scripts/factory.py").read_text()
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    # factory's read_instructions + _rank_ok
    a = f.index("def read_instructions(text: str)")
    b = f.index("def _names_closed(")
    reader = f[a:b]
    reader = reader.replace(
        "nor null, or whose `check` is neither text nor null (485 R9). Pure.\"\"\"",
        "nor null, or whose `check` is neither text nor null (485 R9). A copy of `factory.py`'s,\n    pinned.\"\"\"")
    ta = t.index("def read_instructions(text: str)")
    tb = t.index("def _names_closed(")
    t = t[:ta] + reader + t[tb:]
    # instruction_state + _instruction_order
    a = f.index("def instruction_state(")
    b = f.index("def _open_names(")
    state = f[a:b]
    state = state.replace("`S<n>` (485 R8). Pure: the caller reads the closed and open changes.\"\"\"",
      "`S<n>` (485 R8). A copy of `factory.py`'s, pinned: the caller reads the closed and open\n    changes.\"\"\"")
    ta = t.index("def instruction_state(")
    tb = t.index("def mending(")
    t = t[:ta] + state + t[tb:]
    old = 'INSTRUCTION_UNTIL_RE = re.compile(r"^(?:lands:(\\d+)|said)$")\n'
    assert old in t
    t = t.replace(old, old + 'INSTRUCTION_RANK_RE = re.compile(r"^[1-9][0-9]*$")\n', 1) if False else t
    p.write_text(t)
    EOF
    sed -n 425,530p scripts/factory_records.py
Exit: 0
Output:
            why = "said" if close else ("landed" if landed else None)
            stale = (
                not why and lands is not None and open_names is not None
                and not _names_closed(lands, open_names)
            )  # fmt: skip
            out.append({**line, "open": why is None, "why": why,
                        "closed_at": close["at"] if close else None, "stale": bool(stale)})  # fmt: skip
        return sorted(out, key=_instruction_order)


    def _instruction_order(line: dict) -> tuple[int, int, int]:
        """A line's place: the ranked first, by rank, then by the number of its `S<n>`."""
        n = int(INSTRUCTION_ID_RE.match(line["id"]).group(1))
        return (0, line["rank"], n) if line["rank"] is not None else (1, 0, n)


    def mending(folder: Path) -> dict | None:
        """The mend `factory.py agent --task mend` recorded in `runs/step.md` as it started (233):
        `role`, `round`, `since` and `deadline`, the agent's own timeout past `since`, as stamps. None
        for any other step, a record with no `SINCE:` or none at all. Only `verdicts --record` writes

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    t = p.read_text()
    old = '''    "read_instructions", "instruction_state", "_names_closed",
    '''
    assert t.count(old) == 1
    t = t.replace(old, '''    "read_instructions", "instruction_state", "_names_closed",
        # 485: a line's rank and `set` rows, and the order ranked lines come in.
        "_rank_ok", "_instruction_order",
    ''')
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_modules.py -k "instruction or record" 2>&1 | tail -3
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed, 137 deselected in 3.37s

### Call 40

Command:
    sed -n 128,200p tests/test_status.py
Exit: 0
Output:
        tmp_path, capsys, monkeypatch
    ) -> None:
        """463 R8: with the factory's train state naming the change in its `order`, its deploy's way
        on ends with `/sdlc-factory:land`; a state that won't read names no train."""
        root = _repo(tmp_path)
        _deploys(root)
        state = root / ".git" / sdlc.factory_records.TRAIN_STATE
        state.write_text(json.dumps({"order": ["292-open-four"], "changes": {}}), encoding="utf-8")
        before = _common(root)
        data = json.loads(_status(root, capsys, monkeypatch, "--json"))
        got = {d["change"]: d for d in data["deploys"]}
        assert got["292-open-four"]["train"] is True and got["290-open-two"]["train"] is False
        assert got["292-open-four"]["said"].endswith(", then /sdlc-factory:land")
        out = _status(root, capsys, monkeypatch)
        line = next(ln for ln in out.splitlines() if "292-open-four" in ln)
        assert line.endswith("then sdlc.py deployed 292, then /sdlc-factory:land"), line
        assert _common(root) == before
        state.write_text('{"order": ["292-open-four"]}', encoding="utf-8")
        got = json.loads(_status(root, capsys, monkeypatch, "--json"))["deploys"]
        assert not any(d["train"] for d in got)

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_status.py")
    t = p.read_text()
    anchor = 'STEPS = ["./setup.sh 292", "./admin.sh 292", "./mark-done.sh"]'
    assert t.count(anchor) == 1
    new = '''def _ranked(root: Path) -> None:
        """Three rows more on `_repo()`'s ledger (485): S6, ranked 2, and S7, ranked 1 over two lines
        with how-to-check words and nothing it names, as `instruct` writes them now; and a `set` row
        giving the old line S5 rank 2."""
        rows = [
            {**_line("S6", "ranked second", []), "until": None, "rank": 2, "check": None},
            {**_line("S7", "ranked first\\nover two lines", []), "until": None, "rank": 1,
             "check": "count the seeds in ../other-repo/plan.md"},
            {"kind": "set", "id": "S5", "at": "2026-12-18T03:00:00Z", "by": "person", "rank": 2},
        ]  # fmt: skip
        ledger = root / ".git" / "sdlc-factory-supervisor.jsonl"
        with ledger.open("a", encoding="utf-8", newline="\\n") as f:
            f.write("".join(json.dumps(r) + "\\n" for r in rows))


    def test_status_lists_ranked_lines_first(tmp_path, capsys, monkeypatch) -> None:
        """485 R8: `status --json`'s `instructions` and *Your instructions* give the ranked lines
        first, by rank and then by id, then the unranked by id; a `set` row's rank counts."""
        root = _repo(tmp_path)
        _ranked(root)
        data = json.loads(_status(root, capsys, monkeypatch, "--json"))
        got = [(i["id"], i["rank"]) for i in data["instructions"]]
        assert got == [("S7", 1), ("S5", 2), ("S6", 2), ("S1", None), ("S4", None)], got
        assert data["instructions"][0]["check"] == "count the seeds in ../other-repo/plan.md"
        section = _status(root, capsys, monkeypatch).split("■ Your instructions", 1)[1]
        section = section.split("\\n■ ", 1)[0]
        at = [section.index(f"    {i}  ") for i in ("S7", "S5", "S6", "S1", "S4")]
        assert at == sorted(at), section


    def test_status_prints_rank_words_and_check(tmp_path, capsys, monkeypatch) -> None:
        """485 R10: a ranked line prints its id, `#<rank>` and the first line of its words, each
        further line indented beneath, its how-to-check words on a line of their own, and no
        `names`, `until` or pointer it lacks; an old line prints as before."""
        root = _repo(tmp_path)
        _ranked(root)
        before = _common(root)
        out = _status(root, capsys, monkeypatch)
        lines = out.split("■ Your instructions: 5", 1)[1].split("\\n■ ", 1)[0].splitlines()
        at = lines.index("    S7  #1  ranked first")
        assert lines[at + 1] == "        over two lines", lines
        assert lines[at + 2] == "        how to check: count the seeds in ../other-repo/plan.md"
        assert lines[at + 3].startswith("    S5  #2  wait for 008  · names 2026-12-18-3"), lines
        assert "    S6  #2  ranked second" in lines, lines
        s1 = next(ln for ln in lines if ln.startswith("    S1  "))
        assert s1 == "    S1  land 008 alone first  · names 008  · until said  → after:2026-12-18-3"
        assert _common(root) == before


    '''
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_status.py 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_status.py::test_status_lists_ranked_lines_first - KeyError:...
    FAILED tests/test_status.py::test_status_prints_rank_words_and_check - ValueE...
    2 failed, 4 passed in 1.72s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep('''    board show them: each open line of the supervisor ledger in the git common dir, its `id`,
        `at`, `words`, `names`, `until`, `points` and `stale` (a `lands:` change neither among
        `open_names` nor closed on `trunk`), read through `factory_records.py`'s copies; and the
        problems of reading it. Read-only: no lock is opened and nothing is written. Empty outside
        git or with no ledger."""''', '''    board show them: each open line of the supervisor ledger in the git common dir, its `id`,
        `at`, `words`, `names`, `until`, `points`, `stale` (a `lands:` change neither among
        `open_names` nor closed on `trunk`), `rank` and `check` (485), ranked lines first, read
        through `factory_records.py`'s copies; and the problems of reading it. Read-only: no lock is
        opened and nothing is written. Empty outside git or with no ledger."""''')
    rep('''    closed = [r["name"] for r in closed_changes(home, None, trunk, read=False)]
        keys = ("id", "at", "words", "names", "until", "points", "stale")''', '''    closed = [r["name"] for r in closed_changes(home, None, trunk, read=False)]
        keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check")''')
    rep('''def instruction_line(line: dict) -> str:
        """One open instruction as `status` prints it: id, words, what it names, its condition and
        any pointer."""
        points = "".join(f"  → {p}" for p in line["points"])
        stale = "  (stale: its change is gone: instruct --close it)" if line["stale"] else ""
        return (f"    {line['id']}  {line['words']}  · names {', '.join(line['names'])}"
                f"  · until {line['until']}{points}{stale}")  # fmt: skip''', '''def instruction_line(line: dict) -> str:
        """One open instruction as `status` prints it (485 R10): its id, `#<rank>` when ranked and
        the first line of its words, then what it names, its condition and any pointer, each only
        when it has one; each further line of the words indented beneath; then its how-to-check
        words on a line of their own when it has them."""
        first, *more = line["words"].split("\\n")
        rank = f"  #{line['rank']}" if line.get("rank") is not None else ""
        names = f"  · names {', '.join(line['names'])}" if line["names"] else ""
        until = f"  · until {line['until']}" if line["until"] else ""
        points = "".join(f"  → {p}" for p in line["points"])
        stale = "  (stale: its change is gone: instruct --close it)" if line["stale"] else ""
        out = [f"    {line['id']}{rank}  {first}{names}{until}{points}{stale}"]
        out += [f"        {m}" for m in more]
        if line.get("check"):
            head, *rest = line["check"].split("\\n")
            out += [f"        how to check: {head}", *(f"        {r}" for r in rest)]
        return "\\n".join(out)''')
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_status.py 2>&1 | tail -4
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 1.58s

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    for old, new in [('    first, *more = line["words"].split("\\n")', '    first, *more = line["words"].splitlines() or [""]'),
                     ('        head, *rest = line["check"].split("\\n")', '        head, *rest = line["check"].splitlines() or [""]')]:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_status.py 2>&1 | tail -2
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 1.58s

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    anchor = "def test_the_state_and_page_carry_each_open_deploy(repo: Path) -> None:"
    assert t.count(anchor) == 1
    new = '''def test_the_state_lists_ranked_instructions_first(repo: Path) -> None:
        """485 R8, R11: `state()`'s `instructions` carries each open line's `rank` and `check`, the
        ranked first by rank then id, a `set` row's rank counted, every open line listed; the band
        shows a ranked line's rank and leaves out each part a line lacks, every node by `h()`."""
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "changes")

        def line(ident: str, rank: int | None, check: str | None = None) -> dict:
            return {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
                    "words": f"words {ident}\\nsecond line", "names": [], "until": None,
                    "points": [], "rank": rank, "check": check}  # fmt: skip

        rows = [line("S1", None), line("S2", 2, "count the seeds"), line("S3", None), line("S4", 1),
                {"kind": "set", "id": "S3", "at": "2026-12-18T02:00:00Z", "by": "person",
                 "rank": 2}]  # fmt: skip
        ledger = repo / ".git" / "sdlc-factory-supervisor.jsonl"
        ledger.write_text("".join(json.dumps(r) + "\\n" for r in rows), encoding="utf-8")
        before = ledger.read_bytes()
        st = board.state(repo)
        got = [(i["id"], i["rank"], i["check"]) for i in st["instructions"]]
        assert got == [("S4", 1, None), ("S2", 2, "count the seeds"), ("S3", 2, None),
                       ("S1", None, None)], got  # fmt: skip
        assert ledger.read_bytes() == before
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        band = page.split("function instructionsBand", 1)[1].split("\\n}\\n", 1)[0]
        assert "h(" in band and "innerHTML" not in band
        assert "i.rank" in band and "i.check" in band and "i.names.length" in band, band
        assert ".instruction-words" in page and "white-space: pre-line" in page


    '''
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_board.py -k instructions 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_state_lists_ranked_instructions_first - ...
    1 failed, 1 passed, 626 deselected in 1.34s

### Call 45

Command:
    uv run --quiet --group dev pytest -q tests/test_board.py -k ranked_instructions 2>&1 | grep -E "^E" | head -5
Exit: 0
Output:
    E       AssertionError: (lines) {
    E           if (!lines || !lines.length) return null;
    E           return h("div", { class: "queue-strip" }, h("strong", {}, `your instructions: ${lines.length}`),
    E             ...lines.map((i) => h("span", {},
    E               `${i.id} · ${i.words} · names ${i.names.join(", ")} · until ${i.until}${(i.points || []).map((p) => ` → ${p}`).join("")}${i.stale ? " · stale" : ""}`)));

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    t = p.read_text()
    old = '''// The person's open instructions about the queue (434 R9), from `st.instructions` alone: each
    // line's id, words, what it names, its condition and any pointer. Every node by h().
    function instructionsBand(lines) {
      if (!lines || !lines.length) return null;
      return h("div", { class: "queue-strip" }, h("strong", {}, `your instructions: ${lines.length}`),
        ...lines.map((i) => h("span", {},
          `${i.id} · ${i.words} · names ${i.names.join(", ")} · until ${i.until}${(i.points || []).map((p) => ` → ${p}`).join("")}${i.stale ? " · stale" : ""}`)));
    }'''
    new = '''// The person's open instructions about the queue (434 R9), from `st.instructions` alone, in the
    // order the ledger's reading gives, ranked first (485 R11): each line's id, its rank when ranked,
    // its words with their line breaks, and only the parts it has: what it names, an old line's
    // condition and pointers, its how-to-check words. Every node by h().
    function instructionsBand(lines) {
      if (!lines || !lines.length) return null;
      return h("div", { class: "queue-strip" }, h("strong", {}, `your instructions: ${lines.length}`),
        ...lines.map((i) => h("span", { class: "instruction" },
          i.id,
          i.rank ? h("strong", {}, ` #${i.rank}`) : null,
          " · ",
          h("span", { class: "instruction-words" }, i.words),
          i.names.length ? ` · names ${i.names.join(", ")}` : null,
          i.until ? ` · until ${i.until}` : null,
          (i.points || []).map((p) => ` → ${p}`),
          i.stale ? " · stale" : null,
          i.check ? h("span", { class: "instruction-words" }, ` · how to check: ${i.check}`) : null)));
    }'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old_css = '''.queue-strip strong { color: inherit; }
    '''
    assert t.count(old_css) == 1
    t = t.replace(old_css, old_css + '''.instruction-words { white-space: pre-line; }
    ''')
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_board.py -k instructions 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 626 deselected in 0.76s

### Call 47

Command:
    grep -n "instruction" tests/test_board_browser.py | head; sed -n 40,45p scripts/board.py
Exit: 0
Output:
    is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
    `factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    file `/file` serves. `instructions` is the person's open instructions about the queue, as `status`
    lists them (`sdlc.instructions()`, 434): the supervisor ledger read, never locked or written.
    `deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448):
    the deploy record read, never written, each a card the page puts under Needs you, never a change.

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    t = p.read_text()
    anchor = "def test_the_factory_depends_on_sdlc_and_shares_its_version() -> None:"
    assert t.count(anchor) == 1
    new = '''INSTRUCT_HOOK = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --hook'


    def test_the_factory_has_one_hook_after_a_summary() -> None:
        """485 R13: the factory's hooks file holds a description and one hook, at a session's start
        after a context summary (`compact`), running `instruct --hook`, which points the session back
        to `prompts/orienting.md` and the open instructions; no hook before a shell call, no other
        event."""
        assert {p.name for p in (FACTORY / "hooks").iterdir()} == {"hooks.json"}
        hooks = json.loads((FACTORY / "hooks" / "hooks.json").read_text(encoding="utf-8"))
        hook = hooks["hooks"]["SessionStart"][0]["hooks"][0]
        assert hooks == {
            "description": hooks.get("description"),
            "hooks": {
                "SessionStart": [
                    {
                        "matcher": "compact",
                        "hooks": [
                            {"type": "command", "command": INSTRUCT_HOOK, "timeout": hook["timeout"]}
                        ],
                    }
                ],
            },
        }
        assert isinstance(hooks["description"], str) and hooks["description"]
        assert 0 < hook["timeout"] <= 30


    '''
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_skills.py -k "one_hook_after_a_summary" 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_skills.py::test_the_factory_has_one_hook_after_a_summary - ...
    1 failed, 573 deselected in 0.38s

### Call 49

Command:
    uv run --quiet --group dev pytest -q tests/test_skills.py -k "hook or loads_nothing" 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 572 deselected in 0.10s

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    t = p.read_text()
    old = '''    """164 R4: every part of every file is sent by some golden case, and every file and part on
        disk is one the script declares."""'''
    new = '''    """164 R4: every part of every file is sent by some golden case, and every file and part on
        disk is one the script declares: an agent's (`PROMPT_PARTS`), or one a session reads and the
        script never sends (`SESSION_PROMPTS`, 485 R14), never both."""'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''    assert sorted(p.stem for p in PROMPTS.glob("*.md")) == sorted(factory.PROMPT_PARTS)'''
    new = '''    stems = sorted([*factory.PROMPT_PARTS, *factory.SESSION_PROMPTS])
        assert sorted(p.stem for p in PROMPTS.glob("*.md")) == stems
        assert "orienting" in factory.SESSION_PROMPTS
        assert not set(factory.SESSION_PROMPTS) & set(factory.PROMPT_PARTS)'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_prompts.py -k "every_prompt_part_is_rendered" 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AttributeE...
    1 failed, 101 deselected in 0.18s

### Call 51

Command:
    grep -n "^PROMPT_PARTS" -A3 plugins/factory/scripts/factory.py; awk 'NR>9960 && /^}  # fmt: skip|^}$/ {print NR": "$0; exit}' plugins/factory/scripts/factory.py
Exit: 0
Output:
    10048:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    10049-    name: {key: frozenset(names.split()) for key, names in parts.items()}
    10050-    for name, parts in {
    10051-        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
    9982: }  # fmt: skip

### Call 52

Command:
    awk 'NR>10048 && /^}/ {print NR": "$0; exit}' plugins/factory/scripts/factory.py; sed -n 10115,10125p plugins/factory/scripts/factory.py
Exit: 0
Output:
    10094: }  # fmt: skip
    CONTRACT_TASKS = ("spec", "build", "approve")
    PART_RE = re.compile(r"^## ([a-z][a-z0-9-]*)$")


    def _prompt_file(name: str) -> dict[str, str] | str:
        """Prompt file `name`'s parts, each its lines under its `## <part>` heading with the blank
        lines around them dropped; or why it can't be sent: missing, a part missing or extra, a stray
        `$`, or a placeholder the script doesn't fill or a fill the part doesn't name
        (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);
        text mode reads a CRLF checkout as LF."""
        shown = f"prompts/{name}.md"

### Call 53

Command:
    sed -n 10090,10098p plugins/factory/scripts/factory.py
Exit: 0
Output:
                      "direction": "id words", "fix": "round rel"},
            "patch-review": {"main": "round base paths"},
            "autopilot": {"wave": "brief", "intent": "brief seed template"},
        }.items()
    }  # fmt: skip
    # The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    # mend the landing review's.
    TASK_PROMPTS = {
        "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),

### Call 54

Command:
    git show 2faee325 -- .sdlc/work/inbox.md | grep "^-" | head -40
Exit: 0
Output:
    --- a/.sdlc/work/inbox.md
    -## [2026-12-20-20] [idea] The supervisor recommends landing a ready change now or waiting for named others, with its reasons
    -
    -When a change is ready, the person decides whether to land it alone or wait for a batch, from memory. The supervisor, which runs the builds, should recommend one, with its reasons, at handback and before the landing's question: the person
    -After: 2026-12-20-19
    -Theme: factory
    -Raised 2026-12-20.
    -

### Call 55

Command:
    head -20 plugins/factory/prompts/mend.md; ls plugins/factory/prompts; grep -n "def test\|sweep" plugins/factory/README.md | grep -i "sweep" | head -5
Exit: 0
Output:
    autopilot.md
    build.md
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-review.md
    mend.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md
    1106:                                vouched and never read by the loop, only by sweep, /sdlc:status
    1114:one whose exit was missed. Each removes its own file as it exits; `sweep`, `/sdlc:status` and the
    1459:(`sweep`, read-only, from `runs/owed.md` and the busy locks, which the build skill reads after a

### Call 56

Command:
    grep -n "^def acceptance\|^def _check_sections\|def checks_of" -A25 scripts/sdlc.py | grep -n "sh\b\|_sh(\|\"sh\"\|run(" | head; git log --oneline -3 --diff-filter=A -- '.sdlc/work/*/checks.md' | head -3
Exit: 0
Output:
    18:1900-    sh = False
    22:1904-                fence, sh = [], bool(SH_FENCE_RE.match(line))
    24:1906-                if sh:
    d7fb1527 A change with a done patch round lands in one commit step
    cb91beb3 An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen
    27765856 The factory stops reading `gate_jobs`, so the next release can be cut

### Call 57

Command:
    git log --all --format=%h -1 --diff-filter=D -- '.sdlc/work/*/checks.md' | xargs -I{} git show {}^ --stat --format= -- '.sdlc/work/*/checks.md' | head -3
Exit: 0
Output:
     .../checks.md                                      | 35 ++++++++++++++++++++++
     1 file changed, 35 insertions(+)

### Call 58

Command:
    c=$(git log --all --format=%h -1 --diff-filter=D -- '.sdlc/work/*/checks.md') && git show "$c^" --name-only --format= -- '.sdlc/work/*/checks.md' | head -1 | xargs -I{} git show "$c^:{}" | head -40
Exit: 0
Output:
    grep -q "REUSED GATE:" plugins/factory/README.md &&
    grep -q "land_rest" plugins/factory/README.md &&
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'reuses no round gate' &&
    grep -qF 'land_rest = "make rest"' docs/REFERENCE.md &&
    grep -qF 'gate=<kind>' docs/REFERENCE.md &&
    grep -q "saved_s" docs/REFERENCE.md &&
    grep -q "commands.land_rest" docs/REFERENCE.md &&
    grep -q "gate_reused" plugins/factory/skills/land/SKILL.md &&
    grep -q "land_rest" plugins/factory/skills/land/SKILL.md &&
    grep -qF 'reusable_gate()' AGENTS.md &&
    grep -qF 'check.sh --rest' docs/CONTRIBUTING.md &&
    grep -qF 'check.sh --rest' .sdlc/SDLC.md &&
    grep -qF 'land_rest = "./check.sh --rest"' .sdlc/config.toml &&
    grep -qF 'check.sh --rest' tests/round_gate.py &&
    grep -q -- "--rest" check.sh &&
    ! grep -qF 'The landing still runs `check`' plugins/factory/README.md docs/REFERENCE.md \
      plugins/factory/skills/land/SKILL.md AGENTS.md docs/CONTRIBUTING.md .sdlc/SDLC.md \
      .sdlc/config.toml tests/round_gate.py check.sh &&
    ! grep -qF 'still run `check`, so nothing lands less checked' docs/REFERENCE.md
    ```

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep('''**What the person said about the queue is in the repo, not this session's memory.** After a
    context summary, and before a step on a change or seed, read the open lines of the supervisor
    ledger (*Words about the queue*, below) with `instruct --list`, and act on what they say: a hold
    through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines naming
    the change it reads.''', '''**What the person said about the queue is in the repo, not this session's memory.** After a
    context summary, and before a step on a change or seed, read the open lines of the supervisor
    ledger (*Words about the queue*, below) with `instruct --list`, and act on what they say: a hold
    through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines naming
    the change it reads.

    **Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build and again after a
    context summary, when the factory's hook names it, and give the update it describes after every
    turn that did work: where things stand and what's next for the person, led by their ranked
    instructions. It says how to read and judge; this skill still says what to run.''')
    rep('''When the person tells you something about the queue rather than one running change (*hold 431
    until we've read 430's design*, *land 430 alone first*, *seed 2026-12-18-3 waits for 430*), it is
    an instruction, and it goes in the supervisor ledger, in the git common dir, where it outlives
    this session's context. Record the mechanism first where one carries its effect: a hold through
    `hold` (the hold path above), a direction through `tell`, a seed's wait as an `After:` line
    through the register's skills. Then `Write` their words, as they gave them, on one line, to
    `.sdlc/reports/instruction.md` in the main checkout, and run:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --names <ids> --until <condition> --points <pointer>
    ```

    `--names` is the change numbers and seed ids it names, comma-separated; `--until` is
    `lands:<NNN>`, an open change whose landing ends it, or `said`, until the person says so;
    `--points` (repeatable, or left out) is the mechanism you recorded it by: `hold:<NNN>`,
    `depends_on:<NNN>`, `direction:<NNN>/R<n>` or `after:<seed id>`. It appends a line with the next
    `S<n>` and removes the words file. Say back the `id` and the `words` it reports, exactly. Never
    put the words on a command line, never write words they didn't give, and never edit the ledger.
    A refusal is reported, and nothing is written. When the person says a line is done:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --close <S<n>>
    ```

    Read the open lines with:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    ```

    A `stale` line names a `lands:` change that was dropped: ask the person whether to close it.''',
    '''When the person tells you something about the queue rather than one running change (*hold 431
    until we've read 430's design*, *land 430 alone first*, *refactor the deploy handling*), it is an
    instruction, and it goes in the supervisor ledger, in the git common dir, where it outlives this
    session's context. Record it only on the person's words. Record the mechanism first where one
    carries its effect: a hold through `hold` (the hold path above), a direction through `tell`, a
    seed's wait as an `After:` line through the register's skills. Then `Write` their words, as they
    gave them and of any length, to `.sdlc/reports/instruction.md` in the main checkout. Draft
    how-to-check words from what the repo already has (a command, a file, a count `status` gives),
    show them to the person beside their words, and `Write` them, as shown, to
    `.sdlc/reports/instruction-check.md` there; with none, write no file. Then run:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --rank <n> --names <ids>
    ```

    `--rank` is the rank the person gave it, 1 at the top, which makes it a focus item; leave it out
    for a standing instruction, applied as written. `--names` is the change numbers and seed ids it
    names, comma-separated, left out when it names none: `start` shows a line beside each change or
    seed it names. It appends a line with the next `S<n>` and removes both files. Say back the `id`,
    `words`, `rank` and `check` it reports, exactly. Never put the words on a command line, never write
    words they didn't give, and never edit the ledger. A refusal is reported, and nothing is written.
    When the person re-ranks a line (`none` unranks it), or gives it new how-to-check words, through
    the check file:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n>
    ```

    When the person says a line is done (you may propose it, never decide it):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --close <S<n>>
    ```

    Read the open lines, ranked first, with:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    ```

    A `stale` line, written before ranks, names a `lands:` change that was dropped: ask the person
    whether to close it.''')
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_skills.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 87%]
    ......................................................................   [100%]
    574 passed in 2.83s

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md")
    t = p.read_text()
    old = '''`instruct --list` reads the person's open instructions about the queue (*land 430 alone first*),
    from the supervisor ledger in the git common dir: each line's `id`, `words`, the change numbers
    and seed ids it `names`, its `until` and its `points`. Run it again after a context summary, and
    before a step on a change or seed a line names, then act on what it shows: a line naming a change
    in the batch is shown with that change in Step 1, in the person's words. It records and never
    acts: a line that should stop a run does it through a hold, never through the ledger itself.'''
    new = '''`instruct --list` reads the person's open instructions about the queue (*land 430 alone first*),
    from the supervisor ledger in the git common dir, ranked first: each line's `id`, `words`, its
    `rank` (1 at the top; none for a standing instruction), its how-to-check words (`check`) and the
    change numbers and seed ids it `names`. Run it again after a context summary, and before a step on
    a change or seed a line names, then act on what it shows: a line naming a change in the batch is
    shown with that change in Step 1, in the person's words. It records and never acts: a line that
    should stop a run does it through a hold, never through the ledger itself. Whether to land now or
    wait, and the update after the train ends, are the factory's `prompts/orienting.md`
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing and
    again after a context summary.'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "until\|points" plugins/factory/skills/land/SKILL.md | head
Exit: 0
Output:
    33:starts the landing's agents, until the batch is landed or a stop needs the person. Each change's commit carries `Sdlc-Landed: by=person`, or `by=auto` when the
    43:included) until the harness says the loop has exited.
    195:**Do nothing until the person says yes.** Approval is for this batch only. `leave one out` is
    203:it as plain text. That is not a second approval, and nothing is written until Step 3. Then Step 3,
    296:  A red tip is bisected by prefix, at most ⌈log₂ n⌉ more gates, until the change at fault is

### Call 61

Command:
    sed -n 1,30p plugins/factory/skills/land/SKILL.md | grep -n "Read\|allowed"; sed -n 1,40p plugins/factory/skills/build/SKILL.md | grep -n "  - Read\|allowed"
Exit: 0
Output:
    5:allowed-tools:
    6:  - Read
    5:allowed-tools:
    6:  - Read

### Call 62

Command:
    sed -n 910,925p plugins/factory/README.md; sed -n 1498,1506p plugins/factory/README.md; grep -n "hooks\|SessionStart" plugins/factory/README.md | head
Exit: 0
Output:
    (`build.md`, `review.md`, `land-review.md` …) and `common.md` for what several share. Each file's
    `## <part>` sections are the pieces the script picks and joins, one line each, and what varies is a
    placeholder, `${round}`, which the script fills (`$$` is a literal `$`). A wording change is an
    edit there, not in the script. The prompts are read only from the plugin itself, never from a
    host's `.sdlc/`, so every repo's agents read the same text. A file whose parts or placeholders
    don't match what the script fills refuses the step, naming the file and the part, before any
    session starts.

    **The UI and UX reviewers** run only in a repo that declares a front end (`[ui]`, below), and only
    on a round whose diff touches its `paths`; once one round runs them, the later ones do too. They
    overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    a rule there, not here.

    The person's writes mid-run, `tell` into a change's `decisions.md` and `instruct` into the
    supervisor ledger (`cmd_instruct()`), stay in `factory.py`, each refused in an agent's session.

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, the landing's probe, and `claude`) gets its environment from one helper,
    1363:into (`sdlc`'s `scripts/`, `templates/`, `guide/`, `hooks/` and `.claude-plugin/`, the factory's

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep('''**Your instructions about the queue.** What you tell the supervisor about the queue rather than one
    running change (*hold 431 until we've read 430's design*, *land 430 alone first*, *seed X waits
    for Y*) is kept in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir,
    beside the train's state, so it never rides a change's branch and outlives the session's context.
    The supervisor writes your words to `.sdlc/reports/instruction.md` in the main checkout, and
    `factory.py instruct --names <ids> --until <lands:NNN|said> [--points <pointer>]` appends a line
    `S<n>`: your words, the change numbers and seed ids it names, the condition that ends it and, where
    a mechanism carries its effect, a pointer at it (`hold:<NNN>`, `depends_on:<NNN>`,
    `direction:<NNN>/R<n>`, `after:<seed id>`), each checked before anything is written. `instruct
    --close S<n>` ends a line when you say so, and a `lands:<NNN>` line reads closed once that change's
    `Close` commit is on the base branch: read, never written, so the file only grows. `instruct
    --list` prints the open lines, writing nothing. `/sdlc:status` shows them under *Your
    instructions*, the board in a band of its own, `start` the lines naming its change or seed, and
    `land --close`'s `released` the lines naming each change it releases. The ledger records and
    reminds, and never acts: a line that should stop a run does it through `hold` or `depends_on:`.
    `instruct` refuses inside an agent's own session, as `tell` does, and never takes your words on
    its command line.''', '''**Your instructions about the queue.** What you tell the supervisor about the queue rather than one
    running change (*hold 431 until we've read 430's design*, *land 430 alone first*, *refactor the
    deploy handling*) is kept in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git
    common dir, beside the train's state, so it never rides a change's branch and outlives the
    session's context. The supervisor writes your words, free form and of any length, to
    `.sdlc/reports/instruction.md` in the main checkout, and the how-to-check words it drafted from
    what the repo has and showed you to `.sdlc/reports/instruction-check.md`; then `factory.py
    instruct [--rank <n>] [--names <ids>]` appends a line `S<n>`: your words, its rank, its
    how-to-check words, stored as given and never run by the script, and the change numbers and seed
    ids it names, if any. A ranked line (1 at the top) is a focus item, which the supervisor's update
    leads with; an unranked one is a standing instruction, applied as written. `instruct --set S<n>
    --rank <n|none>` re-ranks a line, or, with the check file written, gives it new how-to-check words:
    a `set` row, the latest winning, nothing earlier rewritten. `instruct --close S<n>` ends a line
    when you say so, and a line written before ranks whose `until` is `lands:<NNN>` still reads closed
    once that change's `Close` commit is on the base branch: read, never written, so the file only
    grows. `instruct --list` prints the open lines, ranked first, writing nothing. `/sdlc:status`
    shows them under *Your instructions*, the board in a band of its own, `start` the lines naming its
    change or seed, and `land --close`'s `released` the lines naming each change it releases. The
    ledger records and reminds, and never acts: a line that should stop a run does it through `hold`
    or `depends_on:`. `instruct`, `--set` and `--close` refuse inside an agent's own session, as `tell`
    does, and never take your words on their command line.

    **The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a
    session reads, not one `factory.py` hands an agent: the build and land skills name it, and it says
    how the supervisor reads where things stand (`status`, `sweep`, `train`, `instruct --list` and each
    instruction's how-to-check words), picks what comes next, weighs landing now or waiting, and gives
    you an update after every turn that did work, in three parts: your ranked instructions, where
    things stand, and what's next for you. A context summary cuts a skill's text, so the factory's one
    hook, `hooks/hooks.json`, runs `factory.py instruct --hook` at a session's start after a summary
    (the `compact` matcher): it prints the file's path and the open instructions, ranked first, into
    the session's context, writes nothing, and prints nothing inside an agent's own session.''')
    rep('''don't match what the script fills refuses the step, naming the file and the part, before any
    session starts.''', '''don't match what the script fills refuses the step, naming the file and the part, before any
    session starts. One file is the session's own, never sent: `orienting.md`, the supervisor's
    (`SESSION_PROMPTS`, *The supervisor keeps you oriented*).''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (path, old[:60])
            t = t.replace(old, new)
        p.write_text(t)

    edit("docs/REFERENCE.md", [
    ('''**Your instructions.** With `sdlc-factory`'s supervisor ledger holding open lines, `sdlc.py
    status` prints `■ Your instructions` after `■ Next up`: each line's id, the person's words, what it
    names, its condition and any pointer, a section of its own, never under *Needs you*
    (`plugins/factory/README.md`, *Your instructions about the queue*).''',
    '''**Your instructions.** With `sdlc-factory`'s supervisor ledger holding open lines, `sdlc.py
    status` prints `■ Your instructions` after `■ Next up`, the ranked lines first, by rank: each
    line's id, `#<rank>` when ranked, the person's words (each further line indented beneath), what it
    names, an older line's condition and pointers, each only when present, and its how-to-check words
    on a line of their own, a section of its own, never under *Needs you* (`plugins/factory/README.md`,
    *Your instructions about the queue*).'''),
    ('''  state and the records ledger, never in a tree. The supervisor writes the words to
      `.sdlc/reports/instruction.md` in the main checkout, and `factory.py instruct --names <ids>
      --until <lands:NNN|said>` appends `{"kind": "line", "id": "S<n>", "at", "by": "person",
      "words", "names", "until", "points"}`, under its own lock; `--points` names the hold,
      `depends_on:`, direction or `After:` line that carries its effect, each checked first. `instruct
      --close S<n>` appends a `close` row, and a `lands:<NNN>` line reads closed once that change's
      `Close` commit is on the base branch, never by a rewrite. `instruct --list` prints the open
      lines. `/sdlc:status` lists them under *Your instructions* (and `status --json` as
      `instructions`), the board in a band, each read through core's copies in
      `scripts/factory_records.py` and never written; a `lands:` line whose change was dropped is
      `stale`. The ledger records and never acts. `instruct` refuses inside an agent's session, as
      `tell` does.''',
    '''  state and the records ledger, never in a tree. The supervisor writes the words, of any length,
      to `.sdlc/reports/instruction.md` in the main checkout, and any how-to-check words to
      `.sdlc/reports/instruction-check.md` beside it, and `factory.py instruct [--rank <n>] [--names
      <ids>]` appends `{"kind": "line", "id": "S<n>", "at", "by": "person", "words", "names", "until":
      null, "points": [], "rank", "check"}`, under its own lock: `rank` a whole number of at least 1
      or null, `check` the how-to-check words, stored as given and never run, or null. `instruct --set
      S<n> --rank <n|none>`, with or without the check file, appends `{"kind": "set", "id", "at",
      "by": "person"}` with the `rank` or `check` it gives, the latest winning per field. `instruct
      --close S<n>` appends a `close` row, and a line written before ranks whose `until` is
      `lands:<NNN>` reads closed once that change's `Close` commit is on the base branch, never by a
      rewrite. `instruct --list` prints the open lines, ranked first. `/sdlc:status` lists them under
      *Your instructions* (and `status --json` as `instructions`, each with `rank` and `check`), the
      board in a band, each read through core's copies in `scripts/factory_records.py` and never
      written; an old `lands:` line whose change was dropped is `stale`. The ledger records and never
      acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
      factory's one hook, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a
      context summary: it prints the path of `prompts/orienting.md` and the open lines into the
      session's context, writes nothing, and prints nothing inside an agent's session.'''),
    ])
    edit("docs/FEATURES.md", [
    ('''- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*), kept by `factory.py instruct` in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir: their words from a file, the ids they name, and the condition that ends each (`lands:<NNN>` or `said`), pointing at the hold, `depends_on:`, direction or `After:` line that carries its effect. It records and never acts; status, the board, `start` and the landing's `released` show the open lines, and the build and land skills read them after a context summary. Never an agent's, which it refuses. Specified: `plugins/factory/README.md`. Depends on: `factory`, `tell`.''',
    '''- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), kept by `factory.py instruct` in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir: their words from a file, free form and of any length, an optional rank (`--rank`, 1 at the top, a focus item; none, a standing instruction), optional how-to-check words from a second file, stored unread, and the ids they name, if any. `instruct --set` re-ranks a line or gives it new how-to-check words; `--close` ends one. It records and never acts; status, the board, `start` and the landing's `released` show the open lines, ranked first. Never an agent's, which it refuses. Specified: `plugins/factory/README.md`. Depends on: `factory`, `tell`.
    - **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: what to read, the order of picks, landing now or waiting, and the three-part update (focus, where things stand, next for you) after every turn that did work. The factory's one hook, at a session's start after a context summary (`instruct --hook`), points the session back to it with the open instructions. Specified: `plugins/factory/README.md`. Depends on: `instruct`.'''),
    ])
    edit("AGENTS.md", [
    ('''`instruct` is the person's write about the queue, their words from a file as a line of the
    supervisor ledger in the git common dir (`SUPERVISOR_LEDGER`, `cmd_instruct()`, 434), refused
    there too, a record that never acts and decides nothing, so no write before a WAIT; every''',
    '''`instruct` is the person's write about the queue, their words from a file as a line of the
    supervisor ledger in the git common dir, with an optional rank and how-to-check words, which
    `--set` changes by a row of its own (`SUPERVISOR_LEDGER`, `cmd_instruct()`, 434, 485), refused
    there too, a record that never acts and decides nothing, so no write before a WAIT; the factory's
    one hook, `SessionStart` with the `compact` matcher, runs `instruct --hook`, which points a
    session back to the supervisor's `prompts/orienting.md` (`SESSION_PROMPTS`, never sent to an
    agent) and the open lines after a context summary, writes nothing and prints nothing in an agent's
    session; every'''),
    ])
    EOF
    uv run --quiet --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -15
Exit: 0
Output:
    .....................                                                    [100%]
    21 passed in 0.88s

### Call 65

Command:
    grep -n "^def command_audit" -A30 plugins/factory/scripts/factory.py | head -45
Exit: 0
Output:
    11005-        log.unlink(missing_ok=True)
    11006-    stdout = getattr(done, "stdout", None)
    11007-    ran = ran_shell_calls(stdout) if isinstance(stdout, str) else None
    11008-    missed = (ran or 0) - logged
    11009-    if missed <= 0:
    11010-        return None
    11011-    off = {"version": plan["version"], "missed": missed, "at": _utc_now()}
    11012-    with suppress(OSError):
    11013-        (plan["where"] / COMMAND_SLOTS_OFF).write_text(json.dumps(off) + "\n", encoding="utf-8",
    11014-                                                       newline="\n")  # fmt: skip
    11015-    return (
    11016-        f"{missed} of the session's {ran} commands ran without taking their slot, so "
    11017-        f"per-command holds are off for claude {plan['version']}: its sessions hold their weight "
    11018-        "whole, as before"
    11019-    )
    11020-
    11021-
    11022-@contextmanager
    11023-def agent_hold(
    11024-    root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (path, old[:60])
            t = t.replace(old, new)
        p.write_text(t)
    edit("plugins/factory/README.md", [('''things stand, and what's next for you. A context summary cuts a skill's text, so the factory's one
    hook, `hooks/hooks.json`, runs''', '''things stand, and what's next for you. A context summary cuts a skill's text, so the one hook in
    the factory's `hooks/hooks.json` runs''')])
    edit("docs/REFERENCE.md", [('''  acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
      factory's one hook, `SessionStart` with the `compact` matcher, runs''', '''  acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
      one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs''')])
    edit("AGENTS.md", [('''there too, a record that never acts and decides nothing, so no write before a WAIT; the factory's
    one hook, `SessionStart` with the `compact` matcher, runs''', '''there too, a record that never acts and decides nothing, so no write before a WAIT; the one hook
    in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs''')])
    edit("docs/FEATURES.md", [('''The factory's one hook, at a session's start after a context summary''', '''The one hook in the factory's `hooks/hooks.json`, at a session's start after a context summary''')])
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 67

Command:
    cat >> .sdlc/work/485-supervisor-keeps-the-person-oriented/checks.md <<'EOF'

    ## The docs say the new instruct

    R29: no doc or factory skill still gives the old `--until` or `--points` form, the README and the
    reference name `--set` and `--rank`, and AGENTS.md and the README name the `compact` hook and
    `instruct --hook`; only a revert of the wording could fail it.

    ```sh
    ! tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'instruct --names <ids> --until' &&
    ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'instruct --names <ids> --until' &&
    ! tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'instruct --names <ids> --until' &&
    ! tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'instruct --names <ids> --until' &&
    ! grep -rqF 'instruct --names <ids> --until' plugins/factory/skills &&
    ! grep -rqF -- '--points <pointer>' AGENTS.md docs/REFERENCE.md docs/FEATURES.md plugins/factory/README.md plugins/factory/skills &&
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'instruct --set S<n>' &&
    grep -qF -- '--rank' plugins/factory/README.md &&
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'instruct --set S<n>' &&
    grep -qF -- '--rank' docs/REFERENCE.md &&
    grep -qF '`compact` matcher' AGENTS.md &&
    grep -qF 'instruct --hook' AGENTS.md &&
    grep -qF '`compact` matcher' plugins/factory/README.md &&
    grep -qF 'instruct --hook' plugins/factory/README.md
    ```
    EOF
    grep -c "^## " .sdlc/work/485-supervisor-keeps-the-person-oriented/checks.md
Exit: 0
Output:
    14

### Call 68

Command:
    python3 -c "
    import re, subprocess, sys
    t = open('.sdlc/work/485-supervisor-keeps-the-person-oriented/checks.md').read()
    bad = 0
    for name, block in re.findall(r'^## (.+?)\n.*?\`\`\`sh\n(.*?)\`\`\`', t, re.S | re.M):
        r = subprocess.run(['sh', '-c', block])
        print(r.returncode, name)
        bad += r.returncode != 0
    sys.exit(bad)
    "
Exit: 0
Output:
    0 The orienting prompt
    0 What to read
    0 Counted and read
    0 The order of picks
    0 Landing now or waiting
    0 Noise to filter
    0 When to update
    0 The update
    0 Standing instructions
    0 How to check
    0 Recording instructions
    0 Claude Code's own features
    0 After a summary
    0 The docs say the new instruct

### Call 69

Command:
    grep -rln "cmd_instruct\|instruction_line\|\"until\"\|instructionsBand\|INSTRUCTION_" tests scripts plugins | sort
Exit: 0
Output:
    plugins/factory/README.md
    plugins/factory/scripts/factory.py
    plugins/factory/scripts/landing.py
    plugins/factory/scripts/parking.py
    scripts/board.html
    scripts/factory_records.py
    scripts/sdlc.py
    tests/test_archive.py
    tests/test_board.py
    tests/test_factory_park.py
    tests/test_land.py
    tests/test_machine.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_retro.py
    tests/test_setup_lifecycle.py
    tests/test_status.py
    tests/test_supervisor.py

### Call 70

Command:
    grep -n "cmd_instruct\|instruction_line\|INSTRUCTION_\|instructions" plugins/factory/scripts/landing.py plugins/factory/scripts/parking.py tests/test_land.py | head
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3122:    `instructions`, the person's open lines in the supervisor ledger naming it (434 R11), each
    plugins/factory/scripts/landing.py:3126:    lines, said = factory.open_instructions(root, base)
    plugins/factory/scripts/landing.py:3142:                      "instructions": factory.instructions_naming(lines, name)}  # fmt: skip
    tests/test_land.py:6111:    # 434 R11: each item names the person's open instructions about it, none here.
    tests/test_land.py:6113:        {"change": "002-held", "approves": "build", "starts": True, "why": [], "instructions": []},
    tests/test_land.py:6114:        {"change": "003-plain", "approves": None, "instructions": []},
    tests/test_land.py:6120:            "instructions": [],

### Call 71

Command:
    uv run --quiet --group dev pytest -q tests/test_supervisor.py tests/test_status.py tests/test_modules.py tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_windows.py
Exit: 1
Output:
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    ........................................................................ [ 98%]
    ................                                                         [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [427] == []
    E
    E         Left contains one more item: 427
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [4...
    1 failed, 1239 passed in 54.31s

### Call 72

Command:
    sed -n 421,432p AGENTS.md
Exit: 0
Output:
    the records ledger first, so `session_edits()` reads a change chaining through those rows as the
    person's, never the agent's, and refuses inside an agent's session (`AGENT_SESSION_ENV`);
    `instruct` is the person's write about the queue, their words from a file as a line of the
    supervisor ledger in the git common dir, with an optional rank and how-to-check words, which
    `--set` changes by a row of its own (`SUPERVISOR_LEDGER`, `cmd_instruct()`, 434, 485), refused
    there too, a record that never acts and decides nothing, so no write before a WAIT; the one hook
    in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook`, which points a
    session back to the supervisor's `prompts/orienting.md` (`SESSION_PROMPTS`, never sent to an
    agent) and the open lines after a context summary, writes nothing and prints nothing in an agent's
    session; every
    heavy step (a gate, `check`, `precheck`, `accept`, or an agent's each Bash call, per command by
    default, through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and

### Call 73

Command:
    uv run --quiet --group dev pytest -q tests/test_feature_map.py
Exit: 1
Output:
    ..........F..                                                            [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [430] == []
    E
    E         Left contains one more item: 430
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [4...
    1 failed, 12 passed in 1.02s

### Call 74

Command:
    sed -n 428,433p AGENTS.md
Exit: 0
Output:
    `instruct --hook`, which points a session back to the supervisor's `prompts/orienting.md`
    (`SESSION_PROMPTS`, never sent to an agent) and the open lines after a context summary, writes
    nothing and prints nothing in an agent's session; every heavy step (a gate, `check`, `precheck`, `accept`, or an agent's each Bash call, per command by
    default, through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and
    `command-run`, a call's own timeout raised by its wait by a `PreToolUse` hook, `command-timeout`,
    the session whole wherever that can't be relied on, `command_slots()`, 363, 374) holds

### Call 75

Command:
    uv run --quiet --group dev pytest -q tests/test_feature_map.py
Exit: 1
Output:
    ..........F..                                                            [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [431] == []
    E
    E         Left contains one more item: 431
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [4...
    1 failed, 12 passed in 0.34s

### Call 76

Command:
    uv run --quiet --group dev pytest -q tests/test_feature_map.py
Exit: 1
Output:
    ..........F..                                                            [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [432] == []
    E
    E         Left contains one more item: 432
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [4...
    1 failed, 12 passed in 0.33s

### Call 77

Command:
    uv run --quiet --group dev pytest -q tests/test_feature_map.py
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 0.34s

### Call 78

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . && claude plugin validate --strict plugins/factory
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it r

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 79

Command:
    uv run --quiet --group dev pytest -q tests/test_board.py tests/test_land.py -k "instruction or released or band or page or state"
Exit: 0
Output:
    .........sss.........ss..................................s.sssssssss..s. [ 20%]
    ......................s......................................ss......... [ 40%]
    ss.....s.........ss..............ss......sssssssss..s................sss [ 60%]
    ss.ss..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s.... [ 80%]
    ....................................................................     [100%]
    288 passed, 68 skipped, 558 deselected in 18.31s

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/485-supervisor-keeps-the-person-oriented/plan.md")
    t = p.read_text()
    old = '''- `plugins/factory/scripts/factory.py`: the ledger reader takes `rank`, `check` and `set` rows
      (`read_instructions()`, a new `_instruction_fields_ok()`); `instruction_state()` applies `set`
      rows (latest wins per field, an orphan ignored) and sorts ranked first; `open_instructions()`'''
    new = '''- `plugins/factory/scripts/factory.py`: the ledger reader takes `rank`, `check` and `set` rows
      (`read_instructions()`, a new `_rank_ok()`); `instruction_state()` applies `set` rows (latest
      wins per field, an orphan ignored) and sorts ranked first (`_instruction_order()`), both new
      helpers copied and named in `test_modules.py`'s `RECORD_NAMES`; `open_instructions()`'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''3. **`--set`** (R5): `cmd_instruct_set()`, under the ledger's lock through `refuse`.'''
    new = '''3. **`--set`** (R5): `cmd_instruct_set()`. As `--close` does, the agent's-session refusal is
       decided before the lock; so are a bad rank and nothing to set, which don't depend on the
       ledger; a line that isn't there or is closed is decided under the lock, through `refuse`.
       Each writes nothing.'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''- R12: `test_the_hook_points_back_and_is_silent_in_an_agents_session` (in-process `main()`, inside
      a repo, with an unreadable ledger, outside git, and in an agent's session).'''
    new = '''- R12: `test_the_hook_points_back_and_is_silent_in_an_agents_session` (in-process `main()`, inside
      a repo with no ledger, with open lines and a garbled row, with the ledger a folder, outside git,
      and in an agent's session; the git common dir's files compared before and after).
    - R9 for `factory.py` alone, beside the pin: `test_set_rows_apply_and_bad_ones_are_problems`.
    - `cli_instruct` refuses `--names`/`--rank` with `--close`, `--list` or `--hook`, and `--names`
      with `--set`, as the spec's Design says.'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_supervisor.py")
    t = p.read_text()
    anchor = "# ---------------------------------------------------------------- R2, R3: refusals"
    assert t.count(anchor) == 1
    new = '''@pytest.mark.parametrize("argv", [
        ["--list", "--names", "8"], ["--close", "S1", "--rank", "1"], ["--hook", "--rank", "1"],
        ["--set", "S1", "--names", "8"],
    ])  # fmt: skip
    def test_the_forms_that_take_no_line_refuse_its_flags(tmp_path, capsys, monkeypatch, argv) -> None:
        """485 R6: `--names` and `--rank` go with a new line: refused with `--list`, `--close` or
        `--hook`, and `--names` with `--set`, writing nothing and leaving the words file."""
        root, tree = _scene(tmp_path)
        path = _words(root)
        monkeypatch.chdir(root)
        monkeypatch.setattr(factory.sys, "argv", ["factory.py", "instruct", *argv])
        capsys.readouterr()
        assert factory.main() == 1
        assert json.loads(capsys.readouterr().out)["refusals"]
        assert _bytes(root) is None and path.exists()


    '''
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_supervisor.py -k forms_that_take_no_line
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 34 deselected in 0.86s

### Call 82

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    432 files already formatted

### Call 83

Command:
    uv run --quiet --group dev pytest -q tests/test_supervisor.py tests/test_status.py tests/test_modules.py tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 23%]
    ........................................................................ [ 28%]
    ........................................................................ [ 34%]
    ........................................................................ [ 40%]
    ........................................................................ [ 46%]
    ........................................................................ [ 52%]
    ........................................................................ [ 57%]
    ........................................................................ [ 63%]
    ........................................................................ [ 69%]
    ........................................................................ [ 75%]
    ........................................................................ [ 81%]
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 98%]
    ....................                                                     [100%]
    1244 passed in 53.79s

### Call 84

Command:
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_skills.py
     M tests/test_status.py
     M tests/test_supervisor.py
    ?? .sdlc/work/485-supervisor-keeps-the-person-oriented/
    ?? plugins/factory/hooks/
    ?? plugins/factory/prompts/orienting.md

## Run 2

Session: 856ba276-5c14-4944-81ea-a34da81d27c8
Task: direct

### Call 1

Command:
    cat .sdlc/work/485-supervisor-keeps-the-person-oriented/decisions.md; ls .sdlc/work/485-supervisor-keeps-the-person-oriented/build 2>/dev/null; git status --short
Exit: 75
Output:
    485-supervisor-keeps-the-person-oriented: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 2

Command:
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_skills.py
     M tests/test_status.py
     M tests/test_supervisor.py
    ?? .sdlc/work/485-supervisor-keeps-the-person-oriented/
    ?? plugins/factory/hooks/
    ?? plugins/factory/prompts/orienting.md

## Run 3

Session: 856ba276-5c14-4944-81ea-a34da81d27c8
Task: decided

### Call 1

Command:
    grep -n "R30\|added by" .sdlc/work/485-supervisor-keeps-the-person-oriented/spec.md; grep -n "^### Landing now or waiting" -A30 plugins/factory/prompts/orienting.md | grep -n "### Noise"
Exit: 0
Output:
    103:29. R30. `plugins/factory/prompts/orienting.md`'s *Reading and judging* part has a `### One change or several` section, beside `### Landing now or waiting`, saying that before filing a seed or drafting an intent the supervisor decides w
    25:92-### Noise to filter

### Call 2

Command:
    cat >> .sdlc/work/485-supervisor-keeps-the-person-oriented/checks.md <<'EOF'

    ## One change or several

    R30 (added by D2): beside the landing judgment, the judgment of whether work is one change or
    several before a seed is filed or an intent drafted; only a revert of the wording could fail it.

    ```sh
    grep -qx "### One change or several" plugins/factory/prompts/orienting.md &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'before filing a seed or drafting an intent' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'pass or fail together' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'only where' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'open calls' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'contract or sensitive-path risk' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF "need for the person's eyes at landing" &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'hold the others back' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'size alone is never a reason' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'small related parts' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'stay grouped' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'joins what was split back into one train' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'costs reviews and stops but not gates'
    ```
    EOF
    grep -c "^## " .sdlc/work/485-supervisor-keeps-the-person-oriented/checks.md
Exit: 0
Output:
    15

### Call 3

Command:
    python3 -c "
    import re, subprocess, sys
    t = open('.sdlc/work/485-supervisor-keeps-the-person-oriented/checks.md').read()
    bad = 0
    for name, block in re.findall(r'^## (.+?)\n.*?\`\`\`sh\n(.*?)\`\`\`', t, re.S | re.M):
        r = subprocess.run(['sh', '-c', block])
        print(r.returncode, name)
        bad += r.returncode != 0
    sys.exit(bad)
    "
Exit: 1
Output:
    0 The orienting prompt
    0 What to read
    0 Counted and read
    0 The order of picks
    0 Landing now or waiting
    0 Noise to filter
    0 When to update
    0 The update
    0 Standing instructions
    0 How to check
    0 Recording instructions
    0 Claude Code's own features
    0 After a summary
    0 The docs say the new instruct
    1 One change or several

### Call 4

Command:
    python3 -c "
    import re, subprocess, sys
    t = open('.sdlc/work/485-supervisor-keeps-the-person-oriented/checks.md').read()
    bad = 0
    for name, block in re.findall(r'^## (.+?)\n.*?\`\`\`sh\n(.*?)\`\`\`', t, re.S | re.M):
        r = subprocess.run(['sh', '-c', block])
        print(r.returncode, name)
        bad += r.returncode != 0
    sys.exit(bad)
    "
Exit: 0
Output:
    0 The orienting prompt
    0 What to read
    0 Counted and read
    0 The order of picks
    0 Landing now or waiting
    0 Noise to filter
    0 When to update
    0 The update
    0 Standing instructions
    0 How to check
    0 Recording instructions
    0 Claude Code's own features
    0 After a summary
    0 The docs say the new instruct
    0 One change or several

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old)
        p.write_text(t.replace(old, new))
    edit("docs/FEATURES.md", "what to read, the order of picks, landing now or waiting, and the three-part update",
         "what to read, the order of picks, one change or several, landing now or waiting, and the three-part update")
    edit("plugins/factory/README.md", "instruction's how-to-check words), picks what comes next, weighs landing now or waiting, and gives",
         "instruction's how-to-check words), picks what comes next, weighs one change or several before a\nseed or an intent and landing now or waiting, and gives")
    pl = ".sdlc/work/485-supervisor-keeps-the-person-oriented/plan.md"
    edit(pl, "6. **The prompt** (R14, R16–R28):", "6. **The prompt** (R14, R16–R28, R30, added by D2):")
    edit(pl, "- R16–R29: `checks.md`, one section each, `test -f` and `grep` only.",
         "- R16–R30: `checks.md`, one section each, `test -f` and `grep` only; R30's is *One change or\n  several*, its section placed just before *Landing now or waiting*.")
    EOF
    grep -n "seed or an intent" -B1 -A1 plugins/factory/README.md
Exit: 0
Output:
    871-instruction's how-to-check words), picks what comes next, weighs one change or several before a
    872:seed or an intent and landing now or waiting, and gives
    873-you an update after every turn that did work, in three parts: your ranked instructions, where

### Call 6

Command:
    uv run --quiet --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py tests/test_prompts.py tests/test_factory_docs.py
Exit: 0
Output:
    ........................................................................ [ 45%]
    ........................................................................ [ 90%]
    ...............                                                          [100%]
    159 passed in 37.05s

## Run 4

Session: 856ba276-5c14-4944-81ea-a34da81d27c8
Task: fix

### Call 1

Command:
    grep -n "FAILED\|Error\|error\|assert\|Scope\|VERDICT\|exit" .sdlc/work/485-supervisor-keeps-the-person-oriented/build/round-1.gate.md | head -40
Exit: 0
Output:
    7:Scope: round
    86:                assert any(n.startswith(f"factory.{module}.cmd_") for n in found), module
    87:            assert len(found) >= 48, sorted(found)
    89:    >       assert bare == [], f"a command function that opens no memo: {bare}"
    90:    E       AssertionError: a command function that opens no memo: ['factory.cmd_instruct_hook']
    91:    E       assert ['factory.cmd_instruct_hook'] == []
    96:    tests/test_git_reads.py:524: AssertionError
    98:    FAILED tests/test_git_reads.py::test_every_command_function_opens_the_memo - ...

### Call 2

Command:
    uv run --quiet --group dev pytest -q tests/test_git_reads.py::test_every_command_function_opens_the_memo
Exit: 1
Output:
        @pytest.mark.portable
        def test_every_command_function_opens_the_memo() -> None:
            """388 R1: every command function, `factory.py`'s and each loaded module's, carries the mark
            `memo_call` sets, so a `cmd_*` added later without it fails here."""
            found = _command_functions()
            for module in ("landing", "autopilot", "holding", "parking"):
                assert any(n.startswith(f"factory.{module}.cmd_") for n in found), module
            assert len(found) >= 48, sorted(found)
            bare = sorted(n for n, fn in found.items() if not getattr(fn, "_memo_call", False))
    >       assert bare == [], f"a command function that opens no memo: {bare}"
    E       AssertionError: a command function that opens no memo: ['factory.cmd_instruct_hook']
    E       assert ['factory.cmd_instruct_hook'] == []
    E
    E         Left contains one more item: 'factory.cmd_instruct_hook'
    E         Use -v to get more diff

    tests/test_git_reads.py:524: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_every_command_function_opens_the_memo - ...
    1 failed in 21.47s

### Call 3

Command:
    uv run --quiet --group dev pytest -q tests/test_git_reads.py::test_every_command_function_opens_the_memo tests/test_supervisor.py
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed in 7.31s

### Call 4

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    437 files already formatted

