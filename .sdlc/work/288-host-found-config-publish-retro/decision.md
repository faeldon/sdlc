DECISION: READY

**Why:** All three outcomes are built and tested. The gate record is PASS, and code, docs and behaviour all returned `VERDICT: PASS` in round 1. The only findings are three low wrap-width nits, already in `findings.md` as minor. Nothing in the reviews suggests the spec was wrong, and the build follows the intent's Approach. I read the files and ran nothing myself.

**Open items**
- None open. The three wrap-width nits are `findings.md` F1 (code) and F2 and F3 (docs). All three are minor, and none blocks.

**Decisions to confirm**
- None. The change folder has no `decisions.md`, so no blocking or default lines are open.

**For the person at ship**
- Look first at `cmd_publish()` in `scripts/sdlc.py`. With no `release.version_files` it now takes a push-only plan, `push <base>`, through the same never-forced `closing._push()`. The `_release_refusals()` and remote checks run first, as before. Where version files are set, the "no tag" refusal still holds. `tests/test_push.py` drives a real bare remote for both cases.
- No reviewer ran the push-only path end to end. The behaviour reviewer couldn't run it from a worktree, so it rests on `tests/test_push.py`.
- `hosts_figures()` in `scripts/retro.py` no longer has `versions.behind`. It reports `versions.setup_recorded` alone, with `SETUP_RECORDED_NOTE` in the report. The code reviewer found no other reader of the old figure.
- The change adds `"reviewed"` to `DOC_LISTS`. `REFERENCE.md` already documented `docs.reviewed` as a list, so this fixes a warning that was wrong.
- The `publish` push is the base-branch push that `status` already tells a host to run. The intent's Outcome approves it, so no published interface needs separate approval.

- IMPACT: patch — a host with no release can now push through `/sdlc:publish`, which `status` already names. `docs.reviewed` as a list no longer warns. Retro's `hosts` block stops calling hosts behind on a version gap that isn't there.

**Each undone item's disposition**
- None. The change has no `notes.md`, so there are no unticked items.
