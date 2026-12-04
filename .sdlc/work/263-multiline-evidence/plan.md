# 263 — Plan

> How the change is built, written after reading the code: the files it touches, the order of its
> slices, the test each owes, and what `git revert` wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`:
  - `cited_commands()`: carry a citation onto the next line while it is still open, by a new
    `_still_open()` that reads the quote rules `command_parts()` already applies (a `'` quote
    literal, `\` escaping outside one, a `"` quote) and an unquoted `<<WORD` / `<<-WORD` /
    `<<'WORD'` heredoc, open until a line that is the word; the `\` continuation stays.
  - `_part_exit()`: a stage of a pipeline tells its exit when `set -o pipefail` ran before it in
    the same call, unconditionally (`_pipefail()`: a `set` part with `-o`/`-…o pipefail`, every
    separator before it `;` or none, not itself piped): the stage is then read as the pipeline's
    last stage, so the rules for that stage apply as they do today.
  - `_part_run()`: return the last call whose part's exit tells (a `known` exit), else the last
    one at all, as today; and say whether the part is a pipeline's earlier stage, for the refusal.
  - `_expected_run()`: judge the latest of the last whole run and the last telling part run, by
    their place in the record, rather than the whole run first. A part run whose exit doesn't
    tell never outranks a whole run (it still can't say the command passed).
  - `evidence_problems()`: a piped part's refusal names the pipe and the two ways to cite it:
    "whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"; any other
    untelling part keeps 259's wording.
- `plugins/factory/agents/builder.md`, `resolver.md`, `reviewer-behaviour.md`: one sentence in
  each `## Evidence` paragraph: cite a multi-line command as it ran, every line of it, or put the
  script in a file and cite that file's run. The three already say "unpiped".
- `tests/test_evidence_record.py`: the tests below, and the two refusals whose wording changes.
- Built beyond the first draft: `_piped()`, one rule for "an earlier stage with no pipefail",
  shared by `_part_exit()` and the refusal, so a red `&&` run under pipefail gets 259's words
  rather than the pipe's advice; and `plugins/factory/README.md`'s *Shown, not said*, which
  states the rules this changes.

Reuse: `command_parts()`, `_part_exit()`, `_command_key()`, `ECHO_EXIT_RE`, the test helpers
`_judged()`, `_parted()`, `_call()`.

## Work order

1. **Multi-line citations.** Test, then `_still_open()` and `cited_commands()`.
2. **The latest run wins.** Test (red `X`, then green `fix && X`), then `_part_run()` and
   `_expected_run()`.
3. **Pipes.** Test (`X | tail` refused with the new wording, `set -o pipefail; X | tail` exit 0
   accepted, exit 1 refused), then `_pipefail()`, `_part_exit()` and the refusal.
4. **The briefs.** Extend `test_the_evidence_prompts_ask_for_citations`, then the three agents.

## Tests

- `test_a_multi_line_citation_reads_as_it_ran`: a `python3 -I -c "…"` over four lines, a heredoc
  and a `'`-quoted one, held by the record, pass; the same cited with a line the record lacks is
  "never ran"; a citation after a closed multi-line one is still read on its own.
- `test_the_latest_run_wins_whole_or_part`: red `npm run check`, then green
  `sed -i x f && npm run check` passes; green chain then red whole fails; a later untelling
  `npm run check | tail` doesn't outrank an earlier green whole run (already pinned).
- `test_a_piped_part_says_how_to_cite_it`: `X 2>&1 | tail -3` (exit 0) refused naming the pipe,
  unpiped and `set -o pipefail`; `set -o pipefail; X 2>&1 | tail -3` exit 0 passes, exit 1
  is "its last run exited 1"; `a || set -o pipefail; X | tail` doesn't count.
- `test_the_evidence_prompts_ask_for_citations`: each brief says "put it in a file".

## Rollback

Nothing outside the repo: `git revert` undoes it all.
