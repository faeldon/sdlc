DECISION: READY

**Why:** Every Outcome point is built and covered by a test that would fail on revert. The gate is green (`./check.sh`, exit 0), and all five reviewers returned PASS. The `Fallback:` reason goes through `_placeholders()`, and `remote_reason()` takes a single line, so a remote can't forge record lines or change a verdict. The mirror update is a deploy step with no test the repo could run in its place, so nothing here stands in for a test.

**Open items:** None. The three reviewer nits are all `minor` in `findings.md`. They are a note about remote scripts other than this repo's own, no test for an empty reason, and an uneven line wrap in the factory README.

**Decisions to confirm:** None. There is no `decisions.md`, so no blocking decision or open default exists.

- SHOWN: the install step's 4-minute cap (`timeout-minutes: 4` in `gate.yml`) trades rare slow-but-passing installs (up to 504 s seen) for an early fallback. — a stalled install now ends the run in minutes instead of 27, and it still reads as 75, never red.
- SHOWN: this change edits `gate.yml`, so every remote gate falls back until the mirror's copy matches. — the fallback is expected and now says why on the record.
- PERSON: update the mirror's `gate.yml` to this tree's copy right after landing, by the step in `docs/CONTRIBUTING.md`, *The round gate off this machine*. The maintainer does this.

**For the person at ship:**
- Look first at `_gate_step()` and `remote_reason()` in `plugins/factory/scripts/factory.py`. The parser matches the text `tests/remote_gate.py:803` prints.
- Then look at `timeout-minutes: 4` on the playwright step in `.github/workflows/gate.yml`.
- The change touches no published interface.

- IMPACT: patch — a fallback's gate record and its JSON `why` now say why it fell back, and a stalled install ends sooner. Nothing anyone holding the previous release has to do differently.

`notes.md` doesn't exist, so there are no undone items.
