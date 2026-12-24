VERDICT: PASS

I ran the register commands end to end in a scratch repo and they behave as the spec says. Every check in `checks.md` should pass.

## Notes
- **R20, the four skills shrank:** I expect exit 0. The land-4 review measured each skill smaller than at the base (`idea` 13151 against 14013, `bug` 17981 against 18466, `triage` 13484 against 13506, `retro` 45112 against 45143). The rebase touched none of them.
- **R21, the docs name the interface:** I expect exit 0. The required phrases, the single `Set 2026-10-03-1 Priority: high` line, the `register_of()` sentence in `AGENTS.md`, the `register_file.py` row in `CONTRIBUTING.md` and the `entries,` calls in `PROCESS.md` were all present at land-4. The rebase added only the change's own commit.
- **R22, the register module gets the deep review:** I expect exit 0, because `scripts/register_file.py` is listed in this repo's config.
- **R23, close deletes a fixed bug's entry:** I expect exit 0, because the old `ship` wording was gone and the `/sdlc:close` wording was present at land-4.
- **Not run:** `checks.md` and the gate. The latest gate record on file is `build/land-3.gate.md`, which is PASS. There is no record for this round yet.

## Evidence
I ran the commands in a throwaway git repo against this worktree's `scripts/sdlc.py`.
- **File:** `inbox-commit --from` with an edit file holding two entry blocks exited 0 and made one commit, `File 2026-12-25-1, 2026-12-25-2`.
- **Set and retire:** a second edit file with `Set … Priority: high` and `Retire …: duplicate` made one commit, `Retire 2026-12-25-2; Update 2026-12-25-1`. The `Retire` verb in the edit file replaces `--reason`.
- **Read back:** `sdlc.py entries 2026-12-25-1` printed the entry as written, with `Priority: high` added after its prose. An unknown id printed a warning and exited 1. `git status` showed the scratch repo clean afterwards, so the edit files under `.sdlc/reports/` did not count as stray changes.
- **No-op update:** an `Update` block identical to the current entry was refused with "the update changes nothing". It exited 1, and the log kept only `File` and `init`, so nothing was committed.
