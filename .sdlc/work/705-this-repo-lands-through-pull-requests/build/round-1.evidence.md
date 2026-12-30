# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8df849d8-840b-4ca1-8943-6bf7c81e74ab
Task: build

### Call 1

Command:
    ls .sdlc/work/705-*/ && cat .sdlc/work/705-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Releases, retrospectives, setup refreshes and factory tunes go through a pull request under
      `pr`, with no direct answer. Is that acceptable for the test? Recommended: yes, and a seed if it
      proves slow.

    ## Approach

    Edit `.sdlc/config.toml`'s `[git]` section: `land = "pr"`, a new `direct = "admin"` line, and the
    comment reworded to say the landing question was answered `local` at setup on 2026-12-28 and
    changed on 2026-12-30 to try pull requests beside direct landings. Run `sdlc.py record` from the
    change's checkout if `sdlc.py drift` reports anything, and correct any sentence in the context
    docs that says this repo lands only locally. The check is `sdlc.py config` and `sdlc.py pr-check`
    printing the new values, and the gate.

    - **Moves O3:** nothing yet: the stops a pull-request landing adds or saves are read once changes
      land that way.
    ?? .sdlc/work/
    1177263a Move the register to GitHub issues
    430de1b6 Retrospective 2026-12-30
    7584120e Release 2.4.0

### Call 2

Command:
    grep -n -B8 -A12 '^\[git\]' .sdlc/config.toml; grep -rn 'land = "local"\|lands locally\|land = \\"local\|"local"' docs/CONTRIBUTING.md .sdlc/SDLC.md AGENTS.md README.md tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_gate.py:3253:                 60.0 if short == "local" else None)  # fmt: skip
    tests/test_factory_gate.py:3254:        _figures(root, "round", 30.0 if short == "local" else None, "round_remote",
    tests/test_factory_seed.py:163:    assert (out["ids_from"], out["base"]) == ("local", "main")
    tests/test_factory_seed.py:586:    q = factory.seed_question(start, None, [], None, "host", "local")
    tests/test_factory_seed.py:611:    q = factory.seed_question(start, None, [], None, "self", "local", setup=SETUP)
    tests/test_factory_seed.py:618:    assert factory.seed_question(one, None, [], None, "self", "local") == factory.seed_question(
    tests/test_factory_seed.py:619:        {**one, "ids": [IDEA]}, None, [], None, "self", "local", setup=None
    tests/test_factory_seed.py:621:    assert "set up by" not in factory.seed_question(one, None, [], None, "self", "local")
    tests/test_factory_seed.py:734:    asked = factory.seed_question(out, None, [], None, "self", "local")
    tests/test_holding.py:290:        plain = factory.seed_question(start, None, [], None, "self", "local")
    tests/test_holding.py:312:    plain = factory.seed_question(_seed_start(2), None, [], None, "self", "local")
    tests/test_holding.py:963:        seed_plain = factory.seed_question(_seed_start(tier), None, [], None, "self", "local")
    tests/test_holding.py:1047:    seed_plain = factory.seed_question(_seed_start(1), None, [], None, "self", "local")
    tests/test_land_pr.py:331:    """683 R5: where the base lands locally, begin runs no `pull-base`."""
    tests/test_land_pr.py:579:    """R4: with `land = "local"`, `land --close` runs `sdlc.py close <NNN>` alone: no `--check`
    tests/test_land_pr.py:723:    that sets `land = "pr"` lands locally, the `commands` signal naming the key at its landing,
    tests/test_land_direct_train.py:51:        ("local", pr.GITHUB + "[git]\n" + DIRECT_ROLE, "ADMIN"),
    tests/test_land_direct_train.py:71:    if case in ("unset", "local"):
    tests/test_land_direct_train.py:143:    "local": {
    tests/test_land_direct_train.py:241:        ("local", lp.GITHUB + "[git]\n" + DIRECT_ROLE, "ADMIN", "local"),

### Call 3

Command:
    grep -n -i 'land\b\|lands\|fast-forward\|pull request' docs/CONTRIBUTING.md .sdlc/SDLC.md | grep -i 'this repo\|here\|local\|fast-forward' | head -30; grep -rn 'config.toml' tests/*.py | grep -i 'ROOT\|own\|repo' | head
Exit: 0
Stages: 0 0 0
Output:
    docs/CONTRIBUTING.md:43:`/sdlc:close` fast-forwards `main`, never while it is still in its worktree. What each session
    docs/CONTRIBUTING.md:64:Before it lands, a change runs its own script where it writes. In this repo, once a change edits
    docs/CONTRIBUTING.md:552:**Nothing public names the agent.** No commit, pull request, issue or release note here says an
    .sdlc/SDLC.md:110:`/sdlc:close` fast-forwards `main`. `claude plugin list` shows `Read from:` when that holds, and
    tests/factory_helpers.py:135:        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    tests/factory_helpers.py:331:    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    tests/factory_helpers.py:332:    _git(root, "add", ".sdlc/config.toml")
    tests/issue_history.py:32:    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    tests/test_acceptance.py:100:    path = repo / ".sdlc" / "config.toml"
    tests/test_acceptance.py:610:    config = repo / ".sdlc" / "config.toml"
    tests/test_adoption.py:115:    (root / ".sdlc" / "config.toml").write_text(
    tests/test_adoption.py:371:    (root / ".sdlc" / "config.toml").write_text(
    tests/test_adoption.py:455:    (root / ".sdlc" / "config.toml").write_text('[archive]\ntarget = "none"\n', encoding="utf-8")
    tests/test_adoption.py:705:    (root / ".sdlc" / "config.toml").write_text('[archive]\ntarget = "none"\n', encoding="utf-8")

### Call 4

Command:
    sed -n 36,80p docs/CONTRIBUTING.md; echo ----; sed -n 100,120p .sdlc/SDLC.md; grep -n 'When a change lands' -A30 docs/CONTRIBUTING.md | head -50
Exit: 0
Stages: 0 0
Output:
    51-| `.claude/settings.json` | when the session starts | `/reload-plugins` for `enabledPlugins`, else a new session |
    52-| `defaults/`, `templates/`, a config key | never: the host owns its copies | `/sdlc:setup` in each host repo |
    53-
    54-Reload between stages, never during one. A session halfway through `/sdlc:ship` keeps its old
    55-skill text while calling the new script, and a renamed subcommand or flag breaks it partway.
    56-A host gets no `status` nudge between releases either: `setup_nudge()` compares versions, and
    57-the version moves only at a release. A config key's rename lives in `scripts/sdlc.py` with its
    58-`RETIRED_KEYS` entry, so it needs setup too, which reports it as breaking.
    59-
    60-Close's report lists all of it, as `reaches`, in this repo only: whether scripts changed, which
    61-skills and agents, whether the shared settings, and which of setup's files, or `unknown` and why
    62-when it couldn't tell.
    63-
    64-Before it lands, a change runs its own script where it writes. In this repo, once a change edits
    65-`scripts/`, `ship`, `drop`, `base`, `resolve`, `sync`, `preflight`, `findings`, `run-cases` and
    66-`gate` run from its worktree hand themselves to that worktree's `scripts/sdlc.py` before reading
    67-their arguments, so a flag the change adds works, and say so (`ran the change's own code`); close
    68-has its own handoff. A change script that crashes hands back to the running copy with a warning,
    69-so a half-built script never blocks a stage; one that runs but is wrong is skipped with
    70-`SDLC_OWN_SCRIPT=off` before the command. A factory landing runs `ship` and `preflight` from its

### Call 5

Command:
    grep -n 'def landing_pull' -A25 scripts/closing.py | head -40
Exit: 0
Stages: 0 0
Output:
    2632-    settles `current` and `ahead` (`commits`: the local base's own) with no fetch. `--check` stops
    2633-    there and fetches nothing: `behind`, `commits` those the remote has, None while its tip isn't
    2634-    held here, where diverged can't be told from behind; or `diverged`. A run brings the base up
    2635-    through `pull_base()`, whose rule for when it may move is the only one: `pulled`, or, with the
    2636-    tip it fetched, `current`, `ahead`, `diverged` (`commits`: the remote's own, both counts in
    2637-    `why`), or `left` with its `why` and `command`. It decides no refusal: each caller does."""
    2638-    remote, trunk = cfg["release"]["remote"], cfg["git"]["base"]
    2639-    if not trunk or sdlc._git(main, "remote", "get-url", remote) is None:
    2640-        return None
    2641-    report = {"remote": remote, "branch": trunk, "state": "current", "tip": None, "commits": 0,
    2642-              "why": None, "command": None}  # fmt: skip
    2643-    asked = _ask_remote(main, "ls-remote", remote, f"refs/heads/{trunk}", timeout=PULL_BASE_TIMEOUT)
    2644-    if asked.returncode != 0:
    2645-        why = asked.stderr.strip() or f"exited {asked.returncode}"
    2646-        report.update(state="unreadable", commits=None, why=f"couldn't read {remote}: {why}")
    2647-        return report
    2648-    # The pattern matches any ref ending in it (`refs/heads/a/refs/heads/main`): only the exact one.
    2649-    named = [ln.split() for ln in asked.stdout.splitlines()]
    2650-    tip = next((w[0] for w in named if w[1:] == [f"refs/heads/{trunk}"]), None)
    2651-    if tip is None:

### Call 6

Command:
    grep -n -i 'merged' docs/REFERENCE.md | grep -i 'main\|base\|fast\|pull' | head -12
Exit: 0
Stages: 0 0 0
Output:
    396:merged into it by fast-forward.
    419:   unmerged, it names the two ways on: `/sdlc:drop`, which withdraws a pull request still open, or
    439:its base` and `auto-merge is off`, or that it merged or was closed. Where several ask for something
    502:merge keeps. A pull request merged by squash or with a merge commit has landed, but nothing counts
    570:- **A pull request closed unmerged** stops it with close's two ways on, and nothing is put back.
    602:branch; once GitHub has merged it, it fast-forwards the local base branch and deletes the branch,
    1497:`/sdlc:setup register` brings it in once merged. While it waits, an entry the base branch gains,
    2364:  push of your own, or a merged pull request. Where the default branch isn't
    2646:3. **Once GitHub has merged it,** the next run brings the local base branch to the remote's, tags
    3907:merged it, which close keeps in `refs/sdlc/base/<branch>` between its runs and removes with the

### Call 7

Command:
    sed -n 388,400p docs/REFERENCE.md
Exit: 0
Output:
    With no base branch, or one that doesn't exist here, every command that writes refuses before it
    does anything: `new` before it claims a number, so no GitHub issue is opened for a change that
    can't be made, and `base`, `close`, `release`, `publish` and `retro-commit` too. `status`,
    `unreleased` and `retro` report it and list no landed changes.

    Changing `base` in a repo that has already closed changes points every history reader at the new
    branch's line. The changes closed on the old one aren't found there unless the old branch was
    merged into it by fast-forward.

    ### Landing through a pull request: `[git] land`

    Unset or `"local"`, `/sdlc:close` fast-forwards the local base branch to a change, and `[git] push`

### Call 8

Command:
    sh -ec 'grep -qx "land = \"pr\"" .sdlc/config.toml'; echo exit=$?
Exit: 0
Output:
    exit=1

### Call 9

Command:
    S="uv run --quiet --script scripts/sdlc.py"; $S config | python3 -c 'import json,sys;g=json.load(sys.stdin)["git"];print(g.get("land"),g.get("direct"))'; $S pr-check 2>&1 | head -30; $S drift 2>&1 | tail -5; awk '/^## This repo/{f=1} f&&/^```sh/{b=1;next} b&&/^```/{exit} b' .sdlc/work/705-*/checks.md > /tmp/705chk.sh; SDLC_BASE=$(git merge-base HEAD main) sh -e /tmp/705chk.sh; echo check_exit=$?; git status --short
Exit: 0
Output:
                          ~~~~~~~~~^^^^^^^^^^^
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/json/__init__.py", line 298, in load
        return loads(fp.read(),
            cls=cls, object_hook=object_hook,
            parse_float=parse_float, parse_int=parse_int,
            parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/json/__init__.py", line 352, in loads
        return _default_decoder.decode(s)
               ~~~~~~~~~~~~~~~~~~~~~~~^^^
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/json/decoder.py", line 345, in decode
        obj, end = self.raw_decode(s, idx=_w(s, 0).end())
                   ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/json/decoder.py", line 363, in raw_decode
        raise JSONDecodeError("Expecting value", s, err.value) from None
    json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
    (eval):1: no such file or directory: uv run --quiet --script scripts/sdlc.py
    (eval):1: no such file or directory: uv run --quiet --script scripts/sdlc.py
    check_exit=0
     M .sdlc/config.toml
    ?? .sdlc/work/

### Call 10

Command:
    uv run --quiet --script scripts/sdlc.py config | python3 -c 'import json,sys;g=json.load(sys.stdin)["git"];print(g.get("land"),g.get("direct"))'; uv run --quiet --script scripts/sdlc.py pr-check 2>&1 | head -30; echo ---; uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
          "name": "register",
          "state": "met"
        },
        {
          "name": "remote",
          "state": "met"
        },
        {
          "name": "gh signed in",
          "state": "met"
        },
        {
          "name": "rebase merging",
          "state": "met"
    ---
            ]
          }
        }
      }
    }

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py pr-check 2>&1 | python3 -c 'import json,sys;d=json.load(sys.stdin);print({k:v for k,v in d.items() if k!="prerequisites"});print([p for p in d["prerequisites"] if p["state"]!="met"])'; uv run --quiet --script scripts/sdlc.py drift 2>&1 | python3 -c 'import json,sys;d=json.load(sys.stdin);print(list(d.keys()));print({k:(v if not isinstance(v,(dict,list)) else len(v)) for k,v in d.items()})'
Exit: 0
Stages: 0 0
Output:
    {'land': 'local', 'advice': [{'name': 'auto-merge', 'state': 'met'}, {'name': 'squash merging off', 'state': 'met'}, {'name': 'merge commits off', 'state': 'met'}, {'name': 'merged branches deleted', 'state': 'met'}, {'name': 'land_deploy',
    []
    ['base', 'version', 'breaking', 'refresh', 'report', 'docs']
    {'base': 'manifest', 'version': 2, 'breaking': 0, 'refresh': 0, 'report': 0, 'docs': 3}

### Call 12

Command:
    grep -ln 'REPO\s*/\s*"\.sdlc"\|ROOT\s*/\s*"\.sdlc"\|"\.sdlc/config\.toml"' tests/*.py | head; grep -rn 'land = \|"land"\]' tests/*.py | grep -i 'ROOT\|REPO\|own' | head
Exit: 0
Stages: 0 0 0
Output:
    tests/factory_helpers.py
    tests/test_adoption.py
    tests/test_base_pull.py
    tests/test_board.py
    tests/test_comment_health.py
    tests/test_config_resolution.py
    tests/test_direct_landing.py
    tests/test_evidence.py
    tests/test_factory_depth.py
    tests/test_factory_gate.py
    tests/test_autopilot.py:4537:    _on_main(root, '[git]\nland = "pr"\n', "config.toml")
    tests/test_board.py:7110:    land = _landing_at(repo, "review")
    tests/test_hand_gate.py:1370:            [sys.executable, "-c", WAIT_TURN, str(FACTORY_PY), str(repo), "land"],
    tests/test_factory_stop.py:446:    land = held(root, "cccccccccccc", _row("code", "land-review"))
    tests/test_gate_queue.py:350:        land = _waiter(root, "002-land", "land")
    tests/test_readiness.py:534:    item = _by_name(root, capsys)["land"]
    tests/test_readiness.py:546:    item = _by_name(root, capsys)["land"]
    tests/test_record_pull_request.py:159:    root = _repo(tmp_path, pr.GITHUB + (f'[git]\nland = "{land}"\n' if land else ""))
    tests/test_record_pull_request.py:177:    root = _repo(tmp_path, pr.GITHUB + '[git]\nland = "squash"\n')
    tests/test_record_pull_request.py:424:    _write(root, ".sdlc/config.toml", '[git]\nland = "pr"\n')

### Call 13

Command:
    echo cpus=$SDLC_CPUS; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_config_resolution.py tests/test_comment_health.py tests/test_defaults.py tests/test_readiness.py tests/test_nothing_local.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    cpus=1
    ........................................................................ [ 27%]
    ........................................................................ [ 54%]
    ........................................................................ [ 81%]
    ................................................                         [100%]
    264 passed in 19.04s

### Call 14

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 705 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/705-this-repo-lands-through-pull-requests/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    705-this-repo-lands-through-pull-requests: the remote gate warns: the gate mirror's Actions budget runs out in about 1.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 15

Command:
    ls .sdlc/work/705-*/build/ 2>/dev/null; ls .sdlc/work/705-*/runs | tail -3; git status --short; git diff
Exit: 0
Output:
     M .sdlc/config.toml
    ?? .sdlc/work/
    diff --git a/.sdlc/config.toml b/.sdlc/config.toml
    index 8dc94033..82a54a15 100644
    --- a/.sdlc/config.toml
    +++ b/.sdlc/config.toml
    @@ -46,8 +46,11 @@ target = "github"
     [git]
     # Nothing public names the agent (AGENTS.md): .claude/settings.json hides the harness's lines.
     attribution = false
    -# Asked at setup on 2026-12-28 (local), so it is asked once: close fast-forwards main here.
    -land = "local"
    +# Asked at setup on 2026-12-28 (local), and changed on 2026-12-30 to pr, to try landing through
    +# pull requests on a real repo beside landing directly: close proposes each change, and offers
    +# the admin account `yes, land it directly` too.
    +land = "pr"
    +direct = "admin"

     [review]
     # Changes here get the deep review. The manifests decide what installs. The shared settings hold

