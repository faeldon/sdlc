# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a1e21a44-5291-4c6d-a6b2-e1e3addcaa7a
Task: review

### Call 1

Command:
    ls -R .sdlc/work/372-record-the-machine && git log --oneline -8 && echo "cpus=$SDLC_CPUS" && git status --short
Exit: 0
Output:
    46f743f3 Close 370-gates-share-the-turn
    e0c17982 Let gates admitted by measured fit share or skip the gate turn
    f870aba5 File 2026-12-14-21
    a2c0b9a4 File 2026-12-14-20
    1f01bc76 Retire 2026-12-10-7
    149c7b8d Close 368-undone-wrapped-lines
    78d04383 Read a wrapped `- UNDONE:` line's disposition, as a wrapped `- RECOVER:` is read
    735c44c0 Close 366-admit-by-measured-fit
    cpus=1
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/fixtures/close-output.json
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_retro.py
     M tests/test_sdlc.py
    ?? .sdlc/work/372-record-the-machine/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/372-record-the-machine/.sdlc/work/372-record-the-machine && cat intent.md spec.md decisions.md checks.md
Exit: 0
Output:
      - OPTION: `closing.py` — passes `tests/test_modules.py`'s rule that a function only close calls lives there; tests stub `sdlc.closing.machine_facts`
      - OPTION: `sdlc.py`, as R5 says — matches the spec's name; fails that module test unless something else in `sdlc.py` calls it
      - WHY: the repo's module boundary is enforced by its tests, and R5's other terms (never raises, no subprocess, `portable`) hold either way
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. The landing reruns every one from the checkout root before
    > it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    > and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The machine line is documented

    R15: the `Sdlc-Machine` contract is said in `scripts/metrics.py`'s docstring, in
    `docs/REFERENCE.md`'s *Metrics*, and, with `by_class` and the mix note, in its *Retrospectives*;
    only deleting the prose could fail it.

    ```sh
    doc=$(awk '/^"""/{n++} n<2' scripts/metrics.py) && metrics=$(awk '/^## /{on = ($0 == "## Metrics")} on' docs/REFERENCE.md) && retro=$(awk '/^## /{on = ($0 == "## Retrospectives")} on' docs/REFERENCE.md) && printf '%s' "$doc" | grep -q 'Sdlc
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/372-record-the-machine/.sdlc/work/372-record-the-machine && cat build/round-1.gate.md build/round-1.md build/round-1.directed.md build/round-1.files
Exit: 0
Output:
    $ uv run --group dev pytest -q tests/test_metrics.py -k machine
    $ uv run --group dev pytest -q tests/test_sdlc.py::test_machine_facts_never_raises
    $ uv run --group dev pytest -q tests/test_archive.py -k "machine or times_a_factory_change or close_output"
    $ uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core or pipeline"
    $ uv run --group dev pytest -q tests/test_feature_map.py tests/test_windows.py tests/test_nothing_local.py tests/test_modules.py
    $ uv run --group dev pytest -q -m portable
    $ sh -c "$(awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/372-record-the-machine/checks.md)"
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    DIRECTED: R1
    DIRECTED: R2
    8d62463376bae5e8152dec4a63f1941cfd43881b494305fba522e497db5b6ed1  docs/FEATURES.md
    97a777e73a2fed1d4836e79e4c06a68f3e064b2f392447e16af9564abf831325  docs/REFERENCE.md
    6c6ab837add9d4c3b78701def44a5131f2b3b26a7a1dc90761b4a6e029ac4ef0  scripts/closing.py
    81630652dee8095f36992fdf59a8b30a8c4d04fa3ba8a6e6715895e27c7243a7  scripts/metrics.py
    3aeb5cdfeca4f13bfad1ad11a8434305d467971813d20b5ab0c6f211a78eba9f  scripts/retro.py
    008526c6080059e7b67a7d5fbf9c3199744961478f3ba51e296a0430a48e25c3  tests/fixtures/close-output.json
    3cce8bbdd3ee552dd9d63c4ea722a0971cf7a1ea7b15443fb9ef2b4d1a0a40d7  tests/test_archive.py
    ad808adb5b005e7ebeef709ec1cea5b5da512cbcf711929caee60aa6d88a317c  tests/test_metrics.py
    105046d989f20c681fc636be20a549417b1d717aed7865ea9be6527cbc4f031d  tests/test_retro.py
    3fa2eafe205546da14dc75da106a80f6d8784d181667ef0c876f89fa83a76c7a  tests/test_sdlc.py

### Call 4

Command:
    git diff -- scripts docs tests
Exit: 0
Output:
    index 5cb0cce8..bae0a319 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -191,6 +191,7 @@ graph LR
     - **`Sdlc-Runtime`**: the Claude Code versions, models and plugin version the change ran on. Specified: `scripts/metrics.py`. Depends on: `change`.
     - **`Sdlc-Spec`**: where a Tier 2 spec failed: its requirement count, the spec-writer's model, revisions before the yes, drift after it, and the untestable requirements, escalations and restarts that cite one. Specified: `scripts/metrics.p
     - **`Sdlc-Use`**: what each kind of heavy factory step used of the machine: its runs, wall and CPU seconds, the share it was given, the slots it held and its peak memory. Specified: `scripts/metrics.py`. Depends on: `factory`.
    +- **`Sdlc-Machine`**: the machine close ran on, standing for the change's: its cores, memory and architecture, and a class hashed from them, never its name, user or path; the retrospective splits its durations by class. Specified: `scripts
     - **`Sdlc-Rework`**: rework within the change: stages re-entered, revises, failed checks, a factory run's rounds and decisions. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
     - **`Sdlc-Review`**: what each review round found and how it was dealt with. Specified: `scripts/metrics.py`. Depends on: `finding`.
     - **`Sdlc-Happy`**: which stages the change passed straight through. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index ef699c9d..841c1d3c 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -1801,7 +1801,17 @@ and nearest-rank `p85`, and `round_check` the same over the round attempts that
     `commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
     `seconds` alone, and the hand gate's `build/gate.md` is in neither. `machine` is those changes'
    ...
    </persisted-output>

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/372-record-the-machine && git diff -- scripts/metrics.py scripts/closing.py
Exit: 0
Output:
    +        return None
    +    if len(fields) == 3:
    +        fields["class"] = machine_class(fields["cores"], fields["mem_gb"], arch)
    +    return f"Sdlc-Machine: {_pairs(fields)}"
    +
    +
     def trailers(summary: dict) -> list[str]:
         """The summary as `Sdlc-*` trailer lines: minutes and token counts as whole numbers."""
         clocks = ("elapsed", "agent", "response", "away", "blocked")
    @@ -2157,6 +2219,10 @@ def parse_trailers(body: str | None) -> dict | None:
                 out.setdefault("reviews", {})[name] = fields
             elif key in ("fixes", "retired", "triaged") and name:
                 out.setdefault(key, {})[name] = fields
    +        elif key == "machine":
    +            # The class is a hash, kept as written: `01234567` read as an int is another class.
    +            raw = [w.partition("=")[2] for w in words if w.startswith("class=")]
    +            out[key] = {**fields, **({"class": raw[-1]} if raw else {})}
             else:
                 out[key] = fields
         return out if found else None

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/372-record-the-machine && git diff -- scripts/retro.py
Exit: 0
Output:
    -            f"given (ratio {_num(f['ratio'])}), {_num(f['slots'])} slots held{peak}."
    +            f"given (ratio {_num(f['ratio'])}), {_num(f['slots'])} slots held{peak}"
    +            f"{_per_run(f)}."
             )
    +        for group, g in (f.get("by_class") or {}).items():
    +            lines.append(
    +                f"    - {_group_name(group)}: {g['runs']} runs, {_num(g['cores'])} cores used of "
    +                f"{_num(g['share'])} given{_per_run(g)}."
    +            )
         return lines


    +def _per_run(f: dict) -> str:
    +    """A use figure's CPU seconds per run (372 R11), or nothing for one from before it."""
    +    return f"; {_num(f['cpu_per_run'])} CPU s per run" if f.get("cpu_per_run") is not None else ""
    +
    +
     def _pipeline_quality_text(pipeline: dict | None) -> str:
         """Quality's pipeline part: the red-gate rate per build, the round check's misses (321), the
         share of runs at full depth, and the landings with paths no review read, each with its `n`;

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/372-record-the-machine && git diff -- tests/test_archive.py tests/test_sdlc.py docs/REFERENCE.md
Exit: 0
Output:
    +    assert sdlc.closing.machine_facts()["cores"] is None
    +    monkeypatch.setattr(sdlc.closing.os, "cpu_count", lambda: None)
    +    assert sdlc.closing.machine_facts()["cores"] is None
    +
    +    monkeypatch.setattr(sdlc.closing.os, "sysconf", boom, raising=False)
    +    monkeypatch.setattr(sdlc.closing.sys, "platform", "linux")
    +    assert sdlc.closing.machine_facts()["mem_gb"] is None
    +    monkeypatch.setattr(sdlc.closing.os, "sysconf", lambda _name: None, raising=False)
    +    assert sdlc.closing.machine_facts()["mem_gb"] is None
    +    if os.name != "nt":
    +        # Windows' means, where there is no `windll`: None, never an exception.
    +        monkeypatch.setattr(sdlc.closing.sys, "platform", "win32")
    +        assert sdlc.closing.machine_facts()["mem_gb"] is None
    +
    +    monkeypatch.setattr(sdlc.closing.platform, "machine", boom)
    +    assert sdlc.closing.machine_facts()["arch"] is None
    +    monkeypatch.setattr(sdlc.closing.platform, "machine", lambda: "")
    +    assert sdlc.closing.machine_facts()["arch"] is None
    +    monkeypatch.setattr(sdlc.closing.platform, "machine", lambda: "AMD64")
    +    assert sdlc.closing.machine_facts()["arch"] == "x86_64"

### Call 8

Command:
    cat .sdlc/config.toml; uv run --quiet --script scripts/sdlc.py retro --help; grep -n "def cmd_retro\b" -A40 scripts/retro.py | head -90; echo TMP=$TMPDIR
Exit: 0
Output:
    5889-
    5890-
    5891-# What a retrospective may change on an entry already in the register: its rank and its theme.
    5892-RERANK_KEYS = ("Priority", "Theme")
    5893-
    5894-
    5895-def register_drift(old: str, new: str) -> list[str]:
    5896-    """What a retrospective did to the register beyond re-ranking: each entry the committed text
    5897-    held that is gone, or changed in more than its `RERANK_KEYS` lines (its heading, tag, prose,
    5898-    or any other key line). Entries added are a retrospective's seeds, and fine."""
    5899-    after = {e["id"]: e for e in sdlc.parse_entries(new) if e["id"]}
    5900-
    5901-    def kept(e: dict) -> tuple:
    5902-        rest = {k: v for k, v in e["fields"].items() if k not in RERANK_KEYS}
    5903-        return e["status"], e["title"], e["text"], rest
    5904-
    5905-    problems = []
    5906-    for e in sdlc.parse_entries(old):
    5907-        if not e["id"]:
    TMP=<tmp>/

### Call 9

Command:
    grep -n "^def _shipped\b\|^def _factory_shipped\|^def _repo\b\|^FACTORY_FILES\|^def _close\b\|^def _measure\b\|^def _dropped" -A45 tests/test_archive.py | head -250; grep -n "^def pipeline_counts" -A60 scripts/factory_records.py
Exit: 0
Output:
    1214-    ]
    1215-    step = read_step(show(STEP.as_posix()) or "")
    1216-    return {
    1217-        "gates": gates, "builds": builds, "landed": step_text is not None,
    1218-        "scoped": any(g["kind"] == "round" and g["scope"] == "round" for g in gates),
    1219-        "gate_ejections": ejections.get("gate", 0),
    1220-        "moves": land["moves"] if land else None, "ejections": ejections, "train_gates": train,
    1221-        "accepts": landing_accepts(show(LAND_ACCEPT.as_posix()) or ""),
    1222-        "resolves": sum(
    1223-            1 for r in read_land_times(show(LAND_TIMES.as_posix()) or "") if r["step"] == "resolve"
    1224-        ),
    1225-        "conflicts": len(resolved_files(show(CONFLICTS) or "")),
    1226-        "depth": step["depth"] if step else None,
    1227-        "machine_waits": machine_waits(show(MACHINE_WAITS.as_posix()) or ""),
    1228-        "machine_use": machine_use(show(MACHINE_USE.as_posix()) or ""),
    1229-    }  # fmt: skip
    1230-
    1231-
    1232-def session_roles(show, listing) -> dict[str, str]:
    1233-    """The sessions the factory ran as its agents, by session id, from the change's

### Call 10

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.sh" <<'EOF'
    set -e
    W="$1"; R="$2/repo"; export HOME="$2/home"; mkdir -p "$R" "$HOME"
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com
    export UV_CACHE_DIR="$3"
    S_() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; }
    cd "$R"; git init -q -b main; printf '.claude/worktrees/\n' > .gitignore; git add -A; git commit -qm init
    one() { # slug, kind
      cd "$R"; S_ new "$1" --tier 1 --title "The $1" --worktree >/dev/null
      T=$(ls -d "$R"/.claude/worktrees/*-"$1"); F=$(ls -d "$T"/.sdlc/work/*-"$1"); N=$(basename "$F"); ID=${N%%-*}
      sed -i '' 's/^impact:$/impact: none/' "$F/intent.md"
      if [ "$2" = factory ]; then
        mkdir -p "$F/build" "$F/runs"
        printf 'DECISION: READY\n\nShip it.\n' > "$F/decision.md"
        printf '# Gate\n\nGATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: ./check.sh\nExit: 0\nSeconds: %s\nWaited: 2\n' "$3" > "$F/build/round-1.gate.md"
      fi
      echo "x = 1" > "$T/$1.py"
      S_ ship "$ID" --add "$1.py" >/dev/null || { echo ship failed; S_ ship "$ID" --add "$1.py"; }
      git -C "$T" add -A; git -C "$T" commit -qm "ship $N"
      S_ close "$ID" >/dev/null || S_ close "$ID"
      echo "== $N"; git log -1 --format=%B main | grep -E '^(Close|Sdlc-(Machine|Coverage|Base|Use))'
    }
    one byhand hand
    one builtone factory 100
    one builttwo factory 120
    cd "$R"; echo "== retro"
    S_ retro > "$2/retro.json"
    python3 -I -c 'import json,sys; p=json.load(open(sys.argv[1]))["pipeline"]; print(json.dumps({k:p[k] for k in ("factory","by_hand","classes","unknown","gates")}, indent=1))' "$2/retro.json"
    S_ retro --report | sed -n '/^Pipeline:/,/^## /p' | head -30
    git status --short
    EOF
    C=$(uv cache dir) && sh "$S/e2e.sh" "$PWD" "$S" "$C"; echo "exit=$?"
Exit: 0
Output:
     }
    }
    Pipeline:

    - Machines: class eb898ffd (10 cores, 32 GB, arm64), 3 changes.
    - Round gates, this window: median 110s, 85th percentile 120s, over 2; core-seconds median 1100, 85th percentile 1200, over 2; slot wait median 2s, 85th percentile 2s, over 2.
    - Landing gates, this window: none recorded; slot wait none recorded.
    - Round check gates, this window: none recorded; slot wait none recorded.
    - Gates, the last: no earlier window to compare.
    - Landing gates: 0 over 0 factory landings (— per change).
    - Ejections: 0 (gate 0, review 0, refusal 0, stop 0), in 0 of 0 landings.
    - Bisections: 0 (— per change), over 0.
    - Base moves: 0 (— per change), in 0 of 0.
    - Accept stops: 0 (— per change), in 0 of 0.
    - Conflicts: 0 at landing, 0 at ship.
    - *Coverage, landing: 0 of 3 changes; missing: no landing record 2, built by hand 1; a hint: under half the changes*
    - Waits for the machine: 0 over 0 of 2 factory changes (0s per change); slots 0s, memory 0s, cause unknown 0s: nothing waited.

    ## Quality
    exit=0

### Call 11

Command:
    S=<tmp>/tmp.G0LgPRNTZ8 && cat > "$S/mixed.sh" <<'EOF'
    set -e
    W="$1"; R="$2/repo"; export HOME="$2/home"
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com
    export UV_CACHE_DIR="$3"
    S_() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; }
    cd "$R"; S_ retro-commit; git log -1 --format=%s main
    one() { # slug, seconds
      cd "$R"; S_ new "$1" --tier 1 --title "The $1" --worktree >/dev/null
      T=$(ls -d "$R"/.claude/worktrees/*-"$1"); F=$(ls -d "$T"/.sdlc/work/*-"$1"); N=$(basename "$F"); ID=${N%%-*}
      sed -i '' 's/^impact:$/impact: none/' "$F/intent.md"; mkdir -p "$F/build"
      printf 'DECISION: READY\n\nShip it.\n' > "$F/decision.md"
      printf '# Gate\n\nGATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: ./check.sh\nExit: 0\nSeconds: %s\nWaited: 2\n' "$2" > "$F/build/round-1.gate.md"
      echo "x = 1" > "$T/$1.py"; S_ ship "$ID" --add "$1.py" >/dev/null
      git -C "$T" add -A; git -C "$T" commit -qm "ship $N"; S_ close "$ID" >/dev/null
    }
    one samebox 110
    one smallbox 300
    cd "$R"; git log -1 --format=%B main | sed 's/^Sdlc-Machine: .*/Sdlc-Machine: cores=4 mem_gb=8 arch=x86_64 class=01234567/' | git commit -q --amend -F -
    S_ retro > "$2/retro2.json"
    python3 -I -c 'import json,sys; p=json.load(open(sys.argv[1]))["pipeline"]; print(json.dumps({"classes":p["classes"],"unknown":p["unknown"],"round":p["gates"]["window"]["round"],"mix":p["gates"]["mix"]}))' "$2/retro2.json"
    S_ retro --report | sed -n '/^Pipeline:/,/^- Landing gates: /p'
    EOF
    C=$(uv cache dir) && sh "$S/mixed.sh" "$PWD" "$S" "$C"; echo "exit=$?"
Exit: 0
Output:
    {
      "commit": "Retrospective 2026-12-14",
      "paths": [],
      "refusals": [
        "nothing to record: .sdlc/DIRECTION.md and .sdlc/PRODUCT.md and .sdlc/work/inbox.md are unchanged"
      ],
      "done": []
    }
    exit=1

### Call 12

Command:
    S=<tmp>/tmp.G0LgPRNTZ8 && sed -i '' 's/^cd "\$R"; S_ retro-commit; git log -1 --format=%s main$/cd "$R"; git commit -q --allow-empty -m "Retrospective 2026-12-13"/' "$S/mixed.sh" && C=$(uv cache dir) && sh "$S/mixed.sh" "$PWD" "$S" "$C"; echo "exit=$?"
Exit: 0
Output:
    {"classes": {"eb898ffd": {"cores": 10, "mem_gb": 32, "arch": "arm64", "changes": 1}, "01234567": {"cores": 4, "mem_gb": 8, "arch": "x86_64", "changes": 1}}, "unknown": 0, "round": {"seconds": {"n": 2, "median": 205.0, "p85": 300.0}, "wait":
    Pipeline:

    - Machines: class eb898ffd (10 cores, 32 GB, arm64), 1 change; class 01234567 (4 cores, 8 GB, x86_64), 1 change.
    - Round gates, this window: median 205s, 85th percentile 300s, over 2; core-seconds median 1150, 85th percentile 1200, over 2; slot wait median 2s, 85th percentile 2s, over 2.
      - class eb898ffd: median 110s, 85th percentile 110s, over 1; slot wait median 2s, 85th percentile 2s, over 1.
      - class 01234567: median 300s, 85th percentile 300s, over 1; slot wait median 2s, 85th percentile 2s, over 1.
    - Landing gates, this window: none recorded; slot wait none recorded.
    - Round check gates, this window: none recorded; slot wait none recorded.
    - Round gates, the last: median 110s, 85th percentile 120s, over 2; core-seconds median 1100, 85th percentile 1200, over 2; slot wait median 2s, 85th percentile 2s, over 2.
    - Landing gates, the last: none recorded; slot wait none recorded.
    - Round check gates, the last: none recorded; slot wait none recorded.
    - Round gates: 86% slower than the last window, from the machine mix: no class moved as much (class eb898ffd flat); attempts this window class eb898ffd 50%, class 01234567 50%, the last class eb898ffd 100%.
    - Landing gates: 0 over 0 factory landings (— per change).
    exit=0

### Call 13

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k machine
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 226 deselected in 28.86s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_machine_facts_never_raises
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.16s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "machine or times_a_factory_change or close_output"
Exit: 0
Output:
    .........                                                                [100%]
    9 passed, 183 deselected in 13.70s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core"
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 339 deselected in 39.44s

### Call 17

Command:
    grep -n '^## \|Sdlc-Machine\|by_class\|gates\.mix\|core_seconds\|cpu_per_run' docs/REFERENCE.md; git status --short
Exit: 0
Output:
    1337:## Releases
    1437:## Retrospectives
    1805:each step's `cpu_per_run` its CPU seconds over its runs. Each change's machine is its `Close`
    1806:commit's `Sdlc-Machine` class: `classes` lists the window's, each with its `cores`, `mem_gb`,
    1808:only in part), never folded into a class. Each gate kind gains `core_seconds`, its attempts'
    1810:waits and the use gain `by_class`, the same figure per class and `unknown`, only when their rows
    1811:span two or more. `gates.mix` holds a note per gate kind whose median moved 20% or more since the
    2005:## Metrics
    2244:isn't dropped, built by the factory or by hand, last of the lines measuring writes: `Sdlc-Machine:
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/fixtures/close-output.json
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_retro.py
     M tests/test_sdlc.py
    ?? .sdlc/work/372-record-the-machine/

### Call 18

Command:
    sh <tmp>/tmp.G0LgPRNTZ8/e2e.sh "$PWD" <tmp>/tmp.G0LgPRNTZ8/final "$(uv cache dir)"
Exit: 0
Output:
      "mix": []
     }
    }
    Pipeline:

    - Machines: class eb898ffd (10 cores, 32 GB, arm64), 3 changes.
    - Round gates, this window: median 110s, 85th percentile 120s, over 2; core-seconds median 1100, 85th percentile 1200, over 2; slot wait median 2s, 85th percentile 2s, over 2.
    - Landing gates, this window: none recorded; slot wait none recorded.
    - Round check gates, this window: none recorded; slot wait none recorded.
    - Gates, the last: no earlier window to compare.
    - Landing gates: 0 over 0 factory landings (— per change).
    - Ejections: 0 (gate 0, review 0, refusal 0, stop 0), in 0 of 0 landings.
    - Bisections: 0 (— per change), over 0.
    - Base moves: 0 (— per change), in 0 of 0.
    - Accept stops: 0 (— per change), in 0 of 0.
    - Conflicts: 0 at landing, 0 at ship.
    - *Coverage, landing: 0 of 3 changes; missing: no landing record 2, built by hand 1; a hint: under half the changes*
    - Waits for the machine: 0 over 0 of 2 factory changes (0s per change); slots 0s, memory 0s, cause unknown 0s: nothing waited.

    ## Quality

### Call 19

Command:
    sh <tmp>/tmp.G0LgPRNTZ8/mixed.sh "$PWD" <tmp>/tmp.G0LgPRNTZ8/final "$(uv cache dir)"
Exit: 0
Output:
    {"classes": {"eb898ffd": {"cores": 10, "mem_gb": 32, "arch": "arm64", "changes": 1}, "01234567": {"cores": 4, "mem_gb": 8, "arch": "x86_64", "changes": 1}}, "unknown": 0, "round": {"seconds": {"n": 2, "median": 205.0, "p85": 300.0}, "wait":
    Pipeline:

    - Machines: class eb898ffd (10 cores, 32 GB, arm64), 1 change; class 01234567 (4 cores, 8 GB, x86_64), 1 change.
    - Round gates, this window: median 205s, 85th percentile 300s, over 2; core-seconds median 1150, 85th percentile 1200, over 2; slot wait median 2s, 85th percentile 2s, over 2.
      - class eb898ffd: median 110s, 85th percentile 110s, over 1; slot wait median 2s, 85th percentile 2s, over 1.
      - class 01234567: median 300s, 85th percentile 300s, over 1; slot wait median 2s, 85th percentile 2s, over 1.
    - Landing gates, this window: none recorded; slot wait none recorded.
    - Round check gates, this window: none recorded; slot wait none recorded.
    - Round gates, the last: median 110s, 85th percentile 120s, over 2; core-seconds median 1100, 85th percentile 1200, over 2; slot wait median 2s, 85th percentile 2s, over 2.
    - Landing gates, the last: none recorded; slot wait none recorded.
    - Round check gates, the last: none recorded; slot wait none recorded.
    - Round gates: 86% slower than the last window, from the machine mix: no class moved as much (class eb898ffd flat); attempts this window class eb898ffd 50%, class 01234567 50%, the last class eb898ffd 100%.
    - Landing gates: 0 over 0 factory landings (— per change).

