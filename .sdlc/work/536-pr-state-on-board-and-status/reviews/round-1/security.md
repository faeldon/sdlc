VERDICT: PASS

No Critical or High findings.

## Notes

**Trust boundaries checked**

- **GitHub's answers into the terminal and the model (`status`).**
  - The pull request title is the most attacker-controlled field, and `status` never prints it. It goes only to the board.
  - `status` prints the branch name, only when it matches `DIR_RE`. It also prints fixed words from `proposal_facts()`, GitHub's own URL, and a `why` folded to one line and cut at 160 characters.
  - The suggested command is built from the number alone (`sdlc.py checkout NNN`), so a hostile branch name can't add shell text to it.
- **GitHub's answers into the board page.**
  - The title, state, note and command go through `h()`, which makes text nodes. The link needs an anchored `^https://` and carries `rel="noopener noreferrer"`.
  - The Host header check, `nosniff` and the Content-Security-Policy header are untouched, and the server still binds `127.0.0.1`. Private pull request titles in `/state.json` therefore have the same protection as the rest of the state.
- **Forks.** `isCrossRepository` pull requests are left out of the listing. An outsider can't get a card or a checkout command shown by naming a fork's branch `NNN-slug`. If many fork pull requests push a teammate's past the limit, the note says the listing was cut.
- **Values into a process.** `base`, the limit and the pull request number go to `gh` as list arguments, with no shell. The config comes from the main checkout, so a change's branch can't turn the reading on.
- **Close's decisions.** `closing.py` doesn't name the new module or cache, and it still calls `proposal()` itself with no timeout. A forged or stale cache can change the words shown, never what lands.
- **Denial of service.**
  - Failed readings are cached like successful ones, and one refresh shares 10 seconds.
  - The board runs at most one refresh thread per checkout, so repeated polls can't multiply `gh` calls.
  - A reading dated in the future is thrown away.
- **Permissions.** `status` stays in `READ_ONLY` and now makes a second kind of network read. The approved spec allows this, as it already did for CI. The only new write is `PR_CACHE`, made by an atomic replace in the git common dir. It holds no credentials.
- **Dependencies and secrets.** No new dependencies, and I found no secret in the code, fixtures or cache shape.

**Low findings**

- NIT: scripts/pr_reading.py:135: `_unknown()` folds whitespace but keeps other control characters, so an ESC sequence in a tracker's error text would reach the terminal through `status`; drop non-printable characters there {robustness S low}
- NIT: scripts/pr_reading.py:152: the listing's rows aren't checked to be dicts, here or in `load()`, so a damaged cache or a faulty tracker holding `{"open": [3]}` makes `remote_proposals()` raise in `status` and the board, until the reading expires; keep only dict rows {robustness S low}

**What I ran**

- I read the intent, spec, decisions, the source and docs diff, `scripts/pr_reading.py`, `tests/test_pr_reading.py`, and the changes to `tests/conftest.py` and `tests/test_board.py`. I didn't open the small edits to the other test files.
- The gate record says PASS on attempt 2. I didn't run the gate.
- I ran eight named tests in the foreground with `-n 2`, 20 cases in all, and all passed. They cover:
  - markup in titles and links, and the self-contained page
  - the board writing nothing, both the existing test and the new one
  - close's record staying close's
  - twenty polls making one call
  - which pull requests count as a teammate's
  - nothing being read where the feature is off
- Four diff commands exited 75 for lack of machine slots. I retried one, which ran, and read the other diffs from output already saved, so nothing in this verdict rests on a command that didn't run.
