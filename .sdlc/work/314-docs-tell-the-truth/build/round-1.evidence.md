# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e055c83d-127e-4d74-ae46-b6d337f40e0f
Task: build

### Call 1

Command:
    ls .sdlc/work/314-docs-tell-the-truth && cat .sdlc/work/314-docs-tell-the-truth/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Does a template note change need `sdlc.py record` (`.sdlc/setup.json`), as a `defaults/` or
      `guide/` change does?

    ## Approach

    Read each of the seven against the code on the base branch, then correct the sentence in place:
    `landing.py`'s docstring, the README's and REFERENCE.md's host-command lists (naming `open-seed`'s
    `worktree_setup` and `shots`' `[ui] serve` and `[ui] shoot`, and which of them get `SDLC_CPUS`),
    the `retro.indicators` comment ("the scripts `function-heat.py` lists"), AGENTS.md's `verdicts`
    list (adding `runs/unrecorded`), the `checks.md` template note and the builder's quote of it
    (naming the factory's landing beside `/sdlc:ship`), and ship's factory brief (evidence cites the
    commands; their output and exits are in `build/*.evidence.md`). Run `sdlc.py record` if the
    template change needs it. Run the gate; fix any test that pins the old wording to the new.

    Nits taken in: 2026-12-07-38.
    ?? .sdlc/work/314-docs-tell-the-truth/
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready

### Call 2

Command:
    sed -n 1,60p plugins/factory/scripts/landing.py | grep -n "_run_check\|host" ; echo ---; grep -n "only place\|_run_check\|worktree_setup\|\[ui\] serve\|SDLC_CPUS" plugins/factory/README.md | head -40; echo ---; grep -n "Every host command\|SDLC_CPUS" docs/REFERENCE.md; echo ---; grep -n "four scripts\|function-heat" .sdlc/config.toml; grep -n "FILES" -A12 scripts/function-heat.py 2>/dev/null | head -20; ls scripts | grep -i heat
Exit: 0
Output:
    31:command. Of those, two run a host's command: `accept` (a change's own checks, as stacked, only
    ---
    36:the intent (its tier, `serves:` and `origin:`), the spec, the repo's `commands.worktree_setup`
    284:  each landing build and each agent session runs with `SDLC_CPUS`, its share of the machine: the
    286:  "${SDLC_CPUS:-auto}"`, `make -j`, `--jobs`) or ignore. A gate also waits out memory pressure
    721:                                           # and agent gets cores / gate_jobs in SDLC_CPUS
    943:through one function (`_run_check()`), the only places it runs a host's command (but for
    944:`open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it,
    991:`child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    ---
    227:### The machine's share: `SDLC_CPUS`
    229:Every host command the factory runs (the gate's `[commands] check`, `factory.py check`, a landing's
    231:with `SDLC_CPUS` set to their share of the machine: the usable cores divided by the base branch's
    241:pytest -n "${SDLC_CPUS:-auto}"
    242:make -j"${SDLC_CPUS:-$(nproc)}"
    243:cargo build --jobs "${SDLC_CPUS:-0}"      # or a tool's own --jobs, -j or -n
    942:was. Its check runs with `SDLC_CPUS`, its share of the machine. Without the factory it takes no
    ---
    60:# Function-level hotspots for the architecture pass: each top-level function in the four scripts,
    66:  "uv run --quiet --script .sdlc/function-heat.py",

### Call 3

Command:
    sed -n 1,45p plugins/factory/scripts/landing.py; echo ----; sed -n 935,1000p plugins/factory/README.md; echo ----; sed -n 225,245p docs/REFERENCE.md; echo ---; sed -n 56,70p .sdlc/config.toml; grep -n "^FILES" -A14 .sdlc/function-heat.py
Exit: 0
Output:
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    33:FILES = [
    34-    "scripts/sdlc.py",
    35-    "scripts/closing.py",
    36-    "plugins/factory/scripts/factory.py",
    37-    "plugins/factory/scripts/landing.py",
    38-    "plugins/factory/scripts/evidence.py",
    39-    "plugins/factory/scripts/parking.py",
    40-    "plugins/factory/scripts/run_state.py",
    41-    "plugins/factory/scripts/autopilot.py",
    42-]
    43-# Each file's top, cut so every file's rows at their widest stay under the retrospective's
    44-# `EVIDENCE_LIMIT` (pinned by `tests/test_function_heat.py`).
    45-TOP = 12
    46-DEFAULT_BASE = "main"
    47-RETRO_RE = re.compile(r"^Retrospective (\d{4}-\d{2}-\d{2})$")

### Call 4

Command:
    grep -n "def child_env\|def _run_setup\|def shots\|def _run_check\|child_env(" plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5402:# `child_env()`: `SDLC_CPUS`, the usable cores divided by the base branch's `gate_jobs`, so
    plugins/factory/scripts/factory.py:5511:def child_env(jobs: int | None = None) -> dict[str, str]:
    plugins/factory/scripts/factory.py:5526:def _run_check(root: Path, command: str, capture: bool, jobs: int) -> subprocess.CompletedProcess:
    plugins/factory/scripts/factory.py:5531:    Its environment is `child_env(jobs)`. Raises what `subprocess.run` raises."""
    plugins/factory/scripts/factory.py:5535:            stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT, env=child_env(jobs),
    plugins/factory/scripts/factory.py:5539:        env=child_env(jobs),
    plugins/factory/scripts/factory.py:6893:    environment is `child_env()` with the share of the base branch's `gate_jobs`, so a builder's
    plugins/factory/scripts/factory.py:6900:            env=child_env(load_config(cwd)[0]["gate_jobs"]),
    plugins/factory/scripts/factory.py:9681:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    plugins/factory/scripts/factory.py:9691:            stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT, env=child_env(),
    plugins/factory/scripts/factory.py:10053:                stderr=subprocess.STDOUT, env=child_env(), **group,
    plugins/factory/scripts/factory.py:10072:def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:
    plugins/factory/scripts/factory.py:10107:                        env=child_env(),

### Call 5

Command:
    sed -n 5400,5412p plugins/factory/scripts/factory.py; sed -n 5511,5525p plugins/factory/scripts/factory.py; sed -n 10040,10060p plugins/factory/scripts/factory.py; grep -n "def run_state\|subprocess" plugins/factory/scripts/autopilot.py plugins/factory/scripts/parking.py plugins/factory/scripts/run_state.py | head; grep -n "subprocess.run\|Popen" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
                return None, port
            why, lost = _up(proc, host, port, ui["timeout"])
            if why is None:
                return proc, port
    plugins/factory/scripts/autopilot.py:11:own agents), and the script files the reply. Every step is a subprocess of `factory.py`, run with
    plugins/factory/scripts/autopilot.py:33:import subprocess
    plugins/factory/scripts/autopilot.py:665:    """One command of `factory.py`, as a subprocess under the run's env: its `argv`, exit
    plugins/factory/scripts/autopilot.py:667:    done = subprocess.run(
    plugins/factory/scripts/autopilot.py:669:        capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
    plugins/factory/scripts/autopilot.py:1336:    done = subprocess.run(
    1785:        subprocess.run(
    1803:        done = subprocess.run(
    1850:        done = subprocess.run(
    2051:            done = subprocess.run(
    2427:    done = subprocess.run(
    2508:    done = subprocess.run(
    3248:    done = subprocess.run(
    3268:            proc = subprocess.Popen(
    3540:    done = subprocess.run(["git", "-C", str(root), "rebase", "-q", "--onto", onto, upstream],
    3547:        done = subprocess.run(["git", "-C", str(root), "rebase", "--continue"],

### Call 6

Command:
    grep -n "unrecorded" plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py | head -20; echo ---; cat templates/checks.md; echo ---; grep -n "reruns every one" -B3 -A3 plugins/factory/agents/builder.md; grep -rn "reruns every one" --include=*.py --include=*.md . | grep -v "^./.sdlc/work\|^./.claude" ; echo ---; sed -n 12,26p skills/ship/factory.md
Exit: 0
Output:
    88:> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    89-> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    90-> found it. `sdlc.py` reads each section's name and that block, nothing else.
    91-
    (eval):1: no matches found: --include=*.py
    ---
    calls the agents raised in `.sdlc/work/NNN-slug/decisions.md` (`- [x]` decided, `- [ ]` assumed,
    `- [x] … → superseded by D<m>` a default a later one replaced, and `- [x] … → settled by the
    approver: <reason>` a default the approver settled, its call and never the person's word: neither
    decided nor assumed). Indented `- OPTION:` and `- WHY:` lines under a line are its alternatives,
    the default first, and why the agent chose it.
    Read the decision, the highest round's reviews, every `verified.md` and the ledger: they are
    evidence for Step 3, never a substitute for it. A dropped change your own passes confirm is a
    finding like any other. The builder's reports in `build/round-<N>.md` and the behaviour check's
    `reviews/round-<N>/behaviour.md` end with a `## Evidence` section, each command with its output and
    exit: what the agents say they ran. `build/round-<N>.gate.md`, where there is one, is the script's
    own record of the base branch's gate on each build before its review, every attempt with its exit.
    Step 1's gate and acceptance checks still run for themselves.

    ## Step 3

### Call 7

Command:
    git grep -n "reruns every one\|four scripts\|only place it runs a host\|only places it runs a host\|with its output and\|Every host command the factory runs\|reads no state file but" -- . ':!.sdlc/work'; git grep -n "checks.md" tests | grep -i "builder\|template\|quote" | head
Exit: 0
Output:
    .sdlc/config.toml:60:# Function-level hotspots for the architecture pass: each top-level function in the four scripts,
    AGENTS.md:325:through one function (`_run_check()`), the only places it runs a host's command, the base branch's
    AGENTS.md:383:`verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    docs/REFERENCE.md:229:Every host command the factory runs (the gate's `[commands] check`, `factory.py check`, a landing's
    plugins/factory/README.md:943:through one function (`_run_check()`), the only places it runs a host's command (but for
    plugins/factory/agents/builder.md:88:> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    skills/ship/factory.md:20:`reviews/round-<N>/behaviour.md` end with a `## Evidence` section, each command with its output and
    templates/checks.md:4:> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    tests/test_acceptance.py:107:    assert out["templates"]["checks.md"]["source"] == "plugin"
    tests/test_acceptance.py:111:    _write(repo, (ROOT / "templates" / "checks.md").read_text(encoding="utf-8"))
    tests/test_acceptance.py:114:    assert found["problems"] == ["checks.md is still the template: fill it or delete it"]
    tests/test_defaults.py:296:    assert f"````markdown\n{_text('templates/checks.md')}````" in builder
    tests/test_land.py:3757:    template = (ROOT / "templates" / "checks.md").read_text(encoding="utf-8")
    tests/test_skills.py:1756:    every agent with Bash but the builder, which writes them, that names checks.md is told never

### Call 8

Command:
    sed -n 380,392p AGENTS.md; grep -n "def cmd_verdicts\|def verdicts" plugins/factory/scripts/*.py; grep -n "evidence_problems\|unrecorded" plugins/factory/scripts/run_state.py | head; grep -n "def cmd_accept" -A3 plugins/factory/scripts/*.py | head; grep -n "accept" skills/ship/SKILL.md | head -3
Exit: 0
Output:
    `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md`, `spec.md` or `runs/unrecorded`, a stop (`session_edits()`), the
    vouched `build/land-accept.md` and whether `checks.md` exists (`prechecked()`, so it names
    `precheck` before `handback`), and the vouched answered and directed round records
    (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the clock only for a park
    (`now`, which its caller may give): a host's check exiting the base branch's
    `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops, by the rules
    `plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    plugins/factory/scripts/factory.py:3989:def cmd_verdicts(
    234:        mendable["builder"] = factory.evidence.evidence_problems(root, folder, report, "builder")
    239:                found = factory.evidence.evidence_problems(root, folder, reply, role)
    plugins/factory/scripts/factory.py:8413:def cmd_accept(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py-8414-    """Run change `ident`'s acceptance checks through `sdlc.py accept`, in its worktree, and add
    plugins/factory/scripts/factory.py-8415-    the attempt to `build/land-accept.md`, in the gate file's shape: never reading or running
    plugins/factory/scripts/factory.py-8416-    `checks.md` itself. No skill's rule grants it, so the harness asks before a person's run; a
    100:- **`checks`**: the change's acceptance checks, which Step 1 shows and runs.
    147:**Then the change's own acceptance checks,** the `## ` sections of its `checks.md`: proof that
    152:With none listed, say "no acceptance checks" and go on. Otherwise show each check's name and its

### Call 9

Command:
    grep -o '"templates[^"]*"' .sdlc/setup.json | head; grep -n "templates" .sdlc/setup.json | head -3; ls .sdlc/templates 2>/dev/null
Exit: 1
Output:
    "templates"
    75:  "templates": {

### Call 10

Command:
    sed -n 70,95p .sdlc/setup.json
Exit: 0
Output:
          }
        }
      },
      "templates": {
        "changelog.md": "sha256:48b581908d580275",
        "checks.md": "sha256:d7b045649f757c81",
        "direction.md": "sha256:c5ad891b8c064f84",
        "findings.md": "sha256:3184b40a834fcc2f",
        "inbox.md": "sha256:77c328fccf86dfd3",
        "intent.md": "sha256:bfb0464c4b5e5f71",
        "issue.md": "sha256:8244f74828b145b1",
        "notes.md": "sha256:b7a4be5bca95078c",
        "plan.md": "sha256:c8f2e95ebf1071df",
        "retro.md": "sha256:8e93d7de4549d43a",
        "spec.md": "sha256:700e676d1ec5ee22"
      },
      "created": [],
      "gitignore_line": false,
      "attribution": true
    }

### Call 11

Command:
    cat templates/plan.md; sed -n 320,335p AGENTS.md
Exit: 0
Output:
    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    `scripts/factory_records.py` alone, under `factory.py`'s names, and no other core file names a
    record (`tests/test_modules.py`). Agents that judge have no Write; only the builder and the resolver
    edit (the builder's sub-agents only `Agent(Explore, Plan)`; the resolver, a train conflict's own
    agent, only the files the conflict names, which `resolve --continue` checks), and no agent commits.
    `factory.py agent` is the one place the factory runs `claude`, and `factory.py gate` and `check`,
    through one function (`_run_check()`), the only places it runs a host's command, the base branch's
    `[commands] check`, and `[commands] build` for `gate --land --build`, once at a train's tip when a
    change calls for it (`build_due()`); but for `open-seed`, which runs the base branch's
    `[commands] worktree_setup` once, after build's yes alone, the question naming it, and never under
    autopilot (`_run_setup()`), and `shots`, which starts the base branch's `[ui] serve` and runs its
    `[ui] shoot` for a UI reviewer's screenshots (`shots()`). Landing, in `scripts/landing.py`, is the
    one place it commits,
    through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`): a batch lands as a train
    (`cmd_train()`, its state `TRAIN_STATE` in the git common dir, never in a tree), each change
    committed by `land` (which no longer runs `base`), stacked on the one before it by the factory's own
    rebase (`resolve --onto`), the gate run once at the tip and a red tip bisected by prefix, the change

### Call 12

Command:
    sed -n 58,66p .sdlc/config.toml
Exit: 0
Output:
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists,
    # with the commits since the last retrospective that rewrote some of it and its size, read from
    # the base branch. Then comment health for the Quality pillar, Cost its guardrail: each script's
    # comment density and the files outside 0.10-0.40, docstring coverage of long and hot functions,
    # the share of comments that narrate their line, and comments' share of the scripts' bytes.
    indicators = [

### Call 13

Command:
    uv run --quiet --script scripts/sdlc.py drift | head -30
Exit: 0
Output:
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/314-docs-tell-the-truth/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/314-docs-tell-the-truth/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"

### Call 14

Command:
    uv run --quiet --script scripts/sdlc.py drift | grep -n "templates" -A15 | head -30; git grep -n "def test.*drift\|setup.json" tests/test_defaults.py | head
Exit: 0
Output:
    tests/test_defaults.py:358:    """`.sdlc/setup.json` holds the defaults this repo was last set up from. A change that edits
    tests/test_defaults.py:362:    assert found["base"] == "manifest", f".sdlc/setup.json is missing or won't parse: run {RECORD}"
    tests/test_defaults.py:375:def test_drift_lines_name_each_fix() -> None:

### Call 15

Command:
    sed -n 350,375p tests/test_defaults.py
Exit: 0
Output:
    def test_this_repos_setup_record_is_current() -> None:
        """`.sdlc/setup.json` holds the defaults this repo was last set up from. A change that edits
        `defaults/` and doesn't rerun `record` leaves drift for a later change to trip over at close;
        after a fresh record, `drift` reports nothing at all."""
        found = sdlc.drift(ROOT)
        assert found["base"] == "manifest", f".sdlc/setup.json is missing or won't parse: run {RECORD}"
        lines, needs_record = _drift_lines(found)
        advice = (
            f"; for each `record` line, bring .sdlc/ in step with defaults/, then run {RECORD} from "
            "this checkout"
            if needs_record
            else ""
        )
        assert not lines, (
            "this repo's setup has drifted from defaults/" + advice + "\n  " + "\n  ".join(lines)
        )


    def test_drift_lines_name_each_fix() -> None:

### Call 16

Command:
    grep -n '"templates"\|\["templates"\]' scripts/sdlc.py | head
Exit: 0
Output:
    229:TEMPLATE_DIR = PLUGIN_DIR / "templates"
    572:    host = root / HOST_DIR / "templates" / name
    755:        "templates": templates,
    6395:        elif parts[0] in ("defaults", "templates"):
    10555:        "templates": {
    10842:    templates = root / HOST_DIR / "templates"
    10865:        recorded = (manifest or {}).get("templates", {}).get(p.name)

### Call 17

Command:
    sed -n 10836,10880p scripts/sdlc.py
Exit: 0
Output:
                        "detail": f"lacks {miss}, which the plugin reads",
                        "fix": f"add it back, or `/sdlc:setup reset {p.name}` to use the plugin's",
                    }
                )
            recorded = (manifest or {}).get("templates", {}).get(p.name)
            now = unit_hash(plugin_t.read_text(encoding="utf-8"))
            if recorded and recorded != now:
                out["report"].append(
                    {
                        "what": "template",
                        "where": where,
                        "class": "changed",
                        "detail": f"the plugin's {p.name} changed since {version}",
                        "plugin": str(plugin_t),
                    }
                )

        out["breaking"] += [
            {
                "what": "doc",

### Call 18

Command:
    uv run --quiet --script scripts/sdlc.py record > /dev/null && git diff --stat .sdlc/setup.json && git diff .sdlc/setup.json
Exit: 0
Output:
     .sdlc/setup.json | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 39ea6733..35819450 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -74,7 +74,7 @@
       },
       "templates": {
         "changelog.md": "sha256:48b581908d580275",
    -    "checks.md": "sha256:d7b045649f757c81",
    +    "checks.md": "sha256:d2cbc1875958c570",
         "direction.md": "sha256:c5ad891b8c064f84",
         "findings.md": "sha256:3184b40a834fcc2f",
         "inbox.md": "sha256:77c328fccf86dfd3",

### Call 19

Command:
    uv run --quiet --script scripts/sdlc.py accept 314
Exit: 0
Output:
          "command": "tr -s '[:space:]' ' ' < templates/checks.md | grep -qF '`/sdlc-factory:land`'\"'\"'s `factory.py accept` for a factory change' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '`/sdlc-factory:land`'\
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "Ship's factory brief points to the evidence record",
          "command": "! grep -q \"each command with its output and\" skills/ship/factory.md && grep -qF 'build/*.evidence.md' skills/ship/factory.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 20

Command:
    uv run --group dev pytest -q -n 4 tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_acceptance.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 1
Output:
    ........................................................................ [ 82%]
    ........................................................................ [ 91%]
    ..............................................................F.....     [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw1] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/314-docs-tell-the-truth/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [387] == []
    E
    E         Left contains one more item: 387
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 787 passed in 17.08s

### Call 21

Command:
    sed -n 383,390p AGENTS.md | awk '{print length": "$0}'
Exit: 0
Output:
    95: `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    95: `runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    95: session changed `decisions.md`, `spec.md` or `runs/unrecorded`, a stop (`session_edits()`), the
    76: vouched `runs/unrecorded`, a reply whose evidence record couldn't be written
    119: (`evidence_problems()`), the vouched `build/land-accept.md` and whether `checks.md` exists (`prechecked()`, so it names
    82: `precheck` before `handback`), and the vouched answered and directed round records
    93: (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the clock only for a park
    76: (`now`, which its caller may give): a host's check exiting the base branch's

### Call 22

Command:
    awk 'length>100{print FILENAME":"FNR}' AGENTS.md templates/checks.md plugins/factory/agents/builder.md plugins/factory/README.md docs/REFERENCE.md skills/ship/factory.md .sdlc/config.toml plugins/factory/scripts/landing.py; git status --short
Exit: 0
Output:
    docs/REFERENCE.md:1786
    docs/REFERENCE.md:1883
    docs/REFERENCE.md:1983
    docs/REFERENCE.md:1984
    skills/ship/factory.md:22
    skills/ship/factory.md:42
    .sdlc/config.toml:62
    .sdlc/config.toml:72
    plugins/factory/scripts/landing.py:16
    plugins/factory/scripts/landing.py:425
     M .sdlc/config.toml
     M .sdlc/setup.json
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/scripts/landing.py
     M skills/ship/factory.md
     M templates/checks.md
    ?? .sdlc/work/314-docs-tell-the-truth/

### Call 23

Command:
    git diff -U0 | python3 -c "
    import sys
    for l in sys.stdin:
        if l.startswith('+') and not l.startswith('+++') and len(l.rstrip('\n'))-1>100: print(len(l)-2, l[:80])
    "
Exit: 0
Output:
    131 +# some of it and its size, read from the base branch. Then comment health for t
    111 +(`prechecked()`, so it names `precheck` before `handback`), and the vouched ans
    118 +(`sdlc.py gate`) run with `SDLC_CPUS` set to their share of the machine: the us
    101 +`[ui] shoot` for a UI reviewer's screenshots, `shots()`), each gate holding one
    133 +setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the land
    116 +which the script writes from the session's own calls. `build/round-<N>.gate.md`

### Call 24

Command:
    sed -n 60,64p .sdlc/config.toml; echo; sed -n 386,389p AGENTS.md; echo; sed -n 229,233p docs/REFERENCE.md; echo; sed -n 943,947p plugins/factory/README.md; echo; sed -n 13,18p plugins/factory/scripts/landing.py; echo; sed -n 18,24p skills/ship/factory.md
Exit: 0
Output:
    through one function (`_run_check()`), the only places it runs a host's command (but for
    `open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it,
    and never under autopilot, `_run_setup()`, and `shots`, which starts `[ui] serve` and runs
    `[ui] shoot` for a UI reviewer's screenshots, `shots()`), each gate holding one of `gate_jobs` slots,
    an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees however the gate

    it; anything `factory.py` also calls stays there. So `factory.py` keeps `agent` (the landing tasks
    included, the one place the factory runs `claude`), `gate` and `check` (`_run_check()`, the one
    function that runs a host's check and build; the host's other commands are `open-seed`'s worktree
    setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step record (`_record_land()`, `read_land_step()`,
    which the board's copies follow) and the review's depth. A constant moves only when it is named or
    its whole commented block moves.

    evidence for Step 3, never a substitute for it. A dropped change your own passes confirm is a
    finding like any other. The builder's reports in `build/round-<N>.md` and the behaviour check's
    `reviews/round-<N>/behaviour.md` end with a `## Evidence` section citing the commands their claims
    rest on; each one's exit and output tail is in the reply's evidence record, `build/*.evidence.md`,
    which the script writes from the session's own calls. `build/round-<N>.gate.md`, where there is one, is the script's
    own record of the base branch's gate on each build before its review, every attempt with its exit.
    Step 1's gate and acceptance checks still run for themselves.

### Call 25

Command:
    git diff -U0 | python3 -c "
    import sys
    for l in sys.stdin:
        if l.startswith('+') and not l.startswith('+++') and len(l.rstrip('\n'))-1>100: print(len(l)-2, l[:80])
    "; git diff --stat; git status --short --ignored | grep venv
Exit: 0
Output:
    107 +round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), a
    106 +slots, an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that th
    137 +(`_record_land()`, `read_land_step()`, which the board's copies follow) and the
     .sdlc/config.toml                  | 11 ++++++-----
     .sdlc/setup.json                   |  2 +-
     AGENTS.md                          |  7 ++++---
     docs/REFERENCE.md                  | 14 +++++++++-----
     plugins/factory/README.md          |  5 +++--
     plugins/factory/agents/builder.md  |  5 +++--
     plugins/factory/scripts/landing.py |  7 ++++---
     skills/ship/factory.md             |  8 +++++---
     templates/checks.md                |  5 +++--
     9 files changed, 38 insertions(+), 26 deletions(-)
    !! .venv/

### Call 26

Command:
    sed -n 388,393p AGENTS.md; echo; sed -n 946,950p plugins/factory/README.md; echo; sed -n 16,19p plugins/factory/scripts/landing.py
Exit: 0
Output:
    (`prechecked()`, so it names `precheck` before `handback`), and the vouched answered and directed
    round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the clock only for a park
    (`now`, which its caller may give): a host's check exiting the base branch's
    `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops, by the rules
    `plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with

    `[ui] shoot` for a UI reviewer's screenshots, `shots()`), each gate holding one of `gate_jobs`
    slots, an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees however the gate
    ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned copies; the change
    brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); a seed's
    private draft folder before its yes (`seed`, and `seed --discard`), and the change opened from it

    setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step record
    (`_record_land()`, `read_land_step()`, which the board's copies follow) and the review's depth. A constant moves only when it is named or
    its whole commented block moves.

### Call 27

Command:
    git diff -U0 | python3 -c "
    import sys
    for l in sys.stdin:
        if l.startswith('+') and not l.startswith('+++') and len(l.rstrip('\n'))-1>100: print(len(l)-2, l[:80])
    "; sed -n 948,949p plugins/factory/README.md
Exit: 0
Output:
    114 +however the gate ends, and that `sdlc.py gate`, the gate run by hand, takes too
    however the gate ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned copies; the change
    brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); a seed's

### Call 28

Command:
    git diff -U0 | python3 -c "
    import sys
    for l in sys.stdin:
        if l.startswith('+') and not l.startswith('+++') and len(l.rstrip('\n'))-1>100: print(len(l)-2, l[:80])
    "; sed -n 946,952p plugins/factory/README.md
Exit: 0
Output:
    `[ui] shoot` for a UI reviewer's screenshots, `shots()`), each gate holding one of `gate_jobs`
    slots, an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees
    however the gate ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned
    copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    `resolve`); a seed's
    private draft folder before its yes (`seed`, and `seed --discard`), and the change opened from it
    after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent

### Call 29

Command:
    uv run --quiet --script scripts/sdlc.py accept 314 | grep -c '"passed": true' && uv run --group dev pytest -q -n 4 tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_acceptance.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_land.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 19%]
    ........................................................................ [ 26%]
    ........................................................................ [ 32%]
    ........................................................................ [ 39%]
    ........................................................................ [ 46%]
    ........................................................................ [ 52%]
    ........................................................................ [ 59%]
    ........................................................................ [ 65%]
    ........................................................................ [ 72%]
    ........................................................................ [ 78%]
    ........................................................................ [ 85%]
    ........................................................................ [ 92%]
    ........................................................................ [ 98%]
    ..............                                                           [100%]
    1094 passed in 264.12s (0:04:24)

### Call 30

Command:
    uv run --quiet --script scripts/sdlc.py accept 314 > /dev/null && uv run --group dev ruff check plugins/factory/scripts/landing.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py && uv run --quiet --script scripts/sdlc.py drift > /dev/null
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

