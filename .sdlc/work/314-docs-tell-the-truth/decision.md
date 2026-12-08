DECISION: READY

**Why**
All five round-1 reviewers passed, the gate is green (`./check.sh`, exit 0), and the reviewers checked each of the seven corrections against the code. The change is text only, apart from the matching template hash in `.sdlc/setup.json`. What remains is the same class of stale wording in places the intent didn't name, all recorded in `notes.md`, and nothing suggests the intent was wrong.

**Open items**
- None: no reviewer raised a CHANGE.

**Decisions to confirm**
- None: the change has no `decisions.md`.

**For the person at ship**
- Look first at `templates/checks.md`. It is an irreversible path, and the intent's *Affected* contracts and Approach already name this edit. The builder's quote in `plugins/factory/agents/builder.md` changes with it.
- `plugins/factory/scripts/landing.py` is a sensitive path; the builder reports that only its docstring changed.
- `_run_check()`'s own docstring in `factory.py` (line 5528) still says it is the one place the script runs a host's command. So one false copy of the claim remains after this lands; it is proposed as a low bug below.
- The reviewers did not run `checks.md`. The builder's evidence cites an `sdlc.py accept 314` run, and the checks were not run against the base to see them fail.

- IMPACT: patch — docs, docstrings and one template note now match the code; no behaviour changes and nobody has to do anything differently.

**Undone items**
- UNDONE: pre-existing: [correctness] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script also run host commands. It should say it is the one function for the check and the build. → bug: low: plugins/factory/scripts/factory.py: _run_check()'s docstring says it is the only place a host's command runs
- UNDONE: pre-existing: plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls itself "the one place this script runs a host's command", the same claim this change corrects in `landing.py`'s docstring, the README and REFERENCE.md. `_run_setup()` and `shots()` also run host commands. → dropped: duplicate of the `_run_check()` docstring bug filed from the first item
- UNDONE: pre-existing: plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command", but `_run_setup()` and `shots()` run host commands from the same script → dropped: duplicate of the `_run_check()` docstring bug filed from the first item
- UNDONE: pre-existing: guide/process.md:292: says `/sdlc:ship` reruns a change's `checks.md` check before it commits, and leaves out the factory landing's `factory.py accept` → seed: Say in the process guide who reruns a factory change's checks, if it should
- UNDONE: pre-existing: [context] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script run host commands too. This is the same false sentence the change fixes in `landing.py`'s docstring. → dropped: duplicate of the `_run_check()` docstring bug filed from the first item
- UNDONE: pre-existing: [context] docs/FEATURES.md:166: the `checks.md` entry says each block is one "ship reruns before it commits". A factory change's checks are rerun by `factory.py accept` at its landing, which is the case the change adds to `templates/checks.md`'s note. → bug: low: docs/FEATURES.md: the checks.md entry leaves out the factory landing's rerun

**How to recover**
- RECOVER: templates/checks.md: `git revert` the change's commit, which restores the note and its hash in `.sdlc/setup.json`. A host that already copied the new note keeps it; it is the host's text and changes no behaviour.
