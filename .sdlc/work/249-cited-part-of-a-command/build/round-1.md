I've built 249 (Tier 1, so no `plan.md`). A cited command now counts as run when it was one part of a piped or chained call the session ran. 248's round-2 behaviour check, the reply that stopped 248, now gets no evidence problem. Everything is uncommitted.

Your rejection of my last report was this same bug: I'd cited parts of `&&` chains, and the script judging the report doesn't have this change. I've rerun every cited command on its own, and all passed with the same counts as before.

**What changed** (`plugins/factory/scripts/factory.py`):
- **`command_parts()`** splits a call into its parts at `|`, `&&`, `||`, `;` and newlines. A separator inside quotes or escaped is not a split point, so `grep "a\|b"` stays whole. Anything after an unquoted `#` is a comment and isn't split further. A call it can't split safely is kept as one part: an open quote, a substitution, a subshell, a heredoc, a background `&` or `|&`. Redirects like `2>&1` don't count as `&`.
- **`_part_exit()`** decides when the call's exit is also the part's own exit:
  - The last stage of the last command (first, or after a `;`) has the call's exit, whatever it was.
  - When the call exited 0, the last stage of any command in the final run of `&&` commands (the run after the last `;` or `||`) also exited 0.
  - Anything else gets no known exit, including every stage of a pipeline but the last.
- **`_part_run()`** finds the last call that has the cited part. It drops an echoed exit before splitting, and matches a part with or without a `2>&1`.
- **`evidence_problems()`** checks an exact match first, as before. Only when nothing matches exactly does it look for a part:
  - **Behaviour check:** a matching part counts as run. If the call has no exit, it's still "no exit".
  - **Builder and resolver:** a part whose exit the call doesn't show is refused with "it ran only as part of `…`, whose exit doesn't tell for it: run it on its own". A part whose known exit is non-zero is refused as "exited N".
  - The no-record fallback (`read_evidence()`) is unchanged.

The intent's Constraints call the builder and resolver "`RUNS_THE_CHANGE` roles", but in the code `RUNS_THE_CHANGE` is the behaviour check alone. I followed the Outcome: the strict rule applies to the builder and the resolver (roles outside `RUNS_THE_CHANGE`), as the existing exit check already does.

I also added a paragraph on part matching to the "Shown, not said" section of `plugins/factory/README.md`, which describes how citations are checked.

**Tests added** (`tests/test_evidence_record.py`):
- `test_a_call_splits_into_its_parts`: every separator, the quoted and escaped `|`, the cases kept whole, and a comment.
- `test_a_cited_part_of_a_call_counts_as_run`: the three shapes from the intent count for a behaviour check. A part in no call is still "never ran it", a part of a call with no exit still has none, and a word inside quotes is no part.
- `test_a_cited_part_has_no_better_exit_than_the_call_s`: a failing `pytest … 2>&1 | tail -4` is refused for the builder, while the `tail` stage passes for the builder and the resolver. It also covers an `&&` chain that exited 0 against one that exited 1, `cd; ./check.sh` exiting 2, `||` and `;` before and after, and that an exact run is still judged first.
- `test_248_s_round_2_behaviour_check_has_no_evidence_problem`: uses 248's round-2 `behaviour.md` and its evidence record, copied into `tests/fixtures/evidence-part-behaviour*.md`. Paths there appear only as `<path-to-clone>`.

**Runs:** the three behaviour tests failed before the fix with "the session never ran it", and the splitting test failed because `command_parts` didn't exist yet. After the fix, `tests/test_evidence_record.py` passes 25/25. `test_nothing_local`, `test_windows` and `test_modules` pass 182. The evidence tests with `test_feature_map` and `test_nothing_local` pass 43. ruff check and the format check are clean on both files. I didn't run the full suite; the gate runs it.

`notes.md`: nothing left.

- DECISION: [default] A behaviour check's cited `pytest …` that ran only inside `pytest … | tail` counts as run, as the intent's draft answer says. Going ahead unless told otherwise.
  - OPTION: counts — matches how behaviour checks are judged today: their exits never stop a run, only commands that never ran or have no exit; a failure hidden by the pipe can't be seen
  - OPTION: refuse it like the builder's — stricter, but a behaviour check gets stopped for how it wrote down a command it did run, which is the bug being fixed
  - WHY: the intent's Outcome and its draft answer to the open question
- DECISION: [default] Leave the builder, resolver and behaviour prompts unchanged: no new line asking them to cite the call exactly as they ran it. Going ahead unless told otherwise.
  - OPTION: unchanged — the prompts already say "exactly as you ran it" and "unpiped" (pinned by `test_the_evidence_prompts_ask_for_citations`); no extra cost on every run
  - OPTION: add a line — belt and braces, but every run pays for it
  - WHY: the prompts already ask for it; this change makes the script tolerant where they slip
- DECISION: [default] A cited part matches with or without a `2>&1` the call had (`pytest -q t.py` cites `pytest -q t.py 2>&1 | tail`). Going ahead unless told otherwise.
  - OPTION: drop `2>&1` when matching — it only merges output, so it doesn't change which command ran; agents leave it out when they cite
  - OPTION: match the part exactly — simpler, but the commonest piped call (`… 2>&1 | tail`) would still be "never ran it" for a behaviour check
  - WHY: the call shape the intent names, `pytest … | tail`, nearly always has `2>&1`

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py
$ uv run --group dev pytest -q tests/test_nothing_local.py tests/test_windows.py tests/test_modules.py
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_feature_map.py tests/test_nothing_local.py
