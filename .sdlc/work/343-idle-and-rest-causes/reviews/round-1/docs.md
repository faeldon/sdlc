VERDICT: PASS

## Notes
- NIT: docs/FEATURES.md:188: the `Sdlc-Lead` entry mentions only the ready-and-waiting split. It's still true, but it could add that a factory change's idle time is split by cause too {docs S low}

**Done well:**
- The *Metrics* section of `docs/REFERENCE.md` was rewritten to match the code. It now says six `wait_*` fields, with `wait_gate` in its place.
- It gives the real conditions for the idle split (`source=runs`, with events) and the round cut-off for the round gates.
- It says how commits from before this change are read: `wait_gate`'s share is taken only over lines that carry it.
- It names `idle_split=failed` and `process.lead.idle_causes`, and the `scripts/metrics.py` docstring matches it.

**Other docs checked:** `AGENTS.md`'s mentions of `_ready_split()`, the train log and `factory_records.py` are still true. A grep for the lead-time, ready-wait and record names found nothing in `README.md` or `docs/CONTRIBUTING.md` that this diff makes false.

**What I read:**
- **Change folder:** `intent.md`, `spec.md`, `plan.md`, `notes.md` and `build/round-1.md`. There was no `decisions.md`.
- **Diff:** `git status`, `git diff --stat`, and `git diff -- docs scripts`. I didn't read the test diffs, since no doc claim depends on them.
- **Docs:** targeted `grep` and `sed` reads of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, not each file end to end. I also checked `docs/FEATURES.md`, `docs/PROCESS.md`, `plugins/factory/README.md`, `.sdlc/*.md` and the skill files for the same terms.
