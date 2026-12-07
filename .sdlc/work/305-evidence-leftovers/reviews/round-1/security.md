VERDICT: PASS

## Notes

**Trust boundaries reviewed.** This change touches three places:

1. **Agent replies checked against the session's own record.** A reply's `## Evidence` is model output, so it is untrusted, and `evidence_problems()` is what checks it.
2. **The path-hiding step that keeps machine paths out of committed records.** This is `_placeholders()` and its copy in `factory_records.py`.
3. **`sdlc.py findings`, which reads ship's `findings.md`.**

**STRIDE, briefly**
- **Spoofing and tampering (citation accepted for a run that never happened).** `_home_cd()` drops a leading `cd <dir> && ` only when `<dir>` is exactly one shell word, after `shlex.split`, and that word is one of the session's own checkout forms. A word in a form shlex can't split is refused. The shorter citation is then accepted only if `_expected_run()` finds a call the session really ran. Its exit is still checked the normal way, because `key`, `call`, `part` and `flip` are swapped in together and the later checks still run. `_stayed()` is cautious:
  - any `cd`, `pushd` or `popd` that doesn't go home counts as a move;
  - so does a bare `cd` with no argument, and one inside a subshell.

  A `cd` inside a quoted `bash -c "..."` is not seen as a move. That case still can't be abused, because `command_parts()` doesn't split quoted text, so the bare remainder never matches a part of it.
- **Accepting bare `<path-to-clone>` as home.** This matches 300's existing one-way rule, where `<path-to-clone>` may stand for this change's own worktree. It adds nothing new.
- **Information disclosure (`_placeholders`).** `_linked_main()` only adds one more path to replace. It never removes or narrows an existing replacement, so it can't leak a path the old code hid. If `relative_to` fails or the path parts don't match, it falls back to `main`, which is safe. The `factory_records.py` copy is identical, and `tests/test_modules.py` checks that the two match.
- **Weaker check in `sdlc.py findings`.** Removing the `exit:` problem is what the intent asks for, and the brief no longer asks for that line. The real exit-code check, `EXIT_RE` and `session_calls()`'s read of a session's own echoed `exit:` line, stays in the factory, as decision D1 says. That is right for security: dropping it outright would read `X; echo "exit: $?"` as exit 0 whatever `X` did. I grepped for anything still reading the removed tuple return or `"exit"` key in `findings_evidence`. Every caller I found uses the new return type.

**Not affected.** The change adds no new dependency, secret, shell call, push, or destructive step.

**What I checked**
- I read `intent.md`, `decisions.md` and the full diff.
- I read the gate record. Attempt 1 failed (2 tests); attempt 2 passed (`GATE: PASS`, its test count not checked).
- I grepped for remaining readers of `EVIDENCE_EXIT_RE`, `findings_evidence` and the evidence `"exit"` key.

**Nit**
- NIT: plugins/factory/scripts/evidence.py:325: `CD_MOVES_RE` sees only `cd`, `pushd` and `popd`. A call that runs elsewhere through `git -C`, `uv run --directory` or `env -C` still counts as having stayed home. This is harmless today, since the remainder still has to match a part the session ran, but a one-line comment would stop a later change from leaning on `_stayed()` too much. {docs S low}
