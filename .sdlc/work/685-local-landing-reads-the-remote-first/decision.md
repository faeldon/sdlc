DECISION: ESCALATE

**Why:** The change is built and tested as the spec asks. Round 2 is all `VERDICT: PASS`, round 1's one kept change (`behind` missing from `docs/REFERENCE.md`) is fixed, and the round-2 gate is green. I escalate on one thing only: the security reviewer's Medium finding about config read before the pull is still open. It isn't in `findings.md` or `notes.md`, and the person should decide it before this lands. I judged the two real-close steps as done by the maintainer. Neither stands in for a test the repo could run, because `tests/test_base_pull.py` covers those states against local bare remotes.

**Open items**
- security: Medium, carried from round 1 and not reworked. `close --check`'s question names the deploy and cleanup commands from the base's config before the pull. The run reads them after the pull.

**Decisions to confirm**
- SETTLED: D1: Spec R2 says `tip` is `R`, and the Design's step 5 has the pull report the tip it fetched. Round 1 and 2 reviews raised nothing against it, and the build matches the spec.
- SETTLED: D2: Spec R8 treats a remote that can't be read as `unreadable`, refusing only a landing that pushes. A failed fetch after a successful `ls-remote` is that same case, so the spec answers it.
- SETTLED: D3: Spec R2 asks for one shape with a single `commits` number. Design step 5 puts both counts in `why` for `diverged`, and `tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape` checks the shape.

**Other reasons to escalate**
- ESCALATED: look: scripts/closing.py: `close --check`'s question and the run's deploy and cleanup config (`_config_at()`) — the question names the commands from the base before the pull, and the run reads them after it. A commit pushed to the remote's base in between could change those commands under a yes given for the old ones. The person decides whether to accept this as built, file it, or send it back. Security's fix is to refuse when the commands change across the pull, or to have `--check` read them at the remote's tip.
  - RISK: medium: a host command run on close or deploy may differ from the one the person approved. Only someone who can already push to the base can cause it.

**What the person should see at the landing**
- SHOWN: A close or release now reads the remote and can refuse before its merge (diverged, left behind, unreadable while pushing). Before, it would merge and diverge. — this is the intended outcome of 685.
- SHOWN: A release that pulled new commits stops and releases nothing, and the person runs `/sdlc:release` again. — the yes is exact, so the release never includes commits the question didn't show.
- SHOWN: Round 2 left two release-skill and close-skill wording nits unfixed, filed as `minor` in `findings.md`. — docs only, no behaviour.

**A check only the person runs**
- PERSON: One real `/sdlc:close --check` after pushing an empty commit to `origin/main` from another clone. It should show `pull.state: behind` and a refusal pointing to `/sdlc:ship`. After ship, the close should land and push with no `push_failed`. The maintainer runs it.

**For the person at ship**
- Look first at `landing_pull()` and `_landing_refusals()` in `scripts/closing.py`, a sensitive path.
- The change touches no published interface the person hasn't approved. It adds a `pull` key to `close` and `release` JSON, which the spec's R2 names.

- IMPACT: patch — a local close or release now refuses cleanly before its merge when the remote moved. Nothing a holder of the previous release has to do differently, and no new capability.

**Undone items**
- UNDONE: pre-existing: scripts/closing.py:2421: `_remote_tip()` takes the first line of a tail-matched `ls-remote` rather than the line whose refname is exactly `refs/heads/<branch>` → nit: scripts/closing.py: `_remote_tip()` should take the `ls-remote` line whose refname is exactly `refs/heads/<branch>` {correctness S med}
