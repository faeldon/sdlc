---
id: 439
slug: fetch-hosts-before-the-retro-scan
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 439 — Fetch host repos from GitHub before the retro scan · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/retro.py`: `_upstream()`, `_tracking()`, `_read_at()`, `_fetch_source()` and
  `fetch_host()` (new), `HOST_FETCH_TIMEOUT`, `READ_AT`, `LOCAL_WHY`, `UNFETCHED`; `read_host()` reads at `ref` (remote or local) and returns `at`/`why`;
  `hosts_figures()` counts `read.at` and `read.local_why`; `_vocabulary()` gains the words;
  `_hosts_text()` the remote/local sentence; `cmd_hosts(root, fetch=False)` fetches first and
  marks each `read:` line. Reuses `sdlc._git()` (every read), `sdlc.git_env()`, `sdlc.main_root()`,
  `sdlc.load_config()`; no new subprocess helper but the fetch's one `subprocess.run`.
- `scripts/sdlc.py`: `hosts`' help and its `--fetch` argument; `cli_hosts` passes it.
- `tests/test_retro_hosts.py`: the new fixtures (a bare remote, a cloned host) and tests below;
  the extended `test_host_reads_are_log_and_show_only`, `test_hosts_command_prints_paths_and_
  writes_nothing`, `test_no_host_name_or_path_reaches_the_output`, `test_hosts_is_not_read_only`.
- `tests/test_modules.py`: `fetch_host()`'s `GIT_TERMINAL_PROMPT` added to the three pins of
  every git call's overrides (`GIT_OVERRIDES`, `GIT_ENV_GIVEN`, `GIT_PASSED`).
- `AGENTS.md` (*Retrospectives*), `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` (*Retrospectives*),
  `docs/FEATURES.md` (`hosts`), `skills/retro/SKILL.md` (the `hosts` keys and Step 7's line).
- `.sdlc/work/439-fetch-hosts-before-the-retro-scan/checks.md` (new): R12, R13.

## Work order

1. **Read at the newer ref (R6, R7, R8, R9).** `_tracking()`, then `read_host()`'s choice of
   `ref`, the counts in `hosts_figures()`, the vocabulary and the report sentence. Tests: a host
   cloned from a bare remote that holds a `Close` the host's local base lacks (with the tracking
   ref fetched by the fixture) is read at the remote; a host ahead is local `ahead`; a host with no
   remote is local `no-tracking`; the allowlist gains `rev-list`.
2. **The fetch (R1–R5, R11).** `fetch_host()` and `cmd_hosts(root, fetch=True)`. Tests: the
   refs/status/stash pin with a bare remote; the mirror refspec; the hook marker; the four
   fallbacks in one test; no `fetch` without `--fetch`.
3. **The command line (R10).** `--fetch` in `sdlc.py`, its help; the skills pin.
4. **The docs (R12, R13)** and `checks.md`.

Departure from the spec's command: the fetch also passes `--refmap=`. With an explicit refspec,
git still applies the remote's configured refspec as an "opportunistic" update of the refs it
maps to, so a mirror's `+refs/heads/*:refs/heads/*` moved local `main` (seen: R2's test fails
without it). `--refmap=` empties that mapping, so the explicit refspec is the only write.

## Tests

- R1: `test_fetch_updates_only_the_tracking_ref`.
- R2: `test_fetch_moves_no_branch_under_a_mirror_refspec`.
- R3: `test_fetch_runs_no_host_hook`.
- R4: `test_a_host_that_cant_be_fetched_falls_back`.
- R5: `test_hosts_command_prints_paths_and_writes_nothing` (extended: no `fetch`).
- R6, R8: `test_a_fetched_host_is_read_at_its_remote`, `test_a_host_ahead_is_read_locally`.
- R7: `test_host_reads_are_log_and_show_only` (`rev-list` added).
- R8: `test_no_host_name_or_path_reaches_the_output` (extended with a host read at its remote).
- R9: `test_the_report_says_where_hosts_were_read`.
- R10: `test_hosts_is_not_read_only` (extended to skills), `test_hosts_help_names_the_fetch`.
- R11: `tests/test_windows.py` as it stands.
- R12, R13: `checks.md`'s `## Docs name the fetch` and `## Retro names the fetch`.

## Rollback

`git revert` undoes the code. It doesn't undo a fetch the person already ran: each host keeps the
`refs/remotes/<remote>/<base>` it updated and a `FETCH_HEAD`, which are what any `git fetch` leaves
and harm nothing; `git update-ref -d <ref>` in the host removes one if wanted.
