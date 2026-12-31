VERDICT: PASS

## Notes

I found no Critical or High issues in the rebased change. The one conflict fixed during landing (`tests/test_stage_lifecycle.py`, the `NAMES` list) only changes a list in a test, so it has no security effect.

**Trust boundaries reviewed, using STRIDE**

- **The new `finish` step (`_finish_landed()`, `landing.py`).** It runs before `_close_guards()`, so the per-step guards don't run on this path. That is safe, for three reasons:
  - A member reaches `landed` only after a close that did pass those guards, under the train's yes.
  - `close_gone()` first checks that the base branch's first-parent line still holds `Close <name>`. If the base was moved back by hand, the change is refused and never merged or closed a second time.
  - `_approved()` passes `--approved` only when close's deploy and cleanup are exactly what the landing's yes named. Any other deploy or cleanup stops and goes to `/sdlc:close`, which asks.
  - **Elevation of privilege:** someone could hand-edit the train state in the git common dir to mark a change `landed`. That gets them nothing: the change's `Close` must really be on the base, and close's own question still guards any deploy or cleanup. This is same-user state anyway, not a trust boundary.
- **The git reads (`close_gone()`, `close_on_trunk()`, `unknown_fixes()`).**
  - Every argument goes in as a list, with no shell.
  - `base` and `trunk` get a `refs/heads/` prefix, so they can't be read as an option. They come from the train state or the base branch's config.
  - The `--grep` pattern is built from a change's `NNN-slug` without escaping, as the existing `put_back()` already did. There is nothing to exploit.
  - `git show -s <close>` reads its sha either from `close_on_trunk()` (git's own output) or from the change's `PROPOSALS` entry, which only the plugin writes. Info only.
- **`archive()` in the GitHub tracker.** Before, a closed issue was taken as archived whenever the change was `completed`. Now it is taken as archived only when its text and managed labels match.
  - **Tampering:** the only new outcome is one more `gh issue edit` on the change's own issue. The body goes in on stdin (`--body-file -`), so it can't inject anything.
  - The part of an issue someone else filed is kept, as before (`_kept()`, 585 R8).
  - `_reconcile()` still removes only managed labels.
  - The rules for a dropped change (`not planned`) are unchanged.
- **`status --json`'s `ready` and `train_of()`'s `unfinished`.** Both only read, and only change names and booleans come out. No secret or personal data.
- **`fixes_unknown` kept in the `PROPOSALS` entry (`_keep_unknown()`).** It holds bug ids and a fixed reason sentence. That is not sensitive, and it is plugin-owned state.
- **Skill side files (`resume.md`, `steps.md`).** Prose only: no new bash command, no `allowed-tools` rule and no push. The new `finish` step reuses `land {change} --close`, which already existed.
- **Destructive operations.** There is no new push, force or delete. The finish reruns close, which resumes from its own record and pushes nothing twice, and the R1 check stops a re-merge.

**Low / Info**

- `close_gone()` (factory) and `close_on_trunk()` (`sdlc.py`) are two copies of the same git read, because neither script imports the other. Nothing pins the two together. That is a correctness concern, not a security one, and the round-2 reviewers already raised it.

**What I checked and ran**

- **Read:** the intent, `decisions.md` (D1, D2 and direction R1), `build/land-1.md`, my round-2 review, and the code diff from `4a14d607…HEAD` for `scripts/`, `plugins/factory/scripts/` and the land skill's side files.
- **Also read:** the GitHub tracker's `archive()` and `_settle()`, `landing._approved()`, and where `_land_close_step()` sends a landed member compared with where `_close_guards()` runs.
- **Gate:** `build/land-1.gate.md` says `GATE: PASS` (`./check.sh --remote`, exit 0).
- **Secrets:** I searched the change's added lines for token prefixes, private-key headers, home paths and inline credentials. There were no matches.
- **Tests:** `pytest -q tests/test_train.py tests/test_register_github.py -k "landed or unfinished or finish"`: 29 passed.
