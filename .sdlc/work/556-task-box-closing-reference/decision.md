DECISION: READY

**Why**
All five round-1 reviews (code, test, security, docs, behaviour) pass, and the round's gate record is green. Every Outcome item in the intent is built and tested, and I found no open decision, `notes.md` or departure from the Approach.

**Open items**
None. No reviewer asked for a change.

**Decisions to confirm**
None. There is no `decisions.md` and there are no open defaults.

**For the person at ship**
- Look first at `TASK_BOX` and `LIST_MARKERS` in `scripts/trackers/github.py`. A `*` marker is named only when a box follows it, which keeps long runs of `*` from matching slowly.
- The test reviewer left one nit (F1 in `findings.md`, `tests/test_pull_request.py:445`): no test would catch a `*` being added back to `[-+*]`, which would make matching very slow.
- Nobody tried on GitHub whether it closes an issue through a task box. The intent says this isn't needed, since the reference is quoted either way.
- The change touches no published interface.

- IMPACT: patch — a pull request the plugin writes now also quotes a reference that follows a closing keyword and a task-list box, and nobody has to do anything differently.
