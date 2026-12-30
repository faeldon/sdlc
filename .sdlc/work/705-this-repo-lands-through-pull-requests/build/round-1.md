I switched this repo to landing through pull requests, with a direct landing for the admin account. The full gate passed (`factory.py check 705`), but it can't show the new behaviour yet: `sdlc.py pr-check` reads the base branch, so it will print `land: pr` and `direct: admin` only once this change lands, and this change itself lands the local way.

**What changed.** `.sdlc/config.toml`'s `[git]` section now has `land = "pr"` and a new `direct = "admin"` line. The comment above them says the question was answered `local` at setup on 2026-12-28 and changed on 2026-12-30 to try pull requests beside direct landings. It names no agent. No script, skill, default or guide changed.

**The proof is an acceptance check, not a suite test.** Only reverting those lines could break this, so it goes in the change's `checks.md` (`## This repo lands through a pull request, with a direct landing for admin`). Its three greps require `land = "pr"` and `direct = "admin"`, and no `land = "local"`. Before the edit, the first grep went red (exit 1). After it, the whole block passed (exit 0) and left the tree unchanged.

**Docs.** I changed none. CONTRIBUTING.md (*When a change lands*) and SDLC.md (Stage 5) say `/sdlc:close` fast-forwards `main`, and that stays true under `pr`: REFERENCE.md says close fast-forwards the local base branch once GitHub has merged the pull request. Nothing says this repo lands *only* locally.

**Setup record.** `sdlc.py drift` reports nothing to refresh and nothing breaking, so `sdlc.py record` wasn't needed and `.sdlc/setup.json` is unchanged.

**Remote gate budget.** The gate run warned that the gate mirror's GitHub Actions budget runs out around 2026-12-31, before it resets on 2027-01-01. Raising it by $1 would carry it to the reset.

No `plan.md` (it's a one-line config change), and nothing left in `notes.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff changes no code; it is two config lines and a comment in `.sdlc/config.toml`, plus the change's own `checks.md`, so there is no behaviour to exercise beyond the acceptance check.

## Evidence

- Acceptance check before the edit, `sh -ec 'grep -qx "land = \"pr\"" .sdlc/config.toml'`: exit 1. After the edit, the block extracted from `checks.md` and run with `SDLC_BASE` set: exit 0. `git status --short` afterwards showed only `.sdlc/config.toml` and the change folder.
- `uv run --quiet --script scripts/sdlc.py config` (worktree): `git.land` = `pr`, `git.direct` = `admin`.
- `uv run --quiet --script scripts/sdlc.py pr-check`: `land: local`, `direct: None`, read from the base branch before this lands. Every prerequisite is `met` (tracker, numbers, numbers above history, register, remote, gh signed in, rebase merging), and every advice item is `met`.
- `uv run --quiet --script scripts/sdlc.py drift`: `breaking: 0`, `refresh: 0`, `report: 0`.
- `uv run --group dev pytest -q -n 1 tests/test_config_resolution.py tests/test_comment_health.py tests/test_defaults.py tests/test_readiness.py tests/test_nothing_local.py`: 264 passed.
- `git grep`-style search of `docs/CONTRIBUTING.md` and `.sdlc/SDLC.md` for landing and fast-forward wording: only the two "`/sdlc:close` fast-forwards `main`" sentences turned up, and REFERENCE.md line 602 confirms they still hold under `pr`.
- `uv run --quiet --script …/factory.py check 705`: passed, ending `✔ Validation passed`, with one icon warning from the plugin-directory checks and the budget warning above.
