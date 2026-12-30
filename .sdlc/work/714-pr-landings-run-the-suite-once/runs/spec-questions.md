
Resolved:
- **Where the lookup runs and what keeps a failure from skipping the tests:** a job of its own, `scope`, that runs only on a push to the base branch. `linux` and `windows` run unless all of three hold: `!cancelled()`, a push to the base, and `scope`'s output being `true`. `continue-on-error` keeps a crashing lookup from turning `main` red (R3, R4).
- **Script or YAML:** a script, `tests/ci_skip.py`, with a pure `decide()` the suite tests (R5–R8).
- **Read scopes:** `pull-requests: read` (the commit's pull requests) and `checks: read` (check runs), with `contents: read`, on the `scope` job alone. I took these from GitHub's endpoint permissions, not from a live run, so the first run (Verification) confirms them.
- **The design notes:**
  - Each "decided by the person" point is R1–R5.
  - "Match on the tree" is R5.
  - "A failed needs job skips" is R4 and R7.
  - Release and retrospective pull requests matched is R5.
  - The read-only token is R3.
  - Testable script is R5–R8.
  - Names in step is R1.
  - "Red suite after the pull request opens" and "waits while Actions is down" are accepted costs in Design, with no requirement, since there is nothing to check.
  - "First landing covers 708's step" is in Verification.
- **Intent and notes:** no conflict. The notes' decision ("CI's run on `main` after a merged pull request is skipped") is broader than the intent's tree condition. The intent wins and the spec keeps the tree match.
- **Nits:** none were offered on these paths, so none were taken.

Left for you:
- **Should `pr_rest` also run the static tests** (`pytest -q -p no:cacheprovider --static`, about 2 s)? Your seed said only the two validates, and I drafted that. Adding them would stop a red tip before its pull request opens, saving a round of CI on both runners and a patch round, for about 2 s at every pull-request tip. Either way it's a one-line config change.
- **Direct landing held back by `head != pushed` (R5), which you didn't ask for.** A direct landing whose pushed commit GitHub marks as the pull request's merge would otherwise match the tree and be skipped. That's sound, since it's the exact tree that passed, but your Outcome says a direct landing runs in full, so I kept it out. Say if you'd rather let it skip.
- **R10, adding `tests/ci_skip.py` to `[review] sensitive`, wasn't in the intent.** I added it because the list already names the other gate helpers. Drop it if you'd rather keep the change to what you named.
