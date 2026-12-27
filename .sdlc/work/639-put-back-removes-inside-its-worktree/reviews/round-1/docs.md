VERDICT: PASS

The diff changes `train.py` internals only. It adds a helper that decides whether a left path may be removed. The put-back reports a refusal as a `why` instead of a traceback. The docs I read say nothing about how a put-back removes left paths, so none of them is now false.

## Notes
- NIT: plugins/factory/README.md:370: docs {docs S low}. A line there describes what the put-back keeps. It could mention that a left path that is a directory or sits under a symlink now refuses with a named `why`. This is optional, and the bar for a doc change isn't met.
- Done well: the change adds no public surface, and the docstrings state the new behaviour. They cite 639 and name the helper each caller uses.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I grepped them, and `plugins/factory/README.md` and `docs/PROCESS.md`, for put-back, unlink, `_clear` and `_give_back`. I read the `train.py` diff and `intent.md`.
- I didn't open `tests/test_train.py`. I didn't run the gate.
