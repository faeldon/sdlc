VERDICT: PASS

## Notes

I read each `checks.md` section against the files and ran none of them. All four should pass.

- **The clause uses the script's words:** I expect it to pass.
  - `drafts.md` line 296 names `auto_merge.preview`.
  - Step 5's bash block reads `sdlc.py allow-auto-merge --repo <repo>`.
  - Step 2 says `turned on in <repo> with your yes`, wrapped across a line break, which the `-z` pattern allows.
  - No "for the whole repo" is left in `drafts.md`. My grep for "whole" found only unrelated uses.
- **Auto-merge without a commit:** I expect it to pass. Step 5 holds both required sentences: "write runs whenever the chosen yes carried `offer`, whether or not `setup-commit` ran" and "still runs when Step 4's `--check` refused and the yes approved no commit".
- **Step 6 names the repo:** I expect it to pass. Both phrases are in Step 6: "whether auto-merge will work in `<repo>`" and "changed on GitHub in `<repo>` while the files stay uncommitted".
- **The docs name the repo:** I expect it to pass.
  - `REFERENCE.md` has `"Allow auto-merge" in <owner/name>'s settings`, `allow-auto-merge --repo <owner/name>` and "with or without setup's commit".
  - `CONTRIBUTING.md` has `delete_branch, repo, signed_in`, `allow_auto_merge(repo, timeout)` and "writing to that repo alone".
  - Neither doc still has `allow_auto_merge(timeout)`.

`skills/setup/SKILL.md` is 150 lines, within its limit.

The landing's conflict was in `docs/CONTRIBUTING.md`. The merged passage reads correctly: the settings dict includes `repo`, and `allow_auto_merge(repo, timeout)` is documented. The resolution adds no behaviour.

## Evidence

- **Gate:** `build/land-1.gate.md` is `GATE: PASS` (`./check.sh --remote`, exit 0). I did not run the gate again.
- **Diff:** I read the whole diff from 8c755b21. These match the spec:
  - The tracker now reads `nameWithOwner` in the same query and returns `repo`.
  - `_pr_defaults` gives `repo`, `offer` and `preview` only when the setting is off, the account is an admin and the name was read. Otherwise `do` says the name couldn't be read.
  - `cmd_allow_auto_merge` takes a required `--repo`. It refuses a name not shaped `owner/name`, and it refuses when GitHub reads another repo, case aside. It does both before the already-on check and before any write. It then patches `repos/{repo}` explicitly.
- **Targeted tests:** I ran `pytest -k "allow_auto_merge or pr_defaults"` on `tests/test_pull_request.py` and `tests/test_pull_review.py`. All 16 passed.
- **End to end:** I ran the setup path through those tests, which drive the command against `fake_gh`. They cover:
  - turning the setting on with one PATCH to `repos/<name>`;
  - doing nothing when it is already on;
  - the refusal cases;
  - a missing `--repo` rejected by the parser;
  - a name not shaped `owner/name`;
  - another repo than the one named.

  I did not run the skill's interactive setup flow itself.
