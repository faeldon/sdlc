VERDICT: PASS

No CHANGE lines. The docs I read are still true after this diff.

## Notes
- NIT: plugins/factory/README.md:251: the new bullet is long and carries a lot of detail (the full list of conditions that bring back the whole reviewer list). It could be split into two bullets. {docs S low}

Done well:
- The README bullet says what the new record is (`build/round-<N>.answered.md`), who reads it, when it is trusted (only while the ledger vouches for it), and every condition that brings back the full reviewer list.
- The file-tree entry for the new record sits next to the `.files` entry it relates to.

Read:
- The diff stat and the `README.md` and `prompts/review.md` diffs.
- The change's `intent.md`.
- Greps of `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, the root `README.md` and `AGENTS.md` for mentions of narrowed rounds, restarts or the `.files` snapshots. None describes the review set per round, so none is made false.

Not checked: I did not read the `factory.py` or `run_state.py` code to confirm the README's claims (the `ANSWER_DELTA_PATHS` value of 5, and that a restart's round is always reviewed in full).
