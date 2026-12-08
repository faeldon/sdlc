# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6e780f05-7dab-494a-a7d5-28ae5427f8ba
Task: review

### Call 1

Command:
    ls .sdlc/work/312-split-sdlc-py .sdlc/work/312-split-sdlc-py/build .sdlc/work/312-split-sdlc-py/reviews .sdlc/work/312-split-sdlc-py/reviews/round-1; git status --short | head -20; git log --oneline -8
Exit: 0
Output:
     M scripts/sdlc.py
     M tests/test_base_ci.py
     M tests/test_modules.py
     M tests/test_sdlc.py
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/312-split-sdlc-py/
    ?? scripts/ci_reading.py
    ?? scripts/updates.py
    ?? scripts/upstream.py
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    6e3ac724 A held build starts on its own once what it waits on lands
    bddbcc16 Close 307-retro-figure-gaps
    9f147511 The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads

### Call 2

Command:
    grep -n "def ci\b\|def ci(\|def _gh\|\"run\", \"list\"\|\"api\"\|def check\|def find\|def create\|def view\|def search" scripts/trackers/github.py; sed -n "/def ci(/,+70p" scripts/trackers/github.py; sed -n 1,80p tests/test_base_ci.py; cat scripts/ci_reading.py; grep -n "def cli_upstream" -A45 scripts/sdlc.py; cat .sdlc/config.toml
Exit: 0
Output:
    # Reported bugs per release window for the product pass: issues labelled `bug`, not `sdlc`, split
    # by `area: setup`, `area: new` and `area: close` (O1) and `lost-work` (O2). Stops (O3) are
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the four scripts,
    # with the commits since the last retrospective that rewrote some of it and its size, read from
    # the base branch. Then comment health for the Quality pillar, Cost its guardrail: each script's
    # comment density and the files outside 0.10-0.40, docstring coverage of long and hot functions,
    # the share of comments that narrate their line, and comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]

### Call 3

Command:
    mkdir -p /tmp/beh312 && cat > /tmp/beh312/names.py <<'EOF'
    import ast, importlib.util, pathlib, sys
    sys.dont_write_bytecode = True
    scripts = pathlib.Path(sys.argv[1]) / "scripts"
    spec = importlib.util.spec_from_file_location("s", scripts / "sdlc.py")
    s = importlib.util.module_from_spec(spec); sys.modules["s"] = s; spec.loader.exec_module(s)
    bad = 0; seen = 0
    for f in ["sdlc.py", "updates.py", "ci_reading.py", "upstream.py", "retro.py", "board.py", "closing.py"]:
        for n in ast.walk(ast.parse((scripts / f).read_text())):
            chain = []
            x = n
            while isinstance(x, ast.Attribute):
                chain.append(x.attr); x = x.value
            if not chain or not isinstance(x, ast.Name):
                continue
            chain.reverse()
            if x.id == "sdlc":
                obj, rest = s, chain
            elif x.id in ("updates", "ci_reading", "upstream") and f == "sdlc.py":
                obj, rest = getattr(s, x.id), chain
            else:
                continue
            seen += 1
            for a in rest[:2]:
                if a == "board" and obj is s:
                    break
                if not hasattr(obj, a):
                    print(f, n.lineno, x.id + "." + ".".join(chain)); bad += 1
                    break
                obj = getattr(obj, a)
    print("references", seen, "unresolved", bad)
    sys.exit(1 if bad else 0)
    EOF
    uv run --group dev python -B /tmp/beh312/names.py "$PWD"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    references 744 unresolved 0

### Call 4

Command:
    sed -n 420,520p scripts/trackers/github.py; sed -n 80,108p scripts/trackers/github.py; grep -n "def upstream_info\|def upstream_render\|def upstream_send\|def parse_upstream_input\|^UPSTREAM" -A30 scripts/upstream.py | sed -n 1,200p
Exit: 0
Output:
    472-        return {"refusals": [why]}, 1
    473-    info = upstream_info(root)
    474-    if not info["available"]:
    475-        return {"filed": None, "why": info["why"], "new_issue_url": info["new_issue_url"]}, 0
    476-    repo, home = info["repo"], sdlc.main_root(root)
    477-    github = upstream_tracker(home)
    478-    with sdlc.closing._main_lock(home):
    479-        record = _upstream_record(root)
    480-        had = record.get(key) or {}
    481-        if had.get("state") == "filed":
    482-            return {"filed": had.get("number"), "url": had.get("url"), "already": True}, 0
    483-        found = None
    484-        if had.get("state") == "sending":
    485-            found, why = github.find_issue(had.get("repo") or repo, f"{UPSTREAM_MARKER}{key} -->")
    486-            if why:
    487-                return {"refusals": [f"couldn't tell whether a stopped send filed it: {why}"]}, 1
    488-        if found:
    489-            number, url = found["number"], found["url"]
    490-        else:
    491-            record[key] = {"repo": repo, "state": "sending"}

### Call 5

Command:
    cat > /tmp/beh312/e2e.sh <<'EOF'
    #!/bin/sh
    # usage: e2e.sh <worktree>   -- base plugin vs the built one, same scratch host, outputs compared
    set -eu
    WT=$1
    S=/tmp/beh312
    rm -rf $S/old $S/new $S/host $S/out $S/bin $S/rel
    mkdir -p $S/old $S/new $S/out $S/bin
    git -C "$WT" archive "$(git -C "$WT" merge-base HEAD main)" | tar -x -C $S/old
    (cd "$WT" && git ls-files -co --exclude-standard | tar -cf - -T -) | tar -x -C $S/new
    cat > $S/bin/gh <<'G'
    #!/bin/sh
    echo "$@" >> /tmp/beh312/gh.calls
    case "$1 $2" in
      "auth token") echo t ;;
      "api user") echo tester ;;
      "run list") printf '[{"workflowName":"check","status":"completed","conclusion":"failure","url":"https://example.test/run/1","headSha":"%s"}]\n' "$4" ;;
      "issue create") cat > /dev/null; echo https://github.com/faeldon/sdlc/issues/9999 ;;
      "issue list") echo '[]' ;;
      *) echo "fake gh: no $1 $2" >&2; exit 1 ;;
    esac
    G
    printf '#!/bin/sh\necho "[]"\n' > $S/bin/claude
    chmod +x $S/bin/gh $S/bin/claude
    export GIT_AUTHOR_NAME=Tester GIT_AUTHOR_EMAIL=t@example.test GIT_COMMITTER_NAME=Tester GIT_COMMITTER_EMAIL=t@example.test
    export GIT_AUTHOR_DATE=2026-01-01T00:00:00Z GIT_COMMITTER_DATE=2026-01-01T00:00:00Z
    git init -q -b main $S/rel
    git -C $S/rel commit -q --allow-empty -m r
    git -C $S/rel tag v99.0.0
    repo=$(sed -n 's/.*"repository": *"\([^"]*\)".*/\1/p' $S/new/.claude-plugin/plugin.json)
    printf '[url "%s"]\n\tinsteadOf = %s\n[user]\n\tname = Tester\n\temail = t@example.test\n' $S/rel "$repo" > $S/gitconfig
    export GIT_CONFIG_GLOBAL=$S/gitconfig PATH=$S/bin:$PATH
    for mode in cached inplace; do
      for side in old new; do
        P=$S/$side
        rm -rf $P/.git $S/host $S/gh.calls
        if [ $mode = inplace ]; then mkdir $P/.git; fi
        mkdir -p $S/host/.sdlc
        printf '[archive]\ntarget = "github"\n[git]\npush = []\nattribution = false\n' > $S/host/.sdlc/config.toml
        git init -q -b main $S/host
        git -C $S/host add -A
        git -C $S/host commit -q -m init
        git -C $S/host remote add origin https://github.com/acme-co/widgetry.git
        git -C $S/host update-ref refs/remotes/origin/main HEAD
        printf '## Title\nstatus crashes in widgetry\n\n## What happens\nIn /home/<name>/widgetry on main, acme-co sees #12 and @bob at deadbee1.\n\n## Command\nsdlc.py status\n\n## Output\nTraceback in src/widgetry/app.py\n\n## Secret\nno\n' > $S/host/.git/sdlc-upstream-input.md
        (
          cd $S/host
          run() {
            n=$1; shift
            set +e
            uv run --quiet --script $P/scripts/sdlc.py "$@" < /dev/null > $S/out/raw 2>&1
            c=$?
            set -e
            { echo "\$ sdlc.py $*"; sed -e "s#/private$P#PLUGIN#g" -e "s#$P#PLUGIN#g" $S/out/raw; echo "exit $c"; } > $S/out/$mode.$side.$n
          }
          run 01 status
          run 02 status --json
          run 03 update --hook
          run 04 update
          run 05 update --installed
          run 06 update --hook
          run 07 status
          run 08 upstream
          run 09 upstream --render
          key=$(sed -n 's/.*"key": *"\([^"]*\)".*/\1/p' $S/out/$mode.$side.09)
          run 10 upstream --send --key "$key"
          run 11 upstream --send --key "$key"
          run 12 upstream --send --key nope
          run 13 upstream --send
          ls .git/sdlc* | sort > $S/out/$mode.$side.14
          sed -E 's/"checked": "[^"]*"/"checked": X/' .git/sdlc-ci.json .git/sdlc-upstream.json >> $S/out/$mode.$side.14
          if [ -f .git/sdlc-update.json ]; then sed -E 's/"checked": "[^"]*"/"checked": X/' .git/sdlc-update.json >> $S/out/$mode.$side.14; fi
          cat $S/gh.calls >> $S/out/$mode.$side.14
          git status --porcelain >> $S/out/$mode.$side.14
        )
        rm -rf $P/.git
      done
    done
    fail=0
    for mode in cached inplace; do
      for f in $S/out/$mode.old.*; do
        n=${f##*.}
        if diff $f $S/out/$mode.new.$n > $S/out/d; then echo "$mode $n same"; else echo "$mode $n DIFFERS"; cat $S/out/d; fail=1; fi
      done
    done
    exit $fail
    EOF
    sh /tmp/beh312/e2e.sh "$PWD"
Exit: 1
Output:
    cached 09 same
    cached 10 same
    cached 11 same
    cached 12 same
    cached 13 same
    cached 14 same
    inplace 01 same
    inplace 02 same
    inplace 03 same
    inplace 04 same
    inplace 05 same
    inplace 06 same
    inplace 07 same
    inplace 08 same
    inplace 09 same
    inplace 10 same
    inplace 11 same
    inplace 12 same
    inplace 13 same
    inplace 14 same

### Call 6

Command:
    cd /tmp/beh312/out && cat cached.new.01 cached.new.04 cached.new.06 cached.new.08 cached.new.09 cached.new.10 cached.new.11 cached.new.12 cached.new.14 inplace.new.05
Exit: 0
Output:
      "reason": null,
      "installs": [],
      "installs_reason": null
    }
    run list --commit a556b885116aff891803ac0842453faf42e82369 --branch main --json databaseId,workflowName,status,conclusion,url,headSha --limit 50
    auth token
    api user --jq .login
    auth token
    api user --jq .login
    issue create --repo faeldon/sdlc --title sdlc: status crashes in <repo> --body-file -
    $ sdlc.py update --installed
    {
      "running": "1.13.0",
      "installed": null,
      "scope": null,
      "restart_first": null,
      "reason": "the plugin is read in place from a clone: its version is whatever the checkout holds"
    }
    exit 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/312-split-sdlc-py

### Call 7

Command:
    cat > /tmp/beh312/own.sh <<'EOF'
    #!/bin/sh
    # usage: own.sh <worktree>   -- this repo's own status, update --installed and upstream, old vs new,
    # in throwaway clones so no cache lands in the real git dir. Run after e2e.sh.
    set -eu
    WT=$1
    S=/tmp/beh312
    export PATH=$S/bin:$PATH
    for side in old new; do
      rm -rf $S/clone
      git clone -q "$WT" $S/clone
      git -C $S/clone checkout -q -B main "$(git -C "$WT" merge-base HEAD main)"
      git -C $S/clone remote set-url origin https://github.com/faeldon/sdlc.git
      git -C $S/clone update-ref refs/remotes/origin/main HEAD
      mkdir $S/$side/.git
      (
        cd $S/clone
        for c in "status" "update --installed" "update --hook" "upstream"; do
          echo "\$ sdlc.py $c"
          uv run --quiet --script $S/$side/scripts/sdlc.py $c < /dev/null 2>&1 | sed -e "s#/private$S/$side#PLUGIN#g" -e "s#$S/$side#PLUGIN#g"
        done
      ) > $S/out/own.$side
      rm -rf $S/$side/.git
    done
    cat $S/out/own.new
    echo "--- diff old new"
    diff $S/out/own.old $S/out/own.new && echo "no difference"
    EOF
    sh /tmp/beh312/own.sh "$PWD"
Exit: 0
Output:
    {
      "running": "1.13.0",
      "installed": null,
      "scope": null,
      "restart_first": null,
      "reason": "the plugin is read in place from a clone: its version is whatever the checkout holds"
    }
    $ sdlc.py update --hook
    $ sdlc.py upstream
    {
      "available": false,
      "why": "this is the plugin's own repo: file the bug here, with /sdlc:bug",
      "own_repo": true,
      "repo": "faeldon/sdlc",
      "login": null,
      "input": "/private/tmp/beh312/clone/.git/sdlc-upstream-input.md",
      "new_issue_url": "https://github.com/faeldon/sdlc/issues/new"
    }
    --- diff old new
    no difference

### Call 8

Command:
    uv run --group dev pytest -q -n 4 tests/test_base_ci.py tests/test_update.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..............................................................           [100%]
    62 passed in 39.46s

### Call 9

Command:
    wc -l /tmp/beh312/old/scripts/sdlc.py scripts/sdlc.py
Exit: 0
Output:
       12631 /tmp/beh312/old/scripts/sdlc.py
       11889 scripts/sdlc.py
       24520 total

### Call 10

Command:
    git status --porcelain
Exit: 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M scripts/sdlc.py
     M tests/test_base_ci.py
     M tests/test_modules.py
     M tests/test_sdlc.py
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/312-split-sdlc-py/
    ?? scripts/ci_reading.py
    ?? scripts/updates.py
    ?? scripts/upstream.py

### Call 11

Command:
    sed -i '' 's|-e "s#$P#PLUGIN#g" $S/out/raw|-e "s#$P#PLUGIN#g" -e "s/\\"checked\\": \\"[^\\"]*\\"/\\"checked\\": X/" $S/out/raw|' /tmp/beh312/e2e.sh && sh /tmp/beh312/e2e.sh "$PWD"
Exit: 0
Output:
    cached 09 same
    cached 10 same
    cached 11 same
    cached 12 same
    cached 13 same
    cached 14 same
    inplace 01 same
    inplace 02 same
    inplace 03 same
    inplace 04 same
    inplace 05 same
    inplace 06 same
    inplace 07 same
    inplace 08 same
    inplace 09 same
    inplace 10 same
    inplace 11 same
    inplace 12 same
    inplace 13 same
    inplace 14 same

### Call 12

Command:
    uv run --group dev python -B /tmp/beh312/names.py "$PWD"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    references 744 unresolved 0

## Run 2

Session: 1cc5aaf4-34a9-491b-a714-11c551668c56
Task: mend

### Call 1

Command:
    ls -la /tmp/beh312/ 2>/dev/null; ls .sdlc/work/312-split-sdlc-py .sdlc/work/312-split-sdlc-py/build .sdlc/work/312-split-sdlc-py/reviews/round-1; git status --short | head -20; git log --oneline -8
Exit: 0
Output:
     M scripts/sdlc.py
     M tests/test_base_ci.py
     M tests/test_modules.py
     M tests/test_sdlc.py
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/312-split-sdlc-py/
    ?? scripts/ci_reading.py
    ?? scripts/updates.py
    ?? scripts/upstream.py
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    6e3ac724 A held build starts on its own once what it waits on lands
    bddbcc16 Close 307-retro-figure-gaps
    9f147511 The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads

### Call 2

Command:
    sh /tmp/beh312/e2e.sh "$PWD"
Exit: 0
Output:
    cached 09 same
    cached 10 same
    cached 11 same
    cached 12 same
    cached 13 same
    cached 14 same
    inplace 01 same
    inplace 02 same
    inplace 03 same
    inplace 04 same
    inplace 05 same
    inplace 06 same
    inplace 07 same
    inplace 08 same
    inplace 09 same
    inplace 10 same
    inplace 11 same
    inplace 12 same
    inplace 13 same
    inplace 14 same

### Call 3

Command:
    sh /tmp/beh312/own.sh "$PWD"
Exit: 0
Output:
    {
      "running": "1.13.0",
      "installed": null,
      "scope": null,
      "restart_first": null,
      "reason": "the plugin is read in place from a clone: its version is whatever the checkout holds"
    }
    $ sdlc.py update --hook
    $ sdlc.py upstream
    {
      "available": false,
      "why": "this is the plugin's own repo: file the bug here, with /sdlc:bug",
      "own_repo": true,
      "repo": "faeldon/sdlc",
      "login": null,
      "input": "/private/tmp/beh312/clone/.git/sdlc-upstream-input.md",
      "new_issue_url": "https://github.com/faeldon/sdlc/issues/new"
    }
    --- diff old new
    no difference

### Call 4

Command:
    uv run --group dev python -B /tmp/beh312/names.py "$PWD"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    references 744 unresolved 0

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_base_ci.py tests/test_update.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..............................................................           [100%]
    62 passed in 10.59s

### Call 6

Command:
    wc -l /tmp/beh312/old/scripts/sdlc.py scripts/sdlc.py
Exit: 0
Output:
       12631 /tmp/beh312/old/scripts/sdlc.py
       11889 scripts/sdlc.py
       24520 total

### Call 7

Command:
    git status --porcelain
Exit: 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M scripts/sdlc.py
     M tests/test_base_ci.py
     M tests/test_modules.py
     M tests/test_sdlc.py
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/312-split-sdlc-py/
    ?? scripts/ci_reading.py
    ?? scripts/updates.py
    ?? scripts/upstream.py

### Call 8

Command:
    git diff --numstat b7b6a5cc
Exit: 0
Output:
    9	7	AGENTS.md
    3	0	docs/CONTRIBUTING.md
    65	807	scripts/sdlc.py
    28	24	tests/test_base_ci.py
    155	1	tests/test_modules.py
    24	1	tests/test_sdlc.py
    30	27	tests/test_update.py
    58	48	tests/test_upstream.py
    11	0	tests/test_windows.py
    3	0	tests/test_work_folder.py

