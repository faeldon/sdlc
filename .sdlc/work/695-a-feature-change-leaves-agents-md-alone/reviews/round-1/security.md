VERDICT: PASS

## Notes

I found no security issues in this change. It only moves documentation, comments, docstrings and test pins. No code runs differently, so no trust boundary or data path moved.

**What I checked**
- **Script code is unchanged.** I parsed each of the 13 changed scripts, before and after, with docstrings removed (`autopilot.py`, `factory.py`, `landing.py`, `ci_reading.py`, `closing.py`, `land_change.py`, `pr_reading.py`, `pull_review.py`, `register_github.py`, `retro.py`, `sdlc.py`, `updates.py`, `upstream.py`). The syntax trees match in all 13. Every edit is a docstring or a `#` comment.
- **The push guard is not weakened.** In `tests/test_skills.py` only the docstring of `test_only_the_named_steps_push` changed; no assertion did. The list of push callers that `AGENTS.md` held now sits word for word in that docstring. `AGENTS.md` still states the push rules: no skill pushes, `_push()` is never forced, a direct landing needs its own yes, the one forced push uses a lease and goes only to the plugin's own branches, the base branch is always refused, and ship never pushes.
- **The write guards are no weaker.** `test_agents_md_names_every_state_write` only held names in a doc. It is replaced by `test_each_write_before_a_wait_says_so` (11 places) and `test_each_write_with_no_wait_says_so` (8 places). These check that each place says so in its own docstring or comment, and that `AGENTS.md` gives the words to search for. The new list also covers `SHIP_ROUNDS` and `LAND_SHOWN`, which the old test didn't name.
- **The other security rules are still in `AGENTS.md`:**
  - every core agent has `Read`, `Grep` and `Glob` and nothing that writes;
  - agents that judge have no Write, and no agent but the builder runs `checks.md`;
  - the factory starts a `claude` session only through `_claude()`, and the docstring now holds the list of callers;
  - `child_env()` and `git_env()` are still required;
  - autopilot's limits and `--by autopilot` guard are unchanged;
  - the board serves `127.0.0.1` only and builds its page with `textContent`;
  - setup's commit is limited to paths `setup_writable()` allows;
  - `close_cleanup` and `land_deploy` are read from the base branch's config before the merge.
- **The removed module asserts only checked documentation.** In `tests/test_modules.py` they are replaced by checks against CONTRIBUTING.md's *Layout* and the factory README. The new `rowless` check makes every `scripts/*.py` have a *Layout* row, which is stricter than the old check.
- **No new dependencies, and nothing added that deletes, pushes or publishes.**
- **The change's own files are clean.** A scan of `notes.md` for token, secret or key patterns found nothing.
- **The gate passed:** `build/round-1.gate.md` shows PASS for `./check.sh --round --remote` (Scope: round, exit 0). I did not run it again.

**Done well:** the lists now live in the code beside each write, and a test checks them against the code rather than a second copy in `AGENTS.md`. That is less likely to drift, and the security guards are just as strong.
