# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f5b0639e-cc5a-47e9-8ff5-33e27c2cc4f1
Task: rework

### Call 1

Command:
    grep -n "def _tune_row" -A12 scripts/retro.py; grep -n "few" scripts/retro.py | head; grep -n "^FEW = \|^MEASURED = \|FEW\b" tests/test_factory_tune.py
Exit: 0
Output:
    7894-    return {"figure": figure, "value": None, "n": 0, "unmeasured": why}
    7895-
    7896-
    7897-def _tune_window(home: Path, trunk: str | None) -> list[dict]:
    7898-    """The last `ARCH_LOOKBACK` closed changes, across retrospectives (561 R7): listed first, then
    7899-    read from the `Close` before them, so a long history isn't read whole."""
    7900-    listed = sdlc.closed_changes(home, None, trunk, read=False)
    7901-    before = listed[-ARCH_LOOKBACK - 1]["close_sha"] if len(listed) > ARCH_LOOKBACK else None
    76:# changes land is structure, and one window is too few changes to show it.
    2707:            # The count most causes share heads the sentence; a cause counted over fewer says so.
    4411:    both, or when either side rests on fewer than `RATE_MIN_CHANGES`."""
    5705:    start is `_workarounds()`'s. Each count carries its `n`, null over too few. Read-only."""
    5726:                f"fewer than {REPEAT_LEAST} closed changes in the window": n,
    6614:        # A section that no longer parses is said, never quietly one finding fewer.
    216:    """R4: a row over fewer than `TUNE_FEW` changes says `few`; one over that many doesn't."""
    217:    assert tuning.TUNE_FEW == 5
    515:MEASURED = {"figure": "gate seconds", "value": {"median": 40}, "n": 9, "of": "changes"}
    516:FEW = {"figure": "round checks", "value": 1, "n": 3, "of": "changes", "few": True}
    535:        "commands.check": [MEASURED, FEW],
    536:        "commands.round_check": [FEW, UNMEASURED],

### Call 2

Command:
    sed -n 512,575p tests/test_factory_tune.py
Exit: 0
Output:
            assert self.name != "config.toml", "the core part read .sdlc/config.toml itself"
            return real_read(self, *a, **kw)

        monkeypatch.setattr(Path, "read_text", read_text)
        assert tuning._core(root) == (out["core"], None)
        monkeypatch.setattr(Path, "read_text", real_read)
        assert out["core_why"] is None
        assert out["core"] == [
            {"key": k, "figures": f, "measured": k in ("commands.check", "review.sensitive")}
            for k, f in given.items()
        ]
        assert tuple(given) == tuning.CORE_TUNE_KEYS
        assert (config.read_bytes() if config.is_file() else None) == before


    @pytest.mark.parametrize(
        "said, why",
        [
            ((1, None, "no sdlc 9.9 beside this factory"), "no sdlc 9.9 beside this factory"),
            ((0, None, "not json"), "sdlc.py tune printed no JSON"),

### Call 3

Command:
    python3 - <<'EOF'
    p='tests/test_factory_tune.py'
    s=open(p).read()
    s=s.replace('''FEW = {"figure": "round checks", "value": 1, "n": 3, "of": "changes", "few": True}
    ''','''# As `sdlc.py tune` gives them: its rows never carry `few`, only their `n`.
    FEW = {"figure": "round checks", "value": 1, "n": tuning.TUNE_FEW - 1, "of": "changes"}
    AT_FEW = {"figure": "sensitive hits", "value": 2, "n": tuning.TUNE_FEW, "of": "changes"}
    ''')
    s=s.replace('''    it as they are, and `measured` while one of them is neither unmeasured nor few; `sdlc.py tune`''','''    it as they are, and `measured` while one of them is neither unmeasured nor taken over fewer
        than `TUNE_FEW` changes, which `sdlc.py tune` doesn't mark itself; `sdlc.py tune`''')
    s=s.replace('''        "review.sensitive": [UNMEASURED, MEASURED],
        }''','''        "review.sensitive": [UNMEASURED, AT_FEW],
        }''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_tune.py -k copies 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [{'key': 'com...sured': True}] == [{'key': 'com...sured': True}]
    E
    E         At index 1 diff: {'key': 'commands.round_check', 'figures': [{'figure': 'round checks', 'value': 1, 'n': 4, 'of': 'changes'}, {'figure': 'landings', 'value': None, 'n': 0, 'unmeasured': 'no landing'}], 'measured': True} != {'key':
    E         Use -v to get more diff

### Call 4

Command:
    grep -n "measured. while" plugins/factory/scripts/tuning.py; uv run --group dev pytest -q tests/test_factory_tune.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    41:tune` gives it, copied as they are, and `measured` while one of them is neither unmeasured nor
    25 passed in 13.25s

### Call 5

Command:
    sed -n 39,45p plugins/factory/scripts/tuning.py
Exit: 0
Output:
    **The core keys (631).** `core` holds, for each of `CORE_TUNE_KEYS` (the `.sdlc/config.toml`
    keys that most decide how a factory run goes, which `/sdlc:setup tune` edits), the figures `sdlc.py
    tune` gives it, copied as they are, and `measured` while one of them is neither unmeasured nor
    `few`: read by running this version's `sdlc.py tune` once (`factory._sdlc()`), never by importing
    `sdlc.py` or reading `.sdlc/config.toml`. When it can't be run or read, `core` is null and
    `core_why` says why; the factory's own keys print as they would.

### Call 6

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py -k copies 2>&1 | grep -E "At index|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E         At index 3 diff: {'key': 'review.sensitive', 'figures': [{'figure': 'landings', 'value': None, 'n': 0, 'unmeasured': 'no landing'}, {'figure': 'sensitive hits', 'value': 2, 'n': 5, 'of': 'changes'}], 'measured': False} != {'key':
    1 failed, 24 deselected in 0.33s

### Call 7

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/tuning.py tests/test_factory_tune.py && uv run --group dev ruff check plugins/factory/scripts/tuning.py tests/test_factory_tune.py && uv run --group dev pytest -q tests/test_factory_tune.py
Exit: 0
Output:
    2 files already formatted
    All checks passed!
    .........................                                                [100%]
    25 passed in 12.93s

### Call 8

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

