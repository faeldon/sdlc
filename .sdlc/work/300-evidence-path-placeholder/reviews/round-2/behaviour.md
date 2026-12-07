VERDICT: PASS

- PREEXISTING: plugins/factory/scripts/factory.py:4298: `_placeholders()`, given a worktree, doesn't write the main checkout's path as `<path-to-clone>` when that path goes through a symlink. In a scratch repo the path through the link came out as `<tmp>/…/link/repo/x`, while the resolved path came out as `<path-to-clone>/x`.

## Notes

- **Kept changes:** the one-way matching and the negated pipefail rule both behave as described in a scratch repo with two real git worktrees:
  - A red run in this change's worktree, then a green one in the main checkout, cited by the worktree path, reads "its last run exited 1". The same holds for the `cd … && ./check.sh` form. For the `!` form, the worktree's exit 0 is refused even though the main checkout exited 1.
  - A citation that names this worktree reads "never ran" when only the main checkout or `999-other` ran it.
  - A bare `<path-to-clone>` citation also reads "never ran" when only `999-other` ran it.
  - When the worktree run is inside a red `&&` chain, the citation is refused because the exit doesn't tell. It doesn't borrow the main checkout's green run.
- **Intent outcomes:**
  - A bare `<path-to-clone>` or a raw worktree path matches the worktree's run.
  - A run under `/opt/x` is still "never ran".
  - A `!` citation of an earlier pipefail stage is refused and told only to run it on its own.
  - A plain citation of that stage still reads red.
- **A limit of the one-way rule:** from reading `_cloned()`, a bare `<path-to-clone>` citation is judged on the later of the main checkout's run and this worktree's run. A raw main-checkout path becomes that bare form, so it behaves the same way. The rule intends this, so I don't raise it.
- **End-to-end path:** the intent names no command, so I drove `evidence_problems()` directly.
- **`checks.md`:** the change folder has none, so there is no acceptance check to predict.
- **D1:** it is an open default in `decisions.md`, and I didn't raise it again.
- **Suite:** I didn't rerun it. The round 2 gate record shows `./check.sh` passing.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_placeholder_citation_matches_its_checkouts_run tests/test_evidence_record.py::test_a_worktree_citation_borrows_no_other_checkouts_run tests/test_evidence_record.py::test_a_negated_pipefail_red_tells_only_the_last_stage tests/test_evidence_record.py::test_the_behaviour_brief_names_the_placeholder_form tests/test_modules.py::test_the_evidence_docstring_holds_the_rules
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
import subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, "tests")
import test_evidence_record as t
ev = t.factory.evidence

with tempfile.TemporaryDirectory() as d:
    main = t._change(Path(d).resolve())
    tree = main / ".claude" / "worktrees" / t.NAME
    other = main / ".claude" / "worktrees" / "999-other"
    for path, branch in ((tree, "a"), (other, "b")):
        subprocess.run(["git", "-C", str(main), "worktree", "add", "-q", "-b", branch, str(path)], check=True)
    folder = tree / ".sdlc" / "work" / t.NAME
    (folder / "build").mkdir(parents=True, exist_ok=True)
    reply = folder / "build" / "round-1.md"
    def show(label, cited, calls, role="builder"):
        reply.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        ev.evidence_record(folder, reply).unlink(missing_ok=True)
        ev.write_evidence_record(tree, folder, reply, "s", "build", calls)
        print(label, "->", ev.evidence_problems(tree, folder, reply, role))
    c = t._call
    run = "uv run --quiet --script {}/scripts/sdlc.py config"
    mine = f"<path-to-clone>/.claude/worktrees/{t.NAME}"
    show("1 bare placeholder, ran in worktree", run.format("<path-to-clone>"), [c(run.format(tree), 0)])
    show("2 raw worktree path cited", run.format(tree), [c(run.format(tree), 0)])
    show("3 bare placeholder, ran in /opt", run.format("<path-to-clone>"), [c(run.format("/opt/x"), 0)])
    show("4 bare placeholder, ran in other worktree", run.format("<path-to-clone>"), [c(run.format(other), 0)])
    show("5 mine red, main green, cite mine", run.format(mine), [c(run.format(tree), 1), c(run.format(main), 0)])
    show("6 cd mine red, cd main green, cite mine", f"cd {mine} && ./check.sh", [c(f"cd {tree} && ./check.sh", 1), c(f"cd {main} && ./check.sh", 0)])
    show("7 cite mine, only main ran", run.format(mine), [c(run.format(main), 0)])
    show("8 cite mine, only other ran", run.format(mine), [c(run.format(other), 0)])
    show("9 part: mine red in chain, main green, cite mine", run.format(mine), [c("true && " + run.format(tree), 1), c("true && " + run.format(main), 0)])
    show("10 negated: mine exit 0, main exit 1, cite mine", "! " + run.format(mine), [c(run.format(tree), 0), c(run.format(main), 1)])
    show("11 negated pipefail, later stage red", "! grep x f", [c("set -o pipefail; grep x f | head -3", 1)])
    show("12 plain pipefail red", "grep x f", [c("set -o pipefail; grep x f | head -3", 1)])
EOF
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
import subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, "tests")
import test_evidence_record as t

with tempfile.TemporaryDirectory() as d:
    real = Path(d).resolve() / "real"
    real.mkdir()
    link = Path(d).resolve() / "link"
    link.symlink_to(real)
    main = t._change(link)
    tree = main / ".claude" / "worktrees" / t.NAME
    subprocess.run(["git", "-C", str(main), "worktree", "add", "-q", "-b", "a", str(tree)], check=True)
    for label, path in (("main by link", main), ("main resolved", main.resolve())):
        shown = t.factory._placeholders(f"ls {path}/x", tree)
        print(label, "->", shown.replace(str(Path(d).resolve()), "SCRATCH"))
EOF
