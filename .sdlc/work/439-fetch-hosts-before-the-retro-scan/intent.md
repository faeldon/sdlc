---
id: 439
slug: fetch-hosts-before-the-retro-scan
tier: 2
impact: patch
stage: shipped
created: 2026-12-18
opened: 2026-12-18T04:42Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-6
depends_on: [437]
serves: [O4]
origin: self
---

# 439 — Fetch host repos from GitHub before the retro scan

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

In the plugin's own repo, `/sdlc:retro` reads the host repos listed in the gitignored
`.sdlc/hosts.local` into its `hosts` block (`hosts_figures()` in `scripts/retro.py`). Each host
is read by `read_host()`, by git reads alone, at the host's **local** base branch
(`git.base`, such as `main` or `master`): `closed_changes()`, `dropped_changes()`,
`setup.json` and the config keys, all at `trunk`, never at `origin/<trunk>`.

So the figures are only as fresh as the last time someone pulled each host by hand. A host worked
on from another machine, or through its own GitHub pull requests, shows the changes it had when
it was last pulled here, and the retro reads it as quieter than it is. Bringing the hosts up to
date today means pulling each one by hand before the retro, which touches their working trees and
the branches someone may be using in them, and which the retro can't tell happened.

The scan reaches no network and writes nothing in a host on purpose (AGENTS.md: "it also reads
the listed host repos' history, by git reads alone"). Fetching first would change both, so it
can't happen silently.

## Outcome

- The person can bring every listed host up to date from its remote before a retrospective,
  through `sdlc.py hosts --fetch`: one `git fetch` of each host's base branch from its
  remote, which updates only the host's remote-tracking ref (`origin/<base>`), never its working
  tree, its index or any local branch, and runs no host hook or command.
- The scan then reads each host at the newer of its local base branch and its remote-tracking
  base, so a fetched host's figures come from its latest landed changes with nothing pulled.
- A host with no remote, a remote that can't be reached, or a fetch that fails falls back to its
  local copy, marked with a fixed word (`unfetched`, with why: `no-remote`, `unreachable`,
  `failed`), and never stops the fetch of the others or the retro. A host whose local base has
  commits its remote lacks is read at the local base, as today.
- Like `sdlc.py hosts` today, `--fetch` prints paths to the terminal alone, is in neither
  `READ_ONLY` nor `ALLOW_RULES`, and is run by the person, never by a skill or a model unasked.
  The retro itself never fetches; its report says, in counts and fixed words alone, how many hosts
  were read at a fetched ref and how many weren't.
- Tests cover a fetched host read at its newer remote ref, an unreachable and a remoteless host
  falling back with their word, a host ahead of its remote read locally, and that the fetch never
  moves a host's working tree or local branches. `./check.sh` passes.
- **Moves O4:** the retrospective's host figures reflect what the hosts have actually landed, so
  the direction it proposes rests on current evidence.

## Adds or removes

It adds a `--fetch` flag to `sdlc.py hosts` and makes `read_host()` read the newer of the local
and remote-tracking base. It removes nothing. Pulling each host by hand would do instead, but it
moves working trees and branches that may be in use, and the scan can't tell it happened.

## Affected

- **Area:** the retrospective's host scan, in the plugin's own repo only.
- **Files & components:** `scripts/retro.py` (`read_host()`, `_read_hosts()`, `hosts_figures()`,
  `_hosts_text()`, `cmd_hosts()`), `scripts/sdlc.py` (the `hosts` subcommand's arguments),
  `skills/retro/SKILL.md` (where it mentions the host list), `docs/REFERENCE.md`
  (*Retrospectives*), `docs/FEATURES.md`, AGENTS.md's *Retrospectives* paragraph ("by git reads
  alone"), and tests.
- **Downstream:** only the plugin's own repo with a `.sdlc/hosts.local`; no host reads any of it.
- **Contracts:** nothing public names a host (counts and fixed words only in a figure or report;
  paths to the terminal alone); `sdlc.py hosts` stays out of `READ_ONLY` and `ALLOW_RULES`; never
  write `main` into a git call; the scripts run on Windows.

## Constraints

- A fetch never touches a host's working tree, index, stash or local branches, and never runs a
  host's hooks or commands.
- No host path or name reaches a report, a commit or a figure.
- The retro stays read-only in hosts: only `hosts --fetch` writes their remote-tracking refs.

## Open questions

- ~~Should the retro's skill offer the fetch before it runs (a step behind its own prompt), or only
  mention `sdlc.py hosts --fetch` when hosts are listed?~~ Resolved: only mention it, in prose
  (spec R13).
- ~~Fetch only the base branch, or the remote's default refs (`git fetch <remote>`)?~~ Resolved:
  only the base branch, through one explicit refspec into `refs/remotes/` (spec R1, R2).
- ~~Which remote: `origin` always, or the base branch's configured upstream?~~ Resolved: the base
  branch's upstream remote, else `origin`, else `no-remote` (spec R4).
