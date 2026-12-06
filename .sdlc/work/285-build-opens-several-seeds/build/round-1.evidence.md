# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1e0fc20e-9039-4a97-9471-efebdb21bd94
Task: build

### Call 1

Command:
    ls .sdlc/work/285-build-opens-several-seeds && cat .sdlc/work/285-build-opens-several-seeds/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Verification

    ```bash
    ./check.sh
    uv run --group dev pytest -q tests/test_factory_seed.py tests/test_nits.py tests/test_skills.py
    uv run --group dev pytest -q -m portable tests/test_factory_seed.py
    uv run --scripts scripts/sdlc.py drift   # nothing: no defaults/ or guide/ edit
    ```

    Healthy output: `check.sh` ends green with ruff clean, format clean, every test passing and `claude plugin validate --strict` passing. The seed tests include each new R-named test. `drift` reports nothing.

    The person's checks, which nothing here runs unattended:
    - In a scratch host with a `[commands] worktree_setup` that writes a marker, run `/sdlc-factory:build <idea> <idea>` for a Tier 2. This is a paid spec-writer run. Healthy: one question naming both ids and the setup command, nothing in git b
    - Run `/sdlc-factory:build <nit> <nit>` for a Tier 1 there. Healthy: the Approach carries `Nits taken in: <a>, <b>`, and ship later retires both.
    - If the build skill has a case under `evals/`, run `sdlc.py run-cases` for it. That is a paid run, the person's alone.

    ?? .sdlc/work/285-build-opens-several-seeds/
    aae37fd File 2026-12-05-7, 2026-12-05-8
    5a7c2a0 Close 279-train-resolver-fixes
    4d9f660 A train's resolver leaves no stray files, and a fixed refusal lets the train go on

### Call 2

Command:
    F=plugins/factory/scripts/factory.py; wc -l $F tests/test_factory_seed.py tests/test_nits.py; grep -n "def cmd_seed\|def cmd_open_seed\|def seed_\|def seeded_intent\|def _seed_items\|def _shown_refusals\|def entry_\|SEEDS\b\|def _fill\|def _sh\b\|def _run_check\|def autopilot_running\|def _location_refusals\|def _listed\|ENTRY_ID_RE =\|ENTRY_RE =\|ENTRY_TAG_RE =\|def taken_lines\|def _section\|def named_nits\|def _sdlc\b\|def record_closes\|def build_preview\|GATE_TIMEOUT =" $F
Exit: 0
Output:
    7964:ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d+$")
    8463:SEEDS = REPORTS / "seeds"
    8480:ENTRY_TAG_RE = re.compile(r"^##\s*\[[^\]]+\]\s*\[([^\]]+)\]")
    8490:def seed_folder(main: Path, seed: str) -> Path:
    8492:    return main / SEEDS / seed
    8495:def entry_text(main: Path, seed: str) -> str:
    8512:def entry_fields(text: str) -> dict:
    8541:def _seed_items(main: Path) -> tuple[list[dict], list[str] | None, str | None]:
    8569:def _location_refusals(root: Path, main: Path) -> list[str]:
    8582:def cmd_seed(root: Path, ident: str, discard: bool = False) -> int:
    8680:def seed_scaffold(main: Path, slug: str, title: str) -> str | None:
    8691:def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
    8704:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    8783:def seed_question(
    8823:def seed_preview(intent: str, spec: str | None, start: dict, check: str | None) -> str:
    8843:def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    8912:def seeded_intent(scaffold: str, draft: str, values: dict[str, str], number: str) -> str:
    8943:def _shown_refusals(folder: Path, seed: str, tier: str | None) -> list[str]:
    8959:def cmd_open_seed(root: Path, seed: str) -> int:
    9087:def _fill(command: str, **values: object) -> str:

### Call 3

Command:
    grep -n "def _nit_claims\|def _nits_report\|def _open_claims\|def cmd_nits\|\"building\"" scripts/sdlc.py | head -20
Exit: 0
Output:
    1750:    return "building" in idea["status"].lower()
    2726:def _nits_report(root: Path, path: Path | None, touching: list[str] | None) -> dict | None:
    2744:        n["building"] = _claimed_by(n, claims)
    2748:def cmd_nits(root: Path, touching: list[str] | None, change: str | None) -> int:
    2867:            elif entry["status"] == "building" and not created:
    2919:        b["building"] = _claimed_by(b, claims)
    5931:BY_STAGE = {"plan": "planned", "design": "designing", "build": "building", "ready": "ready"}
    5955:        return "ready" if ready else "building"
    7963:        return "building"
    8009:    states = {e["title"]: "building" for e in ideas if is_building(e) or e["title"] in building}
    8131:        if states[e["title"]] == "building"
    8134:            "waiting": len(waiting), "building": being_built, "themeless": themeless,
    8345:def _open_claims(home: Path) -> list[tuple[str, str]]:
    8408:def _nit_claims(home: Path, ids: list[str]) -> dict[str, str]:
    11740:    ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
    11922:        if nxt["building"]:
    11925:            for b in nxt["building"]:

### Call 4

Command:
    sed -n 2700,2790p scripts/sdlc.py && sed -n 8340,8440p scripts/sdlc.py
Exit: 0
Output:
        return claims


    def _claimed_by(entry: dict, claims: list[tuple[str, str]]) -> str | None:
        """The first open change `claims` (`_open_claims()`) says builds or fixes this entry, by its
        folder name; None when none does."""
        return next((name for ref, name in claims if ref_matches(ref, entry)), None)


    def _as_written(entry: dict | None) -> dict | None:
        """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
        title of an entry still in the file, so a neighbour's removal would read as an edit. The
        `After:` line as written stays in `fields`."""
        return entry and {k: v for k, v in entry.items() if k != "after"}


    def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
        """`cmd_inbox_commit()`'s work, under its lock: the exit code, with `report` filled in.
        `state` is what the command resolved before taking the lock."""
        cfg, register, rel = state["cfg"], state["register"], state["rel"]

### Call 5

Command:
    sed -n 1,232p tests/test_nits.py
Exit: 0
Output:
            source = inspect.getsource(fn)
            for word in ("nits", "nit_", "inbox", "INBOX", "register_path"):
                assert word not in source, (fn.__name__, word)


    def test_nits_names_the_change_that_takes_each(tmp_path: Path, capsys) -> None:
        """100 R4: a nit an open change names carries that change as `building`; the rest null."""
        root = _repo(tmp_path, GOOD)
        folder = root / ".sdlc" / "work" / "001-reopen-drafts"
        folder.mkdir()
        (folder / "intent.md").write_text(
            INTENT.replace("idea:\n", "idea: 2026-10-10-1\n"), encoding="utf-8"
        )
        code, out = _nits(root, capsys)
        assert code == 0, out
        assert [(n["id"], n["building"]) for n in out["nits"]] == [
            ("2026-10-04-1", None),
            ("2026-10-10-1", "001-reopen-drafts"),
            ("2026-10-20-1", None),
        ]

### Call 6

Command:
    cat plugins/factory/skills/build/SKILL.md; ls plugins/factory/skills/build
Exit: 0
Output:
    Preview (first 2KB):
    ---
    name: build
    description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check it
    argument-hint: "[NNN — the change to add, or a register id (YYYY-MM-DD-N) — the seed to open and build]"
    allowed-tools:
      - Read
      - Write
      - Edit
      - AskUserQuestion
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts *)'
    ...
    </persisted-output>

### Call 7

Command:
    grep -n "seed\|Seed\|WAIT\|^#" plugins/factory/skills/build/SKILL.md | head -120
Exit: 0
Output:
    306:spec-writer's run, and that nothing exists yet but the seed folder. Then ask Step 2's question.
    308:**The seed's answers.** `edit the intent`: take the person's words, rewrite `<folder>/intent.md`,
    314:are the only files this session writes before the yes, both in the seed folder, both deciding
    315:nothing. **A no** (a dismissed dialog, a typed no, or `no` on a Tier 1) removes the seed folder
    316:and nothing else; the seed stays in the register:
    319:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> --discard
    322:## Step 2 — WAIT for explicit approval
    334:For a seed it opens the change first, its tier, what it serves and where it came from, the GitHub
    340:A Tier 1 seed's ends `(yes / edit the intent / change the tier / no)`; a Tier 2's leaves its no to
    341:a dismissed dialog or a typed no. Its answers are *The seed's answers*, above.
    351:then `start`'s `preview` with a spec draft, or `start`'s `preview` alone without one or for a seed
    364:there. It is the one write before this WAIT, by a named exception to confirm-before-writing, as
    375:## Step 3 — Run it
    377:**For a seed, first open the change** the yes approved:
    380:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    383:It refuses, running nothing, when a draft changed after `start` showed it, or the seed is no
    388:syncs the issue and removes the seed folder. It gives `change`, its `worktree`, `head` and the
    391:below as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s `head`
    668:## Step 4 — Report it ready to land
    702:## Out of scope

### Call 8

Command:
    sed -n 70,80p plugins/factory/skills/build/SKILL.md && sed -n 240,400p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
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

    With a spec draft, copy it into `spec.md` and advance the change:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec <NNN> && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> build

### Call 9

Command:
    sed -n 4975,5000p plugins/factory/scripts/factory.py && sed -n 1440,1452p plugins/factory/scripts/factory.py && sed -n 5195,5240p plugins/factory/scripts/factory.py && sed -n 7905,7962p plugins/factory/scripts/factory.py && grep -n "worktree_setup" -r skills/intent/SKILL.md docs/REFERENCE.md AGENTS.md plugins/factory/README.md plugins/factory/scripts/*.py scripts/sdlc.py | head -30
Exit: 0
Output:
            if FENCE_RE.match(line):
                fenced = not fenced
            elif not fenced and (m := NIT_RE.match(line)):
                found.append(m.group(1))
        return [i for i in found if re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", named)]


    # A register entry's heading, `## [<id>] [<tag>] <title>`, by its id; a heading at level one or
    # two ends it, a deeper one is its own.
    ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[[^\]]+\]")
    skills/intent/SKILL.md:282:`commands.worktree_setup`, run it from the **main checkout** next, in a subshell, `(<command>)`,
    plugins/factory/README.md:38:the register. A batch, or a repo that names a `commands.worktree_setup`, goes through
    docs/REFERENCE.md:34:worktree_setup = "make setup {worktree}"    # after /sdlc:intent makes a worktree, run from the main checkout
    docs/REFERENCE.md:98:- `commands.worktree_setup`: `{worktree}` is the new worktree's path, and `{main}` the main
    plugins/factory/scripts/factory.py:8588:    a `commands.worktree_setup`, which only `/sdlc:intent` runs. The register is never edited."""
    plugins/factory/scripts/factory.py:8627:    if commands.get("worktree_setup"):
    plugins/factory/scripts/factory.py:8629:            f"commands.worktree_setup is a host command the factory never runs: open it with {way}"
    scripts/sdlc.py:250:        "worktree_setup": None,  # after `new --worktree`, in the main checkout; {worktree}, {main}
    scripts/sdlc.py:2334:        # The main checkout too: `worktree_setup`'s `{main}`, filled by /sdlc:intent from here.
    scripts/sdlc.py:9639:    "worktree_setup": ("setup", "bootstrap", "install", "init"),

### Call 10

Command:
    grep -n '"issues"' scripts/sdlc.py | head; grep -n "def next_up\|def _next_up" scripts/sdlc.py; sed -n 275,300p skills/intent/SKILL.md
Exit: 0
Output:
    opened one. If it refuses because GitHub can't be reached, stop and say so: it never falls back to
    a local number, which could later collide with an issue's. If `config` named a
    `commands.worktree_setup`, run it from the **main checkout** next, in a subshell, `(<command>)`,
    with `{worktree}` replaced by the worktree's path and `{main}` by the main checkout's — a
    worktree lacks every gitignored thing the repo's tools need, and that command is the repo's own
    account of what those are. The subshell keeps a `cd` in it from moving this session into the
    worktree before `EnterWorktree` does, which would leave close nothing to exit. With none
    configured, skip it and say so.

    Then move **this session** into the worktree, so the human never has to start another. Unless the
    answer was `yes, for the factory`: then the session stays in the checkout it started in, where
    the factory's supervisor runs, and every step below writes to the paths `new` printed, as it
    always does, never to a path `config` named from here. Otherwise, `EnterWorktree` with `path` set to the worktree path `new` printed. If
    the tool isn't available or refuses, carry on from here and say so in Step 6, which then names
    the fallback.

    Then `Edit` the scaffolded `intent.md` at the folder path `new` printed, inside the worktree, to
    replace the template body with the approved draft. Keep the frontmatter the tool stamped, and add
    the approved issue fields' lines, the `serves:` line, the `origin:` line and any `reworks:` line
    under `depends_on:`, exactly as shown in Step 3.

### Call 11

Command:
    sed -n 7995,8060p scripts/sdlc.py
Exit: 0
Output:
                    "age_days": _age_days({"created": e["date"]}, today),
                    "command": f"/sdlc:intent {e['id'] or e['title']}"}  # fmt: skip

        def kind_label(e: dict) -> str:
            return f"bug {e['fields'].get('Severity') or '?'}" if is_bug(e) else "idea"

        def by_severity(entries: list[dict]) -> list[dict]:
            return sorted(
                entries,
                key=lambda e: (severity_rank(e["fields"].get("Severity"), words), e["date"]),
            )

        items: list[dict] = []
        taken: set[str] = set()
        for rule, _ in NEXT_RULES:
            found: list[dict] = []
            if rule == "priority":
                ranked = by_severity([e for e in high if is_bug(e)])
                ranked += [e for e in high if not is_bug(e)]
                found = [seed(rule, f"priority high · {kind_label(e)}", e) for e in ranked]

### Call 12

Command:
    grep -n "def _base_check\|def _base_config\|def base_commands\|def _config_at" plugins/factory/scripts/factory.py
Exit: 0
Output:
    1142:def _base_check(root: Path, base: str) -> str | None:

### Call 13

Command:
    sed -n 1100,1175p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
        """The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under
        it, any other is an fnmatch glob over the repo-relative path, its `*` crossing `/`. Copied
        from `sdlc.py`, and pinned to it by a test."""

        def named(p: str) -> bool:
            return any(
                p.startswith(pat) if pat.endswith("/") else fnmatch.fnmatchcase(p, pat)
                for pat in patterns
            )

        return [p for p in paths if named(p)]


    def depth(
        root: Path,
        cfg: dict,
        rounds: list[dict],

### Call 14

Command:
    grep -rn "autopilot_running\|def _hold\|AUTOPILOT_RUN_ENV" tests/*.py | head -15; grep -n "def loop_marker\|LOOP_MARKERS =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_autopilot.py:43:    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)
    tests/test_autopilot.py:48:    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.AUTOPILOT_RUN_LOCK))
    tests/test_autopilot.py:101:    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)
    tests/test_autopilot.py:104:            factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.AUTOPILOT_RUN_LOCK)
    tests/test_autopilot.py:112:                factory.AUTOPILOT_RUN_ENV, str(_common(other) / factory.AUTOPILOT_RUN_LOCK)
    tests/test_autopilot.py:144:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    tests/test_autopilot.py:670:        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV,
    tests/test_autopilot.py:1461:    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)
    tests/test_autopilot.py:1479:    `AUTOPILOT_RUN_ENV` or the train's `TRAIN_RUN_ENV`, so nothing the builder runs with its Bash
    tests/test_autopilot.py:1495:        assert held and factory.autopilot_running(root)
    tests/test_autopilot.py:1499:    assert env is not None and factory.AUTOPILOT_RUN_ENV not in env
    tests/test_autopilot.py:1503:MARKERS = (factory.AUTOPILOT_RUN_ENV, factory.landing.TRAIN_RUN_ENV)
    tests/test_autopilot.py:1592:    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)
    tests/test_autopilot.py:1598:            factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.AUTOPILOT_RUN_LOCK)
    tests/test_autopilot.py:1677:        assert factory.AUTOPILOT_RUN_ENV not in text, path.name
    4970:def loop_marker(name: str) -> str | None:

### Call 15

Command:
    sed -n 30,60p tests/test_autopilot.py && sed -n 4955,4975p plugins/factory/scripts/factory.py && sed -n 1,40p tests/factory_helpers.py
Exit: 0
Output:
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")

    NAME = "008-reopen-drafts"
    INTENT = """\
    ---
    id: 008
    slug: reopen-drafts
    tier: {tier}
    impact: minor
    stage: {stage}
    created: 2026-10-01
    updated: 2026-10-02
    idea:
    ---

### Call 16

Command:
    cat >> tests/test_nits.py <<'EOF'


    def test_nits_names_the_change_that_takes_each_on_its_line(tmp_path: Path, capsys) -> None:
        """285 R3: a nit an open change takes on a `Nits taken in:` line, or holds to retire, carries
        that change as `taken_by`; `building` stays the `idea:` line's alone."""
        root = _repo(tmp_path, GOOD)
        folder = root / ".sdlc" / "work" / "001-reopen-drafts"
        folder.mkdir()
        (folder / "intent.md").write_text(
            INTENT + "\n## Approach\n\nNits taken in: 2026-10-04-1.\n", encoding="utf-8"
        )
        other = root / ".sdlc" / "work" / "002-trim-output"
        other.mkdir()
        (other / "intent.md").write_text(
            INTENT.replace("001", "002").replace("reopen-drafts", "trim-output"), encoding="utf-8"
        )
        (other / "entries.md").write_text(
            "# Entries\n\n- Retire 2026-10-20-1: fixed\n", encoding="utf-8"
        )
        code, out = _nits(root, capsys)
        assert code == 0, out
        assert [(n["id"], n["building"], n["taken_by"]) for n in out["nits"]] == [
            ("2026-10-04-1", None, "001-reopen-drafts"),
            ("2026-10-10-1", None, None),
            ("2026-10-20-1", None, "002-trim-output"),
        ]
    EOF
    grep -n "def held_entries" -A25 scripts/sdlc.py | head -40
Exit: 0
Output:
    4746-    out: dict = {"retire": [], "ids": [], "chunks": {}, "problems": []}
    4747-    fenced, seen = False, False
    4748-    for n, raw in enumerate(lines, 1):
    4749-        line = raw.rstrip("\n")
    4750-        if FENCE_RE.match(line):
    4751-            fenced = not fenced
    4752-        if fenced and seen:
    4753-            continue
    4754-        if line.startswith("## "):
    4755-            heading = _heading_entry(line)
    4756-            if heading is None:
    4757-                out["problems"].append(f"line {n}: a `## ` line that isn't an entry's heading")
    4758-            elif heading["id"] in out["ids"]:
    4759-                out["problems"].append(f"line {n}: {heading['id']} is held twice")
    4760-            else:
    4761-                out["ids"].append(heading["id"])
    4762-            seen = True
    4763-        elif not seen and line.strip() and not line.startswith(("# ", ">")):
    4764-            if m := RETIRE_LINE_RE.match(line.strip()):
    4765-                out["retire"].append((m.group(1), m.group(2).strip()))

### Call 17

Command:
    grep -n "^RETIRE_LINE_RE" scripts/sdlc.py && uv run --group dev pytest -q tests/test_nits.py::test_nits_names_the_change_that_takes_each_on_its_line 2>&1 | tail -5
Exit: 0
Output:
    4737:RETIRE_LINE_RE = re.compile(r"^Retire (\d{4}-\d{2}-\d{2}-\d+):\s*(.*)$")

    tests/test_nits.py:254: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_nits.py::test_nits_names_the_change_that_takes_each_on_its_line
    1 failed in 0.41s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_nits.py"); t=p.read_text()
    t=t.replace('"# Entries\\n\\n- Retire 2026-10-20-1: fixed\\n"','"# Entries\\n\\nRetire 2026-10-20-1: fixed\\n"')
    p.write_text(t)
    p=Path("scripts/sdlc.py"); t=p.read_text()
    old='''    claims = _open_claims(main_root(root))
        for n in nits:
            n["age_days"] = _age_days({"created": n["raised"] or ""}, today)
            n["building"] = _claimed_by(n, claims)
    '''
    new='''    claims = _open_claims(main_root(root))
        taken = _nit_claims(main_root(root), [n["id"] for n in nits]) if nits else {}
        for n in nits:
            n["age_days"] = _age_days({"created": n["raised"] or ""}, today)
            n["building"] = _claimed_by(n, claims)
            n["taken_by"] = taken.get(n["id"])
    '''
    assert old in t; t=t.replace(old,new)
    t=t.replace('''    """The open nits with their age, for `nits` and `preflight`: those change `path`'s diff
        against the base branch touches, or the `touching` paths do, or all.''','''    """The open nits with their age, for `nits` and `preflight`: those change `path`'s diff
        against the base branch touches, or the `touching` paths do, or all. Each names the open
        change that builds it (`building`, its `idea:` or `fixes:` line) and the one that takes it on
        a `Nits taken in:` or held `Retire` line (`taken_by`, `_nit_claims()`), else null.''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_nits.py 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............                                                            [100%]
    13 passed in 1.43s

### Call 19

Command:
    grep -n "def _run\b" -A12 tests/factory_helpers.py; grep -n "^def arg" -A5 plugins/factory/scripts/factory.py
Exit: 0
Output:
    82:def _run(capsys, fn, *args) -> tuple[int, dict]:
    83-    code = fn(*args)
    84-    return code, json.loads(capsys.readouterr().out)
    85-
    86-
    87-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    88-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    89-    folder.mkdir(parents=True, exist_ok=True)
    90-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    91-    tail = EVIDENCE if role == "behaviour" else ""
    92-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    93-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    94-
    154:def arg(*names: str, **kwargs) -> tuple:
    155-    """One `add_argument` call, recorded for `_parser()` to make."""
    156-    return ("arg", names, kwargs)
    157-
    158-
    159-def exclusive(*args: tuple, required: bool = False) -> tuple:

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_seed.py"); t=p.read_text()

    t=t.replace('''BAD_ISSUE = "2026-12-04-37"
    ''','''BAD_ISSUE = "2026-12-04-37"
    # Two nits; `NIT` is a near id of `IDEA` (`…-3` against `…-34`), never named by it.
    NIT = "2026-12-04-3"
    NIT_2 = "2026-12-04-38"
    ''')
    t=t.replace('''Issue: soon

    Trim it.
    """
    ''','''Issue: soon

    Trim it.

    ## [{NIT}] [nit] The drafts list logs twice

    Theme: drafts
    Paths: src/
    Cost: S
    Value: low
    Raised by: 007-keep-drafts (correctness)

    ## [{NIT_2}] [nit] A draft's title isn't trimmed

    Theme: drafts
    Paths: src/
    Cost: S
    Value: low
    Raised by: 007-keep-drafts (correctness)
    """
    ''')

    old_case='''def _refusal_case(root: Path, case: str) -> tuple[Path, str]:
        """Set the host up for refusal `case`; the checkout `seed` runs from and the seed it names."""
        if case == "unknown":
            return root, "2026-01-01-1"
        if case == "taken":
            tree = root.parent / "wt"
            _git(root, "worktree", "add", "-q", "-b", "009-keep-drafts", str(tree))
            folder = tree / ".sdlc" / "work" / "009-keep-drafts"
            folder.mkdir(parents=True)
            (folder / "intent.md").write_text(
                f"---\\nid: 009\\nslug: keep-drafts\\ntier: 1\\nstage: plan\\nidea: {IDEA}\\n---\\n\\n"
                "# 009 — Keep drafts\\n",
                encoding="utf-8",
            )
            _git(tree, "add", "-A")
            _git(tree, "commit", "-q", "-m", "009")
            return root, IDEA
    '''
    new_case='''def _taken(root: Path, idea: str, body: str = "") -> None:
        """An open change, 009, in a worktree of its own, with `idea: <idea>` and `body` after its
        heading."""
        tree = root.parent / "wt"
        _git(root, "worktree", "add", "-q", "-b", "009-keep-drafts", str(tree))
        folder = tree / ".sdlc" / "work" / "009-keep-drafts"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            f"---\\nid: 009\\nslug: keep-drafts\\ntier: 1\\nstage: plan\\nidea: {idea}\\n---\\n\\n"
            f"# 009 — Keep drafts\\n{body}",
            encoding="utf-8",
        )
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "009")


    def _folder_of(root: Path, *ids: str) -> None:
        """A seed folder for `ids`, its lead first, as `seed` leaves it."""
        folder = root / SEEDS / ids[0]
        folder.mkdir(parents=True)
        text = "\\n".join(factory.entry_text(root, i) for i in ids)
        (folder / "entry.md").write_text(text, encoding="utf-8", newline="\\n")


    def _refusal_case(root: Path, case: str) -> tuple[Path, str | list[str]]:
        """Set the host up for refusal `case`; the checkout `seed` runs from and what it names."""
        if case == "unknown":
            return root, "2026-01-01-1"
        if case == "group-unknown":
            return root, [IDEA, "2026-01-01-1"]
        if case in ("taken", "group-taken"):
            _taken(root, IDEA)
            return root, IDEA if case == "taken" else [BUG, IDEA]
        if case == "nit-taken":
            _taken(root, NIT)
            return root, [IDEA, NIT]
        if case == "nit-claimed-by-line":
            _taken(root, "", f"\\n## Approach\\n\\nNits taken in: {NIT_2}\\n")
            return root, [NIT, NIT_2]
        if case == "in-another-folder":
            _folder_of(root, BUG)
            return root, [IDEA, BUG]
        if case == "lead-holds-another-group":
            _folder_of(root, IDEA)
            return root, [IDEA, FILED]
        if case == "batch-in-group":
            return root, [IDEA, f"{BUG};{FILED}"]
    '''
    assert old_case in t; t=t.replace(old_case,new_case)

    old_par='''        ("ignored", "", "/sdlc:intent"),
            ("setup", '[commands]\\nworktree_setup = "make deps"\\n', "/sdlc:intent"),
            ("batch", "", "/sdlc:intent"),
        ],
    )'''
    new_par='''        ("ignored", "", "/sdlc:intent"),
            ("batch", "", "/sdlc:intent"),
            ("group-unknown", "", "isn't among"),
            ("group-taken", "", "isn't among"),
            ("nit-taken", "", "isn't an open nit"),
            ("nit-claimed-by-line", "", "isn't an open nit"),
            ("in-another-folder", "", f"seed {BUG} --discard"),
            ("lead-holds-another-group", "", f"seed {IDEA} --discard"),
            ("batch-in-group", "", "/sdlc:intent"),
        ],
    )'''
    assert old_par in t; t=t.replace(old_par,new_par)
    t=t.replace('''    if case in ("ignored", "setup", "batch"):''','''    if case in ("ignored", "batch", "batch-in-group"):''')
    t=t.replace('''    """R2: each refusal exits 1, writes nothing, and names its way on."""''','''    """R2 (261, 285): each refusal exits 1, writes nothing, and names its way on: a group is
        refused whole."""''')

    old_disc='''    (root / SEEDS / BUG / "opened").write_text("010-drafts-crash\\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_seed, root, BUG, True)
        assert code == 1 and "open-seed" in out["refusals"][0], out
        assert (root / SEEDS / BUG / "entry.md").is_file()
    '''
    new_disc=old_disc+'''
        _run(capsys, factory.cmd_seed, root, BUG, True)
        (root / SEEDS / BUG / "opened").unlink()
        _run(capsys, factory.cmd_seed, root, BUG, True)
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
        assert code == 0, out
        files = _tree(root)
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED], True)
        assert code == 1 and "lead" in out["refusals"][0], "285 R12: --discard takes the lead alone"
        assert _tree(root) == files
        code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
        assert code == 0 and out["discarded"] is True and not (root / SEEDS).iterdir().__next__(), out
    '''
    assert old_disc in t; t=t.replace(old_disc,new_disc)

    anchor='''# ---------------------------------------------------------------- R3: the seed's spec-writer
    '''
    group_tests='''@needs_uv
    def test_seed_takes_a_group_into_one_folder(tmp_path, capsys) -> None:
        """285 R1: a group's entries go into its lead's folder, in the order given, a repeat once, and
        each field is the group's, never the lead's alone; nothing else is written."""
        root = _host(tmp_path)
        git, files = _git_state(root), _tree(root)
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED, IDEA])
        assert code == 0 and out["refusals"] == [], out
        assert (out["seed"], out["ids"], out["folder"]) == (IDEA, [IDEA, FILED], f"{SEEDS}/{IDEA}")
        assert (out["idea"], out["fixes"], out["nits"]) == ([IDEA, FILED], [], [])
        assert (out["closes"], out["origin"], out["worktree_setup"]) == ([12, 15], "self", None)
        assert [(e["id"], e["kind"], e["title"], e["closes"], e["origin"]) for e in out["entries"]] == [
            (IDEA, "idea", "Keep reopened drafts", [], "self"),
            (FILED, "idea", "Show kept drafts", [12, 15], "self"),
        ]
        entry = (root / SEEDS / IDEA / "entry.md").read_text(encoding="utf-8")
        assert entry == factory.entry_text(root, IDEA) + "\\n" + factory.entry_text(root, FILED)
        assert [i for i, _ in factory.seed_entries(entry)] == [IDEA, FILED]
        assert _git_state(root) == git and _outside(files, _tree(root), IDEA) == {}
        _run(capsys, factory.cmd_seed, root, IDEA, True)

        code, out = _run(capsys, factory.cmd_seed, root, [BUG, IDEA])
        assert code == 0, out
        assert (out["seed"], out["kind"], out["idea"], out["fixes"]) == (BUG, "bug", [BUG, IDEA], [BUG])
        assert out["origin"] == "host", "any entry from a host makes the group's"
        _run(capsys, factory.cmd_seed, root, BUG, True)

        code, out = _run(capsys, factory.cmd_seed, root, [NIT, NIT_2])
        assert code == 0, out
        assert (out["kind"], out["title"]) == ("nit", "The drafts list logs twice")
        assert (out["idea"], out["fixes"], out["nits"], out["closes"]) == ([], [], [NIT, NIT_2], [])


    @needs_uv
    def test_seed_with_worktree_setup_runs_nothing(tmp_path, capsys) -> None:
        """285 R4: a repo with `commands.worktree_setup` is no refusal; `seed` names it, runs nothing."""
        marker = tmp_path / "marker"
        command = f"echo ran >> {marker.as_posix()}"
        root = _host(tmp_path, f'[commands]\\nworktree_setup = "{command}"\\n')
        code, out = _run(capsys, factory.cmd_seed, root, IDEA)
        assert code == 0 and out["refusals"] == [], out
        assert out["worktree_setup"] == command and not marker.exists()


    '''
    assert anchor in t; t=t.replace(anchor, group_tests+anchor,1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "group or refuses_each or worktree_setup_runs_nothing or discard" 2>&1 | tail -20
Exit: 0
Output:
            command = f"echo ran >> {marker.as_posix()}"
            root = _host(tmp_path, f'[commands]\nworktree_setup = "{command}"\n')
            code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    >       assert code == 0 and out["refusals"] == [], out
    E       AssertionError: {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'refusals': ['commands.worktree_setup is a host command the factory never runs: open it with /sdlc:intent 2026-12-04-34 and its `yes, for the f
    E       assert (1 == 0)

    tests/test_factory_seed.py:328: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_refuses_each_case_writing_nothing[group-unknown--isn't among]
    FAILED tests/test_factory_seed.py::test_seed_refuses_each_case_writing_nothing[group-taken--isn't among]
    FAILED tests/test_factory_seed.py::test_seed_refuses_each_case_writing_nothing[nit-taken--isn't an open nit]
    FAILED tests/test_factory_seed.py::test_seed_refuses_each_case_writing_nothing[nit-claimed-by-line--isn't an open nit]
    FAILED tests/test_factory_seed.py::test_seed_refuses_each_case_writing_nothing[in-another-folder--seed 2026-12-04-35 --discard]
    FAILED tests/test_factory_seed.py::test_seed_refuses_each_case_writing_nothing[lead-holds-another-group--seed 2026-12-04-34 --discard]
    FAILED tests/test_factory_seed.py::test_seed_refuses_each_case_writing_nothing[batch-in-group--/sdlc:intent]
    FAILED tests/test_factory_seed.py::test_discard_removes_only_the_seed_folder
    FAILED tests/test_factory_seed.py::test_seed_takes_a_group_into_one_folder - ...
    FAILED tests/test_factory_seed.py::test_seed_with_worktree_setup_runs_nothing
    10 failed, 7 passed, 22 deselected in 4.39s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    t=t.replace('''    assert code == 0 and out["discarded"] is True and not (root / SEEDS).iterdir().__next__(), out''','''    assert code == 0 and out["discarded"] is True and list((root / SEEDS).iterdir()) == [], out''')
    p.write_text(t)

    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    start=t.index("def cmd_seed(root: Path, ident: str, discard: bool = False) -> int:")
    end=t.index('@command(\n    "seed",')
    new='''def seed_entries(text: str) -> list[tuple[str, str]]:
        """A seed folder's `entry.md` as `(id, text)` pairs, in the order `seed` wrote them: split at
        each entry's heading (`ENTRY_RE`), each text as `entry_text()` gives it."""
        found: list[tuple[str, list[str]]] = []
        for line in text.splitlines():
            if m := ENTRY_RE.match(line):
                found.append((m.group(1), []))
            if found:
                found[-1][1].append(line)
        return [(i, "\\n".join(lines).strip() + "\\n") for i, lines in found]


    def seed_ids(folder: Path) -> list[str] | None:
        """The ids `folder`'s `entry.md` holds, in order; None with no `entry.md`."""
        path = folder / SEED_ENTRY
        if not path.is_file():
            return None
        return [i for i, _ in seed_entries(path.read_text(encoding="utf-8"))]


    def _base_setup(main: Path) -> str | None:
        """`[commands] worktree_setup` as the base branch holds it (`_base_command()`): what `start`
        names in the question and `open-seed` runs, the same for both."""
        base = _base(main)
        return _base_command(main, base, "worktree_setup") if base else None


    def _seed_nits(main: Path) -> tuple[list[str], str | None]:
        """The ids of the register's nits no open change claims (`sdlc.py nits`'s `building` and
        `taken_by` both null), or why they can't be read."""
        code, data, said = _sdlc(["nits"], main)
        if data is None:
            return [], f"sdlc.py nits couldn't be read: {said.strip()[-300:] or f'exit {code}'}"
        return [
            n.get("id") for n in data.get("nits") or []
            if n.get("building") is None and n.get("taken_by") is None
        ], None  # fmt: skip


    ENTRY_TITLE_RE = re.compile(r"^##\\s*\\[[^\\]]+\\]\\s*\\[[^\\]]+\\]\\s*(.*?)\\s*$")


    def _group_fields(entries: list[dict]) -> dict:
        """A group's own fields from its entries (R1): `idea` its ideas and bugs, `fixes` its bugs,
        `nits` its nits, `closes` every `Issue:` number once, `origin` `host` when any entry is."""
        closes: list[int] = []
        for e in entries:
            closes += [n for n in e["closes"] or [] if n not in closes]
        return {
            "idea": [e["id"] for e in entries if e["kind"] != "nit"],
            "fixes": [e["id"] for e in entries if e["kind"] == "bug"],
            "nits": [e["id"] for e in entries if e["kind"] == "nit"],
            "closes": closes,
            "origin": "host" if any(e["origin"] == "host" for e in entries) else "self",
        }


    def _other_folders(main: Path, lead: str, ids: list[str]) -> list[str]:
        """Why another seed folder stands in the group's way: one whose `entry.md` names one of
        `ids`, or the lead's own holding a different group."""
        found = []
        seeds = main / SEEDS
        for folder in sorted(seeds.iterdir()) if seeds.is_dir() else []:
            held = seed_ids(folder) if folder.is_dir() else None
            if held is None:
                continue
            if folder.name == lead:
                if held != ids:
                    found.append(
                        f"{lead}'s folder holds another group ({', '.join(held)}): run seed {lead} "
                        "--discard first"
                    )  # fmt: skip
            elif shared := [i for i in ids if i in held]:
                found.append(
                    f"{', '.join(shared)} already in seed {folder.name}'s folder: build it there, or "
                    f"run seed {folder.name} --discard first"
                )  # fmt: skip
        return found


    def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
        """Prepare the private draft folder of the seed group `ids` (one or more register ids, a
        repeat once, the first its lead), `.sdlc/reports/seeds/<lead>/`, writing only its `entry.md`,
        every entry's text in the order given, and say what the skill drafts its intent from; or, with
        `discard` and the lead alone, remove that folder and nothing else, refused once `open-seed`
        made the change. Refused whole, writing nothing, for a batch, an id that isn't an open seed or
        an open, unclaimed nit, an `Issue:` line that isn't `#N`, an id another seed folder holds, a
        lead's folder holding another group, a checkout that isn't the main one on the base branch,
        and a repo whose `.sdlc/work/` is ignored. A `commands.worktree_setup` is named, never run.
        The register is never edited."""
        main = main_checkout(root)
        ids = list(dict.fromkeys([ids] if isinstance(ids, str) else ids))
        ident = ids[0]
        out: dict = {"seed": ident, "folder": None, "refusals": []}
        for word in ids:
            if ";" in word:
                out["refusals"].append(
                    f"{word!r} is a batch: build one change at a time, or open the batch with "
                    + SEED_INTENT.format(seed=word)
                )
            elif not ENTRY_ID_RE.match(word):
                out["refusals"].append(f"{word!r} isn't a register id (YYYY-MM-DD-N)")
        if out["refusals"]:
            return emit(out, 1)
        folder = seed_folder(main, ident)
        out["folder"] = folder.relative_to(main).as_posix()
        opened = folder / SEED_OPENED
        if discard:
            if len(ids) > 1:
                out["refusals"].append(f"--discard takes the group's lead alone: seed {ident} --discard")
                return emit(out, 1)
            if opened.is_file():
                name = opened.read_text(encoding="utf-8").split()[0]
                out["refusals"].append(
                    f"{ident} was opened as {name}: finish it with open-seed {ident}, never discard"
                )
                return emit(out, 1)
            existed = folder.is_dir()
            if existed:
                shutil.rmtree(folder)
            return emit({**out, "discarded": existed})
        out["refusals"] = _location_refusals(root, main)
        if out["refusals"]:
            return emit(out, 1)
        config, why = _seed_config(main)
        items, open_ids, why_items = _seed_items(main) if not why else ([], None, None)
        for problem in (why, why_items):
            if problem:
                out["refusals"].append(problem)
        work = config.get("work") or {}
        way = SEED_INTENT.format(seed=" ".join(ids))
        if work.get("ignored"):
            out["refusals"].append(f".sdlc/work/ is ignored, so new refuses: {way} says how to fix it")
        texts = {i: entry_text(main, i) for i in ids}
        kinds = {i: (m.group(1) if (m := ENTRY_TAG_RE.match(texts[i])) else None) for i in ids}
        nits = [i for i in ids if kinds[i] == "nit"]
        free_nits, why_nits = _seed_nits(main) if nits and not out["refusals"] else ([], None)
        if why_nits:
            out["refusals"].append(why_nits)
        entries = []
        for i in ids:
            fields = entry_fields(texts[i])
            item = next((x for x in items if x.get("id") == i), None)
            if out["refusals"] and i == ident and not entries and why:
                break
            if kinds[i] == "nit":
                if not why_nits and i not in free_nits:
                    out["refusals"].append(
                        f"{i} isn't an open nit: unknown, or an open change takes it"
                    )  # fmt: skip
            elif not (why or why_items) and item is None:
                hint = ""
                if i == ident and opened.is_file():
                    hint = f"; it was opened: finish it with open-seed {i}"
                out["refusals"].append(
                    f"{i} isn't among status's open seeds: unknown, or an open change takes it{hint}"
                )
            if fields["closes"] is None or (item is not None and item.get("issues") is None):
                out["refusals"].append(
                    f"{i}'s Issue: line isn't #N, so its closes: can't be written: fix the entry first"
                )
            title = ENTRY_TITLE_RE.match(texts[i])
            entries.append({
                "id": i, "kind": (item or {}).get("kind") or fields["kind"] or kinds[i],
                "title": (item or {}).get("title") or (title.group(1) if title else None),
                "closes": fields["closes"], "origin": fields["origin"],
            })  # fmt: skip
        if not out["refusals"]:
            out["refusals"] += _other_folders(main, ident, ids)
        if out["refusals"]:
            return emit(out, 1)
        _reports(main)
        folder.mkdir(parents=True, exist_ok=True)
        text = "\\n".join(texts[i] for i in ids)
        (folder / SEED_ENTRY).write_text(text, encoding="utf-8", newline="\\n")
        group = _group_fields(entries)
        out.update(
            ids=ids, entries=entries, kind=entries[0]["kind"], title=entries[0]["title"],
            **group, intent_template=_intent_template(main), outcomes=_outcome_names(config, open_ids),
            ids_from=(config.get("archive") or {}).get("ids_from"), base=_base(main),
            worktree_setup=_base_setup(main),
        )  # fmt: skip
        return emit(out)


    '''
    t=t[:start]+new+t[end:]
    t=t.replace('''    arg("id", help="the register id, YYYY-MM-DD-N"),
        arg("--discard", action="store_true", help="remove the seed's draft folder, and nothing else"),
    )''','''    arg("id", nargs="+", help="the register ids, YYYY-MM-DD-N, the first the group's lead"),
        arg("--discard", action="store_true", help="remove the lead's draft folder, and nothing else"),
    )''')
    t=t.replace('''    "prepare a seed's private draft folder for /sdlc-factory:build, or --discard it",''','''    "prepare a seed group's private draft folder for /sdlc-factory:build, or --discard it",''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "group or refuses_each or worktree_setup_runs_nothing or discard or prepares" 2>&1 | tail -20
Exit: 0
Output:
            _run(capsys, factory.cmd_seed, root, IDEA, True)

            code, out = _run(capsys, factory.cmd_seed, root, [BUG, IDEA])
            assert code == 0, out
            assert (out["seed"], out["kind"], out["idea"], out["fixes"]) == (BUG, "bug", [BUG, IDEA], [BUG])
            assert out["origin"] == "host", "any entry from a host makes the group's"
            _run(capsys, factory.cmd_seed, root, BUG, True)

            code, out = _run(capsys, factory.cmd_seed, root, [NIT, NIT_2])
            assert code == 0, out
    >       assert (out["kind"], out["title"]) == ("nit", "The drafts list logs twice")
    E       AssertionError: assert ('nit', None) == ('nit', 'The ...t logs twice')
    E
    E         At index 1 diff: None != 'The drafts list logs twice'
    E         Use -v to get more diff

    tests/test_factory_seed.py:317: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_takes_a_group_into_one_folder - ...
    1 failed, 17 passed, 21 deselected in 6.85s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    t=t.replace('''ENTRY_TITLE_RE = re.compile(r"^##\\s*\\[[^\\]]+\\]\\s*\\[[^\\]]+\\]\\s*(.*?)\\s*$")''','''ENTRY_TITLE_RE = re.compile(r"^##\\s*\\[[^\\]]+\\]\\s*\\[[^\\]]+\\]\\s*(.*?)\\s*$", re.M)''')
    old='''        if out["refusals"] and i == ident and not entries and why:
                break
    '''
    assert old in t; t=t.replace(old,'')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......................................                                  [100%]
    39 passed in 18.19s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    old='''@pytest.mark.portable
    @pytest.mark.parametrize("tier", [1, 2])
    def test_seed_question_offers_two_to_four_answers(tier) -> None:
        q = factory.seed_question(_start(tier), "./check.sh", [], "serving no outcome", "self", "local")
    '''
    new='''@pytest.mark.portable
    @pytest.mark.parametrize("tier", [1, 2])
    def test_seed_question_offers_two_to_four_answers(tier) -> None:
        """A group with a setup command, the longest form, still offers two to four answers."""
        start = {**_start(tier), "ids": [IDEA, FILED, BUG]}
        q = factory.seed_question(start, "./check.sh", [], "serving no outcome", "self", "local",
                                  setup="make deps")  # fmt: skip
    '''
    assert old in t; t=t.replace(old,new)
    anchor='''DRAFTED_SPEC = ('''
    add='''SETUP = "make setup {worktree} {main}"


    @pytest.mark.portable
    def test_seed_question_names_every_id_and_the_setup() -> None:
        """285 R5: the question opens every id of the group, and names the setup command as
        configured, placeholders unfilled; the preview adds its line before the run's; one seed with
        no setup is worded as before, byte for byte."""
        start = {**_start(2), "ids": [IDEA, FILED, BUG]}
        q = factory.seed_question(start, None, [], None, "self", "local", setup=SETUP)
        assert q.startswith(
            f"Open {IDEA}, {FILED} and {BUG} as Tier 2 change NNN-keep-drafts (NNN if still free "
            "when created), found here, in a new worktree and branch off main, set up by running "
            f"`{SETUP}` from the main checkout, write this spec"
        ), q
        one = _start(1)
        assert factory.seed_question(one, None, [], None, "self", "local") == factory.seed_question(
            {**one, "ids": [IDEA]}, None, [], None, "self", "local", setup=None
        )
        assert "set up by" not in factory.seed_question(one, None, [], None, "self", "local")
        preview = factory.seed_preview(_draft(1), None, one, None, setup=SETUP)
        assert f"\\nWorktree setup: {SETUP}\\n" in preview
        assert preview.index("## Approach") < preview.index("Worktree setup:") < preview.index("Gate:")
        assert "Worktree setup" not in factory.seed_preview(_draft(1), None, one, None)


    '''
    assert anchor in t; t=t.replace(anchor, add+anchor,1)
    old='''    assert shown == {
            "intent": sha(folder / "intent.md"),
            "spec": sha(folder / "runs" / "spec-draft.md"),
        }
    '''
    new='''    assert shown == {
            "intent": sha(folder / "intent.md"),
            "spec": sha(folder / "runs" / "spec-draft.md"),
            "ids": [IDEA],
            "setup": None,
        }
    '''
    assert old in t; t=t.replace(old,new)
    anchor='''def test_start_routes_a_seed_to_its_form('''
    add='''@needs_uv
    @pytest.mark.parametrize("tier", [1, 2])
    def test_seed_start_refuses_a_nit_not_taken_in(tmp_path, capsys, tier) -> None:
        """285 R7: every nit of the group must be on the drafts' `Nits taken in:` line, a Tier 1's
        Approach or a Tier 2's spec Requirements, each id whole: an id in prose alone, or a near id
        (`…-34` for `…-3`), takes nothing, and `start` writes no `shown`."""
        root = _host(tmp_path)
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA, NIT, NIT_2])
        assert code == 0, out
        folder = root / SEEDS / IDEA
        where = folder / ("intent.md" if tier == 1 else "runs/spec-draft.md")
        heading = "## Approach" if tier == 1 else "## Requirements"
        draft = _draft(tier).split("\\n## Approach", 1)[0]
        (folder / "runs").mkdir()

        def write(section: str) -> None:
            (folder / "intent.md").write_text(
                draft + (f"\\n{heading}\\n\\n{section}\\n" if tier == 1 else ""), encoding="utf-8"
            )
            if tier == 2:
                where.write_text(
                    DRAFTED_SPEC.replace("## Requirements\\n\\n", f"## Requirements\\n\\n{section}\\n\\n"),
                    encoding="utf-8",
                )

        write(f"Fixes {NIT_2} in passing.\\n\\nNits taken in: {IDEA}.")
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 1 and not (folder / "shown").exists(), out
        [why] = out["refusals"]
        assert NIT in why and NIT_2 in why and "Nits taken in:" in why, why
        write(f"Nits taken in: {NIT}, {NIT_2}.")
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["ids"] == [IDEA, NIT, NIT_2], out
        assert json.loads((folder / "shown").read_text(encoding="utf-8"))["ids"] == [IDEA, NIT, NIT_2]
        assert out["question"].startswith(f"Open {IDEA}, {NIT} and {NIT_2} as Tier {tier}")


    '''
    assert anchor in t; t=t.replace(anchor, add+anchor,1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "question or start" 2>&1 | tail -12
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'for': 'build', 'tier': 2, ...}
    E       assert (0 == 1)

    tests/test_factory_seed.py:630: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_question_offers_two_to_four_answers[1]
    FAILED tests/test_factory_seed.py::test_seed_question_offers_two_to_four_answers[2]
    FAILED tests/test_factory_seed.py::test_seed_question_names_every_id_and_the_setup
    FAILED tests/test_factory_seed.py::test_seed_start_writes_only_shown - Assert...
    FAILED tests/test_factory_seed.py::test_seed_start_refuses_a_nit_not_taken_in[1]
    FAILED tests/test_factory_seed.py::test_seed_start_refuses_a_nit_not_taken_in[2]
    6 failed, 3 passed, 33 deselected in 2.55s

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:80]; t=t.replace(old,new)

    rep('''def seed_question(
        start: dict, check: str | None, sensitive: list[str], serving: str | None, origin: str,
        ids_from: str | None,
    ) -> str:  # fmt: skip
        """The build gate's question for a seed, worded here so the skill never words its own: open
        it as a change of its tier (`NNN` until `new` claims the number), what it serves and where it
        came from as `/sdlc:intent` asks them, the GitHub issue a yes opens, the worktree, a Tier 2's
        spec and its spend so far, then `build_question()`'s run clauses, unchanged. A Tier 2 offers
        `revise a requirement` and leaves `no` to a dismissed dialog; a Tier 1 offers `no`."""
        seed, tier, base = start["seed"], start["tier"], start["base"]
        parts = [f"Open {seed} as Tier {tier} change NNN-{start['slug']} (NNN if still free when "
                 "created)"]  # fmt: skip''','''def seed_question(
        start: dict, check: str | None, sensitive: list[str], serving: str | None, origin: str,
        ids_from: str | None, *, setup: str | None = None,
    ) -> str:  # fmt: skip
        """The build gate's question for a seed group, worded here so the skill never words its own:
        open every id (`start`'s `ids`, else its `seed`) as a change of its tier (`NNN` until `new`
        claims the number), what it serves and where it came from as `/sdlc:intent` asks them, the
        GitHub issue a yes opens, the worktree and the `setup` command that runs on it, as
        configured, a Tier 2's spec and its spend so far, then `build_question()`'s run clauses,
        unchanged. A Tier 2 offers `revise a requirement` and leaves `no` to a dismissed dialog; a
        Tier 1 offers `no`."""
        tier, base = start["tier"], start["base"]
        seeds = _listed(start.get("ids") or [start["seed"]])
        parts = [f"Open {seeds} as Tier {tier} change NNN-{start['slug']} (NNN if still free when "
                 "created)"]  # fmt: skip''')
    rep('''    question += f", in a new worktree and branch off {base}"
        if tier == 2:
            question += ", write this spec (the spec-writer's draft run already spent)"''','''    question += f", in a new worktree and branch off {base}"
        if setup:
            question += f", set up by running `{setup}` from the main checkout"
        if tier == 2:
            question += ", write this spec (the spec-writer's draft run already spent)"''')
    rep('''def seed_preview(intent: str, spec: str | None, start: dict, check: str | None) -> str:
        """The seed gate's dialog preview: the draft intent's frontmatter, `## Problem` and
        `## Outcome`, a Tier 2's spec draft's `## Requirements`, then `build_preview()`'s run, cut to
        `PREVIEW_LINES`; the skill shows all of it above."""''','''def seed_preview(
        intent: str, spec: str | None, start: dict, check: str | None, *, setup: str | None = None
    ) -> str:
        """The seed gate's dialog preview: the draft intent's frontmatter, `## Problem` and
        `## Outcome` (a Tier 1's `## Approach` too, with its `Nits taken in:` line), a Tier 2's spec
        draft's `## Requirements`, the worktree's `setup` command, then `build_preview()`'s run, cut
        to `PREVIEW_LINES`; the skill shows all of it above."""''')
    rep('''        (intent, "## Outcome"),
            (spec, "## Requirements"),
        ):
            if text is not None:
                lines += ["", heading, "", _section(text, heading).strip("\\n")]
        lines += ["", build_preview(start, check)]''','''        (intent, "## Outcome"),
            (intent if spec is None and "\\n## Approach" in intent else None, "## Approach"),
            (spec, "## Requirements"),
        ):
            if text is not None:
                lines += ["", heading, "", _section(text, heading).strip("\\n")]
        if setup:
            lines += ["", f"Worktree setup: {setup}"]
        lines += ["", build_preview(start, check)]''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    old='''        (intent if spec is None and "\\n## Approach" in intent else None, "## Approach"),
    '''
    assert old in t; t=t.replace(old,'')
    t=t.replace('''    `## Outcome` (a Tier 1's `## Approach` too, with its `Nits taken in:` line), a Tier 2's spec
        draft's `## Requirements`, the worktree's `setup` command, then `build_preview()`'s run, cut
        to `PREVIEW_LINES`; the skill shows all of it above."""''','''    `## Outcome`, a Tier 2's spec draft's `## Requirements`, the worktree's `setup` command, then
        `build_preview()`'s run, cut to `PREVIEW_LINES`; the skill shows all of it above."""''')
    p.write_text(t)
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    t=t.replace('''preview.index("## Approach") < preview.index("Worktree setup:")''','''preview.index("## Outcome") < preview.index("Worktree setup:")''')
    p.write_text(t)
    EOF
    grep -n "Approach" plugins/factory/scripts/factory.py | sed -n 1,5p
Exit: 0
Output:
    99:**An upgrade to Tier 2.** A Tier 1 change found bigger than its Approach is upgraded only by the
    1686:            out["refusals"].append("a Tier 1 change has no spec: its intent's Approach is the spec")
    7904:NIT_SECTIONS = (("intent.md", "## Approach"), ("spec.md", "## Requirements"))

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:80]; t=t.replace(old,new)
    rep('''    preview the script words (`seed_question()`, `seed_preview()`). Its one write is `shown`, in
        the seed folder: the hashes of the draft intent and a Tier 2's spec draft, which `open-seed`
        checks before it makes the change. Refused, writing nothing, for any purpose but a build, with
        no draft, a tier that isn't 1 or 2, no slug, a Tier 2 with no spec draft, or no base."""
        main = main_checkout(root)
        folder = seed_folder(main, seed)
        cfg, warnings = load_config(main)
        text, meta, _ = _seed_draft(folder)''','''    preview the script words (`seed_question()`, `seed_preview()`), for the group `entry.md` holds
        (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
        folder: the hashes of the draft intent and a Tier 2's spec draft, the ids and the setup
        command, which `open-seed` checks before it makes the change. Refused, writing nothing, for
        any purpose but a build, with no `entry.md` or no draft, a tier that isn't 1 or 2, no slug, a
        Tier 2 with no spec draft, a nit of the group missing from the drafts' `Nits taken in:` line
        (`missing_nits()`), or no base."""
        main = main_checkout(root)
        folder = seed_folder(main, seed)
        cfg, warnings = load_config(main)
        text, meta, _ = _seed_draft(folder)
        ids = seed_ids(folder)''')
    rep('''    elif text is None:
            refusals.append(f"no draft intent.md in {out['folder']}: run seed {seed}, then draft it")
        elif tier is None or not out["slug"]:
            refusals.append("the draft intent needs a slug and tier: 1 or 2")
        elif tier == 2 and not spec_draft.is_file():
            refusals.append(f"no spec draft yet: run agent {seed} --task spec first")
        if not refusals and out["base"] is None:''','''    elif ids is None:
            refusals.append(f"no entry.md in {out['folder']}: run seed {seed} first")
        elif text is None:
            refusals.append(f"no draft intent.md in {out['folder']}: run seed {seed}, then draft it")
        elif tier is None or not out["slug"]:
            refusals.append("the draft intent needs a slug and tier: 1 or 2")
        elif tier == 2 and not spec_draft.is_file():
            refusals.append(f"no spec draft yet: run agent {seed} --task spec first")
        elif missing := missing_nits(folder, tier):
            where = "the intent's ## Approach" if tier == 1 else "the spec draft's ## Requirements"
            refusals.append(
                f"the drafts don't take in {_listed(missing)} on a `Nits taken in:` line in {where}: "
                f"add it, then run start {seed} again"
            )
        out["ids"] = ids
        if not refusals and out["base"] is None:''')
    rep('''    out["question"] = seed_question(
            out, check, _sensitive(main, base), serving, meta.get("origin") or "self", ids_from
        )
        spec = spec_draft.read_text(encoding="utf-8") if tier == 2 else None
        out["preview"] = seed_preview(text, spec, out, check)
        shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if tier == 2 else None}''','''    setup = out["worktree_setup"] = _base_setup(main)
        out["question"] = seed_question(
            out, check, _sensitive(main, base), serving, meta.get("origin") or "self", ids_from,
            setup=setup,
        )  # fmt: skip
        spec = spec_draft.read_text(encoding="utf-8") if tier == 2 else None
        out["preview"] = seed_preview(text, spec, out, check, setup=setup)
        shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if tier == 2 else None,
                 "ids": ids, "setup": setup}  # fmt: skip''')
    rep('''def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:''','''def missing_nits(folder: Path, tier: int) -> list[str]:
        """The group's nits (`entry.md`'s `[nit]` entries) the seed's drafts don't take in: not on a
        `Nits taken in:` line (`taken_lines()`) of the draft intent's `## Approach` for a Tier 1, or
        the spec draft's `## Requirements` for a Tier 2, each id matched whole, as `named_nits()`
        reads a change's. Never an id in prose."""
        entry = folder / SEED_ENTRY
        text = entry.read_text(encoding="utf-8") if entry.is_file() else ""
        nits = [i for i, e in seed_entries(text) if (m := ENTRY_TAG_RE.match(e)) and m.group(1) == "nit"]
        path, heading = (folder / "intent.md", "## Approach") if tier == 1 else (
            folder / SPEC_DRAFT, "## Requirements")  # fmt: skip
        draft = path.read_text(encoding="utf-8") if path.is_file() else ""
        named = taken_lines(_section(draft, heading))
        return [i for i in nits if not re.search(rf"(?<![\\w-]){re.escape(i)}(?![\\w-])", named)]


    def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py 2>&1 | tail -12
Exit: 0
Output:
                f"{start['max_runs']} agent runs"
            )
            lines = [gate, rounds]
            for level in ("full", "light"):
    >           models = start["models_at"][level]
                         ^^^^^^^^^^^^^^^^^^
    E           KeyError: 'models_at'

    plugins/factory/scripts/factory.py:1582: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_question_names_every_id_and_the_setup
    1 failed, 41 passed in 20.12s

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    old='''    preview = factory.seed_preview(_draft(1), None, one, None, setup=SETUP)'''
    new='''    models = {r: "opus" for r in factory.ROLES}
        one = {**one, "models_at": {"light": models, "full": models}}
        preview = factory.seed_preview(_draft(1), None, one, None, setup=SETUP)'''
    assert old in t; t=t.replace(old,new); p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py 2>&1 | tail -12
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........................................                               [100%]
    42 passed in 20.27s

### Call 28

Command:
    grep -rn "_sh(\|_run_check\|host's command" tests/*.py | head -20
Exit: 0
Output:
    tests/test_acceptance.py:17:# Accept runs each check through `_sh()`, so these prove it on Windows too.
    tests/test_evals.py:46:    pytest.mark.skipif(shutil.which("sh") is None, reason="the scaffold is sh, as _sh() is"),
    tests/test_windows.py:209:    """R7: a host's commands go through `_sh()`, never `shell=True`, which is `cmd.exe` there."""
    tests/test_windows.py:350:        assert sdlc._sh("echo hi") == ["/bin/sh", "-c", "echo hi"]
    tests/test_windows.py:353:    assert sdlc._sh("echo hi") == [r"C:\Git\usr\bin\sh.exe", "-c", "echo hi"]
    tests/test_windows.py:356:        sdlc._sh("echo hi")
    tests/test_retro.py:2401:    report runs none of the host's commands."""

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:80]; t=t.replace(old,new)
    rep('''def _seeded(tmp_path: Path, capsys, tier: int = 2, seed: str = IDEA) -> tuple[Path, Path]:
        """A host with `seed` prepared and its draft intent written; the host and the seed folder."""
        root = _host(tmp_path)''','''def _seeded(
        tmp_path: Path, capsys, tier: int = 2, seed: str = IDEA, config: str = ""
    ) -> tuple[Path, Path]:
        """A host with `seed` prepared and its draft intent written; the host and the seed folder."""
        root = _host(tmp_path, config)''')
    rep('''def _opened(tmp_path: Path, capsys, monkeypatch, tier: int = 1, seed: str = IDEA) -> tuple:
        """A seed drafted, its spec drafted for a Tier 2 (a stand-in session), shown by `start`."""
        root, folder = _seeded(tmp_path, capsys, tier, seed)''','''def _opened(
        tmp_path: Path, capsys, monkeypatch, tier: int = 1, seed: str = IDEA, config: str = ""
    ) -> tuple:
        """A seed drafted, its spec drafted for a Tier 2 (a stand-in session), shown by `start`."""
        root, folder = _seeded(tmp_path, capsys, tier, seed, config)''')
    anchor='''# ---------------------------------------------------------------- R6: nothing public before the yes'''
    add='''def _group_opened(tmp_path: Path, capsys, ids: list[str], config: str = "") -> tuple[Path, Path]:
        """A host with the group `ids` prepared, a Tier 1 draft taking in its nits, shown by `start`."""
        root = _host(tmp_path, config)
        code, out = _run(capsys, factory.cmd_seed, root, ids)
        assert code == 0, out
        folder = root / SEEDS / ids[0]
        nits = ", ".join(out["nits"])
        draft = _draft(1).replace("Keep them.", f"Keep them.\\n\\nNits taken in: {nits or 'none'}.")
        (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\\n")
        code, out = _run(capsys, factory.cmd_seed_start, root, ids[0], "build")
        assert code == 0, out
        return root, folder


    def _line(text: str, key: str) -> str | None:
        """Frontmatter line `key:`'s value as written, read as text, never through YAML."""
        head = text.split("\\n---\\n", 1)[0].splitlines()
        return next((ln.split(":", 1)[1].strip() for ln in head if ln.startswith(f"{key}:")), None)


    class SdlcSpy:
        """A stand-in for `_sdlc()` that records each subcommand and runs the real one."""

        def __init__(self) -> None:
            self.ran, self.real = [], factory._sdlc

        def __call__(self, args, cwd, **kw):
            self.ran.append(args[0])
            return self.real(args, cwd, **kw)


    @needs_uv
    @pytest.mark.parametrize(
        "ids, idea, fixes, closes, origin",
        [
            ([IDEA, FILED], f"[{IDEA}, {FILED}]", None, "[12, 15]", "self"),
            ([BUG, IDEA], f"[{BUG}, {IDEA}]", f"[{BUG}]", None, "host"),
            ([NIT, NIT_2], "", None, None, "self"),
        ],
    )
    def test_open_seed_writes_a_group_on_idea_fixes_and_closes(
        tmp_path, capsys, ids, idea, fixes, closes, origin
    ) -> None:
        """285 R8: a group's ideas and bugs go on `idea:` (a list for several, as `new` left it for
        none), its bugs on `fixes:`, its issues on `closes:`, `origin: host` from any host entry; a
        nit goes on neither line, the Approach carrying it."""
        root, folder = _group_opened(tmp_path, capsys, ids)
        code, out = _run(capsys, factory.cmd_open_seed, root, ids[0])
        assert code == 0 and out["refusals"] == [] and out["setup"] is None, out
        _, change = _change_of(root, out["change"])
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert (_line(text, "idea"), _line(text, "fixes")) == (idea, fixes), text
        assert (_line(text, "closes"), _line(text, "origin")) == (closes, origin), text
        if ids[0] == NIT:
            assert f"Nits taken in: {NIT}, {NIT_2}." in text
        assert not folder.exists()


    @needs_uv
    def test_open_seed_refuses_a_setup_or_group_changed_since_shown(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """285 R6: a group or a setup command that differs from what `start` showed makes no change."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
        spy = SdlcSpy()
        monkeypatch.setattr(factory, "_sdlc", spy)
        entry = folder / "entry.md"
        shown_entry = entry.read_text(encoding="utf-8")
        entry.write_text(shown_entry + "\\n" + factory.entry_text(root, FILED), encoding="utf-8")
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and any("group" in r for r in out["refusals"]), out
        entry.write_text(shown_entry, encoding="utf-8")
        (root / ".sdlc" / "config.toml").write_text(
            '[commands]\\nworktree_setup = "make deps"\\n', encoding="utf-8"
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "a setup command")
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and any("worktree_setup" in r for r in out["refusals"]), out
        assert "new" not in spy.ran and not (folder / "opened").exists()


    @needs_uv
    def test_open_seed_refuses_a_group_member_taken_since_shown(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """285 R9: a nit of the group taken by another change after `start` refuses the whole group,
        running no `new`, reading `nits` because the group has one, and keeping the folder."""
        root, folder = _group_opened(tmp_path, capsys, [IDEA, NIT])
        _taken(root, NIT)
        spy = SdlcSpy()
        monkeypatch.setattr(factory, "_sdlc", spy)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and any(NIT in r for r in out["refusals"]), out
        assert spy.ran == ["status", "nits"], spy.ran
        assert not (folder / "opened").exists() and (folder / "intent.md").is_file()


    def _setup(marker: Path, tail: str = "") -> str:
        """A host config whose setup appends the worktree, the main checkout and its cwd to `marker`."""
        command = f"echo {{worktree}} {{main}} $(pwd) >> {marker.as_posix()}{tail}"
        return f'[commands]\\nworktree_setup = "{command}"\\n'


    @needs_uv
    def test_worktree_setup_runs_once_after_new_and_never_before_the_yes(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """285 R10: no step before the yes runs the setup; `open-seed` runs it once from the main
        checkout, its placeholders filled, and a rerun after a stop past `new` never runs it again,
        whether the stop came before the setup or after it."""
        marker = tmp_path / "marker"
        root, folder = _opened(tmp_path / "a", capsys, monkeypatch, 2, config=_setup(marker))
        _run(capsys, factory.cmd_seed, root, BUG)
        _run(capsys, factory.cmd_seed, root, BUG, True)
        assert not marker.exists(), "seed, the spec, start and --discard run nothing"
        real_seeded = factory.seeded_intent

        def stop(*a, **k):
            raise KeyboardInterrupt("stopped after the setup")

        monkeypatch.setattr(factory, "seeded_intent", stop)
        with pytest.raises(KeyboardInterrupt):
            factory.cmd_open_seed(root, IDEA)
        capsys.readouterr()
        [line] = marker.read_text(encoding="utf-8").splitlines()
        name = (folder / "opened").read_text(encoding="utf-8").split()[0]
        tree, _ = _change_of(root, name)
        worktree, main, cwd = line.split()
        assert (worktree, main) == (tree.as_posix(), root.as_posix()), line
        assert Path(cwd).resolve() == root.resolve()
        monkeypatch.setattr(factory, "seeded_intent", real_seeded)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0 and out["setup"]["skipped"] and out["setup_ok"] is None, out
        assert len(marker.read_text(encoding="utf-8").splitlines()) == 1

        marker.unlink()
        root, folder = _opened(tmp_path / "b", capsys, monkeypatch, 1, config=_setup(marker))
        real_trees = factory.worktrees

        def stop_trees(*a, **k):
            raise KeyboardInterrupt("stopped before the setup")

        monkeypatch.setattr(factory, "worktrees", stop_trees)
        with pytest.raises(KeyboardInterrupt):
            factory.cmd_open_seed(root, IDEA)
        capsys.readouterr()
        assert (folder / "opened").is_file() and not marker.exists()
        monkeypatch.setattr(factory, "worktrees", real_trees)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0 and out["setup"]["exit"] == 0 and out["setup_ok"] is True, out
        assert len(marker.read_text(encoding="utf-8").splitlines()) == 1


    @needs_uv
    def test_a_failed_worktree_setup_is_reported_not_a_stop(tmp_path, capsys, monkeypatch) -> None:
        """285 R10: a setup exiting non-zero is reported with its exit and output's tail, and the
        change is still opened, its intent written and the seed folder removed."""
        marker = tmp_path / "marker"
        config = _setup(marker, "; echo boom; exit 3")
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1, config=config)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0 and out["refusals"] == [], out
        setup = out["setup"]
        assert (setup["exit"], out["setup_ok"]) == (3, False) and "boom" in setup["output"], out
        assert setup["command"] in config
        _, change = _change_of(root, out["change"])
        assert "# NNN" not in (change / "intent.md").read_text(encoding="utf-8")
        assert not folder.exists()


    @needs_uv
    def test_open_seed_refuses_under_autopilot(tmp_path, capsys, monkeypatch) -> None:
        """285 R11: under a live autopilot run `open-seed` refuses and runs nothing."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(common / factory.AUTOPILOT_RUN_LOCK))
        spy = SdlcSpy()
        monkeypatch.setattr(factory, "_sdlc", spy)
        with factory.autopilot.autopilot_lock(root):
            code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and "autopilot" in out["refusals"][0], out
        assert spy.ran == [] and not (folder / "opened").exists()


    '''
    rep(anchor, add+anchor)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py 2>&1 | tail -14
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'change': '001-keep-drafts', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr00...-<term>/pytest-2003/test_open_seed_refuses_under_a0/host/.claude/worktrees/001-keep-drafts',
    E       assert (0 == 1)

    tests/test_factory_seed.py:1072: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_open_seed_writes_a_group_on_idea_fixes_and_closes[ids0-[2026-12-04-34, 2026-12-04-36]-None-[12, 15]-self]
    FAILED tests/test_factory_seed.py::test_open_seed_writes_a_group_on_idea_fixes_and_closes[ids1-[2026-12-04-35, 2026-12-04-34]-[2026-12-04-35]-None-host]
    FAILED tests/test_factory_seed.py::test_open_seed_writes_a_group_on_idea_fixes_and_closes[ids2--None-None-self]
    FAILED tests/test_factory_seed.py::test_open_seed_refuses_a_setup_or_group_changed_since_shown
    FAILED tests/test_factory_seed.py::test_open_seed_refuses_a_group_member_taken_since_shown
    FAILED tests/test_factory_seed.py::test_worktree_setup_runs_once_after_new_and_never_before_the_yes
    FAILED tests/test_factory_seed.py::test_a_failed_worktree_setup_is_reported_not_a_stop
    FAILED tests/test_factory_seed.py::test_open_seed_refuses_under_autopilot - A...
    8 failed, 42 passed in 30.55s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:80]; t=t.replace(old,new)

    rep('''def _shown_refusals(folder: Path, seed: str, tier: str | None) -> list[str]:
        """Why the drafts aren't the ones `start` showed: never shown, or changed since."""
        try:
            shown = json.loads((folder / SEED_SHOWN).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return [f"nothing was shown: run start {seed} --for build and ask first"]
        found = []''','''def _shown_refusals(main: Path, folder: Path, seed: str, tier: str | None) -> list[str]:
        """Why the drafts aren't the ones `start` showed: never shown, or changed since, the group
        `entry.md` holds and the base branch's `commands.worktree_setup` included."""
        try:
            shown = json.loads((folder / SEED_SHOWN).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return [f"nothing was shown: run start {seed} --for build and ask first"]
        found = []
        if seed_ids(folder) != shown.get("ids"):
            found.append(f"the seed group changed since start showed it: run start {seed} again")
        if _base_setup(main) != shown.get("setup"):
            found.append(
                f"commands.worktree_setup changed since start showed it: run start {seed} again"
            )''')

    rep('''def cmd_open_seed(root: Path, seed: str) -> int:
        """After the person's yes, open seed `seed` as the change its drafts describe: refused,
        running no `new`, while a draft differs from what `start` showed (`shown`) or the seed is no
        longer open. Then `sdlc.py new` makes the change (its worktree, branch and, with GitHub
        numbering, its issue), `opened` records its name in the seed folder at once, so a rerun after
        a stop never runs `new` twice, and the rest follows, each step safe to repeat: the approved
        intent written (`seeded_intent()`), a Tier 2's spec draft moved into the change's `runs/`
        (`seeded_spec()`), the spec-writer's run records and the revisions' words moved
        (`SEED_MOVES`), the closes recorded in the ledger, `sdlc.py sync` run (a failure reported,
        never a refusal), and the seed folder removed last."""
        main = main_checkout(root)
        folder = seed_folder(main, seed)
        out: dict = {"seed": seed, "change": None, "worktree": None, "head": None, "issue": None,
                     "sync": None, "refusals": []}  # fmt: skip
        if not folder.is_dir():''','''# How long `open-seed` waits on a host's `commands.worktree_setup` before reporting it timed out.
    SETUP_TIMEOUT = 15 * 60


    def _run_setup(main: Path, command: str, tree: Path) -> dict:
        """Run the base branch's `commands.worktree_setup` once, from the main checkout, `{worktree}`
        and `{main}` filled as written (`_fill()`), as `/sdlc:intent` runs it: `open-seed`'s one host
        command, after build's yes alone, kept apart from `_run_check()`, whose slots, CPU share and
        timeout are the gate's. Its `command` as configured, `exit` (None when it timed out or
        couldn't start) and `output`'s tail; never raises."""
        filled = _fill(command, worktree=tree.as_posix(), main=main.as_posix())
        try:
            done = subprocess.run(
                _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT,
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
        except OSError as e:
            return {"command": command, "exit": None, "output": f"couldn't run: {e}"}
        output = (done.stdout or "") + (done.stderr or "")
        return {"command": command, "exit": done.returncode, "output": output[-300:]}


    def _group_of(folder: Path) -> list[dict]:
        """Each entry `entry.md` holds, as `seed` gave it: `id`, `kind` (its tag), `closes` and
        `origin` (`entry_fields()`)."""
        path = folder / SEED_ENTRY
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        return [{"id": i, **entry_fields(e)} for i, e in seed_entries(text)]


    def _still_open(main: Path, group: list[dict]) -> list[str]:
        """Why the group can't open now: an idea or bug no longer among `status`'s open seeds, or a
        nit an open change took (`_seed_nits()`, read only when the group holds a nit)."""
        items, _, why = _seed_items(main)
        if why:
            return [why]
        found = [
            f"{e['id']} is no longer an open seed: another change took it, or it left the register"
            for e in group if e["kind"] != "nit" and not any(i.get("id") == e["id"] for i in items)
        ]  # fmt: skip
        nits = [e["id"] for e in group if e["kind"] == "nit"]
        if nits:
            free, why = _seed_nits(main)
            found += [why] if why else [
                f"{i} is no longer an open nit: another change took it, or it left the register"
                for i in nits if i not in free
            ]  # fmt: skip
        return found


    def _listed_value(ids: list[str]) -> str:
        """A frontmatter value as intent writes it: `[a, b]`."""
        return f"[{', '.join(ids)}]"


    def cmd_open_seed(root: Path, seed: str) -> int:
        """After the person's yes, open seed group `seed` (its lead) as the change its drafts
        describe: refused, running nothing, under a live autopilot run (`autopilot_running()`), and,
        running no `new`, while a draft, the group or the base branch's `commands.worktree_setup`
        differs from what `start` showed (`shown`) or one of the group is no longer open
        (`_still_open()`). Then `sdlc.py new` makes the change (its worktree, branch and, with GitHub
        numbering, its issue), `opened` records its name in the seed folder at once, so a rerun after
        a stop never runs `new` twice, and the rest follows, each step safe to repeat: the setup
        command shown run once (`_run_setup()`, the `setup` marker written first, so a rerun never
        runs it again; a failure reported, never a stop), the approved intent written
        (`seeded_intent()`, the group on `idea:`, `fixes:` and `closes:`), a Tier 2's spec draft moved
        into the change's `runs/` (`seeded_spec()`), the spec-writer's run records and the revisions'
        words moved (`SEED_MOVES`), the closes recorded in the ledger, `sdlc.py sync` run (a failure
        reported, never a refusal), and the seed folder removed last."""
        main = main_checkout(root)
        folder = seed_folder(main, seed)
        out: dict = {"seed": seed, "change": None, "worktree": None, "head": None, "issue": None,
                     "sync": None, "setup": None, "setup_ok": None, "refusals": []}  # fmt: skip
        if autopilot_running(main):
            out["refusals"].append("autopilot never opens a seed through build: run it yourself")
            return emit(out, 1)
        if not folder.is_dir():''')

    rep('''        out["refusals"] = _shown_refusals(folder, seed, meta.get("tier"))
            if not out["refusals"]:
                items, _, why = _seed_items(main)
                if why or not any(i.get("id") == seed for i in items):
                    out["refusals"].append(
                        why or f"{seed} is no longer an open seed: another change took it, or it left "
                        "the register"
                    )  # fmt: skip
            if out["refusals"]:''','''        out["refusals"] = _shown_refusals(main, folder, seed, meta.get("tier"))
            if not out["refusals"]:
                out["refusals"] += _still_open(main, _group_of(folder))
            if out["refusals"]:''')

    rep('''    change = tree / work_rel(tree) / name
        number = name.split("-", 1)[0]
        entry = entry_fields(
            (folder / SEED_ENTRY).read_text(encoding="utf-8") if (folder / SEED_ENTRY).is_file() else ""
        )
        values = {"idea": seed, "depends_on": meta.get("depends_on", "")}
        values.update({k: meta[k] for k in ("serves",) if k in meta})
        values["origin"] = meta.get("origin") or entry["origin"]
        if entry["closes"]:
            values["closes"] = f"[{', '.join(str(n) for n in entry['closes'])}]"
        if entry["kind"] == "bug":
            values["fixes"] = f"[{seed}]"''','''    change = tree / work_rel(tree) / name
        number = name.split("-", 1)[0]
        command = _shown_setup(folder)
        if command and (folder / SEED_SETUP).is_file():
            out["setup"] = {"command": command, "skipped": "ran before this rerun"}
        elif command:
            (folder / SEED_SETUP).write_text(command + "\\n", encoding="utf-8", newline="\\n")
            out["setup"] = _run_setup(main, command, tree)
            out["setup_ok"] = out["setup"]["exit"] == 0
        group = _group_fields(_group_of(folder))
        values = {"depends_on": meta.get("depends_on", "")}
        if group["idea"]:
            values["idea"] = group["idea"][0] if len(group["idea"]) == 1 else _listed_value(group["idea"])
        values.update({k: meta[k] for k in ("serves",) if k in meta})
        values["origin"] = "host" if group["origin"] == "host" else meta.get("origin") or "self"
        if group["closes"]:
            values["closes"] = _listed_value([str(n) for n in group["closes"]])
        if group["fixes"]:
            values["fixes"] = _listed_value(group["fixes"])''')

    rep('''SEED_ENTRY, SEED_SHOWN, SEED_OPENED = "entry.md", "shown", "opened"''','''SEED_ENTRY, SEED_SHOWN, SEED_OPENED = "entry.md", "shown", "opened"
    # Written by `open-seed` just before it runs the setup command, so a rerun never runs it twice.
    SEED_SETUP = "setup"''')

    rep('''def _listed_value(ids: list[str]) -> str:''','''def _shown_setup(folder: Path) -> str | None:
        """The setup command `start` showed, from `shown`; None when it showed none."""
        try:
            shown = json.loads((folder / SEED_SHOWN).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        return shown.get("setup") if isinstance(shown, dict) else None


    def _listed_value(ids: list[str]) -> str:''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py 2>&1 | tail -14
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..................................................                       [100%]
    50 passed in 67.52s (0:01:07)

### Call 31

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_factory_seed.py tests/test_nits.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_factory_seed.py tests/test_nits.py && git diff --stat
Exit: 0
Output:
    2729 |     change that builds it (`building`, its `idea:` or `fixes:` line) and the one that takes it on
    2730 |     a `Nits taken in:` or held `Retire` line (`taken_by`, `_nit_claims()`), else null. None when the change's
         |                                                                                                     ^^^^^^^^^
    2731 |     checkout has no merge base with the base branch."""
    2732 |     nits, problems = nit_entries(root)
         |

    E501 Line too long (101 > 100)
       --> tests/test_factory_seed.py:323:101
        |
    321 | @needs_uv
    322 | def test_seed_with_worktree_setup_runs_nothing(tmp_path, capsys) -> None:
    323 |     """285 R4: a repo with `commands.worktree_setup` is no refusal; `seed` names it, runs nothing."""
        |                                                                                                     ^
    324 |     marker = tmp_path / "marker"
    325 |     command = f"echo ran >> {marker.as_posix()}"
        |

    Found 2 errors.
    [This command modified 3 files you've previously read: plugins/factory/scripts/factory.py, tests/test_nits.py, tests/test_factory_seed.py. Call Read before editing.]

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/sdlc.py"); t=p.read_text()
    old='''    against the base branch touches, or the `touching` paths do, or all. Each names the open
        change that builds it (`building`, its `idea:` or `fixes:` line) and the one that takes it on
        a `Nits taken in:` or held `Retire` line (`taken_by`, `_nit_claims()`), else null. None when the change's
        checkout has no merge base with the base branch."""'''
    new='''    against the base branch touches, or the `touching` paths do, or all. Each names the open
        change that builds it (`building`, its `idea:` or `fixes:` line) and the one that takes it on
        a `Nits taken in:` or held `Retire` line (`taken_by`, `_nit_claims()`), else null. None when
        the change's checkout has no merge base with the base branch."""'''
    assert old in t; p.write_text(t.replace(old,new))
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    old='''    """285 R4: a repo with `commands.worktree_setup` is no refusal; `seed` names it, runs nothing."""'''
    new='''    """285 R4: a repo with `commands.worktree_setup` is no refusal: `seed` names it and runs
        nothing."""'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_factory_seed.py tests/test_nits.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_factory_seed.py tests/test_nits.py && git diff plugins/factory/scripts/factory.py | grep "^[-+]" | grep -v "^+++\|^---" | head -0; git diff -U0 plugins/factory/scripts/factory.py | grep -c "^@@"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    4 files already formatted
    head: illegal line count -- 0
    36
    [This command modified 2 files you've previously read: tests/test_factory_seed.py, scripts/sdlc.py. Call Read before editing.]

### Call 33

Command:
    git diff -U0 plugins/factory/scripts/factory.py | grep "^@@" 
Exit: 0
Output:
    @@ -8825,2 +8943,2 @@ def seed_preview(intent: str, spec: str | None, start: dict, check: str | None)
    @@ -8834,0 +8953,2 @@ def seed_preview(intent: str, spec: str | None, start: dict, check: str | None)
    @@ -8842,0 +8963,17 @@ def _sha(path: Path) -> str:
    @@ -8846,4 +8983,7 @@ def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    @@ -8853,0 +8994 @@ def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    @@ -8862,0 +9004,2 @@ def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    @@ -8868,0 +9012,7 @@ def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    @@ -8884,0 +9035 @@ def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    @@ -8886,2 +9037,3 @@ def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    @@ -8889,2 +9041,3 @@ def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    @@ -8943,2 +9096,3 @@ def seeded_spec(scaffold: str, draft: str, number: str) -> str:
    @@ -8949,0 +9104,6 @@ def _shown_refusals(folder: Path, seed: str, tier: str | None) -> list[str]:
    @@ -8958,0 +9119,66 @@ def _shown_refusals(folder: Path, seed: str, tier: str | None) -> list[str]:
    @@ -8960,3 +9186,5 @@ def cmd_open_seed(root: Path, seed: str) -> int:
    @@ -8964,5 +9192,7 @@ def cmd_open_seed(root: Path, seed: str) -> int:
    @@ -8972 +9202,4 @@ def cmd_open_seed(root: Path, seed: str) -> int:
    @@ -8982 +9215 @@ def cmd_open_seed(root: Path, seed: str) -> int:
    @@ -8984,6 +9217 @@ def cmd_open_seed(root: Path, seed: str) -> int:
    @@ -9009,4 +9237,13 @@ def cmd_open_seed(root: Path, seed: str) -> int:
    @@ -9014,5 +9251,5 @@ def cmd_open_seed(root: Path, seed: str) -> int:

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    old='''@pytest.mark.portable
    def test_seed_commands_are_documented() -> None:'''
    new='''@pytest.mark.portable
    def test_build_skill_opens_a_group_and_reports_its_setup() -> None:
        """285 R13: the build skill takes one or more register ids as one change, has the drafted
        intent carry the group's nits on its `Nits taken in:` line, and names the repo's
        `worktree_setup` only after its WAIT, where `open-seed` reports it."""
        text = SKILL.read_text(encoding="utf-8")
        head = text.split("\\n---\\n", 1)[0]
        hint = head.split("argument-hint:", 1)[1].splitlines()[0]
        assert "one or more register ids" in hint, hint
        description = factory.re.search(r"^description: (.*)$", head, factory.re.M).group(1)
        assert "one change" in description and "seeds" in description
        body = text.split("\\n---\\n", 1)[1]
        seed = body.split("## A seed", 1)[1].split("\\n## Step 2", 1)[0]
        assert "Nits taken in:" in seed and "fixes:" in seed and f"{RUN} seed <id> [<id> …]" in seed
        wait = factory.re.search(r"^#+ .*WAIT.*$", text, factory.re.M).start()
        assert "worktree_setup" in text[wait:]
        assert "worktree_setup" not in text[:wait], "named only where open-seed reports it"


    @pytest.mark.portable
    def test_seed_commands_are_documented() -> None:'''
    assert old in t; t=t.replace(old,new)
    old='''    for word in ("`seed`", "`open-seed`", ".sdlc/reports/seeds/"):
            assert word in readme, word
    '''
    new='''    for word in ("`seed`", "`open-seed`", ".sdlc/reports/seeds/"):
            assert word in readme, word
        factory_paragraph = agents.split("**The factory: `plugins/factory/`.**", 1)[1].split("\\n\\n")[0]
        for word in ("worktree_setup", "open-seed"):
            assert word in factory_paragraph, f"285 R14: {word}"
        assert "/sdlc-factory:build <register id> …" in agents
        assert not factory.re.search(r"worktree_setup`, goes through", readme), "285 R14"
        reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        setup = next(ln for ln in reference.splitlines() if ln.startswith("worktree_setup ="))
        assert "/sdlc-factory:build" in setup, setup
    '''
    assert old in t; t=t.replace(old,new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "skill or documented" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_factory_seed.py:1196: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_build_skill_opens_a_group_and_reports_its_setup
    FAILED tests/test_factory_seed.py::test_seed_commands_are_documented - Assert...
    2 failed, 1 passed, 48 deselected in 1.74s

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/build/SKILL.md"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:80]; t=t.replace(old,new)
    rep('''Given a register id instead of a change, it also opens that seed as a change behind the same one question, drafting''','''Given one or more register ids instead of a change, it also opens those seeds as one change behind the same one question, as /sdlc:intent <id> <id> does (ideas, bugs and a theme's nits alike), drafting''')
    rep('''argument-hint: "[NNN — the change to add, or a register id (YYYY-MM-DD-N) — the seed to open and build]"''','''argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change]"''')
    rep('''**The argument's shape picks the path.** A register id (`2026-12-04-34`, as `/sdlc:status` prints
    it) is a seed: follow this section instead of Steps 0 and 1, then Step 2's question, then Step 3
    from its seed paragraph. Anything else is a change, and this section doesn't apply. A seed's path drafts
    everything privately in its folder, `.sdlc/reports/seeds/<id>/`, which ignores itself, and makes no
    worktree, branch, issue, commit or number before the yes: `open-seed` does all of that after it.''','''**The argument's shape picks the path.** One or more register ids (`2026-12-04-34`, as
    `/sdlc:status` prints them) are a seed group, opened as one change: follow this section instead of
    Steps 0 and 1, then Step 2's question, then Step 3 from its seed paragraph. Anything else is a
    change, and this section doesn't apply. The first id is the group's lead: its folder,
    `.sdlc/reports/seeds/<id>/`, holds the whole group's drafts, which ignores itself, and every
    command after `seed` takes the lead alone (`<id>` below). The path makes no worktree, branch,
    issue, commit or number before the yes: `open-seed` does all of that after it.''')
    rep('''uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id>
    ```

    `seed` writes the entry's text to `<folder>/entry.md` and gives what the intent is drafted from:
    `kind`, `title`, `closes` (the entry's `Issue:` numbers), `fixes` (the id, for a `[bug]`), `origin`
    (`host` only on `Origin: host`), `intent_template`, `outcomes` (each open outcome's `id` and `name`,
    null with no product doc), `ids_from` and `base`. **If there are refusals, show them and stop.**
    It refuses from anywhere but the main checkout on the base branch, for an id that isn't an open
    seed, an `Issue:` line that isn't `#N`, a repo whose `.sdlc/work/` is ignored or that names a
    `commands.worktree_setup` (which only `/sdlc:intent` runs), and a batch: those go through
    `/sdlc:intent <id>` and its `yes, for the factory`.''','''uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> [<id> …]
    ```

    `seed` writes every entry's text, in the order given, to `<folder>/entry.md` and gives what the
    intent is drafted from: `ids` (the group), `entries` (each one's `id`, `kind`, `title`, `closes`
    and `origin`), the lead's `kind` and `title`, and the group's `idea` (its ideas and bugs), `fixes`
    (its bugs), `nits` (its nits), `closes` (every `Issue:` number), `origin` (`host` when any entry
    says `Origin: host`), with `intent_template`, `outcomes` (each open outcome's `id` and `name`, null
    with no product doc), `ids_from` and `base`. **If there are refusals, show them and stop.** It
    refuses the whole group, writing nothing, from anywhere but the main checkout on the base branch,
    for an id that isn't an open seed or an open nit no change takes, an `Issue:` line that isn't
    `#N`, an id another seed folder holds (or a lead's folder holding another group: its `--discard`
    first), a repo whose `.sdlc/work/` is ignored, and a batch: those go through `/sdlc:intent <id>`
    and its `yes, for the factory`.''')
    rep('''why in a sentence), and, with `outcomes`, the product doc, to propose `serves:` as its Step 1 does,
    `- **Moves O<n>:**` lines included. Take in no nit unasked. `Write` it to `<folder>/intent.md`, in
    the intent template's shape (`intent_template`): frontmatter with `id: NNN`, `slug:`, `tier:`,
    `stage: plan`, `depends_on:`, `serves:` (only with a product doc), `origin:` (`seed`'s), `idea: <id>`,
    and `closes:` and `fixes:` from `seed`'s fields when they have any; then `# NNN — <title>`,
    `## Problem`, `## Outcome`, and for a Tier 1 `## Approach`, every section filled. Keep `NNN` as it
    is: the number exists only once `new` claims it.''','''why in a sentence), and, with `outcomes`, the product doc, to propose `serves:` as its Step 1 does,
    `- **Moves O<n>:**` lines included. For a group, one Problem covers every entry, as
    `/sdlc:intent <id> <id>` drafts one. Take in no nit but the group's. `Write` it to
    `<folder>/intent.md`, in the intent template's shape (`intent_template`): frontmatter with
    `id: NNN`, `slug:`, `tier:`, `stage: plan`, `depends_on:`, `serves:` (only with a product doc),
    `origin:` (`seed`'s), `idea:` (`seed`'s `idea`, bare for one, `[<a>, <b>]` for several, left empty
    for none), and `closes:` and `fixes:` from `seed`'s fields when they have any; then
    `# NNN — <title>`, `## Problem`, `## Outcome`, and for a Tier 1 `## Approach`, every section
    filled. With `nits`, a Tier 1's Approach holds a `Nits taken in: <id>, <id>.` line naming every
    one, and a Tier 2's Problem names each nit id, so the spec-writer puts them on its Requirements'
    `Nits taken in:` line: `start` refuses drafts that drop one. Keep `NNN` as it is: the number
    exists only once `new` claims it.''')
    rep('''the draft's tier, `max_runs`, mode, `ui`, `base`), with `seed`, `tier`, `slug` and `spec` (true
    for a Tier 2), `question` and `preview` in the seed's form, and refusals (no draft, a Tier 2 with
    no spec draft, no base): show them and stop. Its one write is `<folder>/shown`, the hashes of the
    drafts it showed: `open-seed` refuses a draft that changed after it. Then show, naming the seed:''','''the draft's tier, `max_runs`, mode, `ui`, `base`), with `seed` (the lead), `ids`, `tier`, `slug`
    and `spec` (true for a Tier 2), `question` and `preview` in the seed's form (naming every id, and
    the repo's setup command when it has one, which the yes then runs), and refusals (no draft, a
    Tier 2 with no spec draft, a nit of the group missing from the drafts' `Nits taken in:` line, no
    base): show them and stop. Its one write is `<folder>/shown`, the hashes of the drafts it showed
    with the ids and the setup command: `open-seed` refuses when any changed after it. Then show,
    naming the seeds:''')
    rep('''It refuses, running nothing, when a draft changed after `start` showed it, or the seed is no
    longer open: show the refusal and stop. Otherwise it runs `sdlc.py new` (the worktree, the branch
    and, with GitHub numbering, the issue), writes the approved intent as the change's `intent.md`
    with its number, moves a Tier 2's spec draft into the change's `runs/` with the scaffold's
    frontmatter, and the spec-writer's run records and `decisions.md` with it, records its `closes:`,
    syncs the issue and removes the seed folder. It gives `change`, its `worktree`, `head` and the
    `issue` it opened; a failed `sync` is reported, not a stop.''','''It refuses, running nothing, when a draft, the group or the setup command changed after `start`
    showed it, or one of the group is no longer open: show the refusal and stop. Otherwise it runs
    `sdlc.py new` (the worktree, the branch and, with GitHub numbering, the issue), then the repo's
    `commands.worktree_setup` when the question named it, once, from the main checkout, as
    `/sdlc:intent`'s Step 5 does; writes the approved intent as the change's `intent.md` with its
    number and the group on its `idea:`, `fixes:` and `closes:` lines, moves a Tier 2's spec draft
    into the change's `runs/` with the scaffold's frontmatter, and the spec-writer's run records and
    `decisions.md` with it, records its `closes:`, syncs the issue and removes the seed folder. It
    gives `change`, its `worktree`, `head`, the `issue` it opened and `setup` (its `command`, `exit`
    and `output`'s tail, or `skipped` on a rerun after it ran) with `setup_ok`: show the setup's
    result, and a failed one with its exit and output, then carry on, as intent does; a failed `sync`
    is reported, not a stop either.''')
    p.write_text(t)
    EOF
    grep -n "seed <id>\|open-seed <id>\|start <id>" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    260:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> [<id> …]
    304:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <id> --for build
    332:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> --discard
    393:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/build/SKILL.md"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:80]; t=t.replace(old,new)
    rep('''**Given a register id rather than a change**, skip Steps 0 and 1''','''**Given register ids rather than a change**, skip Steps 0 and 1''')
    rep('''For a seed it opens the change first, its tier, what it serves and where it came from, the GitHub
    issue a yes opens with `ids_from: github`, the worktree, and a Tier 2's spec, then asks the same
    run:

    > `Open <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <O3 (Few stops)>, found here, opening its GitHub issue with this title and intent, in a new worktree and branch off <base>, write this spec''','''For a seed group it opens the change first, every id, its tier, what it serves and where it came
    from, the GitHub issue a yes opens with `ids_from: github`, the worktree and the repo's
    `worktree_setup` command that runs on it, and a Tier 2's spec, then asks the same run:

    > `Open <id>, <id> and <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <O3 (Few stops)>, found here, opening its GitHub issue with this title and intent, in a new worktree and branch off <base>, set up by running `<command>` from the main checkout, write this spec''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "skill" tests/test_skills.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 98%]
    ......                                                                   [100%]
    510 passed, 49 deselected in 8.22s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/build/SKILL.md"); t=p.read_text()
    old="set up by running `<command>` from the main checkout, write this spec"
    assert t.count(old)==1; p.write_text(t.replace(old,"set up by running <command> from the main checkout, write this spec"))
    EOF
    sed -n 30,45p plugins/factory/README.md; sed -n 28,36p docs/REFERENCE.md; sed -n 95,102p docs/REFERENCE.md; grep -n "seed path,\|/sdlc-factory:build <register id>\|the only places it runs a host's command" AGENTS.md
Exit: 0
Output:
    ```toml
    [commands]
    check = "make check"                        # the gate /sdlc:ship runs on this diff; pass or fail
    build = "make integration"                  # the slow gate, run when a changed path matches:
    build_when = "^src/"                        #   a regex over `git diff --name-only`
    scan = "make scan"                          # drift across the whole repo; /sdlc:health runs it
    worktree_setup = "make setup {worktree}"    # after /sdlc:intent makes a worktree, run from the main checkout
    close_list = "ls /tmp/cache-{suffix}"       # read-only: what a closed change left outside git
    close_cleanup = "! make drop {id}"          # handed to the human by /sdlc:close; never run by a skill
    - `archive.command`: `{dir}` is the shipped folder's path, `{id}` and `{slug}` the change's, and
      `{sha}` the commit it landed as. It must exit 0 and print where the change went, or close stops
      before removing the folder.
    - `commands.worktree_setup`: `{worktree}` is the new worktree's path, and `{main}` the main
      checkout's, where it runs: a setup that links untracked data into the worktree names both.
    - `commands.close_list`: `{suffix}` is the change's branch name with `-` as `_`.
    - `commands.close_cleanup`: `{id}` is the change's number. A leading `!`, the prompt's prefix for
      a command the human types, is dropped when close runs it, since `sh` would read it as "not".
    125:enters the host's issue records (`upstream_send()`). And the factory's seed path,
    126:`/sdlc-factory:build <register id>`, which drafts a seed's intent, a Tier 2's spec (the
    314:through one function (`_run_check()`), the only places it runs a host's command, the base branch's

### Call 38

Command:
    sed -n 124,131p AGENTS.md; sed -n 312,318p AGENTS.md
Exit: 0
Output:
    checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
    enters the host's issue records (`upstream_send()`). And the factory's seed path,
    `/sdlc-factory:build <register id>`, which drafts a seed's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<id>/`, which
    ignores itself, and makes no branch, worktree, issue, commit or number until `open-seed` runs
    after the yes, refusing a draft that changed since it was shown (`cmd_seed()`,
    `cmd_open_seed()`). Never a stash (the stack is shared across worktrees), and never a merge of
    `main` into the branch, which close would put on `main`'s first-parent line, where
    agent, only the files the conflict names, which `resolve --continue` checks), and no agent commits.
    `factory.py agent` is the one place the factory runs `claude`, and `factory.py gate` and `check`,
    through one function (`_run_check()`), the only places it runs a host's command, the base branch's
    `[commands] check`, and `[commands] build` for `gate --land --build`, once at a train's tip when a
    change calls for it (`build_due()`). Landing, in `scripts/landing.py`, is the one place it commits,
    through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`): a batch lands as a train
    (`cmd_train()`, its state `TRAIN_STATE` in the git common dir, never in a tree), each change

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); t=p.read_text()
        for old,new in pairs:
            assert t.count(old)==1, (path, old[:70]); t=t.replace(old,new)
        p.write_text(t)
    edit("AGENTS.md", [
    ('''`/sdlc-factory:build <register id>`, which drafts a seed's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<id>/`, which
    ignores itself, and makes no branch, worktree, issue, commit or number until `open-seed` runs
    after the yes, refusing a draft that changed since it was shown (`cmd_seed()`,
    `cmd_open_seed()`).''','''`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
    command until `open-seed` runs after the yes, refusing a draft, group or setup command that
    changed since it was shown (`cmd_seed()`, `cmd_open_seed()`).'''),
    ('''through one function (`_run_check()`), the only places it runs a host's command, the base branch's
    `[commands] check`, and `[commands] build` for `gate --land --build`, once at a train's tip when a
    change calls for it (`build_due()`).''','''through one function (`_run_check()`), the only places it runs a host's command, the base branch's
    `[commands] check`, and `[commands] build` for `gate --land --build`, once at a train's tip when a
    change calls for it (`build_due()`); but for `open-seed`, which runs the base branch's
    `[commands] worktree_setup` once, after build's yes alone, the question naming it, and never under
    autopilot (`_run_setup()`).'''),
    ])
    edit("plugins/factory/README.md", [
    ('''Or skip `/sdlc:intent`: `/sdlc-factory:build <register id>` opens a seed and builds it behind the
    supervisor's one question. `seed` prepares a private folder for it, `.sdlc/reports/seeds/<id>/`,''','''Or skip `/sdlc:intent`: `/sdlc-factory:build <register id> …` opens one seed, or a group of them
    (ideas, bugs and a theme's nits) as one change, as `/sdlc:intent <id> <id>` does, and builds it
    behind the supervisor's one question. `seed` prepares a private folder for it, named by its first
    id, `.sdlc/reports/seeds/<id>/`,'''),
    ('''the intent (its tier, `serves:` and `origin:`), the spec and the run. Nothing is created, filed or
    committed before the yes: then `open-seed` makes the change through `sdlc.py new` (its worktree,
    branch and issue), writes the intent and the spec draft as they were shown, with the number
    filled, and the run starts. A no removes the folder (`seed <id> --discard`) and leaves the seed in
    the register. A batch, or a repo that names a `commands.worktree_setup`, goes through
    `/sdlc:intent`.''','''the intent (its tier, `serves:` and `origin:`), the spec, the repo's `commands.worktree_setup`
    when it names one, and the run. Nothing is created, filed, run or committed before the yes: then
    `open-seed` makes the change through `sdlc.py new` (its worktree, branch and issue), runs that
    setup command once from the main checkout, as `/sdlc:intent` does (a failure reported, never a
    stop), writes the intent and the spec draft as they were shown, with the number filled and the
    group on `idea:`, `fixes:` and `closes:`, and the run starts. A no removes the folder
    (`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    `/sdlc:intent`.'''),
    ])
    edit("docs/REFERENCE.md", [
    ('''worktree_setup = "make setup {worktree}"    # after /sdlc:intent makes a worktree, run from the main checkout''','''worktree_setup = "make setup {worktree}"    # after /sdlc:intent or /sdlc-factory:build makes a worktree, from the main checkout'''),
    ])
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "skill or documented" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 48 deselected in 0.31s

### Call 40

Command:
    grep -rn "worktree_setup\|seed <id>\|register id>" --include=*.md --include=*.py plugins/factory docs README.md skills | grep -v "^plugins/factory/skills/build/SKILL.md" | grep -v test_ | head -20
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 41

Command:
    git grep -n -e "worktree_setup" -e "seed <id>" -e "register id>" -- plugins/factory docs README.md skills ':!plugins/factory/skills/build/SKILL.md' | head -20
Exit: 0
Output:
    docs/REFERENCE.md:34:worktree_setup = "make setup {worktree}"    # after /sdlc:intent or /sdlc-factory:build makes a worktree, from the main checkout
    docs/REFERENCE.md:98:- `commands.worktree_setup`: `{worktree}` is the new worktree's path, and `{main}` the main
    plugins/factory/README.md:30:Or skip `/sdlc:intent`: `/sdlc-factory:build <register id> …` opens one seed, or a group of them
    plugins/factory/README.md:36:the intent (its tier, `serves:` and `origin:`), the spec, the repo's `commands.worktree_setup`
    plugins/factory/README.md:42:(`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    plugins/factory/scripts/factory.py:7553:        return emit({"refusals": ["--task intent needs --seed <id>"]}, 1)
    plugins/factory/scripts/factory.py:8605:    """`[commands] worktree_setup` as the base branch holds it (`_base_command()`): what `start`
    plugins/factory/scripts/factory.py:8608:    return _base_command(main, base, "worktree_setup") if base else None
    plugins/factory/scripts/factory.py:8672:    and a repo whose `.sdlc/work/` is ignored. A `commands.worktree_setup` is named, never run.
    plugins/factory/scripts/factory.py:8764:        worktree_setup=_base_setup(main),
    plugins/factory/scripts/factory.py:8984:    (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
    plugins/factory/scripts/factory.py:9035:    setup = out["worktree_setup"] = _base_setup(main)
    plugins/factory/scripts/factory.py:9098:    `entry.md` holds and the base branch's `commands.worktree_setup` included."""
    plugins/factory/scripts/factory.py:9108:            f"commands.worktree_setup changed since start showed it: run start {seed} again"
    plugins/factory/scripts/factory.py:9119:# How long `open-seed` waits on a host's `commands.worktree_setup` before reporting it timed out.
    plugins/factory/scripts/factory.py:9124:    """Run the base branch's `commands.worktree_setup` once, from the main checkout, `{worktree}`
    plugins/factory/scripts/factory.py:9188:    running no `new`, while a draft, the group or the base branch's `commands.worktree_setup`
    skills/intent/SKILL.md:282:`commands.worktree_setup`, run it from the **main checkout** next, in a subshell, `(<command>)`,
    skills/intent/batch.md:65:2. Create it with `new`, as a single run does, and run `worktree_setup` for it.
    skills/retro/SKILL.md:482:Disposition: seed <id>

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    old='''# `/sdlc-factory:build <seed id>` opens and builds a register seed behind one question. Before the
    # yes, everything is a private draft in the seed's folder under `.sdlc/reports/`, which ignores
    # itself: `seed` writes `entry.md`, the supervisor its draft `intent.md` (and `decisions.md` for a
    # revision's words), `agent <id> --task spec` the scaffold `spec.md` and the spec-writer's run
    # records under `runs/`, and `start <id> --for build` the hashes of what it showed, `shown`. No
    # branch, worktree, issue, commit or number exists until `open-seed`, after the yes, runs
    # `sdlc.py new` and moves what was shown into the change it made, then removes the folder.'''
    new='''# `/sdlc-factory:build <seed id> …` opens and builds one register seed, or a group of them as one
    # change (285), behind one question. Before the yes, everything is a private draft in the folder
    # of the group's first id, its lead, under `.sdlc/reports/`, which ignores itself: `seed` writes
    # `entry.md` (every entry, in order: the group's one record), the supervisor its draft `intent.md`
    # (and `decisions.md` for a revision's words), `agent <lead> --task spec` the scaffold `spec.md`
    # and the spec-writer's run records under `runs/`, and `start <lead> --for build` the hashes of
    # what it showed, `shown`. No branch, worktree, issue, commit or number exists, and no host
    # command runs, until `open-seed`, after the yes, runs `sdlc.py new` and the setup command the
    # question named, and moves what was shown into the change it made, then removes the folder.'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_seed.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_seed.py scripts/sdlc.py tests/test_nits.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    4 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 43

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 285 2>&1 | tail -25
Exit: 0
Output:
    FAILED tests/test_evidence_record.py::test_a_cited_file_read_never_run_says_so
    FAILED tests/test_factory_agent.py::test_a_row_names_its_purpose_task_and_round
    FAILED tests/test_factory_agent.py::test_a_run_with_no_figures_leaves_the_next_try_its_own_purpose
    FAILED tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    FAILED tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    FAILED tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    FAILED tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
    FAILED tests/test_train.py::test_changed_read_only_checks_go_to_the_approver
    FAILED tests/test_train.py::test_no_build_runs_unless_a_change_calls_for_it[no-build]
    FAILED tests/test_train.py::test_train_run_records_each_step - AssertionError...
    FAILED tests/test_train.py::test_train_run_stops_at_a_refused_push - Assertio...
    FAILED tests/test_train.py::test_train_run_cancels_between_steps - AssertionE...
    FAILED tests/test_train.py::test_no_build_runs_unless_a_change_calls_for_it[none-calls]
    FAILED tests/test_train.py::test_train_run_makes_the_stored_fix_once - Assert...
    FAILED tests/test_train.py::test_a_train_fix_already_made_goes_on_to_the_gate
    FAILED tests/test_train.py::test_a_fix_the_gate_needs_is_made_before_the_gate
    FAILED tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together
    FAILED tests/test_train.py::test_a_killed_train_run_resumes - AssertionError:...
    35 failed, 4648 passed, 30 skipped in 352.44s (0:05:52)

### Call 44

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_fits_100_columns tests/test_evidence_record.py::test_a_negated_citation_of_a_part tests/test_factory_agent.py::test_a_row_names_its_purpose_task_and_round 2>&1 | grep -E "Error|assert|^E " | head -30
Exit: 0
Output:
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [130] == []
    E
    E         Left contains one more item: 130
    E         Use -v to get more diff
    tests/test_feature_map.py:337: AssertionError
    >       assert _parted(tmp_path, cited, [after]) == []
    E               TypeError: _still_open() missing 1 required positional argument: 'group'
    plugins/factory/scripts/factory.py:2467: TypeError
            assert code == 0, out
    E               TypeError: _still_open() missing 1 required positional argument: 'group'
    plugins/factory/scripts/factory.py:2467: TypeError
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...

### Call 45

Command:
    grep -n "def _still_open\|_still_open(" plugins/factory/scripts/factory.py; sed -n 126,132p AGENTS.md; grep -n "def _group_of\|def _run_setup\|def _shown_setup\|def _listed_value\|def seed_ids\|def _base_setup\|def _seed_nits\|def _group_fields\|def _other_folders\|def missing_nits\|def seed_entries" plugins/factory/scripts/factory.py
Exit: 0
Output:
    9192:    (`_still_open()`). Then `sdlc.py new` makes the change (its worktree, branch and, with GitHub
    9219:            out["refusals"] += _still_open(main, _group_of(folder))
    `/sdlc-factory:build <register id> …`, which drafts a seed group's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
    command until `open-seed` runs after the yes, refusing a draft, group or setup command that
    changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). Never a stash (the stack is shared across worktrees), and never a merge of
    `main` into the branch, which close would put on `main`'s first-parent line, where
    `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.
    8586:def seed_entries(text: str) -> list[tuple[str, str]]:
    8598:def seed_ids(folder: Path) -> list[str] | None:
    8606:def _base_setup(main: Path) -> str | None:
    8613:def _seed_nits(main: Path) -> tuple[list[str], str | None]:
    8628:def _group_fields(entries: list[dict]) -> dict:
    8643:def _other_folders(main: Path, lead: str, ids: list[str]) -> list[str]:
    8965:def missing_nits(folder: Path, tier: int) -> list[str]:
    9125:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    9145:def _group_of(folder: Path) -> list[dict]:
    9173:def _shown_setup(folder: Path) -> str | None:
    9182:def _listed_value(ids: list[str]) -> str:

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    for old,new in [("def _still_open(main: Path, group: list[dict]) -> list[str]:","def _group_closed(main: Path, group: list[dict]) -> list[str]:"),
                    ("    (`_still_open()`). Then `sdlc.py new`","    (`_group_closed()`). Then `sdlc.py new`"),
                    ("out[\"refusals\"] += _still_open(main, _group_of(folder))","out[\"refusals\"] += _group_closed(main, _group_of(folder))")]:
        assert t.count(old)==1, old; t=t.replace(old,new)
    p.write_text(t)
    p=Path("AGENTS.md"); t=p.read_text()
    old='''changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). Never a stash (the stack is shared across worktrees), and never a merge of
    `main` into the branch,'''
    new='''changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). Never a stash (the stack is shared
    across worktrees), and never a merge of `main` into the branch,'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    awk 'length > 100 {print FILENAME": "FNR}' AGENTS.md plugins/factory/README.md; uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_fits_100_columns tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_gate.py::test_every_reply_is_filed_without_this_machine_s_paths 2>&1 | tail -3
Exit: 0
Output:
    plugins/factory/README.md: 453
    plugins/factory/README.md: 455
    plugins/factory/README.md: 528
    plugins/factory/README.md: 679
    plugins/factory/README.md: 750
    plugins/factory/README.md: 774
    plugins/factory/README.md: 802
    plugins/factory/README.md: 804
    plugins/factory/README.md: 805
    plugins/factory/README.md: 806
    plugins/factory/README.md: 807
    plugins/factory/README.md: 829
    plugins/factory/README.md: 830
    plugins/factory/README.md: 834
    plugins/factory/README.md: 837
    plugins/factory/README.md: 851
    plugins/factory/README.md: 856
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 163 passed in 35.76s

### Call 47

Command:
    python3 -c "
    for n,l in enumerate(open('AGENTS.md',encoding='utf-8').read().splitlines(),1):
        if len(l)>100: print(n,len(l),l)"; sed -n 128,134p AGENTS.md
Exit: 0
Output:
    131 122 across worktrees), and never a merge of `main` into the branch, which close would put on `main`'s first-parent line, where
    which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
    command until `open-seed` runs after the yes, refusing a draft, group or setup command that
    changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). Never a stash (the stack is shared
    across worktrees), and never a merge of `main` into the branch, which close would put on `main`'s first-parent line, where
    `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.

    **Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Every

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); t=p.read_text()
    old='''across worktrees), and never a merge of `main` into the branch, which close would put on `main`'s first-parent line, where
    `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.'''
    new='''across worktrees), and never a merge of `main` into the branch, which close would put on `main`'s
    first-parent line, where `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_fits_100_columns 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.02s

### Call 49

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 285 2>&1 | tail -8
Exit: 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 50

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py tests/test_nits.py tests/test_skills.py tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 12%]
    ........................................................................ [ 24%]
    ........................................................................ [ 37%]
    ........................................................................ [ 49%]
    ........................................................................ [ 61%]
    ........................................................................ [ 74%]
    ........................................................................ [ 86%]
    ........................................................................ [ 98%]
    ......                                                                   [100%]
    582 passed in 32.90s

### Call 51

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    364 files already formatted
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M tests/test_factory_seed.py
     M tests/test_nits.py
    ?? .sdlc/work/285-build-opens-several-seeds/

