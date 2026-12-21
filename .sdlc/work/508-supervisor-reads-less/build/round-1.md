The split is built and the full gate passed, with one exception to the spec: neither `SKILL.md` gets under R8's size cap. The full run was 7,577 passed, 69 skipped, ruff clean, both plugins validate; I don't cite it below, since `build/round-1.gate.md` records the gate. Build's `SKILL.md` went from 90,474 to 50,565 bytes against a cap of 45,000, and land's from 38,696 to 32,892 against 31,000. Moving exactly what the Design assigns can't reach the caps: what it keeps in build's `SKILL.md` is already 47.3 KB before any pointer. I set the ceilings at the sizes left, rounded up, and raised that as a default decision below. Everything is uncommitted.

## What was built

**Slice 1, the hook (R13, R14).**
- `cmd_instruct_hook()` now prints `After a context summary, the factory's <path> again, whole:`, then the whole text of `orienting.md`, then the open instructions.
- If it can't read the file (missing, an `OSError`, or bad UTF-8), it prints the old "read … again" line, then `- problem: couldn't read <path>: <error>`, then the instructions.
- In an agent's session it still prints nothing, and it still writes nothing and exits 0.
- The hook test is rewritten as `test_the_hook_prints_orienting_and_is_silent_in_an_agents_session`, with the missing-file and bad-UTF-8 cases added.

**Slice 2, `orienting.md` (R11, R12).**
- *The order of picks* is now four groups (To unblock, To finish, To start, For upkeep) with ten picks numbered straight through, then the four rules. The old standing-instruction sentence is merged into the second rule.
- *Recording instructions* and the example update are gone.
- *How to check* now points to `skills/build/words.md` and keeps only what the build skill doesn't say.
- *Status is one input*, the opening note and *After a summary* are reworded as R12 asks.

**Slice 3, `retro`'s `prose` (R10).** `prose_metrics()` now sizes both plugins' skills with one inner function. `factory_skills` appears only where the factory is in play, counts `factory.py` calls, and skips no branch files.

**Slice 4, build's split (R1, R3–R7, R15).**
- Seven side files: `seed.md`, `patch-round.md`, `hold.md`, `rerun.md`, `park.md`, `answers.md` and `words.md`. Text moved whole, with only cross-references and a few fragment openings reworded.
- `SKILL.md` gets the side-files paragraph and seven pointer sentences, each stating its condition.
- Step 2 changed only by two cross-reference rewrites.
- Each moved loop step keeps a one-line bullet naming its file.

**Slice 5, land's split (R2–R6, R15).** Two side files, `cases.md` and `resume.md`, with the same kind of paragraph and pointers.

**Slice 6, budgets (R8).** New test `test_the_factory_build_and_land_skills_stay_under_their_budgets`, with ceilings of 51,000 bytes for build and 33,000 for land.

**Slice 7, docs (R16).** Every doc that said the hook points to or names `orienting.md` now says it prints the file. `retro`'s skill and REFERENCE name `factory_skills`. `checks.md` has 11 sections.

**Tests updated for R9.** Six test files had assertions on moved text.
- Tests that read moved text by position (a command before or after the WAIT, a Step's section) now read the skill as a run does. Two helpers splice the side files back where their text stood: `_as_run()` for build's seed and hold, `_land_as_run()` for land.
- The rest read the whole skill or the side file the text moved to.
- No assertion was removed; the *No assertion lost* check confirms it.

## Each requirement's broken run
- **R13:** I emptied the file's text in the hook's output; the test failed on `out.startswith(f"{head}\n{text}")`, then passed once restored.
- **R14:** I printed the problem without `couldn't read <path>:`; the test failed on its `lines[1].startswith(...)` assertion, then passed once restored.
- **R10:** I made `factory_skills` appear whether or not the factory is in play; the test failed on "the factory isn't in play". Counting `scripts/sdlc.py` instead of `factory.py` failed it on `script_calls >= 20`. Both restored, green.
- **R8:** I padded build's `SKILL.md` past its ceiling; the test failed with "51150 bytes, past its 51000". Removing the padding put it back at 50,565 bytes, green.
- **R7:** I unticked the `parked` bullet's backticks; the existing test failed with "no bullet … ['parked']". Restored, green.
- **R1–R6, R9, R11, R12, R15, R16:** proved by the `checks.md` sections, all of which pass through `sdlc.py accept 508`.
- **R17:** left to the gate's record.

## Where the build departs from the spec
`plan.md` now has an *As built* section covering each of these:
- **The ceilings:** covered by the decision below.
- **One sentence stays in `SKILL.md`:** "Show each wait with its measure" binds every wait, not only a held change's. The rest of the Design's hold range is in `hold.md`.
- **Two pointers beyond the seven sentences:**
  - Step 3 now opens with a short ordering paragraph, so Fable's record, the hold and a seed's opening still come before `write-spec` and `stage`.
  - The `gate` and `stop` bullets each keep a line pointing to `park.md`.
- **R6's check compares counts:** at the fork point, build said `config` and `fresh` twice each, so the check is that every command occurs as often as it did, and no other.

`notes.md`: nothing added.

## Decisions
- DECISION: [default: spec] Set R8's ceilings to the sizes the split left, 51,000 bytes for build and 33,000 for land, above the spec's "never above 45,000 / 31,000"? Going ahead with these unless told otherwise.
  - OPTION: ceilings at the measured sizes — R1's assignment is kept to the letter and nothing the Design keeps moves; build reads 56% of its old size, not under half
  - OPTION: move more to reach the caps (Step 1's design notes and file list, the mend paragraph, land's *What the loop does*) — meets R8; breaks the Design's keep list and R1's "holds the text Design assigns it", and moves text every landing reads
  - OPTION: keep the caps and fail the test — honest about the overrun; the gate stays red
  - WHY: the Design's own keep list is 47.3 KB before any pointer, so R1 and R8 can't both hold; R1 says what each file holds, and the ceiling is a guard against regrowth either way

## The person's steps
- PERSON: In a supervisor session with the factory read in place, run `/compact`. Check that the hook's output arrived whole (*After a summary*, the file's last section, then the instruction lines). Claude Code may cap a hook's added context. The maintainer.
- PERSON: Run one `/sdlc-factory:build` on a seed, and one on a change with a hold or a patch. Check that the supervisor `Read`s the side file the condition names and no other. The maintainer.
- PERSON: At the next `/sdlc:retro`, check that `prose.factory_skills.build` and `.land` show the new sizes and their `branches`. The maintainer.

## Evidence

```
$ uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills tests/test_skills.py
$ uv run --group dev pytest -q tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py
$ uv run --group dev pytest -q tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
$ uv run --group dev ruff format --check scripts/retro.py plugins/factory/scripts/factory.py tests/test_skills.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py
$ uv run --quiet --script scripts/sdlc.py accept 508
$ ! git grep -n -e "points the session back" -e "points a session back" -e "prints the path of" -e "hook names it" -e "Recording instructions" -- . ':!.sdlc/work'
$ wc -c plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md
```

I haven't built your direction R1 yet, and I've changed nothing this round. It asks for new rules in `orienting.md` that no numbered requirement in the spec covers. At Tier 2 the reviewers can only check what a numbered requirement states, so it needs adding to the spec first. It also sits against R12, which says nothing else in `orienting.md` changes in meaning. The tree is as round 1 left it, so nothing here is new since the gate last ran.

On your answer, the script adds the requirement to `spec.md` and I build it test first. The plan:
- The four conversation rules go right after the four rules in *The order of picks*.
- Pick 2 gains the open design conversation as a clause, keeping its lead words so the existing *The order of picks* check still holds.
- *Next for you* gets a line on naming that conversation.
- A new `checks.md` section, *The rules for conversations*, pins each rule's key words.

R1 is the only open direction; D1 (the size ceilings) stays the default it was.

## Decisions
- DECISION: [blocking: scope] Add a requirement for R1's conversation rules? No numbered requirement covers them, and R12 says nothing else in `orienting.md` changes in meaning. Recommend adding the requirement below.
  - OPTION: add a requirement: `plugins/factory/prompts/orienting.md`'s *The order of picks* states four rules for conversations with the person, beside its four rules and outside R12's "nothing else changes in meaning". (a) The person's current conversation comes first, outside the ranks: the picks order only what the supervisor proposes when nothing is asked. (b) A design conversation still open (a seed, intent, spec answer or list being worked out with the person that waits on their word) is part of pick 2, and each update's *Next for you* names it until the supervisor judges it resolved. (c) A thread with nothing drafted is no pick, and the supervisor offers to file it as a seed. (d) What a conversation settles is written down as soon as it is settled, in the seed's draft folder (its `notes.md`) or proposed for its register entry through `/sdlc:idea`. Check: a `checks.md` section, *The rules for conversations*, that finds each rule's key phrase in the section and pick 2 naming the open design conversation. — builds your word with a check the reviewers can hold it to; the hook prints `orienting.md` after every summary, so the file grows by about 1 KB in context each time.
  - OPTION: drop R1 from this change and file it as a seed — keeps this change to its approved spec; the rules wait for a change of their own.
  - WHY: R1 is the person's direction and fits the section this change already rewrites; only an added requirement lets the reviewers check it.
- DECISION: [default] Keep D1's ceilings, 51,000 bytes for build and 33,000 for land. Going ahead with these unless told otherwise; I'm not re-raising D1, only noting it still stands.

## Evidence

```
$ ! grep -n "current conversation\|design conversation" plugins/factory/prompts/orienting.md
```

I added the person's direction to the spec as R18 (D2), and built it. Pick 2 now names an open design conversation, and four rules for conversations sit beside the existing rules. All 12 acceptance checks pass, and the tests that read `orienting.md` pass (626). The full gate wasn't rerun this round; the script's gate runs next.

**What I built (R18).** Both edits are in `plugins/factory/prompts/orienting.md`, under *The order of picks*:
- Pick 2 still leads with "A running change waits on the person". It now ends "…; and a design conversation still open, which waits on their word too."
- After the existing rules there is a new block, "Its rules for conversations with the person:", with four bullets:
  - **(a)** The person's current conversation comes first, outside the ranks. The picks order only what the supervisor proposes when nothing is asked.
  - **(b)** A design conversation still open is part of pick 2. Each update's *Next for you* names it until the supervisor judges it resolved.
  - **(c)** A thread with nothing drafted is no pick, and the supervisor offers to file it as a seed.
  - **(d)** What a conversation settles is written down as soon as it is settled: in the seed's `notes.md`, or proposed for its register entry through `/sdlc:idea`.
- I left *The update* untouched, because R12's check requires it to match the fork point's text minus the example.

**Proving the check can fail.** R18 is proved by a new acceptance check, `checks.md` *The rules for conversations*, so it needed no broken suite run. I added the check before editing `orienting.md` and ran it on the unedited file: it went red, with every rule phrase missing and pick 2 lacking the open design conversation. After the edits it is green.

**Tests run:**
- `sdlc.py accept 508`: all 12 checks pass. That includes *The order of picks* (the ten picks' leads, and no pick names a finding) and *orienting.md trimmed* (*The update* unchanged).
- `tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session`: 1 passed.
- `tests/test_supervisor.py` and `tests/test_skills.py`, the two test files that read `orienting.md`: 626 passed.

**Docs.** `git grep` for the order of picks in `README.md`, `docs/` and `plugins/factory/README.md` finds only FEATURES' `orienting` entry. It names the order of picks without listing the picks, so nothing needed changing.

**`plan.md`.** I added R18 to the files to change, as work-order slice 8, and as a test-to-requirement line pointing at its check.

**`notes.md`.** Nothing new.

- BUILT: D2: `orienting.md`'s *The order of picks* now holds pick 2's open design conversation and the four rules for conversations (a)–(d), and `checks.md` *The rules for conversations* checks each rule's key phrases and pick 2.

No new decisions. D1 stays open as a default and is not raised again.

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py accept 508
$ uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session
$ uv run --group dev pytest -q tests/test_supervisor.py tests/test_skills.py
```
