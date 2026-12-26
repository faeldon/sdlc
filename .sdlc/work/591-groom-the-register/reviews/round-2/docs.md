VERDICT: PASS

The rework fixes the noise in the moved-seed reading. `_cites_path()` now ignores any path under `work_rel()` unless the seed cites it from that folder, so a bare `plan.md` or `inbox.md` isn't moved by a landing. The groom fixture also has a change that lands `.sdlc/work/001-edit-store/plan.md`. A test covers a bare `plan.md` and a bare `inbox.md`. I read the code and the test setup but did not run the tests.

The docs match the diff. I found no new false line in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md`. The REFERENCE paragraph on grooming doesn't claim a rule the fix changes.

## Notes
- NIT: docs/REFERENCE.md:1243: the "Grooming the register" paragraph says `inbox-commit --groomed` records the groom, but the later "Filing, changing and retiring an entry" section never mentions the `--groomed` flag. {docs S low}
- NIT: docs/REFERENCE.md:1232: the paragraph is one long block that runs the facts, the proposal and the recording together. Splitting it into two would read better. {docs S low}
- Done well: the `_cites_path()` docstring says why a bare `plan.md` isn't moved, and the REFERENCE paragraph covers both the git and GitHub-issues recording.
- Read: `AGENTS.md`, `docs/REFERENCE.md` (the grooming paragraphs and the trailer section), `scripts/sdlc.py` (`_cites_path`), `tests/test_groom.py` (the fixture and the new test). Ran only `git status` and greps.
