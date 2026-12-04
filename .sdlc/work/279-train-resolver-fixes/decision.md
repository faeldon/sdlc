DECISION: READY

**Why:** All five round-1 reviews (code, test, security, docs, behaviour) are `VERDICT: PASS`, with no open CHANGE, Critical or High finding. The intent's outcomes are built as written and tested. They cover the Edit-tool sentence in both briefs, the refusal that names a sed backup, and `failed` clearing on a later success. The one remaining note is a minor wording inconsistency, listed under Undone items.

**Open items:** None.

**Decisions to confirm**
- SETTLED: D1: the intent's Outcome says the refusal names "the backups to delete" and its Constraints never have the script touch a worktree. The build only names the backup, which deletes nothing.

**For the person at ship:** Look first at `plugins/factory/scripts/landing.py`, which is `[review] sensitive`. Check two things there:
- The stray-path refusal that recognises `-E`, `-e` and `.bak` backups.
- The clearing of `failed` on a later successful `resolve --continue` or rerun `commit`. Confirm that a person-chosen ejection is never undone by a later success.

The change touches no published interface.

- IMPACT: patch — a train now recovers from a fixed refusal and names its stray sed backups; nothing anyone holding the previous release must do differently.

**Undone items**
- UNDONE: `cmd_resolve()`'s conflict-marker refusal names `sdlc.py resolve <n> --continue` (and `--abort`, for a ship by hand) as its way on, where its sibling refusals name `factory.py resolve <n> --continue, or eject <n>`: in a train, `sdlc.py`'s `--continue` finishes the rebase without the train's own record of the stack, so the factory's is the way on that works. → seed: Name the factory's resolve --continue in cmd_resolve's conflict-marker refusal for a train change
