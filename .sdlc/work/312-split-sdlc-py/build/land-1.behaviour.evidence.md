# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6bfdcfad-aad6-4c38-b0ec-ecc57cc83d21
Task: land-review

### Call 1

Command:
    ls .sdlc/work/312-split-sdlc-py .sdlc/work/312-split-sdlc-py/build .sdlc/work/312-split-sdlc-py/reviews/* && git log --oneline -5 && git status --short && git diff --stat 9397daea90d59ffe4ddc2407bd6e30a265a8ffa6...HEAD
Exit: 0
Output:
     .../312-split-sdlc-py/runs/reviewer-test.sessions  |    2 +
     .sdlc/work/312-split-sdlc-py/runs/spec-draft.md    |  168 ++
     .../work/312-split-sdlc-py/runs/spec-questions.md  |   12 +
     .../312-split-sdlc-py/runs/spec-writer.sessions    |    1 +
     .sdlc/work/312-split-sdlc-py/runs/step.md          |    6 +
     .sdlc/work/312-split-sdlc-py/spec.md               |  168 ++
     AGENTS.md                                          |   16 +-
     docs/CONTRIBUTING.md                               |    3 +
     scripts/ci_reading.py                              |  142 ++
     scripts/sdlc.py                                    |  872 +---------
     scripts/updates.py                                 |  267 +++
     scripts/upstream.py                                |  500 ++++++
     tests/test_base_ci.py                              |   52 +-
     tests/test_modules.py                              |  156 +-
     tests/test_sdlc.py                                 |   25 +-
     tests/test_update.py                               |   57 +-
     tests/test_upstream.py                             |  106 +-
     tests/test_windows.py                              |   11 +
     tests/test_work_folder.py                          |    3 +
     57 files changed, 5067 insertions(+), 915 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; ls .sdlc/work/312-split-sdlc-py/decisions.md; cat .sdlc/work/312-split-sdlc-py/reviews/round-2/behaviour.md
Exit: 0
Output:
    **What I ran again**
    - The rework changed no code, test or doc. The file hashes in `build/round-1.files` and `build/round-2.files` are the same, and the round 2 gate record is green.
    - In this repo, `update --installed` still gives the in-place reason, and `upstream` still reports `own_repo: true`.
    - I did not rerun round 1's base-against-build comparison in a scratch host, because the code it compared is unchanged.

    **checks.md (read, not run)**
    - **"sdlc.py is at least 600 lines smaller (R13)":** I expect it to pass. Against the merge base `b7b6a5cc`, `scripts/sdlc.py` has 65 lines added and 807 deleted, 742 net. That matches `notes.md`. With no diff, the new form would exit 1, as
    - **"Nothing outside the scripts, the tests and the two docs changed (R14)":** I expect it to pass. The changed paths are `AGENTS.md`, `docs/CONTRIBUTING.md`, `scripts/sdlc.py`, the three new modules, seven test files and the change folder.

    **For the landing**
    - `main` has moved past this branch's base. Its newer edits to `scripts/sdlc.py`, `scripts/closing.py` and `scripts/board.py` are in the gate-slot and lock code, not in the three blocks that moved. I did not run the change on top of the new

    ## Evidence

    $ uv run --quiet --script scripts/sdlc.py update --installed
    $ uv run --quiet --script scripts/sdlc.py upstream
    $ git diff --numstat b7b6a5cc
    $ git status --porcelain
    $ git diff -U1 b7b6a5cc main -- scripts/sdlc.py scripts/closing.py scripts/board.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; cat .sdlc/work/312-split-sdlc-py/reviews/round-1/behaviour.md; cat .sdlc/work/312-split-sdlc-py/findings.md .sdlc/work/312-split-sdlc-py/notes.md; git diff --numstat 9397daea90d59ffe4ddc2407bd6e30a265a8ffa6...HEAD -- scripts tests AGENTS.md docs; git merge-base HEAD main
Exit: 0
Output:
      `sed` doesn't read them, so the R7 pipeline printed every line. Run with the same patterns
      written for either `sed` (`sdlc\.(updates|ci_reading|upstream)([.,])` → `sdlc\2`, the `,` for
      the monkeypatch target the spec allows, and `[[:space:]]`, `[[:alnum:]_]`), each printed nothing.
      R8's tip is the working tree here, since the change is uncommitted.

    - [x] The spec's Verification pipelines could be written for BSD `sed` too. → dropped: it concerns only this change's one-off verification commands, which were run in a form that works on macOS (recorded in `notes.md`), and no later change
    9	7	AGENTS.md
    3	0	docs/CONTRIBUTING.md
    142	0	scripts/ci_reading.py
    65	807	scripts/sdlc.py
    267	0	scripts/updates.py
    500	0	scripts/upstream.py
    28	24	tests/test_base_ci.py
    155	1	tests/test_modules.py
    24	1	tests/test_sdlc.py
    30	27	tests/test_update.py
    58	48	tests/test_upstream.py
    11	0	tests/test_windows.py
    3	0	tests/test_work_folder.py
    9397daea90d59ffe4ddc2407bd6e30a265a8ffa6

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; cat > /dev/null <<'X'
    X
    python3 - <<'EOF'
    import ast,re,glob
    def defs(p):
        t=ast.parse(open(p).read()); s=set()
        for n in t.body:
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)): s.add(n.name)
            elif isinstance(n,ast.Assign):
                for tg in n.targets:
                    if isinstance(tg,ast.Name): s.add(tg.id)
            elif isinstance(n,ast.AnnAssign) and isinstance(n.target,ast.Name): s.add(n.target.id)
            elif isinstance(n,(ast.Import,ast.ImportFrom)):
                for a in n.names: s.add((a.asname or a.name).split('.')[0])
        return s
    core=defs('scripts/sdlc.py')
    mods={m:defs(f'scripts/{m}.py')-{'sdlc'} for m in ['updates','ci_reading','upstream']}
    bad=[]
    for p in glob.glob('scripts/*.py')+glob.glob('scripts/trackers/*.py')+glob.glob('plugins/factory/scripts/*.py')+glob.glob('tests/*.py'):
        for n in ast.walk(ast.parse(open(p).read())):
            if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.value.id=='sdlc' and p.startswith('scripts'):
                if n.attr not in core: bad.append((p,n.lineno,n.attr))
            # sdlc.<mod>.<name>
            if isinstance(n,ast.Attribute):
                v=n.value
                vn=v.attr if isinstance(v,ast.Attribute) else v.id if isinstance(v,ast.Name) else None
                if vn in mods and p!=f'scripts/{vn}.py' and n.attr not in mods[vn] and not n.attr.startswith('__'): bad.append((p,n.lineno,vn+'.'+n.attr))
    for p in ['scripts/sdlc.py','scripts/updates.py','scripts/ci_reading.py','scripts/upstream.py']:
        own=defs(p)
        import builtins
        t=ast.parse(open(p).read())
        others=set().union(*[v for k,v in mods.items() if f'scripts/{k}.py'!=p]) | (core if p!='scripts/sdlc.py' else set())
        local=set()
        for n in ast.walk(t):
            if isinstance(n,ast.Name) and not isinstance(n.ctx,ast.Load): local.add(n.id)
            if isinstance(n,ast.arg): local.add(n.arg)
        for n in ast.walk(t):
            if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load) and n.id in others and n.id not in own and n.id not in local and not hasattr(builtins,n.id):
                bad.append((p,n.lineno,'bare '+n.id))
    print(bad)
    EOF
    uv run --group dev ruff check scripts
Exit: 0
Output:
    [('tests/test_modules.py', 709, 'updates.sdlc'), ('tests/test_modules.py', 710, 'ci_reading.sdlc'), ('tests/test_modules.py', 711, 'upstream.sdlc'), ('tests/test_modules.py', 1574, 'updates.index')]
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; cat scripts/updates.py; sed -n 1,500p scripts/upstream.py; cat scripts/ci_reading.py; grep -n "def parse_installs" -A45 scripts/sdlc.py; grep -n "def cli_upstream\|def cli_update" -B6 -A25 scripts/sdlc.py; grep -n "def ci\b\|def ci(" -A40 scripts/trackers/github.py; cat .claude-plugin/plugin.json
Exit: 0
Output:
    `claude plugin list --json`, at most once in `UPDATE_EVERY` seconds, a day: the answer is cached in
    `sdlc-update.json` in the git common dir (`UPDATE_CACHE`), state like the main lock, never in a
    tree, and a failure is cached too, as `latest: null` with its reason, so it is retried tomorrow,
    not at every session. `status` reads only that cache (`update_nudge()`) and runs nothing. A plugin
    read in place from a clone (its root has `.git`, `sdlc.in_place()`) is never told to update, and is
    never checked. `update --installed` (`installed_check()`) is setup's restart check: no network, no
    cache. With no flag, `update_report()` is `/sdlc:update`'s JSON, the steps in the order they run.

    The readers of the plugin's installs (`release_source()`, `in_place()`, `plugin_installs()`, the
    one reader of `claude plugin list`, `most_specific()`) stay in `sdlc.py`, since `retro.py` and
    `upstream.py` read them too, as does `_checked_now()`, which the CI cache shares.

    `sdlc.py` loads this file by path, as it loads `closing.py`, and binds `sdlc` here to a live view
    of its own names right after: every name this code shares with the rest of the script
    (`_ledger_dir`, `plugin_version`, `_older`, the install readers …) is read as `sdlc.<name>` when it
    runs, so a test's stand-in on the loaded `sdlc` module reaches it. `sdlc.py` calls this file's
    names as `updates.<name>` (`status` reads `update_nudge()`, `cli_update` runs `cmd_update()`), and
    the tests as `sdlc.updates.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated
    ...
    </persisted-output>

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; S=$(mktemp -d /tmp/beh312l.XXXXXX); echo $S; git show 9397daea:scripts/sdlc.py > $S/base_sdlc.py
    cat > $S/same.py <<'EOF'
    import ast,sys
    S=sys.argv[1]
    class Strip(ast.NodeTransformer):
        def visit_Attribute(s,n):
            s.generic_visit(n)
            if isinstance(n.value,ast.Name) and n.value.id in('sdlc','updates','ci_reading','upstream','closing') and not (n.value.id=='upstream' and n.attr in ('get','items')):
                return ast.Name(n.attr,n.ctx)
            return n
    def items(p):
        out={}
        for n in ast.parse(open(p).read()).body:
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)): k=n.name
            elif isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name): k=n.targets[0].id
            else: continue
            out[k]=ast.dump(Strip().visit(n))
        return out
    base=items(S+'/base_sdlc.py'); new={}
    for p in ['sdlc','updates','ci_reading','upstream']:
        for k,v in items(f'scripts/{p}.py').items():
            if k=='sdlc': continue
            new.setdefault(k,[]).append((p,v))
    print('missing',[k for k in base if k not in new])
    print('added',[k for k in new if k not in base])
    print('differs',[(k,new[k][0][0]) for k in base if k in new and new[k][0][1]!=base[k]])
    print('dupes',[k for k,v in new.items() if len(v)>1])
    EOF
    python3 $S/same.py $S
Exit: 0
Output:
    /tmp/beh312l.kmXiip
    missing []
    added ['_load_updates', 'updates', '_load_ci_reading', 'ci_reading', '_load_upstream', 'upstream']
    differs [('UPSTREAM_COMMON', 'upstream'), ('host_specifics', 'upstream')]
    dupes []

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; grep -n "def parse_installs" -A40 scripts/sdlc.py; grep -n "def cli_upstream" -B8 -A20 scripts/sdlc.py; grep -n "def ci\b\|def ci(\|def file\|def search\|def create\|def _gh\|def find\|def available\|def check" -A22 scripts/trackers/github.py | head -150; grep -n repository .claude-plugin/plugin.json
Exit: 0
Output:
    453-            "issue", "create", "--repo", repo, "--title", title, "--body-file", "-", stdin=body
    454-        )
    455-        url = _url(made)
    456-        try:
    457-            return int(url.rstrip("/").rsplit("/", 1)[1]), url, None
    458-        except (IndexError, ValueError):
    459-            why = made.stderr.strip() or made.stdout.strip() or f"gh exited {made.returncode}"
    460-            return None, url, f"gh issue create failed: {why}"
    461-
    462-    def titles(self, numbers: list[int]) -> list[dict]:
    463-        """Each issue's number, title, state and URL, or its `error` when it can't be read."""
    464-        out = []
    465-        for n in numbers:
    466-            seen = self._view(str(n), "number,title,state,url")
    467-            out.append(seen if seen else {"number": n, "error": f"gh issue view failed on #{n}"})
    468-        return out
    469-
    470-    @staticmethod
    471-    def _parent_of(issue: dict) -> int | None:
    13:  "repository": "https://github.com/faeldon/sdlc",

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; sed -n 60,500p scripts/upstream.py
Exit: 0
Output:
            if had.get("state") == "filed":
                return {"filed": had.get("number"), "url": had.get("url"), "already": True}, 0
            found = None
            if had.get("state") == "sending":
                found, why = github.find_issue(had.get("repo") or repo, f"{UPSTREAM_MARKER}{key} -->")
                if why:
                    return {"refusals": [f"couldn't tell whether a stopped send filed it: {why}"]}, 1
            if found:
                number, url = found["number"], found["url"]
            else:
                record[key] = {"repo": repo, "state": "sending"}
                _write_upstream_record(root, record)
                number, url, why = github.file_issue(repo, shown["title"], shown["body"])
                if why:
                    return {"refusals": [why]}, 1
            record[key] = {"repo": repo, "state": "filed", "number": number, "url": url}
            _write_upstream_record(root, record)
        with suppress(OSError):
            _upstream_path(root, UPSTREAM_INPUT).unlink()
        return {"filed": number, "url": url, "already": False}, 0

### Call 9

Command:
    cat > /tmp/beh312l.kmXiip/e2e.sh <<'EOF'
    # usage: sh e2e.sh <worktree>  — old (9397daea) vs new (HEAD), same scratch host, fake gh/claude
    set -eu
    WT=$1; S=$(cd "$(dirname "$0")" && pwd -P)
    R=$(mktemp -d "$S/run.XXXXXX"); mkdir "$R/bin" "$R/old" "$R/new"
    git -C "$WT" archive 9397daea | tar -x -C "$R/old"
    git -C "$WT" archive HEAD | tar -x -C "$R/new"
    cat > "$R/bin/gh" <<'G'
    #!/bin/sh
    echo "$*" >> "$GHLOG"
    case "$1 $2" in
     "run list") echo '[{"name":"check","status":"completed","conclusion":"failure","url":"https://example.test/run/1","workflowName":"check"}]';;
     "api user") echo someone;;
     "auth status") echo "Logged in";;
     "issue list") echo '[]';;
     "issue create") cat >> "$GHLOG"; echo https://github.com/faeldon/sdlc/issues/7;;
     *) echo '[]';;
    esac
    G
    cat > "$R/bin/claude" <<'C'
    #!/bin/sh
    case "$1" in
     --version) echo "9.9.9";;
     *) echo '[{"id":"sdlc@sdlc","scope":"user","version":"0.0.1"}]';;
    esac
    C
    chmod +x "$R/bin/gh" "$R/bin/claude"
    git init -q --bare "$R/rel.git"
    git init -q -b main "$R/seed"
    git -C "$R/seed" -c user.name=t -c user.email=t@example.test commit -q --allow-empty -m s
    git -C "$R/seed" tag v99.0.0
    git -C "$R/seed" push -q "$R/rel.git" main v99.0.0
    printf '[url "%s"]\n\tinsteadOf = https://github.com/faeldon/sdlc\n[user]\n\tname = Some Person\n\temail = person@example.test\n' "$R/rel.git" > "$R/gitconfig"
    export GIT_CONFIG_GLOBAL="$R/gitconfig" GIT_CONFIG_NOSYSTEM=1
    git init -q -b main "$R/hostrepo"
    mkdir -p "$R/hostrepo/.sdlc"
    printf '[archive]\ntarget = "github"\n' > "$R/hostrepo/.sdlc/config.toml"
    git -C "$R/hostrepo" add -A
    GIT_AUTHOR_DATE=2026-01-01T00:00:00Z GIT_COMMITTER_DATE=2026-01-01T00:00:00Z git -C "$R/hostrepo" commit -q -m init
    git -C "$R/hostrepo" remote add origin https://github.com/acme/hostrepo.git
    export PATH="$R/bin:$PATH"
    unset VIRTUAL_ENV
    for v in old new; do
      rm -f "$R"/hostrepo/.git/sdlc-*
      export GHLOG="$R/$v.gh"; : > "$GHLOG"
      run() { echo "== $*"; set +e; (cd "$R/hostrepo" && uv run --quiet --script "$R/$v/scripts/sdlc.py" "$@" 2>&1); echo "exit $?"; set -e; }
      {
        run update --hook
        run status
        run status --json
        run update
        run update --installed
        run upstream
        run upstream --render
        printf '## Title\nstatus fails on main in hostrepo\n## What happens\nSome Person saw /tmp/x/y and @someone on main, see #4 and acme/hostrepo\n## Command\nsdlc.py status\n## Output\nboom\n## Secret\nno\n' > "$R/hostrepo/.git/sdlc-upstream-input.md"
        run upstream --render
        run upstream --send
        run upstream --send --key bad
        key=$(cd "$R/hostrepo" && uv run --quiet --script "$R/$v/scripts/sdlc.py" upstream --render | sed -n 's/.*"key": "\([0-9a-f]*\)".*/\1/p')
        run upstream --send --key "$key"
        printf '## Title\nstatus fails on main in hostrepo\n## What happens\nSome Person saw /tmp/x/y and @someone on main, see #4 and acme/hostrepo\n## Command\nsdlc.py status\n## Output\nboom\n## Secret\nno\n' > "$R/hostrepo/.git/sdlc-upstream-input.md"
        run upstream --send --key "$key"
        echo "== state files"
        for f in "$R"/hostrepo/.git/sdlc-*; do echo "-- ${f##*/}"; cat "$f" 2>/dev/null || true; done
        echo "== gh calls"; cat "$GHLOG"
      } | sed -e "s#$R/$v/#<plugin>/#g" -e "s#$R/$v#<plugin>#g" -E -e 's/20[0-9]{2}-[0-9]{2}-[0-9]{2}T[0-9:.+Z-]+/<time>/g' -e 's/("checked": )[0-9.]+/\1<n>/g' > "$R/$v.out"
    done
    echo "lines: $(wc -l < "$R/old.out") $(wc -l < "$R/new.out")"
    echo "run dir $R"
    diff "$R/old.out" "$R/new.out" && echo IDENTICAL
    echo ------; cat "$R/new.out"
    EOF
    sh /tmp/beh312l.kmXiip/e2e.sh <path-to-clone>/.claude/worktrees/312-split-sdlc-py
Exit: 0
Output:
    ### The command

    ```text
    sdlc.py status
    ```

    ```text
    boom
    ```

    ### Diagnostics

    - sdlc: 1.13.0 (user scope)
    - sdlc-factory: not installed
    - Claude Code: 9.9.9
    - OS: Darwin 25.6.0
    - uv: 0.13.5
    - Config keys set: archive.target
    auth token
    api user --jq .login

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; sed -n 25,142p scripts/ci_reading.py; grep -n "ci_reading\.\|def _checked_now" -B3 -A3 scripts/sdlc.py
Exit: 0
Output:
    9707-        question_rounds(review_rounds_of(root, path.name), found["entries"]),
    9708-        [d["id"] for d in factory_records.open_ledger(path)["assumed"]], changed,
    9709-    )  # fmt: skip
    --
    11104-    return max(here, key=rank)
    11105-
    11106-
    11107:def _checked_now() -> str:
    11108-    """The time a cache is written, as the update and CI caches' `checked` hold it: UTC, to the
    11109-    second, with its offset, which `datetime.fromisoformat()` reads back."""
    11110-    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    --
    11749-    if not a["trunk"]:
    11750-        a["problems"].append({"dir": "git.base", "detail": trunk_refusal(home, None)})
    11751-    # And a red CI on its tip, read through the tracker at most once in `CI_EVERY`.
    11752:    if ci := ci_reading.ci_problem(
    11753:        ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY), cfg["release"]["remote"]
    11754-    ):
    11755-        a["problems"].append(ci)
    11756-    # Here, not in `analyze()`: a stale base is a nudge, and `vet --strict` refuses on any problem.

### Call 11

Command:
    cd /tmp/beh312l.kmXiip && python3 - <<'EOF'
    p='e2e.sh'; s=open(p).read()
    s=s.replace('git -C "$R/hostrepo" remote add origin https://github.com/acme/hostrepo.git\n','git -C "$R/hostrepo" remote add origin https://github.com/acme/hostrepo.git\ngit -C "$R/hostrepo" update-ref refs/remotes/origin/main HEAD\n')
    open(p,'w').write(s)
    EOF
    sh /tmp/beh312l.kmXiip/e2e.sh <path-to-clone>/.claude/worktrees/312-split-sdlc-py > out2.txt; echo $?; grep -n "IDENTICAL\|CI is red\|sdlc-ci\|run list\|^lines" out2.txt
Exit: 0
Output:
    0
    1:lines:      208      208
    3:IDENTICAL
    130:-- sdlc-ci.json
    180:run list --commit 190d0d8e1bc68941d1bf3f72868f058aac90c2b7 --branch main --json databaseId,workflowName,status,conclusion,url,headSha --limit 50
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/312-split-sdlc-py

### Call 12

Command:
    sed -n 125,150p /tmp/beh312l.kmXiip/out2.txt; sed -n 130,175p <path-to-clone>/.claude/worktrees/312-split-sdlc-py/scripts/trackers/github.py
Exit: 0
Output:
            up as the edit that needed it."""
            for name in sorted(names):
                group = name.split(":", 1)[0]
                args = ["label", "create", name, "--color", COLOURS.get(group, "EDEDED")]
                what = DESCRIPTION if name == ARCHIVE_LABEL else f"sdlc {group}"
                args += ["--description", what]
                self._gh(*args)

        def _view(
            self, ref: str, fields: str = "number,url,state,title,body,comments,labels"
        ) -> dict | None:
            seen = self._gh("issue", "view", ref, "--json", fields)
            try:
                return json.loads(seen.stdout) if seen.returncode == 0 else None
            except json.JSONDecodeError:
                return None

        @staticmethod
        def _labelled(issue: dict, name: str = ARCHIVE_LABEL) -> bool:
            return name in {lb.get("name") for lb in issue.get("labels") or []}

### Call 13

Command:
    cd /tmp/beh312l.kmXiip && python3 - <<'EOF'
    p='e2e.sh'; s=open(p).read()
    old=''' "run list") echo '[{"name":"check","status":"completed","conclusion":"failure","url":"https://example.test/run/1","workflowName":"check"}]';;'''
    new=''' "run list") printf '[{"status":"completed","conclusion":"failure","url":"https://example.test/run/1","workflowName":"check","headSha":"%s"}]\\n' "$4";;'''
    assert old in s
    open(p,'w').write(s.replace(old,new))
    EOF
    sh /tmp/beh312l.kmXiip/e2e.sh <path-to-clone>/.claude/worktrees/312-split-sdlc-py > out3.txt; echo $?; grep -n -A8 "IDENTICAL\|CI is red\|sdlc-ci\|^lines" out3.txt | head -60
Exit: 0
Output:
    26:    ⚠  origin/main: CI is red at 190d0d8 (check): https://example.test/run/1
    27-
    28-■ Needs you: 0
    29-    nothing
    30-exit 0
    31-== status --json
    32-{"next_up": {"items": [], "warnings": [], "seeds": {}}, "direction": {"goals": [], "milestones": [], "problems": []}, "outcomes": null}
    33-exit 0
    34-== update
    --
    130:-- sdlc-ci.json
    131-{
    132-  "branch": "main",
    133-  "sha": "190d0d8e1bc68941d1bf3f72868f058aac90c2b7",
    134-  "checked": "<time>",
    135-  "reading": {
    136-    "state": "red",
    137-    "runs": [
    138-      {
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/312-split-sdlc-py

### Call 14

Command:
    sh /tmp/beh312l.kmXiip/e2e.sh <<<'' /dev/null >/dev/null 2>&1; true
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    sh /tmp/beh312l.kmXiip/e2e.sh <path-to-clone>/.claude/worktrees/312-split-sdlc-py
Exit: 0
Output:
    ### The command

    ```text
    sdlc.py status
    ```

    ```text
    boom
    ```

    ### Diagnostics

    - sdlc: 1.13.0 (user scope)
    - sdlc-factory: not installed
    - Claude Code: 9.9.9
    - OS: Darwin 25.6.0
    - uv: 0.13.5
    - Config keys set: archive.target
    auth token
    api user --jq .login

### Call 16

Command:
    python3 /tmp/beh312l.kmXiip/same.py /tmp/beh312l.kmXiip
Exit: 0
Output:
    missing []
    added ['_load_updates', 'updates', '_load_ci_reading', 'ci_reading', '_load_upstream', 'upstream']
    differs [('UPSTREAM_COMMON', 'upstream'), ('host_specifics', 'upstream')]
    dupes []

### Call 17

Command:
    uv run --quiet --script scripts/sdlc.py update --installed
Exit: 0
Output:
    {
      "running": "1.13.0",
      "installed": null,
      "scope": null,
      "restart_first": null,
      "reason": "the plugin is read in place from a clone: its version is whatever the checkout holds"
    }

### Call 18

Command:
    uv run --quiet --script scripts/sdlc.py upstream
Exit: 0
Output:
    {
      "available": false,
      "why": "this is the plugin's own repo: file the bug here, with /sdlc:bug",
      "own_repo": true,
      "repo": "faeldon/sdlc",
      "login": null,
      "input": "<path-to-clone>/.git/sdlc-upstream-input.md",
      "new_issue_url": "https://github.com/faeldon/sdlc/issues/new"
    }

### Call 19

Command:
    git diff --numstat 9397daea90d59ffe4ddc2407bd6e30a265a8ffa6 HEAD
Exit: 0
Output:
    2	0	.sdlc/work/312-split-sdlc-py/runs/reviewer-docs.sessions
    2	0	.sdlc/work/312-split-sdlc-py/runs/reviewer-test.sessions
    168	0	.sdlc/work/312-split-sdlc-py/runs/spec-draft.md
    12	0	.sdlc/work/312-split-sdlc-py/runs/spec-questions.md
    1	0	.sdlc/work/312-split-sdlc-py/runs/spec-writer.sessions
    6	0	.sdlc/work/312-split-sdlc-py/runs/step.md
    168	0	.sdlc/work/312-split-sdlc-py/spec.md
    9	7	AGENTS.md
    3	0	docs/CONTRIBUTING.md
    142	0	scripts/ci_reading.py
    65	807	scripts/sdlc.py
    267	0	scripts/updates.py
    500	0	scripts/upstream.py
    28	24	tests/test_base_ci.py
    155	1	tests/test_modules.py
    24	1	tests/test_sdlc.py
    30	27	tests/test_update.py
    58	48	tests/test_upstream.py
    11	0	tests/test_windows.py
    3	0	tests/test_work_folder.py

