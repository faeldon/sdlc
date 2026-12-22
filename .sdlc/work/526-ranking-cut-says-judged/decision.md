DECISION: READY

**Why:** The one code change, in `ranking_block()`, does what the intent asks. It counts only the cut seeds whose `by` is `judged`, adds nothing when there are none, and leaves the hash, `lines` and `--begin` alone. All five reviews in round 1 pass with no findings or nits, the tests cover both forms of the line, and the round-scoped gate is green.

**Open items:** none.

**Decisions to confirm:** none. There is no `decisions.md`.

**Undone items:** none. There is no `notes.md`.

**What the person should see at the landing**
- SHOWN: the judged count relies on the supervisor's own `named` or `judged` label, and the security reviewer saw no check of a `named` label against `--seeds` — a seed wrongly labelled `named` past the cut would not be counted. The intent asks for the count to come from `by`, and the reviewer asked for no change.

**For the person at ship**
- Look first at `ranking_block()` in `plugins/factory/scripts/autopilot.py`.
- In `tests/test_autopilot.py`, the builder changed the data of the existing test `test_a_long_ranking_never_hides_the_bounds`: its 10 cut seeds are now `named`, not `judged`. Its assertion on the line is unchanged.
- The only interface touched is the text of autopilot's WAIT preview. The intent's *Affected* contracts approve it: what the yes shows changes, not what it approves.
- The gate run was `./check.sh --round`, so the full `./check.sh` is still the landing's.

- IMPACT: patch — autopilot's question now says how many of the seeds past the cut the supervisor judged in scope; nobody has to do anything differently.
