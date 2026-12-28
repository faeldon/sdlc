I've built all fifteen requirements of 660, the change is uncommitted in its worktree, and the full gate is green. Every requirement has a test that I broke the code for and watched fail on its assertion. Two choices need your eye: a 456 test I had to rewrite, and how the slot rule sets a path aside (the decision below).

## What was built, one slice per fault

**1. A builder's own report survives (R1–R4).**
- `cmd_agent()` now reads the target's bytes before a builder or resolver session starts.
- When no reply holds `## Evidence`, a new helper, `own_report()` beside `holds()`, takes the file as the session left it. For an appending task (`fix`, `patch-fix`) it takes only what the session added after the earlier text.
- A kept report goes through `_own_folder()`, `_placeholders()` and `_host_redacted()` like a reply, and the output carries `"own_report": true`.

**2. A patch round can't finish with an answer's `- BUILT:` line missing (R5–R7).**
- A new helper, `unbuilt_in_report()`, lists each answer in the round's ask that the report has no unfenced `- BUILT:` line for.
- `patch_verdicts()` runs it right after the evidence check, for person and train rounds alike. The first miss sends the builder one mend, a second one stops the round. The mend counts as `other`, so the retrospective's list of causes is unchanged.
- The builder's mend gets a new `built` part in `prompts/mend.md`, never the evidence part.
- The "give a `- BUILT:` line" sentence moved from `prompts/patch.md`'s `main` part to its `answers` part. I re-recorded `patch.txt` and added a `patch-mend-built` prompt case.

**3. A read of a file outside the checkout never waits (R8–R11).**
- A new helper, `_outside_file()`, passes a path word only when it exists, resolves outside the folder the command runs in, is a regular file, isn't under `/dev`, `/proc` or `/sys`, and doesn't start with `~`.
- `slot_free()` hands the acceptance list the word `outside-file` in that path's place, so the command and every flag are judged exactly as before. `landing.py`'s list itself is unchanged.
- As the spec said, 560 R4's tests flipped: `/etc/passwd`, `../outside/secret`, a link out, and `README.md` read from `src/` are now free.
- I brought the factory README, `MACHINE.md`, `REFERENCE.md` and `docs/FEATURES.md` in line.

**4. A nit a done patch round fixed isn't filed (R12–R14).**
- A new function, `patch_fixed_nits()`, reads each done round's words for `F<n>` ids. It keeps only findings.md sections a factory reviewer wrote, keyed by reviewer and the finding's text.
- `agent_findings()` and `write_findings()` take that map. `cmd_carry()`, `nit_findings()` and `land_parts()` pass it.
- `land --close` now rewrites findings.md whenever the map isn't empty, not only after a reviewed landing round.
- `decision.md` is never touched, so the approver's `- SHOWN:` notes stay as written.

**5. A planted screenshot never stands in for one not taken (R15).** `shots()` deletes each PNG before its shoot command runs. If it can't, the record gets a `couldn't clear …` problem and that command never runs.

## Each requirement's broken run
- **R1:** with the own write never kept, `test_a_builder_s_own_report_is_never_filed_over` failed: the closing message was filed.
- **R2:** without filing after the starting text, `test_an_appended_report_the_builder_wrote_is_filed_once` failed with the report there twice.
- **R3:** without the unchanged-bytes check, and separately without the `EDITS_ROLES` check, `test_the_session_s_write_is_kept_only_when_no_reply_holds_evidence` failed. The role check first passed with it removed, because the reviewer's file held no verdict. I rewrote that case so the file holds `VERDICT: PASS`, and it then failed.
- **R4:** filing the kept write without the redaction passes, `test_a_kept_report_is_redacted_as_a_reply_is` failed with the machine path in the file.
- **R5:** counting fenced lines, and removing the stop after a mend, each failed `test_a_patch_report_without_its_built_lines_never_reaches_done`.
- **R6:** never choosing the `built` part, `test_the_built_mend_names_the_missing_answers` failed on the evidence prompt.
- **R7 and R11:** proved by checks in `checks.md`, which fail on the base branch's text.
- **R8:** before the change, `test_a_read_of_a_regular_file_outside_the_checkout_is_slot_free` failed with `held` instead of `free`.
- **R9:** removing the `~` rule, the regular-file rule, and the `/dev` rule each failed `test_a_read_of_anything_but_a_regular_file_holds_its_slot`. The `~` case needs a `~` link out of the checkout to matter. The `/dev` case is `/dev/fd/N`, a real regular file seen through `/dev` on macOS, so it only runs on macOS.
- **R10:** dropping the set-aside word instead of replacing it failed `test_the_acceptance_list_still_refuses_a_path_outside_the_checkout` (`git <file> log` read as free). Without the "outside" condition, `test_paths_are_judged_from_where_the_command_runs` failed.
- **R12:** with the new branch in `agent_findings()` off, `test_a_nit_a_done_patch_round_fixed_is_not_filed` failed.
- **R13:** counting every round, dropping the `By:` filter, and checking the patch before the `high`/`L` branches each failed `test_only_a_done_patch_round_s_words_mark_a_nit_fixed`.
- **R14:** with the old "only after a reviewed landing round" condition, `test_the_landing_s_findings_say_a_patched_nit_is_fixed` failed.
- **R15:** before the change, `test_a_planted_png_never_stands_in_for_a_shot` failed because the planted file passed. Swallowing the error when the file can't be cleared failed it too.

## Older tests R5 changed
- **456 R15's test (`test_a_done_patch_builds_only_what_it_says_it_built`).** It reached `done` on a round sent D1 and D2 whose report built only D1, which R5 now forbids. I rewrote it so D2 is answered after the round opens and the ask never names it, which keeps what 456 R15 tested. It does mean a builder that deliberately leaves an answer unbuilt now stops the round after one mend instead of finishing.
- **Other fixtures.** `test_patch_round.py`'s `_report()` now writes a `- BUILT:` line for each answer in the ask, `_patch_report()` adds one for D1, and `test_patch_lifecycle.py`'s fixtures got one.

Nothing is left in `notes.md`, and `plan.md` is left as the unfilled scaffold.

- DECISION: [default] Should `slot_free()` replace an outside regular file with a placeholder word, rather than removing it as the spec's "set aside" reads? Going ahead with the placeholder.
  - OPTION: placeholder `outside-file` — no flag's value or git subcommand shifts, so `git <file> log` stays held; one word the list sees isn't what the shell runs
  - OPTION: remove the word — the spec's literal wording; `git <file> log` would read as `git log` and be freed
  - WHY: the spec's rule that a set-aside word "never changes how the list reads a program or a flag"; R10's test pins it

## Evidence

- **Tests by name:**
  - `pytest tests/test_factory_agent.py -k "never_filed_over or appended_report or session_s_write or kept_report or second_reply or holds_picks"`: 6 passed.
  - `pytest tests/test_machine.py -k "slot or read or sed or paths_are or list"`: 232 passed.
  - `pytest tests/test_factory_loop.py tests/test_land.py -k "only_a_done_patch or patch_round_fixed or patched_nit_is_fixed or nit"`: 47 passed.
  - `pytest tests/test_factory_ui.py`: 28 passed.
  - `pytest tests/test_prompts.py`: 116 passed, after `SDLC_RECORD_PROMPTS=1` re-recorded `patch.txt` and added `patch-mend-built.txt`.
  - `pytest tests/test_modules.py tests/test_patch_lifecycle.py tests/test_patch_round.py tests/test_prompts.py`: 396 passed.
- **Lint:** `ruff check .` passed, and `ruff format --check .` found all 527 files formatted.
- **Full gate:**
  - First run: red on `test_nothing_local` (a bare `work/<number>` in my R4 test, now built from parts).
  - Second run: the remote suite was red on `test_modules::test_patch_round_defines_no_constant` and `test_patch_lifecycle::test_each_command_makes_its_declared_transitions_and_no_other`. I fixed both: `NO_BUILT` moved into `factory.py`, and the lifecycle fixtures got their `- BUILT:` line.
  - Last run: exit 0. Static tests passed here, remote run 52273819937 passed, and the plugin validated. It warned that the gate mirror's Actions budget runs out around 2026-12-29.
- **Acceptance checks:** `uv run --quiet --script scripts/sdlc.py accept 660` passed both checks with no warnings. Each check fails against `git show HEAD:` of its file. Both blocks pass `landing.read_only_command()`.
- **Docs:** `git grep -n -i "slot-free\|slot free\|takes no slot\|outside the checkout"` over the READMEs, `MACHINE.md` and `docs/` found the four passages I changed. `git grep` for the nit, mend, stop, reply-filing and `shots.json` rules found the factory README's nit paragraph, its patch `mend` and `stop` rows, its reply-filing passage and its screenshot passage, all brought in line.
- **Leftovers:** scanning `git diff` for anything left from the broken runs found nothing.
