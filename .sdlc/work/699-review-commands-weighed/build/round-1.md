I've written up the comparison of the three built-in review commands as `evaluation.md` and set all four markers in `docs/FEATURES.md` to `keep`. Nothing is uncommitted outside `docs/FEATURES.md` and the change's folder, and no code changed. The two acceptance checks pass, and the full gate (`factory.py check 699`) was green.

**The verdicts**, all `keep`, as expected:
- **`/code-review` against ship:** ship's fresh reviewer found as many real problems on the same three changes (2 medium), with none wrong, and two of the known bugs to `/code-review`'s one. It costs about twice as much ($0.36 to $0.16 a change).
- **`/code-review` against the factory's build:** this is the weakest keep. The factory's code reviewer found none of the six known bugs, while `/code-review` found one at the same cost. The evaluation says so plainly and calls it a lead, not a verdict, since there was one run per case. Taking `/code-review` up would also mean rewriting its report into the factory's `VERDICT` and `CHANGE` lines, and losing the spec and cost checks the factory's reviewer does. What would settle it: several runs per side on the same four changes.
- **`/security-review` against ship's security reviewer:** it saw both planted holes but reported neither, because it scored them 7 and 4 and its own cutoff is 8. Ship's reviewer reported both as important. It also only reviews committed code, while ship reviews before the commit.
- **`/simplify` against the cost pass:** it made five small edits that kept behaviour and missed six larger simplifications. It edits the tree, where the plugin's steps want a finding someone weighs first.

The evaluation also lists the comparison's limits: one run per case, small samples, known bugs that are hard on the plugin by construction, only two planted holes, and what wasn't tried.

**Where the built-ins' descriptions came from:** none of the three has `--help` outside a session, so I read their text out of the 2.1.352 binary. I found it for `/code-review` and `/security-review`, but not for `/simplify`, so the evaluation calls its purpose unknown beyond what it did in the runs.

**`notes.md`** has four unticked lines for the landing to file. I re-checked each against `4bb6f11d`, and all four still hold. One correction to the intent: `cmd_answer()`'s and `cmd_decisions()`'s docstrings say another writer of `decisions.md` needs a lock first, but `cmd_tell()`'s says nothing about one. It runs mid-build beside the supervisor's `decisions`, so the note says that.

**Checks proved:** both acceptance checks failed when I changed the `ship-security` marker back to `unevaluated` and the `cost` verdict to `Wrap.`, and passed again once I restored them.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff changes no code, only four overlap markers in `docs/FEATURES.md` and the change's own `evaluation.md`, `notes.md` and `checks.md`, so there is no behaviour to run.

## Evidence

`sdlc.py accept 699` before the markers changed: the markers check failed (exit 1), the verdicts check passed. After: both passed. With one marker and one verdict broken: both exit 1. Restored: `"passed": true`. `uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py`: 23 passed. `factory.py check 699`: green; a second call said the code had already passed (2026-12-30T12:28:49Z) and ran nothing. Running `git grep` for `code-review`, `security-review` and `command:simplify` outside `docs/FEATURES.md` found no restated marker, only NOTICE lines, the harness fixture and `tests/test_retro.py`'s own fixture.

I've rewritten both acceptance checks so they no longer use `<`, and both pass and can still fail. Only `checks.md` changed; the code and docs that the earlier green `check` passed are unchanged.

- **The four markers are marked keep:** the `tr … < file | grep` pipe is now a plain `grep -qF '<marker clause>' docs/FEATURES.md` for each marker. Each entry in the feature map sits on one line, so the old whitespace squeeze wasn't needed.
- **The evaluation gives a keep verdict:** each verdict's heading and its `**Keep.**` are on separate lines, so each check is now `grep -qzE '### Verdict on `<target>`[[:space:]]+\*\*Keep\.\*\*' <evaluation.md>`. That's the form your guidance gives for a phrase split across lines.

To prove they can fail, I set the `ship-security` marker back to `unevaluated` and the `cost` verdict to `**Wrap.**`. Both checks failed on their assertions. I restored both with Edit and they passed again; `git diff --stat` shows only the four marker lines in `docs/FEATURES.md`.

- UNTESTABLE: none

## Evidence

`sdlc.py accept 699` after the rewrite: both checks exit 0, `"passed": true`. With the `ship-security` marker set to `unevaluated` and the `cost` verdict to `**Wrap.**`: both exit 1. Restored: both exit 0, `"passed": true`. `git diff --stat`: `docs/FEATURES.md | 8 ++++----`, the four marker lines only.
