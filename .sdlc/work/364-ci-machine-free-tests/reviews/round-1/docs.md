VERDICT: PASS

- PREEXISTING: [context] docs/REFERENCE.md:658: lines 658-659, 680, 696, 706, 710, 752, 762, 816 and 1303 still call the change-folder and register audit `check` (`sdlc.py check`). Line 577 says it was renamed to `sdlc.py vet` with no alias, so each of these should say `vet`. The `[commands] check` mentions elsewhere are correct and stay.

The diff touches only `tests/test_evidence_record.py` and `tests/test_factory_ui.py`. It changes no command, flag, key, path, default or behaviour that a doc describes, and it adds nothing a reader needs to look up. `AGENTS.md`'s lines on the gate and CI, and `docs/CONTRIBUTING.md`'s *The gate* section, still hold. No stale lines were named.

## Notes

- NIT: docs/REFERENCE.md:1244: the `- **none**:` tracker bullet is separated from the `github` and `command` bullets by the CI and upstream paragraphs; move it up after line 1214 {docs S low}

**Done well:** the new comments in both tests say why the value is pinned (the temp dir in one, the slot pool and cores in the other). The reason stays next to the code, so no doc has to repeat it.

**Read:** `intent.md` (Tier 1, so there is no spec or plan, and there is no `decisions.md`), `build/round-1.gate.md` and the diff. I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`.

**Commands run:** `git status`, `git diff HEAD`, `wc -l`, and `grep` over the four docs, `.github/workflows/check.yml` and `scripts/sdlc.py`. I did not run the gate or any tests.
