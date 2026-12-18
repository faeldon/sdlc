# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 83f8b340-51b5-4f35-b49c-f94e60d9fdcf
Task: review

### Call 1

Command:
    cd .sdlc/work/439-fetch-hosts-before-the-retro-scan && ls . build; cat intent.md; cat checks.md; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/439-fetch-hosts-before-the-retro-scan && grep -n -E '^\s*[-0-9R].*R[0-9]+|hosts --fetch|read\.at' .sdlc/work/439-*/spec.md | head -40; for f in AGENTS.md docs/CONTRIBUTING.md docs/REFERENCE.md docs/FEATURES.md skills/retro/SKILL.md; do tr -s '[:space:]' ' ' < "$f" | grep -qE 'hosts --fetch|read\.at' && echo ok $f || echo MISSING $f; done; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -cF 'never a host command, a fetch or a write'; tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -cF 'host repo(s) read at their local base: run sdlc.py hosts --fetch in a terminal before the next retrospective to read them at their remote'"'"'s.'
Exit: 0
Output:
    59:- AGENTS.md's *Retrospectives* paragraph: the scan is still git reads alone, and the person's `sdlc.py hosts --fetch` alone writes a host's remote-tracking refs.
    61:- `docs/REFERENCE.md` (*Retrospectives*): `hosts.read.at` and `local_why`.
    65:The check is a `checks.md` section, `## Docs name the fetch`. It greps each of those five files for `hosts --fetch` or `read.at`, and confirms that CONTRIBUTING.md no longer holds `never a host command, a fetch or a write`.
    67:R13. `skills/retro/SKILL.md`'s Step 7 ends with one more line when `hosts.read.at.local` is above 0: `<n> host repo(s) read at their local base: run sdlc.py hosts --fetch in a terminal before the next retrospective to read them at their
    84:Every read that today uses `trunk` uses `ref` instead. The returned dict gains `at` and `why`. `hosts_figures()` counts them into `read.at` and `read.local_why` (R8). `_host_safe()` is unchanged, because `at` and `why` never enter a chan
    97:- It takes the env, stdin and encoding named in R11.
    116:- A host whose remote lacks the base branch fails its fetch, so it is `unreachable`. Its stale tracking ref, if any, is still compared by R6.
    120:- **Nothing public names a host** (the AGENTS.md *Retrospectives* paragraph and `_scrub()`). The new figures are integers keyed by fixed words that are added to `_vocabulary()`. A remote's name and URL never leave `fetch_host()`, and `h
    121:- **`sdlc.py hosts` is in neither `READ_ONLY` nor `ALLOW_RULES`, and only the person runs it.** That is kept, and R10 extends the pin to skills. The fetch is a network write into the host's refs, so this is the one place it can live.
    122:- **The scan is git reads alone.** Kept for `retro` and every reader of `hosts_figures()`, and R7 pins it. AGENTS.md's sentence ("it also reads the listed host repos' history, by git reads alone") stays true of the scan. It gains a clau
    124:- **The scripts run on Windows.** R11. `tempfile` is cross-platform, and the hooks-path trick needs no shell.
    148:- With a real `.sdlc/hosts.local`, run `uv run --script scripts/sdlc.py hosts --fetch` in a terminal. Healthy output is one `fetched:` or `unfetched (<why>):` line for each readable host, then the listing with each `read:` line marked `
    149:- Run `uv run --script scripts/sdlc.py retro | jq .hosts.read.at` and check that `remote` counts the hosts just fetched. The report's `## Hosts` states the remote and local split, with no host's name, path or URL.
    ok AGENTS.md
    ok docs/CONTRIBUTING.md
    ok docs/REFERENCE.md
    ok docs/FEATURES.md
    ok skills/retro/SKILL.md
    0
    1

### Call 3

Command:
    sed -n 140,147p .sdlc/work/439-*/spec.md; grep -n "hosts.local\|def hosts_file\|HOSTS_LOCAL" scripts/retro.py scripts/sdlc.py | head
Exit: 0
Output:
    Run by the factory, with no person present:

    - `./check.sh` passes: ruff, the format check, the full pytest run (including the extended and new tests in `tests/test_retro_hosts.py`, `tests/test_windows.py` and `tests/test_feature_map.py`), and `claude plugin validate --strict`.
    - `uv run --group dev pytest tests/test_retro_hosts.py -q` reports every test passed, and none collected-but-skipped among the fetch tests on macOS or Linux.
    - The `checks.md` sections `## Docs name the fetch` and `## Retro names the fetch` each exit 0.

    The person's own checks, since they need real hosts and the network:

    scripts/retro.py:10:In the plugin's own repo alone, with a host list (`.sdlc/hosts.local`, gitignored), it also reads
    scripts/retro.py:5645:HOSTS_FILE = ".sdlc/hosts.local"

### Call 4

Command:
    S=$(mktemp -d) && export S && cd $S && git init -q --bare remote.git && git init -q -b main host && cd host && git config user.email a@b.c && git config user.name n && echo a>f && git add . && git commit -qm init && git remote add origin ../remote.git && git push -q origin main && git clone -q ../remote.git ../other && cd ../other && git config user.email a@b.c && git config user.name n && echo b>g && git add . && git commit -qm "Close 001-x" && git push -q origin main && cd ../host && git status --porcelain >../before.txt; git rev-parse main >>../before.txt; mkdir ../plug && cd ../plug && git init -q -b main && mkdir .sdlc && echo "$S/host" > .sdlc/hosts.local && echo $S
Exit: 0
Output:
    <tmp>/tmp.fEnum5U39L
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/439-fetch-hosts-before-the-retro-scan

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py hosts --help 2>&1 | head -20
Exit: 0
Output:
    usage: sdlc.py hosts [-h] [--fetch]

    options:
      -h, --help  show this help message and exit
      --fetch     first fetch each read host's base branch into its remote-
                  tracking ref alone, never its working tree or a local branch,
                  running no host hook

### Call 6

Command:
    ls .sdlc/hosts.local ../../../.sdlc/hosts.local 2>&1; sed -n 5640,5700p scripts/retro.py | grep -n "HOSTS_FILE\|main_root\|own repo\|repository" 
Exit: 0
Output:
    ls: .sdlc/hosts.local: No such file or directory
    ../../../.sdlc/hosts.local
    6:HOSTS_FILE = ".sdlc/hosts.local"
    7:OWN_ONLY_WHY = "read only in the plugin's own repo"
    9:# The one line a report outside the plugin's own repo gets for `{{hosts}}`.
    10:HOSTS_ELSEWHERE = "Other repos are read only in the plugin's own repo."

### Call 7

Command:
    uv run --group dev pytest tests/test_retro_hosts.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........................                                              [100%]
    27 passed in 27.68s

### Call 8

Command:
    grep -n "def own_repo\|def _is_own\|OWN_ONLY_WHY" scripts/retro.py | head; grep -n "def cmd_hosts" -A25 scripts/retro.py | head -50
Exit: 0
Output:
    6164-    read again; a host that can't be fetched stops nothing."""
    6165-    home = sdlc.main_root(root)
    6166-    if not sdlc._own_repo(home):
    6167-        print(f"Hosts are {OWN_ONLY_WHY}; nothing is read here.")
    6168-        return 0
    6169-    listed = _read_hosts(home)
    6170-    if listed is None:
    6171-        print(f"No host list: write one path a line to {(home / HOSTS_FILE).as_posix()} (it may "
    6172-              "start empty) and rerun to see the installed repos it doesn't name.")  # fmt: skip
    6173-        return 0
    6174-    if fetch:
    6175-        for path, state, got in listed["rows"]:
    6176-            if state == "read":
    6177-                word = fetch_host(got["checkout"], got["trunk"])
    6178-                said = "fetched" if word == "fetched" else f"unfetched ({word})"
    6179-                print(f"{said}: {path.as_posix()}")
    6180-        listed = _read_hosts(home)
    6181-    print(f"Host list: {(home / HOSTS_FILE).as_posix()}")
    6182-    for path, state, got in listed["rows"]:
    6183-        where = "" if state != "read" else (

