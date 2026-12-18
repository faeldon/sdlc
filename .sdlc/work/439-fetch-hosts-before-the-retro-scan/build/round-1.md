I've built change 439 and left it uncommitted in the worktree. The repo's full check passes (6784 passed, 76 skipped), and both acceptance checks pass. This reply is the same report again, now citing the formatter and lint run I just repeated (4 files formatted, all checks passed).

**What it does now**
- **The retro reads each host at its newer copy.** For each host, the scan compares the local base branch with its remote-tracking ref. If the remote copy holds everything the local branch has, it reads the remote copy (`remote`). Otherwise it reads the local branch, marked `ahead` or `no-tracking`. The scan still only reads git; it never fetches and never touches the network.
- **New counts and a report line.** `hosts.read` gains `at` (`remote` and `local` counts) and `local_why` (the local reads by reason). The report's `## Hosts` says how many hosts were read at their remote copy and how many at their local one.
- **`sdlc.py hosts --fetch` is the one command that writes to a host.**
  - It runs one `git fetch` per readable host, of the base branch only, into that host's remote-tracking ref.
  - Hooks are switched off with an empty hooks folder. There are no tags, no submodules, no gc, no prompt, and a 60-second timeout.
  - It prints `fetched:` or `unfetched (no-remote|unreachable|failed):` for each host, then the usual listing. Each `read:` line now ends `(at remote)` or `(at local: <why>)`.
  - A host that can't be fetched doesn't stop the others.
- **Docs:** AGENTS.md, CONTRIBUTING.md, REFERENCE.md, FEATURES.md and the retro skill all describe this. The skill's last step now suggests `sdlc.py hosts --fetch` when any host was read locally. That line is prose only, so no skill runs the command.

**One change from the spec:** the fetch also passes `--refmap=`. Even with an explicit refspec, git still updates whatever the remote's configured refspec maps to. Under a mirror setting (`+refs/heads/*:refs/heads/*`) that moved the host's local `main`: the R2 test failed without the flag. With the flag, the explicit refspec is the only thing written. I also checked that taking out the empty hooks folder makes the R3 hook test fail, so both guards are doing real work. `plan.md` records this.

**Tests added (`tests/test_retro_hosts.py`):**
- R1: a fetch moves only the remote-tracking ref. Local branches, `HEAD`, uncommitted changes and the stash stay the same.
- R2: a mirror-style refspec moves no local branch.
- R3: the host's `reference-transaction` hook never runs.
- R4: a host with no remote, a remote that isn't there, a timeout and an `OSError` each print their own word. A host listed after them still gets fetched.
- R6 and R8: a fetched host's remote-only `Close` is counted. A host that is ahead or has diverged is read locally.
- R9: the report sentence.
- R10: the `--fetch` help. The existing tests are extended so that:
  - the scan may now run `rev-list` but never `fetch`;
  - plain `hosts` runs no fetch;
  - a remote's name and URL never leak into figures or the report;
  - no skill's rules or bash blocks run `sdlc.py hosts`.

I also added `fetch_host()` to the three git-environment lists in `tests/test_modules.py`, which every git call has to be registered in. Nothing is left in `notes.md`.

- DECISION: [default] Leave the host's own transport settings in force during `hosts --fetch` (`core.sshCommand`, credential helpers, `remote.<name>.uploadpack`). Going ahead with that unless told otherwise.
  - OPTION: leave them in force — a fetch over ssh or https reaches GitHub the way the person's own `git fetch` does; a command a host's git config names can still run during it
  - OPTION: override `uploadpack` to plain `git-upload-pack` and leave the rest — closes the local-path case; ssh and credentials still come from the host's config
  - OPTION: override all of them — nothing the host's config names runs, but most authenticated remotes stop being reachable
  - WHY: the intent's "runs no host hook or command" meant hooks and the host's own commands. Fetching from GitHub needs the person's ssh and credential setup, and these are the person's own settings for their own repos.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_retro_hosts.py tests/test_windows.py tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py tests/test_modules.py tests/test_defaults.py
$ uv run --group dev ruff format --check scripts/retro.py scripts/sdlc.py tests/test_retro_hosts.py tests/test_modules.py && uv run --group dev ruff check scripts/retro.py scripts/sdlc.py tests/test_retro_hosts.py tests/test_modules.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 439
$ uv run --quiet --script scripts/sdlc.py checks 439
$ sh -c 'for f in AGENTS.md docs/CONTRIBUTING.md docs/REFERENCE.md docs/FEATURES.md skills/retro/SKILL.md; do tr -s "[:space:]" " " < "$f" | grep -qE "hosts --fetch|read\.at" || { echo "missing in $f"; exit 1; }; done; ! tr -s "[:space:]" " " < docs/CONTRIBUTING.md | grep -qF "never a host command, a fetch or a write"' && echo ok1
$ tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -qF 'host repo(s) read at their local base: run sdlc.py hosts --fetch in a terminal before the next retrospective to read them at their remote'"'"'s.' && echo ok2
```
