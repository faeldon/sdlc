# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5eff963a-df6f-4507-95fe-0e95a3c541fb
Task: build

### Call 1

Command:
    ls .sdlc/work/630-bg-sessions-as-measured && cat .sdlc/work/630-bg-sessions-as-measured/*.md && git status --short && echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    ## Constraints

    - Only what the spike measured is stated as measured; what it inferred (the extra tokens being the
      interactive session's larger system prompt, a wrap reading the transcript instead of a stream)
      is said as inferred or left out.
    - The paragraph stays a paragraph: the figures are one sentence, not a table.

    ## Approach

    Rewrite the README paragraph's middle sentences from the spike's notes
    (`.sdlc/reports/notes/2026-12-27-11.md`, handed to the builder as the change's notes): `--bg`
    refuses `-p`; without it no `stream-json` reaches the caller (`claude logs` is the screen);
    `--session-id` is ignored; `cost-state` is written only after `claude stop`, and the session
    stays alive until then; on a one-word prompt, same checkout, `--bg` read ~26% more input tokens
    and cost ~7.6% more, a single sample. Replace "runs in a worktree of its own rather than the
    change's" with what was seen: it ran in the directory it was started in. Keep the first and last
    sentences (the weighing, the verdict, the guards). Name claude 2.1.352 and 2026-12-27. The gate's
    existing doc checks cover it; no test pins prose here.
    ?? .sdlc/work/630-bg-sessions-as-measured/
    SDLC_CPUS=1

### Call 2

Command:
    grep -n "Why each agent" -A 30 plugins/factory/README.md | head -50; ls .sdlc/reports/notes/ 2>/dev/null | grep 2026-12-27-11; ls <path-to-clone>/.sdlc/reports/notes/ | grep 2026-12-27-11
Exit: 0
Output:
    1273-`## <part>` sections are the pieces the script picks and joins, one line each, and what varies is a
    1274-placeholder, `${round}`, which the script fills (`$$` is a literal `$`). A wording change is an
    1275-edit there, not in the script. The prompts are read only from the plugin itself, never from a
    1276-host's `.sdlc/`, so every repo's agents read the same text. A file whose parts or placeholders
    1277-don't match what the script fills refuses the step, naming the file and the part, before any
    1278-session starts. One file is the session's own, never sent: `orienting.md`, the supervisor's
    1279-(`SESSION_PROMPTS`, *The supervisor keeps you oriented*).
    1280-
    1281-**The UI and UX reviewers** run only in a repo that declares a front end (`[ui]`, below), and only
    1282-on a round whose diff touches its `paths`; once one round runs them, the later ones do too. They
    1283-never make a run's depth full. Neither has a shell: before each runs, `factory.py agent` starts
    1284-the dev server `[ui]` names on a free port (on a new one, up to three tries, when another process
    1285-takes it first, each lost try in `shots.json`'s `retries`; only a port that already answers, or
    1286-won't bind once the server has exited, is lost, and a server that fails on its own is started
    1287-once), takes each page at each width with its screenshot command, stops the process group it
    1288-started, and gives the reviewer the images and the changed paths. A shot that fails refuses that
    1289-review, with what the commands printed, so neither judges a page it couldn't see. The images go
    1290-under `.sdlc/reports/shots/<change>/round-<N>/<role>/` with a `shots.json` of what ran, a folder
    1291-that ignores itself, so none is committed. Each reviewer has its own folder, fixture copy and
    1292-server, so a round's two start together.

### Call 3

Command:
    cd <path-to-clone> && find . -path ./node_modules -prune -o -name "2026-12-27-11*" -print 2>/dev/null | grep -v "/worktrees/[0-9]*-[a-z-]*/\.git" | head; ls .sdlc/work/630-bg-sessions-as-measured/ 2>/dev/null; ls .claude/worktrees/630-bg-sessions-as-measured/.sdlc/work/630-bg-sessions-as-measured/runs
Exit: 0
Output:
    builder.sessions
    machine-use.jsonl
    session-start.jsonl
    spike.jsonl
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/630-bg-sessions-as-measured

### Call 4

Command:
    head -c 3000 .sdlc/work/630-bg-sessions-as-measured/runs/spike.jsonl; echo; grep -rn "flag:--bg" docs/FEATURES.md; grep -rn "worktree of its own" --include=*.md . | grep -v "/\.claude/worktrees/" | head
Exit: 0
Output:
    {"seed": "2026-12-27-11", "started": "2026-12-27T05:29:27Z", "ended": "2026-12-27T05:35:55Z", "kept": true, "base": "213d939570e55aa1b27ce462a9e58d9f5850c4e7", "figures": {"sessions": 4, "elapsed": 3, "agent": 0, "in": 50, "cache_create": 1

    docs/FEATURES.md:83:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated), `cli:agents` (keep), `cli:stop` (keep),
    plugins/factory/README.md:1267:exit to wake on, and runs in a worktree of its own rather than the change's. The guards around
    .sdlc/work/630-bg-sessions-as-measured/intent.md:34:- **It ran in the directory it was started in, with no worktree of its own.** The README's *Why
    .sdlc/work/630-bg-sessions-as-measured/intent.md:48:- The paragraph no longer says a background session runs in a worktree of its own; it says the
    .sdlc/work/630-bg-sessions-as-measured/intent.md:83:and cost ~7.6% more, a single sample. Replace "runs in a worktree of its own rather than the

### Call 5

Command:
    git grep -n -e "--bg" -e "background session" -- README.md docs plugins/factory/README.md .sdlc/PRODUCT.md
Exit: 0
Output:
    .sdlc/PRODUCT.md:29:- **Claude Code's own first.** Where a built-in covers the job, use it: background sessions and
    docs/FEATURES.md:83:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated), `cli:agents` (keep), `cli:stop` (keep),
    plugins/factory/README.md:1262:**Why each agent is a `claude -p` of the factory's own** (624). Claude Code's background sessions
    plugins/factory/README.md:1263:(`claude --bg`, `claude agents`, `stop`, and a session's `SendMessage`, `ListAgents`, `TaskStop`
    plugins/factory/README.md:1265:background session starts and resumes one as the call does, but hands back neither the reply nor

### Call 6

Command:
    sed -n 29,32p .sdlc/PRODUCT.md
Exit: 0
Output:
    - **Claude Code's own first.** Where a built-in covers the job, use it: background sessions and
      `claude agents`, messages between sessions, worktrees, plan mode. Keep a script only where it is
      a guard: a refusal, a vouched record, a permission.
    - **Delete before adding.** Each new model is a prompt to remove scaffolding. A change that adds a

### Call 7

Command:
    sed -n 1262,1280p plugins/factory/README.md | awk '{ if (length($0) > 100) print "LONG: " $0 }'; uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -5
Exit: 0
Stages: 0 0
Output:
    LONG: directory moved the cost more than `--bg` did. The spike's session ran in the directory it was started in, with no
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

### Call 8

Command:
    sed -n 1262,1278p plugins/factory/README.md | awk 'length($0) > 100 {print "LONG"}'; uv run --quiet --script scripts/sdlc.py accept 630
Exit: 0
Output:
          "name": "The verdict stands and the feature map keeps `--bg` at keep",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'and the factory keeps its own call' &&\ngrep -qF '`flag:--bg` (keep)' docs/FEATURES.md",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "213d939570e55aa1b27ce462a9e58d9f5850c4e7",
      "problems": [],
      "warnings": [
        "checks.md: ## The verdict stands and the feature map keeps `--bg` at keep: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file>
      ]
    }

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py accept 630 | grep -E '"(passed|warnings)"|checks.md'
Exit: 0
Stages: 0 0
Output:
          "passed": true,
          "passed": true,
          "passed": true,
      "passed": true,
      "warnings": []

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 630 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/630-bg-sessions-as-measured/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    630-bg-sessions-as-measured: the remote gate warns: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

