# Plan

> How 300 is built, written after reading `plugins/factory/scripts/evidence.py`, the tests in
> `tests/test_evidence_record.py`, and 288's and 293's behaviour replies and records in history.

## What the history shows

A reply is filed through `_placeholders(_own_folder(...))` (`factory.py cmd_agent`), and so is the
record (`write_evidence_record()`), with the same root: a command run by the main checkout's or a
worktree's absolute path reads `<path-to-clone>/…` on both sides already. What neither side
matches today is a citation whose `<path-to-clone>` stands for the *worktree* the session ran in
(`<path-to-clone>/scripts/sdlc.py`), against a run recorded as
`<path-to-clone>/.claude/worktrees/<name>/scripts/sdlc.py`, and a reply's raw path where it was
not filed through `_placeholders()`. 288's and 293's first runs also show the reviewer citing a
variable's value (`$S`, `"$PWD"`) in place of the variable it ran: no matching can read that, so the
brief says to cite the variable as it ran (a `[default]` decision in the report).

## Files to change

- `plugins/factory/scripts/evidence.py`:
  - `_cloned()` (new): the keys a citation names a run by, one way only (round 1, C1/C2): the
    citation itself, and, where it writes a bare `<path-to-clone>` (`BARE_CLONE_RE`), the same
    with it as this change's own worktree, `<path-to-clone>/.claude/worktrees/<folder.name>`. A
    citation that spells out a worktree matches only that worktree's runs; the record's commands
    are never rewritten, so no run in the main checkout or another worktree is borrowed.
    `_expected_run()` takes the change's name and matches every key, whole and as a part.
  - `evidence_problems()`: the reply's text passes through `factory._placeholders(text, root)`
    before its citations are read, as the record's were (reuse: no new path logic; one call).
  - `_part_exit()`: a `negated` flag; under pipefail, a non-zero exit of a pipeline's earlier
    stage doesn't tell for a negated citation. `_part_run()` and `_expected_run()` pass it for the
    bare key a `! ` citation matches.
  - The docstring states both rules.
- `plugins/factory/agents/reviewer-behaviour.md`: the evidence paragraph names the placeholder
  form and says to cite a variable as it ran, never its value.
- `tests/test_modules.py`: `_cloned` and its pattern `BARE_CLONE_RE` into `EVIDENCE_NAMES`, and
  `<path-to-clone>` into the docstring's rules (`test_the_evidence_docstring_holds_the_rules`).
- `tests/test_evidence_record.py`: the tests below.

## Work order

1. The placeholder: test, `_cloned()` in `_command_key()`, `_placeholders()` on the reply.
2. The negated pipefail: test, `_part_exit()`'s flag.
3. The brief and the docstring.

## Tests

- `test_a_placeholder_citation_matches_its_checkouts_run`: Outcome 1 (raw main path, a worktree's
  path written as `<path-to-clone>`), Outcome 2 (`<path-to-clone>` for `/opt/…`, `<home>/…` still
  never ran).
- `test_a_worktree_citation_borrows_no_other_checkouts_run`: Outcome 2 (round 1): a red worktree
  run then a green main run, cited by the worktree, still reads red; another worktree's run, and
  the main checkout's for a spelled-out worktree, never ran.
- `test_a_negated_pipefail_red_tells_only_the_last_stage`: Outcome 4, its refusal saying only
  "run it on its own", and a plain citation read as before.
- `test_the_behaviour_brief_names_the_placeholder_form`: Outcome 3.
- The existing evidence tests: Outcome 5.

## Rollback

`git revert` undoes all of it; nothing is written outside the repo.
