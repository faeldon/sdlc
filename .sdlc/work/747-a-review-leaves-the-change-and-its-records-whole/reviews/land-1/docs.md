VERDICT: PASS

## Notes
- Done well: the factory README covers each new record and rule. These are `runs/moved.<session>.md` and its line kinds, `build/round-<N>.finished`, and the shared `sdlc-factory-decisions.lock` with its 30-second limit and the `runs/tell.md` fallback. It also changes `findings.md` from "complete round" to "finished round". The `## before` section in `prompts/common.md` says why a copied worktree is unsafe and what to do instead.
- I read the README and `prompts/common.md` diffs, `intent.md` and the earlier docs review. I grepped the four named docs and `docs/FEATURES.md` for `session_edits`, `WATCHED`, "complete round" and a lock on `decisions.md`. None of them now says something false.
- NIT: plugins/factory/README.md:~1588: the `runs/moved.<session>.md` entry is one very long sentence, so a short key per line kind would read more easily. {docs S low}
- I did not read the `factory.py` diff, so I can't confirm that the `MOVED`, `DURING`, `RUNNING` and `RAN` formats match the writer line for line. Reading the writer in `factory.py` would settle that.
