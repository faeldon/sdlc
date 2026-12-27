# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f5b0639e-cc5a-47e9-8ff5-33e27c2cc4f1
Task: build

### Call 1

Command:
    ls .sdlc/work/631-tunes-point-to-each-other && cat .sdlc/work/631-tunes-point-to-each-other/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    In `tuning.py`, a `core` part: run the `sdlc.py` that `factory.sdlc_path()` gives, `tune`, once,
    with `child_env()`, read its JSON, and keep the four keys' `figures` as they are (named by
    `CORE_TUNE_KEYS`, a tuple); on any failure, `core` is null and `core_why` says which. Report it
    beside `keys`. In the factory's tune skill, Step 4 (and the no-edit stop in Step 1) ends with
    `<keys> have figures in sdlc.py tune: run /sdlc:setup tune to see them and propose values.` when
    `core` lists any key with a measured row, naming those keys; Step 0 names `core` beside the other
    fields. In `skills/retro/SKILL.md`, Step 2's settings bullet gains the factory's keys from the
    counts it already holds (slot waits against `machine.slots`, base moves against `land.moves`,
    ejections and train sizes against `land.batch`, the share at full depth against `rounds` and
    `[light]`), disposition `/sdlc-factory:tune`, only when `prose.factory_skills` is present; Step 3's
    Tune disposition names whichever tune owns the key; Step 7's end line names the tunes the
    findings need. `tests/test_factory_tune.py` pins `core` (four keys, figures copied, null with a
    `why` when `sdlc.py` can't be found or its output won't parse, and no write to `.sdlc/config.toml`);
    `tests/test_skills.py` pins the factory skill's end line with its condition and the
    retrospective's widened bullet and end line.
    ?? .sdlc/work/631-tunes-point-to-each-other/
    d954173f The factory README says what a background session was measured to do
    99c32b10 File 2026-12-27-20
    bbe95352 Close 614-train-patches-faults-together

### Call 2

Command:
    cat plugins/factory/scripts/tuning.py && grep -n "tune\|def sdlc_path\|def child_env" plugins/factory/scripts/factory.py | head -60 && cat plugins/factory/skills/tune/SKILL.md
Exit: 0
Output:
    `Edit` `.sdlc/factory.toml` exactly as approved, then:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tune --commit
    ```

    It commits that file alone, on the base branch in the main checkout, through `sdlc.py
    setup-commit`. If it refuses, say what it printed: the edit stays in the file, and the next run's
    `--check` shows it as `dirty`.

    ## Step 4 — Report

    Give the commit's subject and short `sha`. Then print each `/sdlc:idea` and `/sdlc:bug` line from
    Step 1. Every factory run reads the committed file from now on.

    ## Out of scope

    - `.sdlc/config.toml`, the register, a change folder or any other file: `/sdlc:setup tune` tunes
      the core's keys.
    - Filing a seed or a bug, pushing, or running under autopilot or in an agent's session.

### Call 3

Command:
    sed -n 160,215p plugins/factory/scripts/factory.py && sed -n 15765,15820p plugins/factory/scripts/factory.py && grep -n "sdlc_path()" plugins/factory/scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
        arg("--approved", help="with --commit: the key of what the pull request's question named"),
    )
    def cli_tune(root: Path, args) -> int:
        if (args.check or args.approved) and not args.commit:
            raise UsageError("--check and --approved go with --commit")
        return cmd_tune(root, args.commit, args.check, args.approved)


    plugins/factory/scripts/autopilot.py:765:    `sdlc_path()` finds the `sdlc` this factory runs."""
    plugins/factory/scripts/factory.py:17:the `sdlc.py` of its own version, beside it (`sdlc_path()`), so ship, base, resolve, upgrade and
    plugins/factory/scripts/factory.py:19:records, from beside that `sdlc.py`, through `sdlc_path()`, as it starts (495): core reads the
    plugins/factory/scripts/factory.py:195:    `sdlc` that `sdlc_path()` names: the module `sdlc.py` reads them with too, so a record is
    plugins/factory/scripts/factory.py:199:    path, why = sdlc_path()
    plugins/factory/scripts/factory.py:12025:    path, _ = sdlc_path()
    plugins/factory/scripts/factory.py:12281:    path, why = sdlc_path()
    plugins/factory/scripts/factory.py:12431:def cmd_sdlc_path() -> int:
    plugins/factory/scripts/factory.py:12432:    path, why = sdlc_path()
    plugins/factory/scripts/factory.py:12443:    return cmd_sdlc_path()
    plugins/factory/scripts/factory.py:13383:    path, _ = sdlc_path()
    plugins/factory/scripts/landing.py:34:version (`factory.sdlc_path()`); a branch moves only by `resolve --onto`, `land --close`,

### Call 4

Command:
    grep -n "def tune\b\|def tune(" -A60 scripts/retro.py | head -120; grep -n "def cmd_tune" -A25 scripts/sdlc.py
Exit: 0
Output:
    8140-    if not parsed:
    8141-        return sdlc._refused(warnings[0])
    8142-    parts = []
    8143-    for name, part in tune(home, cfg).items():
    8144-        rows = [json.dumps(r, ensure_ascii=False) for r in (part if isinstance(part, list) else [])]
    8145-        said = "[\n" + ",\n".join(rows) + "\n]" if rows else json.dumps(part, ensure_ascii=False)
    8146-        parts.append(f'"{name}": {said}')
    8147-    print("{" + ",\n".join(parts) + "}")
    8148-    return 0
    8149-
    8150-
    8151-# What a retrospective may change on an entry already in the register: its rank and its theme.
    8152-RERANK_KEYS = ("Priority", "Theme")
    8153-
    8154-
    8155-def register_drift(old: list[dict], new: list[dict]) -> list[str]:
    8156-    """What a retrospective did to the register beyond re-ranking: each entry the committed one
    8157-    held that is gone, or changed in more than its `RERANK_KEYS` lines (its heading, tag, prose,
    8158-    or any other key line). Entries added are a retrospective's seeds, and fine."""
    8159-    after = {e["id"]: e for e in new if e["id"]}

### Call 5

Command:
    grep -n "^def _sdlc\b\|^def _sdlc(" -A45 plugins/factory/scripts/factory.py; sed -n 12270,12300p plugins/factory/scripts/factory.py
Exit: 0
Output:
        path, why = sdlc_path()
        if path is None:
            return 1, None, why or ""
        _git_forget()  # what it runs may move a ref the open memo kept (310)
        uv = shutil.which("uv")
        argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]
        env = {k: v for k, v in host_env().items() if k not in UNSET_FOR_SDLC}
        if pinned:
            env[OWN_SCRIPT_ENV] = "factory"
        if cpus is not None:
            env[SDLC_CPUS] = str(cpus)
        try:
            done = subprocess.run(
                [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
                errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=timeout or SDLC_TIMEOUT,
            )  # fmt: skip
        except (OSError, subprocess.TimeoutExpired) as e:
            return 1, None, f"sdlc.py {args[0]} couldn't run: {e}"
        try:
            data = json.loads(done.stdout)

### Call 6

Command:
    wc -l tests/test_factory_tune.py && sed -n 1,120p tests/test_factory_tune.py && grep -n "^def test\|monkeypatch.*_sdlc\|sdlc_path" tests/test_factory_tune.py
Exit: 0
Output:
            if top == "models":
    86:def test_tune_prints_a_key_a_line_and_writes_nothing(tmp_path: Path, capsys) -> None:
    135:def test_tune_lists_every_key_once(tmp_path: Path, capsys) -> None:
    173:def test_tune_marks_the_keys_that_can_lighten_a_review(tmp_path: Path, capsys) -> None:
    185:def test_a_figure_is_unmeasured_never_zero(tmp_path: Path, capsys) -> None:
    200:def test_a_figure_over_too_few_changes_says_few(tmp_path: Path, capsys) -> None:
    214:def test_tune_refuses_a_config_that_won_t_parse(tmp_path: Path, capsys) -> None:
    229:def test_tune_with_no_history_says_why_once(tmp_path: Path, capsys) -> None:
    247:def test_tune_reads_the_newest_thirty_closes(tmp_path: Path, capsys) -> None:
    280:def test_tune_counts_each_reviewer_s_kept_and_dropped_lines(tmp_path: Path, capsys) -> None:
    327:def test_tune_splits_rounds_by_depth(tmp_path: Path, capsys) -> None:
    349:def test_tune_splits_a_role_s_spend_by_model_and_effort(tmp_path: Path, capsys) -> None:
    389:def test_tune_reads_the_machine_waits_and_use(tmp_path: Path, capsys) -> None:
    409:def test_tune_reads_the_landing_figures(tmp_path: Path, capsys) -> None:
    437:def test_tune_overall_rows(tmp_path: Path, capsys) -> None:
    477:def test_tune_notes_only_what_holds(tmp_path: Path, capsys) -> None:
    501:def test_tune_commit_names_the_factory_config_alone(tmp_path: Path, capsys, monkeypatch) -> None:
    514:    monkeypatch.setattr(factory, "_sdlc", fake)
    533:def test_tune_flags_go_with_commit(tmp_path: Path) -> None:
    545:def test_tune_skill_writes_nothing_before_its_wait() -> None:

### Call 7

Command:
    grep -n "tune\|factory_skills\|^## " skills/retro/SKILL.md; grep -n "tune" tests/test_skills.py | head -30; git log --oneline -1 --grep=625; 
Exit: 0
Output:
    561:## Speed
    593:## Step 7 — Report and stop
    608:argue against: run /sdlc:setup tune to see their figures and propose values.`; with none, leave it
    611:## Out of scope
    117:    "sdlc-factory:tune",
    239:    "sdlc-factory:tune": [],
    251:        "sdlc-factory:spike", "sdlc-factory:tune",
    366:    "sdlc-factory:tune": ["diff"],
    1721:def test_tune_s_side_file_stays_short() -> None:
    1722:    """561 R12: `tune.md` holds the goal, the outlets and the order of the writes: the figures are
    1724:    lines = (ROOT / "skills" / "setup" / "tune.md").read_text(encoding="utf-8").splitlines()
    1725:    assert len(lines) <= 70, f"setup's tune.md is {len(lines)} lines"
    3128:def test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting() -> None:
    3130:    the key, its value and the figure, disposed of as tune, never a seed or a proposed value; the
    3131:    report ends naming `/sdlc:setup tune` only when the pass found one."""
    3134:                   "tune: `/sdlc:setup tune`, never a seed and never a proposed value",
    3135:                   "Read no tune output for it"):  # fmt: skip
    3137:    assert "**Tune**" in steps["3"] and "`/sdlc:setup tune`" in steps["3"]
    3140:        "setting(s) the figures argue against: run /sdlc:setup tune to see their figures and "
    8efcfebd Close 625-tunes-are-pointed-to

### Call 8

Command:
    sed -n 165,175p skills/retro/SKILL.md; sed -n 370,390p skills/retro/SKILL.md; sed -n 462,486p skills/retro/SKILL.md; sed -n 593,612p skills/retro/SKILL.md; sed -n 3120,3150p tests/test_skills.py; grep -n "pipeline\|slot\|moves\|eject\|full depth\|depth" skills/retro/SKILL.md | head -30
Exit: 0
Stages: 0 0
Output:
            "setting(s) the figures argue against: run /sdlc:setup tune to see their figures and "
            "propose values.`" in steps["7"]
        )


    def test_intent_proposes_what_a_change_serves_and_its_gate_names_it() -> None:
        """Asking which outcomes a change serves was most of intent's stops beyond its gate, though the
        seed usually said: intent proposes the line in its draft, and the retrospective still counts
        it as the person's decision because the gate's question names it."""
        text = BY_ID["sdlc:intent"].read_text(encoding="utf-8")
        step1 = text.split("## Step 1")[1].split("## Step 2")[0]
    64:  or null for no line) and `moves` (its `**Moves O1:**` lines: what should change if it works).
    158:  change whose start couldn't be found, and `overrides` the factory's ejections by cause, its
    214:    (`Bash:git:push`, `Edit`) with `asked`, `rejected` and the `changes` it came from, the
    235:  (with `release` and `moves`) and the open changes that do. `unlinked` are closed changes with no
    372:   `unknown`, say why and propose nothing about the review's depth. Each such seed states both
    379:   in `.sdlc/config.toml` (`pipeline`'s gate seconds and slot waits against `commands.check`, its
    384:   own question decides. `[review]`'s depth stays with `rate`, above, as a seed. Read no tune
    391:   whether what its `moves` said should change did, and note a `release` of null: its users
    459:   `/sdlc:idea <id>`. A retrospective never removes or rewrites an entry, and `retro-commit`

### Call 9

Command:
    sed -n 145,165p skills/retro/SKILL.md; grep -n "def _pipeline" -A40 scripts/retro.py | grep -n '"' | head -40
Exit: 0
Stages: 0 0 0
Output:
    71:3578-                        ("the last", pipeline["gates"]["previous"])):  # fmt: skip
    73:3580-            lines.append(f"- Gates, {side}: no earlier window to compare.")
    79:3586-            core = g.get("core_seconds")
    80:3587-            per_core = f"; core-seconds {_spread_text(core, '')}" if core and core["n"] else ""
    81:3588-            taken = g.get("from_check")
    82:3589-            more = f"; {taken} more taken from a check" if taken else ""
    84:3591-                f"- {said.capitalize()} gates, {side}: {_spread_text(g['seconds'])}{per_core}; "
    85:3592-                f"slot wait {_spread_text(g['wait'])}{more}."
    87:3594-            for group, f in (g.get("by_class") or {}).items():
    89:3596-                    f"  - {_group_name(group)}: {_spread_text(f['seconds'])}; slot wait "
    90:3597-                    f"{_spread_text(f['wait'])}."
    92:3599-    lines += [_mix_text(note, dict(named)[note["kind"]])
    93:3600-              for note in pipeline["gates"].get("mix") or []]  # fmt: skip
    94:3601-    land = pipeline["landing"]
    95:3602-    e, n = land["ejections"], land["n"]
    96:3603-    causes = ", ".join(f"{c} {e.get(c, 0)}" for c in EJECT_CAUSES)
    98:3605-        f"- Landing gates: {land['gates']['total']} over {n} factory landings "
    101:3776-    """Quality's pipeline part: the red-gate rate per build, the round check's misses (321), the
    103:3778-    nothing with no factory change, which the escapes' part already says."""
    104:3779-    if pipeline is None or not pipeline["factory"]:

### Call 10

Command:
    grep -n "pipeline" skills/retro/SKILL.md | head; grep -n "pipeline" -A12 skills/retro/SKILL.md | sed -n 1,40p
Exit: 0
Stages: 0 0
Output:
    379:   in `.sdlc/config.toml` (`pipeline`'s gate seconds and slot waits against `commands.check`, its
    379:   in `.sdlc/config.toml` (`pipeline`'s gate seconds and slot waits against `commands.check`, its
    380-   round checks a landing put back against `commands.round_check`, its landings by how they were
    381-   gated against `commands.land_rest`, `metrics`' stops far past `target` against
    382-   `metrics.stop_allowance`) is a finding naming the key, its value and the figure, whose
    383-   disposition is tune: `/sdlc:setup tune`, never a seed and never a proposed value, since tune's
    384-   own question decides. `[review]`'s depth stays with `rate`, above, as a seed. Read no tune
    385-   output for it, and a small `n` argues against nothing.
    386-4. **Product**, only when `product` isn't null. Whether the work is going where the users are,
    387-   judged from `product.evidence` against each outcome's measure in the product doc. Score every
    388-   open outcome in `product.items` the way the direction pass scores its items (done, dropped,
    389-   revised, carried), citing the evidence row that decides it, or saying none bears on it: an
    390-   outcome with no evidence is carried, never done. For each change in `product.outcomes`, say
    391-   whether what its `moves` said should change did, and note a `release` of null: its users

### Call 11

Command:
    sed -n 2241,2340p scripts/retro.py | grep -n '"[a-z_]*":' | head -40
Exit: 0
Stages: 0 0 0
Output:
    73:        "round_check": {
    74:            "changes": len(scoped),
    75:            "missed": len(missed),
    76:            "ejections": sum(c["gate_ejections"] for c in scoped),
    77:            "rate": _share(len(missed), len(scoped)),
    78:            "n": len(scoped),
    80:        "machine": machine,
    81:        "use": _machine_use(found, recs),
    82:        "accepts": _accepts(window),
    83:        "red_gate": {
    84:            "builds": len(builds),
    85:            "red": sum(builds),
    86:            "rate": _share(sum(builds), len(builds)),
    87:            "n": len(builds),
    89:        "landing": {
    90:            "n": n,
    96:            "gates": {"total": land_gates, "per_change": _share(land_gates, n)},
    97:            "ejections": {
    99:                "total": sum(causes.values()),
    100:                "changes": sum(1 for c in lands if c["ejections"]),

### Call 12

Command:
    sed -n 2329,2370p scripts/retro.py; grep -n "depth\|moves\|train" skills/retro/SKILL.md | sed -n 1,30p
Exit: 0
Stages: 0 0
Output:
            },
            "depth": {
                "full": deep.count("full"),
                "light": deep.count("light"),
                "share": _share(deep.count("full"), len(deep)),
                "n": len(deep),
                **_coverage(found, lambda c: c["depth"] is not None, lambda c: "depth not recorded"),
            },  # fmt: skip
            "unreviewed": {
                "with_paths": len(paths),
                "paths": sum(paths),
                "unknown": sum(1 for v in said if v == "unknown"),
                "none": sum(1 for v in said if v == 0),
    64:  or null for no line) and `moves` (its `**Moves O1:**` lines: what should change if it works).
    159:  stopped trains and the fixes asked at landing. Each count carries its `n`, null over none.
    235:  (with `release` and `moves`) and the open changes that do. `unlinked` are closed changes with no
    372:   `unknown`, say why and propose nothing about the review's depth. Each such seed states both
    384:   own question decides. `[review]`'s depth stays with `rate`, above, as a seed. Read no tune
    391:   whether what its `moves` said should change did, and note a `release` of null: its users
    459:   `/sdlc:idea <id>`. A retrospective never removes or rewrites an entry, and `retro-commit`

### Call 13

Command:
    sed -n 495,560p tests/test_factory_tune.py
Exit: 0
Output:
    TUNE_CALL = re.compile(r"factory\.py tune\b([^\n`]*)")


    def test_tune_skill_writes_nothing_before_its_wait() -> None:
        """R16: before its WAIT the skill runs `config`, `tune` and `tune --commit --check` alone;
        after it, `tune --commit`, `--approved` only on the pull-request path."""
        text = frontmatter.load(SKILL).content
        before, after = re.split(r"(?m)^#+ .*WAIT.*$", text, maxsplit=1)
        forms = {m.group(1).strip() for m in TUNE_CALL.finditer(before)}
        assert forms and forms <= {"", "--commit --check"}, forms
        assert "--commit --check" in forms
        assert "factory.py config" in before
        later = {m.group(1).strip() for m in TUNE_CALL.finditer(after)}
        assert "--commit" in later, later
        assert later <= {"--commit", "--commit --approved <approves>"}, later
        side = (SKILL.parent / "pr.md").read_text(encoding="utf-8")
        assert {m.group(1).strip() for m in TUNE_CALL.finditer(side)} <= {
            "--commit --approved <approves>", "--commit --check",
        }  # fmt: skip

### Call 14

Command:
    python3 - <<'EOF'
    p='tests/test_factory_tune.py'
    s=open(p).read()
    s=s.replace('''tuning = factory.tuning
    SKILL = ROOT / "plugins" / "factory" / "skills" / "tune" / "SKILL.md"
    ''','''tuning = factory.tuning
    SKILL = ROOT / "plugins" / "factory" / "skills" / "tune" / "SKILL.md"
    REAL_SDLC = factory._sdlc


    @pytest.fixture(autouse=True)
    def _no_core_run(monkeypatch) -> None:
        """Every test but those of the core part reads no `sdlc.py tune`: each run of it is a process."""
        monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (1, None, "not run here"))
    ''')
    s=s.replace('''    """R1: one JSON object, its parts `window`, `keys`, `overall`, `max_runs` and `warnings`, a
        key or an `overall` row a line, read from the main checkout from any checkout; nothing in the
        checkout, the git common dir or the refs changes."""
        root = _repo(tmp_path)''','''    """R1: one JSON object, its parts `window`, `keys`, `core`, `core_why`, `overall`, `max_runs`
        and `warnings`, a key or an `overall` row a line, read from the main checkout from any
        checkout; nothing in the checkout, the git common dir or the refs changes, the one run of
        `sdlc.py tune` included (631)."""
        monkeypatch.setattr(factory, "_sdlc", REAL_SDLC)
        root = _repo(tmp_path)''')
    s=s.replace('''def test_tune_prints_a_key_a_line_and_writes_nothing(tmp_path: Path, capsys) -> None:''','''def test_tune_prints_a_key_a_line_and_writes_nothing(
        tmp_path: Path, capsys, monkeypatch
    ) -> None:''')
    s=s.replace('''    assert list(data) == ["window", "keys", "overall", "max_runs", "warnings"]''','''    assert list(data) == ["window", "keys", "core", "core_why", "overall", "max_runs", "warnings"]
        assert data["core_why"] is None, data["core_why"]
        assert [c["key"] for c in data["core"]] == list(tuning.CORE_TUNE_KEYS)''')
    s=s.replace('''# ---------------------------------------------------------------- the commit (R14)
    ''','''# ---------------------------------------------------------------- the core keys (631)

    MEASURED = {"figure": "gate seconds", "value": {"median": 40}, "n": 9, "of": "changes"}
    FEW = {"figure": "round checks", "value": 1, "n": 3, "of": "changes", "few": True}
    UNMEASURED = {"figure": "landings", "value": None, "n": 0, "unmeasured": "no landing"}


    def _core_out(keys: list[dict]) -> dict:
        return {"window": {}, "keys": keys, "overall": []}


    def test_tune_copies_the_core_keys_figures_from_sdlc_tune(
        tmp_path: Path, capsys, monkeypatch
    ) -> None:
        """631: `core` holds the four core keys, in order, each with the figures `sdlc.py tune` gave
        it as they are, and `measured` while one of them is neither unmeasured nor few; `sdlc.py tune`
        is run once, pinned, from the main checkout; `.sdlc/config.toml` is neither read nor
        written."""
        root = _repo(tmp_path)
        config = root / ".sdlc" / "config.toml"
        before = config.read_bytes() if config.is_file() else None
        given = {
            "commands.check": [MEASURED, FEW],
            "commands.round_check": [FEW, UNMEASURED],
            "commands.land_rest": [],
            "review.sensitive": [UNMEASURED, MEASURED],
        }
        keys = [{"key": "git.base", "figures": [MEASURED]}]
        keys += [{"key": k, "value": "x", "figures": f} for k, f in given.items()]
        calls = []

        def fake(args, cwd, *, pinned=False, **kw):
            calls.append((args, Path(cwd).resolve(), pinned))
            return 0, _core_out(keys), "{}"

        monkeypatch.setattr(factory, "_sdlc", fake)
        real_read = Path.read_text

        def read_text(self, *a, **kw):
            assert self.name != "config.toml", "the factory read .sdlc/config.toml itself"
            return real_read(self, *a, **kw)

        monkeypatch.setattr(Path, "read_text", read_text)
        out = _tune(root, capsys)
        monkeypatch.setattr(Path, "read_text", real_read)
        assert calls == [(["tune"], root.resolve(), True)]
        assert out["core_why"] is None
        assert out["core"] == [
            {"key": k, "figures": f, "measured": k in ("commands.check", "review.sensitive")}
            for k, f in given.items()
        ]
        assert tuning.CORE_TUNE_KEYS == tuple(given)
        assert (config.read_bytes() if config.is_file() else None) == before


    @pytest.mark.parametrize(
        "said, why",
        [
            ((1, None, "no sdlc 9.9 beside this factory"), "no sdlc 9.9 beside this factory"),
            ((0, None, "not json"), "sdlc.py tune printed no JSON"),
            ((0, {"keys": "rows"}, "{}"), "sdlc.py tune's output has no keys"),
            ((0, _core_out([{"key": "commands.check", "figures": []}]), "{}"),
             "sdlc.py tune names no commands.round_check"),
            ((1, {"refusals": ["config.toml won't parse"]}, "{}"), "sdlc.py tune exited 1"),
        ],
    )  # fmt: skip
    def test_tune_s_core_part_is_null_with_why_when_sdlc_tune_can_t_be_read(
        tmp_path: Path, capsys, monkeypatch, said, why
    ) -> None:
        """631: with no `sdlc.py`, a failed run or output that won't parse, `core` is null and
        `core_why` says which; the factory's own keys print as they would."""
        root = _repo(tmp_path)
        _factory(root, "001-reopen-drafts", _run_files())
        plain = _tune(root, capsys)
        monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: said)
        out = _tune(root, capsys)
        assert out["core"] is None
        assert why in out["core_why"], out["core_why"]
        assert out["keys"] == plain["keys"] and out["overall"] == plain["overall"]


    # ---------------------------------------------------------------- the commit (R14)
    ''')
    s=s.replace('''    side = (SKILL.parent / "pr.md").read_text(encoding="utf-8")
        assert {m.group(1).strip() for m in TUNE_CALL.finditer(side)} <= {''','''    side = (SKILL.parent / "pr.md").read_text(encoding="utf-8")
        assert {m.group(1).strip() for m in TUNE_CALL.finditer(side)} <= {
            "--commit --approved <approves>", "--commit --check",
        }  # fmt: skip


    CORE_LINE = (
        "`<keys> have figures in sdlc.py tune: run /sdlc:setup tune to see them and propose values.`"
    )


    def test_tune_skill_points_to_setup_tune_for_the_core_keys() -> None:
        """631: Step 0 names `core`; the report, and the stop with no edit, end naming
        `/sdlc:setup tune` and the core keys `measured`, and nothing with none or a null `core`."""
        text = " ".join(frontmatter.load(SKILL).content.split())
        step0 = text.split("## Step 0")[1].split("## Step 1")[0]
        assert "`core`" in step0 and "`core_why`" in step0
        rule = (
            "naming each key in `core` that is `measured`; with none, or `core` null, leave it out"
        )
        for step, stop in (("## Step 1", "## Step 2"), ("## Step 4", "## Out of scope")):
            part = text.split(step)[1].split(stop)[0]
            assert CORE_LINE in part and rule in part, step
        assert text.count(CORE_LINE) == 1 or "same end line" in text


    def _skill_side_forms() -> None:
        side = (SKILL.parent / "pr.md").read_text(encoding="utf-8")
        assert {m.group(1).strip() for m in TUNE_CALL.finditer(side)} <= {''')
    open(p,'w').write(s)
    EOF
    tail -5 tests/test_factory_tune.py
Exit: 0
Output:
    def _skill_side_forms() -> None:
        side = (SKILL.parent / "pr.md").read_text(encoding="utf-8")
        assert {m.group(1).strip() for m in TUNE_CALL.finditer(side)} <= {
            "--commit --approved <approves>", "--commit --check",
        }  # fmt: skip

### Call 15

Command:
    python3 - <<'EOF'
    p='tests/test_factory_tune.py'
    s=open(p).read()
    i=s.index('\n\ndef _skill_side_forms')
    s=s[:i]+'\n'
    s=s.replace('''    for step, stop in (("## Step 1", "## Step 2"), ("## Step 4", "## Out of scope")):
            part = text.split(step)[1].split(stop)[0]
            assert CORE_LINE in part and rule in part, step
        assert text.count(CORE_LINE) == 1 or "same end line" in text
    ''','''    step4 = text.split("## Step 4")[1].split("## Out of scope")[0]
        assert CORE_LINE in step4 and rule in step4
        step1 = text.split("## Step 1")[1].split("## Step 2")[0]
        assert "**With no edit to propose, print any seed and bug lines and Step 4's core line" in step1
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_tune.py -x -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            assert code == 0, err
            assert state() == before
            data = json.loads(out)
    >       assert list(data) == ["window", "keys", "core", "core_why", "overall", "max_runs", "warnings"]
    E       AssertionError: assert ['window', 'k...', 'warnings'] == ['window', 'k...ax_runs', ...]
    E
    E         At index 2 diff: 'overall' != 'core'
    E         Right contains 2 more items, first extra item: 'max_runs'
    E         Use -v to get more diff

    tests/test_factory_tune.py:119: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_tune.py::test_tune_prints_a_key_a_line_and_writes_nothing
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed in 2.03s

### Call 16

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/tuning.py'
    s=open(p).read()
    s=s.replace('''It proposes, ranks and scores nothing: judgement is the skill's. Read-only: git reads and files
    alone, no agent, no host command, no network.''','''**The core keys (631).** `core` holds, for each of `CORE_TUNE_KEYS` (the `.sdlc/config.toml`
    keys that most decide how a factory run goes, which `/sdlc:setup tune` edits), the figures `sdlc.py
    tune` gives it, copied as they are, and `measured` while one of them is neither unmeasured nor
    `few`: read by running this version's `sdlc.py tune` once (`factory._sdlc()`), never by importing
    `sdlc.py` or reading `.sdlc/config.toml`. When it can't be run or read, `core` is null and
    `core_why` says why; the factory's own keys print as they would.

    It proposes, ranks and scores nothing: judgement is the skill's. Read-only: git reads and files
    alone, and the one run of `sdlc.py tune`, itself read-only; no agent, no host command, no
    network.''')
    s=s.replace('''NO_BASE = "no base branch: set [git] base in .sdlc/config.toml"
    ''','''NO_BASE = "no base branch: set [git] base in .sdlc/config.toml"
    # The core keys whose `sdlc.py tune` figures the factory's tune reports beside its own.
    CORE_TUNE_KEYS = ("commands.check", "commands.round_check", "commands.land_rest", "review.sensitive")
    ''')
    s=s.replace('''        keys.append(entry | ({"note": notes[key]} if key in notes else {}))
        return {''','''        keys.append(entry | ({"note": notes[key]} if key in notes else {}))
        core, core_why = _core(main)
        return {''')
    s=s.replace('''        "keys": keys,
            "overall": overall,
            "max_runs"''','''        "keys": keys,
            "core": core,
            "core_why": core_why,
            "overall": overall,
            "max_runs"''')
    s=s.replace('''def _settings(cfg''','''def _core(main: Path) -> tuple[list[dict] | None, str | None]:
        """`CORE_TUNE_KEYS`' figures from one run of `sdlc.py tune` in `main`, or None and why."""
        code, data, said = factory._sdlc(["tune"], main, pinned=True)
        if data is None:
            first = said.strip().splitlines()[0] if said.strip() else "nothing"
            return None, f"sdlc.py tune printed no JSON: {first}" if code == 0 else first
        if code != 0:
            return None, f"sdlc.py tune exited {code}"
        rows = data.get("keys")
        if not isinstance(rows, list):
            return None, "sdlc.py tune's output has no keys"
        by = {r.get("key"): r for r in rows if isinstance(r, dict)}
        core = []
        for key in CORE_TUNE_KEYS:
            figures = by.get(key, {}).get("figures")
            if not isinstance(figures, list):
                return None, f"sdlc.py tune names no {key} with its figures"
            measured = any(
                isinstance(f, dict) and f.get("value") is not None and not f.get("few")
                and "unmeasured" not in f
                for f in figures
            )  # fmt: skip
            core.append({"key": key, "figures": figures, "measured": measured})
        return core, None


    def _settings(cfg''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_tune.py -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
        def test_tune_skill_points_to_setup_tune_for_the_core_keys() -> None:
            """631: Step 0 names `core`; the report, and the stop with no edit, end naming
            `/sdlc:setup tune` and the core keys `measured`, and nothing with none or a null `core`."""
            text = " ".join(frontmatter.load(SKILL).content.split())
            step0 = text.split("## Step 0")[1].split("## Step 1")[0]
    >       assert "`core`" in step0 and "`core_why`" in step0
    E       assert ('`core`' in ' — Read (mechanical, no confirmation needed) ```bash uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.... **`note`**: a fact the value alone doesn\'t show. `max_runs` is worked out from `rounds` a

    tests/test_factory_tune.py:667: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_tune.py::test_tune_prints_a_key_a_line_and_writes_nothing
    FAILED tests/test_factory_tune.py::test_tune_copies_the_core_keys_figures_from_sdlc_tune
    FAILED tests/test_factory_tune.py::test_tune_skill_points_to_setup_tune_for_the_core_keys
    3 failed, 22 passed in 8.03s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py -p no:randomly -k "writes_nothing or copies" 2>&1 | grep -E "Error|assert|^E" | head -20
Exit: 0
Stages: 1 0 0
Output:
            assert code == 0, err
            assert state() == before
            assert list(data) == ["window", "keys", "core", "core_why", "overall", "max_runs", "warnings"]
            assert data["core_why"] is None, data["core_why"]
            assert [c["key"] for c in data["core"]] == list(tuning.CORE_TUNE_KEYS)
            assert lines[0].startswith('{"window": ')
    >       assert [k["key"] for k in keys] == [k["key"] for k in data["keys"]]
    E       AssertionError: assert ['reviewers',...builder', ...] == ['reviewers',...builder', ...]
    E
    E         Left contains 4 more items, first extra item: 'commands.check'
    E         Use -v to get more diff
    tests/test_factory_tune.py:125: AssertionError
                assert self.name != "config.toml", "the factory read .sdlc/config.toml itself"
    >       assert self.name != "config.toml", "the factory read .sdlc/config.toml itself"
    E       AssertionError: the factory read .sdlc/config.toml itself
    E       assert 'config.toml' != 'config.toml'
    E        +  where 'config.toml' = PosixPath('<tmp>/pytest-of-<user>/pytest-2103/test_tune_copies_the_core_keys0/repo/.sdlc/config.toml').name
    tests/test_factory_tune.py:550: AssertionError

### Call 18

Command:
    python3 - <<'EOF'
    p='tests/test_factory_tune.py'
    s=open(p).read()
    s=s.replace('''    assert [k["key"] for k in keys] == [k["key"] for k in data["keys"]]
    ''','''    assert [k["key"] for k in keys] == [k["key"] for k in data["keys"] + data["core"]]
    ''',1)
    s=s.replace('''    monkeypatch.setattr(factory, "_sdlc", fake)
        real_read = Path.read_text

        def read_text(self, *a, **kw):
            assert self.name != "config.toml", "the factory read .sdlc/config.toml itself"
            return real_read(self, *a, **kw)

        monkeypatch.setattr(Path, "read_text", read_text)
        out = _tune(root, capsys)
        monkeypatch.setattr(Path, "read_text", real_read)
        assert calls == [(["tune"], root.resolve(), True)]''','''    monkeypatch.setattr(factory, "_sdlc", fake)
        out = _tune(root, capsys)
        assert calls == [(["tune"], root.resolve(), True)]
        real_read = Path.read_text

        def read_text(self, *a, **kw):
            assert self.name != "config.toml", "the core part read .sdlc/config.toml itself"
            return real_read(self, *a, **kw)

        monkeypatch.setattr(Path, "read_text", read_text)
        assert tuning._core(root) == (out["core"], None)
        monkeypatch.setattr(Path, "read_text", real_read)''')
    s=s.replace('''is run once, pinned, from the main checkout; `.sdlc/config.toml` is neither read nor
        written."""''','''is run once, pinned, from the main checkout; the core part neither reads nor writes
        `.sdlc/config.toml`."""''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_tune.py -p no:randomly 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_tune.py::test_tune_copies_the_core_keys_figures_from_sdlc_tune
    FAILED tests/test_factory_tune.py::test_tune_skill_points_to_setup_tune_for_the_core_keys
    2 failed, 23 passed in 7.53s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py -p no:randomly -k "copies" 2>&1 | grep -E "^E|^>" | head -20
Exit: 0
Stages: 1 0 0
Output:
    >       assert calls == [(["tune"], root.resolve(), True)]
    E       AssertionError: assert [(['config'],...repo'), True)] == [(['tune'], P...repo'), True)]
    E
    E         At index 0 diff: (['config'], PosixPath('<tmp>/pytest-of-<user>/pytest-2105/test_tune_copies_the_core_keys0/repo'), False) != (['tune'], PosixPath('/private/var/folders/77/7hp7
    E         Left contains one more item: (['tune'], PosixPath('<tmp>/pytest-of-<user>/pytest-2105/test_tune_copies_the_core_keys0/repo'), True)
    E         Use -v to get more diff

### Call 20

Command:
    python3 - <<'EOF'
    p='tests/test_factory_tune.py'
    s=open(p).read()
    s=s.replace('''    def fake(args, cwd, *, pinned=False, **kw):
            calls.append((args, Path(cwd).resolve(), pinned))
            return 0, _core_out(keys), "{}"
    ''','''    def fake(args, cwd, *, pinned=False, **kw):
            if args[0] != "tune":
                return REAL_SDLC(args, cwd, pinned=pinned, **kw)
            calls.append((args, Path(cwd).resolve(), pinned))
            return 0, _core_out(keys), "{}"
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_tune.py -p no:randomly 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    tests/test_factory_tune.py:670: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_tune.py::test_tune_skill_points_to_setup_tune_for_the_core_keys
    1 failed, 24 passed in 7.64s

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_factory_tune.py'
    s=open(p).read()
    s=s.replace('''    """Every test but those of the core part reads no `sdlc.py tune`: each run of it is a process."""
        monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (1, None, "not run here"))''','''    """Every test but those of the core part runs no `sdlc.py tune`: each run of it is a process."""

        def no_tune(args, cwd, **kw):
            return (1, None, "not run here") if args[:1] == ["tune"] else REAL_SDLC(args, cwd, **kw)

        monkeypatch.setattr(factory, "_sdlc", no_tune)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_tune.py -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_factory_tune.py::test_tune_skill_points_to_setup_tune_for_the_core_keys
    6 failed, 19 passed in 11.85s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py -p no:randomly 2>&1 | grep -E "^E|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ([{'key': 'rev...se, ...}, ...] == [{'key': 'rev...se, ...}, ...]
    E
    E         At index 53 diff: {'key': 'autopilot.guards', 'value': [], 'default': None, 'set': False, 'guards_review': True, 'figures': []} != {'key': 'autopilot.guards', 'value': ['CLAUDE.md', '<path-to-clone>/.claude
    E         Use -v to get more diff)
    E       AssertionError: assert ([{'key': 'rev...se, ...}, ...] == [{'key': 'rev...se, ...}, ...]
    E
    E         At index 53 diff: {'key': 'autopilot.guards', 'value': [], 'default': None, 'set': False, 'guards_review': True, 'figures': []} != {'key': 'autopilot.guards', 'value': ['CLAUDE.md', '<path-to-clone>/.claude
    E         Use -v to get more diff)
    E       AssertionError: assert ([{'key': 'rev...se, ...}, ...] == [{'key': 'rev...se, ...}, ...]
    E
    E         At index 53 diff: {'key': 'autopilot.guards', 'value': [], 'default': None, 'set': False, 'guards_review': True, 'figures': []} != {'key': 'autopilot.guards', 'value': ['CLAUDE.md', '<path-to-clone>/.claude
    E         Use -v to get more diff)
    E       AssertionError: assert ([{'key': 'rev...se, ...}, ...] == [{'key': 'rev...se, ...}, ...]
    E
    E         At index 53 diff: {'key': 'autopilot.guards', 'value': [], 'default': None, 'set': False, 'guards_review': True, 'figures': []} != {'key': 'autopilot.guards', 'value': ['CLAUDE.md', '<path-to-clone>/.claude
    E         Use -v to get more diff)
    E       AssertionError: assert ([{'key': 'rev...se, ...}, ...] == [{'key': 'rev...se, ...}, ...]
    E
    E         At index 53 diff: {'key': 'autopilot.guards', 'value': [], 'default': None, 'set': False, 'guards_review': True, 'figures': []} != {'key': 'autopilot.guards', 'value': ['CLAUDE.md', '<path-to-clone>/.claude
    E         Use -v to get more diff)

### Call 23

Command:
    python3 - <<'EOF'
    p='tests/test_factory_tune.py'
    s=open(p).read()
    s=s.replace('''    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: said)
    ''','''    monkeypatch.setattr(
            factory, "_sdlc",
            lambda args, cwd, **kw: said if args[:1] == ["tune"] else REAL_SDLC(args, cwd, **kw),
        )  # fmt: skip
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_tune.py -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_factory_tune.py::test_tune_skill_points_to_setup_tune_for_the_core_keys
    1 failed, 24 passed in 12.62s

### Call 24

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/tune/SKILL.md'
    s=open(p).read()
    s=s.replace('''- **`note`**: a fact the value alone doesn't show. `max_runs` is worked out from `rounds` and
      `reviewers`, never set.
    ''','''- **`note`**: a fact the value alone doesn't show. `max_runs` is worked out from `rounds` and
      `reviewers`, never set.
    - **`core`**: the `.sdlc/config.toml` keys that most decide how a run goes (the gate each round
      and landing waits on, `review.sensitive`), each with the figures `sdlc.py tune` holds for it
      and whether one is `measured`; `/sdlc:setup tune` edits them, never this skill. Null, with
      `core_why` saying why, when `sdlc.py tune` couldn't be read.
    ''')
    s=s.replace('''**With no edit to propose, print any seed and bug lines, say so and stop**: it asks nothing and
    writes nothing.''','''**With no edit to propose, print any seed and bug lines and Step 4's core line, say so and
    stop**: it asks nothing and writes nothing.''')
    s=s.replace('''Give the commit's subject and short `sha`. Then print each `/sdlc:idea` and `/sdlc:bug` line from
    Step 1. Every factory run reads the committed file from now on.
    ''','''Give the commit's subject and short `sha`. Then print each `/sdlc:idea` and `/sdlc:bug` line from
    Step 1. Every factory run reads the committed file from now on. End with `<keys> have figures in
    sdlc.py tune: run /sdlc:setup tune to see them and propose values.`, naming each key in `core`
    that is `measured`; with none, or `core` null, leave it out.
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_tune.py -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .........................                                                [100%]
    25 passed in 12.89s

### Call 25

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p).read()
    anchor='''def test_intent_proposes_what_a_change_serves_and_its_gate_names_it() -> None:'''
    new='''def test_the_retro_points_to_the_factory_s_tune_for_its_keys() -> None:
        """631: where the factory is in play, a figure the counts hold that argues against a
        `.sdlc/factory.toml` value is a tune finding for `/sdlc-factory:tune`; the end line names the
        tune each finding's key belongs to, and the retrospective runs neither."""
        steps = {k: " ".join(v.split()) for k, v in _steps("retro").items()}
        for phrase in ("only where `prose.factory_skills` is present",
                       "`machine.slots`", "`land.moves`", "`land.batch`", "`rounds`",
                       "tune: `/sdlc-factory:tune`"):  # fmt: skip
            assert phrase in steps["2"], phrase
        assert "`/sdlc-factory:tune` for a `.sdlc/factory.toml` key" in steps["3"]
        assert (
            "end with: `<n> setting(s) the figures argue against: run <tunes> to see their figures "
            "and propose values.`, `<tunes>` naming `/sdlc:setup tune` for a `.sdlc/config.toml` key, "
            "`/sdlc-factory:tune` for a `.sdlc/factory.toml` key, or both" in steps["7"]
        )
        text = " ".join(BY_ID["sdlc:retro"].read_text(encoding="utf-8").split())
        assert "Run neither tune" in text


    '''
    s=s.replace(anchor,new+anchor,1)
    s=s.replace('''    assert "**Tune**" in steps["3"] and "`/sdlc:setup tune`" in steps["3"]
        assert (
            "When the process pass found a setting the figures argue against, end with: `<n> "
            "setting(s) the figures argue against: run /sdlc:setup tune to see their figures and "
            "propose values.`" in steps["7"]
        )''','''    assert "**Tune**" in steps["3"] and "`/sdlc:setup tune`" in steps["3"]
        step7 = " ".join(steps["7"].split())
        assert (
            "When the process pass found a setting the figures argue against, end with: `<n> "
            "setting(s) the figures argue against: run <tunes> to see their figures and propose "
            "values.`" in step7
        )''')
    open(p,'w').write(s)
    EOF
    grep -n "^def _steps" -A10 tests/test_skills.py; uv run --group dev pytest -q tests/test_skills.py -k "retro_points" -p no:randomly 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    3215:def _steps(skill: str, file: str = "SKILL.md") -> dict[str, str]:
    3216-    """A skill's `## Step N` sections, by number, whitespace collapsed: its `SKILL.md`'s, or a
    3217-    branch file's beside it."""
    3218-    text = (ROOT / "skills" / skill / file).read_text(encoding="utf-8")
    3219-    parts = text.split("\n## Step ")[1:]
    3220-    return {p.split(None, 1)[0]: " ".join(p.split()) for p in parts}
    3221-
    3222-
    3223-def test_triage_checks_the_repo_and_never_runs_an_issue_s_commands() -> None:
    3224-    steps = _steps("triage")
    3225-    assert "sdlc.py bugs --introduced" in steps["1"]
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting
    FAILED tests/test_skills.py::test_the_retro_points_to_the_factory_s_tune_for_its_keys
    2 failed, 681 deselected in 0.41s

### Call 26

Command:
    python3 - <<'EOF'
    p='skills/retro/SKILL.md'
    s=open(p).read()
    old='''   disposition is tune: `/sdlc:setup tune`, never a seed and never a proposed value, since tune's
       own question decides. `[review]`'s depth stays with `rate`, above, as a seed. Read no tune
       output for it, and a small `n` argues against nothing.
    '''
    new='''   disposition is tune: `/sdlc:setup tune`, never a seed and never a proposed value, since tune's
       own question decides. `[review]`'s depth stays with `rate`, above, as a seed. Read no tune
       output for it, and a small `n` argues against nothing. The same holds for a value in
       `.sdlc/factory.toml`, only where `prose.factory_skills` is present (`pipeline`'s slot waits
       against `machine.slots`, its base moves against `land.moves`, its ejections against
       `land.batch`, its share of runs at full depth against `rounds` and `[light]`), its disposition
       tune: `/sdlc-factory:tune`. Run neither tune: each edits its own file behind its own question.
    '''
    assert old in s
    s=s.replace(old,new)
    old='''- **Tune**: a setting the figures argue against (Step 2's process pass), shown with the key, its
      value and the figure, and named in Step 7's end line for `/sdlc:setup tune` to propose a value
      behind its own question. It writes nothing here.'''
    new='''- **Tune**: a setting the figures argue against (Step 2's process pass), shown with the key, its
      value and the figure, and named in Step 7's end line for its tune to propose a value behind its
      own question: `/sdlc:setup tune` for a `.sdlc/config.toml` key, `/sdlc-factory:tune` for a
      `.sdlc/factory.toml` key. It writes nothing here.'''
    assert old in s
    s=s.replace(old,new)
    old='''the process pass found a setting the figures argue against, end with: `<n> setting(s) the figures
    argue against: run /sdlc:setup tune to see their figures and propose values.`; with none, leave it
    out. Then stop.'''
    new='''the process pass found a setting the figures argue against, end with: `<n> setting(s) the figures
    argue against: run <tunes> to see their figures and propose values.`, `<tunes>` naming
    `/sdlc:setup tune` for a `.sdlc/config.toml` key, `/sdlc-factory:tune` for a `.sdlc/factory.toml`
    key, or both, joined by `and`, by the files the findings' keys live in; with none, leave it out.
    Then stop.'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k "retro" -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..........................................                               [100%]
    42 passed, 641 deselected in 0.26s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py -k "core" -p no:randomly 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [{'key': 'com...sured': True}] == [{'key': 'com...sured': True}]
    E
    E         At index 1 diff: {'key': 'commands.round_check', 'figures': [{'figure': 'round checks', 'value': 1, 'n': 3, 'of': 'changes', 'few': True}, {'figure': 'landings', 'value': None, 'n': 0, 'unmeasured': 'no landing'}], 'measured': Tru
    E         Use -v to get more diff
            """631: with no `sdlc.py`, a failed run or output that won't parse, `core` is null and
    E       AssertionError: sdlc.py tune's output has no keys
    E       assert 'sdlc.py tune exited 1' in "sdlc.py tune's output has no keys"
    2 failed, 5 passed, 18 deselected in 3.75s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py::test_tune_skill_points_to_setup_tune_for_the_core_keys tests/test_skills.py::test_the_retro_points_to_the_factory_s_tune_for_its_keys -p no:randomly 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('`<keys> have figures in sdlc.py tune: run /sdlc:setup tune to see them and propose values.`' in " — Report Give the commit's subject and short `sha`. Then print each `/sdlc:idea` and `/sdlc:bug` line from Step 1. E...in sdl
    E       assert 'end with: `<n> setting(s) the figures argue against: run <tunes> to see their figures and propose values.`, `<tunes>` naming `/sdlc:setup tune` for a `.sdlc/config.toml` key, `/sdlc-factory:tune` for a `.sdlc/factory.toml` k
    2 failed in 0.15s

### Call 29

Command:
    git grep -n "tune" -- plugins/factory/README.md docs/ README.md | grep -v "^docs/FEATURES" | head -30; git grep -n "max_runs.*warnings\|\"keys\", \"overall\"\|window.*keys.*overall" -- docs plugins README.md
Exit: 0
Output:
    README.md:94:Once some changes have closed, `/sdlc:setup tune` reads how they ran (gate times, waits, stops) and
    README.md:97:[Fitting the settings to your history](docs/REFERENCE.md#fitting-the-settings-to-your-history-sdlcsetup-tune).
    docs/CONTRIBUTING.md:495:| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when its branch applies: when the script says so (ship's, from `prefligh
    docs/CONTRIBUTING.md:521:| `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |
    docs/PROCESS.md:22:  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, pr-check --setup, record, setup-commit, reset, vet, tune, next-entry, inbox-commit, register<br/>writes: .sdlc/config.toml, the pr
    docs/PROCESS.md:109:  ftune["/sdlc-factory:tune<br/>calls: config, tune<br/>each factory.toml setting beside what its runs show"] --> wftune["WAIT: /sdlc-factory:tune"]
    docs/PROCESS.md:110:  wftune --> tuned["writes: .sdlc/factory.toml, one commit through setup-commit"]
    docs/REFERENCE.md:1132:### Fitting the settings to your history: `/sdlc:setup tune`
    docs/REFERENCE.md:1135:depth) help only where your changes spend their time. **`sdlc.py tune`** (read-only, JSON) sets each
    docs/REFERENCE.md:1156:in a retrospective: `tune` shows the indicator rows its last report holds, each
    docs/REFERENCE.md:1160:With a config that won't parse, `tune` says why and exits 1.
    docs/REFERENCE.md:1162:**`/sdlc:setup tune`** reads that and proposes three kinds of change, each citing its figure and
    plugins/factory/README.md:436:A third, **`/sdlc-factory:tune`**, runs no agent: it puts each `.sdlc/factory.toml` setting beside
    plugins/factory/README.md:1588:split by role and by model, so you can see where the spend goes before you ship and tune
    plugins/factory/README.md:1753:`/sdlc-factory:tune`, from the main checkout, puts each of these settings beside what the factory's
    plugins/factory/README.md:1754:own run records show, and proposes edits behind one question. `factory.py tune` prints the
    plugins/factory/README.md:1762:in `LIGHTENS_REVIEW`, judged by its effect) starts `lightens review:`. After the yes, `tune
    plugins/factory/README.md:1766:or `/sdlc:bug` line for you to type. `/sdlc:setup tune` tunes `.sdlc/config.toml` the same way.
    plugins/factory/README.md:2021:The settings beside what the runs show (`tune`: the window, each key's figures, `few` and the keys
    plugins/factory/scripts/factory.py:14183:    out.update(**cfg, max_runs=max_runs(cfg), base=_base(main), warnings=warnings)

### Call 30

Command:
    sed -n 1750,1768p plugins/factory/README.md; sed -n 2018,2026p plugins/factory/README.md; sed -n 434,440p plugins/factory/README.md; grep -n "retro\|tune" docs/REFERENCE.md | sed -n 1,5p; sed -n 1160,1180p docs/REFERENCE.md; grep -n "What sdlc reads and writes of the factory" -A30 plugins/factory/README.md | grep -n "sdlc.py\|runs" | head
Exit: 0
Stages: 0 0 0
Output:
    plugin, as a `/sdlc:bug` line for you to type. One that would make a review check less is marked
    `lightens review:`, with what is no longer checked. Its one question names each path and each seed.
    After a yes the seeds are committed first (`File <ids>`, by `inbox-commit`), then the config
    (`Refresh the sdlc setup for <plugin version>`, by `setup-commit`): two commits, neither pushed.
    With nothing worth changing it says so, asks nothing and writes nothing. A retrospective whose
    figures argue against a setting's value names the key, its value and the figure, and ends its
    report by pointing here; it never proposes the value itself.

    ## `.sdlc/work/` and worktrees

    **The change folder** is `.sdlc/work/`, beside the rest of what the plugin keeps, so adopting it
    adds no top-level folder. Its path is fixed. A repo set up before 1.4.0 has the old `work/` at
    its root, which 1.5.0 no longer reads: move it once by hand, from the main checkout on the base
    branch with no change open and, if you release, after `/sdlc:release`, as
    `git mv work .sdlc/work` in a commit of its own (`Move work to .sdlc/work`). History isn't
    rewritten, so release, retro and `bugs --introduced` read only `.sdlc/work/` from then on;
    3:2091-`factory.py` never imports `sdlc.py`, and `sdlc` never runs `factory.py`. Each reads the other's
    7:2095-landing, needs the `sdlc` of its own version beside it and runs no command without it; and no
    12:2100-- **The files a run leaves in a change's folder**, among them `runs/ready-waits.jsonl`'s
    14:2102-  (`run_records.handbacks()`, 518), `runs/builder.sessions`, whose presence makes a Tier 2's

### Call 31

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''or `/sdlc:bug` line for you to type. `/sdlc:setup tune` tunes `.sdlc/config.toml` the same way.
    '''
    new='''or `/sdlc:bug` line for you to type. `/sdlc:setup tune` tunes `.sdlc/config.toml` the same way.
    The core keys that most decide how a run goes (`[commands] check`, `round_check` and
    `land_rest`, and `[review] sensitive`) are its, not this skill's: `tune` runs `sdlc.py tune` once
    to report their figures beside the factory's own, as `core` (null, with `core_why`, when that
    run fails), and the skill's report ends naming `/sdlc:setup tune` and each of them with a measured
    figure. A retrospective whose counts argue against a `.sdlc/factory.toml` value points here.
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''figures argue against a setting's value names the key, its value and the figure, and ends its
    report by pointing here; it never proposes the value itself.'''
    new='''figures argue against a setting's value names the key, its value and the figure, and ends its
    report by pointing here, or, for a `.sdlc/factory.toml` value, to `/sdlc-factory:tune`; it never
    proposes the value itself. `/sdlc-factory:tune` points here in turn for the core keys whose
    figures shape a factory run.'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    git grep -n "factory.py tune\|\"overall\"" -- docs/FEATURES.md docs/PROCESS.md | head; sed -n 2088,2100p plugins/factory/README.md
Exit: 0
Output:
    docs/FEATURES.md:126:- **`/sdlc-factory:tune`**: puts each `.sdlc/factory.toml` setting beside what the factory's own run records show over the last 30 closed changes (`factory.py tune`, read-only: each reviewer's kept and dropped lines, ro
    train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop`, `--patch` and
    `--aside` while held.
    `Sdlc-Landed: by=auto` is written as a key and value, never a bare word, which the trailers'
    parser drops. Every git call either script makes gets `git_env()`, `host_env()` with the call's
    own values over it, so a hook git fires finds your `python`.

    ### What sdlc reads and writes of the factory's

    `factory.py` never imports `sdlc.py`, and `sdlc` never runs `factory.py`. Each reads the other's
    files with copies of its parsing (`risk_paths()` and the regexes included), pinned by tests, but
    for a run's records: those are read in `scripts/run_records.py` alone, which both scripts load,
    the factory through `sdlc_path()`, so every factory command, not only `fresh`, `upgrade` and the
    landing, needs the `sdlc` of its own version beside it and runs no command without it; and no

### Call 32

Command:
    python3 - <<'EOF'
    p='docs/FEATURES.md'
    s=open(p).read()
    old="train sizes and moves), each figure with its `n` and `few` below 5,"
    new="train sizes and moves; and, from one run of `sdlc.py tune`, the figures of the core keys a run turns on, its report pointing to `/sdlc:setup tune` for them), each figure with its `n` and `few` below 5,"
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "retro\b\|/sdlc:retro" docs/FEATURES.md | grep -i tune
Exit: 0
Stages: 0 0
Output:
    81:- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and proposes config edi

### Call 33

Command:
    git grep -n "setup-commit" -- plugins/factory/README.md AGENTS.md docs/CONTRIBUTING.md | head; sed -n 15,25p plugins/factory/scripts/factory.py
Exit: 0
Output:
    AGENTS.md:339:`setup-commit`, behind `/sdlc-factory:tune`'s yes (616); a batch lands as a train (`train.py`),
    plugins/factory/README.md:1763:--commit` commits `.sdlc/factory.toml` alone through `sdlc.py setup-commit`, under setup's
    it reads the change folder itself, the same way: frontmatter by line, edited by line, never
    round-tripped (`sdlc.py`'s `stamp_shipped` rule). For `fresh`, `upgrade` and landing alone it runs
    the `sdlc.py` of its own version, beside it (`sdlc_path()`), so ship, base, resolve, upgrade and
    close keep one implementation. And every run loads `run_records.py`, the one reader of a run's
    records, from beside that `sdlc.py`, through `sdlc_path()`, as it starts (495): core reads the
    records with the same module, so a record is parsed in one place. Without the `sdlc` of its own
    version beside it, no command runs.

        uv run --script factory.py config
        uv run --script factory.py start 008 --for build
        uv run --script factory.py seed 2026-12-04-34

### Call 34

Command:
    uv run --group dev ruff format plugins/factory/scripts/tuning.py tests/test_factory_tune.py tests/test_skills.py && uv run --group dev ruff check plugins/factory/scripts/tuning.py plugins/factory/scripts/factory.py tests/test_factory_tune.py tests/test_skills.py && git diff --stat
Exit: 0
Output:
    SIM300 [*] Yoda condition detected
       --> tests/test_factory_tune.py:567:12
        |
    565 |         for k, f in given.items()
    566 |     ]
    567 |     assert tuning.CORE_TUNE_KEYS == tuple(given)
        |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    568 |     assert (config.read_bytes() if config.is_file() else None) == before
        |
    help: Rewrite as `tuple(given) == tuning.CORE_TUNE_KEYS`
        |
    566 |     ]
        -     assert tuning.CORE_TUNE_KEYS == tuple(given)
    567 +     assert tuple(given) == tuning.CORE_TUNE_KEYS
    568 |     assert (config.read_bytes() if config.is_file() else None) == before
        |

    Found 2 errors.
    [*] 1 fixable with `--fix`.
    [This command modified 2 files you've previously read: tests/test_factory_tune.py, plugins/factory/scripts/tuning.py. Call Read before editing.]

### Call 35

Command:
    uv run --group dev ruff check --fix tests/test_factory_tune.py && uv run --group dev ruff check plugins/factory/scripts/tuning.py plugins/factory/scripts/factory.py tests/test_factory_tune.py tests/test_skills.py && git diff plugins/factory/scripts/tuning.py | head -80
Exit: 0
Stages: 0 0
Output:
    +        return None, f"sdlc.py tune printed no JSON: {first}" if code == 0 else first
    +    if code != 0:
    +        return None, f"sdlc.py tune exited {code}"
    +    rows = data.get("keys")
    +    if not isinstance(rows, list):
    +        return None, "sdlc.py tune's output has no keys"
    +    by = {r.get("key"): r for r in rows if isinstance(r, dict)}
    +    core = []
    +    for key in CORE_TUNE_KEYS:
    +        figures = by.get(key, {}).get("figures")
    +        if not isinstance(figures, list):
    +            return None, f"sdlc.py tune names no {key} with its figures"
    +        measured = any(
    +            isinstance(f, dict) and f.get("value") is not None and not f.get("few")
    +            and "unmeasured" not in f
    +            for f in figures
    +        )  # fmt: skip
    +        core.append({"key": key, "figures": figures, "measured": measured})
    +    return core, None
    [This command modified 1 file you've previously read: tests/test_factory_tune.py. Call Read before editing.]

### Call 36

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_tune.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 92%]
    .....................................................................    [100%]
    933 passed in 18.96s

### Call 37

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 631 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/631-tunes-point-to-each-other/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    631-tunes-point-to-each-other: the remote gate warns: the gate mirror's Actions budget runs out in about 0.2 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $166 would carry it there

### Call 38

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 631
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/631-tunes-point-to-each-other/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    631-tunes-point-to-each-other: the remote gate warns: the gate mirror's Actions budget runs out in about 0.2 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $167 would carry it there

