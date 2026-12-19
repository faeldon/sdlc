The change is built and left uncommitted: when a cited command is inside a shell line the evidence check can't split, the refusal now says so, gives the reason and says to run the command on its own. The full gate passed (`factory.py check 473`: ruff, 7237 tests passed, 69 skipped, plugin validate).

**Plan.** This is Tier 1, but the Approach touches several files, so I wrote `plan.md`. The only later edit to it adds the six re-recorded prompt copies to the file list.

**Slices built**
1. **Why a line stays whole.** `command_parts()` now calls a new `_split()`, which returns the parts plus the reason when it keeps the line whole. Each reason is worded once as an `UNSPLIT_*` constant: a substitution, a subshell, a `<<<` here-string, a heredoc it can't read, a background `&`, a `|&`, an open quote, or an empty command between separators. The intent named six reasons; I added `|&` and the empty command because the code also keeps those whole. Every caller of `command_parts()` gets the same result as before.
2. **The refusal.** A new `_unsplit_run()` finds the latest started call that was kept whole and contains the citation as a whole-word run. For a `! ` citation it looks for the command without the `!`, and it reads `<path-to-clone>` the way `_cloned()` does. `evidence_problems()` uses it only where a citation would already be refused as never run, and only after the copied-reply check. The new wording: ``the session never ran it on its own: it ran inside `<line>`, which the script can't split into its commands (<reason>): run it on its own and cite that run``. Nothing that is refused today passes, and every other refusal reads as before. The rule is added to `evidence.py`'s docstring under "A call kept whole (473)".
3. **The prompts.** `builder.md`, `reviewer-behaviour.md`, `resolver.md` and `prompts/mend.md` now say to run a cited command never inside a substitution, a subshell or a background job. Changing `mend.md` meant re-recording six copies under `tests/prompts/` with `SDLC_RECORD_PROMPTS=1`; only those six changed.

**Tests added** (in `tests/test_evidence_record.py`, not the `tests/test_evidence.py` the intent names: that file covers issue evidence, and the existing parts tests are here)
- `test_a_call_kept_whole_names_why`: each kept-whole shape gives its reason; a line that splits, or a single command, gives none; `command_parts()` output is unchanged.
- `test_a_citation_inside_a_call_kept_whole_says_so`: for each reason, as builder and as behaviour reviewer, the refusal includes the old never-ran words, the line, the reason and "run it on its own". The mend cause stays `never-run`, and a `! ` citation works too.
- `test_other_citations_read_as_before`: a plain `2>&1 | tail; ls` chain still passes. A citation in no call, or one that is only part of a word inside a kept-whole line, gets the old words.
- `test_the_evidence_prompts_say_never_inside_a_substitution`: all four prompts carry the sentence.

All four failed first for the expected reasons (missing `_split` and `CITED_UNSPLIT`, sentence absent). Then they passed: 4 passed, 88 deselected. With the recordings redone, `test_evidence_record.py`, `test_prompts.py` and `test_modules.py` together gave 367 passed. Several runs were refused with exit 75 because the machine had no free slots; each was rerun.

**`notes.md`:** none written.

- DECISION: [default: scope] Keep the new refusal's mend cause as `never-run` instead of adding a new cause name? Going ahead with `never-run` unless told otherwise.
  - OPTION: keep `never-run` — the refusal still contains `CITED_NEVER_RAN`'s words, so `MEND_MARKERS`, `MEND_CAUSE_NAMES` and the retro's counts are unchanged; the retro can't count these cases separately
  - OPTION: a new `unsplit` cause — the retro would count them separately; it means editing `MEND_CAUSE_NAMES` in `factory.py`, its pinned copy in `scripts/factory_records.py`, and the retro's cause lists
  - WHY: the intent changes only a refusal's words; a new cause reaches into core's pinned copies, which the intent doesn't ask for

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py -k "kept_whole or read_as_before or never_inside"
$ SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k test_every_prompt_matches_its_recorded_copy
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_evidence_record.py tests/test_prompts.py tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
$ uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 473
```
