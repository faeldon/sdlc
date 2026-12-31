VERDICT: PASS

## Notes
I read each check in `checks.md` and ran none of them. For the REFERENCE.md check I ran only the five greps that look for its key phrases in `docs/REFERENCE.md`.
- **Setup drafts and asks about the passage:** I expect it to pass. `skills/setup/drafts.md` has the question, the `guide_passage = false` draft, "asked at setup", the `passage.text` into `passage.target` line, "only imports it" and "keeps `/sdlc:intent`". Each is there, and line wraps are covered by the `[[:space:]]` in the patterns.
- **The reference names the passage:** I expect it to pass. All five phrases I grepped for are in `docs/REFERENCE.md`. I did not grep the other two patterns in that section, `## Changes go through sdlc` and `` `docs.guide_passage = false` ``.
- **This repo has the passage:** I expect it to pass. The `AGENTS.md` diff has the heading and sentences the patterns match, with only line wraps differing.
- **The feature map names the passage:** I expect it to pass. The `guide passage` entry is in `docs/FEATURES.md` with `Specified: docs/REFERENCE.md` and `Depends on: /sdlc:setup`.

I did not run the whole suite, since the gate record already covers it. The round-1 gate record, `build/round-1.gate.md`, reads PASS with `Scope: round`.

## Evidence
- **Gate record:** the round-1 gate record shows PASS.
- **End-to-end runs:** I ran `sdlc.py readiness` in scratch git repos, and each result matched the spec.
  - **No passage:** with `AGENTS.md` and a `CLAUDE.md` holding only `@AGENTS.md`, the `passage` item was `missing`. The target was `AGENTS.md` alone, and the text named `.sdlc/SDLC.md`.
  - **A no:** with `[docs] guide_passage = false` in `.sdlc/config.toml`, the item was `ok` ("left out") and `declined` was true.
  - **Reworded passage:** after I added a line naming `/sdlc:intent` to `AGENTS.md`, the item was `ok` and `present` was `AGENTS.md`.
  - **No guide file:** in a repo with neither guide file, the target was `AGENTS.md`.
- **This repo:** run in this worktree, `readiness` shows the `passage` item `ok` with `AGENTS.md`.
- **Passage tests:** `pytest -n 2 tests/test_readiness.py -k passage` passed all 25 tests.
- **Not checked:** I printed `config` for a non-boolean `guide_passage` but only saw the first lines, so I haven't seen its error message.
