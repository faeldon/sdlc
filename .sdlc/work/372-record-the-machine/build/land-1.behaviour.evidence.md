# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 510184a0-fbae-4247-96dc-4313a2e1624f
Task: land-review

### Call 1

Command:
    ls .sdlc/work/372-record-the-machine .sdlc/work/372-record-the-machine/* && git diff 1358bf70dad95a15ad9e202b4ecb5344e9a18df6...HEAD --stat && git log --oneline 1358bf70..HEAD && git status --short && echo $SDLC_CPUS
Exit: 0
Output:
     .sdlc/work/372-record-the-machine/spec.md          |  172 ++
     docs/FEATURES.md                                   |    1 +
     docs/REFERENCE.md                                  |   32 +-
     scripts/closing.py                                 |   86 +-
     scripts/metrics.py                                 |   66 +
     scripts/retro.py                                   |  315 ++-
     tests/fixtures/close-output.json                   |   15 +-
     tests/test_archive.py                              |  101 +-
     tests/test_metrics.py                              |   58 +
     tests/test_retro.py                                |  196 ++
     tests/test_sdlc.py                                 |   53 +
     71 files changed, 7284 insertions(+), 45 deletions(-)
    e3a8241d Record the machine each change ran on, so the retrospective compares durations like with like
     M .sdlc/work/372-record-the-machine/build/land-accept.md
     M .sdlc/work/372-record-the-machine/runs/land-step.md
     M .sdlc/work/372-record-the-machine/runs/land-times.jsonl
     M .sdlc/work/372-record-the-machine/runs/machine-use.jsonl
     M .sdlc/work/372-record-the-machine/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/372-record-the-machine/build/land-1.gate.md
    1

### Call 2

Command:
    git diff 1358bf70dad95a15ad9e202b4ecb5344e9a18df6...HEAD -- scripts
Exit: 0
Output:
    +        import ctypes  # Windows' alone
    +
    +        class Status(ctypes.Structure):
    +            _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
    +                        ("ullTotalPhys", ctypes.c_ulonglong),
    +                        ("ullAvailPhys", ctypes.c_ulonglong),
    +                        ("ullTotalPageFile", ctypes.c_ulonglong),
    +                        ("ullAvailPageFile", ctypes.c_ulonglong),
    +                        ("ullTotalVirtual", ctypes.c_ulonglong),
    +                        ("ullAvailVirtual", ctypes.c_ulonglong),
    +                        ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]  # fmt: skip
    +
    +        status = Status()
    +        status.dwLength = ctypes.sizeof(Status)
    +        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
    +            return None
    +        return int(status.ullTotalPhys) or None
    +    page, pages = os.sysconf("SC_PAGE_SIZE"), os.sysconf("SC_PHYS_PAGES")
    ...
    </persisted-output>

### Call 3

Command:
    cat .sdlc/work/372-record-the-machine/build/land-1.gate.md | head -60; cat .sdlc/work/372-record-the-machine/reviews/round-3/behaviour.md; git diff 1358bf70dad95a15ad9e202b4ecb5344e9a18df6...HEAD -- tests docs
Exit: 0
Output:
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (17)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/372-record-the-machine. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        About these checks:

    ...
    </persisted-output>

### Call 4

Command:
    git diff 1358bf70dad95a15ad9e202b4ecb5344e9a18df6...HEAD -- scripts/closing.py scripts/metrics.py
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

### Call 5

Command:
    git diff 1358bf70dad95a15ad9e202b4ecb5344e9a18df6...HEAD -- scripts/retro.py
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

### Call 6

Command:
    git diff 1358bf70dad95a15ad9e202b4ecb5344e9a18df6...HEAD -- docs; cat .sdlc/work/372-record-the-machine/reviews/round-3/behaviour.md
Exit: 0
Output:
    | No class ran in both windows | null | it can't be told whether the mix made it, with shares |

    The rework touched only that document, so I didn't repeat round 2's end-to-end close and retrospective runs. The named retrospective, feature-map and local-names tests pass. I have nothing to send back.

    ## Notes

    **`checks.md`, read but not run**
    - `## The machine line is documented`: I expect exit 0. `scripts/metrics.py`'s docstring and REFERENCE's *Metrics* name `Sdlc-Machine`. *Retrospectives* names `Sdlc-Machine`, `by_class`, `gates.mix`, `core_seconds` and `cpu_per_run`.

    **For the person at the landing**
    - **Your two directions are not in the class hash.** It covers cores, memory and arch only, with no CPU model or OS name. This follows the answered D1 in `decisions.md`, "follow R2 over R1", which I treat as settled. There "R2" means the sp

    **Not run**
    - **The suite:** `build/round-3.gate.md` records this round's gate as PASS, with scope `round`.

    ## Evidence

    $ S=<tmp>/tmp.YnQY0th9ut; uv run --group dev python -B "$S/mix.py" "$PWD/scripts/retro.py"
    $ uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core"
    $ uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py

### Call 7

Command:
    cat tests/test_adoption.py; grep -n "def cmd_ship\b" -A5 scripts/sdlc.py; grep -n '"ship"\|"close"\|"retro"\|"new"' scripts/sdlc.py | head -20
Exit: 0
Output:
    def _git(cwd: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True,
            encoding="utf-8",
            check=True,
            env=os.environ | GIT_ID,
        )
        return out.stdout.strip()


    def _track(root: Path, remote: Path, trunk: str) -> None:
        """Give `root` an origin holding `trunk`, with `origin/HEAD` naming it, as a clone has."""
        _git(root, "remote", "add", "origin", str(remote))
        _git(root, "push", "-q", "origin", trunk)
        _git(root, "remote", "set-head", "origin", trunk)


    ...
    </persisted-output>

### Call 8

Command:
    sed -n 66,200p tests/test_adoption.py
Exit: 0
Output:
            "rel": ".sdlc/work",
            "ignored": False,
            "ignores": [],
            "register": str(root / ".sdlc" / "work" / "inbox.md"),
        }
        assert out["git"] == {"base": trunk, "base_source": "detected", "attribution": None,
                              "push": [], "nudge_after_changes": 1}  # fmt: skip

        def main_checkout() -> tuple[str, list[str]]:
            return _git(root, "status", "--porcelain"), sorted(
                p.name for p in root.rglob(".sdlc/work/*")
            )

        before = main_checkout()
        made = _run(root, "new", "first-change", "--tier", "1", "--worktree")
        assert made.returncode == 0, made.stderr
        assert "(plugin template)" in made.stdout
        tree = root / ".claude" / "worktrees" / "001-first-change"
        intent = tree / ".sdlc" / "work" / "001-first-change" / "intent.md"
        assert intent.is_file()

### Call 9

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.sh" <<'EOF'
    set -e
    P="$1"; R="$2/repo"
    sdlc() { env -u VIRTUAL_ENV uv run --quiet --script "$P/scripts/sdlc.py" "$@"; }
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
    mkdir "$R"; cd "$R"
    echo "scratch" > README.md; echo ".claude/worktrees/" > .gitignore
    git init -q -b main; git add -A; git commit -q -m init
    one() {
      sdlc new "$2" --tier 1 --worktree >/dev/null
      T="$R/.claude/worktrees/$1-$2"; I="$T/.sdlc/work/$1-$2/intent.md"
      perl -pi -e 's/^impact:\n/impact: none\n/' "$I"
      echo change > "$T/$2.txt"
      (cd "$T" && sdlc ship "$1" --add "$2.txt" >/dev/null && git commit -q -m "ship $1")
      sdlc close "$1" >/dev/null
    }
    one 001 first
    one 002 second
    echo "--- last Close commit"; git log -1 --format=%B main
    echo "--- retro pipeline"
    sdlc retro --json | python3 -c 'import json,sys; p=json.load(sys.stdin).get("pipeline") or {}; print(json.dumps({k:p.get(k) for k in ("factory","by_hand","classes","unknown")}))'
    python3 -c 'import os,platform; print(os.cpu_count(), os.sysconf("SC_PAGE_SIZE")*os.sysconf("SC_PHYS_PAGES")//(1<<30), platform.machine())'
    git status --porcelain
    EOF
    sh "$S/e2e.sh" "$PWD" "$S"
Exit: 1
Output:
                   ...
    sdlc.py: error: unrecognized arguments: --json
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
        import json,sys; p=json.load(sys.stdin).get("pipeline") or {}; print(json.dumps({k:p.get(k) for k in ("factory","by_hand","classes","unknown")}))
                           ~~~~~~~~~^^^^^^^^^^^
      File "/opt/homebrew/Cellar/python@3.13/3.13.3_1/Frameworks/Python.framework/Versions/3.13/lib/python3.13/json/__init__.py", line 293, in load
        return loads(fp.read(),
            cls=cls, object_hook=object_hook,
            parse_float=parse_float, parse_int=parse_int,
            parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
      File "/opt/homebrew/Cellar/python@3.13/3.13.3_1/Frameworks/Python.framework/Versions/3.13/lib/python3.13/json/__init__.py", line 346, in loads
        return _default_decoder.decode(s)
               ~~~~~~~~~~~~~~~~~~~~~~~^^^
      File "/opt/homebrew/Cellar/python@3.13/3.13.3_1/Frameworks/Python.framework/Versions/3.13/lib/python3.13/json/decoder.py", line 345, in decode
        obj, end = self.raw_decode(s, idx=_w(s, 0).end())
                   ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/homebrew/Cellar/python@3.13/3.13.3_1/Frameworks/Python.framework/Versions/3.13/lib/python3.13/json/decoder.py", line 363, in raw_decode
        raise JSONDecodeError("Expecting value", s, err.value) from None
    json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

### Call 10

Command:
    S=<tmp>/tmp.oHBOrHtshk; perl -pi -e 's/retro --json \|/retro |/' "$S/e2e.sh"; mkdir "$S/b"; sh "$S/e2e.sh" "$PWD" "$S/b"
Exit: 0
Output:
    --- last Close commit
    Close 002-second

    Its artifacts are in c7d842e.

    Sdlc-Mode: manual
    Sdlc-Coverage: none: no transcripts for this repo
    Sdlc-Totals: elapsed=920 required=3 target=4 allowance=1
    Sdlc-Rework: final=1
    Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0
    Sdlc-Lead: lead=1 ready_wait=0 source=git
    Sdlc-Runtime: plugin=1.14.1
    Sdlc-Machine: cores=10 mem_gb=32 arch=arm64 class=eb898ffd
    Sdlc-Base: b7d75ba6da5494ce63b81479fcad36e18fd742d2

    --- retro pipeline
    {"factory": 0, "by_hand": 2, "classes": {"eb898ffd": {"cores": 10, "mem_gb": 32, "arch": "arm64", "changes": 2}}, "unknown": 0}
    10 32 arm64

### Call 11

Command:
    uv run --group dev pytest -q -n 1 tests/test_retro.py tests/test_metrics.py tests/test_archive.py tests/test_sdlc.py -k "machine or class or mix or per_core or times_a_factory_change or close_output"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................................................                     [100%]
    52 passed in 63.96s (0:01:03)

### Call 12

Command:
    grep -n '^## \|Sdlc-Machine\|by_class\|gates.mix\|core_seconds\|cpu_per_run' docs/REFERENCE.md
Exit: 0
Output:
    22:## Configuration: `.sdlc/config.toml`
    400:## The docs
    480:## Templates: `.sdlc/templates/`
    508:## After an update: refresh, reset, uninstall
    623:## `.sdlc/work/` and worktrees
    1190:## Numbering
    1215:## Trackers
    1273:## The project doc
    1302:## The product doc
    1339:## Releases
    1439:## Retrospectives
    1807:each step's `cpu_per_run` its CPU seconds over its runs. Each change's machine is its `Close`
    1808:commit's `Sdlc-Machine` class: `classes` lists the window's, each with its `cores`, `mem_gb`,
    1810:only in part), never folded into a class. Each gate kind gains `core_seconds`, its attempts'
    1812:waits and the use gain `by_class`, the same figure per class and `unknown`, only when their rows
    1813:span two or more. `gates.mix` holds a note per gate kind whose median moved 20% or more since the
    2009:## Metrics
    2286:isn't dropped, built by the factory or by hand, last of the lines measuring writes: `Sdlc-Machine:

