I fixed the one kept change (C3) by changing the words. I didn't make a round's opening refuse or ask first. The full `check` passed on the final tree.

**The problem was real.** `cmd_patch` records the round's `UNTRACKED:` lines before it shows the words. So the round that showed them opened with the file still there, and removing the file inside that round never lets the change land.

## What changed
- **The words:** `BEFORE_WAY` now says "keep a copy of each outside the worktree and remove it here before the next patch round opens, for that round to add it back, or leave it out". A comment beside it says why the removal has to come before the next round opens.
- **The docs** now say the same, each in its own words:
  - the `unmade_said()` docstring;
  - the factory README passage, which adds that a round opening with the file still there counts it as there before it too;
  - `patch-round.md`, which tells the skill that the round that showed the line opened with the file there, so it can't add it back itself.
- **The follow-the-words test** now also checks that the signal says "remove it here before the next patch round opens".
- **A new test**, `test_a_file_there_before_a_round_removed_inside_the_next_is_refused_again`, removes the file only after round 2 has opened. The change is refused again, in the same words and still naming round 1, with nothing committed or staged and the worktree left as it was. It names round 1 because round 2 wrote back the same content, so its own diff doesn't hold the file; I first expected round 2, and that first run failed until I fixed the expectation. This test pins why the words now say "before".

## Decision
- DECISION: [default: spec] Fix C3 with the words alone, with no refusal or question when a round opens? Going ahead with the words unless told otherwise.
  - OPTION: words alone — keeps the intent's "adds no refusal" and `cmd_patch`'s rule that it refuses nothing for edits no round made (780); a person who ignores the words still loses nothing, the landing refuses again with the same way out
  - OPTION: `cmd_patch` refuses to open while a `before` path is there, naming the words — makes the trap impossible; adds a refusal the intent rules out and changes 780's contract for opening a round
  - WHY: the intent's Adds or removes says "It adds no refusal", and the reviewer offered "the words, or the opening" as fixes

## Prove it can fail
- **Approach 2 (the new wording):** I put back round 1's wording in `BEFORE_WAY`. My first run of the test still passed, because the wording check was in a test edit of mine that never got applied. I added the check while the old wording was still in place and ran again: it failed on its assertion. I restored the wording and it passed.
- **The new test:** it breaks no code. It pins behaviour that already holds (a round that opens with the file there counts it as there before it), which is why the words must say "before the next patch round opens".

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_land_base.py -k "there_before_a_round or following_the_words or removed_inside_the_next"`:
  - the new test's first run failed: the refusal named round 1 where I expected round 2;
  - after I fixed the expectation, 4 passed;
  - with the old wording put back, `-k following_the_words` passed before I added the wording check (1 passed), then failed once it was added (1 failed);
  - once the wording was restored, 4 passed.
- `ruff check plugins tests`: clean. `ruff format --check plugins tests`: 317 files already formatted.
- `git grep -n "added back by a\|have a patch round add it back" -- plugins docs README.md` found only the `unmade_said()` docstring, which is now fixed.
- `factory.py check 828` ran twice, the second time after that docstring edit, and both runs ended `✔ Validation passed`.
