DECISION: READY

**Why:** Both round-2 changes were made: `git.base` is now narrowed to the unset and refused cases, and the CONTRIBUTING `land_facts` bullet is re-wrapped. All five round-2 reviewers voted PASS, and the gate record is `GATE: PASS`. No Critical or High finding is open, and `decisions.md` has no blocking line. Only minor nits and one note remain.

**Open items**
- None. The remaining nits are minor and none asks for a change.

**Decisions to confirm**
- SETTLED: D1: The builder's choice is already in the code. `_notes_posted()` counts an older identical member comment as landed, and the round-2 security review checked it. It adds no exposure because only member comments count, and the spec's "nothing is posted twice" rule asks for exactly this.
- SETTLED: D2: The text at `docs/REFERENCE.md:543-547` still holds. It says "last 90 days" and "a recommendation only when they settle it", and a capped read gives no recommendation. The round-2 docs reviewer read that paragraph and raised no edit. Both the `land_facts` docstring and CONTRIBUTING state the cap.

**What the person should see at the landing**
- SHOWN: The `git.base` readiness item now asks only when the base is unset or refused. A base that is set but absent from the clone reads `ok` and is not asked about. — This is a behaviour change to setup's `complete`, and tests pin it.
- SHOWN: A rerun after a stopped run now resends a verdict or notes post that isn't on the issue, when an older one is there. `docs/REFERENCE.md:1368` doesn't say so (nit F7, minor). — The paragraph's claim that a stopped run "writes nothing twice and finishes" is still true.

**For the person at ship:** Look first at `scripts/register_github.py` (`post_verdict()` and `post_notes()`/`_notes_posted()`), `scripts/trackers/github.py` (`land_facts`, whose commit reads stop at 10 pages), and `cmd_readiness()` in `scripts/sdlc.py`. No published interface is newly touched.

- IMPACT: patch — setup and the GitHub register behave better on reruns and on busy or fresh repos, and nothing anyone holds has to change.

- UNDONE: `register_github.view()` keeps the *first* notes comment a member wrote for an entry (`setdefault`), so `entries --notes` on an issues register shows the oldest notes once newer ones are posted. 621's `post_notes()` reads every notes comment (`_notes_posted()`) so its rerun check isn't fooled by that, but the reader itself still shows the oldest. → nit: scripts/register_github.py: `view()` keeps the first notes comment, not the newest {correctness S med}
