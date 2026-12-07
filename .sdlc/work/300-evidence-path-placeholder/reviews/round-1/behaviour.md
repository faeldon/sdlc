VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/evidence.py:307: `_cloned()` rewrites every worktree path on both sides, so a citation that names one worktree matches a run in the main checkout or another worktree. A red `uv run … <worktree>/scripts/sdlc.py config` followed by a green run of the main checkout's copy, citing the worktree's, now passes for the builder; without the rewrite it reads "its last run exited 1". `cd <worktree> && ./check.sh` red, then `cd <main> && ./check.sh` green, passes the same way. This breaks the intent's "a citation can't borrow another command's run" and "every other refusal reads as it does today". Let only a citation's bare `<path-to-clone>` stand for a worktree; a citation that spells out `.claude/worktrees/<name>` should match only that worktree's run. Add a test for the red-then-green case.

## Notes

- **`checks.md`:** the change folder has none, so there is no acceptance check to predict.
- **End-to-end path:** the intent names no command, so I drove `evidence_problems()` on a scratch repo with a written, vouched record, using the change's own test helpers.
- **What works:**
  - A bare `<path-to-clone>` citation matches a run made by the worktree's path.
  - The same citation for a run under `/opt/x` is still "the session never ran it".
  - The four named tests pass, covering the placeholder, negated pipefail, behaviour brief and docstring rules.
- **What fails:** a citation naming this change's worktree is accepted when only the main checkout ran, or only another worktree (`999-other`). The last script disables `_cloned()` and shows the red run is then reported.
- **Ambiguity in the intent:** its Approach says to normalise every worktree path on both sides, which is what was built. That conflicts with its own Outcome on borrowed runs, and I judged against the Outcome.
- **D1 (variables cited by value):** it is an open default in `decisions.md`, and I did not raise it again.
- **Suite:** I did not rerun it. The round 1 gate record shows `./check.sh` passing.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_placeholder_citation_matches_its_checkouts_run tests/test_evidence_record.py::test_a_negated_pipefail_red_tells_only_the_last_stage tests/test_evidence_record.py::test_the_behaviour_brief_names_the_placeholder_form tests/test_modules.py::test_the_evidence_docstring_holds_the_rules
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
import sys, tempfile
from pathlib import Path
sys.path.insert(0, "tests")
import test_evidence_record as t

with tempfile.TemporaryDirectory() as d:
    tmp = Path(d)
    root = t._change(tmp)
    tree = root / ".claude" / "worktrees" / t.NAME
    other = root / ".claude" / "worktrees" / "999-other"
    run = "uv run --quiet --script {}/scripts/sdlc.py config"
    mine = f"<path-to-clone>/.claude/worktrees/{t.NAME}"
    def show(label, cited, calls, role="builder"):
        print(label, "->", t._parted(tmp, cited, calls, role))
    c = t._call
    show("1 placeholder for worktree, ran there", run.format("<path-to-clone>"), [c(run.format(tree), 0)], "behaviour")
    show("2 placeholder, ran in /opt", run.format("<path-to-clone>"), [c(run.format("/opt/x"), 0)], "behaviour")
    show("3 cites my worktree, only main ran", run.format(mine), [c(run.format(root), 0)], "behaviour")
    show("4 cites my worktree, only another worktree ran", run.format(mine), [c(run.format(other), 0)], "behaviour")
    show("5 my worktree red, then main green, cites my worktree", run.format(mine), [c(run.format(tree), 1), c(run.format(root), 0)])
    show("6 cd worktree red, then cd main green, cites worktree", f"cd {mine} && ./check.sh", [c(f"cd {tree} && ./check.sh", 1), c(f"cd {root} && ./check.sh", 0)])
EOF
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
import sys, tempfile
from pathlib import Path
sys.path.insert(0, "tests")
import test_evidence_record as t

ev = t.factory.evidence
ev._cloned = lambda command: command  # the matching without 300's worktree rewrite
with tempfile.TemporaryDirectory() as d:
    tmp = Path(d)
    root = t._change(tmp)
    tree = root / ".claude" / "worktrees" / t.NAME
    run = "uv run --quiet --script {}/scripts/sdlc.py config"
    mine = f"<path-to-clone>/.claude/worktrees/{t.NAME}"
    print(t._parted(tmp, run.format(mine), [t._call(run.format(tree), 1), t._call(run.format(root), 0)]))
EOF
