# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 73fe4732-464a-4185-9990-b2aa49952ce6
Task: review

### Call 1

Command:
    ls -R .sdlc/work/295-docs-and-style-paydown && git status --short && git log --oneline -5 && git diff HEAD --stat && git merge-base HEAD main
Exit: 0
Output:
     docs/CONTRIBUTING.md                         |  16 +-
     docs/REFERENCE.md                            |  79 ++--
     plugins/factory/README.md                    |  14 +-
     plugins/factory/agents/approver.md           |  27 +-
     plugins/factory/agents/arbiter.md            |  13 +-
     plugins/factory/agents/builder.md            |  27 +-
     plugins/factory/agents/reviewer-behaviour.md |  22 +-
     plugins/factory/agents/reviewer-security.md  |  13 +-
     plugins/factory/agents/reviewer-test.md      |   8 +-
     plugins/factory/agents/reviewer-ui.md        |   9 +-
     plugins/factory/agents/spec-writer.md        |   8 +-
     plugins/factory/skills/build/SKILL.md        |   3 +
     plugins/factory/skills/land/SKILL.md         |   6 +-
     scripts/indicators.py                        |  11 +-
     scripts/sdlc.py                              |   5 +
     skills/intent/batch.md                       |  21 +-
     tests/test_autopilot.py                      | 595 +++++++++++++++++++--------
     tests/test_train.py                          | 377 +++++++++++------
     19 files changed, 842 insertions(+), 423 deletions(-)
    816bcd7a8586632cabcc911ec12fbda40047577a

### Call 2

Command:
    git diff HEAD -- AGENTS.md docs plugins scripts skills
Exit: 0
Output:
    -`setup` case's fixture must stay complete (`test_the_set_up_fixture_is_complete`). A nudge in
    -`status` is never a problem: `vet --strict` refuses. REFERENCE.md, *After an update*;
    -`cmd_record()`, `cmd_readiness()`.
    +same change. `git.attribution` has no default on purpose: unset is a question setup asks.
    +`readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
    +true skips a host's setup without a word. The `setup` case's fixture must stay complete
    +(`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a problem: `vet --strict`
    +refuses. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.

     **Updates: `cmd_update()` and the one hook.** The plugin's only hook, `hooks/hooks.json`, runs
     `sdlc.py update --hook` at a session's `startup` (`test_sdlc_loads_nothing_from_plugins` pins it
    diff --git a/docs/CONTRIBUTING.md b/docs/CONTRIBUTING.md
    index cd40c187..1d52d032 100644
    --- a/docs/CONTRIBUTING.md
    +++ b/docs/CONTRIBUTING.md
    @@ -58,16 +58,20 @@ the version moves only at a release. A config key's rename lives in `scripts/sdl
     `RETIRED_KEYS` entry, so it needs setup too, which reports it as breaking.

    ...
    </persisted-output>

### Call 3

Command:
    grep -nE '2026-(11-19-2[78]|11-20-(12|52|57)|11-21-(3|4|9|16|44|52)|11-22-(22|27|30)|12-05-1|12-07-22)\b' .sdlc/work/inbox.md
Exit: 0
Output:
    108:## [2026-11-19-27] [idea] Rewrap the remaining factory agents' prose lines past 100 columns
    115:## [2026-11-19-28] [nit] the round-file sentence ("and `factory.py` writes it to `.sdlc/work/NNN-slug/reviews/round-N/test.md`…") is 105 columns, the same shape -81 fixed in `reviewer-code.md` and `reviewer-ux.md`; its "Under a decision
    132:## [2026-11-20-12] [nit] the edited line is now about 110 characters, while its neighbours wrap near 100.
    179:## [2026-11-20-52] [nit] `_names()` is the one place a string-to-path match is decided, and its docstring wraps mid-sentence and is hard to read.
    196:## [2026-11-20-57] [nit] the line `restored \`no register entry added in the window\`.
    206:## [2026-11-21-3] [nit] the register paragraph now has a line well over 100 characters, because "Each line's command is `/sdlc:intent <id>`." was glued onto the end of the new clause.
    216:## [2026-11-21-4] [nit] the two lines edited for `origin:` run past the file's wrapping width.
    234:## [2026-11-21-9] [nit] `update_line`'s first form ("this session runs X") also fires when the install is already updated and only the restart is missing.
    244:## [2026-11-21-16] [nit] the reflowed *Setup* paragraph leaves a short line, "same change.
    289:## [2026-11-21-44] [nit] the `# fmt: skip` on the parametrize decorator exists only to keep the table on one line; a plain `ids=` list would format normally
    313:## [2026-11-21-52] [nit] many `# fmt: skip` pragmas keep dense literals unformatted
    340:## [2026-11-22-22] [nit] the line "holder is `unknown`, and an `UNTIL` that won't read is noted and ignored.
    363:## [2026-11-22-27] [nit] the reflowed sentence leaves one line well past the 100-column wrap the rest of the paragraph keeps ("outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check` excludes or th
    373:## [2026-11-22-30] [nit] the `kind != "nit" and (by or is_building(e))` branch is correct.
    538:## [2026-12-05-1] [nit] the pin also closes a hole: before it, a change could edit its own `preflight`/`ship` and so ease its own landing's signals.
    731:## [2026-12-07-22] [bug] The build skill's gate step doesn't say to run it in the background

### Call 4

Command:
    sed -n '100,385p;535,545p;728,745p' .sdlc/work/inbox.md
Exit: 0
Output:
    Paths: docs/CONTRIBUTING.md
    Cost: S
    Value: med
    Theme: factory
    Raised by the person, 2026-12-07.

    ## [2026-12-07-22] [bug] The build skill's gate step doesn't say to run it in the background

    Reported by a host's supervisor session: following `plugins/factory/skills/build/SKILL.md`
    literally, it ran `factory.py gate <NNN>` in the foreground, and the host's check (about 217
    seconds) blocked the person's session for three and a half minutes. The skill says the supervisor
    never waits on an agent, and names `run_in_background` for every `factory.py agent` call and for
    `park --wait`, but its `gate` step gives the bare command, and nothing makes it run in the
    background. Fix: say `run_in_background` on the `gate` step and on any other multi-minute script
    step (`cases`, `accept`), then read the JSON when it exits, as `agent` does; or make the gate a
    step that can't be run blocking by a literal reading.
    Origin: host
    Theme: factory
    Severity: low
    Paths: plugins/factory/skills/build/SKILL.md

### Call 5

Command:
    grep -nE 'run_in_background|factory\.py (gate|cases|accept|check|train|fresh|open-seed|resolve|park|land|shots)|sdlc\.py accept| accept <' plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:28:one before it in the batch's order (`factory.py resolve --onto`, its own rebase), the base
    plugins/factory/skills/land/SKILL.md:31:`factory.py train` reads the train's state (in the git common dir, never in a tree) and names
    plugins/factory/skills/land/SKILL.md:32:each next step; after the yes, `factory.py train --run` takes those steps itself, in order, and
    plugins/factory/skills/land/SKILL.md:50:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train && \
    plugins/factory/skills/land/SKILL.md:51:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…>
    plugins/factory/skills/land/SKILL.md:104:`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`. It writes the
    plugins/factory/skills/land/SKILL.md:107:shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
    plugins/factory/skills/land/SKILL.md:109:behind its own prompt: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
    plugins/factory/skills/land/SKILL.md:169:- for a change with `checks`, its acceptance checks, through `sdlc.py accept`, the attempt
    plugins/factory/skills/land/SKILL.md:171:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
    plugins/factory/skills/land/SKILL.md:175:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`
    plugins/factory/skills/land/SKILL.md:177:Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
    plugins/factory/skills/land/SKILL.md:200:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
    plugins/factory/skills/land/SKILL.md:203:And start the loop with the Bash tool's `run_in_background`:
    plugins/factory/skills/land/SKILL.md:206:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --run
    plugins/factory/skills/land/SKILL.md:319:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
    plugins/factory/skills/land/SKILL.md:328:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --stop
    plugins/factory/skills/land/SKILL.md:343:  a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
    plugins/factory/skills/land/SKILL.md:348:Then `train --run` with `run_in_background`, as above.
    plugins/factory/skills/land/SKILL.md:366:  `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of

### Call 6

Command:
    cat > "${TMPDIR:-/tmp}/behaviour295.py" <<'EOF'
    import ast, pathlib, subprocess

    def old(p):
        return subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True, text=True, encoding="utf-8", check=True).stdout

    names = subprocess.run(["git", "diff", "--name-only", "HEAD"], capture_output=True, text=True, encoding="utf-8", check=True).stdout.split()
    for p in names:
        new = pathlib.Path(p).read_text(encoding="utf-8")
        was = old(p)
        if p.endswith(".py"):
            def norm(src):
                t = ast.parse(src)
                for n in ast.walk(t):
                    if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.Module, ast.AsyncFunctionDef)) and n.body:
                        b = n.body[0]
                        if isinstance(b, ast.Expr) and isinstance(b.value, ast.Constant) and isinstance(b.value.value, str):
                            b.value.value = "doc"
                return ast.dump(t)
            print(p, "ast-same-but-docstrings", norm(new) == norm(was))
        else:
            print(p, "words-same", new.split() == was.split())
        if p.endswith(".md"):
            before = set(was.split("\n"))
            for i, l in enumerate(new.split("\n"), 1):
                if len(l) > 100 and l not in before:
                    print("  new long line", p, i, len(l))
    EOF
    python3 -I "${TMPDIR:-/tmp}/behaviour295.py"; grep -n 'fmt: skip' tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    plugins/factory/agents/reviewer-behaviour.md words-same True
    plugins/factory/agents/reviewer-security.md words-same True
    plugins/factory/agents/reviewer-test.md words-same True
    plugins/factory/agents/reviewer-ui.md words-same True
    plugins/factory/agents/spec-writer.md words-same True
    plugins/factory/skills/build/SKILL.md words-same False
    plugins/factory/skills/land/SKILL.md words-same False
      new long line plugins/factory/skills/land/SKILL.md 108 123
      new long line plugins/factory/skills/land/SKILL.md 178 119
    scripts/indicators.py ast-same-but-docstrings True
    scripts/sdlc.py ast-same-but-docstrings True
    skills/intent/batch.md words-same True
    tests/test_autopilot.py ast-same-but-docstrings True
    tests/test_train.py ast-same-but-docstrings True
    tests/test_train.py:668:        ).returncode == 0, f"{tree.name}: outside its folder, its pre-train tree"  # fmt: skip
    tests/test_train.py:786:    ).returncode == 0, "its tree outside its folder is its pre-train commit's"  # fmt: skip
    tests/test_train.py:1758:    ).returncode == 0  # fmt: skip
    tests/test_autopilot.py:400:]  # fmt: skip
    tests/test_autopilot.py:2259:]  # fmt: skip
    tests/test_autopilot.py:2510:    }  # fmt: skip

### Call 7

Command:
    uv run --group dev pytest -q -n auto tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 98%]
    .........                                                                [100%]
    513 passed in 39.85s

### Call 8

Command:
    uv run --group dev pytest -q -n auto tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 22%]
    ........................................................................ [ 45%]
    ..........s............................................................. [ 67%]
    ........................................................................ [ 90%]
    ................................                                         [100%]
    319 passed, 1 skipped in 351.77s (0:05:51)

### Call 9

Command:
    grep -nE '^.{101,}' plugins/factory/agents/*.md; grep -nE 'def _run_setup|worktree_setup|timeout' plugins/factory/scripts/factory.py
Exit: 0
Output:
    8195:        worktree_setup=_base_setup(main),
    8417:    (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
    8468:    setup = out["worktree_setup"] = _base_setup(main)
    8541:    `entry.md` holds and the base branch's `commands.worktree_setup` included."""
    8551:            f"commands.worktree_setup changed since start showed it: run start {seed} again"
    8562:# How long `open-seed` waits on a host's `commands.worktree_setup` before reporting it timed out.
    8566:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    8567:    """Run the base branch's `commands.worktree_setup` once, from the main checkout, `{worktree}`
    8570:    timeout are the gate's. Its `command` as configured, `exit` (None when it timed out or
    8576:            stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT, env=child_env(),
    8631:    running no `new`, while a draft, the group or the base branch's `commands.worktree_setup`
    8761:        with socket.create_connection((host, port), timeout=1):
    8788:            proc.wait(timeout=STOP_GRACE)
    8795:        proc.wait(timeout=STOP_GRACE)
    8879:def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    8882:    after `proc` exited is never shot. A timeout is the server's own, never lost."""
    8883:    deadline = time.monotonic() + timeout
    8893:            return f"the dev server didn't answer on {port} in {timeout}s", False
    8942:        why, lost = _up(proc, host, port, ui["timeout"])
    8990:                        errors="replace", stdin=subprocess.DEVNULL, timeout=SHOT_TIMEOUT,

### Call 10

Command:
    grep -nE '^(SETUP_TIMEOUT|GATE_TIMEOUT) *=' plugins/factory/scripts/factory.py
Exit: 0
Output:
    381:GATE_TIMEOUT = 30 * 60
    8563:SETUP_TIMEOUT = 15 * 60

### Call 11

Command:
    python3 -I "${TMPDIR:-/tmp}/behaviour295.py"
Exit: 0
Output:
    docs/CONTRIBUTING.md words-same False
    docs/REFERENCE.md words-same True
    plugins/factory/README.md words-same True
    plugins/factory/agents/approver.md words-same True
    plugins/factory/agents/arbiter.md words-same True
    plugins/factory/agents/builder.md words-same True
    plugins/factory/agents/reviewer-behaviour.md words-same True
    plugins/factory/agents/reviewer-security.md words-same True
    plugins/factory/agents/reviewer-test.md words-same True
    plugins/factory/agents/reviewer-ui.md words-same True
    plugins/factory/agents/spec-writer.md words-same True
    plugins/factory/skills/build/SKILL.md words-same False
    plugins/factory/skills/land/SKILL.md words-same False
      new long line plugins/factory/skills/land/SKILL.md 108 123
      new long line plugins/factory/skills/land/SKILL.md 178 119
    scripts/indicators.py ast-same-but-docstrings True
    scripts/sdlc.py ast-same-but-docstrings True
    skills/intent/batch.md words-same True
    tests/test_autopilot.py ast-same-but-docstrings True
    tests/test_train.py ast-same-but-docstrings True

## Run 2

Session: 4bf860f5-038e-45c2-a4b4-2528a0c79fbf
Task: mend

### Call 1

Command:
    ls .sdlc/work/295-docs-and-style-paydown .sdlc/work/295-docs-and-style-paydown/build .sdlc/work/295-docs-and-style-paydown/reviews/round-1; git log --oneline -5; git status --short; git merge-base HEAD main
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/agents/reviewer-security.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/reviewer-ui.md
     M plugins/factory/agents/spec-writer.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/indicators.py
     M scripts/sdlc.py
     M skills/intent/batch.md
     M tests/test_autopilot.py
     M tests/test_train.py
    ?? .sdlc/work/295-docs-and-style-paydown/
    816bcd7a8586632cabcc911ec12fbda40047577a

### Call 2

Command:
    git diff
Exit: 0
Output:
    -`setup` case's fixture must stay complete (`test_the_set_up_fixture_is_complete`). A nudge in
    -`status` is never a problem: `vet --strict` refuses. REFERENCE.md, *After an update*;
    -`cmd_record()`, `cmd_readiness()`.
    +same change. `git.attribution` has no default on purpose: unset is a question setup asks.
    +`readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
    +true skips a host's setup without a word. The `setup` case's fixture must stay complete
    +(`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a problem: `vet --strict`
    +refuses. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.

     **Updates: `cmd_update()` and the one hook.** The plugin's only hook, `hooks/hooks.json`, runs
     `sdlc.py update --hook` at a session's `startup` (`test_sdlc_loads_nothing_from_plugins` pins it
    diff --git a/docs/CONTRIBUTING.md b/docs/CONTRIBUTING.md
    index cd40c187..1d52d032 100644
    --- a/docs/CONTRIBUTING.md
    +++ b/docs/CONTRIBUTING.md
    @@ -58,16 +58,20 @@ the version moves only at a release. A config key's rename lives in `scripts/sdl
     `RETIRED_KEYS` entry, so it needs setup too, which reports it as breaking.

    ...
    </persisted-output>

### Call 3

Command:
    git diff -- docs plugins/factory/skills plugins/factory/README.md skills scripts
Exit: 0
Output:
    +the person can answer goes in that intent's Open questions. Propose each group's `serves:` and
    +`origin:` lines as a single run does, from its entries first.

     ## Step 2

    @@ -42,10 +43,10 @@ Tier 2 leaves it for its spec to weigh. List no other nits; the batch took what
     ## Step 3

     Draft every intent in full, as a single run drafts one, and show them in `order`, a section a
    -change: its slug and tier, its `serves:`, `origin:`, `idea:`, `fixes:` (each bug), `closes:` (each entry's
    -`Issue:` numbers) and `depends_on:` lines, then its body. A `depends_on:` line shows the group it
    -waits on by slug, `depends_on: [landing-fixes]`, until Step 5 has its number. Leave out a group
    -`created` holds with `drafted` true, and say it was made by an earlier run; one with `drafted`
    +change: its slug and tier, its `serves:`, `origin:`, `idea:`, `fixes:` (each bug), `closes:` (each
    +entry's `Issue:` numbers) and `depends_on:` lines, then its body. A `depends_on:` line shows the
    +group it waits on by slug, `depends_on: [landing-fixes]`, until Step 5 has its number. Leave out a
    +group `created` holds with `drafted` true, and say it was made by an earlier run; one with `drafted`
     false is drafted and shown like the rest, its number already given.

     ## Step 4

### Call 4

Command:
    python3 -I -c '
    import subprocess, glob
    files = subprocess.run(["git","diff","--name-only"],capture_output=True,encoding="utf-8").stdout.split()
    for f in files:
        if not f.endswith(".md"): continue
        old = subprocess.run(["git","show","HEAD:"+f],capture_output=True,encoding="utf-8").stdout.split()
        new = open(f,encoding="utf-8").read().split()
        print(f, "same words" if old==new else "words differ")
    '
Exit: 0
Output:
    AGENTS.md same words
    docs/CONTRIBUTING.md words differ
    docs/REFERENCE.md same words
    plugins/factory/README.md same words
    plugins/factory/agents/approver.md same words
    plugins/factory/agents/arbiter.md same words
    plugins/factory/agents/builder.md same words
    plugins/factory/agents/reviewer-behaviour.md same words
    plugins/factory/agents/reviewer-security.md same words
    plugins/factory/agents/reviewer-test.md same words
    plugins/factory/agents/reviewer-ui.md same words
    plugins/factory/agents/spec-writer.md same words
    plugins/factory/skills/build/SKILL.md words differ
    plugins/factory/skills/land/SKILL.md words differ
    skills/intent/batch.md same words

### Call 5

Command:
    python3 -I -c '
    import ast, subprocess
    for f in ["scripts/sdlc.py","scripts/indicators.py","tests/test_train.py","tests/test_autopilot.py"]:
        old = subprocess.run(["git","show","HEAD:"+f],capture_output=True,encoding="utf-8").stdout
        new = open(f,encoding="utf-8").read()
        def norm(s):
            t = ast.parse(s)
            for n in ast.walk(t):
                if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.Module)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(n.body[0].value,ast.Constant):
                    n.body[0].value.value = ""
            return ast.dump(t)
        print(f, "same code" if norm(old)==norm(new) else "code differs")
    '
Exit: 0
Output:
    scripts/sdlc.py same code
    scripts/indicators.py same code
    tests/test_train.py same code
    tests/test_autopilot.py same code

### Call 6

Command:
    uv run --group dev pytest -q -n auto tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 98%]
    .........                                                                [100%]
    513 passed in 82.88s (0:01:22)

### Call 7

Command:
    uv run --group dev pytest -q -n auto tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 22%]
    ........................................................................ [ 45%]
    ............s........................................................... [ 67%]
    ........................................................................ [ 90%]
    ................................                                         [100%]
    319 passed, 1 skipped in 352.59s (0:05:52)

### Call 8

Command:
    grep -nE '^.{101,}' plugins/factory/agents/*.md; grep -nE 'def _run_setup|worktree_setup|timeout' plugins/factory/scripts/factory.py
Exit: 0
Output:
    8195:        worktree_setup=_base_setup(main),
    8417:    (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
    8468:    setup = out["worktree_setup"] = _base_setup(main)
    8541:    `entry.md` holds and the base branch's `commands.worktree_setup` included."""
    8551:            f"commands.worktree_setup changed since start showed it: run start {seed} again"
    8562:# How long `open-seed` waits on a host's `commands.worktree_setup` before reporting it timed out.
    8566:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    8567:    """Run the base branch's `commands.worktree_setup` once, from the main checkout, `{worktree}`
    8570:    timeout are the gate's. Its `command` as configured, `exit` (None when it timed out or
    8576:            stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT, env=child_env(),
    8631:    running no `new`, while a draft, the group or the base branch's `commands.worktree_setup`
    8761:        with socket.create_connection((host, port), timeout=1):
    8788:            proc.wait(timeout=STOP_GRACE)
    8795:        proc.wait(timeout=STOP_GRACE)
    8879:def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    8882:    after `proc` exited is never shot. A timeout is the server's own, never lost."""
    8883:    deadline = time.monotonic() + timeout
    8893:            return f"the dev server didn't answer on {port} in {timeout}s", False
    8942:        why, lost = _up(proc, host, port, ui["timeout"])
    8990:                        errors="replace", stdin=subprocess.DEVNULL, timeout=SHOT_TIMEOUT,

### Call 9

Command:
    grep -nE '^(SETUP_TIMEOUT|GATE_TIMEOUT) *=' plugins/factory/scripts/factory.py
Exit: 0
Output:
    381:GATE_TIMEOUT = 30 * 60
    8563:SETUP_TIMEOUT = 15 * 60

### Call 10

Command:
    grep -nE 'run_in_background|scripts/factory\.py (open-seed|gate|shots|shoot|fresh|check|cases|accept)|worktree_setup' plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    13:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed *)'
    14:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh *)'
    20:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate *)'
    45:by `factory.py agent` with `run_in_background`, which files the agent's reply in the change's
    168:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    360:`worktree_setup` command that runs on it, and a Tier 2's spec, then asks the same run:
    425:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    431:`commands.worktree_setup` when the question named it, once, from the main checkout, as
    492:`run_in_background`; when it exits, read its JSON (`to`, the file it wrote, or `problem`) and take
    540:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate <NNN>
    543:     The host's check can take minutes, so run it with `run_in_background`, as every `agent`
    551:     Start no agent and run no gate: wait for the retry, with `run_in_background`, then go back

### Call 11

Command:
    grep -c 'fmt: skip' tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    tests/test_autopilot.py:3
    tests/test_train.py:3

### Call 12

Command:
    grep -nE '^.{101,}' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    62:loop landing it now: say so, that `train --cancel` stops it after the step in flight, and stop. `land-check` lists the changes `ready` would, in its order (a change after what it
    71:they were `skipped`, and the `run`), `undone` (each unticked `notes.md` item, with the `seed` title, the
    81:(each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    82:decisions, `How to recover:` lines and agents' nits to file); and `clear`, true when no change in the batch has a
    90:Under each change, what the yes approves for it, each part only when it has one: each acceptance check's name and its command, as written; each person's step, as written,
    92:the skills' cases in scope and their cap (`at most $<cap_usd>`, a paid run); each undone item and its
    108:when it exits, before the next step. When the person declines that prompt, record the decline in these words, never theirs,
    140:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as show
    158:person's words for it from what they typed in Other, or else ask for both as plain text. For an impact, take each
    178:exits before the next. The loop runs neither before a commit. After it, as stacked, the loop runs a change's acceptance
    200:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
    230:  spec's Requirements (its `retired_nits`; an id anywhere else retires nothing), and commits with the change's composed message
    243:  every reviewer at the run's depth, and **a change in a batch that passed itself closes only once that review
    265:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
    296:gone, a red build at the tip), `accept` when its acceptance checks aren't cleared (`checks.md` changed since
    298:`commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
    304:otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
    338:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
    353:and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
    357:excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the

### Call 13

Command:
    grep -nE '^(SETUP_TIMEOUT|GATE_TIMEOUT) *=|_run_setup\(' plugins/factory/scripts/factory.py
Exit: 0
Output:
    381:GATE_TIMEOUT = 30 * 60
    8563:SETUP_TIMEOUT = 15 * 60
    8566:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    8636:    command shown run once (`_run_setup()`, the `setup` marker written first, so a rerun never
    8685:        out["setup"] = _run_setup(main, command, tree)

