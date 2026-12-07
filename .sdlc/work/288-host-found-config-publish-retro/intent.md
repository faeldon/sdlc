---
id: 288
slug: host-found-config-publish-retro
tier: 1
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T02:13Z
updated: 2026-12-07
shipped: 2026-12-07
idea: [2026-12-07-9, 2026-12-07-10, 2026-12-07-11]
depends_on:
serves: [O3, O4]
origin: host
fixes: [2026-12-07-9, 2026-12-07-10, 2026-12-07-11]
---

# 288 — Three faults found in hosts: retro's host version, a push-only publish, and docs.reviewed

## Problem

Three bugs found using the plugin in other repos on 2026-12-07, each small, each sending a person
the wrong way:

- **retro reads a host's setup record as the version it runs** (2026-12-07-9). `hosts_figures()`
  in `scripts/retro.py` takes a host's version from its `.sdlc/setup.json` on the base branch and
  counts it `behind` below this plugin's minor. That file holds the version setup last recorded
  at, not the one the host runs: hosts reading this clone in place ran 1.13.0 while their records
  said 1.11.0 and 1.5.0, and the retrospective's `hosts` block read "every host behind, run
  /sdlc:update", where `/sdlc:update` refuses as already current.
- **status sends an unpushed host with no release to `/sdlc:publish`, which refuses it**
  (2026-12-07-10). `status`'s Unpushed line always names `/sdlc:publish`, but `cmd_publish()`
  (`scripts/sdlc.py`) refuses first thing without `release.version_files`, "set
  release.version_files in .sdlc/config.toml, then /sdlc:release", before any push. In a host that
  never versions, 2 closed changes (8 commits, closing #89 and #90) sat unpushed for 36 days and
  were pushed by hand.
- **config warns that `docs.reviewed` must be a string, though it is a list** (2026-12-07-11).
  `DOC_LISTS` in `scripts/sdlc.py` is `("read_before_design", "context")`, without `reviewed`, so
  the list REFERENCE.md documents (`reviewed = ["site/"]`) goes to the string branch: `config` and
  `readiness` warn, `load_config` falls back to `[]`, and `readiness` never reads `complete`.

## Outcome

- `retro`'s `hosts.versions` names what it reads: the version each host's setup last recorded
  (`setup_recorded`), and no host is called `behind` on it; where it says anything about setup, it
  is `drift_pending()`'s answer for that host, never a version comparison. `/sdlc:retro`'s
  SKILL.md and REFERENCE.md say so.
- With no `release.version_files`, `publish --check` reports `will_run: ["push <base>"]` when the
  base branch is ahead of the remote, and `publish` pushes it alone, never forced, as a push-only
  publish already does; the version refusal stays for a tag to push. `status`'s Unpushed line then
  names a command that works in every host.
- `docs.reviewed` as a list of paths gives no warning, and `config` returns it.
- Tests: a host whose setup.json lags the plugin is not counted behind; `publish --check` and
  `publish` in a repo with no version files and closed changes ahead push the base alone, and still
  refuse a tag-less release where version files are set; `reviewed = ["docs/", "README.md"]` gives
  no warning and comes back as a list.
- **Moves O3:** a host with no release pushes through the command status names, not by hand.
- **Moves O4:** the retrospective reads hosts' state truthfully, so direction isn't set on a
  version gap that isn't there.

## Approach

- `scripts/retro.py`: in `hosts_figures()`, rename the figure to `setup_recorded` (the counts by
  recorded version) and drop `behind`, or replace it with how many hosts have setup drift pending
  where that can be read without running a host command; update the `hosts` rendering in the report
  and `skills/retro/SKILL.md`'s description of `hosts.versions`.
- `scripts/sdlc.py`, `cmd_publish()`: with no `version_files`, skip the version, tag and command
  steps and take the existing push-only path for the base branch (`_push()` through the same plan,
  never forced); `--check`'s `will_run` names it. The publish skill's question already has its
  push-only form; check its description and REFERENCE.md's *Releases* still read true.
- `scripts/sdlc.py`: add `"reviewed"` to `DOC_LISTS`.
- Tests in `tests/test_retro.py` (or the hosts tests), `tests/test_release.py` (publish) and
  `tests/test_sdlc.py` (config).
