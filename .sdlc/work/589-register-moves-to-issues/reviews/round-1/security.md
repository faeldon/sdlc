VERDICT: PASS

## Notes

**Trust boundaries and threats (STRIDE)**

- **The register file is posted to GitHub.**
  - *Information disclosure:* the entries are already committed in the same repo, so the issues on that repo can be read by the same people who can read the file. Design notes are never posted. `_move_plan()` only lists them under `notes`. No fake-GitHub call body in R14's test holds `<!-- sdlc:notes:`, and the preview says that notes stay local.
  - The preview names the target `owner/name` and says "everyone, if it is public". It also shows the config diff, so the person sees exactly what the yes covers.
- **GitHub's answer is read back** (`fresh()` → `view()`).
  - *Spoofing/tampering:* `view()` only accepts entry and notes markers whose author is OWNER, MEMBER or COLLABORATOR (`TRUSTED`). An outsider's comment can't plant an id that turns into `filed` (skipped), `update` (overwritten) or `retire`.
  - Ids taken from markers have to match `MARK_RE`'s `\d{4}-\d{2}-\d{2}-\d+` before they reach `git log -S "## [<id>]"` in `before()`. That call is list-form `subprocess`, with no shell.
- **The `--approved` key** (*elevation of privilege*): it is a digest of every text that gets filed or updated, the edited config, the land mode, the base and the subject.
  - A changed register asks the question again. A dropped entry changes the digest, so a pr-mode retire can't ride on an older yes.
  - D1/D2 reuse the stored `terms` only for the `finishes` state, which fast-forwards and files nothing.
- **The script writes `.sdlc/config.toml`** (*tampering*): `_backend_edit()` checks its result by re-parsing it with `tomllib`. The result must equal the old config with only `register.backend` changed, so regex quirks can't slip another key in. Paths are fixed: they come from `HOST_DIR` and `work_rel()`, never from input, and are passed with `--literal-pathspecs`.
- **Destructive operations:**
  - In pr mode, a retire closes issues as not planned. That can be undone by reopening them, the preview lists each one, and the key covers them.
  - The forced push still goes through `_push_change()`'s lease, and the widened `RECORD_BRANCH_RE` only allows `sdlc-register-<hex7>`, so the base branch is still refused.
  - A refused local commit restores both paths from `HEAD`. A failed pr-mode run restores them unless the record says the checkout was already cleared.
- **Unchanged:** no new dependency, no `gh` call from core, and nothing secret in the code or in the change's artifacts.

**Low / Info**

- Low: entry text becomes issue comments as it stands, so an `@login` in an older entry notifies that user when it is filed. This is how `inbox-commit` already behaves on issues; the move only does it in bulk. Closing keywords in comments don't close anything.
- Info: setup's new rule `Bash(... sdlc.py register *)` uses a wildcard, so a model could run `--approved <key>` with no dialog. This is the same as the existing `setup-commit`, `retro-commit` and `inbox-commit` rules: the key ties the run to what the check showed, and the yes is enforced by the skill's WAIT, not by the script. Nothing new is weakened.
- Info: `moving()` marks `filed` ids (already on GitHub word for word) as `move:<id>` too. A later pr-mode refresh could then update or retire an entry that a teammate filed during an earlier stretch on issues. That only follows the base branch's register, which is the intended source of truth, so it is not a security issue.
- Info: in pr mode, issues are filed before the pull request merges. If the pull request is closed unmerged, those issues stay on GitHub. Nothing reads them while the base branch says `file`. The spec accepts this and the report says so.

**Done well:** every refusal comes before the first write, and the tests check it. Untrusted GitHub comments are filtered by association. The key changes with any change to the register, so an old yes can't be reused. The config edit is checked by parsing it again.

**Checked and ran:**
- Read `intent.md`, `spec.md`, `decisions.md` and the full diff: `scripts/sdlc.py`, `register_github.py`, `closing.py`, `run_records.py`, `skills/setup/SKILL.md`, `skills/setup/register.md` and `AGENTS.md`.
- Read `view()`'s `TRUSTED` filter, `filed_notes()`, `_setup_commit()`, `cmd_take_notes()` and `notes_to_return()`, and confirmed that the new local-notes fallback in `seed_notes()` reaches no path that posts notes. `post_notes()` is called only from filing.
- The gate record (`build/round-1.gate.md`) is a PASS at round scope.
- Ran `uv run --group dev pytest tests/test_register_move.py -q -n 1`: 34 passed.
