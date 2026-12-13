# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f39354c9-11de-4ad6-b022-7a8fa4f534ea
Task: review

### Call 1

Command:
    ls -R .sdlc/work/367-base-from-main-checkout && git log --oneline -8 && git diff main...HEAD --stat && echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    round-1.md

    .sdlc/work/367-base-from-main-checkout/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    f7e0d12c Close 365-land-probe
    9ccef93a Let a host check a change before the landing's gate
    dba60dc4 Close 364-ci-machine-free-tests
    ef6e1321 Make the two Linux-only test failures pass on any machine
    29f8252c Close 362-revert-only-to-checks
    10bfb5ea A spec sends a revert-only requirement to checks.md, not a suite test
    d8a1a3f3 Close 360-measure-step-cores
    98210659 Measure the cores and memory each heavy factory step uses
    cpus=1

### Call 2

Command:
    W=.sdlc/work/367-base-from-main-checkout && cat $W/intent.md $W/notes.md $W/build/round-1.md $W/build/round-1.gate.md $W/build/round-1.files; ls $W/checks.md $W/decisions.md $W/spec.md 2>&1; git diff main...HEAD -- . ':!.sdlc/work'; git status --short
Exit: 0
Output:
        Plugin directory checks for <path-to-clone>/.claude/worktrees/367-base-from-main-checkout/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    95fce02dc99377f76913be93c6796de9d689759a29ac135c1bc9eb8cb963c7c7  plugins/factory/scripts/factory.py
    6c089dbe375ddad95e45ad9fa91dc20070528bcbf6f183d7817d29280d136560  tests/test_land.py
    ls: .sdlc/work/367-base-from-main-checkout/checks.md: No such file or directory
    ls: .sdlc/work/367-base-from-main-checkout/decisions.md: No such file or directory
    ls: .sdlc/work/367-base-from-main-checkout/spec.md: No such file or directory
     M plugins/factory/scripts/factory.py
     M tests/test_land.py
    ?? .sdlc/work/367-base-from-main-checkout/

### Call 3

Command:
    git diff; grep -n "def _base\b\|def _base(\|def main_checkout\|def _base_factory\|def load_config\|def _review_list\|def _config\|def _at_base\|def _base_config" -A30 plugins/factory/scripts/factory.py | head -200; grep -n "git.*base\b\|\[\"git\"\]\|\.get(\"git\"\|config.toml" plugins/factory/scripts/*.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1364:    fork = _git(root, "merge-base", base, "HEAD")
    plugins/factory/scripts/factory.py:1402:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    plugins/factory/scripts/factory.py:1420:    fork = _git(root, "merge-base", base, "HEAD")
    plugins/factory/scripts/factory.py:1790:    count = _git(root, "rev-list", "--count", f"HEAD..{base}") if base else None
    plugins/factory/scripts/factory.py:1869:    text = (_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") if base else None) or ""
    plugins/factory/scripts/factory.py:2195:        out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
    plugins/factory/scripts/factory.py:4180:        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    plugins/factory/scripts/factory.py:4533:    fork = _git(checkout, "merge-base", base, "HEAD")
    plugins/factory/scripts/factory.py:5774:        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    plugins/factory/scripts/factory.py:5777:        why = "the base branch's .sdlc/config.toml has no [commands] check"
    plugins/factory/scripts/factory.py:5838:        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    plugins/factory/scripts/factory.py:5842:        why = f"the base branch's .sdlc/config.toml has no [commands] {key}"
    plugins/factory/scripts/factory.py:7581:                commit=(each["commit"] or "a commit git didn't find")[:12], base=each["base"][:12],
    plugins/factory/scripts/factory.py:7703:    fork = _git(root, "merge-base", base, "HEAD")
    plugins/factory/scripts/factory.py:8740:    tip = _git(root, "rev-parse", f"refs/heads/{base}") or "unknown"
    plugins/factory/scripts/factory.py:8800:    the other side kept, the merge `base` and the side that `kept` it (`git diff <base> <kept> --
    plugins/factory/scripts/factory.py:8820:    base = _git(root, "merge-base", "HEAD", "REBASE_HEAD") or ""
    plugins/factory/scripts/factory.py:8959:    log = _git(root, "log", "--first-parent", "--format=%x1e%H%x00%P%x00%B", base) or ""
    plugins/factory/scripts/factory.py:8989:        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    plugins/factory/scripts/factory.py:9208:        return ["no base branch: set [git] base in .sdlc/config.toml"]

### Call 4

Command:
    grep -n '@command\|add_parser' plugins/factory/scripts/factory.py | head -60; grep -n "def cmd_config" -A40 plugins/factory/scripts/factory.py; grep -n "def _all_checkouts" -A20 plugins/factory/scripts/factory.py; grep -n "def _git(" -A15 plugins/factory/scripts/factory.py; grep -n "SDLC_CONFIG\|sdlc.*\"config\"" plugins/factory/scripts/*.py
Exit: 0
Output:
    624-
    625-def _git_z(root: Path, *args: str) -> list[str] | None:
    626-    """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
    627-    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    628-    is absent or the command fails."""
    629-    code, out = _git_call(root, args, "z")
    630-    return [f for f in out.split("\0") if f] if code == 0 else None
    631-
    632-
    633-def _utf8_streams() -> None:
    634-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    plugins/factory/scripts/autopilot.py:224:    _, cfg, _ = factory._sdlc(["config"], root)
    plugins/factory/scripts/factory.py:1273:SDLC_CONFIG = Path(".sdlc") / "config.toml"
    plugins/factory/scripts/factory.py:1281:        data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:1296:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    plugins/factory/scripts/factory.py:1313:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    plugins/factory/scripts/factory.py:1402:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    plugins/factory/scripts/factory.py:8034:    _, cfg, _ = _sdlc(["config"], root)
    plugins/factory/scripts/factory.py:9186:    code, data, said = _sdlc(["config"], main)
    plugins/factory/scripts/landing.py:2114:    _, cfg_out, _ = factory._sdlc(["config"], root)

### Call 5

Command:
    sed -n 215,240p plugins/factory/scripts/autopilot.py; sed -n 8028,8050p plugins/factory/scripts/factory.py; sed -n 2108,2130p plugins/factory/scripts/landing.py; sed -n 9180,9200p plugins/factory/scripts/factory.py; grep -n "def _land(" -A20 plugins/factory/scripts/factory.py; sed -n 995,1015p plugins/factory/scripts/factory.py
Exit: 0
Output:
                return None
            if pattern.match(stripped):
                return n
        return None


    def _gate_jobs_warning(root: Path, value: object) -> str:
        """`gate_jobs`'s deprecation (357 R9), naming the base branch's file and the key's line as
        written, so a host that never runs setup knows what to edit."""
        entry, base = DEPRECATED_KEYS["gate_jobs"], _base(root)
        code, text = _git_call(root, ("show", f"{base}:{CONFIG_FILE.as_posix()}"), "text")
        text = text if code == 0 else ""
        n = key_line(text, "gate_jobs")
        where = f"{CONFIG_FILE.as_posix()} on {base}"
        if n:
            where += f", line {n}: {text.split(chr(10))[n - 1].strip()}"
        default = entry["default"]
        if type(value) is type(default) and value == default:
            then = (
                f"remove the line: {default} is the default, so it changes nothing, and "

### Call 6

Command:
    S=$(mktemp -d) && echo "$S" && cd "$S" && git init -q -b main repo && cd repo && mkdir .sdlc && printf '[review]\nsensitive = ["src/"]\n' > .sdlc/config.toml && printf '[land]\nauto = true\nbatch = 4\n' > .sdlc/factory.toml && git add -A && git commit -qm init && git worktree add -q -b own .claude/worktrees/own && cd .claude/worktrees/own && printf '[land]\nauto = false\nbatch = 1\n' > .sdlc/factory.toml && git commit -qam loosen && printf '[git]\nbase = "own"\n' > .sdlc/config.toml && git -C "$S/repo" show main:.sdlc/factory.toml
Exit: 0
Output:
    <tmp>/tmp.l6jtGwpRNS
    [land]
    auto = true
    batch = 4
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/367-base-from-main-checkout

### Call 7

Command:
    cd <tmp>/tmp.l6jtGwpRNS/repo/.claude/worktrees/own && uv run --quiet --script <path-to-clone>/.claude/worktrees/367-base-from-main-checkout/plugins/factory/scripts/factory.py config
Exit: 0
Output:
        "timeout": 60,
        "fixture": null
      },
      "gate_jobs": 1,
      "machine": {
        "slots": 10,
        "gate_jobs": 1,
        "gate_weight": 7
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/367-base-from-main-checkout

### Call 8

Command:
    cd <tmp>/tmp.l6jtGwpRNS && git -C <path-to-clone>/.claude/worktrees/367-base-from-main-checkout show HEAD:plugins/factory/scripts/factory.py > /dev/null && git -C <path-to-clone>/.claude/worktrees/367-base-from-main-checkout archive HEAD plugins/factory scripts templates | tar -x -C "$PWD" && cd repo/.claude/worktrees/own && uv run --quiet --script <tmp>/tmp.l6jtGwpRNS/plugins/factory/scripts/factory.py config
Exit: 0
Output:
        "timeout": 60,
        "fixture": null
      },
      "gate_jobs": 1,
      "machine": {
        "slots": 10,
        "gate_jobs": 1,
        "gate_weight": 7
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/367-base-from-main-checkout

### Call 9

Command:
    uv run --group dev pytest -q tests/test_land.py -k "never_picks_the_base_branch or naming_its_own_base_still"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 234 deselected in 25.21s

### Call 10

Command:
    cd <tmp>/tmp.l6jtGwpRNS/repo/.claude/worktrees/own && uv run --quiet --script <tmp>/tmp.l6jtGwpRNS/plugins/factory/scripts/factory.py config
Exit: 0
Output:
        "timeout": 60,
        "fixture": null
      },
      "gate_jobs": 1,
      "machine": {
        "slots": 10,
        "gate_jobs": 1,
        "gate_weight": 7
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/367-base-from-main-checkout

### Call 11

Command:
    cd <tmp>/tmp.l6jtGwpRNS/repo/.claude/worktrees/own && uv run --quiet --script <path-to-clone>/.claude/worktrees/367-base-from-main-checkout/plugins/factory/scripts/factory.py config
Exit: 0
Output:
        "timeout": 60,
        "fixture": null
      },
      "gate_jobs": 1,
      "machine": {
        "slots": 10,
        "gate_jobs": 1,
        "gate_weight": 7
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/367-base-from-main-checkout

### Call 12

Command:
    uv run --group dev pytest -q tests/test_land.py -k "never_picks_the_base_branch or naming_its_own_base_still"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 234 deselected in 1.37s

### Call 13

Command:
    cd <tmp>/tmp.l6jtGwpRNS && git -C <path-to-clone>/.claude/worktrees/367-base-from-main-checkout archive HEAD plugins/factory scripts templates | tar -x -C "$PWD"
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/367-base-from-main-checkout

### Call 14

Command:
    git status --short; grep -n "def cmd_context" -A30 scripts/sdlc.py | grep -n "load_config\|trunk\|base" 
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M tests/test_land.py
    ?? .sdlc/work/367-base-from-main-checkout/
    1:12124:def cmd_context(root: Path, base: str | None = None) -> int:
    11:12134-    against `base`, the base branch (`git.base`) unless given."""
    12:12135-    base = base or load_config(root)[0]["git"]["base"]
    13:12136-    out = _context_report(root, base)
    16:12139-            f"⚠  no merge base with {base!r}: is this a git checkout with that branch?",
    27:12150-    arg("--base", help="what the diff is taken against (git.base)"),
    30:12153-    return cmd_context(root, args.base)

