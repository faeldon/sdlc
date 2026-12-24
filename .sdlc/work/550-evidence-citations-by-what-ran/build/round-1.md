The evidence check now matches a citation by what ran. The change is built and uncommitted, the full gate passes (9014 passed, 109 skipped), and all four acceptance checks exit 0.

**Slices**
1. **The judge** (`evidence.py`, 1762 to 1549 lines). It tries these readings in order: as written, without a leading `cd <dir>`, as the commands of a chain, then at a command's place inside a call it can't split. The home, inside, scratch, undoubled, copied and lines-after-a-heredoc rules are gone.
2. **The replay** (`replay.py`) runs history through the old judge and the new one:
   - It covers 1107 records and 3837 citations.
   - None is newly refused, and none is refused as never run though it ran.
   - One citation is taken only by the new judge: 274's `;` chain, run as separate calls.
   - All 30 citations recorded as never run would now pass.
3. **The prompts.** The builder, resolver and behaviour prompts lose 1138 words between them. `mend.md` and the *Your shell* paragraph in all eight agents are shorter too.
4. **The docs** (factory README, `docs/REFERENCE.md`, the build skill) and `checks.md`.

**Each requirement, broken and seen red**
- **R1:** matched single commands only; `test_a_citation_within_a_call_counts_as_run`.
- **R2:** kept the leading `cd`; `test_a_leading_cd_is_dropped`.
- **R3:** tried the looser form first; `test_a_run_as_written_is_judged_first`. The old judge already kept this rule, so this break is the test's only red run.
- **R4:** never split a chain; `test_a_cited_chain_is_read_as_its_commands`.
- **R5:** skipped calls the script can't split; `test_a_command_inside_an_unsplit_call`.
- **R6:** left backslashes as typed; `test_backslashes_match_however_escaped`.
- **R7:** let each stop through in turn:
  - no section, no citation, and never run: `test_a_command_never_run_is_named`, once for each
  - no record: `test_without_a_record_the_reply_is_a_stop`
  - unwritten record: `test_a_failed_record_files_the_reply_and_is_named`
  - forged record: `test_an_edited_record_is_not_read`
  - no exit: `test_a_behaviour_check_s_red_is_not_a_stop`
  - red run: `test_a_typed_exit_never_passes`
  - untold exit: `test_a_cited_part_has_no_better_exit_than_the_call_s`
- **R8:** broke three of its judgements. The code behind the others (`pipefail`, redaction, `<path-to-clone>`, the bare number, `read-cited`) had no broken run; their tests pass.
  - the `! ` citation: `test_a_negated_citation_expects_a_non_zero_exit`
  - the harness's refusal: `test_a_citation_only_refused_says_to_rerun_it_alone`
  - a hook's refusal: `test_a_hook_refused_call_cited_plainly_says_a_hook_refused_it`
- **R9:** set printed lines aside first; `test_a_printed_line_hides_no_run`.
- **R10:** renamed a shape; `test_the_shapes_are_the_factory_s`.
- **R11:** folded backslashes in the `Replaced:` digest; `test_a_replaced_line_changes_no_call_read`. I added that assertion because no test covered it.
- **R14:** dropped `copied` from the cause names; `test_autonomy_counts_read_each_mend_cause`.
- **R12, R13, R15, R16:** proved by `checks.md`, so no broken run.

Every break was put back with Edit.

**End to end:** for a session that ran only `X`, `cd <dir> && X` gives no problem, and a command it never ran is named.

**`plan.md`** now names the functions as built, plus the build skill and `tests/test_retro.py`. There is no `notes.md`; nothing was left over.

- DECISION: [default: spec] Should a citation without `2>&1` match a call that only adds it? Going ahead with yes unless told otherwise.
  - OPTION: yes, match it — it only merges output, so the exit is the same; the citation differs from the call by that one word
  - OPTION: only for a command inside a longer call, as before — stays closer to the old judge; a lone call with `2>&1` is refused although it ran
  - WHY: R12 counts such a refusal as a false stop

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 550
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py -n 2
$ uv run --group dev python "$TMPDIR/checks.py"
$ PYTHONPATH=tests uv run --group dev python "$TMPDIR/e2e.py"
$ ! git grep -nE "copied reply|cd. home after|into a scratch|exactly as you ran it" -- README.md docs plugins/factory/README.md plugins/factory/agents plugins/factory/prompts plugins/factory/skills plugins/factory/scripts
$ git status --short && git log --oneline -1
```
