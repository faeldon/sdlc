# 305 — Plan

> Tier 1, written because the Approach reaches past a couple of files.

## Files to change

- `plugins/factory/scripts/evidence.py`: a citation's leading `cd <own checkout> && ` is dropped
  when the cited chain never ran as written and the session never moved away from its checkout.
  New `_own_checkout()` (the checkout's marked path; the citation side adds the bare mark), `_home_cd()` (the rest
  after an own-checkout `cd`, `LEADING_CD_RE`), `_home()` and `_stayed()` (no recorded `cd`,
  `pushd` or `popd` elsewhere, `CD_MOVES_RE`, after a separator, `(`, `{`, `then`, `do` or
  `else`). `_stayed()` reads a record's `cd` against the checkout's marked path alone, never the
  bare `<path-to-clone>`, which in a record is the main checkout (round 1). Used in
  `evidence_problems()` only when
  `_expected_run()` finds no run of the citation as written, and only when the rest has one.
  `BARE_CLONE`, the mark `BARE_CLONE_RE` is built from, pinned to `factory.CLONE_MARK`, so the
  module reaches no new `factory` name. `tests/test_modules.py`'s `EVIDENCE_NAMES` gets the new
  names. The docstring gets a paragraph.
- `plugins/factory/scripts/factory.py` `_placeholders()` and its pinned copy
  `scripts/factory_records.py` `placeholders()`: right after the main checkout as git lists it
  (resolved), each other absolute path in the text (`PATH_TOKEN_RE`) that resolves under it is
  written `<path-to-clone>/<its place>`, a trailing `/` kept (round 2) (`_through_links()`), before `root` is marked; a path
  marking split out as `_marked()`. Round 1's `_linked_main()`, which read the link from `root`,
  is gone: a real run's root comes from git, resolved, and holds no link (round 1, behaviour).
- `skills/ship/behaviour.md`, `templates/findings.md`, the factory's copy of that note in
  `factory.py`, `docs/REFERENCE.md`: the behaviour check's `## Evidence` is `$ ` lines and output's
  tail, no `exit:` line.
- `scripts/sdlc.py`: `EVIDENCE_EXIT_RE` gone; `findings_evidence()` returns each `$ ` line as
  `{"command"}` (no longer a pair with problems); the "no `exit:` line" problem gone; "ran with no
  command" kept.
- `plugins/factory/scripts/landing.py`: the `land-verdicts` docstring's "missing `exit:`" wording.
- `tests/test_modules.py`: `test_the_exit_rule_is_one_rule` and its only helper `_pattern()` go
  (`EVIDENCE_EXIT_RE` gone); `test_the_evidence_clone_mark_is_the_factorys` added.
- `.sdlc/setup.json`: `sdlc.py record` after the template edit.

`EXIT_RE` in `evidence.py` stays: `session_calls()` still reads a session's own echoed exit
(`X; echo "exit: $?"`), without which such a call reads exit 0 whatever `X` did (D: raised in the
report). Its comment no longer names `EVIDENCE_EXIT_RE`.

## Work order

1. The `cd` rule: test (own checkout as path, as `<path-to-clone>`, in a real worktree; a `cd`
   elsewhere still never ran; a session that moved away keeps today's refusal), then the code.
2. The symlink: test (a worktree reached through a symlinked parent; both copies agree), then both
   copies.
3. The echoed-exit reader at ship: tests in `tests/test_findings.py` changed to the new shape
   (evidence is commands; no `exit:` problem), then `sdlc.py`, the brief, the template, the docs,
   the pin, `record`.

## Tests

- `test_a_cd_into_the_session_s_own_checkout_is_satisfied`,
  `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied` (test_evidence_record): outcome 1.
- `test_a_cd_elsewhere_still_has_to_have_run` (test_evidence_record): outcome 1's other half and 4.
- `test_a_main_checkout_through_a_symlink_is_marked` (test_hand_gate, both copies, with the
  resolved root `repo_root()` gives and with a linked one): outcome 2. `PATH_TOKEN_RE`'s copy is
  pinned in `test_the_copies_are_the_factorys`' pattern loop.
- `test_behaviour_evidence_is_read_not_counted` reworked and `test_an_older_exit_line_is_only_output`
  in place of `test_an_exit_with_a_note_is_evidence` (test_findings): outcome 3.

## Rollback

Nothing outside the repo: `git revert` undoes it all.
