DECISION: ESCALATE

**Why:** The three rounds ran out with one change still kept: through a symlinked checkout, `_through_links()` leaves a path unmarked when a link inside the checkout points outside it, so Outcome 2 is not fully met. The failure is a refused citation, not a false pass. The round 3 gate passed, as did the code, test, security, docs, UI and UX reviews.

**Open items**
- behaviour (round 3, kept by the arbiter): `plugins/factory/scripts/factory.py:4383` and its copy in `scripts/factory_records.py` resolve the whole path, so an in-checkout link that points outside, such as `.venv/bin/python`, is not written as `<path-to-clone>`.

**Decisions to confirm**
- SETTLED: D1: the intent's third Outcome says to keep a reader that something still uses, and `session_calls()` still reads `EXIT_RE` for a call ending in an echoed exit (`plugins/factory/scripts/evidence.py:839-840`). `plan.md` and the comment on `EXIT_RE` both say why it stays.

**Reasons to look**
- ESCALATED: look: `plugins/factory/scripts/factory.py: _through_links()` and its copy in `scripts/factory_records.py` — the kept behaviour finding is still open, so a correct citation of an in-checkout symlink can be refused when the checkout is reached through a link.

## Reconsider the approach
Change how `_through_links()` matches, not the intent: replace only the leading part of a path that reaches the main checkout and keep the rest as written, instead of resolving the whole path and rebuilding it.

The same function failed Outcome 2 in all three rounds, each time found by the behaviour reviewer:
1. The link was read from `root`, which git had already resolved, so the fix did nothing in a real run.
2. Resolving the paths in the text dropped a trailing `/`.
3. Resolving them also follows links inside the checkout.

The last two come from rebuilding the path from its resolved form. The next step I'd take is one narrow rebuild:
- Mark the shortest leading part that resolves to the main checkout or under it, so a link from outside into a subfolder still works.
- Append the rest of the path unchanged, in both copies.
- Test an in-checkout link that points outside and one that points elsewhere inside.

The `cd` rule and the removal of `EVIDENCE_EXIT_RE` drew no open finding after round 1's fixes, apart from nits.

**For the person at ship**
- **Look first:** `_through_links()`, then `_stayed()` and `_home_cd()` in `evidence.py`. The `cd` rule is the one place this change accepts more than before.
- **Known limit of that rule:** `_stayed()` sees only `cd`, `pushd` and `popd`, not `git -C`, `uv run --directory` or `env -C`. The security reviewer judged this harmless today.
- **Approved interface change:** the behaviour check's `## Evidence` no longer carries `exit:` lines, and `sdlc.py findings` no longer reads or requires them. The intent's third Outcome and its Approach approve this.
- **Sensitive path:** `plan.md` describes the `plugins/factory/scripts/landing.py` edit as docstring wording only.

- IMPACT: patch — fewer correct citations are refused and ship's behaviour check no longer asks for an `exit:` line; nobody has to do anything differently.

**Undone items**
- UNDONE: behaviour: plugins/factory/scripts/factory.py:4383: `_through_links()` resolves the whole path, so it also follows symlinks inside the checkout. When the checkout is reached through a symlink and the file is itself a link out of it (as `.venv/bin/python` usually is), the path is left unmarked. Citing `<path-to-clone>/venv-python -V` after running `<link>/repo/venv-python -V` is refused with "the session never ran it", while the same citation after the direct run is accepted. Outcome 2 says the checkout is marked whether it is reached directly or through a symlink. Mark only the leading part of the path that resolves to the main checkout and keep the rest as written, in this and the copy in `scripts/factory_records.py:1410`, and test a linked path to an in-checkout symlink that points outside. → seed: Mark only the leading part of a path that reaches the checkout through a symlink
- UNDONE: pre-existing: skills/ship/factory.md:20: it tells ship that a factory run's `## Evidence` holds "each command with its output and exit". The builder and behaviour reviewer are told to write neither (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`), so whoever ships may look for exits that aren't there, or treat their absence as a gap. → bug: low: skills/ship/factory.md: Ship's factory brief says agents' evidence holds output and exits, which it doesn't
- UNDONE: pre-existing: [context] skills/ship/factory.md:20: it says the builder reports and behaviour check end with `## Evidence` holding "each command with its output and exit". The factory's agents cite `$ ` lines only, with no `exit:` line and no copied output (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`). Each exit and output is in the reply's evidence record, `build/*.evidence.md`. → dropped: the same fault as the item above, which is filed as a bug

**How to recover**
- RECOVER: templates/findings.md: revert, then repair any file written in between:
  - `git revert <305's commit>` restores the template, its reader and `.sdlc/setup.json` together.
  - A `findings.md` already written from the new note keeps it. If the restored reader reports a command with no `exit:` line, add that line by hand.
