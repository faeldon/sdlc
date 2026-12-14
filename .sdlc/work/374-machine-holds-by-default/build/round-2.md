I addressed all eight kept changes and both nits. The hook-path bug is fixed. The full suite has not been rerun since round 1; the gate will run it.

## The kept changes
- **code / behaviour: the hook's path wasn't quoted.** `hook_settings()` now passes `shlex.quote(str(hook))`, so a repo path with a space or `(` no longer breaks the hook.
  - In `tests/test_machine.py`, `_hook_of()` now returns the hook's command string.
  - `test_a_per_command_session_raises_its_calls_timeouts` now builds its repo under `a repo (x)` and runs the hook as `["sh", "-c", command]`.
  - Before the fix it failed with the reviewers' error (`syntax error near unexpected token '('`); after the fix it passes.
- **test: the cap where `_claude()` wires it.** That same test now has two cases. It sets `BASH_MAX_TIMEOUT_MS=700000`, sends a `timeout` of 800000, and checks the raised value is `700000 + COMMAND_WAIT * 1000`; the other case still sends 1000.
- **docs: REFERENCE.md:1083.** Dropped ", a hand gate's" from the `cause unknown` list.
- **docs: REFERENCE.md:1088 and 1091.** The strip's line now reads "from the holds the running steps keep, a hand gate's among them". The sentence now ends at "they make, take or remove none", with the parenthesis gone.
- **docs: REFERENCE.md:2238.** Cut the "unless it had to wait for the machine…" clause.
- **docs: factory README:419 and 439.**
  - At 439, I cut the same false clause.
  - At 419 I used a different wording from the one suggested: "A step that waited (a gate, …, a UI review's screenshots), in a change whose folder has `runs/`, adds a row". Moving the condition after the parenthesis avoids a comma sitting right before it.
- **docs: factory README:349.** It now reads "(its session, or per command the command that runs it, holds a slot for it)".

## The nits
- **A hold that can't be written:** new `test_a_hold_that_cant_be_kept_never_fails_the_gate`. When writing the hold fails, `_hand_slot()` still yields slot 0 with no wait, and no hold, lock or ticket file is left.
- **A cause for a missing or unreadable ticket:** new `test_a_cause_for_a_ticket_gone_or_unread_is_dropped`. `_note_cause()` on a missing ticket, invalid JSON, or a JSON list raises nothing, leaves the file as it was, and leaves no temp file.
- **Comparing with the hand gate's real hold:** `test_the_hold_copies_are_the_factorys` now reads the hold from inside `sdlc._hand_slot(...)` and compares its keys with the factory's gate hold. It also checks the kind, step and admission method the factory reads back.

Both nit tests cover code that already behaved correctly, so neither was ever red.

`plan.md` needed no change. No decisions raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py tests/test_feature_map.py tests/test_suite_shape.py tests/test_round_tests.py tests/test_nothing_local.py
$ for f in plugins/factory/README.md docs/REFERENCE.md AGENTS.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'per command by default' || exit 1; done && for f in plugins/factory/README.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF "own timeout" || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qF "the hand gate's hold counts on the board" || exit 1; done && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "the hand gate's hold there while it holds its slots" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the three files core writes for the factory'
