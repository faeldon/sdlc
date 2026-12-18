---
id: 439
slug: fetch-hosts-before-the-retro-scan
kind: spec
created: 2026-12-18
updated: 2026-12-18
---

# 439 — Fetch host repos from GitHub before the retro scan · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What this takes as given, each checked in the code on the base branch:

- `read_host()` (`scripts/retro.py`) reads every figure at one ref, `trunk`, which it gets from the host checkout's `load_config()`. It passes that ref to `sdlc.closed_changes()`, `sdlc.dropped_changes()`, `_keys_set()` and two `git show`s. Each of these takes any revision, so passing a full ref name such as `refs/remotes/origin/<base>` changes nothing else.
- `_resolve_trunk()` returns only a branch that exists locally, and `read_host()` returns `no-base` when it doesn't. This change keeps that.
- `cmd_hosts()` opens no `git_memo()`, so a read it makes after a fetch is never answered from a memo.
- `tests/test_retro_hosts.py::test_host_reads_are_log_and_show_only` pins the git subcommands the scan may run: `log`, `show`, `rev-parse`, `symbolic-ref` and `for-each-ref`.
- `git fetch` fires the `reference-transaction` hook on every ref it updates. A plain `git fetch <remote>` follows the remote's configured refspecs, and those can write local branches (a mirror's `+refs/*:refs/*`).

R1. `sdlc.py hosts --fetch` fetches each host whose row is `read` (never an `own`, `repeated`, excluded or unreadable row). Each fetch is one `git fetch` of the host's base branch, from the host's main checkout, through one explicit refspec `+<remote branch>:<tracking ref>`, where the tracking ref always starts with `refs/remotes/`. Afterwards the tracking ref is at the remote's tip. The local base branch, every other `refs/heads/*` ref, `HEAD`, `git status --porcelain` and `git stash list` are byte-for-byte what they were before. A test with a bare remote that holds a `Close` commit the host lacks fails if any of these moved or the tracking ref didn't.

R2. The fetch moves no local branch even when the host's remote is configured with a refspec that writes `refs/heads/*`, such as `remote.origin.fetch = +refs/heads/*:refs/heads/*`. A test with that config fails if a local branch moves.

R3. The fetch runs no host hook: git gets `-c core.hooksPath=<an empty temporary folder>`, plus `-c gc.auto=0 -c maintenance.auto=false`, `--no-tags` and `--no-recurse-submodules`. A test whose host has an executable `reference-transaction` hook that writes a marker file fails if the marker appears after `hosts --fetch`.

R4. A host that can't be fetched falls back to its local copy, and the run carries on. The fetch prints `unfetched (<why>): <path>` with one of three fixed words:
- `no-remote`: the base branch has no upstream that names a remote, and the host has no `origin`.
- `unreachable`: the fetch exited non-zero, or ran past `HOST_FETCH_TIMEOUT` seconds.
- `failed`: anything raised while fetching.

`hosts --fetch` exits 0, and the hosts after a failed one are still fetched. One test covers a remoteless host, a host whose remote URL is a missing path, a fetch that raises `subprocess.TimeoutExpired`, and one that raises `OSError`. It fails if any of these stops the run, or if any prints a word other than its own. A host that is fetched prints `fetched: <path>`.

R5. Without `--fetch`, `hosts` fetches nothing and writes nothing. `test_hosts_command_prints_paths_and_writes_nothing` is extended to fail if any `git` call it makes is `fetch`.

R6. The scan reads each host at the newer of its local base branch and its remote-tracking base:
- **Remote:** a tracking ref exists and `git rev-list --count <tracking>..<base>` is `0`. The scan reads the tracking ref, so a fetched host's `Close` commits that exist only on its remote are counted.
- **Local, `ahead`:** the local base has commits the tracking ref lacks (ahead or diverged).
- **Local, `no-tracking`:** there is no tracking ref.

A test fails if a fetched host's remote-only `Close` is missing from `hosts.all.closed`. Another fails if a host ahead of its remote is counted at its remote.

R7. The scan stays git reads alone. It never runs `fetch` or any command that writes, and it reaches no network. `test_host_reads_are_log_and_show_only` adds `rev-list` to its allowed set (which never includes `fetch`), and it fails on any other subcommand.

R8. `hosts.read` gains `at`, a count of read hosts by where they were read: `{"remote": n, "local": n}`. It also gains `local_why`, a count of the local reads by fixed word (`ahead`, `no-tracking`), listing only words above zero, the way `unreadable` does. `_vocabulary()`'s words include `remote`, `local`, `ahead` and `no-tracking`. A test over the R6 fixtures fails if these counts are wrong. `test_no_host_name_or_path_reaches_the_output` is extended to fail if a host read at its remote leaks its path, its remote's name or its URL into `hosts` or the report.

R9. When any host was read, the report's `## Hosts` (`_hosts_text()`) states, after its first sentence: `<r> read at their remote-tracking base, <l> at their local base.` A test fails if that sentence is missing or its counts are wrong.

R10. `hosts` stays out of `READ_ONLY` and `ALLOW_RULES`, and no skill runs it. `test_hosts_is_not_read_only` is extended to fail if any skill's `allowed-tools` or bash block names `sdlc.py hosts`. The argparse help for `hosts` names the fetch and no longer says "writes nothing" unqualified. A test fails if the help for `--fetch` is missing.

R11. The fetch follows the Windows rules. Its `subprocess.run` names `encoding="utf-8"` and `errors="replace"`, passes `env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"})` and `stdin=subprocess.DEVNULL`, never uses `shell=True`, and every path it prints is `as_posix()`. The check is `tests/test_windows.py` as it stands, which scans every `subprocess.run`.

R12. The docs say what the scan and the fetch now do:
- AGENTS.md's *Retrospectives* paragraph: the scan is still git reads alone, and the person's `sdlc.py hosts --fetch` alone writes a host's remote-tracking refs.
- `docs/CONTRIBUTING.md`, which today says "never a host command, a fetch or a write".
- `docs/REFERENCE.md` (*Retrospectives*): `hosts.read.at` and `local_why`.
- `docs/FEATURES.md`'s `hosts` entry.
- `skills/retro/SKILL.md`'s list of `hosts`' keys.

The check is a `checks.md` section, `## Docs name the fetch`. It greps each of those five files for `hosts --fetch` or `read.at`, and confirms that CONTRIBUTING.md no longer holds `never a host command, a fetch or a write`.

R13. `skills/retro/SKILL.md`'s Step 7 ends with one more line when `hosts.read.at.local` is above 0: `<n> host repo(s) read at their local base: run sdlc.py hosts --fetch in a terminal before the next retrospective to read them at their remote's.` The line is prose, never a bash block. Its check is the `checks.md` section `## Retro names the fetch`, which greps the skill for that sentence.

## Design

**One resolver of the tracking ref, shared by the scan and the fetch.** `_tracking(checkout, trunk) -> str | None` in `scripts/retro.py`:

1. Run `for-each-ref --format=%(upstream) refs/heads/<trunk>`, with `trunk` interpolated and never a literal. If the answer starts with `refs/remotes/`, return it. An upstream of `.` (a local branch) answers `refs/heads/...` and is not a tracking ref.
2. Otherwise return `refs/remotes/origin/<trunk>` when `rev-parse --verify -q` finds it.
3. Otherwise return None.

Both steps are reads the R7 allowlist already permits.

**Where the scan reads (R6).** In `read_host()`, after the existing `no-base` check:
- Resolve `tracking = _tracking(checkout, trunk)`.
- If `tracking` is set and `rev-list --count <tracking>..<trunk>` answers `0`, set `ref = tracking` and `at = "remote"`.
- Otherwise set `ref = trunk`, `at = "local"` and `why` to `ahead` or `no-tracking`.

Every read that today uses `trunk` uses `ref` instead. The returned dict gains `at` and `why`. `hosts_figures()` counts them into `read.at` and `read.local_why` (R8). `_host_safe()` is unchanged, because `at` and `why` never enter a change's record. The `_scrub()` guard still runs over the whole block.

**The fetch (R1 to R4).** `fetch_host(checkout, trunk) -> str` in `scripts/retro.py` returns `fetched` or one of `no-remote`, `unreachable` or `failed`. The fetch's source:
- **Upstream configured:** if `branch.<trunk>.remote` is set and isn't `.`, and `_tracking()` step 1 answered, the source is that remote and `branch.<trunk>.merge`. These are read with `git config --get` in the fetch path only, never in the scan.
- **No upstream:** if `git remote` lists `origin`, the source is `origin` and `refs/heads/<trunk>`, into `refs/remotes/origin/<trunk>`.
- **Neither:** `no-remote`.

The command is one `subprocess.run` of:

`git -C <checkout> -c core.hooksPath=<tmp> -c gc.auto=0 -c maintenance.auto=false fetch --no-tags --no-recurse-submodules <remote> +<merge>:<tracking>`

- `<tmp>` is a `tempfile.TemporaryDirectory()` that holds nothing, so no hook can run.
- The call has a `timeout` of `HOST_FETCH_TIMEOUT` (60 seconds).
- It takes the env, stdin and encoding named in R11.

A non-zero exit or `TimeoutExpired` gives `unreachable`, and any other exception gives `failed`. The refspec is explicit and its destination is checked to start with `refs/remotes/`, so a remote's own configured refspec never applies (R2). The fetch does write `FETCH_HEAD` in the host's git dir, which touches no tree, index, stash or branch.

**The command.** In `scripts/sdlc.py`, `cli_hosts` gains `arg("--fetch", action="store_true", help=...)` and calls `retro.cmd_hosts(root, args.fetch)`. When `fetch` is set, `cmd_hosts`:
1. Reads the list with `_read_hosts()`.
2. Calls `fetch_host()` for each `read` row, in list order, and prints `fetched: <path>` or `unfetched (<why>): <path>`.
3. Re-reads the list and prints today's listing.

Each `read:` line gains ` (at remote)` or ` (at local: <why>)`, so the existing `read: <path>` substring assertions still hold. Without `--fetch`, nothing runs but today's reads plus R6's.

**The report (R9).** `_hosts_text()` adds the sentence after its first part whenever `r["read"]` is above 0.

**The skill (R13).** A prose line in Step 7, beside the existing `sdlc.py hosts` line. The skill never runs `hosts`, and gets no `allowed-tools` rule for it.

**Edge cases.**
- A local base equal to its tracking ref is read at the remote, since the reads are the same and the count says the remote was consulted.
- A diverged host is read locally (`ahead`), as the intent says.
- A host whose local base is missing is still `no-base`, even when a tracking ref exists. That keeps today's word and `_resolve_trunk()`'s rule.
- A host whose remote lacks the base branch fails its fetch, so it is `unreachable`. Its stale tracking ref, if any, is still compared by R6.

## Contracts touched

- **Nothing public names a host** (the AGENTS.md *Retrospectives* paragraph and `_scrub()`). The new figures are integers keyed by fixed words that are added to `_vocabulary()`. A remote's name and URL never leave `fetch_host()`, and `hosts --fetch` prints paths to the terminal alone. R8's extended test pins this.
- **`sdlc.py hosts` is in neither `READ_ONLY` nor `ALLOW_RULES`, and only the person runs it.** That is kept, and R10 extends the pin to skills. The fetch is a network write into the host's refs, so this is the one place it can live.
- **The scan is git reads alone.** Kept for `retro` and every reader of `hosts_figures()`, and R7 pins it. AGENTS.md's sentence ("it also reads the listed host repos' history, by git reads alone") stays true of the scan. It gains a clause naming `hosts --fetch` as the person's only write to a host, and the paragraph must still fit 100 columns (`test_agents_md_fits_100_columns`). **This widens what the plugin may do to a host's repo, from nothing to writing its remote-tracking refs**, and only by the person's own command. The intent asks for exactly that. It is stated here so the approval covers it.
- **Never write `main` into a git call.** Every ref is built from `trunk`. `test_no_git_call_names_main_itself` covers this.
- **The scripts run on Windows.** R11. `tempfile` is cross-platform, and the hooks-path trick needs no shell.
- **Nothing about a project.** The fixtures reuse the existing neutral host fixtures (`_host_a`, `_host_b`) and local bare remotes under `tmp_path`.
- **Tiers.** The change adds a field to `retro`'s JSON and a flag, which would be additive. It is Tier 2 because it is the first write the plugin makes into another repo.

## Alternatives rejected

- **Pulling each host by hand, or having the fetch fast-forward the local base.** Both move a branch someone may be working on, and can touch a working tree. The intent rules this out.
- **A plain `git fetch <remote>`.** It writes every tracking ref and every tag, and with a mirror-style refspec it overwrites local branches. One explicit refspec into `refs/remotes/` is the only form whose write is known in advance.
- **Fetching inside `retro`, or behind the retro skill's question.** The scan would reach the network and write. The skill would need a rule for a command that writes, which AGENTS.md keeps out of every skill and `ALLOW_RULES`. The intent's Outcome says the retro itself never fetches.
- **Telling `unreachable` from `failed` by reading git's stderr.** Git's messages are localised and change between versions. The exit code and the timeout are what can be relied on: every refusal from git is `unreachable`, and only something raised in our own code is `failed`.
- **Recording each fetch's outcome in a state file for the retro to read.** It would add another write made with no WAIT, and the scan can already see where it read each host. The report counts remote and local reads, not fetch attempts.
- **The subtraction: read only `origin/<base>` and drop the local read.** A remoteless host would become unreadable. A host with unpushed closes would lose them. A host never fetched here would read older than its local base. Reading the newer of the two keeps every host at least as current as today.
- **`git ls-remote` before fetching, to sort out the failure words.** It is a second network call per host, and it only answers what the fetch's exit already does.

## Verification

Run by the factory, with no person present:

- `./check.sh` passes: ruff, the format check, the full pytest run (including the extended and new tests in `tests/test_retro_hosts.py`, `tests/test_windows.py` and `tests/test_feature_map.py`), and `claude plugin validate --strict`.
- `uv run --group dev pytest tests/test_retro_hosts.py -q` reports every test passed, and none collected-but-skipped among the fetch tests on macOS or Linux.
- The `checks.md` sections `## Docs name the fetch` and `## Retro names the fetch` each exit 0.

The person's own checks, since they need real hosts and the network:

- With a real `.sdlc/hosts.local`, run `uv run --script scripts/sdlc.py hosts --fetch` in a terminal. Healthy output is one `fetched:` or `unfetched (<why>):` line for each readable host, then the listing with each `read:` line marked `(at remote)` or `(at local: <why>)`. In any host you were working in, `git status` and `git branch -v` show nothing changed.
- Run `uv run --script scripts/sdlc.py retro | jq .hosts.read.at` and check that `remote` counts the hosts just fetched. The report's `## Hosts` states the remote and local split, with no host's name, path or URL.

