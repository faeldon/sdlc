DECISION: READY

**Why:** Both fixes are built and tested: the scratch-directory move the intent asks for, and your R1 heredoc citation. All three round 2 reviewers passed it, the round 1 change on R1 is resolved, and `build/round-2.gate.md` records a PASS for `./check.sh --round`, which is round scope.

**Open items**
- None.

**Decisions to confirm**
- None. `decisions.md` holds only R1, your direction, and it is built.

**What the person should see at the landing**
- SHOWN: R1's tests are in `tests/test_evidence_record.py`, not `tests/test_evidence.py` as you named — the latter tests this repo's retro evidence script.
- SHOWN: If a session ran only the heredoc part of a citation and never the line after `EOF`, the citation still passes on the heredoc part — it did before too, since the script can't tell that line from pasted output. A citation that matches no call either way is still refused.
- SHOWN: Only the system temp folder (`<tmp>/…`) counts as scratch — a failed move elsewhere, such as under `/private/tmp`, would still be read as leaving the session away. This matches the intent's scope.
- SHOWN: A worktree of this repo kept by hand under the temp folder, outside the main checkout, would be read as scratch — the plugin's own worktrees never sit there.

**For the person at ship**
- Look first at `_cited()` and the `longer != command` branch in `_judged()` in `plugins/factory/scripts/evidence.py`. They decide when lines after `EOF` count as part of the command.
- Then look at `_scratch()` and the failed-call branch of `_home_walk()`, which widen which citations pass.
- I found no published interface change. `cited_commands()` still returns the text through `EOF`, so its caller in `factory.py` works as before.
- The behaviour reviewer checked a shortened version of 542's shape. The builder and the code reviewer report replaying 542's real reply.

- IMPACT: patch — the factory's evidence check now accepts two kinds of citation it wrongly refused, and nothing a host does has to change.
