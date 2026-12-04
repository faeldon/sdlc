I built all four parts of 263, and the change is uncommitted in the worktree. The change's own test file passes (31 tests), and ruff check and format pass on the two Python files I changed. I didn't get a full suite run: my one try waited behind another build for a gate slot until it was stopped, so the script's gate will be the first full run.

**Slices built**
1. **Commands that span lines.** `cited_commands()` now keeps reading the lines after a `$ ` line while a quote or heredoc is still open, or the line ends in `\`. A new `_still_open()` decides that, using the same quote rules as `command_parts()`. It also handles `<<WORD`, `<<-WORD` and `<<'WORD'`, and doesn't treat a `<<<` here-string as a heredoc. Before the fix, the new test failed with the exact bug from the intent: the citation was cut to `` `python3 -I -c "` ``, and the check said "the session never ran it".
2. **The latest run wins.** `_expected_run()` now judges whichever ran later: the last time the command ran whole, or the last time it ran as a part of a chain whose exit tells for it. `_part_run()` now prefers such a part over one whose exit doesn't tell. A part whose exit doesn't tell never outranks a whole run. Before the fix, the test failed with "its last run exited 2" for red `X` followed by green `sed … && X`.
3. **Pipes.** `X | tail` is still refused. The refusal now reads "…whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`". A new `_pipefail()` recognises a `set -o pipefail` (or `-euo pipefail`) that is sure to have run earlier in the same call, and `_part_exit()` then reads every stage of the pipeline as if it were the last. A new `_piped()` holds the "earlier stage, no pipefail" rule, so the refusal and `_part_exit()` agree.
4. **The agents' instructions.** `builder.md`, `resolver.md` and `reviewer-behaviour.md` each gained one sentence: cite a command that spans lines as it ran, every line of it, or put the script in a file and cite that file's run. All three already said to run a cited command unpiped.

I also updated the evidence paragraph in `plugins/factory/README.md` and the docstring of `evidence_problems()` to describe the new rules.

**Tests added** (`tests/test_evidence_record.py`)
- `test_a_multi_line_citation_reads_as_it_ran`: commands spanning lines that the record holds pass. These cover `python3 -c` (also indented), a quoted heredoc, `<<-`, and a single-quoted `sh -c`. One the record doesn't hold fails. The next citation after one is still read on its own, and an escaped quote, `it\'s` and `<<<` are each read correctly.
- `test_the_latest_run_wins_whole_or_part`: red `X` then green `fix && X` passes, including across separate runs. A green chain followed by a red `X` fails. A later `X | tail` or `X || true` never clears an earlier red `X`.
- `test_a_piped_part_says_how_to_cite_it`: `X 2>&1 | tail` is refused with the new wording. Under pipefail an exit of 0 passes and an exit of 1 gives "its last run exited 1". A `set` that might not have run, `+o`, a piped `set` and `echo set …` don't count as pipefail.
- Two older tests' expected refusal text for a piped part changed to the new wording. The brief test now also checks for "every line of it" and "put the script in a file".

**Tests run:** `tests/test_evidence_record.py` (31 passed); the tests that read the agents' instructions and modules (`test_skills`, `test_defaults`, `test_feature_map`, `test_factory_depth`, `test_modules`: 775 passed); ruff check and format check on the changed Python files.

**`plan.md`:** written before the code. I added `_piped()` and the README edit, which weren't in the first draft.

**`notes.md`**, two items left for later:
- Under pipefail, a negated `! X` citation whose pipeline failed in a later stage would pass. No reply has cited one yet.
- `_pipefail()` ignores a `set` that comes after a `&&` (an earlier failure could skip it). That's deliberately cautious.

- DECISION: [default] Read `set -o pipefail` as making every stage's exit tell (the intent's open question). Going ahead with reading it unless told otherwise.
  - OPTION: read pipefail — a builder that piped can still cite the command and pass; one more rule for the check to read
  - OPTION: "run it unpiped" as the only way — one rule; a correct piped run still costs a mend
  - WHY: the intent's Outcome lists pipefail as one of the two ways to cite, and the refusal names it

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py
$ uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_defaults.py tests/test_feature_map.py tests/test_factory_depth.py tests/test_modules.py
